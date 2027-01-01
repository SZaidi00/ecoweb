# Verification — Lake Constance pelagic (`lake-constance-pelagic`)

**Stage:** 2 of 3 (adversarial fact-check of `implemented/verified/lake-constance-pelagic.md`, revisit dated 2026-12-21)
**Verified:** 2026-12-24 · **Scope:** 1 candidate (Tier 2, score 11) · **Effort:** Tier 2 spot check expanded to full matrix/diet verification and open-label resolution

## Verdict table

| Candidate | Tier | Verdict | Ledger status | Evidence | Corrections |
|---|---|---|---|---|---|
| `lake-constance-pelagic` | 2 (2+2+2+3+2 = 11) | **corrected** | `verified` | **Matrix verified from open CC BY 4.0 deposit:** FRED package 1135 (DOI 10.18728/igb-fred-1135.0) HTTP 200; `Binary_food_web_structure_community_matrix.xlsx` downloaded via `…/data/file_download/6885` (13,315 B, sha256 `a9c4601f…4a30` — exact match to research file). Sheet `Tabelle1` (predator rows × prey columns, IDs 1–24): **24 guilds, 107 links counted from cells** (sheet's own total row also sums to 107), **0 self-loops**. Fish diets from cells: Fish1 (21) = 14–19, Fish2 (22) = 18–20, Fish3 (23) = 18–20, Fish4 (24) = 18–22 — all exact. Predators of Fish2 (22) = {Fish4}; predators of Fish3 (23) = {} — research file's claim that Fish2/Fish3 are **not** lossless to pool is confirmed. Top apex guilds with no in-matrix predators: Fish3 and Fish4. **Biomass file** (`…/6886`, 144,083 B, sha256 `cc4b84a7…115e` — exact): 5,704 data rows (+1 header), **331 distinct dates** (1987-02-09 to 1996-12-11, DD-MM-YYYY), **group numbers 1–20 only** (all 4 fish guilds 21–24 absent; per-guild row counts vary, e.g. guild 3 = 193 rows, guild 17 = 154 rows). **Supplement** (`…/6884`, 1,024,272 B, sha256 `b8c173d3…1c30` — exact): sheet `Data_Date_Information` 7,310 × 45, no guild definitions. **Citation checks:** Boit, Martinez, Williams & Gaedke (2012), *Ecology Letters* 15(6):594–602, DOI 10.1111/j.1461-0248.2012.01777.x — Crossref exact; abstract states "24 guilds and 107 feeding relationships" verbatim; closed access per OpenAlex/Unpaywall (no OA PDF; publish.UP docId 35879 holds metadata/abstract only, no full-text PDF). FRED title, lat/lng (47.762909, 9.130241 at Überlingen sampling location → 47.763, 9.130), licence CC BY 4.0, and deposit date 2026-09-07 all confirmed on package page. No Constance/Bodensee web in `data/webs/` or `data/webs/index.json`; existing freshwater webs are Itaipu, Little Rock Lake, Tapajós, Tuesday Lake (no European lake) — geographic-coverage claim holds. Mangal 1468 confirmed as `gaedke_straile_1994_19870323_1468` (older 1994 web). **Guild definitions resolved OPEN ACCESS** (removes Agent A's `local-retry` / paywall dependency): Boit & Gaedke (2014) *PLoS ONE* 9(2):e90404, DOI 10.1371/journal.pone.0090404 (CC BY, PMC3937422), Table 1 — explicitly the Lake Constance model citing Boit 2012 (ref. 64) — plus Mangal network 1596 (`boit_et_al_2012`) `original_name` labels and matching fish diets. | See numbered corrections below. Matrix size, checksums, link count and fish diets were all accurate; errors were over-restricted label access (`ASSUMED`/`local-retry`), an invalid 22-guild reconciliation claim, incomplete guild compositions (Lep), and omission of internal FRED legend-vs-cell discrepancies. |

## Corrections and verified facts for Stage 3

1. **Fish and guild labels are obtainable without Wiley paywall access.** `Data access` is **verified**, not `ASSUMED`, and the `local-retry` tag for fish labels is unnecessary. Two open sources give the guild identities of this exact model:
   - **Boit, A. & Gaedke, U. (2014).** *Benchmarking Successional Progress in a Quantitative Food Web.* PLoS ONE 9(2): e90404. DOI `10.1371/journal.pone.0090404`, CC BY, open full text at https://pmc.ncbi.nlm.nih.gov/articles/PMC3937422/ — **Table 1** (and "LC food web" Methods subsection).
   - **Mangal network 1596** (`boit_et_al_2012`, https://mangal.io/api/v2/network/1596) — 24 guild nodes with `original_name` labels and 108 binary interactions; fish diets match FRED exactly. Agent A's sweep log checked Mangal 1468 (1994) but missed 1596 (`boit_et_al_2012`), which was already listed in `implemented/researched/germany-research.md:52`.

   **Verified guild definitions (Boit & Gaedke 2014 Table 1 + FRED short names):**

   | ID | FRED name | Definition (Boit & Gaedke 2014 Table 1) | FRED cell prey IDs (count) |
   |---|---|---|---|
   | 1 | Alg1 | Single-cell algae (`++` well-edible) | basal — none in matrix (0) |
   | 2 | Alg2 | Mostly large, single-cell algae or colonies (`+` less edible) | basal (0) |
   | 3 | Alg3 | Filamentous blue and green algae (`–` specialist-only) | basal (0) |
   | 4 | Alg4 | Diatoms, colonies, filamentous/spiky algae (`+`) | basal (0) |
   | 5 | Alg5 | Small, coccal algae (`++`) | basal (0) |
   | 6 | APP | Autotrophic picoplankton (cyanobacteria) (`+`) | basal (0) |
   | 7 | Bac | Heterotrophic bacteria — diet PDOM (dead particulate & dissolved organic matter; FRED legend `DOC2`) | basal / detritivore (0 in-matrix links; PDOM/DOC is **not** a guild node) |
   | 8 | HNF | Heterotrophic nanoflagellates (bacterivore) | 6–7 (2) |
   | 9 | Cil1 | Small ciliates (bacterivore) | 6–7 (2) |
   | 10 | Cil2 | Small ciliates (bacterivore–herbivore) | 1,5–8 (5) |
   | 11 | Cil3 | Medium-size ciliates (herbivore) | 1–2,5,8 (4) |
   | 12 | Cil4 | Medium-size ciliates (herbivore) | 1,5,8 (3) |
   | 13 | Cil5 | Larger ciliates (omnivore) | 1–2,4–5,8–11 (8) |
   | 14 | Rot1 | Small rotifers (bacterivore–herbivore) | 1,5–8 (5) |
   | 15 | Rot2 | Medium-size rotifers (herbivore–omnivore) | **1–9 (9) — see correction 2** |
   | 16 | Rot3 | Large rotifers (omnivore) | 1–5,8–9 (7) |
   | 17 | Asp | Large rotifers (*Asplanchna*, carnivore) | 2–4,8–16 (12) |
   | 18 | Cru (Table 1 name: `Dap`) | Cladocerans and calanoid copepods (herbivore–omnivore); 8-group label = Herbivorous Crustaceans | 1–16 (16) |
   | 19 | Cyc | Cyclopoids (carnivore–omnivore); 8-group = Carnivorous Crustaceans | **1–5,8–17 (15) — see correction 3** |
   | 20 | Lep | Cladocerans (**`*Leptodora*` & `*Bythotrephes`** — research file named only *Leptodora*), carnivore | 17–18 (2) |
   | 21 | Fish1 | **Fish larvae** (carnivore) | 14–19 (6) |
   | 22 | Fish2 | **Juvenile fish** (carnivore) | 18–20 (3) |
   | 23 | Fish3 | **Adult planktivorous fish** (carnivore) | 18–20 (3) |
   | 24 | Fish4 | **Adult piscivorous fish** (carnivore) | 18–22 (5) |

   Stage 3 can therefore label fish nodes by life stage/trophic guild (fish larvae, juvenile fish, adult planktivorous fish, adult piscivorous fish — `life-stage-group` / `functional-group` kinds per schema) with sourced aggregation statements from Boit & Gaedke 2014 Table 1. Individual fish species per guild are not fixed in Table 1 (fish biomass came from commercial catch statistics of exploited species and hydroacoustics of coregonids — Table 1 ref. 78 Appenzeller 1998, ref. 79 Eckmann 2010 — so do not assign a single species name like "perch" or "whitefish" to a guild without Boit 2012 full text). Every guild is a source-defined functional guild, so every node needs its aggregation statement from Table 1.

2. **Internal FRED discrepancy on Rot2 (guild 15) — build from matrix cells (107), not the legend text (105).** Legend `Diet ID` strings vs matrix cells were checked for every guild: 22 of 23 consumer guilds match (and basal guilds 1–6 have `-`, Bac has `DOC2` with 0 cells). **Rot2 (15) is the sole exception:** its cells contain 1s at prey **1–9** (9 links, including 6 APP and 7 Bac), whereas the workbook legend cell says `1-5,8-9` (7 links — omitting APP and bacteria) and Boit & Gaedke 2014 Table 1 also says `1–5,8–9` (7 links). Summing legend diet strings gives **105**, while summing matrix cells gives **107** (matching the sheet's printed total and Boit 2012's abstract). **Stage 3 rule:** take links from the binary cells (→ 107 links, faithful to the deposited binary web and Boit 2012's link count) and document this legend-vs-cell discrepancy in provenance notes.

3. **Boit & Gaedke 2014 Table 1 differs from FRED cells on Cyc (guild 19), and cites 109 vs 107.** Table 1 gives Cyc diet `1–5,8–19` (17 links) with footnote 6 explaining links 18→19 and 19→19 as adult Cyclopoids feeding on juvenile herbivorous cladocerans (18) and juvenile Cyclopoids (19). The FRED matrix omits both (Cyc prey = `1–5,8–17`, 15 links; **no self-loops** in FRED). Adding Rot2's 2 cell-only links (+2) and removing Cyc's 2 Table 1 links (−2) reconciles the counts: FRED cells = 107, Table 1 diet-string sum = 107, yet Boit 2014 Methods prose cites "a total of 109 feeding relationships [87]" (ref. 87 = Lang 1997 dissertation). Mangal 1596 has 108 links. **Stage 3 must use FRED cells only (107 links, 24 nodes, 0 self-loops)** and not splice links from Boit 2014 Table 1, Boit 2012 model variants, or Mangal into the binary web. (Note: the 107-link FRED matrix and 24-guild Table 1 therefore do **not** share an identical edge set for Rot2 and Cyc — Stage 3 node aggregation statements come from Table 1, link presence comes from FRED cells.)

4. **Reconciliation of "22" (title) vs "24" (matrix) vs "20" (biomass).** Agent A wrote that biomass guilds 1–20 "explains '20 guilds' in the file name and '22' in the title" — a non sequitur (20 ≠ 22). Correct account:
   - **24** = total guilds in the binary matrix (and Boit 2012 model: "24 guilds and 107 feeding relationships"). Boit & Gaedke 2014 Methods states this is **"20 plankton and 4 fishes guilds"**.
   - **20** = guild IDs 1–20 in the biomass workbook = the **20 planktonic guilds** (IDs 1–20, which include carnivorous crustacean guilds 19 Cyc and 20 Lep). Fish guilds 21–24 are excluded from the plankton biomass series. Boit & Gaedke 2014 Methods confirms plankton analyses excluded fishes because only adult fishes' total biomass was measured (from catch data and hydroacoustics). Also note the biomass sheet tab itself is named `Binary_food_web_biomass_22-guil` while the filename says `20-guilds` and the data are strictly groups 1–20 — a leftover label inside the deposit.
   - **22** in the FRED package title ("…with 22 trophic guilds…") is **unsupported by any deposited file's content** (matrix = 24, biomass = 20). Treat it as a depositor title/label inconsistency; cite the dataset with its official title (including "22") in Sources but describe the built web as 24 guilds / 107 links with optional biomass for guilds 1–20.

5. **Scores, tier and hard gates.** All hard gates pass: published/citable (CC BY 4.0 established IGB FRED dataset with DOI + Boit 2012 *Ecology Letters*), node/edge data obtainable (verified directly), 24 nodes fits the 15–25 validator ceiling raw (1:1), trophic levels coherent (producers/bacteria → flagellates/ciliates/rotifers/crustaceans → fish larvae/juveniles/adults). Tier 2 (11) stands per the rubric. Agent A's story deduction for "unnamed fish guilds" is substantially mitigated by the open life-stage labels above, though fish are life-stage guilds rather than single flagship species (e.g., piscivore Fish4 preys on Fish1 larvae and Fish2 juveniles, giving a clean life-stage cascade; Fish3 has no in-matrix predator). Biomass column units are `mgC/m2` and can optionally size guilds 1–20 only (never size fish guilds 21–24 from it — they are absent). Cascade/story sanity: basal guilds 1–6 have 0 in-matrix links out except being eaten; **Bac (7) has 0 in-matrix prey** because its food resource (PDOM/DOC detritus) is not a node — Stage 3 must note how detritus-driven bacterial biomass is handled under the schema rather than inventing a detritus node or links (or if a detritus node were ever added, that would be a sourced structural decision from Boit 2014's PDOM compartment, requiring explicit provenance; default 1:1 FRED build has 24 nodes without it).

## Missed-candidate pointers

None (no new ecosystem candidates sought; Mangal 1596 above is a mirror of this same Boit 2012 web, not a separate ecosystem).
