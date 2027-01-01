# Verification — Mata Atlântica & southern Brazilian coast (Stage 2 of 3)

**Verified:** 2026-12-23 · **Research file:** `implemented/researched/brazil-atlantic-coast-research.md` (moved from `implemented/verified/brazil-atlantic-coast.md`)

## Verdict table

| Candidate | Tier | Verdict | Evidence |
|---|---|---|---|
| `potreirinho-atlantic-forest-stream-web` | 2 | **confirmed** (spot check; one numeric correction) | Citation exact; Mangal 1530 live with 106 nodes / 310 interactions verbatim; interaction-type split corrected |
| `sao-paulo-tide-pool-webs` | 2 | **confirmed** (spot check; citation completed) | Title/journal guessed "from memory" at Stage 1 — confirmed exact; 18 SP pools verified as the Brazil-SP subset of the 116-pool study; per-pool node counts not printable from the paper, flagged for Stage 3 |
| `se-brazilian-bight-ewe` | appendix (local-retry) | **confirmed** (record only; local-retry resolved) | Identified as Nascimento et al. 2012, Scientia Marina 76(4):763–779; 37 groups verbatim; diet matrix printed in-article |

No rejections. No new blocked rows.

## potreirinho-atlantic-forest-stream-web

- **Citation exact.** Motta, R.L. & Uieda, V.S. (2005), "Food web structure in a tropical stream ecosystem", *Austral Ecology* 30(1):58–73, DOI 10.1111/j.1442-9993.2005.01424.x — confirmed via [Wiley](https://onlinelibrary.wiley.com/doi/full/10.1111/j.1442-9993.2005.01424.x), GloBI reference list, and AGRIS. Stage 1 noted the title was "truncated in the record" — full title confirmed verbatim.
- **Mangal 1530 live** ([API record](https://mangal.io/api/v2/network/1530)): name `motta_uieda_2005`, "Food web structure of a tropical stream (Potreirinho Creek), Itatinga district, south-eastern Brazil", point −48.6333, −23.05, public, dataset 145.
- **Size verbatim from live API:** `Content-Range` totals give **106 nodes** ✓ and **310 interactions** ✓ — exact match to the research file.
- **Correction — interaction-type split.** Live API tally over all 310 rows: **160 predation / 72 herbivory / 78 detritivore**. Research file claimed 167 predation / 75 herbivory / 68 detritivory (same 310 total; the "68 detritivory" figure matches only the first API page of 100 rows, so Stage 1 likely mis-sampled pagination — Mangal's `page` param is 0-indexed). Implementation must use the corrected split.
- Aggregation plan (106 → ~22) unaffected; matrix is qualitative (typed links, no weights).

## sao-paulo-tide-pool-webs

- **Citation completed and confirmed.** Mendonça V., Madeira C., Dias M., Vermandele F., Archambault P., Dissanayake A., Canning-Clode J., Flores A.A.V., Silva A. & Vinagre C. (2018), "What's in a tide pool? Just as much food web network complexity as in large open ecosystems", *PLOS ONE* 13(7):e0200066, DOI 10.1371/journal.pone.0200066 ([PMC6033428](https://pmc.ncbi.nlm.nih.gov/articles/PMC6033428/)). Stage 1's memory-guess of title and journal both exact.
- **Geography confirmed.** 18 Brazil-SP pools = sites at São Sebastião (23°49′26″S 45°25′38″W) and Ubatuba (23°28′01″S 45°03′36″W), one of six ecoregions in the study (Canada 28, UK 8, Portugal-west coast 32, Portugal-Madeira 14, Brazil-SP 18, Brazil-CE 16 = 116 pools).
- **Size claims — abstract-level sanity only.** Paper Table 1 reports Brazil-SP webs at **10–26 trophic species per pool** (L/S 3.0–7.0; niche-model fit 73–88% study-wide, matching the sweep's "73–88%" abstract claim). The research file's GATEWAy-level counts (11–31 nodes; CGP3 31/103, PGSBP2 29/94, BP1 28/91; 916 edges total) are **not printed in the paper** (webs were compiled from literature diets, S1 Text refs) and could not be cross-checked at spot-check level — Stage 3 must re-derive per-pool node/link counts from the GATEWAy bundle itself. Ranges are mutually consistent (taxa ≥ trophic species), so the claim stands pending Stage-3 recount.
- **Story/geography scoring unaffected.** Marine-saturation caveat for the SP coast applies as scored (geo 1).

## se-brazilian-bight-ewe (appendix; local-retry resolved)

- **Resolved via local retry:** the first URL in the research file (`.../article/download/1394/1498/1473`) **is** the SE Brazilian Bight model: Nascimento M.C., Velasco G., Okey T.A., Christensen V. & Amaral A.C.Z. (2012), "Trophic model of the outer continental shelf and upper slope demersal community of the southeastern Brazilian Bight", *Scientia Marina* 76(4):763–779, DOI 10.3989/scimar.03359.26A (author's [GEOMAR list](https://www.geomar.de/en/mnascimento); [article page](https://scientiamarina.revistas.csic.es/index.php/scientiamarina/article/view/1394/0)). Correction to Stage 1's guess: authors are **Nascimento et al.**, not "Gasalla & Rossi-Wongtschowski or a later model" (Gasalla et al. 2007 is a related earlier model of the wider area, cited inside).
- **37 functional groups verbatim** ✓ (12 invertebrates, 21 fishes, 2 detritus, 1 phytoplankton), outer shelf/upper slope 100–600 m between Cabo Frio and Cabo de Santa Marta Grande, model year 2001.
- **Diet matrix is printed in-article:** Table 3 (original diet matrix) and Table 5 (modified/balanced diet matrix), with input data in Tables 2/4 — all in the open Scientia Marina PDF (accessible from this environment; no allowlist block). Machine extraction of the printed tables is garbled in places, so Stage-3 transcription would need care, but accessibility is confirmed. Also indexed on EcoBase as `Nascimento_2001_SEBrazilianBight`.
- Stays **appendix** (provisional score 7; marine biome, no plan change).

## Missed candidates

None. All six Mendonça et al. (2018) ecoregion subsets are already ledgered elsewhere: `portuguese-tide-pools` (appendix, portugal.md), `madeira-tidepool-webs` (macaronesia.md), `plymouth-rockpool-webs` (england-wales.md), `st-lawrence-tide-pool-webs` (canada-atlantic.md), `ceara-tide-pool-webs` (brazil-northeast-coast.md), `maputo-tide-pool-webs` (mozambique-coast.md). EcoBase 121 (Patos Lagoon) non-dissemination and the other "not found" systems were not re-chased (out of Stage-2 scope, no new evidence expected).

## Stage-3 notes

- **potreirinho**: qualitative typed matrix via Mangal API (`/api/v2/interaction?network_id=1530`, paginate with `offset`; 310 rows = 160 predation / 72 herbivory / 78 detritivore). Aggregating 106 → ~22 along the stream's own trophic guilds; check self-loops/within-pool links at build time.
- **tide pools**: pick one or a few SP pools from the GATEWAy bundle (largest claimed: CGP3, PGSBP2, BP1); links are literature-compiled per pool (qualitative); verify GATEWAy attribution/methodology and per-pool counts at build time. Do not aggregate pools across sites without a stated rule.
- **se-brazilian-bight**: appendix — no action.
