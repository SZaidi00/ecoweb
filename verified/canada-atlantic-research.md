# Atlantic Canada — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `canada-atlantic` (P3)
**Verdict:**
- **Tier 2:**
  - `eastern-scotian-shelf-ecopath` (11)
  - `newfoundland-shelf-ecopath` (11)
  - `northern-gulf-st-lawrence-ecopath` (10)
  - `st-lawrence-tide-pool-webs` (10)
- **Appendix:**
  - `southern-gulf-st-lawrence-ecopath` (alternate)
  - `newfoundland-50-group-ecopath` (size)
  - `newfoundland-labrador-2018-ewe` (alternate)
- **Not found:** nothing for the Bay of Fundy or Sable Island.

**Scope:** the Bay of Fundy, Gulf of St. Lawrence, Newfoundland & Labrador shelf, Scotian Shelf and Sable Island.
**Search box:** lat 42 to 53, lon −70 to −50.

## Sweep log
- **`geo.py 42 53 -70 -50 "Fundy,St. Lawrence,Scotian,Newfoundland,Grand Bank,Labrador,Nova Scotia,Gaspé,Magdalen,Prince Edward"`:**
  - **EcoBase:**
    - Eastern Scotian Shelf: 40/41 (Bundy 2004; 1980/1995; 39 groups).
    - Grand Banks / Newfoundland: 655 (Bundy 2002; 31 groups), 105/107/108 (Heymans 2003; 50 groups), 518 (Ainsworth & Sumaila 2005; 50), 201 (1450 AD; not disseminated).
    - Wudrick 2018 comparison: 781 NL shelf (42 groups) and 782 Grand Banks (45).
    - Northern Gulf of St. Lawrence: 116 (Morissette et al. 2003; mid-1980s) and 462 (Savenkoff et al.; 1990s); 32 groups each.
    - Southern Gulf of St. Lawrence: 145 (Savenkoff et al. 2004; 30 groups); 146 not disseminated.
    - Off-row: US Gulf of Maine and Georges Bank (handled in `us-atlantic-estuaries`), North Atlantic 111/112, Alosine 748/749.
  - **GATEWAy:** 28 St. Lawrence estuary tide-pool webs near 48.5 °N, 68.2–68.5 °W (pools PP1–PP2 and SF1–SF2, I/M series), 10–27 nodes. All cited "Mendonca et al. (2018)". Links: 1107 herbivorous, 344 predacious.
  - **Mangal:** only off-row hits (a New Brunswick pollination network; Maine rocky shores, already rejected).
  - **Web of Life:** only FW_011 (Maine, already ledgered).
- **EcoBase diet checks** (proportion + import ≈ 1): 40, 41, 655, 116 and 145 have no group off by more than 0.02.
- **Web search** (verbatim):
  `"Bay of Fundy" OR "Sable Island" OR "Minas Basin" food web OR Ecopath OR "trophic model" diet matrix intertidal`
  → no Fundy or Sable Island model. Hits:
  - upper-Fundy mudflat top-down/bottom-up statistics (PMC4720360; not a web);
  - a semipalmated sandpiper DNA-diet thesis (a single predator's diet);
  - an invertebrate isotope/trace-element study (isotope-only).

## Tier 2
- **eastern-scotian-shelf-ecopath (11):**
  - **Source:** Bundy A. 2004. Mass balance models of the eastern Scotian Shelf before and after the cod collapse and other ecosystem changes. *Can. Tech. Rep. Fish. Aquat. Sci.* (number to confirm). EcoBase **40** (1980) and **41** (1995).
  - **Read:** **39 groups**, with 465 links (1980) and 473 (1995). Diets clean.
  - **Groups:** cod (>40 cm and juvenile), haddock, pollock, silver hake, redfish, halibut, plaice, flounders, skates, dogfish, capelin, sand lance, mackerel, grey seals, cetaceans, seabirds, shrimp, crabs, squid and others.
  - **Story:** the cod collapse and the rise of grey seals, as a before/after pair.
  - **Scores:** data 3 · story 3 · geo 1 · cost 2 (39 → ~25) · rec 2 = **11**.
- **newfoundland-shelf-ecopath (11):**
  - **Source:** Bundy A. 2002. Adaptation of a Newfoundland-Labrador Ecopath model for 1985–1987 in statistical area 2J3KLNO to the area 2J3KL. Pp. 13–21 in Pitcher et al. (eds), *Information supporting past and present ecosystem models of Northern British Columbia and the Newfoundland shelf*. Fisheries Centre Research Reports (volume to confirm). EcoBase **655**.
  - **Read:** **31 groups and 278 links**, diets clean. Groups include cod (≤35 and >35 cm), Greenland halibut, American plaice, redfish, Arctic cod, capelin, sand lance, harp and hooded seals, whales, seabirds, shrimp and large crustacea.
  - **Story:** the Grand Banks just before the 1992 cod moratorium.
  - **Scores:** data 3 · story 3 · geo 1 · cost 3 · rec 1 = **11**.
- **northern-gulf-st-lawrence-ecopath (10):**
  - **Source:** Morissette L., Despatie S.-P., Savenkoff C., Hammill M.O., Bourdages H., Chabot D. 2003. Data gathering and input parameters to construct ecosystem models for the northern Gulf of St. Lawrence (mid-1980's). *Can. Tech. Rep. Fish. Aquat. Sci.* EcoBase **116** (1985). EcoBase 462 is the 1990s model (Savenkoff et al.).
  - **Read:** **32 groups and 277 links**, diets clean. Groups include harp, hooded, harbour and grey seals, cetaceans, large and small cod, Greenland halibut, redfish, capelin, Arctic cod and seabirds.
  - **Scores:** data 3 · story 2 · geo 1 · cost 3 · rec 1 = **10**.
- **st-lawrence-tide-pool-webs (10):**
  - **Source:** Mendonça V. et al. 2018 (the same multi-region tide-pool study as `sao-paulo-tide-pool-webs` and `maputo-tide-pool-webs`). GATEWAy, 28 pools.
  - **Read:** 10–27 nodes per pool. PP1I1 has 27 nodes: *Mytilus*, *Littorina* ×3, *Testudinalia*, *Cancer irroratus*, green urchin *Strongylocentrotus droebachiensis*, *Gammarus*, polychaetes, *Fucus*, *Alaria*, *Saccharina* and coralline crusts.
  - **Story:** a cold-water sister to the tropical tide-pool sets.
  - **Scores:** data 3 · story 2 · geo 1 · cost 3 · rec 1 = **10**.

## Appendix
- **southern-gulf-st-lawrence-ecopath:** EcoBase 145 (Savenkoff et al. 2004; mid-1980s), 30 groups and 234 links, diets clean. An alternate of the northern Gulf model.
- **newfoundland-50-group-ecopath** (size): EcoBase 105/107/108 (Heymans 2003; 1900, 1980 and 1990) and 518 (Ainsworth & Sumaila 2005), 50 groups.
- **newfoundland-labrador-2018-ewe:** EcoBase 781/782 (Wudrick; DOI 10.48336/EFGN-DN40), 42–45 groups. An alternate.
