# Western Ghats & Kerala — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `india-western-ghats` (REGION-CANDIDATES.md, South Asia, P1)
**Verdict:** NOT BUILDABLE as swept. No candidate with obtained data. Two Kerala Ecopath leads are appendix (access),
local-retry.

**Scope:**
- **In scope:** the shola forests, Silent Valley, Periyar, the Western Ghats streams, the Vembanad/Cochin backwaters,
  Ashtamudi, and the Kerala lakes and reservoirs. Search box: lat 8 to 16, lon 73 to 78.5.
- **Covered elsewhere:** the SW India shelf is ledgered as `karnataka-arabian-sea` (Tier 1; blocked).

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords kerala, ghats, vembanad, periyar, cochin, kochi, veli, ashtamudi,
  karnataka, goa, nilgiri, silent valley, kali) → 0.
- **Mangal** → **network 101** (dataset 37, reference 39: Qasim 1970, *Some problems related to the food chain in a
  tropical estuary*, in Steele (ed.) *Marine Food Chains*, pp. 45–51). The Cochin backwater web.
  - Opened via `/node` and `/interaction`: **9 nodes, 18 links** ("basic food", detritus, benthos, zooplankton
    herbivores, prawns and shrimps, fish herbivores, fish carnivores, other carnivores, man).
  - The Yellowstone hit (1459) is keyword noise.
- **EcoBase** (box):
  - **229 Veli Lake**: 14 groups, 1980 (Aravindan 1993, ICLARM CP 26, book p. 87).
  - 147 SW coast of India: 11 groups.
  - 574 Arabian Sea: 24 groups (this is the `karnataka-arabian-sea` source).
- **Web search** (verbatim):
  - `Vembanad OR "Cochin backwaters" OR Kerala reservoir OR Ashtamudi Ecopath trophic model groups` →
    - a **Vellayani Lake** freshwater Ecopath with **17 compartments** (including fish-eating birds; ICAR ePubs, IJF);
    - a **Chalakudy River** EwE with **12 functional groups** (2020–21; *Environ. Monit. Assess.*,
      s10661-023-11501-5);
    - a **Kerala marine fishery Ecopath** (Lenfest report, Aug 2021, fisheryprogress.org: 1 mammal, 28 fish,
      15 invertebrate, 2 plant groups + detritus = **47 groups**);
    - the CMFRI 2003 SW-coast model (11 groups);
    - no Vembanad or Ashtamudi model.
  - `"Western Ghats" stream OR shola OR "Silent Valley" OR Periyar "food web" network fish invertebrates stable isotope
    diet community` →
    - Johnson & Arunachalam 2011, *Environ. Biol. Fishes* 93:51–60 (stream fish gut contents;
      DOI 10.1007/s10641-011-9889-9);
    - an eastern/central India stream isotope study;
    - Western Ghats water and carbon isotope papers.
- **Crossref:** Vellayani not resolved (an Indian journal, probably *Indian J. Fish.* on epubs.icar.org.in).
- **Hosts:** epubs.icar.org.in and fisheryprogress.org are not reachable here. The owner is unavailable to approve hosts
  overnight, so no host request was made.

## Leads screened and rejected
- **Cochin backwater web** (Mangal 101; Qasim 1970): **9 nodes.** **Rejected (9 < 15).**
- **Veli Lake ECOPATH II** (EcoBase 229): **14 groups.** **Rejected (14 < 15).**
- **SW coast of India 1994** (EcoBase 147): 11 groups. **Rejected (11 < 15).**
- **Chalakudy River EwE:** **12 groups.** **Rejected (12 < 15).**
- **Western Ghats stream fish diets** (Johnson & Arunachalam 2011): fish × food categories for one stream assemblage;
  Springer paywall. **Rejected (partial fish subweb; inaccessible).**
- **Shola, Silent Valley, Periyar (terrestrial):** no web found. **No lead.**

## Appendix leads

### Vellayani Lake Ecopath — `vellayani-lake-ecopath`
- Freshwater lake near Thiruvananthapuram, Kerala. **17 compartments** (per the search snippet), including fish-eating
  birds.
- **Data access:** INACCESSIBLE here (local-retry). Source not yet resolved to a citation.
- **Provisional scores (unverified):** data 1, story 2, geography 3, cost 2, recognition 1 = 9.
- **Recorded tier:** **appendix (access), local-retry.**

### Kerala marine fishery Ecopath (Lenfest 2021) — `kerala-shelf-ecopath`
- 47 groups; grey literature (a project report). Marine (34 built), and it overlaps the adjacent `karnataka-arabian-sea`
  (Tier 1, blocked).
- **Data access:** INACCESSIBLE here (local-retry).
- **Recorded tier:** **appendix (marine saturation; overlap with karnataka-arabian-sea; grey literature).** Worth
  checking only as a substitute if `karnataka-arabian-sea` stays blocked.

## Local retry
- Vellayani: https://epubs.icar.org.in/index.php/IJF/article/download/88300/42316/278653 and
  …/177215/66883/536507 (check which is Vellayani). Record the citation, group count, diet table, and file size and
  sha256.
- Kerala Lenfest report: https://fisheryprogress.org/sites/default/files/documents_actions/Ecopath%20model%20Kerala%20Lenfest%20Report%20Aug2021_2.pdf
  (does it include a diet matrix?).
