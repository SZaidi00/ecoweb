**Revisit of:** implemented/researched/germany-research.md (Part B, saturation gate lapsed 2026-12-20)

# Lake Constance (Bodensee) pelagic food web — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`lake-constance-pelagic`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1** (`implemented/researched/germany-research.md`): appendix (freshwater saturation). Scores 2, 3, 2, 3, 2 =
  12. Note: "22 source guilds in FRED; Boit et al. report 24 guilds / 107 links … reconcile why the current dataset and
  2012 model differ."
- **Stage 2** (`implemented/verified/germany.md`): confirmed (record only). FRED 1135 is live (22 guilds, CC BY 4.0).
  Boit 2012 *Ecol. Lett.* 15:594–602 is exact, and its abstract gives 24 guilds / 107 links verbatim.

**Duplicate check:** no Constance or Bodensee web in `data/webs/` (`grep -il constance` → 0). Not built.

## Sweep log
- **FRED package page.** `GET https://fred.igb-berlin.de/data/package/1135` → HTTP 200 (56,779 B).
  - Title: "Lake Constance, Binary food web with 22 trophic guilds and their biomasses". Ursula Gaedke (2026), DOI
    10.18728/igb-fred-1135.0, CC BY 4.0.
  - Three data files.
- **Data files downloaded** (all open, no login):

  | Download URL | File | Size | sha256 |
  |---|---|---|---|
  | `…/data/file_download/6885` | `Binary_food_web_structure_community_matrix.xlsx` | 13,315 B | `a9c4601f…4a30` |
  | `…/data/file_download/6886` | `Binary_food_web_biomass_20-guilds_0-20_1987-1996.xlsx` | 144,083 B | `cc4b84a7…115e` |
  | `…/data/file_download/6884` | `Supplement_Table.xlsx` | 1,024,272 B | `b8c173d3…1c30` |

  - **Community matrix:** one sheet (`Tabelle1`). Predator rows × prey columns, IDs 1–24, binary.
    - **24 guilds, 107 links** (counted from the cells; matches the sheet's own "No. links: 107" and Boit 2012's
      24 / 107).
    - A legend block gives the short names and diet ID ranges.
  - **Biomass file:** 5,704 rows, 331 dates (1987–1996), guild numbers **1–20** only. There is no fish biomass. This
    explains "20 guilds" in the file name and "22" in the title. The binary web itself has 24.
  - **Supplement:** one sheet (`Data_Date_Information`, 7,310 × 45) of physical, chemical and plankton driver series.
    It has no guild definitions.
- **Fish guild names.** The four fish guilds are labelled only "Fish1"–"Fish4" in the open files. The definitions are in
  Boit et al. 2012 (Wiley). EuropePMC `DOI:10.1111/j.1461-0248.2012.01777.x` → not OA, no PMC copy, so it was not
  opened. Tagged **local-retry** for the labels only.
- **Mangal check.** `GET https://mangal.io/api/v2/network?count=1000` found network 1468, `gaedke_straile_1994_19870323`.
  That is the older 1994 version: a different resolution and date, not to be mixed with this one.

## Candidate

### Lake Constance pelagic plankton–fish web, Überlingen basin — `lake-constance-pelagic`
- **Biome / Region:** freshwater (large deep pre-alpine lake, pelagic) · Europe (Germany/Switzerland/Austria) ·
  **Lat/Lng:** 47.763, 9.130 (FRED sampling point)
- **Source:**
  - Data: Gaedke, U. (2026). *Lake Constance, binary food web with 22 trophic guilds and their biomasses.* IGB FRED, DOI
    10.18728/igb-fred-1135.0, CC BY 4.0.
  - Model and guild definitions: Boit, A., Martinez, N.D., Williams, R.J. & Gaedke, U. (2012). Mechanistic theory and
    modelling of complex food-web dynamics in Lake Constance. *Ecology Letters* 15:594–602. DOI
    10.1111/j.1461-0248.2012.01777.x.
- **Data access:** ASSUMED. The binary matrix was opened and counted from the open CC BY workbook (checksums above).
  Fish-guild labels are local-retry.
- **Raw size:** 24 guilds / 107 links.
  - **Basal (7):** algae Alg1–Alg5, autotrophic picoplankton (APP), bacteria (on DOC).
  - **Microbial and protist consumers (6):** heterotrophic nanoflagellates (HNF), ciliates Cil1–Cil5.
  - **Metazoan zooplankton (6):** rotifers Rot1–Rot3, *Asplanchna*, herbivorous crustaceans (Cru), cyclopoids (Cyc).
  - **Invertebrate predator (1):** *Leptodora* (Lep).
  - **Fish (4):**
    - Fish1 eats IDs 14–19 (rotifers to cyclopoids).
    - Fish2 and Fish3 eat 18–20 (crustaceans, cyclopoids, *Leptodora*).
    - Fish4 eats 18–22 (crustaceans, cyclopoids, *Leptodora*, Fish1, Fish2), so it is the only piscivore.
  - No self-loops.
- **Aggregation plan:** → **24 nodes, usable raw** (1:1). Optional lossless pools:
  - Fish2 + Fish3 have identical diets. Check whether they share predators: Fish4 eats Fish2 but not Fish3, so they are
    **not** lossless to pool. Keep them separate.
  - The five algal guilds could be pooled only if Stage 3 wants fewer than 24 nodes. They differ by consumer sets, so
    pooling would lose links. Not recommended.
  - Every guild node needs an aggregation statement taken from Boit 2012. They are source-defined guilds, not species.
- **Data type:** qualitative (binary) plus a 1987–1996 biomass time series for guilds 1–20 · **Provenance:** empirical
  (long-term monitoring synthesis)
- **Scores:** data 2 · story 2 · geography 2 · cost 3 · recognition 2 = **11**
- **Tier:** **2**
- **Notes:**
  - **Story 2 (was 3):**
    - A microbial-loop showcase: bacteria → flagellates → ciliates → rotifers and crustaceans → fish. It also has
      seasonal plankton succession and re-oligotrophication.
    - But the four fish are unnamed guilds in the open data, which blunts a player-facing story until Boit 2012 is read.
  - **Data 2:** binary links. The biomasses offer optional node sizing for 20 guilds, not diet weights.
  - **Geography 2:** this would be the first Central European / Alpine-foreland lake. Other European lake candidates
    (Gredos, Heimdalsvatn) are pending.
  - **Stage 2 owes:**
    - Fish1–4 definitions and the five algal and ciliate guild compositions from Boit 2012.
    - Reconcile the "22 guilds" title with the 24-node matrix and the 20-guild biomass file. This is not explained in
      the open files.
  - **Tier change:** appendix → **Tier 2** (11). Saturation has lapsed, and the matrix has now been opened and counted.
    Story drops from 3 to 2 because of the unnamed fish guilds.

## Local retry
- Boit et al. 2012 article and supporting information (guild definitions):
  https://onlinelibrary.wiley.com/doi/10.1111/j.1461-0248.2012.01777.x
- Only the labels and compositions of the 24 guilds (especially Fish1–Fish4) are needed. The matrix itself is already in
  hand from FRED.
