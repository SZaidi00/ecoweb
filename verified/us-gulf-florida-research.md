# US Gulf coast & Florida (★ approved §9) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `us-gulf-florida` (P3, pre-approved)
**Verdict:**
- **Tier 1:** `florida-keys-mangrove-island-webs` (13).
- **Tier 2:**
  - `florida-bay-ewe` (11)
  - `st-marks-seagrass-web` (10)
  - `looe-key-reef-ecopath` (10)
  - `crystal-river-power-plant-web` (9)
  - `apalachicola-bay-ewe` (8)
- **Appendix:**
  - `tampa-bay-ewe` (size)
  - `west-florida-shelf-ewe` (size)
  - `mississippi-delta-ewe` (size)
  - `northern-gulf-of-mexico-ewe` (size)
  - `gulf-of-mexico-1950-ewe` (alternate)
  - `barataria-bay-ewe` (unseen)

**Scope:** the Florida Bay network (B4 lead), Crystal River, St Marks seagrass, Tampa Bay, Mobile Bay, Galveston Bay, Apalachicola and the Mississippi delta.
- `weeks-bay` is in the ledger (appendix, provenance).
- The cypress wetland is built.
- `chassahowitzka-spring-river-ecopath` is ledgered from `us-southeast-inland`.

**Search box:** lat 24 to 31, lon −98 to −79.8.

## Sweep log
- **`geo.py 24 31 -98 -79.8 "Florida,Crystal River,St Marks,Tampa,Mobile,Galveston,Apalachicola,Mississippi,Louisiana,Texas,Everglades,Keys,Gulf of Mexico,Biscayne,Laguna Madre,Barataria"`:**
  - **Web of Life:** FW_007 St Marks (Christian & Luczkovich 1999). FW_006 is a Mexican Gulf model, outside this row.
  - **Mangal:** 80 Crystal River (Kemp et al. 1977). The other hits are inland (Texas carrion and dung webs, Mississippi Dam 19) or Mexican, all already handled.
  - **GATEWAy:** FloridaIsland E1, E2, E3, E7 and E9 (Florida Keys mangrove islands).
  - **EcoBase:**
    - Florida Bay: 764 and 785 (Smith et al. 2020/2023).
    - Apalachicola Bay: 768 (Allen 2022) and 776 (Allen & Lewis, *Food Webs* 2024).
    - Looe Key: 269.
    - Tampa Bay: 153 (52 groups) and 729 (74 groups).
    - West Florida Shelf: 173 (59, not disseminated), 727 (70), 755 (83).
    - Mississippi River Delta: 779 (70).
    - Northern Gulf of Mexico: 740 (75) and 786 (66).
    - Gulf of Mexico: 520 (48, 1950) and 58 (15, Mexico).
    - St Marks seagrass: 149 (49, not disseminated; the same model as FW_007).
- **Counts checked:**
  - FW_007: 48 nodes, 221 weighted links.
  - Mangal 80: 15 nodes, 31 links.
  - GATEWAy: E1 210/3560, E2 59/298, E3 211/3671, E7 54/301, E9 56/361.
- **EcoBase diet checks** (proportion + import ≈ 1): 764, 269 and 768 have no group off by more than 0.02.
- **Web search** (verbatim):
  `"Mobile Bay" OR "Galveston Bay" OR "Crystal River" Ecopath OR "food web" network model trophic diet matrix estuary`
  → **nothing for Mobile Bay or Galveston Bay.** Hits:
  - the Florida Bay EwE (*Mar. Freshw. Res.*, MF20125; confirms the EcoBase 764 citation);
  - a Barataria Bay EwE vs CASM comparison;
  - NOAA Gulf-wide EwE technical documentation (78 groups);
  - a West Florida Shelf diet-matrix MLE revision (NOAA).

## Tier 1

### florida-keys-mangrove-island-webs — Tier 1 (score 13)
- **Source:** Piechnik et al. 2008, as cited in GATEWAy (co-authors from memory: Lawler & Martinez; confirm) ("Piechnik et al. (2008), Simberloff and Wilson (1969)"). The journal is *Oikos*, from memory; confirm. Underlying data: Simberloff D.S., Wilson E.O. 1969, the mangrove-island defaunation experiment (*Ecology*; confirm). GATEWAy foodwebs **FloridaIslandE1, E2, E3, E7, E9**.
- **Read (GATEWAy bundle):**
  - Small islands: E2 59/298, E7 54/301, E9 56/361.
  - Large islands: E1 210/3560, E3 211/3671.
  - Link types: predacious, parasitoid, parasitic, herbivorous, detritivorous, fungivorous.
  - **Taxa (E2):** red mangrove *Rhizophora mangle*; ants (*Crematogaster*, *Camponotus*, *Pseudomyrmex*, *Xenomyrmex*); spiders (*Hentzia*); mites; collembolans; psocids; termites (*Neotermes*); mangrove tree crab *Aratus pisonii*; *Littorina*; *Ligia*; butterflies (*Ascia*, *Phoebis*, *Phocides*); a snake (*Natrix*); red-winged blackbird, warblers, green heron, cormorant, pelican.
- **Aggregation:** about 55 → about 25 for E2, E7 or E9 by lumping mites, psocids and parasitoids. Parasitoid links can be dropped or pooled.
- **Story:** the Simberloff–Wilson island-biogeography experiment, where whole mangrove islets were fumigated and their arthropods watched recolonise.
- **Scores:** data 3 · story 3 · geography 2 (terrestrial mangrove islets) · cost 2 · recognition 3 = **13**.

## Tier 2
- **florida-bay-ewe (11):**
  - **Source:** Smith M., Chagaris D., Paperno R., Markwith S. 2020. *Mar. Freshw. Res.*, DOI 10.1071/MF20125 (title to confirm). EcoBase **764**; the 2023 *GCB* sibling is 785.
  - **Read:** **47 groups and 271 links**, diets clean. Groups include tarpon, snook, lemon and bonnethead sharks, barracuda, gray snapper, grunts, mojarras, pinfish, killifish, toadfish, lobster, octopods, caridean shrimp, mud crabs, epiphytes, macroalgae and seagrass-related detritus.
  - **Story:** a hypersaline Everglades-fed bay with seagrass die-offs (the B4 lead).
  - **Scores:** data 3 · story 3 · geo 1 · cost 2 (47 → ~25) · rec 2 = **11**.
- **st-marks-seagrass-web (10):**
  - **Source:** Christian R.R., Luczkovich J.J. 1999. Organizing and understanding a winter's seagrass foodweb network through effective trophic levels. *Ecol. Model.* (volume and pages to confirm). Web of Life **FW_007** (weighted; diet relative frequencies). EcoBase 149 is the same model, not disseminated.
  - **Read:** **48 nodes and 221 links**: *Halodule*, epiphytes, pinfish, spot, red drum, pipefish and seahorses, killifish, blue crabs, spider crabs, herbivorous ducks, gulls, raptors, fish-eating birds, and many invertebrate guilds.
  - **Scores:** data 3 · story 2 · geo 1 · cost 2 · rec 2 = **10**.
- **looe-key-reef-ecopath (10):**
  - **Source:** McCormick Venier J. 1997. Seasonal ecosystem models of the Looe Key National Marine Sanctuary, Florida (thesis; to confirm). EcoBase **269**.
  - **Read:** **20 groups and 125 links**, diets clean. Groups include large groupers, sharks and rays, sea turtles, reef carnivores and herbivores, planktivores, cephalopods, echinoderms and sessile animals.
  - **Scores:** data 3 · story 2 · geo 1 · cost 3 · rec 1 = **10**.
- **crystal-river-power-plant-web (9):**
  - **Source:** Kemp W.M., Smith W.H.B., McKellar H.N. et al. 1977. Energy cost-benefit analysis applied to power plants near Crystal River, Florida. In *Ecosystem Modeling in Theory and Practice* (Hall & Day, eds; editors from memory), Wiley, New York. Mangal **80**.
  - **Read:** **15 nodes and 31 links**: mullet, blue crabs, rays, black drum, sheepshead, trout, jack, red drum, "porpoise shark" (a single node in Mangal; meaning to confirm), small fish, juvenile penaeid shrimp, benthic invertebrates, zooplankton, producers and detritus.
  - **Story:** a power plant's thermal discharge into a Gulf salt-marsh estuary.
  - **Scores:** data 2 · story 2 · geo 1 · cost 3 · rec 1 = **9**.
- **apalachicola-bay-ewe (8):**
  - **Source:** Allen K.L. 2022 (EcoBase **768**), and Allen K.L., Lewis K.A. 2024, Future impacts of reduced freshwater inflow …, *Food Webs*, DOI 10.1016/j.fooweb.2024.e00372 (EcoBase 776).
  - **Read:** **54 groups and 569 links**, diets clean. Groups include oysters, seagrass, dolphins, large and small coastal sharks, seabirds, adult and juvenile croaker, spot, anchovy and others.
  - **Scores:** data 3 · story 2 · geo 1 · cost 1 (54, many adult/juvenile splits) · rec 1 = **8**.

## Appendix
- **tampa-bay-ewe** (size): EcoBase 153 (Walters et al. 2008, 52 groups) and 729 (Chagaris & Mahmoudi 2010, 74 groups).
- **west-florida-shelf-ewe** (size): EcoBase 727 (Chagaris et al. 2015, 70 groups), 755 (Vilas et al. 2020, 83 groups), and 173 (Okey & Mahmoudi 2002, 59 groups, not disseminated).
- **mississippi-delta-ewe** (size): EcoBase 779 (de Mutsert et al. 2017, *Ecol. Model.*), 70 groups.
- **northern-gulf-of-mexico-ewe** (size): EcoBase 740 (75 groups) and 786 (de Mutsert et al. 2025, 66 groups).
- **gulf-of-mexico-1950-ewe:** EcoBase 520 (Walters et al. 2008), 48 groups. A shelf-wide alternate.
- **barataria-bay-ewe** (unseen): a Barataria Bay (Louisiana) EwE compared with CASM, from the web search. Source and groups to locate.

## Not found
- Mobile Bay and Galveston Bay: no model found in any database or in the web search.
