# Sri Lanka (inland) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `sri-lanka` (REGION-CANDIDATES.md, South Asia, P1)
**Verdict:** **1 Tier 2 candidate:** `minneriya-reservoir-fish-web` (an open, born-digital fish × food diet matrix; ancient
irrigation tank). Alternates: Udawalawe and Victoria reservoirs (same paper). The Parakrama Samudra Ecopath (17 groups)
is appendix (access), local-retry.

**Scope:**
- **In scope:** the dry-zone tanks and reservoirs (Minneriya, Parakrama Samudra, Udawalawe, Victoria), Negombo lagoon,
  Sinharaja, and Horton Plains. Search box: lat 5.8 to 10, lon 79.5 to 82.
- **Covered elsewhere:** `sri-lanka-coast` (EcoBase 441, 39 groups) is already in the ledger. That row's access status
  is not edited here. This sweep only notes that EcoBase now lists model 441 with `dissemination_allow` true, and that
  an author copy of Haputhantri et al. 2008 is on Archimer (doc 3892, `3418.pdf`).

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords sri lanka, negombo, parakrama, minneriya, sinharaja, horton, kandy,
  batticaloa, puttalam) → 0.
- **Mangal** → **1451** (Beaver 1985, *Nepenthes distillatoria* pitcher web). Opened via `/node?network_id=1451`:
  **9 nodes.**
- **EcoBase:**
  - **265 "Sri Lankan Reservoir"**: 17 groups, 1970, `dissemination_allow` false.
    - Moreau, Villanueva, Amarasinghe & Schiemer 2001, in De Silva (ed.), *Reservoir and Culture-Based Fisheries:
      Biology and Management*, ACIAR Proceedings 98.
    - `soap-client.php?no_model=265` → "Datas for this model are not available".
  - 441 Sri Lanka coast: 39 groups; see scope.
- **Web search** (verbatim):
  - `Sri Lanka reservoir OR tank OR lagoon Ecopath OR "food web" trophic model Parakrama Samudra OR Negombo OR Minneriya`
    →
    - a six-reservoir isotope mixing study (NSF Sri Lanka repository, *Reservoir food web with an emphasis on
      culture-based fisheries*);
    - Haputhantri et al. 2008 (coastal Ecopath, Archimer);
    - Amarasinghe et al. 2014;
    - the FAO 1988 reservoir review.
  - `Amarasinghe Vijverberg Weliange Vos 2014 "Food-web patterns and diversity in tropical fish communities" Sri Lanka
    reservoirs` →
    - BL record (Minneriya 30, Udawalawe 21, Victoria 18 fish species; mainly feeding at the base, little piscivory);
    - Archimer 2134/1759 (Weliange et al. 2006, *Aquat. Living Resour.* 19:229–237);
    - PMC9848559 (*Empirical food webs of 12 tropical reservoirs in Singapore*; forwarded to `brunei-singapore`).
  - `ACIAR Proceedings 98 "Reservoir and culture-based fisheries" pdf …` → AgEcon Search PR098.pdf (host not allowed);
    ACIAR publication page.
- **Crossref:**
  - Amarasinghe, Vijverberg, Weliange & Vos (2014). Food-web patterns and diversity in tropical fish communities.
    *Lakes & Reservoirs* 19:56–69. DOI 10.1111/lre.12056 (Wiley; not open).
  - Weliange & Amarasinghe (2007). Relationship between body shape and food habits of fish from three reservoirs of Sri
    Lanka. *Asian Fisheries Science* 20:257–270. DOI 10.33997/j.afs.2007.20.3.003.
- **Hosts:** `www.aciar.gov.au` and `www.asianfisheriessociety.org` were added with the owner's approval.
- **Weliange & Amarasinghe 2007, opened:** `GET https://doi.org/10.33997/j.afs.2007.20.3.003` → AFS download → **PDF
  229,376 B, 14 pp., sha256 `744de551743593b8a71a77093633e6c687083ce6cd89bb1fa05a8d9c1b8321ae`**.
  - Born-digital, with a text layer. poppler warns "Couldn't find trailer dictionary" but extracts all 14 pages.
- **Weliange et al. 2006, opened:** `GET https://archimer.ifremer.fr/doc/00000/2134/1759.pdf` → PDF 311,952 B, 9 pp.,
  sha256 `4454a0e9867d6168590ffc647e8a9935fc0e183dbca771105e2ee964f9e9d020`. It gives Q/B, daily ration and
  major-food tables (>10% items only), not a full matrix. Supporting only.
- **ACIAR PR098 page:** `GET https://www.aciar.gov.au/publication/technical-publications/reservoir-and-culture-based-fisheries-biology-and-management`
  → **403** (bot block; not bypassed). The AgEcon mirror host is not allowed, and the owner is unavailable to approve
  overnight. **Local-retry.**

## Candidate — `minneriya-reservoir-fish-web` → **Tier 2**

**Source:** Weliange, W.S. & Amarasinghe, U.S. (2007), *Asian Fisheries Science* 20:257–270,
DOI 10.33997/j.afs.2007.20.3.003. Open access from the Asian Fisheries Society.

**Matrix:**
- **Table 3** (journal pp. 262–263) gives volumetric diet proportions (%) for **28 fish species in Minneriya reservoir**
  across **12 food categories** (Table 2): phytoplankton, macrophytes, detritus, molluscs, macrobenthos, small
  zooplankton, cladocerans, copepods, ostracods, insects, insect larvae, fish.
- N runs from 2 (*Mastacembelus armatus*) to 476 (*Hyporhamphus gaimardi*) per species. Bimonthly samples.
- Rows were checked for the first two species: they sum to 100 (*Amblypharyngodon melettinus* 26+67+1+4+2;
  *Chela laubuca* 1+4+1+1+7+2+45+38+1).
- **Table 4:** Udawalawe, 18 species. The *Tilapia rendalli* row is blank in print.
- **Table 5:** Victoria (deep), at least 14 species.

**Nodes and links:**
- **Raw: 40 nodes** (28 fish + 12 food categories), with fish → category links weighted by % volume.
- **"Fish" (FH)** is a pooled prey category ("fish scales, eggs, small juveniles, skeletons"). It **cannot be split**
  into species (salmon rule). It stays one node fed by the piscivores (*Ophicephalus* / *Channa striata*, *Glossogobius
  giuris*, *Heteropneustes fossilis*, *Ompok bimaculatus*, *Mastacembelus*, *Anabas*, *Mystus*).
- **Links among the 12 food categories are not in the source.** Zooplankton → phytoplankton and similar links are absent,
  so the invertebrate tier is a set of leaf resources.

**Gates:**
- Citable: yes.
- Data obtainable: yes; open PDF with a born-digital table.
- Size: plausible aggregation to 15–25 nodes, but **not lossless**. Fish prey sets differ, so reaching 25 needs a
  documented aggregation, for example by the source's own families, with N-weighted diets computed from the table
  rather than invented. Alternatively, keep a sourced subset of the dominant species. Stage 2 decides.
- Trophic structure: yes. Producers and detritus → invertebrate categories → fish → piscivores, which feed on the pooled
  fish node.

**Scores:**

| Criterion | Score | Reason |
|---|---|---|
| Data | 2 | Open, complete and quantified, but fish-only consumers and a pooled "fish" node |
| Story | 3 | A 3rd-century irrigation tank (Minneriya, built under King Mahasen); introduced tilapias dominate; "very little piscivory" |
| Geography | 3 | No South Asian freshwater web is built |
| Cost | 2 | Aggregation from 40 to 25 or fewer must be documented |
| Recognition | 1 | Minneriya NP is famous for the elephant "Gathering", but the fish web itself is obscure |
| **Total** | **11** | **Tier 2** |

**Alternates (appendix, same paper):**
- Udawalawe (Table 4): 18 fish × 12, giving 30 raw nodes. One blank row.
- Victoria (Table 5): a deep, young reservoir.

**Related:** Amarasinghe et al. 2014 (*Lakes & Reservoirs*, Wiley) analyses the same three reservoirs' food webs. It is
not open, and its matrix (if any) was not seen.

## Leads screened and rejected
- ***Nepenthes distillatoria* pitcher web** (Mangal 1451): **9 nodes.** **Rejected (9 < 15).**
- **Six-reservoir isotope study:** SIMMR source proportions only. **Rejected (no pairwise web).**
- **Sinharaja, Horton Plains, Negombo lagoon:** no web found. **No lead.**

## Appendix lead — `parakrama-samudra-ecopath`
- EcoBase 265: 17 groups, the 1970s Parakrama Samudra model. ACIAR Proceedings 98 (2001), open in principle.
- **Data access:** INACCESSIBLE here. The ACIAR site returns 403 to the bot, the AgEcon Search host is not allowed, and
  EcoBase withholds the model. **Local-retry.**
- **Provisional scores (unverified):** data 1, story 3, geography 3, cost 2, recognition 1 = 10.
- If opened with at least 15 groups and a diet table, it would rival the Minneriya candidate: an Ecopath with a whole
  food web, including invertebrate links.

## Local retry
- https://ageconsearch.umn.edu/record/135367/files/PR098.pdf (ACIAR Proceedings 98). Find the Moreau, Villanueva,
  Amarasinghe & Schiemer chapter, then record the pages, group count, diet table, and file size and sha256.
