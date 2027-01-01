# Verification — Murray–Darling Basin (and adjacent Victoria) (Stage 2 of 3)

**Verified:** 2026-12-21 · **Research file:** `implemented/verified/aus-murray-darling.md` (consumed → archived with this file as `implemented/researched/aus-murray-darling-research.md`).

## Verdict table

| Candidate | Tier | Verdict | Evidence |
|---|---|---|---|
| `coorong-ewe` | 2 (was provisional) | **corrected** — citation real, diet matrices OBTAINED; title/year wrong in Stage 1; "blocked by allowlist" did not reproduce | Goyder TR 22/11 open PDF fetched (5,053,865 B, HTTP 200); Appendix B = North Coorong diet matrix (56 groups), Appendix C = South Lagoon diet matrix (48 groups), both printed with numeric diet fractions; group list & balanced params in Tables 1/3/4. Score 10 (Tier 2) stands. |
| `lerderderg-intermittent-stream-webs` | 2 | **corrected** — citation real, Mangal webs parsed; raw size misstated | Ecol. Monogr. 64(1):1–21, DOI 10.2307/2937053 exact (JSTOR/Wiley). Mangal 1089–1096 parsed via API: actual 21–32 nodes / 46–73 interactions — Stage-1 "21–31 nodes and 50–71 links" wrong on both maxima. Interaction types predation/herbivory/detritivory/scavenging confirmed. |
| `port-phillip-bay-ewe` | 2 | **verified (spot check)** — citation real and completed; 34 groups exact; 299-link count unverified | Live EcoBase 431 registry card read verbatim: Port Phillip Bay, Fulton E.A., 34 groups, 8 fleets, 1994–95, 1,930 km², bay/fjord; reference completed to the Pitcher & Cochrane chapter (pp. 83–93). "299 links" not checked (matrix not downloaded — Stage-3 gate). |
| `east-bass-strait-ewe` | appendix | **confirmed (record only; duplicate)** — EcoBase 406 real but already implemented | Bulman et al. / EcoBase 406 (59 groups) is the model already shipped as `data/webs/marine/east-bass-strait.json` (25 nodes, 170 edges; ledger row `east-bass-strait`, Australia–Oceania sweep). Appendix row = duplicate; no action. |

## What was verified

### coorong-ewe (Coorong, Murray mouth)

- **Citation corrected.** Real report: Goldsworthy S, Baring R, Giatas G, Nitschke J, Bucater L, Ye Q (2022), *Ecosystem models to inform the development of strategies to restore a functioning South Lagoon food web in the Coorong*, Goyder Institute for Water Research Technical Report Series No. 22/11, ISSN 1839-2725 — confirmed on the [Goyder Institute reports page](https://goyderinstitute.org/reports/), an independent SA Government technical report (cdn.environment.sa.gov.au BP-Evaluation Matter 8), and the report's own cover page. Stage 1's title ("Ecosystem models to guide restoration of the Coorong food web") and unconfirmed year were wrong.
- **Accessibility claim corrected — matrix obtained, not blocked.** Stage 1 recorded goyderinstitute.org as allowlist-blocked and the diet matrices as "not seen (local-retry)". From this environment the PDF downloads directly (HTTP 200, `application/pdf`, 5,053,865 B, last-modified 2024-06-04). Resolved at Stage 2.
- **Diet matrices present.** Appendix B — Diet Matrix, North Coorong ecosystem model (56 trophic groups); Appendix C — Diet Matrix, South Lagoon ecosystem model (48 groups). Both are full printed group×group matrices with numeric diet fractions (e.g. NC Cormorants & grebes on Terns 0.0274; SL Cormorants & grebes on Terns 0.027275). Table 1 lists all groups/key taxa; Tables 3–4 give final balanced parameters (TL, B, P/B, Q/B) for both models.
- **Story claims consistent.** Hypersaline South Lagoon, loss of *Ruppia tuberosa* (Macrophytes group 47 SL) beds, waterbird/fish food-web decline, Murray-mouth Ramsar setting — all stated in the report's introduction.
- **Raw size:** NC = 56 groups, SL = 48 groups. South Lagoon drops 8 NC groups (Syngnathids, Medium zoobenthivore, Toadfishes & leatherjackets, Small medium marine pelagic zooplanktivore, Small freshwater pelagic zooplanktivore/insectivore, Medium omnivore/herbivore, Benthic decapods + one renumbering shift). Aggregation 56→≤25 is heavier pooling than any shipped web so far but follows the models' own guild architecture (waterbirds, piscivores, zoobenthivores, zooplanktivores, small demersals, bentho-pelagic crustaceans, annelids, molluscs, zooplankton, producers, detritus) — no invented resolution needed. Tier 2 score (10) unchanged; data-access risk retired.

### lerderderg-intermittent-stream-webs (Lerderderg River, Victoria)

- **Citation exact.** Closs GP & Lake PS (1994), *Spatial and Temporal Variation in the Structure of an Intermittent-Stream Food Web*, Ecological Monographs 64(1):1–21, DOI 10.2307/2937053 (JSTOR issue page + ESA/Wiley).
- **Mangal 1089–1096 parsed.** All 8 networks public under dataset 48 (`closs_1994`), Lerderderg River sites A/B/C sampled 1985-05-01, 1985-09-01, 1985-12-01, coordinates 144.281862, −37.615317 (Bacchus Marsh area, Victoria — just outside the Murray–Darling basin as Stage 1 scoped). Interaction types: predation, herbivory, detritivory, scavenging — as claimed.
- **Size corrected (measured, not quoted):** nodes 21/21/23/27/25/28/32/31, interactions 50/50/46/56/52/61/73/71. Actual range **21–32 nodes and 46–73 links**; Stage 1's "21–31 nodes and 50–71 links" is wrong on both maxima (and understates the link minimum). Two webs (1095: 32 nodes, 1096: 31) exceed the 30-node aggregation-comfort zone; 1089/1090 (21 nodes, 50 links) are usable nearly raw.
- Story (stream dries to pools each summer; web contracts and re-expands) matches the abstract-level framing of the paper and the seasonal sampling design (May → Sep → Dec 1985).

### port-phillip-bay-ewe (Port Phillip Bay, Victoria)

- **Citation real, publication details completed.** Live [EcoBase 431 registry card](https://ecobase.ecopath.org/php/protect/base_model.php?lang=&provenance=web&ident=&pass=&action=base&model=431): model "Port Phillip Bay", author Fulton E.A., Australia, 1,930 km², bay/fjord, modelled period 1994–1995, Ecosim used; **34 Ecopath groups, 8 fleets**; reference verbatim "Fulton E.A., Smith T.(2002). Ecosim Case Study: Port Phillip Bay, Australia — The Use of Ecosystem Models to Investigate Multispecies Management Strategies for Capture Fisheries. pp 83–93. In Pitcher T., Cochrane K." (Fisheries Centre book chapter; also listed in Colléter et al. 2013 FCRR 21(1) registry paper). The "34 groups" claim checks out exactly.
- **"299 links" unverified** — the diet matrix was not downloaded at Stage 2 (Tier 2 = spot check). The claimed group list (seagrass, rock lobster, snapper, calamari, scallops, mussels, marine mammals, juvenile fish) is plausible for this model but unconfirmed — Stage-3 gate alongside the usual matrix-access check (the old agrocampus soap-client service now returns "File not found"; the live registry card is readable, download route untested).

### east-bass-strait-ewe (East Bass Strait shelf)

- EcoBase 406 (Bulman et al., 59 groups, 11 fleets) confirmed real via the prior Australia–Oceania verification, and the model is **already implemented** (`data/webs/marine/east-bass-strait.json`, 25 nodes / 170 weighted edges, shipped from the FRDC 2002-028 report). This appendix row duplicates that ledger row — recorded, no further action.

## Corrections to the research file

1. **Coorong citation** → Goldsworthy S, Baring R, Giatas G, Nitschke J, Bucater L, Ye Q (2022), *Ecosystem models to inform the development of strategies to restore a functioning South Lagoon food web in the Coorong*, Goyder TR 22/11 (title and year were wrong/unconfirmed).
2. **Coorong accessibility** → goyderinstitute.org NOT blocked from this environment; diet matrices obtained (App. B NC 56-group; App. C SL 48-group). "Local retry" resolved.
3. **Lerderderg size** → Mangal API recount: 21–32 nodes and 46–73 interactions across 1089–1096 (was "21–31 nodes and 50–71 links").
4. **East Bass Strait appendix row** → already implemented as `east-bass-strait`; duplicate.

## Missed candidates

None.

## Stage-3 notes

- **coorong-ewe** is the strongest candidate here: weighted Ecopath diet matrices in an open agency report, flagship Ramsar hypersaline-lagoon restoration story, and Australia freshwater/estuary representation. Choose one model for the map (South Lagoon carries the story; North Coorong is the 56-group fuller web — decide at curation). 56→≤25 pooling plan required; balanced parameters in Tables 3–4 for TL/biomass metrics. Import rows and any dietary-import fractions per Appendix A disclosures; check house convention on diet-import handling (cf. east-bass-strait precedent).
- **lerderderg-intermittent-stream-webs**: pick a single site×date web (1089/1090 at 21 nodes/50 links need no pooling; 1095/1096 need mild pooling). Qualitative (predation/herbivory/detritivory/scavenging types; no diet weights in Mangal). Intermittent-stream story is a genuine biome/story complement.
- **port-phillip-bay-ewe**: verify the 299-link count and obtain the diet matrix via the live EcoBase route before building; 34 groups → light pooling.

## Stage-3 implementation outcome (2026-12-26)

All three actionable `verified` candidates were implemented; `east-bass-strait-ewe` remained `confirmed (record only; duplicate)` and was untouched. With no actionable `verified` rows remaining and 3 webs shipped, both region files were archived here under `implemented/verified/` and `implemented/researched/`, and the four ledger rows' file paths updated in `ECOSYSTEMS.md`.

1. **`coorong-ewe` → `implemented`**: `data/webs/estuary/coorong-south-lagoon.json` (25 nodes, 151 weighted edges, 0% qualitative, 0 isolated, empirical). Scoped to the South Lagoon model per the open curation choice in Stage-3 notes. Matrix = Appendix C of open Goyder TR 22/11 PDF (48 prey rows × 44 consumer diet columns; basal groups 45–48 have no consumer columns; Import row 49 and Total=1 row). All 44 consumer columns reconcile with Import to 0.999998–1.000002; 41/44 published Table 4 TLs reproduced within 0.05 by Import=TL1 recursion (3 high-Import birds exceed it; published TLs kept verbatim on unmerged nodes, Q-weighted means on merges). 48→25 guild pools with zero group splits; Q=B×Q/B-weighted merged diets rounded 6 dp, never renormalised; self-loops/within-pool links and external Import omitted with per-node disclosures (13 inversions documented). Production `simulateRemoval` and Chrome: removing `yelloweye-mullet` collapses Mulloway in wave 1 and Australian pelican in wave 2 (3 waves, 2 collapses); removing `macrophytes` collapses grazing waterfowl.
2. **`lerderderg-intermittent-stream-webs` → `implemented`**: `data/webs/freshwater/lerderderg-intermittent-stream.json` (21 nodes, 50 qualitative edges, 100% qualitative, 0 isolated, 0 TL inversions, empirical). Single snapshot Mangal 1089 (Site A, 1985-05-01) kept strictly 1:1. All Mangal rows are binary presence/absence observations (`node_from`=consumer, `node_to`=prey); binary links cannot supply diet weights. Abstract check via OpenAlex corrected the seasonal story: richness and predator share increase as constant streamflow lengthens (predator recolonization lag), so meta names the exact date/site rather than claiming a contracted summer pool web. DAG trophic levels computed (1, 2, 3). Removing `chironomus-larvae` collapses `paramerina-larvae`; modest detritus-removal cascades disclosed honestly.
3. **`port-phillip-bay-ewe` → `implemented`**: `data/webs/estuary/port-phillip-bay.json` (25 nodes, 164 weighted edges, 0% qualitative, 0 isolated, empirical). Live official EcoBase hosts both resolved to `194.167.76.139` and timed out on TCP 80/443 (no Wayback capture of `soap-client.php?no_model=431`); open FCRR 10(2) PDF explicitly omits consumption flows from Fig. 1 and prints no diet matrix. Obtained full matrix from the house-verified pinned mirror `idocarmel1/GlobalPPREstimation@7b2989fa2afce05130a198f67901d94c48cf7eec` (`dissemination_allow=true`; sha256 `822b3f05…d98d5`), cross-verified against Stage-2 live registry facts, 3 identical mirror copies, FCRR Table 1 habitat biomass and Fig. 1 B/P values, and exact official TL linear solve (≤1.19e-6 on all 28 non-Birds consumers). Closed Stage-2 "299 links" claim: 299 positive diet cells = 15 self-loops + 284 off-diagonal links. 34→25 pooling (5 juvenile/adult stage merges + guild merges), 0.10/0.08 zooplankton cannibalism and other self-loops and Birds' 10.52% Import omitted without renormalisation. Removing phytoplankton collapses 4 nodes across waves 1–2 (3 waves).

Verification summary: `npm run validate:data` PASS (104 webs, 0 errors; broken fixtures exit 1 and `npm run test:pipeline` 23/23 pass), `npm test` PASS (57/57), `npm run build` PASS, species index regenerated (all 71 new node occurrences indexed), and 55/55 headless-Chrome CDP E2E checks pass with 0 page/console errors across fresh browser instances. Nothing committed or pushed.
