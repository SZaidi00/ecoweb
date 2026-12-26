**Revisit of:** implemented/researched/spain-research.md (Part B, saturation gate lapsed 2026-12-20)

# Sierra de Gredos high-mountain lakes, Central Spain — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`gredos-alpine-lakes`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (freshwater saturation)` in `implemented/researched/spain-research.md`. Lakes Caballeros,
  Cimera and Grande de Gredos, with "64/344, 85/645 and 96/534 nodes/links". Access "ASSUMED strong; open PLOS S1–S3
  datasets".
  - Scores: data 2 · story 3 · geography 3 · cost 2 · recognition 1 = **11**.
- **Stage 2** (`implemented/verified/spain.md`) confirmed it record-only: Sánchez-Hernández, Cobo & Amundsen 2015
  *PLOS ONE* 10(11):e0143016. The supplement datasets were not re-downloaded.

**Duplicate check:** no Gredos web in `data/webs/` (`grep -il gredos` → 0). Not built.

## Sweep log
- EuropePMC `DOI:10.1371/journal.pone.0143016` → PMC4646624, open access.
- EuropePMC `GET /PMC4646624/supplementaryFiles`: two `503` responses, then `200` → `supp.zip` (891,789 B, sha256
  `06ef9fee3e2f424bc4dd9bd2d979083b52b1a8cfc8da33fc922eacbfecbd91e2`). Extracted:
  - `pone.0143016.s001.txt` (Caballeros edge list, Resource ID → Consumer ID; 345 data lines; sha256 `b516259e…`)
  - `s002.txt` (Cimera; 645 lines; sha256 `7642552f…`)
  - `s003.txt` (Grande de Gredos; 534 lines; sha256 `7653b1de…`)
  - `s004.xls` (node tables, one sheet per lake: ID, Taxon, Category, Functional feeding group, Connectivity,
    PredGenerality; sha256 `1b408116…`)
  - `s005.docx` (S2 File: "Full reference list used in this study for the food web construction")
  - `s006.docx` (S1 Table: comparison webs)
- **Node composition** from s004 (Caballeros has one fewer node than its 65-row sheet):

  | Lake | Nodes | Composition |
  |---|---|---|
  | Caballeros | 64 | 31 macroinvertebrates, 17 phytoplankton, 8 "lower trophic taxa" (detritus, organic material, periphyton, macrophytes), 5 zooplankton, 3 amphibians; **no fish** |
  | Cimera | 85 | 57 macroinvertebrates, 13 phytoplankton, 6 zooplankton, 5 lower, 3 amphibians, **1 fish: brook trout *Salvelinus fontinalis*** |
  | Grande de Gredos | 96 | 39 phytoplankton, 32 macroinvertebrates, 16 lower, 5 zooplankton, 3 amphibians, **1 fish: brown trout *Salmo trutta*** |

  The amphibians in each lake are *Rana iberica*, *Bufo spinosus* and *Salamandra salamandra*.
- **Link basis:** the S2 reference list documents the literature used to assign links, so the links are a topological
  web assembled from sampling plus literature diets.

## Candidate

### Laguna Grande de Gredos (alt. Cimera), Sierra de Gredos, Ávila, Spain — `gredos-alpine-lakes`
- **Biome / Region:** freshwater (high-mountain glacial lake, ~1,900–2,100 m) · Europe · **Lat/Lng (approx):** 40.25, −5.27
- **Source:** Sánchez-Hernández, J., Cobo, F. & Amundsen, P.-A. (2015). Food web topology in high mountain lakes.
  *PLOS ONE* 10(11): e0143016. DOI 10.1371/journal.pone.0143016 (PMC4646624; CC BY). Data: S1–S4 supplementary files.
- **Data access:** ASSUMED — edge lists and node tables for all three lakes obtained (files and checksums above). They
  look complete. ID cross-referencing of edges to taxa is a Stage 2 check.
- **Raw size:** Grande de Gredos 96 / 534; Cimera 85 / 645; Caballeros 64 / 344.
- **Aggregation plan:** → ~22 nodes for one lake. Use the source's own **Category** and **Functional feeding group**
  columns:
  - Keep trout, the 3 amphibians, *Daphnia* and key predators (*Sialis*, dytiscids, *Notonecta*) as species.
  - Pool phytoplankton by class.
  - Pool macroinvertebrates by FFG (collectors, scrapers, shredders, filterers, predators), split where large
    predators matter.
  - Pool zooplankton (cladocerans, copepods, rotifers).
  - Basal: detritus / organic material, periphyton, macrophytes.

  Pooled links are the union of member links. One lake only.
- **Data type:** qualitative · **Provenance:** empirical (single study; links literature-assigned to sampled taxa, to be
  disclosed)
- **Scores:** data 2 · story 2 · geography 2 · cost 2 · recognition 1 = **9**
- **Tier:** **2**
- **Notes:**
  - **Story:**
    - Introduced salmonids (brook trout in Cimera, brown trout in Grande) sit on top of a naturally fishless alpine web,
      with amphibians as native top predators.
    - The fishless Caballeros web is a natural contrast. The simulator story is "remove the stocked trout".
    - Stage 1's story 3 assumed a cascade the qualitative union web may not show strongly → 2.
  - **Geography 2:** this would be the first southern-European freshwater web, but it is still north-temperate aquatic
    in a well-covered Europe → 2 (was 3).
  - **Tier change:** appendix → Tier 2. Saturation has lapsed and the matrices are now opened.
