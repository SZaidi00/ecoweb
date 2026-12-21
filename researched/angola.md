# Angola — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `angola` (P2)
**Verdict:** one **Tier 2** candidate (`angola-shelf-ecopath`). There are no freshwater or terrestrial leads.

**Scope:** the northern Benguela coast (the built `northern-benguela` web runs south of here), the Kwanza River,
Quiçama, the Okavango headwaters. Search box: lat −18.1 to −4.3, lon 11.6 to 24.1.

## Sweep log
- **Web of Life** (box) → **FW_003 Angola**: Angelini R. & Velho V.F. 2011, "Ecosystem structure and trophic analysis
  of Angolan fishery landings".
- **Mangal** → 1101 `angelini_2010`, the same web (dataset 77).
- **GATEWAy** (box) → 0.
- **EcoBase** (box) →
  - 509 Bongu 2005 Congo coastal lagoon (29 groups, dissemination false; already ledgered as
    `drc-coast-ecopath` in `drc-congo-basin`);
  - 500–503 and 115/263 Northern Benguela (Namibia; built).
- **Web search** (verbatim):
  `Angola Kwanza OR Cuanza river OR "Okavango headwaters" OR Quiçama OR "Mussulo" lagoon food web OR Ecopath OR "trophic" fish diet`
  → out-of-row isotope and river context only: Zambezi/Kavango isotope study (Rhodes); Kabompo thesis; TU Delft food
  web dynamics; a White Rose west-African river continuum; IRD chapters.
- **Crossref:** Angelini R. & Vaz-Velho F. 2011, *Scientia Marina* 75(2):309–319, DOI 10.3989/scimar.2011.75n2309,
  **CC BY 4.0**.

## Candidate

### angola-shelf-ecopath — Tier 2 (score 10)
- **Data:** Web of Life `get_networks.php?network_name=FW_003`, pulled this session: **28 nodes, 127 weighted links**
  (diet proportions).
- **Nodes:** phytoplankton, detritus, small and large zooplankton, macro- and middle-benthos, the shrimps *Penaeus*,
  *Parapenaeus longirostris* and *Aristeus varidens*, cephalopods, *Sardinella*, *Trachurus*, small pelagics, large
  pelagics, mesopelagics, *Merluccius*, *Dentex*, *Pseudotolithus*, Sciaenidae, Serranidae, Haemulidae, Polynemidae,
  Ariidae, demersal fish, chondrichthyans, marine birds, marine mammals, "Miscelaneous".
- **Aggregation:** 28 → about 25, by merging "Miscelaneous" and the three small demersal fish families. The
  "Miscelaneous" node needs a source check.
- **Story:** the tropical–Benguela transition shelf, with the sardinella and horse-mackerel fishery. It complements
  the built Namibian northern Benguela.
- **Scores:** data 3 (weighted; open CC BY paper) · story 2 · geography 1 (marine; adjacent to a built web) · cost 3 ·
  recognition 1 = **10**.

## Leads screened and rejected (not ledgered)
- Kwanza, Quiçama, the Okavango headwaters, the Mussulo lagoon: no food-web data found.
