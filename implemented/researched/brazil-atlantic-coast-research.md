# Mata Atlântica & southern Brazilian coast — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `brazil-atlantic-coast` (P2)

**Verdict:**
- **Tier 2:** `potreirinho-atlantic-forest-stream-web` and `sao-paulo-tide-pool-webs`.
- **Appendix:** `se-brazilian-bight-ewe` (local-retry).
- **Not found:** no Ecopath was obtainable for Patos Lagoon, Cananéia or Guanabara. EcoBase 121 (Patos) is not disseminated.

**Scope:** Patos Lagoon, Cananéia, Guanabara Bay and the Atlantic-forest terrestrial systems. `atlantic-rainforest-streams` is in Part B.

**Search box:** lat −33.8 to −12, lon −55 to −34.

## Sweep log
- **Web of Life and Mangal:** the in-box food webs are inland Paraná-basin models, already built or ledgered:
  - Angelini FW_001, FW_002, FW_004 and FW_009/010;
  - Mangal 1444–1448 and 1563–1565.
- **Mangal, new:** 1530, Motta & Uieda 2005, Potreirinho Creek.
  - Also present: 15, 928, 929, 953 and 954, which are frugivory and pollination networks. Mutualism only, so rejected and not ledgered.
- **GATEWAy:** 18 São Paulo tide-pool webs (AP1–4, BP1–3, CGP1–3, FP1, PGSBP1–2, PGUBP1–4, SP1).
  - All are cited "Mendonca et al. (2018)" in the bundle.
  - Methodology field is empty; 916 edges in total.
- **EcoBase:**
  - Not disseminated: 121 Patos lagoon (24 groups), 481 São Sebastião channel, 140 South Brazil Bight, 498 S. Brazil shelf, 430 E. Brazil.
  - 664 Southern Brazil: 13 groups, below the floor.
  - 568 Barra del Chuy: Uruguay, so it goes to `uruguay`.
  - Out of scope (NE coast or inland): 189 North Brazil, 743 Sirinhaém, 744 Sítios Novos, 757 Tapajós and 758 Rocas.
- **Web search** (verbatim):
  `Ecopath "Patos Lagoon" OR "Lagoa dos Patos" OR "Guanabara Bay" OR Cananéia OR "Paranaguá" OR "Baía de Sepetiba" trophic model functional groups diet composition`
  - Hits for NE Brazil: Santa Cruz Channel, Sirinhaém and Pacoti estuaries. These are out of scope.
  - A **Southeastern Brazilian Bight demersal shelf/upper-slope EwE (37 groups)**, probably *Scientia Marina*. Its host is blocked by the allowlist.
  - Nothing for Patos, Guanabara, Cananéia, Paranaguá or Sepetiba.

## Tier 2
- **potreirinho-atlantic-forest-stream-web (10):**
  - **Source:** Motta R.L., Uieda V.S. 2005. Food web structure in a tropical stream ecosystem. *Austral Ecology* 30(1):58–73.
    DOI 10.1111/j.1442-9993.2005.01424.x. The title is truncated in the record; confirm it.
  - **Data:** Mangal 1530, Potreirinho Creek, Itatinga, São Paulo.
  - **Read:** **106 nodes and 310 links**: 167 predation, 75 herbivory, 68 detritivory.
  - **Scores:** data 3 · story 2 · geography 2 (Atlantic-forest stream) · cost 2 (106 → ~22) · recognition 1 = **10**.
- **sao-paulo-tide-pool-webs (10):**
  - **Source:** Mendonça V. et al. 2018. Probably *PLOS ONE*, "What's in a tide pool? Just as much food web network complexity as in large open ecosystems". The title and journal are from memory; confirm at verification.
  - **Data:** GATEWAy, 18 webs.
  - **Read:** **11–31 nodes per pool**. The largest are CGP3 (31 nodes, 103 links), PGSBP2 (29, 94) and BP1 (28, 91).
  - **Relation:** a sister set of `madeira-tidepool-webs` (same study).
  - **Scores:** data 3 · story 2 · geo 1 · cost 3 · rec 1 = **10**.

## Appendix
- **se-brazilian-bight-ewe** (local-retry; scientiamarina.revistas.csic.es is blocked by the allowlist).
  - A demersal shelf and upper-slope EwE of the Southeastern Brazilian Bight, 37 functional groups.
  - The authors and year are not confirmed. It may be Gasalla & Rossi-Wongtschowski or a later model.
  - Provisional score: data 1 · story 2 · geo 1 · cost 2 · rec 1 = **7**.

## Local retry
- `https://scientiamarina.revistas.csic.es/index.php/scientiamarina/article/download/1394/1498/1473` and `.../1005/1046/1024`:
  identify which one is the SE Brazilian Bight model, and check its diet table.

## Not found
- Patos Lagoon (EcoBase 121 is withheld), Guanabara Bay, Cananéia, Paranaguá, Sepetiba, and the Atlantic-forest terrestrial webs (no matrix).
