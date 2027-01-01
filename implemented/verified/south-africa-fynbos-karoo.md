# Verification — South Africa: Western & Northern Cape (fynbos / Karoo sweep)

**Stage:** 2 of 3 · **Verified:** 2026-12-24
**Consumed research:** `implemented/researched/south-africa-fynbos-karoo-research.md` (originally `implemented/verified/south-africa-fynbos-karoo.md`)
**Ledger row:** `south-africa-fynbos-karoo` Part D (P2) — sweep produced **1 Tier 2** candidate, no fynbos/Karoo terrestrial webs. No Tier 1 candidates exist.

## Verdict table

| Candidate | Tier (score) | Verdict | Evidence | Corrections |
|---|---|---|---|---|
| `cape-sandy-beach-web` | 2 (10) | **corrected** — real citation, live Mangal matrix exact on raw counts, buildable as a 23-node qualitative web; story details and Mangal fidelity caveats corrected. Tier 2, score 10 stands. | Brown A.C. (1964), "Food relationships on the intertidal sandy beaches of the Cape Peninsula", *S. Afr. J. Sci.* **60(2):35–41** — confirmed exact via Sabinet TOC for vol. 60 no. 2 (`https://journals.co.za/toc/sajsci/60/2`) and multiple independent citing papers. Handle `https://hdl.handle.net/10520/AJA00382353_1153` resolves (302 → `https://www.journals.co.za/doi/abs/10.10520/AJA00382353_1153`); Sabinet blocks scripted PDF download with Cloudflare 403. **Matrix verified live in Mangal API v2** (dataset **137** `brown_1964`, network **1521**, `ref_id` **136**): `/api/v2/node?network_id=1521&count=1000` → `Content-Range: items 0-22/23` (**23 nodes**); `/api/v2/interaction?network_id=1521&count=10000` → `Content-Range: items 0-39/40` (**40 links**: 21 `predation`, 19 `detritivore` — exact match to Stage 1). All links `value: 1` (`attribute.name: presence/absence`), `direction: directed`, `method: field observation`, **0 self-loops, 0 isolated nodes**. `all_interactions: false` confirmed on network; `data_url` is `https://globalwebdb.com/` (GlobalWebDB import). Fig. 1 caption and key diet passages verified verbatim from Brown's indexed PDF text (see below). | (1) `10.10520/AJA00382353_1153` is a **Handle ID, not a Crossref-registered DOI** — `doi.org` and Crossref return 404/not found; cite the handle URL, never `https://doi.org/...`. (2) Brown's Fig. 1 mixes **solid (observed/well-authenticated) and broken (inferred/probable) arrows**, which Mangal flattens into identical `value=1`, `method: field observation` rows — Mangal's uniform method label is wrong for inferred links. (3) `Organic macrodebris` is **mixed animal carrion + plant/wrack debris**, not just "kelp wrack". (4) Story claim **"first sandy-beach web" is unsupported** (Pearse et al. 1942 preceded it as first qualitative whole-beach attempt); jellyfish is **not a node** in the web, so the "Bullia scavenges stranded jellyfish" beat is not in the matrix. (5) `Nematode worms` is a 0-predator top node and `Nematode worms → Cumacea` is ecologically backwards/contradicts Brown's Cumacea text — likely GlobalWebDB digitization defect. |

## Verified matrix location (Stage 3 source of truth)

Mangal API v2 live (singular endpoints; always pass `count=` so nothing truncates):
- Network: `https://mangal.io/api/v2/network/1521` — `name: brown_1964`, `dataset_id: 137`, `all_interactions: false`, `geom` Point `[18.472200925094, -34.227648126511]` (lon, lat → **map pin lat −34.2276, lng 18.4722**, Cape Peninsula / False Bay shore, inside the sweep box).
- Nodes: `https://mangal.io/api/v2/node?network_id=1521&count=1000` (23 nodes, Mangal ids 25505–25527; map by `id`, never array order).
- Interactions: `https://mangal.io/api/v2/interaction?network_id=1521&count=10000` (40 rows).
- Reference: `https://mangal.io/api/v2/reference/136` — BibTeX exact title/volume/pages/year; `doi: null`; `paper_url: https://hdl.handle.net/10520/AJA00382353_1153`; `data_url: https://globalwebdb.com/`.

Full verified adjacency (`consumer → resource`, `node_from` = consumer, `node_to` = resource; all `value=1` binary):

- **Detritus** (eaten by 11): Gastrosaccus, Callianassa, Donax, Bacteria, Cumacea, Turbellaria, Nemertea, Bathyporeia, Protozoa, Sedentary polychaeta, Nematode worms.
- **Organic macrodebris** (eaten by 8): Bacteria, Nemertea, Bullia, Talorchestia, Errant polychaeta, Larus, Isopods, Ovalipes.
- **Bacteria** → Protozoa (`predation`).
- **Bathyporeia** → Isopods, Curlew sandpiper.
- **Protozoa** → Sedentary polychaeta, Nematode worms.
- **Nemertea, Turbellaria, Gastrosaccus, Callianassa, Donax, Talorchestia** (eaten_by, respectively): Curlew sandpiper; Sedentary polychaeta; Predatory fishes; Predatory fishes; Predatory fishes; Predatory fishes.
- **Isopods** → Curlew sandpiper, Sanderling.
- **Cumacea** → Sedentary polychaeta, **Nematode worms** *(suspect link — see below)*.
- **Sedentary polychaeta** → Predatory fishes (and `Sedentary polychaeta` consumes Protozoa, Detritus, Cumacea, Turbellaria).
- **Errant polychaeta** → Curlew sandpiper, Sanderling, Ovalipes.
- **Bullia** → Elasmobranch fishes.
- **Ovalipes** → Elasmobranch fishes.
- **0 outgoing links (sinks/top nodes in Mangal):** Larus (only 1 resource: Organic macrodebris), Curlew sandpiper (4 prey), Sanderling (2 prey), Nematode worms (3 resources, incl. Cumacea), Elasmobranch fishes (2 prey), Predatory fishes (5 prey).

## Verbatim passages from Brown 1964 (verified via indexed Sabinet PDF text; OCR spelling normalized)

- Fig. 1 caption: *"Scheme of food-relationships [on] Cape Peninsula beaches. Unbroken arrows show observed [OCR: obHrved] or well-authenticated relationships. Broken arrows indicate inferred or probable relationships."*
- Text on Fig. 1: *"...the diagram has of necessity been oversimplified. The figure includes one very important aspect which has not yet been mentioned and which, in fact, has been completely ignored by most previous authors. It is that sandy beaches are 'great digestive and incubating systems'. Bacteria break down organic remains and continually supply the ocean with phosphates..."*
- On gulls: *"Gulls such as Larus dominicanus and L. hortlaubii do commonly feed on the intertidal beach but only on organic macro-debris of an animal nature..."*
- On scavengers: *"...sandy-beach scavengers such as Bullia and Eurydice..."*
- On Cumacea: *"Our sandy-beach Cumacea feed in the manner described by Foxon, rolling sand-grains between their mouth-parts while removing..."* — i.e. Cumacea are **deposit feeders**, consistent with `Cumacea → Detritus` and inconsistent with Cumacea being nematode prey on ecological grounds.

## Stage 3 build rules and corrections

1. **Edges are 100% `qualitative: true`** — all `value=1` presence/absence; never invent weights. Raw **23 nodes** is already inside the **15–25** hard ceiling — **no aggregation is required** (Stage 1's cost 3 for 23 raw is right; keep species/genus/functional labels close to `original_name` with explicit `kind` and aggregation statements on non-species/pooled labels such as Detritus, Organic macrodebris, Bacteria, Protozoa, Nemertea, Errant/Sedentary polychaeta, Isopods, Cumacea, Turbellaria, Predatory fishes, Elasmobranch fishes, Larus).
2. **Direction confirmed:** `node_from` = consumer → `node_to` = resource (both Detritus and Organic macrodebris have 0 outgoing links and are the sole basal resources).
3. **Do not ship the matrix uncritically as Brown's exact figure:**
   - `all_interactions: false` + Brown's own statement that the diagram is "of necessity ... oversimplified" mean missing links are not true absences. Disclose Mangal dataset 137 / network 1521 (via GlobalWebDB) as the machine-readable transcription in `licenseNote` and cite Brown (1964) with the handle URL (not a `doi.org` link).
   - Fig. 1 **mixes observed and inferred (broken) arrows**; Mangal stores no solid/broken flag and labels every row `method: field observation`. Disclose that the binary matrix includes Brown's inferred/probable relationships as well as observed ones.
   - **Probable GlobalWebDB transcription defects — never invent replacements (salmon rule):** `Nematode worms → Cumacea` (`predation`) has nematodes preying on sand-grain deposit-feeding crustaceans, and `Nematode worms` ends up with **0 predators** (an apex meiofaunal group). Omit `Nematode worms → Cumacea` (and record that omission in `licenseNote`) unless checked against an opened scan of Fig. 1 on a browser session. Do not "fix" node position by inventing a predator for nematodes. `Larus` has only its macrodebris link in Mangal — do not describe its single link as a gull's full diet; keep the node label honest (gull carrion scavenging).
   - **Ignore/coarsen Mangal `type: detritivore` tags for story:** `Larus → Organic macrodebris` and `Bullia → Organic macrodebris` are **animal-carrion scavenging** per Brown's text, not detritus-eating. All links render as `qualitative: true` anyway.
4. **Story & label corrections (use these, not Stage 1's exact wording):**
   - Drop *"It is the first sandy-beach web."* (Pearse et al. 1942 is cited in sandy-beach reviews as the first qualitative whole-beach attempt.) Frame as an **early classic (1964) sandy-beach food-relationship scheme**.
   - Better, directly sourced hero hook: Brown's own **"great digestive and incubating systems"** framing — kelp wrack/carrion (`Organic macrodebris`) and `Detritus` → `Bacteria` → `Protozoa` and infauna → shorebirds and surf fishes. Note detritus-removal cascade is a basal-subsidy story (Detritus and Organic macrodebris underpin nearly every consumer), so expect realistic collapse drama from removing macrodebris/detritus or fish prey guilds rather than a single charismatic keystone.
   - Correct node label `Organic macrodebris` ≠ "(kelp wrack)" alone: it includes **animal carrion as well as plant wrack**. Correct story *"Bullia scavenges stranded jellyfish and kelp"*: jellyfish is not a node, kelp is not a separate node, and Brown places *Bullia* among animal-carrion scavengers alongside *Eurydice*.
5. **Scores stand at 10 → Tier 2:** data 2 (binary, observed+inferred flattened, secondary DB with flagged anomalies) · story 2 · geography 2 (sandy-beach habitat is new among built webs, but biome maps to heavily represented `marine` — `index.json` has 0 beach webs and ~32 marine) · cost 3 (usable raw at 23) · recognition 1. Provenance `empirical` (single study; database-transcribed links disclosed in `licenseNote`).

## Missed candidates (pointers only)

- None discovered by this verification beyond Agent A's existing forwards (Knysna Mangal 924 → `knysna-estuary-web`, already ledgered as `researched` in `south-africa-estuaries.md`; Algoa Bay → `algoa-bay-ecopath`, already ledgered). Fynbos/Karoo terrestrial webs remain unbuilt.
