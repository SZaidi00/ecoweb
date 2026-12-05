# Region: Ethiopia (multi-biome sweep)
**Researched:** 2026-12-05 · **Status:** complete (Stage 1 — NOT BUILDABLE under current gates; parked)

**Scope:** Ethiopia as one country-scale target: Lake Tana and the Blue Nile headwaters; the Ethiopian Rift Valley lakes and reservoirs; Awash, Omo, Baro–Akobo, Tekeze, Gilgel Gibe and associated wetlands; Bale and Simien Mountains afroalpine systems; Harenna and other forests; savanna, Afar/Danakil and other drylands; farms and soils. Transboundary studies were included only where an Ethiopian study area was explicit. Pollination-only, host–parasite-only, paleoecological and isolated species-diet studies without a community matrix were excluded from the food-web product surface.

**Previous records:** No Ethiopia file or candidate was present in `researched/`, `researched/notbuildable/`, `verified/`, `implemented/` or the sweep ledger. The earlier Africa-wide research file (`implemented/researched/africa-research.md`) had already considered a Bale Mountains Ethiopian wolf–rodent–raptor web and found no resolved published web. That lead was rechecked here, not treated as an existing Ethiopian candidate. No verified or implemented columns were changed.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: estuary 10, marine 8, freshwater 3, grassland 3, terrestrial forest 2, desert 1 and wetland 1. Estuary, marine, freshwater and grassland are saturated. No Ethiopian pin is live. A resolved afroalpine, desert, forest or non-lake wetland web would have the strongest route through the gates; a lake cannot be relabelled as a wetland to bypass freshwater saturation.

**Outcome:** no Tier 1 or Tier 2 candidate. Seven genuine Ecopath/food-chain records are retained as appendix candidates, all blocked by freshwater saturation and in several cases by matrix access or richness. Lake Hayq is the cleanest data record: Mangal network 1464 exposes 15 nodes and 42 weighted diet-composition links, so it needs no aggregation, but it is still a freshwater lake. Lake Tana has 17 source groups and strong recognition, but its matrix was not obtained and the same saturation gate applies. Six other leads are rejected because they are simple three-level chains, partial fish/isotope studies, nematode-guild diagnostics, or negative terrestrial/river/wetland searches rather than resolved 15–25-node community webs.

**Access terminology:** `ASSUMED` means a citable source and concrete node/link or diet-data location were found but the data were not independently reconciled with the primary publication in Stage 1. `ASSUMED (strong)` means complete API node/link responses or a printed matrix were inspected at discovery level. `INACCESSIBLE` means the required resolved matrix was not obtained. None of these labels is Stage-2 verification; no candidate is marked VERIFIED.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. A numerical score does not override a hard-gate failure. Scores are shown for genuine appendix models; rejected leads did not pass the initial resolved-web screen.

| Candidate id | Ecosystem | Raw data / access | Scores | Total | Tier / decisive gate |
|---|---|---|---|---:|---|
| `lake-hayq-ecopath` | Lake Hayq tropical highland lake | 15 nodes / 42 weighted links; **ASSUMED strong**, Mangal 1464 and printed Table 4 located | 3, 3, 3, 3, 1 | 13 | **Appendix** — freshwater saturation |
| `lake-tana-ecopath` | Lake Tana large turbid highland lake | 17 functional groups; feeding matrix search-indexed; **ASSUMED**, chapter closed and matrix not obtained | 3, 3, 3, 3, 3 | 15 | **Appendix** — freshwater saturation + matrix confirmation |
| `lake-koka-ecopath` | Lake Koka Rift Valley reservoir | Published weighted Ecopath model; group count and diet matrix not obtained; **INACCESSIBLE** | 3, 3, 3, 1, 1 | 11 | **Appendix** — matrix access + freshwater saturation |
| `rift-valley-lakes-ecopath` | Ziway, Hawassa and Chamo comparative models | Three unified Ecopath models; complete matrices/group counts not obtained; **INACCESSIBLE** | 3, 2, 3, 1, 2 | 11 | **Appendix** — matrix access + freshwater saturation |
| `lake-awassa-ecopath` | Lake Awassa/Hawassa | 13 groups in paper / 14 in EcoBase 76; diet matrix not obtained; **ASSUMED** | 3, 2, 3, 2, 1 | 11 | **Appendix** — below 15 nodes + freshwater saturation |
| `lake-ziway-ecopath` | Lake Ziway shallow Rift Valley lake | 11 groups; open thesis Table 6 weighted diet matrix; **ASSUMED strong** | 2, 2, 3, 2, 1 | 10 | **Appendix** — 11 nodes + thesis-only provenance + freshwater saturation |
| `lake-tinshu-abaya-ecopath` | Lake Tinshu Abaya | 7 functional groups; diet matrix in supporting information; **ASSUMED** | 3, 2, 3, 1, 1 | 10 | **Appendix** — richness + freshwater saturation |
| `bale-afroalpine-food-chain` | Bale Mountains vegetation–rodent–wolf system | Simple dynamic food chains, not a 15-node community matrix | — | — | **Rejected** — richness + unresolved raptor/community links |
| `abaya-chamo-isotope-webs` | Lakes Abaya and Chamo fish communities | One Dryad workbook of isotope/fish data; no pairwise feeding matrix | — | — | **Rejected** — partial subwebs + no edge matrix + freshwater saturation |
| `lower-omo-fish-diets` | Lower Omo River and Ethiopian Lake Turkana | Fish diversity, feeding guilds and selected diets; no whole-community matrix | — | — | **Rejected** — partial fish subweb + freshwater saturation |
| `bale-soil-nematode-webs` | Bale forest ground and suspended soils | Nematode taxa, trophic guild percentages and soil-health indices; no consumer–resource matrix | — | — | **Rejected** — guild diagnostics, not resolved edges |
| `ethiopian-terrestrial-webs` | Afroalpine, forest, savanna, dryland and farm systems | Species inventories, selected mammal diets and grazing studies; no bounded local matrix | — | — | **Rejected** — no resolved terrestrial community web |
| `ethiopian-river-wetland-webs` | Awash, Blue Nile, Baro–Akobo, Tekeze, Gilgel Gibe and non-lake wetlands | Hydrology, fisheries, contaminants, inventories and selected diets; no whole-web matrix | — | — | **Rejected** — no resolved community matrix; freshwater saturation where applicable |

## Sweep log

Searches were run 2026-12-05. Query strings below are recorded verbatim. Negative means no additional resolved Ethiopian community matrix surfaced; it does not mean a database lacks individual Ethiopian taxon records.

### Web of Life

- Direct catalogue/API: `https://www.web-of-life.es/api/v1/networks.csv` → 330 rows. All fields were searched for `ethiopia`, `abyssinia`, `tana`, `hayq`, `haik`, `hawassa`, `awassa`, `koka`, `chamo`, `abaya`, `ziway`, `langano`, `bale`, `simien`, `afar`, `danakil`, `awash`, `gibe`, `tekeze`, `baro` and `omo`. No Ethiopian food web occurred. Apparent hits were substring false positives such as Pantanal, Kustanai and Soricomorpha, or non-trophic networks.

### GloBI

- Web queries: `site:globalbioticinteractions.org Ethiopia "food web" trophic`; `site:globalbioticinteractions.org "Lake Hayq" OR "Lake Tana" OR "Lake Awassa"`.
- Results were a generic food-web map and individual taxon-interaction search pages, including a Lake Tana barb reference, not a bounded Ethiopian community web. GloBI remains useful for Stage-2 taxon/link checks but was not treated as a substitute for a source matrix.

### Mangal

- Direct APIs: `GET https://mangal.io/api/v2/dataset?count=10000` → 175 datasets; `GET https://mangal.io/api/v2/network?count=10000` → 1,487 networks. Records were searched for the same Ethiopian place names and by the bounding box 32.5–48°E, 3–15°N.
- The only in-scope network was `fetahi_et_al_2011`, dataset 94/network 1464, at 11.344538°N, 39.711131°E. `GET /api/v2/reference/93` supplied the citation and DOI. `GET /api/v2/node?network_id=1464&count=10000` returned 15 nodes; `GET /api/v2/interaction?network_id=1464&count=10000` returned 42 directed diet-composition links. Network metadata say `all_interactions:false`; interaction methods are `laboratory observation, literature and model`.

### Netzschleuder

- Direct catalogue/API: `GET https://networks.skewed.de/api/nets` → 829 entries, searched for the same Ethiopian place names. No Ethiopian network or Hayq mirror occurred. The only apparent `omo` hits were comorbidity networks, not ecology.

### Ecopath / EcoBase

- Discovery queries: `"Lake Tana" Ecopath diet matrix food web`; `Ethiopia Rift Valley lake "food web" trophic model`; `"Trophic Interactions in Lake Tana" PDF diet matrix functional groups`; `"Lake Koka" Ecopath PDF diet matrix Tesfaye Wolff`; `"Food web modeling and network analysis" Ethiopian Rift Valley lakes supplementary diet matrix`; `site:ecobase.ecopath.org Ethiopia Lake Hayq Awassa Koka Tana Ecopath`.
- Model/count queries: `"Modeling trophic interactions" "Lake Koka" "functional groups"`; `"Trophic Interactions in Lake Tana" Fetahi authors 2012 17`; `"Food Web Modeling and Network Analysis Unravel" "functional groups"`; `"Lake Hayq" "16 functional groups" Ecopath`; `"Trophic Status and Ecosystem Functioning" "Tinshu Abaya" "seven functional groups"`; `Ethiopia "Ecopath" lake reservoir "functional groups" -Hayq -Awassa -Tana -Koka -Ziway -Tinshu`.
- Matrix/source follow-up: `"Lake Koka" "diet composition" Ecopath "groups" Tesfaye`; `"Lake Tana" "feeding matrix" 17 Ecopath Wondie`; `"Lake Koka" Ecopath "Waterfowl" "Detritus" "functional"`; `"Food web modeling" "Ziway" "Hawassa" "Chamo" 2025 126297 DOI`; `site:etd.aau.edu.et Ecopath Ethiopia food web`; `Ethiopia Ecopath thesis "diet matrix" lake reservoir`; `"Ecosystem structure, trophic link and functioning" Ziway Hailu 2011 11 functional groups`.
- Named-system checks: `"Gilgel Gibe" Ecopath OR "food web" trophic model`; `"Tekeze Reservoir" Ecopath OR "food web" trophic model`; `"Lake Abaya" OR "Lake Chamo" Ecopath "diet matrix"`; `"Lake Langano" OR "Lake Abijata" OR "Lake Shala" Ecopath "food web"`.
- The complete EcoBase catalogue (`http://ecobase.ecopath.org/index.php?action=base`; 368,755 characters) was searched for the Ethiopian place-name set. Only Lake Awassa was listed. `http://ecobase.ecopath.org/php/protect/base_model.php?lang=&provenance=web&ident=&pass=&action=base&model=76` reports model 76, Lake Awassa, Ethiopia, 2003–2004, lake, 14 Ecopath groups and one fleet. The peer-reviewed abstract says 13 functional groups including two ontogeny groups; that count discrepancy must not be silently resolved.
- OpenAlex metadata queries used the four titles `Food Web Modeling and Network Analysis Unravel Contrasting Ecosystem Functions in Ethiopian Rift Valley Lakes`, `Trophic Interactions in Lake Tana a Large Turbid Highland Lake in Ethiopia`, `Modeling trophic interactions and the impact of an introduced exotic carp species in the Rift Valley Lake Koka Ethiopia`, and `Trophic Status and Ecosystem Functioning of Tropical Lake Tinshu Abaya Ethiopia`. DOI record lookups were `10.1016/j.limno.2025.126297`, `10.1016/j.ecolmodel.2018.04.003`, `10.1016/b978-0-444-59396-2.00014-6`, `10.1002/iroh.70018`, `10.1016/j.ecolmodel.2006.10.010` and `10.1111/j.1365-2664.2010.01943.x`. Equivalent Crossref title queries returned HTTP 429; OpenAlex supplied the metadata used here. OpenAlex marks the 2025 comparison, Koka, Tana and Tinshu Abaya records closed with no repository full text.

### figshare / Zenodo / Dryad

- Queries: `site:figshare.com Ethiopia "food web" trophic matrix`; `site:zenodo.org Ethiopia "food web" trophic matrix`; `site:datadryad.org Ethiopia "food web" trophic`.
- No Ethiopian resolved adjacency/diet-matrix deposit surfaced. Dryad `doi:10.5061/dryad.fn368` is the Abaya–Chamo isotope/fish dataset assessed below, not an edge-list deposit. Its dataset, version and file APIs were inspected: `https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.fn368`, `/api/v2/versions/14883`, and `/api/v2/versions/14883/files`. The only file is `Lemmens et al., Functional Ecology.xlsx` (34,554 bytes), described as isotopic food-web-component and fish-community data.

### Primary literature — broad terrestrial and soil

- Broad queries: `Ethiopia "food web" trophic matrix ecology`; `Ethiopia "trophic network" ecosystem food web`; `Ethiopia terrestrial "food web" matrix community ecology`; `Ethiopia forest "food web" community trophic interactions`; `Ethiopia agroecosystem "quantitative food web" arthropod`; `Ethiopia "trophic interactions" "community matrix" ecology`; `Ethiopia "food web" "edge list" OR "adjacency matrix" OR "interaction matrix"`; `"trophic matrix" Ethiopia ecosystem -Lake -Tana -Hayq`; `"Food web structure" Ethiopia terrestrial lake -Hayq -Tana -Awassa -Koka -Ziway -Hawassa -Chamo -Abaya`.
- Afroalpine queries: `"Bale Mountains" "food web" Ethiopian wolf trophic`; `"Limits to exploitation" Ethiopian wolves food web PDF Vial 2011`; `"Limits to exploitation" "functional groups" wolves rodents vegetation`; `"Ethiopian wolf" "food web model" vegetation rodents cattle Vial Haydon`; `"Simien Mountains" "food web" trophic`.
- Dryland/savanna queries: `Ethiopia Afar Danakil desert "food web" trophic ecology`; `Ethiopia savanna "food web" trophic matrix Mago Nech Sar Omo`; `Ethiopia termite dung carrion "food web" trophic`.
- Soil/agroecosystem queries: `Ethiopia "soil food web" trophic network`; `"Composition and Structure of the Nematode Communities" Bale National Park trophic groups DOI`; `Ethiopia "aboveground food web" OR "belowground food web"`; `Ethiopia coffee "food web" arthropod trophic network`.
- These searches found the three-level Bale food-chain model, single-predator or rodent diets, mammal inventories, grazing experiments and nematode-guild indices. No bounded Ethiopian terrestrial matrix with 15–25 source-faithful nodes was found.

### Primary literature — rivers, wetlands and isotope/diet studies

- Queries: `Ethiopia wetland river "food web" trophic network Awash Omo Baro`; `"Awash River" "food web" trophic ecology Ethiopia`; `"Omo River" Ethiopia "food web" trophic ecology`; `"Blue Nile" Ethiopia "food web" trophic network`; `"Gambella" wetland "food web" trophic Ethiopia`; `"Intra- and interspecific niche variation" Ethiopia lakes food web Dryad`.
- Results were river-flow/hydrology work, fisheries and feeding-guild studies, contaminant transfer, isotope niches, and wetland inventories. These do not supply pairwise consumer–resource edges. Lake Turkana already has a Kenya/Africa research record and was not promoted as a new Ethiopia-only web.

### Primary literature — named lake-model checks

- Queries: `"Food web structure" "Lake Hayq" PDF feeding matrix`; `"Food web structure and trophic interactions" "Nauplii" "Rotifers" "Ciliate" "Tilapia" Hayq groups`; `"Trophic Status and Ecosystem Functioning" "Tinshu Abaya" "seven functional groups"`.
- Hawassa University's open *Bibliography of Aquatic Sciences, Fisheries and Aquaculture in Ethiopia* was downloaded and all occurrences of `Ecopath`, `food web`, `trophic model` and `trophic interactions` were inspected. It corroborated the Hayq, Tana and Awassa models plus Abaya–Chamo food-web thesis work; it did not reveal another resolved model.
- The University of Vienna PHAIDRA dissertation download `https://phaidra.univie.ac.at/api/object/o:1267681/download` was attempted as an alternative Hayq source. Search indexing confirms its diet-matrix text, but direct access returned an Anubis proof-of-work HTML page rather than a PDF. The Mangal mirror and publisher/search-indexed article remain the discovery-level access routes.

**Documents and records actually inspected:** Web of Life networks CSV; complete Mangal dataset/network catalogues, dataset 94, network 1464, reference 93, all 15 node records and all 42 interaction records; Netzschleuder catalogue/API; complete EcoBase catalogue and model 76; [Fetahi et al. Hayq bibliographic record](https://ideas.repec.org/a/eee/ecomod/v222y2011i3p804-813.html); [Wondie et al. Tana chapter record](https://www.sciencedirect.com/science/article/abs/pii/B9780444593962000146) and OpenAlex metadata; [Tesfaye & Wolff Koka record](https://ideas.repec.org/a/eee/ecomod/v378y2018icp26-36.html); [Hailu et al. 2025 DOI metadata](https://doi.org/10.1016/j.limno.2025.126297); [Fetahi & Mengistou Awassa record](https://ideas.repec.org/a/eee/ecomod/v201y2007i3p398-408.html); the complete open [Hailu Lake Ziway thesis](https://etd.aau.edu.et/bitstreams/eff34d53-2835-4412-bf4d-f448110eb016/download), especially Table 1 and Table 6; [Getachew et al. Tinshu Abaya record](https://onlinelibrary.wiley.com/doi/10.1002/iroh.70018); [Vial's Glasgow thesis abstract](https://theses.gla.ac.uk/2012/) and [published Bale model abstract](https://agris.fao.org/search/en/providers/122535/records/65df776db766d82b1801d2f7); the [Bale Mountains trophic-interactions project page](https://balemountains.org/research/ecosystem-research/trophic-interactions/); [Dryad fn368 metadata and file manifest](https://datadryad.org/dataset/doi:10.5061/dryad.fn368); [Migunova & Rybalov soil-nematode abstract](https://journals.rcsi.science/0032-180X/article/view/308811); and the open Hawassa University aquatic bibliography. Discovery-level inspection is not independent Stage-2 verification.

## Tier 1 — build next

None.

## Tier 2 — backlog

None.

## Appendix — recorded, not planned under current gates

### Lake Hayq Ecopath model, Ethiopia — `lake-hayq-ecopath`
- **Biome / Region:** Tropical highland freshwater lake · Lake Hayq, South Wollo · **Lat/Lng:** 11.3445, 39.7111 (Mangal point)
- **Source:** Fetahi, T., Schagerl, M., Mengistou, S. & Libralato, S. (2011). Food web structure and trophic interactions of the tropical highland lake Hayq, Ethiopia. *Ecological Modelling* 222(3):804–813. DOI [10.1016/j.ecolmodel.2010.09.038](https://doi.org/10.1016/j.ecolmodel.2010.09.038). Mangal dataset 94, network 1464, reference 93.
- **Data access:** **ASSUMED (strong), not independently verified.** Mangal returned the complete 15-node list and 42 directed weighted links with `diet composition` values. Search-indexed article text identifies Table 4 as the feeding matrix. The publisher article is restricted and the alternative PHAIDRA dissertation download was bot-challenged, so Stage 2 would still need to reconcile every API node/value with the printed matrix and resolve `all_interactions:false`.
- **Raw size:** 15 nodes / 42 weighted links · **Aggregation plan:** use the 15 source groups 1:1 if independently verified; do not split pooled zooplankton, birds or basal groups.
- **Data type:** weighted diet fractions · **Provenance:** empirical/model synthesis from 2007–2009 field data, laboratory observations, literature and Ecopath balancing.
- **Hard gates:** publication pass · concrete matrix access provisional pass · 15-node richness pass exactly · trophic layout pass · biome not saturated: **fail** (freshwater has three live webs).
- **Scores:** data 3 · story 3 · geography 3 · cost 3 · recognition 1 = **13**
- **Tier:** appendix · **Notes:** Introduced Nile tilapia filling a planktivore niche and changing system maturity is a clear cascade story. Mangal's automatic taxonomy is unsafe for direct curation: for example, `Cladocerans` maps to *Dilar nevadensis*, `Nauplii` to *Aegerita crustacea*, and `Ciliates` to *Polydora ciliata*. Preserve `original_name` groups and require primary-source reconciliation if freshwater policy changes.

### Lake Tana Ecopath model, Ethiopia — `lake-tana-ecopath`
- **Biome / Region:** Large turbid tropical highland freshwater lake · Lake Tana, Amhara · **Lat/Lng (approx):** 12.0, 37.3
- **Source:** Wondie, A., Mengistou, S. & Fetahi, T. (2012). Trophic Interactions in Lake Tana, a Large Turbid Highland Lake in Ethiopia. In Jordán, F. & Jørgensen, S.E. (eds.), *Models of the Ecological Hierarchy: From Molecules to the Biosphere*, Developments in Environmental Modelling 25, pp. 217–235. DOI [10.1016/B978-0-444-59396-2.00014-6](https://doi.org/10.1016/B978-0-444-59396-2.00014-6).
- **Data access:** **ASSUMED.** The chapter abstract/search record explicitly reports 17 functional groups and a feeding matrix assembled from Lake Tana diet studies. The chapter is closed, OpenAlex found no repository full text, and the matrix itself was not obtained. No EcoBase entry was found.
- **Raw size:** 17 functional groups / links not counted · **Aggregation plan:** potentially use the 17 source groups 1:1 after the actual matrix and group definitions are obtained; do not infer groups from separate labeobarb diet papers.
- **Data type:** weighted Ecopath diet fractions · **Provenance:** empirical/model synthesis from local fish, plankton and diet studies.
- **Hard gates:** publication pass · matrix gate unresolved · 17-node aggregation pass in principle · trophic layout pass · freshwater saturation **fail**.
- **Scores:** data 3 · story 3 · geography 3 · cost 3 · recognition 3 = **15**
- **Tier:** appendix · **Notes:** The Blue Nile source, endemic labeobarb radiation, small-barbs/detritus pathways and fisheries provide exceptional narrative potential. The Tier-1-range score cannot override saturation or missing matrix access. Revisit only after a freshwater-policy decision and retrieval of the chapter matrix.

### Lake Koka Ecopath model, Ethiopia — `lake-koka-ecopath`
- **Biome / Region:** Rift Valley freshwater reservoir on the Awash River · **Lat/Lng (approx):** 8.42, 39.05
- **Source:** Tesfaye, G. & Wolff, M. (2018). Modeling trophic interactions and the impact of an introduced exotic carp species in the Rift Valley Lake Koka, Ethiopia. *Ecological Modelling* 378:26–36. DOI [10.1016/j.ecolmodel.2018.04.003](https://doi.org/10.1016/j.ecolmodel.2018.04.003).
- **Data access:** **INACCESSIBLE.** The abstract documents a balanced local Ecopath model, but no open full text or repository copy was found and neither the complete diet matrix nor a reliable group count was obtained. No EcoBase entry was found.
- **Raw size:** not established · **Aggregation plan:** cannot be approved until the source groups and diet matrix are retrieved.
- **Data type:** weighted Ecopath diet/flow data · **Provenance:** empirical/model synthesis from in-situ surveys and lake-specific literature.
- **Hard gates:** publication pass · matrix access **fail** · aggregation unresolved · trophic layout likely · freshwater saturation **fail**.
- **Scores:** data 3 · story 3 · geography 3 · cost 1 · recognition 1 = **11**
- **Tier:** appendix · **Notes:** Introduced carp appears to use a detrital niche rather than dominate the web, while fish-eating birds consume 5.8 t km⁻² yr⁻¹, almost twice the fishery catch in the abstract. Those are useful stories, not substitutes for the matrix.

### Comparative Ziway–Hawassa–Chamo Ecopath models, Ethiopia — `rift-valley-lakes-ecopath`
- **Biome / Region:** Three Ethiopian Rift Valley freshwater lakes · **Lat/Lng (approx):** 7.9, 38.4 for the central Rift Valley study region; each lake requires its own pin if ever used.
- **Source:** Hailu, M., Mengistou, S. & Fetahi, T. (2025). Food web modeling and network analysis unravel contrasting ecosystem functions in Ethiopian Rift Valley lakes. *Limnologica* 116:126297. DOI [10.1016/j.limno.2025.126297](https://doi.org/10.1016/j.limno.2025.126297).
- **Data access:** **INACCESSIBLE.** The abstract confirms a unified Ecopath-with-Ecosim comparison of Ziway, Hawassa and Chamo. The article is closed, OpenAlex found no repository full text, and no complete model matrices or group counts were obtained.
- **Raw size:** three models; group counts not established · **Aggregation plan:** assess each lake separately after matrix retrieval; never merge the three into one synthetic web.
- **Data type:** weighted Ecopath/network-analysis models · **Provenance:** empirical/model comparison.
- **Hard gates:** publication pass · matrix access **fail** · aggregation unresolved · trophic layout pass · freshwater saturation **fail**.
- **Scores:** data 3 · story 2 · geography 3 · cost 1 · recognition 2 = **11**
- **Tier:** appendix · **Notes:** A shared modelling framework could clarify why the lakes function differently, but comparative network metrics are not edge data. This paper does not make the older 11-group Ziway thesis or 13/14-group Awassa model buildable.

### Lake Awassa/Hawassa Ecopath model, Ethiopia — `lake-awassa-ecopath`
- **Biome / Region:** Rift Valley freshwater lake · **Lat/Lng (approx):** 7.05, 38.47
- **Source:** Fetahi, T. & Mengistou, S. (2007). Trophic analysis of Lake Awassa (Ethiopia) using mass-balance Ecopath model. *Ecological Modelling* 201(3):398–408. DOI [10.1016/j.ecolmodel.2006.10.010](https://doi.org/10.1016/j.ecolmodel.2006.10.010). EcoBase model 76.
- **Data access:** **ASSUMED.** The peer-reviewed abstract reports 13 functional groups including two ontogeny groups; EcoBase reports 14 Ecopath groups for 2003–2004. The article's diet matrix was not obtained, and the 13/14 discrepancy was not reconciled.
- **Raw size:** 13 groups in the paper / 14 in EcoBase · **Aggregation plan:** none that reaches the 15-node minimum without adding unmeasured compartments; do not add a node merely to pass richness.
- **Data type:** weighted Ecopath diet/flow data · **Provenance:** empirical/model synthesis from November 2003–August 2004 fieldwork and literature.
- **Hard gates:** publication pass · matrix location provisional · 15-node richness **fail** · trophic layout pass · freshwater saturation **fail**.
- **Scores:** data 3 · story 2 · geography 3 · cost 2 · recognition 1 = **11**
- **Tier:** appendix · **Notes:** Detritus and phytoplankton are underused while consumers have high ecotrophic efficiency. This remains a small lake model even if the registry count is used.

### Lake Ziway MSc Ecopath model, Ethiopia — `lake-ziway-ecopath`
- **Biome / Region:** Shallow Rift Valley freshwater lake · **Lat/Lng (approx):** 8.0, 38.8
- **Source:** Hailu, M. (2011). *Ecosystem structure, trophic link and functioning of a shallow rift valley lake: the case of Lake Ziway (Ethiopia).* MSc thesis, Addis Ababa University. [Open thesis](https://etd.aau.edu.et/bitstreams/eff34d53-2835-4412-bf4d-f448110eb016/download).
- **Data access:** **ASSUMED (strong).** The complete thesis was inspected. Table 1 defines 11 functional groups; Table 6 prints their diet composition. No independent transcription or reconciliation was performed in Stage 1.
- **Raw size:** 11 functional groups / links not counted · **Aggregation plan:** none that reaches 15 nodes without inventing new compartments.
- **Data type:** weighted diet composition plus Ecopath parameters · **Provenance:** thesis field study/model, September 2010–March 2011 sampling and lake-specific literature.
- **Hard gates:** thesis located but current peer-reviewed/agency/database provenance gate **fail** · open matrix provisional pass · richness **fail** · trophic layout pass · freshwater saturation **fail**.
- **Scores:** data 2 · story 2 · geography 3 · cost 2 · recognition 1 = **10**
- **Tier:** appendix · **Notes:** Waterfowl, catfish, introduced carp, tilapia, barbs, *Garra*, benthos, zooplankton, phytoplankton and macrophytes form a coherent but undersized web. The separate 2025 comparative paper cannot be used to upgrade this thesis without its own matrix.

### Lake Tinshu Abaya Ecopath model, Ethiopia — `lake-tinshu-abaya-ecopath`
- **Biome / Region:** Tropical freshwater lake · **Lat/Lng (approx):** 6.85, 38.25
- **Source:** Getachew, Y., Tesfaye, M., Kifle, D., Hailu, M. & Fetahi, T. (2025). Trophic Status and Ecosystem Functioning of Tropical Lake Tinshu Abaya, Ethiopia: A Mass-Balance Modeling Approach. *International Review of Hydrobiology* 110(2):100–108. DOI [10.1002/iroh.70018](https://doi.org/10.1002/iroh.70018).
- **Data access:** **ASSUMED.** The abstract explicitly lists seven groups and the search record identifies Supporting Information S1 diet-matrix material. The article is closed and the complete matrix was not obtained.
- **Raw size:** 7 functional groups · **Aggregation plan:** none that meets the 15-node minimum without adding unmeasured taxa.
- **Data type:** weighted Ecopath diet/flow data · **Provenance:** empirical/model synthesis from March–August 2022 fish, diet and plankton data.
- **Hard gates:** publication pass · supporting matrix provisional · richness **fail** · trophic layout pass · freshwater saturation **fail**.
- **Scores:** data 3 · story 2 · geography 3 · cost 1 · recognition 1 = **10**
- **Tier:** appendix · **Notes:** The seven groups are detritus, phytoplankton, herbivorous and carnivorous zooplankton, zoobenthos, Nile tilapia and birds. Four trophic levels and a connectivity index do not make this a sufficiently rich atlas web.

## Rejected in sweep

### Bale Mountains afroalpine food chains — `bale-afroalpine-food-chain`
Vial, F., Macdonald, D.W. & Haydon, D.T. (2011). Limits to exploitation: dynamic food web models predict the impact of livestock grazing on Ethiopian wolves *Canis simensis* and their prey. *Journal of Applied Ecology* 48(2):340–347. DOI [10.1111/j.1365-2664.2010.01943.x](https://doi.org/10.1111/j.1365-2664.2010.01943.x). The abstract and Vial's open thesis description explicitly call these simple dynamic food-chain models linking vegetation, rodents and wolves under livestock grazing. This is a valuable three-level dynamical model, not a resolved 15–25-node community web. The Bale Mountains Ecosystem Project separately states that numerical/functional responses of raptors and regulatory effects of wolf and raptor predation remain unmeasured. Combining separate rodent, wolf and raptor studies into a charismatic web would be a new composite requiring separate scope and evidence, not an empirical web discovered here.

### Abaya–Chamo stable-isotope fish webs — `abaya-chamo-isotope-webs`
Lemmens, P., Teffera, F.E., Wynants, M., Govaert, L., Deckers, J., Bauer, H., Woldeyes, F., Brendonck, L., Bouillon, S. & De Meester, L. (2017). Intra- and interspecific niche variation as reconstructed from stable isotopes in two ecologically different Ethiopian Rift Valley lakes. *Functional Ecology*. DOI [10.1111/1365-2435.12852](https://doi.org/10.1111/1365-2435.12852); [Dryad doi:10.5061/dryad.fn368](https://datadryad.org/dataset/doi:10.5061/dryad.fn368). The study compares fish-community isotope niches and Bayesian mixing-model source contributions. Dryad contains one isotope/fish-community workbook, not a pairwise adjacency or diet matrix. Basal sources and fish do not constitute a resolved whole-lake web, and freshwater saturation independently applies.

### Lower Omo fish feeding guilds — `lower-omo-fish-diets`
The Addis Ababa University thesis *Fish Diversity, Community Structure, Feeding Ecology, and Fisheries of Lower Omo River and the Ethiopian Part of Lake Turkana, East Africa* reports fish guild structures, seasonal diet changes and dietary-overlap indices for selected species. These are partial fish-diet subwebs, not a bounded river/lake community matrix with producers, invertebrates and predators. Existing Lake Turkana research also records a historical Kenyan lake model; that separate candidate was not relabelled Ethiopian.

### Bale forest and suspended-soil nematode diagnostics — `bale-soil-nematode-webs`
Migunova, V.D. & Rybalov, L.B. (2025). Composition and Structure of the Nematode Communities in Nitisols, Acrisols, and Suspended Soils of Bale National Park (Southeastern Ethiopia). *Eurasian Soil Science* 58. DOI [10.31857/S0032180X25100082](https://doi.org/10.31857/S0032180X25100082). The paper counts nematode taxa and trophic groups and calculates maturity/disturbance indices. Its statement that the soil “trophic webs” are mature is an index interpretation, not a consumer–resource edge matrix. Guild percentages cannot be converted into pairwise links.

### Other Ethiopian terrestrial systems — `ethiopian-terrestrial-webs`
Searches across Bale and Simien afroalpine habitats, Harenna and coffee forests, Mago/Nech Sar/Omo savannas, Afar/Danakil drylands, farms, carrion/dung systems and soils found inventories, habitat selection, grazing experiments and selected diets rather than a resolved local matrix. Ethiopian wolf, spotted hyena, civet, gelada, rodent and other single-consumer diet studies cannot be stitched into a purported empirical national web. No desert or non-forest terrestrial candidate passed the matrix gate.

### Ethiopian rivers and non-lake wetlands — `ethiopian-river-wetland-webs`
Named searches for the Awash, Blue Nile, Omo, Baro–Akobo, Tekeze, Gilgel Gibe, Gambella and other wetlands found hydrology, fisheries, water quality, contaminants, bird/habitat inventories and selected fish diets. No whole-river, floodplain or non-lake wetland matrix was found. Freshwater saturation applies to these aquatic systems as well; reclassifying a lake model as wetland would not satisfy the biome gate.

### Other exclusions and false positives
- **Paleo diets and Shungura fossil assemblages:** outside the modern-ecosystem product surface and not resolved modern webs.
- **Contaminant trophic-transfer studies in Ziway, Koka and other lakes:** biomagnification factors and isotope-derived trophic positions are not full community matrices.
- **Individual tilapia, catfish, barb and carnivore diets:** useful inputs behind some models, but not additional whole-web candidates.
- **Pollination and host–parasite networks:** different product surface.
- **Database substring hits:** Pantanal, Kustanai, Soricomorpha and comorbidity records were discarded rather than treated as Ethiopian evidence.

## Recommendation

Park Ethiopia under `researched/notbuildable/` and do not repeat the sweep without explicit new evidence or a policy change. There is no Tier 1/2 candidate to send to Stage 2. Lake Hayq and Lake Tana should not be lost: both are plausible 1:1 source-group webs with high scores, but freshwater saturation blocks them now, and Tana still needs matrix retrieval. The most useful genuinely new evidence would be a resolved Ethiopian afroalpine, desert, forest or non-lake wetland community matrix. For Bale, that means measured multi-consumer/multi-prey links rather than another simple food-chain or single-diet study; for soils, pairwise edges rather than nematode indices; for rivers and wetlands, a complete local matrix rather than isotope niches or feeding guilds.
