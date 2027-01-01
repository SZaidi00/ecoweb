# Verification — Tasmania & Australian Alps (Stage 2 of 3)

**Verified:** 2026-12-22 · **Research file:** `implemented/researched/aus-tasmania-alps-research.md` (originally `implemented/verified/aus-tasmania-alps.md` → `implemented/researched/aus-tasmania-alps-research.md`; archived from `verified/` at Stage 3 on 2026-12-26).

## Verdict table

| Candidate | Tier | Verdict | Evidence |
|---|---|---|---|
| `tasmanian-seamounts-ewe` | 2 | **verified (spot check; completed)** — citation real; EcoBase 407 live card verbatim: 25 groups, 1 fleet, 370 km², 1992–96; report funder string completed; "114 links" unverified (matrix unopened) | Live [EcoBase 407 registry card](https://ecobase.ecopath.org/php/protect/base_model.php?model=407); Google Books record for the report; companion Bulman PhD thesis (figshare 23236880) corroborates the system. Stage-3 matrix gate stands. |
| `tasmanian-waters-ewe` | 2 | **verified (spot check; completed)** — citation completed to *Ecol. Model.* 264:115–129, DOI 10.1016/j.ecolmodel.2012.05.008; EcoBase 703 live card verbatim: 47 groups, 16 fleets; "334 links" unverified (matrix unopened, paper paywalled) | [CSIRO publications EP123677](https://publications.csiro.au/publications/publication/PIcsiro:EP123677); ScienceDirect record S0304380012002281; live [EcoBase 703 registry card](https://ecobase.ecopath.org/php/protect/base_model.php?model=703). Stage-3 matrix gate stands. |
| `tasmanian-midslope-ewe` | appendix | **confirmed (record only; access improved)** — thesis deposit real and the full thesis PDF is directly downloadable; "tables unseen" upgraded to tables-obtainable | UTAS figshare 23236880, DOI 10.25959/23236880.v1 (published 2023-05-27); `whole_BulmanCathy2002_thesis.pdf`, 11,177,852 B, deposit md5 e92d42456c7d7705b84b4203eb1cd15c. Appendix status unchanged. |

## What was verified

### tasmanian-seamounts-ewe (Tasmanian Seamounts Marine Reserve)

- **Citation real; details completed.** Bulman C.M., Butler A.J., Condie S. (2002), *A trophodynamic model for the Tasmanian Seamounts Marine Reserve: links between pelagic and deepwater ecosystems* — Stage 1's "report details to confirm" resolved: the report is to **CSIRO Marine Research, Environment Australia and the Fisheries Research and Development Corporation** (verbatim EcoBase 407 reference string; independent Google Books record `SD0FtwAACAAJ`). Grey-literature agency report — same class as the already-shipped east-bass-strait (FRDC 2002-028) and north-west-shelf (NWSJEMS TR 9), so it passes the citability gate.
- **Size sanity confirmed.** Live EcoBase 407 card: model "Tasmanian Seamounts Marine Reserve", author Cathy Bulman, Australia, 370 km², open ocean, modelled period 1992–1996, Ecosim used; **25 Ecopath groups, 1 fleet**. Stage-1's "25 groups" is exact. "114 links" not independently verified — the diet matrix was not opened (Tier 2 = spot check); Stage-3 gate.
- **Story sanity.** Orange roughy trawling on coral-capped seamounts is the documented narrative of this system — the companion Bulman PhD thesis abstract (figshare 23236880) states orange roughy *Hoplostethus atlanticus* is dominant on the seamounts and fishing there has been intense, with oreos also fished on seamounts. Consistent with Stage 1's story claim.
- **Access note.** EcoBase card carries no diet-matrix download link and the legacy soap-client XML service now returns "File not found" (same as recorded for port-phillip-bay). The matrix must be located via the 2002 report itself (library/FRDC route) at Stage 3.

### tasmanian-waters-ewe (Tasmanian waters)

- **Citation real; completed.** Watson R.A., Nowara G.B., Tracey S.R., Fulton E.A., Bulman C.M., Edgar G.J., Barrett N.S., Lyle J.M., Frusher S.D., Buxton C.D. (2013), *Ecosystem model of Tasmanian waters explores impacts of climate-change induced changes in primary productivity*, **Ecological Modelling 264: 115–129**, DOI 10.1016/j.ecolmodel.2012.05.008 — Stage 1's "volume and pages to confirm" resolved. Confirmed independently via CSIRO publications (EP123677) and the ScienceDirect record (S0304380012002281); author order and full 10-author list match Stage 1 exactly.
- **Size sanity confirmed.** Live EcoBase 703 card: model "Tasmanian waters", authors Gabrielle Nowara and Reg Watson, Australia, 137,000 km², continental shelf, modelled period 1993–2007, Ecosim used; **47 Ecopath groups, 16 fleets**. Stage-1's "47 groups" is exact. "334 links" not independently verified (matrix unopened — Stage-3 gate).
- **Story sanity.** The climate-induced primary-productivity framing is the paper's own title; the claimed group list (abalone, rock lobster, little penguins, fur seals, dolphins, reef fishes) is plausible and consistent with the regional fauna and with the Tasmania-focus of the author team (Edgar, Barrett, Lyle, Frusher, Buxton). Consistent.
- **Access note.** No OA copy surfaced (Elsevier paywall); diet matrix unobtained at Stage 2. Stage 3 needs the matrix via library/institutional full text or an EcoBase/author data route before building.

### tasmanian-midslope-ewe (southern Tasmania mid-slope, 700–1200 m)

- **Citation exists; access improved.** Bulman, Cathy (2002), *Trophic ecology and food web modelling of mid-slope demersal fishes off southern Tasmania, Australia*, PhD thesis, University of Tasmania — deposit [UTAS figshare 23236880](https://figshare.com/articles/thesis/23236880), DOI 10.25959/23236880.v1, published 2023-05-27. The full thesis PDF (`whole_BulmanCathy2002_thesis.pdf`, 11,177,852 B, deposit md5 e92d42456c7d7705b84b4203eb1cd15c) is directly downloadable, so Stage 1's "Tables not seen" can be upgraded: the model tables are obtainable from the thesis PDF. Abstract corroborates the system (orange roughy, oreos, squalids as top predators; >9,000 stomachs from orange roughy and 23 other species across 10 cruises). Appendix status unchanged — Stage 1's tier score stands.

## Corrections to the research file

1. **tasmanian-seamounts-ewe source** → funder string completed: "Report to CSIRO Marine Research, Environment Australia and the Fisheries Research and Development Corporation" (was "report details to confirm").
2. **tasmanian-waters-ewe source** → completed to *Ecological Modelling* 264: 115–129, DOI 10.1016/j.ecolmodel.2012.05.008 (was "volume and pages to confirm").
3. **tasmanian-midslope-ewe access** → full thesis PDF openly downloadable at figshare 23236880, DOI 10.25959/23236880.v1 (was "tables unseen").

## Missed candidates

None.

## Stage-3 notes

- **tasmanian-seamounts-ewe**: 25 groups is comfortably inside the pooling range; deep-sea orange-roughy/seamount-coral story with a trawling cascade hook. Matrix must be located first — the 2002 report itself via library/FRDC routes; the EcoBase card has no download link.
- **tasmanian-waters-ewe**: 47→≤25 pooling needed; matrix not yet obtained (paper paywalled, no OA copy found). Check FRDC/CSIRO/UTAS ePrints routes or an EcoBase data-access request before building.
- **tasmanian-midslope-ewe** stays appendix (tables now obtainable but the Stage-1 tier score stands).

## Stage-3 implementation notes (2026-12-26)

- **`tasmanian-seamounts-ewe` → implemented** as `data/webs/marine/tasmanian-seamounts.json` (25 nodes, 110 weighted edges, 100% weighted, 0 isolated, `empirical`).
  - **Matrix gate closed:** the official EcoBase SOAP path is `…/EcoBase/php/webser/soap-client.php?no_model=407` (Stage 2's `File not found` came from omitting `/webser/`). On 2026-12-26 the live EcoBase host timed out on TCP connect from this machine and from three external `check-host.net` probes — server outage, not a paywall (`dissemination_allow=true`). Official SOAP XML-derived JSON was obtained from the pinned public GitHub mirror `idocarmel1/GlobalPPREstimation` commit `7b2989fa2afce05130a198f67901d94c48cf7eec` (same mirror/commit as shipped `port-phillip-bay`): `common_reference_data/ecobase/models/407_407_Tasmanian_Seamounts_Marine_Reserve_(1992).json` (sha256 `42f165e259cb1d884004e2fddf0d2ccbacee8d7809cd95d383af213e422a953f`) and `source_data/{model_diet_datas,model_datas,model_metadatas}.json`. Cross-checked 1:1 against `davtorre/AquaNet` graphml and balanced TL recursion. Full provenance in `meta.licenseNote` and on the About Sources panel.
- **Pointer for remaining candidate `tasmanian-waters-ewe` (still `verified`, not touched by Stage 3):** its 47-group matrix is also in that exact pinned mirror as `common_reference_data/ecobase/models/703_703_Tasmanian_waters_(1993).json` (`dissemination_allow=true`, 47 groups, `diet_imp` present, `source_data/model_datas.json` has balanced TLs). Watson et al. 2013 author's-copy PDF (Tables 1–5: parameters, group members, fisheries — no diet matrix in paper; Elsevier `mmc1/mmc2` return 404) is openly downloadable at `http://www.ecomarres.com/downloads/CERF.pdf` and gives Table 2 species/common-name membership lists for all 47 groups that can be cross-checked against EcoBase group names at the next Stage-3 run. Stage-2 verified file intentionally left in `verified/` because 1 actionable `verified` candidate remains.
- **`tasmanian-waters-ewe` → implemented (second Stage-3 run, 2026-12-26)** as `data/webs/marine/tasmanian-waters.json` (25 nodes, 144 weighted edges, 100% weighted, 0 isolated, `empirical`). Matrix gate closed using the pinned mirror pointer below (`703_703_Tasmanian_waters_(1993).json`, sha256 `6318f33da8d00b67852c23a7d8e853e09bb93a7dd6984375dc08a4d6999c2414`, verified object-identical to `model_diet_datas.json['703']`) cross-checked against the open author PDF `CERF.pdf` (Table 2 group Nos. 1–45 == XML `group_seq` 1–45, Table 2 No. 46 Detritus = XML #47 and XML #46 = Discards; Table 1 TLs/biomasses and Table 4 flow totals match; "334 links" = 321 off-diagonal + 13 self-loops). Full curation/omission notes in `meta.licenseNote` and About Sources panel. This was the last actionable `verified` candidate for region `aus-tasmania-alps` (`tasmanian-midslope-ewe` is appendix `confirmed (record only)`), so both region files move to `implemented/`.
