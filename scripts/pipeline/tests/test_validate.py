"""Tests for scripts/pipeline/validate.py.

Fixtures live in ./fixtures (deliberately NOT in data/webs/). The broken
fixtures each violate exactly one hard-fail rule; the warnings-only fixture
must pass with exit code 0 while printing warnings.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

PIPELINE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PIPELINE_DIR))

from validate import KNOWN_EXCEPTIONS  # noqa: E402

VALIDATE_PY = PIPELINE_DIR / "validate.py"
BUILD_INDEX_PY = PIPELINE_DIR / "build_index.py"
CONVERT_PY = PIPELINE_DIR / "convert_template.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures"


def run_validate(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(VALIDATE_PY), *args],
        capture_output=True,
        text=True,
    )


def run_build_index(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(BUILD_INDEX_PY), *args],
        capture_output=True,
        text=True,
    )


def test_valid_fixture_passes() -> None:
    result = run_validate(str(FIXTURES / "valid.web.json"))
    assert result.returncode == 0, result.stdout
    assert "OK" in result.stdout


def test_26_nodes_is_rejected() -> None:
    result = run_validate(str(FIXTURES / "invalid-26-nodes.web.json"))
    assert result.returncode == 1
    assert "25-node ceiling" in result.stdout


def test_dangling_edge_reference_is_rejected() -> None:
    result = run_validate(str(FIXTURES / "invalid-dangling-edge.web.json"))
    assert result.returncode == 1
    assert "dangling reference" in result.stdout
    assert "ghost-squid" in result.stdout


def test_missing_citation_is_rejected() -> None:
    result = run_validate(str(FIXTURES / "invalid-missing-citation.web.json"))
    assert result.returncode == 1
    assert "citations" in result.stdout


def test_non_species_node_without_aggregation_statement_is_rejected() -> None:
    result = run_validate(str(FIXTURES / "invalid-missing-aggregation.web.json"))
    assert result.returncode == 1
    assert "aggregation statement" in result.stdout
    assert "phytoplankton" in result.stdout


def test_warnings_do_not_fail_the_run() -> None:
    """Isolated nodes and trophic-level inversions warn but exit 0."""
    result = run_validate(str(FIXTURES / "warnings-only.web.json"))
    assert result.returncode == 0, result.stdout
    assert "isolated" in result.stdout
    assert "trophic-level inversion" in result.stdout
    assert "warning" in result.stdout


def _validate_changed_web(tmp_path: Path, change) -> subprocess.CompletedProcess[str]:
    """Apply ``change`` to the valid fixture and validate the result."""
    web = json.loads((FIXTURES / "valid.web.json").read_text(encoding="utf-8"))
    change(web)
    path = tmp_path / f"{web['meta']['id']}.json"
    path.write_text(json.dumps(web), encoding="utf-8")
    return run_validate(str(path))


def _add_prey(web: dict, weight: float) -> None:
    web["edges"].append({"prey": "small-shark", "predator": "zooplankton", "weight": weight})


def test_zero_weight_is_rejected(tmp_path: Path) -> None:
    result = _validate_changed_web(tmp_path, lambda web: _add_prey(web, 0))
    assert result.returncode == 1
    assert "weight is 0" in result.stdout


def test_diet_above_one_whole_diet_is_rejected(tmp_path: Path) -> None:
    result = _validate_changed_web(tmp_path, lambda web: _add_prey(web, 0.9))
    assert result.returncode == 1
    assert "diet weights sum to 1.800" in result.stdout


def test_diet_sum_allows_rounding(tmp_path: Path) -> None:
    result = _validate_changed_web(tmp_path, lambda web: _add_prey(web, 0.13))
    assert result.returncode == 0, result.stdout


def test_consumer_at_trophic_level_one_is_rejected(tmp_path: Path) -> None:
    def change(web: dict) -> None:
        web["nodes"][0]["functionalRole"] = "primary-consumer"

    result = _validate_changed_web(tmp_path, change)
    assert result.returncode == 1
    assert "trophic level 1 but functionalRole" in result.stdout


@pytest.mark.parametrize(
    ("change", "fragment"),
    [
        (lambda web: web["meta"].update(dateCurated="2026-13-45"), "not a 'date'"),
        (lambda web: web["meta"].update(sourceUrl="not a URL"), "absolute HTTP(S) URL"),
        (lambda web: web["meta"].update(dataUrl="not a URL"), "meta.dataUrl must be an absolute HTTP(S) URL"),
        (lambda web: web["nodes"][0].update(trophicLevel=3), "producer has trophic level 3"),
        (
            lambda web: web["edges"].append(
                {"prey": "small-shark", "predator": "phytoplankton", "weight": 0.1}
            ),
            "producer has recorded consumer prey",
        ),
        (lambda web: web["nodes"][2]["layout"].update(y=5), "contradicts trophic bands"),
        (lambda web: web["meta"].update(citations=["   "]), "schema violation"),
    ],
)
def test_structural_rules_are_enforced(tmp_path: Path, change, fragment: str) -> None:
    result = _validate_changed_web(tmp_path, change)
    assert result.returncode == 1
    assert fragment in result.stdout


def test_reciprocal_producer_consumer_cycle_warns(tmp_path: Path) -> None:
    def change(web: dict) -> None:
        web["edges"].extend([
            {"prey": "small-shark", "predator": "phytoplankton", "qualitative": True},
            {"prey": "phytoplankton", "predator": "small-shark", "qualitative": True},
        ])

    result = _validate_changed_web(tmp_path, change)
    assert result.returncode == 0, result.stdout
    assert "reciprocal producer/consumer cycle" in result.stdout


def test_file_name_must_match_meta_id(tmp_path: Path) -> None:
    web = _copy_valid_web(tmp_path)
    wrong_path = tmp_path / "wrong-name.json"
    wrong_path.write_text(json.dumps(web), encoding="utf-8")
    _write_index(tmp_path, _entry_for(web))
    result = run_validate("--webs-dir", str(tmp_path))
    assert result.returncode == 1
    assert "does not match meta.id" in result.stdout


@pytest.mark.parametrize(
    ("note", "code"),
    [
        ("All 3 retained edges are weighted.", 1),
        ("All 2 retained edges are weighted.", 0),
        ("Read from all 5,068 links in the source.", 0),
    ],
)
def test_edge_count_in_license_note_must_match(tmp_path: Path, note: str, code: int) -> None:
    result = _validate_changed_web(tmp_path, lambda web: web["meta"].update(licenseNote=note))
    assert result.returncode == code, result.stdout


def test_every_known_exception_is_still_needed() -> None:
    """A fixed web must lose its exception, so the list cannot go stale."""
    result = run_validate()
    assert result.returncode == 0, result.stdout[-2000:]
    assert result.stdout.count("known exception") == len(KNOWN_EXCEPTIONS)


def _copy_valid_web(webs_dir: Path) -> dict:
    web = json.loads((FIXTURES / "valid.web.json").read_text(encoding="utf-8"))
    shutil.copy(FIXTURES / "valid.web.json", webs_dir / f"{web['meta']['id']}.json")
    return web


def _write_index(webs_dir: Path, entry: dict) -> None:
    (webs_dir / "index.json").write_text(json.dumps({"webs": [entry]}), encoding="utf-8")


def _entry_for(web: dict, **overrides: object) -> dict:
    entry = {
        "id": web["meta"]["id"],
        "name": web["meta"]["name"],
        "biome": web["meta"]["biome"],
        "location": web["meta"]["location"],
        "nodeCount": len(web["nodes"]),
        "provenance": web["meta"]["provenance"],
        "tagline": web["meta"]["tagline"],
        "lat": web["meta"]["lat"],
        "lng": web["meta"]["lng"],
    }
    entry.update(overrides)
    return entry


def test_matching_index_passes(tmp_path: Path) -> None:
    web = _copy_valid_web(tmp_path)
    _write_index(tmp_path, _entry_for(web))
    result = run_validate("--webs-dir", str(tmp_path))
    assert result.returncode == 0, result.stdout


@pytest.mark.parametrize(
    ("override", "fragment"),
    [
        ({"nodeCount": 99}, "nodeCount 99 does not match"),
        ({"biome": "desert"}, "biome 'desert' does not match"),
        ({"name": "Wrong Name"}, "does not match"),
        ({"tagline": "Wrong tagline"}, "tagline 'Wrong tagline' does not match"),
        ({"id": "no-such-web"}, "no valid web file 'no-such-web.json'"),
    ],
)
def test_mismatched_index_entry_is_rejected(
    tmp_path: Path, override: dict, fragment: str
) -> None:
    web = _copy_valid_web(tmp_path)
    _write_index(tmp_path, _entry_for(web, **override))
    result = run_validate("--webs-dir", str(tmp_path))
    assert result.returncode == 1
    assert fragment in result.stdout


def test_unregistered_web_file_is_rejected(tmp_path: Path) -> None:
    _copy_valid_web(tmp_path)
    _write_index(tmp_path, _entry_for({"meta": {"id": "other-web", "name": "x", "biome": "marine", "location": "y", "provenance": "empirical", "tagline": "z", "lat": 0.0, "lng": 0.0}, "nodes": [{}]}))
    result = run_validate("--webs-dir", str(tmp_path))
    assert result.returncode == 1
    assert "not registered" in result.stdout


def _set_similar_to(tmp_path: Path, ids: list[str]) -> None:
    web = _copy_valid_web(tmp_path)
    web["meta"]["similarTo"] = ids
    path = next(p for p in tmp_path.rglob("*.json") if p.name != "index.json")
    path.write_text(json.dumps(web), encoding="utf-8")
    _write_index(tmp_path, _entry_for(web))


def test_similar_to_itself_is_rejected(tmp_path: Path) -> None:
    web_id = json.loads((FIXTURES / "valid.web.json").read_text(encoding="utf-8"))["meta"]["id"]
    _set_similar_to(tmp_path, [web_id])
    result = run_validate("--webs-dir", str(tmp_path))
    assert result.returncode == 1
    assert "names this web itself" in result.stdout


def test_similar_to_unknown_web_is_a_warning(tmp_path: Path) -> None:
    _set_similar_to(tmp_path, ["no-such-web"])
    result = run_validate("--webs-dir", str(tmp_path))
    assert result.returncode == 0, result.stdout
    assert "'no-such-web' matches no web file" in result.stdout


def test_empty_webs_dir_with_empty_index_passes(tmp_path: Path) -> None:
    (tmp_path / "index.json").write_text('{"webs": []}', encoding="utf-8")
    result = run_validate("--webs-dir", str(tmp_path))
    assert result.returncode == 0, result.stdout


def test_build_index_output_validates_and_matches_meta(tmp_path: Path) -> None:
    """build_index.py generates an index that validate.py accepts and that
    carries the web's meta fields verbatim."""
    web = _copy_valid_web(tmp_path)
    build = run_build_index("--webs-dir", str(tmp_path))
    assert build.returncode == 0, build.stderr

    index = json.loads((tmp_path / "index.json").read_text(encoding="utf-8"))
    assert len(index["webs"]) == 1
    entry = index["webs"][0]
    for field in ("id", "name", "biome", "location", "provenance", "tagline", "lat", "lng"):
        assert entry[field] == web["meta"][field]
    assert entry["nodeCount"] == len(web["nodes"])

    result = run_validate("--webs-dir", str(tmp_path))
    assert result.returncode == 0, result.stdout


def test_build_index_refuses_to_overwrite_on_broken_web(tmp_path: Path) -> None:
    _copy_valid_web(tmp_path)
    (tmp_path / "broken.web.json").write_text("{not json", encoding="utf-8")
    build = run_build_index("--webs-dir", str(tmp_path))
    assert build.returncode == 1
    assert "left untouched" in build.stderr
    assert not (tmp_path / "index.json").exists()


def test_convert_template_output_is_valid(tmp_path: Path) -> None:
    """The converter skeleton must emit schema-valid JSON that validate.py accepts."""
    out = tmp_path / "converted.web.json"
    convert = subprocess.run(
        [sys.executable, str(CONVERT_PY), str(out)],
        capture_output=True,
        text=True,
    )
    assert convert.returncode == 0, convert.stderr
    result = run_validate(str(out))
    assert result.returncode == 0, result.stdout
