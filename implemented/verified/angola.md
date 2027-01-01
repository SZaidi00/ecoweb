# Verification: Angola (Stage 2)
**Verified:** 2026-12-21 · **Verifier:** adversarial pass over `implemented/verified/angola.md`
**Stance:** default-skeptical; the single Tier 2 candidate received a citation check plus abstract/story and size-claim spot checks, and its matrix download was re-executed this session.

## Verdict table

| Candidate | Tier | Verdict | Evidence | Corrections |
|---|---|---|---|---|
| `angola-shelf-ecopath` | 2 (spot check) | **confirmed** | Angelini & Vaz-Velho (2011), *Ecosystem structure and trophic analysis of Angolan fishery landings*, **Scientia Marina 75(2):309–319**, [DOI 10.3989/scimar.2011.75n2309](https://doi.org/10.3989/scimar.2011.75n2309) — verified via Crossref (authors Ronaldo Angelini / Filomena Vaz-Velho, issued 2011-06-30, **CC BY 4.0 license confirmed**). Open full-text PDF at [scientiamarina.revistas.csic.es article 1254](https://scientiamarina.revistas.csic.es/index.php/scientiamarina/article/view/1254) fetched and read this session. Size/story claims hold: abstract and §Intro confirm the 1986 Angolan EwE model, the Angola–Benguela front (currents meet 14–17°S), Sardinella + Trachurus dominance, and the explicit comparison with the built Namibia (northern Benguela) and South Africa models. **Matrix re-obtained this session:** [Web of Life FW_003](https://www.web-of-life.es/get_networks.php?network_name=FW_003) downloads exactly **28 nodes / 127 weighted links** as claimed; prey→predator direction confirmed (e.g. Phytoplankton→Trachurus). Node list matches the paper's Dataset section verbatim — **20 fish compartments + 8 non-fish** (marine mammals, seabirds, macrobenthos, mesobenthos, large/small zooplankton, phytoplankton, detritus). Paper states "The diet matrix used is shown in Appendix" (p. 313), so the primary-source matrix location is confirmed in the open PDF. Mangal corroboration verified via API: network **1101** `angelini_2010_20100601_1101`, "Food web of the Angolan fishery landings", dataset_id **77**, polygon ~5°S–17.25°S off Angola. | None material. Three notes for Stage 3: (1) WoL node names carry source typos — "Condrichtis" (Chondrichthyes), "Miscelaneous", "Aristeu varidens" — normalize to the paper's spellings; (2) the research file's flagged "Miscelaneous source check" resolves in the paper text: Miscellaneous = *Diplodus*, *Priacanthus*, Cynoglossidae + nine other groups; (3) the sweep log's "Velho V.F." should read **Vaz-Velho F.** (the research file's own Crossref line is correct). |

## Verified matrix locations (for Stage 3)

- **angola-shelf-ecopath:** machine-readable download in hand — Web of Life `get_networks.php?network_name=FW_003` (28 nodes / 127 weighted diet links). Primary-source route: Angelini & Vaz-Velho 2011 open CC BY PDF, diet matrix in the paper's own Appendix (per p. 313); Table 1 = TL/EE/input parameters for the 28 compartments. Aggregation plan (28→~25, merge-only: Miscellaneous + small demersal families) is salmon-rule compliant; Stage 3 should also disclose that diet compositions were taken from Heymans et al. 2004 (northern Benguela) + FishBase — a source-disclosed approximation, standard Ecopath practice.

## Missed-candidate pointers

None. Sources encountered during verification belonged to the existing candidate and its Benguela-model lineage (Heymans et al. 2004; Shannon et al. 2003); no new candidate was investigated.

## Scope notes

- The single ledger row matches the research file. No `researched` or `implemented` fields were changed beyond this stage's own updates.
- Sweep-log absence claims (Kwanza, Quiçama, Okavango headwaters, Mussulo lagoon; GATEWAy 0 hits; EcoBase 500–503/115/263 being Namibian) were not independently re-run; no positive verdict depends on them.
- Tier 2 scope: the candidate is backlog, not build-next. If promoted to Tier 1 later, open the paper's appendix diet matrix and reconcile it against the WoL download before building.
