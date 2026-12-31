# Upper Guinea coast (Guinea, Guinea-Bissau, Sierra Leone) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `upper-guinea-coast` (P3)
**Verdict:**
- **Tier 2:** `sierra-leone-shelf-ecopath` (9) and `guinea-shelf-ewe` (9).
- **Appendix:** `guinea-coast-44-group-ecopath` (alternate) and `guinea-bissau-shelf-ecopath` (not disseminated).
- **Rejected:** `kargbo-sierra-leone-ecopath` (12 groups).
- **Not found:** nothing for the Bijagós, the Sierra Leone River estuary or the Fouta Djallon freshwater systems.

**Scope:** the Bijagós Archipelago, the Sierra Leone River estuary and the Fouta Djallon. `sene-gambian-shelf` and `senegal-bamboung-mpa` are built nearby.
**Search box:** lat 6.5 to 12.7, lon −17 to −10.

## Sweep log
- **`geo.py 6.5 12.7 -17 -10 "Guinea,Bissau,Bijag,Sierra Leone,Conakry,Freetown,Fouta,Casamance,Rio Grande"`:**
  - **EcoBase:**
    - 646, Guinea (Guénette & Diallo 2004 addendum), 44 groups.
    - 725/726, Guinea 2004/1985 (Gascuel, Guénette, Diallo & Sidibé 2009), 35 groups.
    - 57, Guinea-Bissau 1990 (Amorim et al.), 32 groups, not disseminated.
    - 135/136/137, Sierra Leone 1964/1978/1990 (Heymans & Vakily 2004), 44 groups.
    - 512, Kargbo 2005, Sierra Leone, 12 groups, not disseminated.
    - Also present: 28/29 Central Atlantic, 118 Northwest Africa (both ocean-scale) and 133 Senegambia (built).
  - **Mangal:** only 1673 (a Papua New Guinea frugivory network, a false hit on "Guinea").
  - **Web of Life, GATEWAy:** nothing.
- **EcoBase diet checks** (proportion + import ≈ 1): 725, 135 and 137 have no group off by more than 0.02.
- **Web search** (verbatim):
  `Bijagós OR "Sierra Leone River estuary" OR "Fouta Djallon" OR "Guinea-Bissau" food web trophic network Ecopath diet estuary mangrove`
  → Bijagós macrozoobenthos and nursery papers (no web); a Guinea-Bissau mangrove stable-isotope study (isotope-only, so rejected under precedent); the Sine Saloum Ecopath (Senegal, outside this row). Nothing for the Sierra Leone River or Fouta Djallon.

## Tier 2

### sierra-leone-shelf-ecopath — Tier 2 (score 9)
- **Source:** Heymans J.J., Vakily J.M. 2004. Structure and dynamics of the marine ecosystem off Sierra Leone for three
  time periods: 1964, 1978, 1990. Pp. 160–169 in Palomares M.L.D., Pauly D. (eds) *West African marine ecosystems:
  models and fisheries impacts*. Fisheries Centre Research Reports (volume/issue to confirm). EcoBase **135** (1964), **136** (1978) and **137** (1990).
- **Read (EcoBase):** **44 groups**, with 406 links in 1964 and 416 in 1990.
  - Groups include baleen whales, coastal and deep sharks and rays, large tuna, groupers, croakers, the giant, lesser and royal African threadfins, bongo shad, sardinellas, catfish, cephalopods, crustaceans, zooplankton, benthos, primary producers and detritus.
  - Diets are clean.
- **Aggregation:** 44 → about 22, merging the size-class splits. Moderate effort.
- **Story:** three snapshots of a West African shelf across 26 years of fishing expansion.
- **Scores:** data 3 · story 2 · geography 1 · cost 2 · recognition 1 = **9**.

### guinea-shelf-ewe — Tier 2 (score 9)
- **Source:** Gascuel D., Guénette S., Diallo I., Sidibé A. 2009. Impact de la pêche sur l'écosystème marin de Guinée — Modélisation EwE 1985/2005. Fisheries Centre Research Reports (volume to confirm). EcoBase **726** (1985) and **725** (2004).
- **Read (EcoBase):** **35 groups**, with 400 links (1985) and 399 links (2004).
  - Groups include dolphins, whales, turtles, sea birds, sharks, rays, barracudas, the giant, lesser and royal threadfins, bobo croaker, *Ethmalosa*, *Sardinella*, sea catfish, cephalopods, crustacea, zooplankton, benthos, primary producers and detritus.
  - 725 diets are clean.
- **Story:** a before/after fishing-impact pair. It overlaps the Sierra Leone model in groups and theme, so build at most one of the two.
- **Scores:** data 3 · story 2 · geography 1 · cost 2 (35 → ~22) · recognition 1 = **9**.

## Appendix
- **guinea-coast-44-group-ecopath:** EcoBase 646, Guénette & Diallo 2004 (addendum), 1998, 44 groups (French names). An alternate of `guinea-shelf-ewe`.
- **guinea-bissau-shelf-ecopath** (access):
  - **Source:** EcoBase 57, Amorim P. et al., Guinea-Bissau 1990, 32 groups.
  - **Status:** not disseminated, and the source volume was not opened.

## Rejected
- **kargbo-sierra-leone-ecopath:** EcoBase 512, 12 groups, below 15.
- **Guinea-Bissau mangrove isotope study:** isotope-only. Not ledgered.
