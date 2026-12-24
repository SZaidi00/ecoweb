# Gabon, Cameroon, Equatorial Guinea, CAR, São Tomé & Príncipe — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `central-africa-forest` (REGION-CANDIDATES.md, Africa, P1)
**Verdict (amended 2026-12-21, retry pass):** **1 Tier 2 candidate (high-curation-risk):** `cameroon-mangrove-ecopath`
(Douala-Edea mangrove, 21 groups, CC BY matrix read). One further coastal lead (São Tomé) is appendix (access).
The original verdict was "not buildable", with the Cameroon model recorded as local-retry. The file was moved from
`researched/notbuildable/` once the matrix was obtained.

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

### Cameroon coastal mangrove Ecopath — `cameroon-mangrove-ecopath` → **Tier 2 (high-curation-risk)**

**Source:** Simon, L.N. & Findi, E.N. (2016). A trophic structure model of the Douala-Edea Reserve mangrove (Cameroon)
with consideration of sustainable utilization of its resources. *International Journal of Science and Research* 5(8):
264–271. DOI 10.21275/NOV163253. **Licence: CC BY** (stated on each page).

**Access (retry pass, after the owner approved the `ijsr.net` and `www.ijsr.net` hosts).** ASSUMED:
- Landing page: `GET https://www.ijsr.net/getabstract.php?paperid=NOV163253` → HTML. Its `citation_pdf_url` is the PDF
  below.
- Full text: `GET https://www.ijsr.net/archive/v5i8/NOV163253.pdf` → **PDF 713,949 B, 8 pp., sha256
  `e0fa93efec5d37d5e055258e7dcc6c65d5a63acbf47f4753f11c9f4647485bfd`**. Born-digital.

**What the paper holds:**
- **Table 2** (PDF p. 5, journal p. 268): 21 groups, with TL, B, P/B, Q/B, EE, P/Q, OI and R/A.
- **Table 3** (PDF p. 6): the predator × prey diet matrix in weight fractions, 21 prey rows × 18 consumer columns
  (groups 3–20).
  - The text layer misaligns empty cells, so the table was **read from a 200 dpi render of PDF p. 6**, which has a full
    ruled grid.
  - **All 18 consumer columns sum to 1.0** on that reading.
  - Two cell typos are transcribed as printed: "0-.8" (benthos ← mangrove, read 0.8, which makes column 20 sum to 1.0)
    and "0,05". The TOTAL cell for column 14 is blank, although its column sums to 1.0.

**Nodes (21):**
- Producers: mangroves, phytoplankton.
- Invertebrates: zooplankton, shrimps, mangrove crabs, fiddler crabs, predatory crabs, insects, benthos.
- Birds.
- Fish: *Pseudotolithus* spp., *Sardinella* spp., *Polydactylus quadrifilis*, *Arius* spp., *Hepsetus odoe*,
  *Ethmalosa fimbriata*, *Tilapia zillii*, *Lutjanus* spp., *Liza grandisquamis*, *Caranx* spp.
- Detritus.

**Gates:**
- Citable: yes (DOI).
- Data obtainable: yes (CC BY; complete matrix).
- Size: 21 nodes, within 15–25 with no aggregation needed.
- Trophic structure: yes. Producers and detritus → crabs, zooplankton and insects → planktivorous and benthivorous fish
  → piscivores (*Caranx*, *Lutjanus*, *Hepsetus*) → birds.
- Saturation (estuary, 24 built) is noted, not gated.

**Curation risks (why high-curation-risk):**
1. **Venue.** IJSR is a low-standing, fee-based journal.
2. **Diets are largely borrowed.** The table's sources are Senegambian and other West African literature (Mendy 2004;
   Samb & Mendy 2004; Diallo et al. 2004; Vakily & Cham 2003; Ben-Tuvia et al. 1986). Crabs (groups 5–7) are "own
   estimates".
3. **Biologically odd cells**, transcribed as printed:
   - "predatory crabs" take 0.7 mangrove;
   - *Tilapia zillii* takes crabs and fish (0.05 each);
   - fiddler crabs take *Pseudotolithus* (0.05);
   - *Hepsetus odoe* (a freshwater African pike) appears in a mangrove model.
4. **Text similarity.** The abstract's wording closely parallels the Caeté mangrove model abstract (Wolff, Koch & Isaac
   2000, *Estuar. Coast. Shelf Sci.* 50). This is flagged for Stage 2 to judge. The numbers here are not the Caeté
   numbers.
- **Companion lead:** the Simon & Raffaelli "Cameroon estuary mangrove" model is unresolved (1library copy only). The
  IntechOpen chapter (10.5772/intechopen.79021) was opened at `https://www.intechopen.com/chapters/62902`, which served
  an unrelated page body (Brazilian twinning rates), so the chapter was not read.

**Scores:**

| Criterion | Score | Reason |
|---|---|---|
| Data | 2 | Open, complete matrix, but borrowed and odd cells |
| Story | 2 | Africa's largest Atlantic mangrove estuary system (Wouri/Sanaga); fiddler crabs; mangrove wood use |
| Geography | 3 | No West or Central African mangrove/coastal web is built |
| Cost | 3 | 21 nodes; transcription only |
| Recognition | 1 | |
| **Total** | **11** | **Tier 2 (high-curation-risk)** |

**Stage 2 must:**
- re-read Table 3 from the page image cell by cell;
- decide whether the borrowed diets and odd cells are acceptable;
- assess the text-similarity concern.

### São Tomé shelf Ecopath — `sao-tome-shelf-ecopath`
- **Source:** EcoBase model 510, Castro A. (2011), *Système de gestion des pêcheries de São Tomé* (report). 16 groups,
  reference year 1999.
- **Data access:** INACCESSIBLE. EcoBase withholds the model (`dissemination_allow` false), and the report was not
  found online. The richness of 16 barely passes. Marine (34 built).
- **Recorded tier:** **appendix (access).**

## Local retry
- Resolved in the retry pass for Simon & Findi 2016 (see above).
- Still open: the Simon & Raffaelli *Cameroon estuary mangrove* model
  (https://1library.net/document/z3gdno7y-trophic-model-cameroon-estuary-mangrove-simulations-mangrove-impacts.html)
  and the IntechOpen chapter (https://doi.org/10.5772/intechopen.79021; the chapter URL served the wrong body here).
