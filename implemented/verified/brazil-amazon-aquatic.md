# Verification — Amazon aquatic, Brazil (Stage 2 of 3)

**Verified:** 2026-12-23 · **Research file:** `implemented/researched/brazil-amazon-aquatic-research.md` (moved from `implemented/verified/brazil-amazon-aquatic.md`)

## Verdict table

| Candidate | Tier | Verdict | Evidence |
|---|---|---|---|
| `caete-mangrove-estuary-ecopath` | 2 | **verified (spot check; citation completed)** | Citation real and resolved; abstract verbatim confirms 19 compartments and the litter→crab→fishery story; details below. Score 11 (Tier 2) stands. |
| `madeira-river-dam-ewe` | appendix (local-retry) | **confirmed (record only)** | Citation exact; abstract verbatim confirms the pre/post Ecopath claim and the "almost half of direct relations changed sign" stat. No deep check per appendix tier. |

## What was verified — `caete-mangrove-estuary-ecopath` (Tier 2 spot check)

- **Citation completed.** Wolff M, Koch V, Isaac V (2000), *Estuarine, Coastal and Shelf Science* **50(6):789–803**, doi:[10.1006/ecss.2000.0611](https://www.sciencedirect.com/science/article/pii/S0272771400906115) — resolves. The research file flagged "title, volume and pages are from memory… confirm them": confirmed, pages 789–803.
- **EcoBase 189 is live.** The ecobase.ecopath.org model page ("North Brazil", Wolff M., 1970–1990) carries exactly this citation — the record Agent A read (19 groups / 74 diet links) is the genuine EcoBase entry for this model.
- **Size claim verbatim.** Abstract: "a trophic steady state model of **19 compartments** was constructed using the ECOPATH II software" — exact match to the 19-group claim.
- **Story sanity.** Abstract confirms: Caeté Estuary ~220 km², 200 km SE of the Amazon delta; mangrove litter is "the main primary food source… consumed directly by herbivores (principally land crabs, *Ucides cordatus*)"; the fishery sits at TL 2.1 precisely because its main resource is the crab feeding at the first trophic level, with a hinted overexploitation of *Ucides*. The research file's one-line story ("mangrove crab processes leaf litter, which fuels the estuarine fishery") is a fair lay paraphrase of that path. One nuance for Stage 3: the model finds energy flow through fish/shrimp compartments *less* important than in other mangrove estuaries — the web's interest is the direct litter→crab→fishery chain, not a multi-level trophic relay.
- **Group list consistent.** The abstract's compartments (mangroves *Rhizophora/Avicennia/Laguncularia*, land crabs, fiddler crabs *Uca* spp., fish and shrimp compartments, phytoplankton, benthic diatoms, neritic zooplankton, suspension feeders, detritus/bacteria) match the research file's group enumeration.
- **74 diet links: not re-counted** (Tier-2 scope). Agent A reports reading them on the EcoBase record with diet+import = 1 per consumer. Stage 3 must re-open EcoBase #189 and reconcile the count against the raw matrix.

## What was verified — `madeira-river-dam-ewe` (appendix, record only)

- **Citation exact.** Lima MAL, Doria CR, Carvalho AR, Angelini R (2020), "Fisheries and trophic structure of a large tropical river under impoundment", *Ecological Indicators* **113:106162**, doi:[10.1016/j.ecolind.2020.106162](https://www.sciencedirect.com/science/article/abs/pii/S1470160X20300996).
- **Central claim verbatim.** Abstract: "we compared two Ecopath models: before (pre) and after (post) the dam construction in November 2011" (periods 2010–11 vs 2012–13) and "almost one-half of direct (trophic) relations changed of signal" — exact match to the research file's "almost half of the direct trophic links changed sign".
- **Matrix unopened (local-retry stands).** The PPBio-hosted PDF (`ppbio.inpa.gov.br/sites/default/files/Lima_M_A_L_et_al_2020_Ecological_Indicators.pdf`) is live and Google-indexed but allowlist-blocked for agents. Group count and diet-table location still unconfirmed; no deep check per appendix tier.

## Corrections to the research file

1. **caete citation completed** to vol/issue/pages/DOI: *ECSS* 50(6):789–803, doi:10.1006/ecss.2000.0611 (was "title, volume and pages from memory").
2. **madeira citation completed** to full author list and locator: Lima, Doria, Carvalho & Angelini 2020, *Ecol. Indic.* 113:106162, doi:10.1016/j.ecolind.2020.106162 (was "Lima M.A.L. et al. 2020, Ecological Indicators").

## Missed candidates

None.

## Stage-3 notes

- **caete:** matrix route = EcoBase #189 (machine-readable; re-open and reconcile the 74-link count, check dissemination flag). 19 groups is ≤25, so aggregation is minimal — the curation work is story/layout, not pooling. Weighted Ecopath diet fractions expected (verify diet+import=1 per consumer as Agent A read).
- **madeira:** only actionable if the PPBio PDF is fetched (allowlist unblock or local run). Two models exist (pre/post 2011 dam); a build would pick one period — or treat before/after as a paired story, which is a human/product call. Verify group count and whether diet matrices sit in an appendix before scoring changes.
