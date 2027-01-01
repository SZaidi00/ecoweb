# Verification — Mozambique coast (Stage 2 of 3)

**Verified:** 2026-12-24 · **Research file:** `implemented/researched/mozambique-coast-research.md` (moved from `implemented/verified/mozambique-coast.md`)

## Verdict table

| Candidate | Tier | Verdict | Evidence |
|---|---|---|---|
| `maputo-tide-pool-webs` | 2 | **corrected** (spot check + full GATEWAy matrix re-parse) | Matrix VERIFIED live: all 8 GATEWAy webs F1P1–F2P4 re-parsed from Netzschleuder `gateway_foodwebs` (GATEWAy v1.0); raw node and edge-row counts exact. Primary citation WRONG: pools are **not** from Mendonça et al. 2018 (*PLOS ONE* 13(7):e0200066, 116 pools in 6 ecoregions — Mozambique absent); they are the **8 Mozambique pools of the 124-web dataset of Gauzens et al. 2020** (*Nature Climate Change* 10(3):264–269, DOI 10.1038/s41558-020-0698-z), sampled at **Praia do Farol, Inhaca Island** (two beaches × 4 pools), not the mainland Maputo Bay shore. Link counts include 4–7 self-loops per pool (off-diagonal links 174–356; 0 isolated nodes after omitting self-loops). Provenance = `composite`, qualitative links. Pick ONE pool (e.g. F1P2: 48 raw taxa → 20 lossless trophic classes). Score stays 9 (Tier 2). |
| `maputo-bay-ecopath` | rejected (10 groups) | **rejected — confirmed** (citation check) | Citation real and completed: De Paula e Silva R., Sousa M.I. & Caramelo A.M. (1993), "The Maputo Bay Ecosystem (Mozambique)", pp. 214–223 in Christensen V. & Pauly D. (eds), *Trophic Models of Aquatic Ecosystems*, ICLARM Conference Proceedings 26 (ICLARM CP 26 confirmed verbatim in EcoBase #248 registry and multiple bibliographies). 10 functional groups < 15 hard gate; no Stage-2 reason to revisit (permanent size rejection, no `blocked` row). |

**Rejections:** `maputo-bay-ecopath` (10 groups < 15, Stage-1 rejection confirmed). No new `blocked` rows.
**Missed candidates:** None chased (Stage 2 does not re-run research; the "not found" regions and the forwarded Algoa Bay UCT thesis addendum already ledgered under `south-africa-estuaries` as `algoa-bay-ecopath` were not re-swept).

## `maputo-tide-pool-webs` — corrections in detail

### 1. Source attribution (the main Stage-1 error)
- Stage 1 said the 8 pools are Mendonça V. et al. 2018, "the same multi-region tide-pool study as `sao-paulo-tide-pool-webs`, `madeira-tidepool-webs` and `plymouth-rockpool-webs`". That study is Mendonça et al. (2018), *PLOS ONE* 13(7):e0200066, DOI 10.1371/journal.pone.0200066. Full text and S1 Table re-read this session: its 6 ecoregions are Canada (28 pools), UK (8), Portugal-west coast (32), Portugal-Madeira (14), Brazil-São Paulo (18) and Brazil-Ceará (16) = **116 pools, no Mozambique**, and no `F1P1`–`F2P4` codes (consistent with the earlier `plymouth-rockpool-webs` verification note that "Mozambique NOT in this paper").
- GATEWAy edge rows carry `citation = "Mendonca et al. (2018)"` for all 8 F1/F2 webs — this is a GATEWAy metadata misattribution (the 124-pool extension cites Mendonça et al. 2018 as ref. 20 for the original sampling methodology).
- **True published source for the 8 Mozambique pools:** Gauzens B., Rall B.C., Mendonça V., Vinagre C. & Brose U. (2020), "Biodiversity of intertidal food webs in response to warming across latitudes", *Nature Climate Change* 10(3):264–269, DOI [10.1038/s41558-020-0698-z](https://doi.org/10.1038/s41558-020-0698-z). Open accepted manuscript read in full: [HAL hal-04404724v1 PDF](https://hal.science/hal-04404724v1/file/final_version_accepted.pdf) (CC BY-NC 4.0 on HAL). Methods verbatim: 124 webs across 7 regions = 116 from Mendonça 2018 **plus 8 in Mozambique**; "In Mozambique only one site was sampled, Inhaca (Praia do Farol – 25º58’36’’S 32º59’38’’E), two beaches were targeted and four pools were sampled in each beach." `F1P1`–`F1P4` and `F2P1`–`F2P4` match those two beaches × four pools (`F1`/`F2` = beach codes; `P1`–`P4` = pools).
- Database citation for the matrix itself: GATEWAy v1.0, Brose U. (2018), iDiv Data Repository, DOI [10.25829/idiv.283-3-756](https://doi.org/10.25829/idiv.283-3-756); companion paper Brose U. et al. (2019), *Nature Ecology & Evolution* 3(6):919–927, DOI 10.1038/s41559-019-0899-x; Netzschleuder mirror `gateway_foodwebs` (CC BY).

### 2. Location and provenance
- GATEWAy node coordinates: lat **−25.969864 to −25.971744**, lon **32.991403 to 32.993550**, `location = "Mozambique"`. These sit on Praia do Farol, Inhaca Island (paper's 25°58′36″S 32°59′38″E = −25.9767, 32.9939) at the mouth of Maputo Bay. Stage 1's "Maputo Bay shore" phrasing is imprecise — label the web/pin **Inhaca Island (Praia do Farol), Mozambique**.
- **Provenance badge: `composite`** (same convention as `madeira-tidepool-webs` and `plymouth-rockpool-webs`). Per Gauzens et al. 2020 Methods: animal community field-sampled per pool (summer 2013–2015, lower intertidal); "Highly resolved food webs, depicting who eats whom, were compiled for each pool, based on published information on each species diet." Links are **qualitative** (`qualitative: true`). GATEWAy `methodology` is blank on all 1,999 edge rows of these 8 pools; `classification` is mostly `ibi` with 1–4 `nibi` rows per pool (an intake/attack trait tag, not gut-content evidence). Paper analysed trophic-species versions; GATEWAy distributes the pre-collapse taxon lists.

### 3. Matrix location and exact counts (all re-parsed live from Netzschleuder CSVs)
Downloaded `https://networks.skewed.de/net/gateway_foodwebs/files/gateway_foodwebs.csv.zip` (`nodes.csv`, `edges.csv`); edges directed consumer (`# source`) → resource (`target`).

| Web | Raw nodes (claimed → actual) | GATEWAy edge rows (claimed → actual) | Self-loops | Unique off-diagonal links | Isolated after self-loop removal | Herbivorous / predacious rows | Lossless trophic classes (identical non-self prey+predators) |
|---|---|---|---|---|---|---|---|
| F1P1 | 54 → 54 | 244 → 244 | 6 | 238 | 0 | 201 / 43 | 26 |
| F1P2 | 48 → 48 | 257 → 257 | 4 | 253 | 0 | 218 / 39 | 20 |
| F1P3 | 47 → 47 | 218 → 218 | 5 | 213 | 0 | 180 / 38 | 25 |
| F1P4 | 49 → 49 | 295 → 295 | 4 | 291 | 0 | 245 / 50 | 23 |
| F2P1 | 58 → 58 | 362 → 362 | 6 | 356 | 0 | 302 / 60 | 33 |
| F2P2 | 45 → 45 | 179 → 179 | 5 | 174 | 0 | 148 / 31 | 22 |
| F2P3 | 53 → 53 | 266 → 266 | 7 | 259 | 0 | 197 / 69 | 32 |
| F2P4 | 52 → 52 | 257 → 257 | 6 | 251 | 0 | 198 / 59 | 30 |

- No off-diagonal parallel duplicates in any pool. Stage 1's node counts and raw row totals are exact; the reported link range "179–362 links" should be stated as **174–356 non-self links** (raw rows 179–362 including 4–7 self-loops per pool).
- Stage 1's F1P1 species examples all verified present in `F1P1` (`Bathygobius fuscus`, `Antennablennius bifilum`, `Morula uva`, `Tenguella granulata`, `Clibanarius virescens`, `Metopograpsus messor`, `Parvulastra exigua`, `Caulerpa racemosa v. uvifera`, `Sargassum elegans`, `Padina boryana`, `Laurencia flexuosa`, `Dictyota sp.`, etc.). Taxon resolution is mixed: species, genera, families/orders (`Amphitoidae`, `Mitridae`, `Ophiurida`, `Cirolanidae`, `Pinnidae`, `Skeneopsidae`), plus broad pools (`PhytoP`, `Zooplankton`, `Polychaeta`, `Nematoda`, `Ostracoda`). Give non-species nodes `functional-group` kind and explicit aggregation statements.

### 4. Aggregation and curation guidance for Stage 3
- **Build ONE pool, not all 8.** Raw taxa are 45–58 (above the ≤25 ceiling), so lumping is mandatory. Lossless equivalence-class collapse alone gives **20–33 nodes** per pool: F1P2 (20), F2P2 (22), F1P4 (23), F1P3 (25) land directly inside the 15–25 gate losslessly; F1P1 (26) needs just 1+ further merge; F2P1/F2P3/F2P4 (33/32/30) need a few natural merges (algae by group, sponges/ascidians/bryozoan filter-feeders together).
- Recommended target: **F1P2** (48 raw taxa → 20 lossless classes, 253 unique non-self links before pooling) or **F2P2** (45 → 22, 174 non-self links). Note equivalence classes that merge ≥2 taxa must be emitted as `functional-group` with aggregation statements naming every member taxon (no invented resolution). Omit self-loops; after pooling omit within-group edges and deduplicate.
- Stage 1 score (9, Tier 2) is reasonable for the backlog; data-quality 3 is generous given purely qualitative literature-compiled links with blank GATEWAy `methodology` (comparable to Madeira/Plymouth). Mozambique has **0 implemented webs** in `data/webs/index.json` and **no rock-pool web implemented yet** (Madeira/SP verified only; Plymouth verified only), so geographic novelty on Inhaca Island is genuine. Stage 1's rock-pool complexity/niche-model story belongs to the sister 2018 study; for the 2020 dataset the honest story is tropical Indian Ocean rock-pool web (summer sea temperature ~28.4°C max across the 124-pool gradient) and resistance to species removals in a diverse macroalgal/grazer pool.

## Missed candidates

None. All previously suspected sibling sets from Mendonça et al. 2018 are already ledgered; the Mozambique pools turn out to be the seventh (2020 extension) region rather than a seventh 2018 ecoregion, so nothing additional was missed by Stage 1's database sweep.
