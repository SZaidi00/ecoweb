**Revisit of:** implemented/researched/greenland.md (Part B, saturation gate lapsed 2026-12-20)

# Glacier-retreat-formed fishless ponds, West Greenland — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`greenland-deglaciation-ponds`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (biome-saturation gate; per-web richness unconfirmed)` in `implemented/researched/greenland.md`.
  Source: López-Rodríguez et al. 2026 *Oikos* 2026(1):e11415, Dryad doi:10.5061/dryad.n5tb2rc81. Data access was
  "ASSUMED (strong)": `Data1.csv` = per-pond diet matrices, `Data2.zip` = per-pond edge lists.
  - Scores: data 3 · story 2 · geography 3 · cost 2 · recognition 1 = **11**.
  - Its own instruction: "If the freshwater gate changes: open `Data1.csv` and `Data2.zip` and check each pond's actual
    node count before promoting".
- **Stage 2** (`implemented/verified/greenland.md`) confirmed it record-only: 11 authors exact; Dryad record and file
  roles confirmed from metadata. Per-pond node counts were still unextracted.

**Duplicate check:** no Greenland freshwater-pond web in `data/webs/`. The Greenland hits are marine (`west-greenland-shelf`)
and tundra (`qassinnguit-glacier-foreland`), which are different systems. Not built.

## Sweep log
- Dryad API `GET https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.n5tb2rc81` → **HTTP 403 "Forbidden"** (9 B),
  both with a browser user-agent and with a plain `Accept: application/json` request. The landing page
  `https://datadryad.org/dataset/doi:10.5061/dryad.n5tb2rc81` → 403. datadryad.org is on this session's allowlist, so
  the refusal comes from Dryad's bot gate, not from the proxy. Other sweeps in this repo record the same Dryad
  behaviour. Not bypassed.
- Zenodo API `q="glacier retreat-formed fishless ponds"` → 0 records; `q="n5tb2rc81"` → 0. No mirror.
- EuropePMC `DOI:10.1002/oik.11415` → 0 hits. No PMC copy of the article or its supplement.
- GloBI was not usefully queryable for this dataset (no study citation attached to a test query).

## Candidate

### Glacier-retreat fishless ponds (16 ponds, 8 young / 8 old), West Greenland — `greenland-deglaciation-ponds`
- **Biome / Region:** freshwater (Arctic ponds) · Greenland · **Lat/Lng (approx):** 69.2, −51.0
- **Source:** López-Rodríguez, A., Jeppesen, E., Davidson, T.A., De Meester, L., González-Bergonzoni, I., Vidal, N.,
  Sommaruga, R., Özkan, K., Arndt, H., Jürgens, K. & Meerhoff, M. (2026). Ecosystem age drives food web architecture of
  glacier retreat-formed fishless ponds in Greenland. *Oikos* 2026(1): e11415. DOI 10.1002/oik.11415.
  Data: Dryad doi:10.5061/dryad.n5tb2rc81.
- **Data access:** **INACCESSIBLE (from this session)**. The deposit is public, but Dryad returns 403 to automated
  requests here. No file was opened, and per-pond node counts are still unknown.
- **Raw size:** 16 pond webs; per-web taxa and links not determined.
- **Aggregation plan:** pending. Pick a single old pond that is naturally 15–25 nodes. Do not pool ponds merely to reach
  the floor (unchanged from Stage 1).
- **Data type:** weighted (relative-abundance gut-content diet matrices) + edge lists, per metadata · **Provenance:** empirical
- **Scores:** not re-scored: hard gate "node/edge data actually obtainable" fails in this session. The previous 11 would
  stand as Tier 2 if a pond reaches ≥15 nodes.
- **Tier:** **appendix** (access; richness still unconfirmed)
- **Notes:** Tier unchanged; the reason changed from saturation to access. Upgrade path: if any old pond has ≥15 nodes
  → Tier 2 (11). With fishless ponds the top predators are invertebrates (e.g. *Lepidurus*/beetles), so the story stays 2.

## Local retry (for an agent on the owner's machine)
- **Why it failed here:** Dryad bot gate (403) on a public CC0 deposit. A normal browser session should pass legitimately.
- **Try:** https://datadryad.org/dataset/doi:10.5061/dryad.n5tb2rc81 → download `data1.csv` and the `data2` edge-list
  archive (or the whole-version ZIP).
- **Record:**
  - per-pond node and link counts;
  - which pond(s) fall in 15–25 nodes;
  - whether diet weights are per-consumer proportions summing to 1;
  - file sizes and checksums.
- Then re-run this candidate's Stage 1 score.
