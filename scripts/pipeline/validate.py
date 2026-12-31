#!/usr/bin/env python3
"""Validate EcosystemWeb JSON files against the canonical JSON Schema.

Single source of truth: ``packages/schema/schema/ecosystem-web.schema.json``
(the same schema the TypeScript zod validator mirrors and the Vitest
round-trip tests cross-check).

Usage:
    python3 scripts/pipeline/validate.py                 # validate data/webs/
    python3 scripts/pipeline/validate.py --webs-dir DIR  # validate another dir
    python3 scripts/pipeline/validate.py FILE [FILE...]  # validate specific web files

Hard-fail rules (exit 1):
    * any JSON Schema violation (this covers: node count > 25, weights
      outside 0-1, edges carrying both/neither of weight/qualitative,
      missing provenance, empty/missing citations, unknown properties, ...)
    * dangling edge references (prey/predator id not in the web's nodes)
    * duplicate node ids
    * web filename different from meta.id; invalid curation date or source URL;
      whitespace-only citations
    * producers above trophic level 1 or with one-way consumer prey (reciprocal
      producer/consumer cycles warn for pooling review)
    * layout.y hints that order different trophic bands in opposite directions
    * non-species nodes whose description lacks an aggregation statement
      (see AGGREGATION_RE below; documented in docs/data-format.md)
    * a weight of exactly 0 (omit the edge instead)
    * a predator whose weights sum to more than MAX_DIET_SUM
    * a node at trophic level 1 that is not a producer or detritus
    * a licenseNote that says "all N edges" when N is not the web's edge count
      (the diet-sum and trophic-level rules allow KNOWN_EXCEPTIONS)
    * index.json entries that are malformed or do not match the actual
      web files (id/file name, name, biome, location, provenance, tagline,
      nodeCount)
    * web files nested in a biome folder whose name does not match the
      web's meta.biome (webs live in data/webs/<biome>/<id>.json)

Warnings (printed, exit code stays 0):
    * isolated nodes (no edges in either direction)
    * trophic-level inversions (predator.trophicLevel < prey.trophicLevel —
      legitimate for e.g. detritivory, so warn only)

A directory without ``index.json`` simply skips the index cross-checks.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit

import jsonschema

REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_WEBS_DIR = REPO_ROOT / "data" / "webs"
DEFAULT_SCHEMA_PATH = (
    REPO_ROOT / "packages" / "schema" / "schema" / "ecosystem-web.schema.json"
)

MAX_NODES = 25

BIOMES = {
    "marine",
    "estuary",
    "freshwater",
    "terrestrial-forest",
    "grassland",
    "tundra",
    "desert",
    "wetland",
}
PROVENANCES = {"empirical", "composite"}
INDEX_ENTRY_FIELDS = {
    "id",
    "name",
    "biome",
    "location",
    "nodeCount",
    "provenance",
    "tagline",
    "lat",
    "lng",
}

# Aggregation-statement heuristic (the "salmon rule", docs/data-format.md):
# the description of every node whose kind is not "species" must contain at
# least one of these case-insensitive phrases.
AGGREGATION_RE = re.compile(r"pooled|aggregat|group of|functional group|guild", re.IGNORECASE)
AGGREGATION_RULE = (
    "description must contain an aggregation statement matching /"
    "pooled|aggregat|group of|functional group|guild/i"
)


# Diet shares are fractions of one diet, so they cannot add up to much more
# than 1. The margin covers rounding in the source and in our pooling.
MAX_DIET_SUM = 1.03

BASAL_ROLES = {"producer", "detritus"}

# "All 169 retained edges ..." — only wording that describes this web's own
# edges. "Links" and unlisted words usually describe the source's raw matrix.
EDGE_COUNT_RE = re.compile(
    r"\ball (\d[\d,]*) (?:(?:retained|emitted|aggregated|shipped) )?edges\b", re.IGNORECASE
)

# Reviewed cases that break a rule on purpose or are still being checked
# against the source. Key: (rule, web id, node id). Each one is printed as a
# warning on every run. Add one only with a reason a reader can check.
KNOWN_EXCEPTIONS: dict[tuple[str, str, str], str] = {
    ("diet-sum", "chantuto-panzacola", "snappers"): (
        "UNRESOLVED: 1.032 as recorded from the source's Table 4, but EcoBase "
        "model 745 has no Macrobrachium in this diet; re-check the printed table"
    ),
    ("basal-role", "bridge-brook-lake", "fish-eggs"): (
        "animal eggs that do not feed; the source records no prey"
    ),
    ("basal-role", "chatham-rise", "bacteria"): "the source fixes bacteria at level 1",
    ("basal-role", "herschel-island-tundra", "arthropods"): (
        "consumers whose own diet the source does not record"
    ),
    ("basal-role", "otago-harbour-intertidal", "bacteria"): (
        "heterotrophs whose own diet the source does not record"
    ),
}


def load_schema(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def validate_web(data: object, schema: dict, label: str) -> tuple[list[str], list[str]]:
    """Validate one parsed web. Returns (errors, warnings)."""
    errors: list[str] = []
    warnings: list[str] = []

    # --- JSON Schema validation (covers structure, ranges, enums, edge XOR) ---
    validator = jsonschema.Draft202012Validator(
        schema, format_checker=jsonschema.Draft202012Validator.FORMAT_CHECKER
    )
    for err in sorted(validator.iter_errors(data), key=lambda e: list(e.absolute_path)):
        location = "/".join(str(p) for p in err.absolute_path) or "(root)"
        message = err.message
        if len(message) > 160:
            message = message[:157] + "..."
        errors.append(f"schema violation at {location}: {message}")

    # Structural checks below need a minimally well-formed web.
    if not isinstance(data, dict):
        return errors, warnings
    nodes = data.get("nodes")
    edges = data.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        return errors, warnings

    # --- Hard fail: curated ceiling (also enforced by schema maxItems) ---
    if len(nodes) > MAX_NODES:
        errors.append(
            f"nodes: {len(nodes)} nodes exceed the curated {MAX_NODES}-node ceiling"
        )

    meta = data.get("meta")
    meta = meta if isinstance(meta, dict) else {}
    web_id = meta.get("id")
    source_url = meta.get("sourceUrl")
    if isinstance(source_url, str):
        parsed_url = urlsplit(source_url)
        if parsed_url.scheme not in {"http", "https"} or not parsed_url.netloc:
            errors.append("meta.sourceUrl must be an absolute HTTP(S) URL")

    def fail_unless_excepted(rule: str, node_id: str, message: str) -> None:
        reason = KNOWN_EXCEPTIONS.get((rule, web_id, node_id))
        if reason is None:
            errors.append(message)
        else:
            warnings.append(f"known exception — {message} [{reason}]")

    node_ids: list[str] = []
    trophic_levels: dict[str, float] = {}
    node_roles: dict[str, str] = {}
    for node in nodes:
        if not isinstance(node, dict):
            continue
        node_id = node.get("id")
        if isinstance(node_id, str):
            if node_id in trophic_levels:
                errors.append(f"node '{node_id}': duplicate node id")
            node_ids.append(node_id)
            level = node.get("trophicLevel")
            if isinstance(level, (int, float)):
                trophic_levels[node_id] = float(level)
                # --- Hard fail: only producers and detritus sit at level 1 ---
                role = node.get("functionalRole")
                if level == 1 and role not in BASAL_ROLES:
                    fail_unless_excepted(
                        "basal-role",
                        node_id,
                        f"node '{node_id}': trophic level 1 but functionalRole is "
                        f"'{role}' — expected producer or detritus",
                    )
                if isinstance(role, str):
                    node_roles[node_id] = role
                if role == "producer" and level != 1:
                    errors.append(
                        f"node '{node_id}': producer has trophic level {level}; "
                        "producers must sit at level 1"
                    )

        # --- Hard fail: aggregation statement on non-species nodes ---
        if node.get("kind") in ("functional-group", "life-stage-group"):
            description = node.get("description")
            if not isinstance(description, str) or not AGGREGATION_RE.search(description):
                errors.append(
                    f"node '{node_id}' (kind '{node.get('kind')}'): "
                    f"missing aggregation statement — {AGGREGATION_RULE}"
                )

    # Layout y grows upward in the 0–100 hint space. Different trophic bands
    # must not be ordered in the opposite direction by their layout hints.
    for lower in nodes:
        for upper in nodes:
            if not isinstance(lower, dict) or not isinstance(upper, dict):
                continue
            lower_level = lower.get("trophicLevel")
            upper_level = upper.get("trophicLevel")
            lower_layout = lower.get("layout")
            upper_layout = upper.get("layout")
            if (
                not isinstance(lower_level, (int, float))
                or not isinstance(upper_level, (int, float))
                or not isinstance(lower_layout, dict)
                or not isinstance(upper_layout, dict)
            ):
                continue
            lower_y = lower_layout.get("y")
            upper_y = upper_layout.get("y")
            if not isinstance(lower_y, (int, float)) or not isinstance(upper_y, (int, float)):
                continue
            lower_band = min(5, max(1, 1 + int((lower_level - 1) // 0.8)))
            upper_band = min(5, max(1, 1 + int((upper_level - 1) // 0.8)))
            if lower_band < upper_band and lower_y > upper_y:
                errors.append(
                    f"layout.y contradicts trophic bands: '{lower.get('id')}' "
                    f"(band {lower_band}, y {lower_y}) is above "
                    f"'{upper.get('id')}' (band {upper_band}, y {upper_y})"
                )

    known_ids = set(node_ids)
    connected_ids: set[str] = set()
    diet_sums: dict[str, float] = {}

    for edge in edges:
        if not isinstance(edge, dict):
            continue
        prey = edge.get("prey")
        predator = edge.get("predator")
        if not isinstance(prey, str) or not isinstance(predator, str):
            continue  # schema validation already reported this

        # --- Hard fail: dangling edge references ---
        for endpoint, ref in (("prey", prey), ("predator", predator)):
            if ref not in known_ids:
                errors.append(
                    f"edge {prey} -> {predator}: dangling reference — "
                    f"{endpoint} id '{ref}' matches no node"
                )
                continue
        connected_ids.update(id for id in (prey, predator) if id in known_ids)
        if node_roles.get(predator) == "producer" and node_roles.get(prey) not in BASAL_ROLES:
            reciprocal = any(
                isinstance(other, dict)
                and other.get("prey") == predator
                and other.get("predator") == prey
                for other in edges
            )
            message = f"edge {prey} -> {predator}: producer has recorded consumer prey"
            if reciprocal:
                warnings.append(message + " in a reciprocal producer/consumer cycle; review pooling")
            else:
                errors.append(message)

        # --- Hard fail: zero-weight edges ---
        weight = edge.get("weight")
        if isinstance(weight, (int, float)) and not isinstance(weight, bool):
            if weight == 0:
                errors.append(
                    f"edge {prey} -> {predator}: weight is 0 — omit the edge and say "
                    f"so in licenseNote if the source lists a trace share"
                )
            diet_sums[predator] = diet_sums.get(predator, 0.0) + weight

        # --- Warn: trophic-level inversions ---
        prey_level = trophic_levels.get(prey)
        predator_level = trophic_levels.get(predator)
        if prey_level is not None and predator_level is not None:
            if predator_level < prey_level:
                warnings.append(
                    f"edge {prey} -> {predator}: trophic-level inversion "
                    f"(predator level {predator_level} < prey level {prey_level}); "
                    f"legitimate for e.g. detritivory — please confirm intent"
                )

    # --- Hard fail: a diet cannot add up to more than one whole diet ---
    for predator, total in diet_sums.items():
        if round(total, 6) > MAX_DIET_SUM:
            fail_unless_excepted(
                "diet-sum",
                predator,
                f"node '{predator}': diet weights sum to {total:.3f} (limit "
                f"{MAX_DIET_SUM}) — check for prey counted twice, two alternative "
                f"diets added together, or a predator pool summed instead of averaged",
            )

    # --- Hard fail: edge count stated in the notes ---
    license_note = meta.get("licenseNote")
    if isinstance(license_note, str):
        for match in EDGE_COUNT_RE.finditer(license_note):
            if int(match[1].replace(",", "")) != len(edges):
                errors.append(
                    f"licenseNote says '{match[0]}' but the web has {len(edges)} edges"
                )

    # --- Hard fail: a web cannot be similar to itself ---
    similar = meta.get("similarTo")
    if isinstance(similar, list) and web_id in similar:
        errors.append("meta.similarTo names this web itself")

    # --- Warn: isolated nodes ---
    for node_id in node_ids:
        if node_id not in connected_ids:
            warnings.append(f"node '{node_id}' is isolated (no edges in either direction)")

    return [f"{label}: {e}" for e in errors], [f"{label}: {w}" for w in warnings]


def validate_index(index_data: object, webs_by_id: dict[str, dict], webs_dir_label: str) -> list[str]:
    """Structural and cross-file checks for index.json. Returns errors."""
    label = f"{webs_dir_label}/index.json"
    errors: list[str] = []

    if not isinstance(index_data, dict) or not isinstance(index_data.get("webs"), list):
        return [f'{label}: must be an object with a "webs" array']

    seen_ids: set[str] = set()
    for i, entry in enumerate(index_data["webs"]):
        entry_label = f"{label}: entry #{i}"
        if not isinstance(entry, dict):
            errors.append(f"{entry_label}: must be an object")
            continue
        entry_id = entry.get("id", f"#{i}")
        entry_label = f"{label}: entry '{entry_id}'"

        missing = INDEX_ENTRY_FIELDS - entry.keys()
        extra = entry.keys() - INDEX_ENTRY_FIELDS
        if missing:
            errors.append(f"{entry_label}: missing field(s): {', '.join(sorted(missing))}")
        if extra:
            errors.append(f"{entry_label}: unknown field(s): {', '.join(sorted(extra))}")
        if missing or extra:
            continue

        if not isinstance(entry["id"], str):
            errors.append(f"{entry_label}: 'id' must be a string")
            continue
        if entry["id"] in seen_ids:
            errors.append(f"{entry_label}: duplicate id '{entry['id']}'")
        seen_ids.add(entry["id"])
        if entry["biome"] not in BIOMES:
            errors.append(f"{entry_label}: biome '{entry['biome']}' not in {sorted(BIOMES)}")
        if entry["provenance"] not in PROVENANCES:
            errors.append(
                f"{entry_label}: provenance '{entry['provenance']}' not in {sorted(PROVENANCES)}"
            )
        if not isinstance(entry["nodeCount"], int) or entry["nodeCount"] < 1:
            errors.append(f"{entry_label}: 'nodeCount' must be a positive integer")
        for coord, lo, hi in (("lat", -90.0, 90.0), ("lng", -180.0, 180.0)):
            value = entry.get(coord)
            if not isinstance(value, (int, float)) or isinstance(value, bool):
                errors.append(f"{entry_label}: '{coord}' must be a number")
            elif not lo <= value <= hi:
                errors.append(f"{entry_label}: '{coord}' {value} out of range [{lo}, {hi}]")
        for field in ("name", "location", "tagline"):
            if not isinstance(entry[field], str) or not entry[field]:
                errors.append(f"{entry_label}: '{field}' must be a non-empty string")

        # --- Cross-check the entry against the actual web file ---
        web = webs_by_id.get(entry["id"])
        if web is None:
            errors.append(
                f"{entry_label}: no valid web file '{entry['id']}.json' in {webs_dir_label}"
            )
            continue
        meta = web.get("meta", {})
        for field in ("name", "biome", "location", "provenance", "tagline"):
            if meta.get(field) != entry[field]:
                errors.append(
                    f"{entry_label}: {field} '{entry[field]}' does not match "
                    f"{entry['id']}.json meta.{field} '{meta.get(field)}'"
                )
        actual_count = len(web.get("nodes", []))
        if entry["nodeCount"] != actual_count:
            errors.append(
                f"{entry_label}: nodeCount {entry['nodeCount']} does not match "
                f"{entry['id']}.json ({actual_count} nodes)"
            )
        for coord in ("lat", "lng"):
            if entry.get(coord) != meta.get(coord):
                errors.append(
                    f"{entry_label}: {coord} '{entry.get(coord)}' does not match "
                    f"{entry['id']}.json meta.{coord} '{meta.get(coord)}'"
                )

    for web_id in webs_by_id:
        if web_id not in seen_ids:
            errors.append(
                f"{label}: web file '{web_id}.json' is not registered in the index"
            )

    return errors


def load_json(path: Path, label: str) -> tuple[object | None, str | None]:
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except json.JSONDecodeError as exc:
        return None, f"{label}: invalid JSON — {exc}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument(
        "files",
        nargs="*",
        type=Path,
        help="specific web JSON files to validate (index checks are skipped)",
    )
    parser.add_argument(
        "--webs-dir",
        type=Path,
        default=DEFAULT_WEBS_DIR,
        help=f"directory of web files + index.json (default: {DEFAULT_WEBS_DIR})",
    )
    parser.add_argument(
        "--schema",
        type=Path,
        default=DEFAULT_SCHEMA_PATH,
        help=f"path to the JSON Schema (default: {DEFAULT_SCHEMA_PATH})",
    )
    args = parser.parse_args()

    schema = load_schema(args.schema)
    all_errors: list[str] = []
    all_warnings: list[str] = []
    web_count = 0

    if args.files:
        for path in sorted(args.files):
            data, err = load_json(path, str(path))
            if err:
                all_errors.append(err)
                continue
            errors, warnings = validate_web(data, schema, str(path))
            all_errors.extend(errors)
            all_warnings.extend(warnings)
            web_count += 1
    else:
        webs_dir: Path = args.webs_dir
        label = str(webs_dir.relative_to(REPO_ROOT)) if webs_dir.is_relative_to(REPO_ROOT) else str(webs_dir)
        web_files = sorted(
            p for p in webs_dir.rglob("*.json") if p.name != "index.json"
        )

        webs_by_id: dict[str, dict] = {}
        for path in web_files:
            file_label = f"{label}/{path.relative_to(webs_dir)}"
            data, err = load_json(path, file_label)
            if err:
                all_errors.append(err)
                continue
            errors, warnings = validate_web(data, schema, file_label)
            if isinstance(data, dict) and isinstance(data.get("meta"), dict):
                meta_id = data["meta"].get("id")
                if isinstance(meta_id, str) and path.stem != meta_id:
                    errors.append(
                        f"file name '{path.name}' does not match meta.id '{meta_id}'"
                    )
            # --- Hard fail: biome folder must match meta.biome ---
            # (webs live in <biome>/<id>.json; a flat layout simply skips this)
            if (
                not errors
                and path.parent != webs_dir
                and isinstance(data, dict)
                and isinstance(data.get("meta"), dict)
                and data["meta"].get("biome") != path.parent.name
            ):
                errors.append(
                    f"file sits in biome folder '{path.parent.name}' but "
                    f"meta.biome is '{data['meta'].get('biome')}'"
                )
            all_errors.extend(errors)
            all_warnings.extend(warnings)
            web_count += 1
            # Only cross-check index entries against structurally sound webs.
            if not errors and isinstance(data, dict) and isinstance(data.get("meta"), dict):
                webs_by_id[data["meta"].get("id", path.stem)] = data

        # --- Warn: a "Similar to" tag stays hidden until the other web exists ---
        for web_id, data in webs_by_id.items():
            for other in data["meta"].get("similarTo", []):
                if other not in webs_by_id:
                    all_warnings.append(
                        f"{label}: web '{web_id}': similarTo '{other}' matches no web file, "
                        f"so the app does not show the tag"
                    )

        index_path = webs_dir / "index.json"
        if index_path.exists():
            index_data, err = load_json(index_path, f"{label}/index.json")
            if err:
                all_errors.append(err)
            else:
                all_errors.extend(validate_index(index_data, webs_by_id, label))
        else:
            print(f"{label}: no index.json — skipping index cross-checks")

    for warning in all_warnings:
        print(f"warning: {warning}")
    for error in all_errors:
        print(f"error: {error}")

    if all_errors:
        print(f"validate.py FAILED — {len(all_errors)} error(s), {len(all_warnings)} warning(s)")
        return 1
    print(f"validate.py OK — {web_count} web(s) validated, {len(all_warnings)} warning(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
