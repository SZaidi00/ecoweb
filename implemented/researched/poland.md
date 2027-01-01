# Region: Poland — terrestrial, freshwater, wetland, estuarine & Polish coastal waters
**Researched:** 2026-12-04 · **Status:** complete (Stage 1 — awaiting independent verification)

**Scope:** Poland as one country-scale target, including terrestrial and forest-floor systems, inland freshwaters and wetlands, the Polish parts of transboundary Białowieża Forest and Szczecin Lagoon, and locally bounded Polish Baltic coastal webs. Country-scale scope is consistent with the earlier Germany, Ireland, Netherlands, Scotland and Spain sweeps. Whole-Baltic models already in the ledger were not relabeled as Polish. European or global metawebs were not treated as local Polish community webs. Pollination-only and host–parasitoid-only networks are outside the current product surface.

**Previous records:** No Poland file or candidate was present in `researched/`, `researched/notbuildable/`, `verified/`, `implemented/` or the sweep ledger. Existing Baltic and European candidates were not re-scored, and no verified or implemented columns were changed.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: marine 8 (saturated), freshwater 3 (saturated), grassland 3 (saturated), estuary 10 (saturated), terrestrial forest 2, wetland 1 and desert 1. No Polish web is live. Marine, freshwater, grassland and estuarine candidates are therefore appendix-only even when their matrices and numerical scores are strong. A source-honest temperate-forest web remains eligible.

**Outcome:** one Tier 1 candidate passes discovery-level gates, with a major aggregation and scope warning; no Tier 2 candidate was found. `bialowieza-seasonal-vertebrate-web` has open seasonal matrices, predator-diet tables and diet-derived biomass weights archived on Zenodo. Its 145-node, 501-relationship network must be reduced to 15–25 nodes without cherry-picking charismatic species, and it is a predator–prey subweb rather than a complete plant-to-carnivore forest web. The Great Lagoon model is a strong 45-group estuarine dataset but is blocked by estuary saturation. Puck Bay has only 12 groups. Lake Flosek is an excellent long-term liming study, but no complete resolved matrix was obtained and freshwater is saturated. Three further candidates were rejected for missing matrices, conference-abstract-only provenance, or both.

**Access terminology:** `ASSUMED` means a citable source and concrete matrix location were found but the matrix was not independently curated or fully reconciled with the primary paper in Stage 1. `INACCESSIBLE` means the required node/edge data were not obtained. Neither label is Stage-2 verification. Some public archives were downloaded and counted at discovery level; this does not change the Stage-1 `ASSUMED` label.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. “Matrix” means the node/link, feeding-preference, flow or diet data needed for curation, not merely a food-web figure, isotope series or species-abundance table. A numerical score does not override a hard-gate failure.

| Candidate id | Ecosystem | Biome | Raw size | Data access | Scores | Total | Tier / decisive gate |
|---|---|---|---:|---|---|---:|---|
| `bialowieza-seasonal-vertebrate-web` | Polish Białowieża Forest, summer and winter vertebrate predator–prey web | Temperate forest | 142 taxa + 3 resource groups; 501 reported relationships; 21 predators / 124 food sources | ASSUMED strong; Zenodo matrices, monograph diet tables and processed weights inspected | 3, 3, 3, 1, 2 | 12 | **1 — high-curation-risk; partial-subweb scope** |
| `great-lagoon-szczecin` | Great Lagoon, Polish Szczecin/Oder Lagoon | Estuary/lagoon | 45 trophic-functional components | ASSUMED strong; open book chapter, trophic-link matrix and food-composition tables | 3, 3, 2, 2, 2 | 12 | Appendix — estuary saturation |
| `puck-bay-ecopath` | Puck Bay, Gulf of Gdańsk | Coastal brackish marine | 12 Ecopath groups + 1 fleet | ASSUMED strong; paper diet appendix and EcoBase 494 | 3, 2, 2, 1, 2 | 10 | Appendix — richness + marine saturation |
| `lake-flosek-liming` | Lake Flosek humic-lake liming experiment | Freshwater lake | Not established from a resolved matrix | INACCESSIBLE complete pairwise matrix; special issue and chapter records located | 2, 3, 2, 1, 1 | 9 | Appendix — access + freshwater saturation |
| `bialowieza-mammal-isotopes` | Białowieża mammal community, 1946–2011 | Temperate forest | 687 hair samples / 50 mammal species | Isotope data open; INACCESSIBLE feeding edges because none were measured | 2, 2, 3, 1, 2 | 10 | **Rejected — no consumer–resource matrix** |
| `gulf-of-gdansk-ewe` | Gulf of Gdańsk coastal ecosystem, 2004–2006 | Coastal marine | 17 groups including detritus | INACCESSIBLE model/diet matrix; conference abstract only | 2, 3, 2, 3, 2 | 12 | **Rejected — provenance + access + marine saturation** |
| `polish-forest-carrion-succession` | Western Polish forest pig-carrion arthropod succession | Temperate forest carrion | Multiple carcasses, seasons and forest types; no resolved web count | INACCESSIBLE feeding matrix; residency/succession tables only | 2, 2, 3, 1, 1 | 9 | **Rejected — no resolved feeding links** |

## Sweep log

Searches were run 2026-12-04. Query strings below are recorded verbatim. A zero-hit result means that no resolved Polish community matrix surfaced; it does not prove that a database has no Polish taxon records. Direct APIs, archives and document probes are logged separately from web queries.

### Web of Life

- Web query: `site:web-of-life.es Poland "food web"` → only `A_HP_033`, a Polish host–parasite network.
- Direct catalog/API: `https://www.web-of-life.es/api/v1/networks.csv` → 330 network rows. All fields were searched for `poland`, `polish`, `bialowieza`, `białowieża`, `vistula`, `wisla`, `wisła`, `gdansk`, `gdańsk`, `puck`, `szczecin`, `mikolajskie`, `mikołajskie`, `luknajno`, `łuknajno`, `sniardwy`, `śniardwy`, `biebrza`, `tatra`, `tatr`, `carpath`, `karkonosze`, `kampinos`, `wielkopolska`, `masur` and `mazur`.
- The sole Polish record was `A_HP_033` (Hadfield et al. 2013), with 47 species and 198 host–parasite interactions. It is outside the current product surface; no Polish food web was present.

### GloBI

- Web queries: `site:globalbioticinteractions.org Poland "food web" trophic`; `site:github.com/globalbioticinteractions Bialowieza food web`; `site:globalbioticinteractions.org Bialowieza "Saavedra"` → generic species searches and unrelated datasets; no bounded Polish whole-community matrix.
- API probes used `GET https://api.globalbioticinteractions.org/interaction?sourceDOI=<doi>&interactionType=eats&resultType=json` for `10.1890/15-1013.1`, `10.1111/1365-2656.13227`, `10.1111/gcb.17045` and `10.2478/9788376560502.p2`. Each returned HTTP 403, so no source-specific interaction count was inferred.
- GloBI remains useful for Stage-2 taxon-level cross-checks, not as a replacement for the archived Białowieża matrices.

### Mangal

- Web query: `site:mangal.io Poland "food web" network` → no useful whole-community result.
- Direct APIs: `GET https://mangal.io/api/v2/dataset?count=10000` → 175 datasets; `GET https://mangal.io/api/v2/network?count=10000` → 1,487 networks. Records were searched using the scope terms listed under Web of Life.
- Seven Polish `kolpelke_2007` networks were found at Narewa, Toruń, Wałcz, Dąbrówka, Grabnik, Spytkowo and Kruklanki (network ids 4697, 4698, 4701, 4708, 4709, 4715 and 4717). These are willow-galling sawfly/natural-enemy subwebs, not whole-community food webs. Network 1045 is the same Polish flea/mammal host–parasite dataset as Web of Life `A_HP_033`.

### Netzschleuder

- Web query: `site:networks.skewed.de Poland foodweb "food web"` → no useful result.
- Direct catalog API: `https://networks.skewed.de/api/nets` → 829 network names; no Polish location or Białowieża-named network.
- The complete `gateway_foodwebs.csv.zip` archive was downloaded: 19,212 node rows and 222,151 edge rows. Node locations and web names were searched using the scope terms above. No Polish GATEWAy location was found; substring matches in taxon names and non-Polish place names were discarded after record-level inspection.

### Ecopath / EcoBase publications and aquatic network models

- Broad queries: `Poland Ecopath food web model diet matrix`; `Poland "Ecopath" "Puck Bay" food web`; `Poland "Ecopath" "Gulf of Gdansk" food web diet matrix`; `Poland "Ecopath" "Vistula Lagoon" food web diet matrix`; `Poland "Ecopath" "Szczecin Lagoon" food web diet matrix`; `"Polish Baltic" "food web" Ecopath model local`; `"Poland" "EcoBase" Ecopath model lake`; `"Poland" "food web" "diet matrix"`.
- Szczecin queries: `"The Szczecin Lagoon Ecosystem" 45 trophic functional components diet matrix`; `"Part 2. A MODEL OF THE GREAT LAGOON FOOD WEB" authors`; `"Great Lagoon" "EcoBase" food web`; `"Szczecin Lagoon" "diet matrix" Witek Wolnomiejski`; `"Great Lagoon" "Table 2.21" food web`; `"Great Lagoon" "diet composition" 45 components`; `site:degruyterbrill.com/document/doi/10.2478/9788376560502.p2 "diet" "Table"`; `site:degruyterbrill.com/document/doi/10.2478/9788376560502.p2 "matrix"`; `site:degruyterbrill.com/document/doi/10.2478/9788376560502.p2 "food composition"`; `"A MODEL OF THE GREAT LAGOON FOOD WEB" "diet"`; `"A MODEL OF THE GREAT LAGOON FOOD WEB" "Table 2.15"`; `"A MODEL OF THE GREAT LAGOON FOOD WEB" "Table 2.16"`; `"A MODEL OF THE GREAT LAGOON FOOD WEB" "Table 2.17"`; `"A MODEL OF THE GREAT LAGOON FOOD WEB" "Table 2.18"`; `"A MODEL OF THE GREAT LAGOON FOOD WEB" "Table 2.19"`; `"A MODEL OF THE GREAT LAGOON FOOD WEB" "Table 2.21"`.
- Puck Bay queries: `"Puck Bay" "396" Ecopath groups`; `"Puck Bay" "functional groups" Ecopath Tomczak`; `"Puck Bay" "diet matrix" Ecopath`; `"Puck Bay" "12 common functional groups"`; `"494" "Poland" "EcoBase"`; `"Analysis of trophic networks and carbon flows" 2009 DOI Tomczak`.
- Gulf of Gdańsk queries: `"Gulf of Gdansk" "Ecopath and Ecosim as tools" 2019`; `"Ecopath and Ecosim as tools in foodweb understanding" Calkiewicz Drgas Smolinski authors`.
- Vistula Lagoon queries: `"Vistula Lagoon" "food web" model trophic network`; `"Poland" "EcoBase" Ecopath model lake`.
- EcoBase's full model index was opened and searched for Poland and the scope water-body names. Model 494, `Tomczak_1990_PuckBay`, confirms 12 Ecopath groups, one fleet, 359 km² and a 1990 model period. The only other index match was the existing whole-Baltic Harvey model, not a new Polish local web.
- The Gulf of Gdańsk source is explicitly an unreviewed conference poster abstract. It reports 17 groups but no diet matrix or model deposit. The Great Lagoon book is publicly available and identifies both a matrix of trophic links and food-composition tables, including Table 2.16 for fish; its direct PDF probe returned an empty stream, so no numerical matrix was transcribed.

### figshare / Zenodo / Dryad / other open repositories

- Broad queries: `Poland "food web" (site:zenodo.org OR site:figshare.com OR site:datadryad.org)`; `Poland "food web" "Dryad" trophic interactions Bialowieza`; `Poland "food web" "Zenodo" Bialowieza trophic`; `Poland "food web" "figshare" trophic interactions ecosystem`; `Poland "food web" "Ecological Archives"`.
- Białowieża archive queries: `Sauve Barraquand Bialowieza food web GitHub data code`; `"Bialowieza" "Data and computer codes" Sauve`; `"From winter to summer" "GitHub" Sauve`; `"1365-2656.13227" pdf`; `"1365-2656.13227" "Appendix S1"`; `"1365-2656.13227" data availability`; `"JAE-2019-00885" supplementary`.
- Zenodo API record `10.5281/zenodo.3720260` confirms the public `SeasonalFoodWeb-v1.1.zip` archive (305,927 bytes). The ZIP was downloaded and inspected: 122 files, including the Saavedra summer/winter matrices, 21 monograph diet tables, `PredPref.csv`, `PerCapitaIntakePreyBiomass.csv`, `IntListSubsets.csv`, documentation and analysis code. `PredPref.csv` has 501 data rows; `IntListSubsets.csv` and the intake file each have 498 data rows. This difference requires Stage-2 reconciliation rather than silent selection.
- Dryad record `10.5061/dryad.8kprr4xtv` contains stable-isotope values for 687 mammal hair samples, not consumer–resource links.
- Figshare `10.6084/m9.figshare.29341058` supports Potapov et al.'s forest-soil study, but its 32 sites are in Germany, European Russia, Indonesia and Vietnam, not Poland. It was not promoted based on author affiliation or broad biome similarity.

### Primary literature — Białowieża and other terrestrial systems

- Broad queries: `Poland "food web" trophic network matrix ecosystem`; `Poland "soil food web" forest matrix trophic groups`; `Bialowieza forest "food web" trophic interactions dataset`; `Białowieża "food web" matrix trophic groups soil`; `Poland forest "food web" "interaction matrix"`; `Poland terrestrial food web dataset trophic links forest vertebrate`; `Poland "soil food web" "energy flux" forest functional groups`; `Biebrza wetland "food web" trophic network matrix`; `Kampinos forest "food web" trophic network`.
- Białowieża network queries: `"From winter to summer and back" Bialowieza food web supplementary data matrix`; `"From winter to summer and back" 142 taxa food web Appendix`; `Bialowieza food web 142 taxa Sauve data DOI`; `"Bialowieza" "diet" "Sauve" "Table" 142`; `"Bialowieza" food web "21 predators" "124 prey"`; `"Seasonal species interactions" Bialowieza 2016 supplementary food web 501`; `"10.1890/15-1013.1" Bialowieza data supplements`; `Poland "trophic network" "Bialowieza" data`; `Poland "trophic network" terrestrial forest dataset`; `Bialowieza soil food web trophic network matrix`.
- Other terrestrial queries: `Poland "food web" "feeding matrix" forest`; `Poland "food web" "functional groups" terrestrial`; `Poland "food web" "stable isotope" forest community`; `Poland "food web" "adjacency matrix"`; `"Bialowieza Forest food web" "terrestrial component"`; `"Mammal communities of primeval forests as sentinels" Bialowieza food web data Dryad`; `"Mammal communities of primeval forests" "Białowieża" trophic food web matrix`; `"gcb.17045" PMC`; `"Białowieża" "food web" "Dryad" mammal communities primeval`; `"Mammal communities of primeval forests" 2024 volume e17045`.
- Soil/deadwood queries: `"Energy and biomass distribution" soil food webs Poland forest Potapov`; `Poland deadwood "food web" trophic network matrix`; `Poland dung "food web" trophic network forest`.
- Carrion queries: `Poland forest carrion "food web" trophic interactions Matuszewski`; `Poland carrion "food web" "matrix" forest`; `Bialowieza carrion food web network insect succession`; `"Insect succession and carrion decomposition in selected forests" Poland DOI`; `"Insect succession and carrion decomposition" "Part 3" Matuszewski 2010`; `"Insect succession and carrion decomposition" "Part 3" DOI 2010 195`.
- Białowieża is the only unsaturated-biome candidate with an obtainable resolved matrix. The mammal-isotope study supplies temporal isotope measurements, not links. Herbivore spatial-interaction papers and wolf/ungulate landscape-of-fear studies are valuable narrative context but cannot supply a whole community matrix. The forest-carrion papers document composition, residency and succession, not who consumed whom.
- European tetrapod metawebs and the 804-species European threat-analysis web are broader than Poland and were not relabeled as local ecosystems. The North Karelia trait-generated matrix precedent was not used to justify model-generated Polish links.

### Primary literature — lakes, wetlands and coastal systems

- Lake queries: `Poland lake "food web" "trophic network" matrix Mikolajskie Sniardwy Luknajno`; `"Lake Łuknajno" "food web" trophic`; `"Lake Mikolajskie" "food web" network trophic`; `"Polish lakes" "food web" network analysis Ulanowicz`; `"Lake Warniak" "food web" trophic model`; `"Masurian" "food web" model trophic network`; `"Poland" "Community Food Webs" lake web data theory`; `"Polish" "community food web" lake matrix`; `"Flosek" "food web"`; `"Poland" "food web" "nodes" "links" ecology`.
- Flosek queries: `"Long term effects of liming in a humic lake" PDF 1998 Flosek`; `"Lake Flosek" "food web" matrix`; `"Lake Flosek" "food web functioning" "Fig"`; `site:rcin.org.pl "Long term effects of liming" Flosek`; `"Lake Flosek" "food web" "plankton" "benthos" 1998 summary`; `"Long term effects of liming" "food web" "Fig. 1" Flosek`; `"Flosek" "trophic links"`; `"Flosek" "trophic groups"`; `"Flosek" "food-web" "matrix"`; `"Lake Flosek" "food web" "species"`; `"Flosek" "Ekol. Pol." 46 347 415 PDF`; `site:rcin.org.pl/miiz/Content/98301/PDF Flosek`; `site:rcin.org.pl/miiz/Content/98299/PDF Flosek`; `site:rcin.org.pl/miiz/Content/98290/PDF "WA058"`; `site:rcin.org.pl/miiz/Content "Summary and conclusion" "Flosek" PDF`; `"Flosek" "food web" "top-down"`; `"Flosek" "food web" "species-rich"`; `"Flosek" "planktonic food web"`; `"Flosek" "benthic food web"`.
- The complete Cohen, Briand & Newman *Community Food Webs* catalog PDF was downloaded and text-searched. It contains no Poland, Flosek, Mikołajskie, Łuknajno, Warniak or Śniardwy web; “Polish” matches were publisher locations for non-Polish ecosystems.
- RCIN exposes the Lake Flosek special issue as separate chapters, but its dynamic pages returned a browser-verification screen during direct retrieval. Chapter metadata and abstracts establish a long-term ecosystem/food-web study, not an obtainable complete pairwise matrix. No node count is guessed.
- Łuknajno, Mikołajskie and Warniak searches found process studies, taxon diets and biomanipulation experiments, not a resolved 15–25-node community matrix. These are recorded as rejected leads rather than assembled from separate diet papers.

### Location and citation corroboration

- Queries: `Lake Flosek Poland coordinates Masurian Lakeland`; `Bialowieza Primeval Forest Polish part coordinates 1985 1996 food web`; `Great Lagoon Szczecin coordinates Poland food web model`; `Puck Bay Poland coordinates 359 km2`; `"Lake Flosek" "53" "21"`; `"Flosek" lake location Poland coordinates`.
- Crossref API records were opened for `10.1016/j.forsciint.2010.09.022`, `10.2478/9788376560502`, `10.1111/1365-2656.13227` and `10.1890/15-1013.1` to reconcile authors, titles, volumes and pages.

**Documents and records actually inspected:** Web of Life networks CSV; Mangal dataset/network APIs; Netzschleuder catalog and complete GATEWAy CSV archive; [Sauve & Barraquand PubMed record](https://pubmed.ncbi.nlm.nih.gov/32248533/), [open HAL manuscript](https://hal.science/hal-03001021/file/JAE-2019-00885.pdf), [GitHub repository](https://github.com/alixsauve/SeasonalFoodWeb) and Zenodo API/archive `10.5281/zenodo.3720260`; [Selva et al. article](https://onlinelibrary.wiley.com/doi/10.1111/gcb.17045) and Dryad record `10.5061/dryad.8kprr4xtv`; [Potapov et al. open article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12796436/); [Wolnomiejski & Witek book record](https://www.degruyterbrill.com/document/doi/10.2478/9788376560502/html) and publicly available model chapter; [Tomczak et al. ICES manuscript](https://www.ices.dk/sites/pub/CM%20Doccuments/2005/M/M0105.pdf), EcoBase full index and model 494; [Całkiewicz et al. conference abstract](https://www.frontiersin.org/10.3389/conf.fmars.2019.08.00014/event_abstract); [Cohen et al. catalog](https://lab.rockefeller.edu/cohenje/assets/file/Book06CohenBriandNewmanCommunityFoodWebsDataAndTheory1990.pdf); RCIN Lake Flosek chapter/search records; Crossref metadata for the principal DOIs. Discovery-level access is not independent Stage-2 verification.

---

## Tier 1 — build next

### Białowieża seasonal vertebrate predator–prey web — `bialowieza-seasonal-vertebrate-web`
- **Biome / Region:** Temperate lowland deciduous/mixed forest, vertebrate predator–prey subweb · Polish part of Białowieża Primeval Forest · **Lat/Lng (approx):** 52.75, 23.83
- **Source:** Sauve, A.M.C. & Barraquand, F. (2020). From winter to summer and back: Lessons from the parameterization of a seasonal food web model for the Białowieża forest. *Journal of Animal Ecology* 89(7):1628–1644. DOI [10.1111/1365-2656.13227](https://doi.org/10.1111/1365-2656.13227). Topology source: Saavedra, S., Rohr, R.P., Fortuna, M.A., Selva, N. & Bascompte, J. (2016). Seasonal species interactions minimize the impact of species turnover on the likelihood of community persistence. *Ecology* 97(4):865–873. DOI [10.1890/15-1013.1](https://doi.org/10.1890/15-1013.1). Empirical diet monograph: Jędrzejewska, B. & Jędrzejewski, W. (1998). *Predation in Vertebrate Communities: The Białowieża Primeval Forest as a Case Study*. Springer. Data/code archive: Sauve & Barraquand (2020), Zenodo DOI [10.5281/zenodo.3720260](https://doi.org/10.5281/zenodo.3720260).
- **Data access:** **ASSUMED (strong).** The public Zenodo ZIP was downloaded and its documentation and matrix dimensions inspected. `Data/SaavedraEtAl_2016_Supplements/` contains binary summer and winter prey×predator matrices. `Data/BPF_Data/` contains the diet tables transcribed from the 1998 monograph. `Data/ProcessedData/PredPref.csv` contains summer/winter biomass fractions normalized by predator and season; `PerCapitaIntakePreyBiomass.csv` contains diet-derived prey-biomass intake. The archive was not independently reconciled link by link with both publications.
- **Raw size:** 142 taxa (77 birds, 41 mammals, 14 fishes, 6 amphibians, 3 reptiles and 1 crustacean) plus carcasses, earthworms and Hymenoptera = 145 nodes; 501 reported trophic relationships between 21 predators and 124 food sources. Summer has 136 species/441 interactions and winter 101/292; 17 predators, 72 food sources and 235 interactions are shared. Archive `PredPref.csv` has 501 rows while the filtered interaction and intake files have 498 rows · **Aggregation plan:** choose one season, retain source-resolved flagship predators such as wolf and lynx, pool other predators only within documented taxonomic/ecological clades, and aggregate prey into source-supported diet guilds to ~20–25 nodes. Do not union summer and winter, select only iconic taxa, or split pooled resources. Stage 2 must demonstrate that the aggregation preserves the major diet pathways.
- **Data type:** mixed — qualitative seasonal matrices plus weighted biomass diet fractions and modeled per-capita biomass intake · **Provenance:** composite empirical synthesis — local 1985–1996 diet and community data compiled in a monograph, a published seasonal topology and subsequent normalization/parameterization.
- **Hard gates:** peer-reviewed publications and open matrix pass · **aggregation to 25 is high risk but source clades make it plausible** · two-season predator/prey trophic layout pass only with an explicit partial-subweb label · temperate-forest biome pass (2 live; Poland empty)
- **Scores:** data 3 · story 3 · geography 3 · cost 1 · recognition 2 = **12**
- **Tier:** 1 (high-curation-risk) · **Notes:** Best Polish candidate and the only buildable lead in an unsaturated biome. Wolves, lynx, raptors, mesopredators and pronounced summer/winter diet turnover offer a strong cascade and seasonality story. This is not a complete plant-to-apex forest web: plant→herbivore and most prey→prey feeding links are absent. Do not invent producers or herbivore diets to fill those levels. Stage 2 should reject or re-scope the candidate if the atlas requires a complete forest web rather than an honestly labeled predator–prey module. Use published diet fractions, not simulated population outcomes, as edge evidence; reconcile the 501/498-row difference and the matrix/monograph topology before curation.

## Tier 2 — backlog

None under the current gates.

---

## Appendix — recorded, not planned under current gates

### Great Lagoon food-web model, Polish Szczecin Lagoon — `great-lagoon-szczecin`
- **Biome / Region:** Large shallow river-dominated estuarine lagoon · Great Lagoon, Polish part of Szczecin/Oder Lagoon · **Lat/Lng (approx):** 53.80, 14.14
- **Source:** Wolnomiejski, N. & Witek, Z. (2013). *The Szczecin Lagoon Ecosystem: The Biotic Community of the Great Lagoon and its Food Web Model*. De Gruyter. DOI [10.2478/9788376560502](https://doi.org/10.2478/9788376560502). Model chapter: Witek, Z. & Wolnomiejski, N., “A Model of the Great Lagoon Food Web,” DOI [10.2478/9788376560502.p2](https://doi.org/10.2478/9788376560502.p2).
- **Data access:** **ASSUMED (strong).** The open book record, publicly available chapter and searchable text identify a matrix of trophic links, food-composition input tables and balanced flows. Table 2.16 prints fish diet percentages. The complete matrix was not extracted; the direct PDF request returned an empty stream.
- **Raw size:** 45 trophic-functional components, including five autotroph components · **Aggregation plan:** merge only source-coherent plankton, benthic and fish life-history/feeding groups to ~22–25 nodes while retaining detritus and the major production pathways. Do not combine the Polish Great Lagoon with the German Kleines Haff.
- **Data type:** weighted diet composition, biomass and steady-state carbon/energy flows · **Provenance:** empirical model synthesis from a comprehensive local biotic and production assessment.
- **Hard gates:** citable open book and provisional matrix pass · source functional groups make aggregation plausible · explicit flow/trophic structure pass · **estuary saturation fail (10 live)**
- **Scores:** data 3 · story 3 · geography 2 · cost 2 · recognition 2 = **12**
- **Tier:** appendix (estuary-saturation gate) · **Notes:** Technically strong, with migratory birds, Odra nutrient loading, benthic/pelagic pathways and fisheries. Revisit if estuarine coverage reopens. Do not relabel it as generic freshwater to bypass the estuary gate.

### Puck Bay Ecopath model, Gulf of Gdańsk — `puck-bay-ecopath`
- **Biome / Region:** Sheltered shallow brackish coastal bay · Puck Bay, southern Baltic · **Lat/Lng (approx):** 54.60, 18.55
- **Source:** Tomczak, M.T., Müller-Karulis, B., Järv, L., Kotta, J., Martin, G., Minde, A., Põllumäe, A., Razinkovas, A., Strake, S., Bucas, M. & Blenckner, T. (2009). Analysis of trophic networks and carbon flows in south-eastern Baltic coastal ecosystems. *Progress in Oceanography* 81(1–4):111–131. DOI [10.1016/j.pocean.2009.04.017](https://doi.org/10.1016/j.pocean.2009.04.017). Earlier open manuscript: [ICES CM 2005/M:01](https://www.ices.dk/sites/pub/CM%20Doccuments/2005/M/M0105.pdf). EcoBase model 494, `Tomczak_1990_PuckBay`.
- **Data access:** **ASSUMED (strong).** The paper's Puck Bay diet-matrix appendix and the open earlier model report were located; EcoBase confirms model identity and size. The numerical matrix was not independently transcribed.
- **Raw size:** 12 common Ecopath groups and one fishing fleet · **Aggregation plan:** none that satisfies the atlas minimum. The source deliberately harmonized all five Baltic systems to 12 groups; do not split fish, plankton or benthic guilds using unrelated studies.
- **Data type:** weighted diet matrix and annual carbon flows · **Provenance:** empirical Ecopath model synthesis.
- **Hard gates:** peer-reviewed publication and matrix location pass · **15-node richness fail** · trophic/flow structure pass · **marine saturation fail (8 live)**
- **Scores:** data 3 · story 2 · geography 2 · cost 1 · recognition 2 = **10**
- **Tier:** appendix (richness and marine-saturation gates) · **Notes:** Macrophyte detritus, benthic production, birds and fisheries make a useful regional comparison, but the published 12-group model cannot be padded into an atlas web.

### Lake Flosek long-term liming study — `lake-flosek-liming`
- **Biome / Region:** Shallow humic mid-forest lake surrounded by *Sphagnum* peatland · Masurian Lakeland · **Lat/Lng (approx):** 54.0, 22.0 (regional only; Stage 2 must recover the lake centroid)
- **Source:** Hillbricht-Ilkowska, A., Dusoge, K., Ejsmont-Karabin, J., Jasser, I., Kufel, I., Ozimek, T., Rybak, J.I., Rzepecki, M. & Węgleńska, T. (1998). Long term effects of liming in a humic lake: ecosystem processes, biodiversity, food web functioning (Lake Flosek, Masurian Lakeland, Poland). *Ekologia Polska / Polish Journal of Ecology* 46:347–415. [RCIN special-issue record and chapter collection](https://rcin.org.pl/miiz/dlibra/valuesearch?action=AdvancedSearchAction&type=-3&val1=Description:%22Long+term+effects+of+liming+in+a+humic+lake%5C:+ecosystem+processes%2C+biodiversity%2C+food+web+functioning+%5C(Lake+Flosek%2C+Masurian+Lakeland%2C+Poland%5C)%5C%22%22).
- **Data access:** **INACCESSIBLE as a complete resolved matrix in this sweep.** The special issue and individual chapter records are real, and direct RCIN PDF routes exist for some chapters. Dynamic records returned browser verification during retrieval, and no complete consumer–resource matrix or repository deposit was obtained. Community composition, productivity and food-web narrative alone are insufficient.
- **Raw size:** not established from a resolved matrix · **Aggregation plan:** deferred until the original link matrix or an unambiguous complete food-web table/figure is obtained; do not connect taxa from separate plankton and benthos chapters by inference.
- **Data type:** community, production and process measurements with qualitative food-web interpretation · **Provenance:** empirical whole-lake liming study, but not an obtained link dataset.
- **Hard gates:** publication pass · **matrix obtainability and exact richness unconfirmed** · trophic interpretation present · **freshwater saturation fail (3 live)**
- **Scores:** data 2 · story 3 · geography 2 · cost 1 · recognition 1 = **9**
- **Tier:** appendix (access and freshwater-saturation gates) · **Notes:** Comparisons before and 1–4 and 20–23 years after liming offer an excellent recovery narrative. Revisit only with the full source and an auditable resolved web; do not manufacture links from observed taxon lists.

---

## Rejected scored candidates

### Białowieża mammal isotope time series — `bialowieza-mammal-isotopes`
- **Biome / Region:** Temperate forest mammal community · Białowieża Forest · **Lat/Lng (approx):** 52.75, 23.83
- **Source:** Selva, N., Hobson, K.A., Zalewski, A., Cortés-Avizanda, A. & Donázar, J.A. (2024). Mammal communities of primeval forests as sentinels of global change. *Global Change Biology* 30(1):e17045. DOI [10.1111/gcb.17045](https://doi.org/10.1111/gcb.17045). Dryad DOI [10.5061/dryad.8kprr4xtv](https://doi.org/10.5061/dryad.8kprr4xtv).
- **Data access:** open isotope measurements, but **no feeding-link matrix exists in the source**. The Dryad dataset contains 687 hair-sample isotope values from 50 mammal species over 1946–2011.
- **Raw size:** 50 mammal species / 687 samples · **Aggregation plan:** none; taxonomic-dietary groups and isotope trends cannot be converted into pairwise consumption edges.
- **Data type:** stable carbon and nitrogen isotope time series · **Provenance:** empirical museum/long-term isotope study.
- **Hard gates:** peer-reviewed publication and open data pass · **node/edge matrix fail** · isotope-based dietary grouping is not a resolved trophic layout · forest biome pass
- **Scores:** data 2 · story 2 · geography 3 · cost 1 · recognition 2 = **10**
- **Tier:** rejected · **Notes:** Useful context for long-term environmental change and for distinguishing terrestrial versus freshwater food-web use by bats. It cannot augment the Sauve/Saavedra topology with invented edges.

### Gulf of Gdańsk Ecopath/Ecosim conference model — `gulf-of-gdansk-ewe`
- **Biome / Region:** Coastal brackish marine gulf under nutrient and fishing pressure · Gulf of Gdańsk · **Lat/Lng (approx):** 54.45, 18.80
- **Source:** Całkiewicz, J., Drgas, A., Smoliński, S., Tomczak, M.T., Margoński, P., Müller-Karulis, B. & Szymanek, L. (2019). Ecopath and Ecosim as tools in foodweb understanding — the Gulf of Gdansk example. *Frontiers in Marine Science*, conference abstract, XX Iberian Symposium on Marine Biology Studies. DOI [10.3389/conf.fmars.2019.08.00014](https://doi.org/10.3389/conf.fmars.2019.08.00014).
- **Data access:** **INACCESSIBLE model and diet matrix.** The abstract describes the group list and forcing approach, but no full peer-reviewed model paper, numerical matrix or model repository was located. Frontiers explicitly states that abstracts in this collection were not peer reviewed.
- **Raw size:** 17 groups including detritus, plus fisheries · **Aggregation plan:** the raw count would fit without aggregation if a complete model were obtained; no further plan is justified from the abstract.
- **Data type:** described as weighted Ecopath/Ecosim model, but numerical diet data unavailable · **Provenance:** unreviewed conference model description.
- **Hard gates:** **publication/provenance and matrix-access fail** · raw richness and trophic structure would pass · **marine saturation fail**
- **Scores:** data 2 · story 3 · geography 2 · cost 3 · recognition 2 = **12**
- **Tier:** rejected · **Notes:** Eutrophication, hypoxia, round goby, fisheries and climate forcing make this an attractive future lead. Revisit only upon a peer-reviewed full publication with an obtainable diet matrix, and only if marine saturation changes. Do not substitute Puck Bay's 12-group matrix.

### Western Polish forest-carrion succession studies — `polish-forest-carrion-succession`
- **Biome / Region:** Temperate forest carrion arthropod communities · Western Poland · **Lat/Lng (approx):** Biedrusko military range 52.52, 16.90; other source plots must be retained separately
- **Source:** Matuszewski, S., Bajerlein, D., Konwerski, S. & Szpila, K. (2010). Insect succession and carrion decomposition in selected forests of Central Europe. Part 2: Composition and residency patterns of carrion fauna. *Forensic Science International* 195:42–51. DOI [10.1016/j.forsciint.2009.11.007](https://doi.org/10.1016/j.forsciint.2009.11.007). Part 3: *Forensic Science International* 207:150–163 (2011), DOI [10.1016/j.forsciint.2010.09.022](https://doi.org/10.1016/j.forsciint.2010.09.022).
- **Data access:** **INACCESSIBLE as a feeding matrix.** The papers provide carrion-fauna composition, residency and succession across forest types and seasons. No resolved consumer–resource edge list was found.
- **Raw size:** multiple carcasses, seasons and forest types; no resolved web count established · **Aggregation plan:** none; co-occurrence and arrival order are not trophic interactions.
- **Data type:** occurrence, abundance, residency and decomposition-time observations · **Provenance:** manipulative/observational carrion experiment, not a resolved food web.
- **Hard gates:** peer-reviewed publication pass · **edge-matrix fail** · trophic depth cannot be reconstructed from succession alone · forest biome pass
- **Scores:** data 2 · story 2 · geography 3 · cost 1 · recognition 1 = **9**
- **Tier:** rejected · **Notes:** Do not imitate the implemented Costa Rican carrion webs by inferring Polish predator–prey links from species lists. A different source with explicit feeding observations would be required.

## Other rejected or out-of-scope leads

- **Willow-galling sawfly/natural-enemy networks** — seven Polish Mangal networks, but host–parasitoid subwebs outside the current product surface and not whole-community food webs.
- **Polish flea/mammal network** — Web of Life `A_HP_033` and Mangal 1045; host–parasite surface only.
- **Whole-Baltic Harvey/Sandberg/Tomczak models** — existing `baltic-sea-ecopath` coverage or broader-than-Poland systems; no duplicate ledger row.
- **Vistula Lagoon plankton and invasion studies** — process/community observations, not a resolved local whole-web matrix.
- **Biebrza nematode and carabid studies** — trophic-guild/community indicators after drainage, no consumer–resource matrix.
- **Kampinos meadow and decaying-wood assemblages** — community composition studies, no resolved feeding web.
- **Białowieża herbivore spatial interactions and wolf landscape-of-fear studies** — excellent cascade context, but habitat selection and behavioral pathways are not feeding edges.
- **European tetrapod metawebs and the 804-species European vulnerability web** — broad potential-link syntheses, not Polish local community matrices; no duplicate or relabeled candidate.
- **Potapov et al. forest-soil energy webs** — sites in Germany, European Russia, Indonesia and Vietnam, not Poland.
- **Single-species Polish diet, stable-isotope and contaminant studies** — useful cross-checks only; they were not assembled into synthetic country-wide webs.

## Recommendation

Poland is **buildable but represented by one high-risk Tier 1 lead**. Retain `implemented/researched/poland.md` for independent verification of `bialowieza-seasonal-vertebrate-web`. Stage 2 should first decide whether an explicitly bounded vertebrate predator–prey module is acceptable, then test a source-honest ≤25-node aggregation and reconcile the archived 501/498-row difference against Saavedra et al. and the 1998 monograph. If either test fails, Poland should be parked rather than padded with invented producer links or selectively retained charismatic species.

Do not promote the higher-scoring Great Lagoon appendix candidate while estuaries remain saturated, and do not treat Puck Bay's 12 groups, isotope trends, conference abstracts or carrion-succession tables as resolved atlas webs.
