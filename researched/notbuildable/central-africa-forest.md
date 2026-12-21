# Gabon, Cameroon, Equatorial Guinea, CAR, São Tomé & Príncipe — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `central-africa-forest` (REGION-CANDIDATES.md, Africa, P1)
**Verdict:** NOT BUILDABLE as swept. No Tier 1 or Tier 2 candidate. Two coastal Ecopath leads are appendix (access): one
is local-retry, the other is withheld by EcoBase.

**Scope:** Lopé, Dja, Korup, Bioko montane forest, Dzanga-Sangha, the Ogooué delta, Nkomi lagoon, Cameroon coastal
mangroves, and the São Tomé shelf. Search box: lat −2 to 7, lon 8 to 19.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords gabon, cameroon, bioko, lope, dja, sangha, principe, tome, ogooue,
  korup) → 0.
- **Mangal** → network **1678** (dataset 174, reference 171: Tutin et al. 1997, *Food web structure of the primate
  community in Lopé Reserve, Gabon*). The other box hits are keyword noise.
  - Opened via `/network/1678`, `/node?network_id=1678` and `/interaction?network_id=1678`.
  - **24 nodes, 72 links, all `herbivory`.** 7 primates (mandrill, gorilla, chimpanzee, black colobus, three
    *Cercopithecus*, grey-cheeked mangabey) × 17 fruit or plant taxa.
- **EcoBase** (391-model list):
  - **510 Castro_2005_SaoTome**: continental shelf, 16 groups, `dissemination_allow` false.
  - **514 Ogandagas_2005_Gabon**: shelf, 11 groups, false.
  - **517 Williams_2005_Nigeria**: outside this row.
- **GloBI** (`bbox=8,-2,19,7`, eats) → 1,024 records, all with `study_title` None. Pointers only.
- **figshare, Zenodo, EuropePMC, Crossref** (`Gabon food web`, `Cameroon food web`, `Bioko trophic`): the run timed out
  at 100 s after GloBI. The literature queries below cover the same ground.
- **Web search** (verbatim):
  - `"food web" Gabon OR Cameroon OR Bioko OR "Dzanga-Sangha" OR "São Tomé" trophic network species interactions diet
    matrix` →
    - Ray & Sunquist 2001, *Oecologia* (Dzanga-Sangha carnivore scats; DOI 10.1007/s004420000604);
    - Beaudrot et al. 2024, *Sci. Rep.* 14:6965 (PMC10960815);
    - a Gabon frugivory network (more than 10,000 links, 807 trees × 285 frugivores; Stirling repository);
    - the Tossens et al. 2026 *Oikos* camera-trap study;
    - SE Cameroon gorilla and chimpanzee diet overlap (PMC6476771).
  - `Ecopath model Cameroon OR Gabon lagoon OR lake OR reservoir OR estuary "trophic model" Nkomi OR Ogooué OR Lagdo OR
    Barombi OR "Mbakaou"` → no model for those sites; Cameroon mangrove Ecopath models (below); West African lagoon
    models (Ébrié, Nokoué, Ayamé), which belong to other rows.
  - `"Cameroon estuary" mangrove Ecopath trophic model "mangrove impacts" functional groups diet` →
    - Simon & Raffaelli, *A trophic model of the Cameroon estuary mangrove with simulations of mangrove impacts*
      (1library copy);
    - Simon & Findi, Douala-Edea mangrove, ECOPATH II, **21 compartments**;
    - the IntechOpen chapter.
- **Beaudrot 2024, opened:** `GET https://pmc.ncbi.nlm.nih.gov/articles/PMC10960815/` (HTML, 221,107 B). EuropePMC
  `fullTextXML` returned 503 four times.
  - Methods: "Predator–prey interaction data were collected from published literature … for ground-dwelling …
    mammal" communities at TEAM camera-trap sites. Supplement 1 is an xlsx.
- **Crossref:**
  - Simon & Findi 2016: *IJSR* 5(8):264–271, DOI 10.21275/NOV163253.
  - Simon 2018: *Cameroon Mangrove Forest Ecosystem: Ecological and Environmental Dimensions*, IntechOpen, DOI
    10.5772/intechopen.79021.
  - Ijsr.net, intechopen.com, openresearchlibrary.org and 1library.net are not reachable here. Not opened.

## Leads screened and rejected
- **Lopé primate–fruit web** (Mangal 1678; Tutin et al. 1997). Two levels (frugivores × plants), herbivory only, with
  no predators or detritus. **Rejected (no trophic depth; bipartite).**
- **Gabon frugivory network** (807 trees × 285 frugivores). Bipartite seed-dispersal network. **Rejected (bipartite).**
- **Dzanga-Sangha carnivore diets** (Ray & Sunquist 2001). Eight carnivores × prey categories from scats, with no basal
  or herbivore resources. **Rejected (partial subweb).**
- **Beaudrot et al. 2024, TEAM mammal webs.** Literature-compiled predator–prey links among camera-trapped
  ground-dwelling mammals only. No plants, invertebrates or birds. Site list not confirmed for this row. **Rejected
  (partial subweb, mammals only).**
- **Tossens et al. 2026; great-ape diet overlap.** Detection co-occurrence, or pairwise diet overlap. **Rejected (no
  web).**

## Appendix leads

### Cameroon coastal mangrove Ecopath — `cameroon-mangrove-ecopath`
- **Sources:**
  - Simon, L.N. & Findi, E.N. (2016). A trophic structure model of the Douala-Edea Reserve mangrove (Cameroon) with
    consideration of sustainable utilization of its resources. *International Journal of Science and Research* 5(8):
    264–271. DOI 10.21275/NOV163253. ECOPATH II, **21 compartments** (per the abstract snippet).
  - Companion model: Simon & Raffaelli, *Cameroon estuary mangrove* (venue not resolved on Crossref).
- **Data access:** **INACCESSIBLE (local-retry).** The IJSR, IntechOpen and openresearchlibrary hosts are not reachable
  here. Diet table not seen.
- **Gates:** the richness of 21 passes on paper. The venue (IJSR) is low-standing but has a DOI, so it is citable.
- **Provisional scores (unverified):** data 1, story 2, geography 3 (no West or Central African mangrove web is built),
  cost 2, recognition 1 = 9. Tier 2 at best, and only once the diet table is opened.
- **Recorded tier:** **appendix (access), local-retry.**

### São Tomé shelf Ecopath — `sao-tome-shelf-ecopath`
- **Source:** EcoBase model 510, Castro A. (2011), *Système de gestion des pêcheries de São Tomé* (report). 16 groups,
  reference year 1999.
- **Data access:** INACCESSIBLE. EcoBase withholds the model (`dissemination_allow` false), and the report was not
  found online. The richness of 16 barely passes. Marine (34 built).
- **Recorded tier:** **appendix (access).**

## Local retry
- Simon & Findi 2016 (Douala-Edea):
  - https://ijsr.net/getabstract.php?paperid=NOV163253 (look for the full-text PDF link);
  - https://doi.org/10.21275/NOV163253.
- Simon 2018 IntechOpen chapter: https://doi.org/10.5772/intechopen.79021 (check whether it reproduces the group list
  and diet matrix).
- Simon & Raffaelli, Cameroon estuary mangrove:
  https://1library.net/document/z3gdno7y-trophic-model-cameroon-estuary-mangrove-simulations-mangrove-impacts.html.
- For each: the group count, diet-table number, file size and sha256.
