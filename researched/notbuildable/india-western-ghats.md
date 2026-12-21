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

## Retry pass (2026-12-21)
- **Vellayani** resolved to: Bijukumar, A., Regi, S.R. & Smrithi, R. (2015). Trophic structure, interactions and
  ecosystem attributes of Vellayani Lake, Kerala, India, with special reference to fisheries. *J. Aquatic Biology &
  Fisheries* 3:63–73.
  - The copy at `www.keralamarinelife.in/Journals/Vol3-12/04 Bijukumar et al.pdf` is unreachable even though the host is
    allowed ("connect_unreachable": the host is down or not public). ICAR article 88300 returned 404.
  - Still **local-retry**.
- **ICAR IJF 177215, opened:** **PDF 1,067,608 B, 11 pp., sha256
  `1c0c335e7e5cba1efd65fee8a1bd442ca3d6289a71afc4b3764ad4b0679ca303`**.
  - Panikkar et al. 2026. Ecological sustainability assessment of the Netravathi-Gurupur estuarine ecosystem in
    south-west India. *Indian J. Fish.* 73(2):10–20, DOI 10.21077/ijf.2026.73.2.177215-02.
  - **28 groups** (Table 1: aquatic birds; 18 fish groups; crabs, mud crabs, shrimps, molluscs, insects, zoobenthos,
    zooplankton, phytoplankton, detritus).
  - **The diet matrix is not published.** Tables 1–4 are groups, basic estimates, transfer efficiencies and indicators.
  - New ledger row `netravathi-gurupur-estuary-ecopath`: **appendix (no published matrix; estuary saturation).**
- **Kerala Lenfest report, opened:** **PDF 1,512,959 B, 37 pp., sha256
  `a4aebc8afd5861ded71639a0baaba5f5dde5a3cc4d78f8d19e45a45176cfaa8d`**. "The final diet matrix used for the model is
  given in Supplementary Table", which is not in the report. Diets were "mostly sourced from the Arabian Sea Model
  Karnataka". `kerala-shelf-ecopath` stays **appendix** (no matrix in the report; derived from `karnataka-arabian-sea`).
  The local-retry flag is dropped.

## Local retry
- Vellayani: https://epubs.icar.org.in/index.php/IJF/article/download/88300/42316/278653 and
  …/177215/66883/536507 (check which is Vellayani). Record the citation, group count, diet table, and file size and
  sha256.
- Kerala Lenfest report: https://fisheryprogress.org/sites/default/files/documents_actions/Ecopath%20model%20Kerala%20Lenfest%20Report%20Aug2021_2.pdf
  (does it include a diet matrix?).
