# Region: Turkey / Türkiye — terrestrial, freshwater, wetland & Turkish/transboundary coastal waters
**Researched:** 2026-12-04 · **Status:** complete (Stage 1 — awaiting independent verification)

**Scope:** Turkey as one country-scale target, including Anatolia and Turkish Thrace, inland freshwaters and wetlands, the Turkish Black Sea, Marmara, Aegean and Levantine Mediterranean coasts. Whole-basin Black Sea and Aegean models are retained as transboundary candidates, not relabelled as Turkish-only observations. Country-scale scope follows the existing Germany, Ireland, Netherlands, Poland, Saudi Arabia and Spain sweeps. Pollination-only and host–parasite/parasitoid-only networks are outside the current product surface.

**Previous records:** No Turkey file or candidate was present in `researched/`, `researched/notbuildable/`, `verified/`, `implemented/` or the sweep ledger. Existing whole-Europe or boreal metaweb rows were not edited or duplicated. No verified or implemented columns were changed.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: estuary 10, marine 8, freshwater 3 and grassland 3 (all saturated), terrestrial-forest 2, wetland 1 and desert 1. No Turkish web is live. Conventional marine, estuarine and freshwater candidates are appendix-only even when their matrices and numerical scores are strong. A source-honest Anatolian terrestrial web remains eligible.

**Outcome:** buildable but only as a backlog/high-curation-risk route — no Tier 1 and one Tier 2 candidate, `anatolian-tetrapod-metaweb`. TETRA-EU explicitly includes Turkey and supplies a published literature-derived adjacency matrix; the related O'Connor analysis supplies 46 trophic groups and spatial distributions. Any Turkish web would be a geographic subset of **potential** interactions, not a locally observed community matrix. Seven appendix candidates are recorded: six stronger marine Ecopath models are blocked by marine saturation, and the classic Black Sea plankton webs additionally fail richness/scope. Four isotope, diet-review, contaminant and stakeholder-map leads were rejected because they do not supply resolved trophic matrices.

**Access terminology:** `ASSUMED` means a citable source and concrete matrix location were found, but the matrix was not independently curated or reconciled with the primary publication in Stage 1. `INACCESSIBLE` means the required node/edge data were not obtained. Neither label is Stage-2 verification. Public pages and APIs inspected at discovery level do not change the Stage-1 `ASSUMED` label.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. “Matrix” means the node/link, feeding-preference, flow or diet data needed for curation, not merely a food-web figure, isotope series, trophic-level estimate or species-abundance table. A numerical score never overrides a hard-gate failure.

| Candidate id | Ecosystem | Biome | Raw size | Data access | Scores | Total | Tier / decisive gate |
|---|---|---|---:|---|---|---:|---|
| `anatolian-tetrapod-metaweb` | Anatolian terrestrial tetrapod subset of TETRA-EU | Mediterranean/temperate terrestrial mosaic | 1,151 taxa in TETRA-EU; 1,136 interacting species and 46 groups in derived analysis; links not counted | ASSUMED strong; Dryad/Zenodo adjacency and group files located | 2, 3, 3, 1, 2 | 11 | **2 — high-curation-risk; potential/nonlocal links** |
| `black-sea-inner-basin` | Inner Black Sea basin, transboundary including Turkey | Marine basin | 22 Ecopath groups | ASSUMED strong; open PeerJ supplement Table S2 identified | 3, 3, 2, 3, 2 | 13 | Appendix — marine saturation + whole-basin scope |
| `sea-of-marmara` | Sea of Marmara, 1990s/2000s/2010s snapshots | Semi-enclosed marine | 17 Ecopath groups | ASSUMED strong; Frontiers supplement Table A5 identified | 3, 3, 2, 3, 2 | 13 | Appendix — marine saturation |
| `lamas-region` | Lamas/Limonlu coastal ecosystem, Cilician Basin | Coastal marine | 21 Ecopath groups incl. detritus | ASSUMED strong; open article Appendix Table A2 | 3, 3, 2, 3, 1 | 12 | Appendix — marine saturation |
| `aegean-sea-keramidas` | Whole Aegean Sea, Greece + Turkey | Transboundary marine | 44 Ecopath groups | ASSUMED strong; open manuscript supplement Table S4 | 3, 3, 2, 2, 2 | 12 | Appendix — marine saturation + whole-basin scope |
| `gulf-of-mersin` | Gulf of Mersin, NE Mediterranean | Coastal marine | Published Ecopath model; group/link count not established from accessible abstract | ASSUMED; paper and thesis matrix locations identified, not extracted | 3, 3, 2, 2, 1 | 11 | Appendix — marine saturation + matrix/count confirmation |
| `saros-bay` | Saros Bay, northern Aegean, 2006–2008 | Coastal marine | Ecopath model; exact group/link count not established | ASSUMED; thesis record located, matrix not obtained | 3, 2, 2, 2, 1 | 10 | Appendix — grey literature + access + marine saturation |
| `black-sea-plankton-petipa` | Black Sea epiplankton and bathyplankton | Marine plankton subwebs | 14 nodes per web; 51 epiplankton and 52 bathyplankton interactions | ASSUMED; Mangal networks 906/907, `all_interactions:false` | 2, 2, 2, 1, 2 | 9 | Appendix — richness + partial-subweb + marine saturation |
| `yesilirmak-river-isotope-web` | Upper Yeşilırmak River around Almus Dam | Freshwater river | Four sites/seasons; no resolved consumer–prey matrix | INACCESSIBLE feeding edges; isotope/mixing-model evidence only | 2, 2, 2, 1, 1 | 8 | **Rejected — no pairwise matrix + freshwater saturation** |
| `hirfanli-reservoir-fish-guilds` | Hirfanlı Reservoir fish assemblage | Freshwater reservoir | Eight native fish species, 86 diet datasets in review | INACCESSIBLE whole-web matrix; trophic guild review only | 2, 2, 2, 1, 1 | 8 | **Rejected — partial fish guilds + freshwater saturation** |
| `lake-beysehir-metal-web` | Lake Beyşehir water–plankton–fish contaminant pathway | Freshwater lake | Water, sediment, plankton and four fish species | INACCESSIBLE community matrix; contaminant measurements only | 1, 2, 2, 1, 2 | 8 | **Rejected — richness + no resolved web + freshwater saturation** |
| `kizilirmak-delta-fuzzy-maps` | Kızılırmak Delta wetlands | Coastal wetland/delta | 31 stakeholder cognitive models; not trophic webs | INACCESSIBLE feeding matrix; stakeholder causal maps only | 1, 2, 3, 1, 2 | 9 | **Rejected — non-trophic social-ecological maps + preprint** |

## Sweep log

Searches were run 2026-12-04. Query strings below are recorded verbatim. A zero-hit result means that no resolved Turkish community matrix surfaced; it does not prove that a database has no Turkish taxon records. Direct APIs, archives and document probes are logged separately from web queries.

### Web of Life

- Web queries: `site:web-of-life.es Turkey "food web"`; `site:web-of-life.es "Black Sea" food web` → no results.
- Direct food-web API: `GET https://www.web-of-life.es/get_networks.php?interaction_type=FoodWebs` → 33 network names and 16,613 interaction rows (`FW_001`–`FW_017_06`, including multi-network ids). No Turkey-labelled candidate surfaced through the catalogue/web searches.
- The [API tutorial](https://www.web-of-life.es/tutorial/session-download-data.html) and [food-web map](https://www.web-of-life.es/map/?type=food-webs) were opened. No Turkish matrix was claimed from the generic network ids without location evidence.

### GloBI

- Web queries: `site:globalbioticinteractions.org Turkey trophic food web dataset`; `site:globalbioticinteractions.org "Black Sea" "preysOn" Turkey`; `site:depot.globalbioticinteractions.org Turkey "food web" "localityName"`; `GloBI API search interactions location Turkey Black Sea`.
- The [data documentation](https://www.globalbioticinteractions.org/data) and [dataset-inventory review sample](https://depot.globalbioticinteractions.org/reviews/globalbioticinteractions/species-interaction-dataset-inventory/review-sample.html) were inspected. The review contains Turkey-localized lynx predation from Mengüllüoğlu et al. (2018), not a community web.
- Direct API: `GET https://api.globalbioticinteractions.org/interaction?type=json.v2&interactionType=eats&sourceTaxon=Lynx%20lynx` → 317 pairwise records, largely without location/study fields. GloBI is useful for Stage-2 taxon cross-checks, not as a substitute for a bounded Turkish matrix.
- GloBI also indexes TETRA-EU 1.0; the underlying Dryad citation remains the source to verify.

### Mangal

- Web query: `site:mangal.io Turkey food web Black Sea` → no results.
- Direct full-text APIs: `GET https://mangal.io/api/v2/network?q=%25Turkey%25&count=1000` → 0; `...?q=%25Anatolia%25...` → 0; `...?q=%25Marmara%25...` → 0; `...?q=%25Black%20Sea%25...` → networks 906 and 907, Petipa et al. epiplankton/bathyplankton webs. Node/interaction endpoints returned 14/51 and 14/52 respectively; dataset 49 is `petipa_1970`.
- Direct spatial sweep: all 1,487 network records were retrieved in two pages (`count=1000&page=0/1`) and point geometries were screened for 26–45°E, 36–43°N. The only two hits were Adzharia, Georgia and Armenia host–flea networks, not Turkish food webs; null-geometry Black Sea records were assessed separately.
- The [Mangal API documentation](https://mangal-interactions.github.io/mangal-api/) was used. Network `all_interactions:false` flags must be retained; Mangal is not evidence of complete absence of unrecorded links.

### Netzschleuder

- Web queries: `site:networks.skewed.de Turkey food web Black Sea`; `site:networks.skewed.de/net "Black Sea"`; `site:networks.skewed.de/net "Turkey" "food"` → no results.
- The [complete network catalogue](https://networks.skewed.de/) was opened and its full text searched for `Turkey`, `Black Sea`, `Marmara`, `Aegean` and food-web terms. No Turkish/Black Sea-specific entry surfaced. Generic GATEWAy, GloBI and Mangal mirrors were not treated as independent Turkish candidates.

### Ecopath / EcoBase publications and aquatic models

- Broad queries: `Turkey Ecopath food web model Turkish Black Sea diet matrix`; `"Turkey" "Ecopath" ecosystem model`; `"Turkish" "Ecopath" Black Sea functional groups`; `"Black Sea" "food web" Akoglu 2014 Ecopath`; `"Sea of Marmara" Ecopath food web model`; `"Aegean Sea" Turkey Ecopath model diet composition`; `"Lake" Turkey "Ecopath" model food web`; `"Turkey" Ecopath reservoir lake model "functional groups"`; `"Türkiye" "Ecopath" göl ekosistem modeli`.
- Named-model queries: `"The importance of alien species to the food web" northeastern Mediterranean`; `"Gulf of Mersin" Ecopath 2020 functional groups diet matrix`; `"Gulf of Mersin" "functional groups" Saygu 2020 202`; `"Gulf of Mersin ecosystem" "groups" Ecopath Saygu`; `"Gulf of Mersin" Ecopath "functional groups" "2020"`; `"Gulf of Mersin" "23 functional groups"`; `"Gulf of Mersin" "30 functional groups"`; `"Gulf of Mersin" "32 functional groups"`; `"The importance of alien species" Saygu Heymans DOI 2020 202`.
- Marmara follow-up: `"Fisheries impact on the Sea of Marmara" 17 groups diet matrix A5`; `"Decadal changes in the Sea of Marmara indicate degraded ecosystem conditions"`; EcoBase model 770, `Marmara Sea 2000s`.
- Black Sea follow-up: `"Black Sea" Akoglu 2023 "Table S2" diet composition`; `"An indicator-based evaluation of Black Sea food web dynamics during 1960-2000"`; `Akoglu Salihoglu Libralato Oguz Solidoro 2014 Black Sea 134 113 DOI`.
- Lamas follow-up: `"Lamas region" Ecopath 21 DOI Akgun 2023`; `Akgun Akoglu 2023 Randall Threadfin Bream Fishes 8 402 DOI`.
- Aegean follow-up: `"Aegean Sea" Keramidas 2022 44 functional groups diet matrix supplementary`; `Keramidas Dimarchopoulou Tsikliras 2022 Aegean Sea 56 602704 DOI`.
- Saros follow-up: `"Saros Bay" Ecopath model food web functional groups`; `"Saros" "Ecopath" thesis mass balance model`; `"Modelling ecosystem structure and function of Saros Bay" functional groups 2022`; `Öksüzoğlu Saros Bay 2022 Ecopath "23" groups`; `Öksüzoğlu Saros Bay Ecopath "functional groups" 2006 2008`; `"Saros Bay ecosystem" "functional groups" Ecopath Öksüzoğlu`.
- The [European EwE review](https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2023.1182921/full), [EcoBase model 770](https://ecobase.ecopath.org/php/protect/base_model.php?lang=&provenance=web&ident=&pass=&action=base&model=770), open PeerJ/Frontiers/MDPI papers and the [Saros thesis record](https://thesis.rawdatalibrary.net/thesis/saros-korfezi-nin-kuzey-ege-denizi-ekosistem-yaps-fonksiyonlarnn?lang=en) were inspected. Exact counts were not guessed where only an abstract was available.

### figshare / Zenodo / Dryad

- Broad queries: `site:figshare.com Turkey "food web" Black Sea Ecopath`; `site:zenodo.org Turkey "food web" Black Sea Ecopath`; `site:datadryad.org Turkey "food web" Anatolia`; `site:figshare.com "Anatolia" "food web" tetrapod`; `site:zenodo.org "Anatolia" "food web" matrix`; `site:datadryad.org "Yeşilırmak" food web`.
- Follow-up queries: `"MF17270" supplementary data isotope Turkey`; `"Unveiling the food webs of tetrapods across Europe" authors 2021`; `"TETRA-EU 1.0" Dryad interactions 1136 species metaweb`; `"TETRA-EU 1.0" 2020 1452 1457 DOI`; `"Unveiling the food webs" O'Connor 2020 47 181 192 DOI`; `"Tetra-EU" "1136" "interactions"`; `"Tetra-EU" "46,000" trophic links`; `"Tetra-EU" "links" metaweb species 1136`.
- Dryad records [10.5061/dryad.jm63xsj7b](https://datadryad.org/dataset/doi:10.5061/dryad.jm63xsj7b) and [10.5061/dryad.bcc2fqz79](https://datadryad.org/dataset/doi:10.5061/dryad.bcc2fqz79), plus [Zenodo 4308658](https://zenodo.org/records/4308658), explicitly locate `Metaweb_adults.csv`, species ids and the 46-group `SBMgroups_spp.csv`. Zenodo also hosts the open Aegean manuscript. No additional Turkish matrix was found on figshare.

### Primary literature — terrestrial and soil systems

- Broad queries: `Turkey "food web" trophic network terrestrial freshwater`; `Türkiye besin ağı trofik ağ Ecopath`; `"Turkey" "trophic network" ecosystem`; `"Turkey" "food web" site:sciencedirect.com`; `"Turkey" "food web" "functional groups"`; `"Anatolia" "food web" ecology`; `Anatolia terrestrial food web predator prey network Turkey`; `Turkey soil food web trophic groups nematode Anatolia`.
- Carnivore follow-up: `"Foraging ecology of Eurasian lynx populations in southwest Asia" Turkey diet specialist`; `"Diet and wild ungulate preferences of wolves in northwestern Anatolia" 2019 PeerJ`.
- Turkey is explicitly inside TETRA-EU's spatial extent. Local lynx/wolf papers provide useful diet evidence but only for their study consumers; they were not joined into a synthetic country web. Soil/nematode papers report trophic guild composition, not resolved consumer–resource matrices.

### Primary literature — rivers, lakes and wetlands

- Broad queries: `Turkey lake food web diet matrix trophic model Beysehir Egirdir Mogan`; `"Turkey" "trophic model" lake`; `Turkey wetland food web matrix trophic model Kızılırmak Sultan Marshes`; `"Kizilirmak Delta" food web matrix trophic`.
- Yeşilırmak follow-up: `"Spatial and temporal variation in food web structure of an impounded river in Anatolia"`; `"MF17270" supplementary data isotope Turkey`.
- Hirfanlı follow-up: `"A review and assessment of fish trophic levels" reservoir central Anatolia species`; `"A review and assessment of fish trophic levels in a large reservoir of central Anatolia, Turkey"`.
- Beyşehir follow-up: `"Assessment of heavy metal concentrations in the food web of lake Beyşehir" authors DOI`.
- Kızılırmak follow-up: `"Ecosystems in the Mind" Kizilirmak Delta Ozesmi 2006 DOI`.
- These studies are valuable supporting evidence but fail the resolved-matrix gate. Stable-isotope niche space, trophic level, contaminant concentration and stakeholder causation are not pairwise feeding edges.

### Location and citation corroboration

- Queries: `"Petipa" 1970 Black Sea epiplankton food web bathyplankton`; `"Black Sea" "Petipa" epiplankton 14 species 1970`; `"Ecological indicators reveal historical regime shifts in the Black Sea ecosystem"`; `"Randall’s Threadfin Bream" "Nemipterus randalli" Lamas Ecopath`; `"Modelling and assessing the ecosystem of the Aegean Sea" Keramidas 2022`; `"Ecosystems in the Mind: Fuzzy Cognitive Maps of the Kizilirmak Delta Wetlands in Turkey"`.

**Documents and records actually inspected:** Web of Life food-web API and tutorial; GloBI data documentation, dataset-inventory review and lynx API; complete Mangal network catalogue, Black Sea records and API documentation; complete Netzschleuder catalogue text; [Akoglu 2023 open PeerJ article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10348305/); [Saygu et al. 2023 open Frontiers article](https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2022.1076399/full); [Akoglu et al. 2024 open Frontiers article](https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2024.1412656/full); [Akgun & Akoglu 2023 open Fishes article](https://www.mdpi.com/2410-3888/8/8/402); [Saygu et al. 2020 abstract/institution record](https://pure.uhi.ac.uk/en/publications/the-importance-of-alien-species-to-the-food-web-and-bottom-trawl-/); [Keramidas et al. open Aegean manuscript record](https://zenodo.org/record/7937996/files/Keramidas_et_al_2022_EwE_Aegean.pdf); [Kaymak et al. 2018 article record](https://www.publish.csiro.au/mf/pdf/MF17270); [Yoğurtçuoğlu et al. review](https://www.publish.csiro.au/MF/fulltext/MF20161?subscribe=false); [Altındağ & Yiğit PubMed abstract](https://pubmed.ncbi.nlm.nih.gov/15950047/); [Özesmi arXiv record](https://arxiv.org/abs/q-bio/0603022); TETRA-EU and O'Connor Dryad/Zenodo records. Discovery-level access is not independent Stage-2 verification.

---

## Tier 1 — build next

None.

## Tier 2 — backlog

### Anatolian terrestrial tetrapod metaweb — `anatolian-tetrapod-metaweb`
- **Biome / Region:** Mediterranean and temperate forest–steppe/shrub/grassland mosaic · Anatolia and Turkish Thrace · **Lat/Lng (approx):** 39.0, 35.0 (country centroid only; final pin requires a defined ecoregion, not the whole-country metaweb)
- **Source:** Maiorano, L., Montemaggiori, A., Ficetola, G.F., O'Connor, L.M.J. & Thuiller, W. (2020). TETRA-EU 1.0: A species-level trophic metaweb of European tetrapods. *Global Ecology and Biogeography* 29:1452–1457. DOI [10.1111/geb.13138](https://doi.org/10.1111/geb.13138); data DOI [10.5061/dryad.jm63xsj7b](https://doi.org/10.5061/dryad.jm63xsj7b). Derived grouping/spatial analysis: O'Connor, L.M.J., Pollock, L.J., Braga, J., Ficetola, G.F., Maiorano, L., Martinez-Almoyna, C., Montemaggiori, A., Ohlmann, M. & Thuiller, W. (2020). Unveiling the food webs of tetrapods across Europe through the prism of the Eltonian niche. *Journal of Biogeography* 47(1):181–192. DOI [10.1111/jbi.13773](https://doi.org/10.1111/jbi.13773); Zenodo [4308658](https://doi.org/10.5281/zenodo.4308658) and Dryad [10.5061/dryad.bcc2fqz79](https://doi.org/10.5061/dryad.bcc2fqz79).
- **Data access:** **ASSUMED (strong).** Dryad describes the literature-derived potential-interaction files and explicitly includes Turkey. Zenodo describes `Metaweb_adults.csv` (binary adult predator×prey adjacency), `Spp_Id.txt` and `SBMgroups_spp.csv` (46 trophic groups). The matrices were not independently downloaded, geographically filtered or reconciled link by link in Stage 1.
- **Raw size:** 1,151 tetrapod taxa in TETRA-EU (288 mammals, 509 breeding birds, 250 reptiles, 104 amphibians); 1,136 interacting species in the derived analysis / links not counted · **Aggregation plan:** select one published Turkish ecoregion using the source distribution layer, retain its local species pool, use the published 46-group classification, and merge only within those groups to ~20–24 nodes while retaining lynx, wolf and their documented principal prey where source resolution permits. Do not select charismatic species from the whole European pool, infer new edges, or treat range overlap as a feeding observation.
- **Data type:** qualitative binary potential interactions · **Provenance:** composite literature/expert metaweb plus range-based geographic filtering; **not an empirical local food web**.
- **Hard gates:** peer-reviewed publications and concrete matrix locations pass at Stage-1 `ASSUMED` · aggregation plausible only through the published ecoregion/group layers and remains high risk · explicit predator–prey structure pass · terrestrial biome pass (2 live; Turkey empty)
- **Scores:** data 2 · story 3 · geography 3 · cost 1 · recognition 2 = **11**
- **Tier:** 2 (high-curation-risk) · **Notes:** The only unsaturated-biome lead with an actual adjacency matrix. Anatolian lynx are brown-hare specialists and northwestern wolves primarily use wild ungulates, offering a credible cascade narrative; those local papers may corroborate selected edges but cannot be used to add unsourced ones. Stage 2 must first decide whether a clearly labelled potential-link metaweb is acceptable, then demonstrate that one source-defined ecoregion yields a coherent 15–25-node web. If either fails, park Turkey rather than manufacturing a local empirical web.

---

## Appendix — recorded, not planned under current gates

### Inner Black Sea basin Ecopath model, transboundary including Turkey — `black-sea-inner-basin`
- **Biome / Region:** Semi-enclosed marine basin · Inner Black Sea excluding the Azov Sea and extreme NW-shelf variability · **Lat/Lng (approx):** 43.0, 34.0 (basin model, not a Turkish coastal pin)
- **Source:** Akoglu, E. (2023). Ecological indicators reveal historical regime shifts in the Black Sea ecosystem. *PeerJ* 11:e15649. DOI [10.7717/peerj.15649](https://doi.org/10.7717/peerj.15649). Base model lineage: Akoglu, E., Salihoglu, B., Libralato, S., Oguz, T. & Solidoro, C. (2014). An indicator-based evaluation of Black Sea food web dynamics during 1960–2000. *Journal of Marine Systems* 134:113–125. DOI [10.1016/j.jmarsys.2014.02.010](https://doi.org/10.1016/j.jmarsys.2014.02.010).
- **Data access:** **ASSUMED (strong).** The open article identifies Table S2 as the relative diet-composition matrix and Table S1 as model inputs; the numerical supplement was not independently transcribed.
- **Raw size:** 22 functional groups incl. phytoplankton and detritus / links not counted · **Aggregation plan:** → 22 nodes, raw; preserve the source's two anchovy life-stanza groups and four gelatinous zooplankton groups. Use one published baseline, not an average of regime periods.
- **Data type:** weighted diet fractions and balanced Ecopath parameters · **Provenance:** empirical model synthesis using Black Sea literature plus adjacent-ecosystem diet evidence where necessary.
- **Hard gates:** citable open paper and matrix location pass · naturally sized groups and trophic layout pass · **marine saturation fail (8 live)** · transboundary whole-basin scope must remain explicit
- **Scores:** data 3 · story 3 · geography 2 · cost 3 · recognition 2 = **13**
- **Tier:** appendix · **Notes:** Exceptional anchovy collapse–*Mnemiopsis* outbreak–*Beroe* predator story, but the score cannot override marine saturation. Do not crop the basin model into a purported Turkish-only web.

### Sea of Marmara three-decade Ecopath models, Turkey — `sea-of-marmara`
- **Biome / Region:** Permanently stratified semi-enclosed marine sea · Sea of Marmara excluding the two straits · **Lat/Lng (approx):** 40.8, 28.0
- **Source:** Saygu, İ., Akoglu, E., Gül, G., Bedikoğlu, D. & Demirel, N. (2023). Fisheries impact on the Sea of Marmara ecosystem structure and functioning during the last three decades. *Frontiers in Marine Science* 9:1076399. DOI [10.3389/fmars.2022.1076399](https://doi.org/10.3389/fmars.2022.1076399). EcoBase model 770 (`Marmara Sea 2000s`). Temporal extension: Akoglu, E., Saygu, İ. & Demirel, N. (2024). Decadal changes in the Sea of Marmara indicate degraded ecosystem conditions and unsustainable fisheries. *Frontiers in Marine Science* 11:1412656. DOI [10.3389/fmars.2024.1412656](https://doi.org/10.3389/fmars.2024.1412656).
- **Data access:** **ASSUMED (strong).** The open paper states that all three models share the diet matrix in Supplementary Table A5; diet sources are in Table A3. The numerical matrix was not independently transcribed.
- **Raw size:** 17 functional groups incl. detritus, plus three fishing fleets / links not counted · **Aggregation plan:** → 17 nodes, raw; select one published decade and preserve the shared topology rather than blending periods.
- **Data type:** weighted diet fractions and balanced Ecopath parameters · **Provenance:** empirical model synthesis with local/adjacent-sea literature and data-poor stock assessments.
- **Hard gates:** publication, matrix location, richness and trophic layout pass · **marine saturation fail**
- **Scores:** data 3 · story 3 · geography 2 · cost 3 · recognition 2 = **13**
- **Tier:** appendix · **Notes:** Anchovy is a wasp-waist bottleneck and the paper documents fisheries-driven predator loss and regime change. Jellyfish are absent from the model; do not import Black Sea jellyfish links to enrich the story.

### Lamas/Limonlu coastal Ecopath model, Mersin, Turkey — `lamas-region`
- **Biome / Region:** Coastal Levantine marine, Cilician Basin · Lamas (Limonlu), Mersin · **Lat/Lng (approx):** 36.56, 34.23
- **Source:** Akgun, Y. & Akoglu, E. (2023). Randall's Threadfin Bream (*Nemipterus randalli*, Russell 1986) Poses a Potential Threat to the Northeastern Mediterranean Sea Food Web. *Fishes* 8(8):402. DOI [10.3390/fishes8080402](https://doi.org/10.3390/fishes8080402).
- **Data access:** **ASSUMED (strong).** The open article explicitly places the relative diet-composition matrix in Appendix Table A2 and model inputs/sources in Table A1. The matrix was not independently transcribed.
- **Raw size:** 21 groups/species incl. detritus (14 functional groups + six species + detritus) / links not counted · **Aggregation plan:** → 21 nodes, raw; retain source-resolved *N. randalli*, *Saurida undosquamis* and native predator groups.
- **Data type:** weighted diet fractions and balanced Ecopath parameters · **Provenance:** empirical model synthesis with new trawl biomass and 64 stomach samples for *N. randalli*, plus literature diets for other groups.
- **Hard gates:** open peer-reviewed paper, matrix location, richness and trophic layout pass · **marine saturation fail**
- **Scores:** data 3 · story 3 · geography 2 · cost 3 · recognition 1 = **12**
- **Tier:** appendix · **Notes:** Strong invasion cascade: Randall's threadfin bream can indirectly benefit some native fishes by suppressing another Lessepsian predator while negatively affecting the keystone sea-bream/porgy group. These are model mixed-trophic-impact results, not an observed removal experiment.

### Whole Aegean Sea Ecopath model, Greece + Turkey — `aegean-sea-keramidas`
- **Biome / Region:** Transboundary eastern Mediterranean marine basin · Aegean Sea · **Lat/Lng (approx):** 39.0, 25.0
- **Source:** Keramidas, I., Dimarchopoulou, D. & Tsikliras, A.C. (2022). Modelling and assessing the ecosystem of the Aegean Sea, a major hub of the eastern Mediterranean at the intersection of Europe and Asia. *Regional Studies in Marine Science* 56:102704. DOI [10.1016/j.rsma.2022.102704](https://doi.org/10.1016/j.rsma.2022.102704). Open manuscript: [Zenodo 7937996](https://zenodo.org/record/7937996/files/Keramidas_et_al_2022_EwE_Aegean.pdf).
- **Data access:** **ASSUMED (strong).** The open manuscript identifies Supplementary Table S4 as the diet matrix, based mainly on Aegean stomach-content surveys. The matrix was not independently transcribed.
- **Raw size:** 44 functional groups / links not counted · **Aggregation plan:** → ~24–25 nodes by merging only source-coherent fish, benthic and plankton guilds while retaining fisheries-important predators and forage fish; preserve the Greece+Turkey basin scope.
- **Data type:** weighted diet fractions and balanced Ecopath parameters · **Provenance:** empirical model synthesis for the 2003–2006 average state.
- **Hard gates:** publication and matrix location pass · natural functional groups make aggregation plausible · **marine saturation fail** · whole-basin scope must remain explicit
- **Scores:** data 3 · story 3 · geography 2 · cost 2 · recognition 2 = **12**
- **Tier:** appendix · **Notes:** Useful transboundary fisheries and introduced-species story, but not a Turkish coastal-local web and not eligible while marine is saturated.

### Gulf of Mersin Ecopath model, Turkey — `gulf-of-mersin`
- **Biome / Region:** Coastal Levantine marine · Gulf of Mersin, September 2009–September 2013 · **Lat/Lng (approx):** 36.45, 34.35
- **Source:** Saygu, İ., Heymans, J.J., Fox, C.J., Özbilgin, H., Eryaşar, A.R. & Gökçe, G. (2020). The importance of alien species to the food web and bottom trawl fisheries of the Northeastern Mediterranean, a modelling approach. *Journal of Marine Systems* 202:103253. DOI [10.1016/j.jmarsys.2019.103253](https://doi.org/10.1016/j.jmarsys.2019.103253).
- **Data access:** **ASSUMED.** The peer-reviewed abstract/institution record and a thesis carrying the Gulf model were located. A full numerical diet matrix was not obtained, and no exact group/link count is inferred from unrelated models.
- **Raw size:** published Ecopath model; group and link counts not established from the accessible abstract · **Aggregation plan:** deferred until the paper/thesis group table and diet matrix are opened; do not substitute the separate 21-group Lamas model.
- **Data type:** weighted Ecopath model, numerical diet matrix pending · **Provenance:** empirical model synthesis of trawl fisheries and alien/native functional groups.
- **Hard gates:** peer-reviewed publication pass · **matrix obtainability and exact aggregation still unconfirmed** · **marine saturation fail**
- **Scores:** data 3 · story 3 · geography 2 · cost 2 · recognition 1 = **11**
- **Tier:** appendix · **Notes:** Alien demersal/pelagic groups mediate benthic–pelagic coupling under trawling. Revisit only with the full model and if marine coverage reopens.

### Saros Bay Ecopath thesis model, northern Aegean, Turkey — `saros-bay`
- **Biome / Region:** Coastal northern Aegean marine · Saros Bay Special Environmental Protection Area · **Lat/Lng (approx):** 40.55, 26.50
- **Source:** Öksüzoğlu, T. (2022). *Modelling ecosystem structure and function of Saros Bay (North Aegean Sea)*. MSc thesis, İstanbul University. [Institutional/thesis record](https://thesis.rawdatalibrary.net/thesis/saros-korfezi-nin-kuzey-ege-denizi-ekosistem-yaps-fonksiyonlarnn?lang=en).
- **Data access:** **ASSUMED.** The thesis abstract confirms a balanced Ecopath model for September 2006–September 2008, but the thesis and its diet matrix were not obtained. The abstract supplies no exact group count.
- **Raw size:** not established from accessible evidence · **Aggregation plan:** deferred until the full thesis group and diet tables are obtained.
- **Data type:** weighted Ecopath model, numerical matrix pending · **Provenance:** MSc-thesis ecosystem model; grey-literature provenance must be explicit.
- **Hard gates:** citable thesis but not a peer-reviewed matrix publication · **matrix access, exact richness and marine saturation fail/unconfirmed**
- **Scores:** data 3 · story 2 · geography 2 · cost 2 · recognition 1 = **10**
- **Tier:** appendix · **Notes:** Dolphins, small pelagics, sharks and trawl closure offer a useful management narrative. Do not promote an unseen thesis matrix to Tier 1/2.

### Black Sea epiplankton and bathyplankton webs — `black-sea-plankton-petipa`
- **Biome / Region:** Marine plankton · Black Sea; original study is basin-level, not specifically Turkish · **Lat/Lng (approx):** 43.0, 34.0
- **Source:** Petipa, T.S., Pavlova, E.V. & Mironov, G.N. (1970), as indexed in Mangal networks 906 (`epiplankton`) and 907 (`bathyplankton`), dataset 49. Secondary catalogue: Cohen, J.E., Briand, F. & Newman, C.M. (1990). *Community Food Webs: Data and Theory*. Springer. Primary bibliographic details and any English translation remain a Stage-2 check.
- **Data access:** **ASSUMED.** Public Mangal records identify two qualitative plankton networks, both `all_interactions:false`; the original primary matrix was not independently reconciled.
- **Raw size:** 14 nodes and 51 interactions in epiplankton network 906; 14 nodes and 52 interactions in bathyplankton network 907 · **Aggregation plan:** none that honestly reaches the 15-node minimum. Keep epiplankton and bathyplankton separate and do not pad them with the later Ecopath model.
- **Data type:** qualitative presence/absence interactions · **Provenance:** empirical classic plankton subwebs as indexed by Mangal.
- **Hard gates:** established database + primary citation pass · **richness fail** · partial plankton-only scope · **marine saturation fail**
- **Scores:** data 2 · story 2 · geography 2 · cost 1 · recognition 2 = **9**
- **Tier:** appendix · **Notes:** Historically useful, but too small and incomplete for the atlas. `all_interactions:false` prohibits treating unrecorded feeding pairs as true absences.

---

## Rejected scored candidates

### Upper Yeşilırmak River isotope food-web study — `yesilirmak-river-isotope-web`
- **Biome / Region:** Impounded freshwater river · Four sites around Almus Dam, upper Yeşilırmak, Anatolia · **Lat/Lng (approx):** 40.38, 36.90
- **Source:** Kaymak, N., Winemiller, K.O., Akin, S., Altuner, Z., Polat, F. & Dal, T. (2018). Spatial and temporal variation in food web structure of an impounded river in Anatolia. *Marine and Freshwater Research* 69(9):1453–1471. DOI [10.1071/MF17270](https://doi.org/10.1071/MF17270).
- **Data access:** **INACCESSIBLE as a resolved web.** The article reports stable-isotope niche metrics and Bayesian source assimilation across sites/seasons, not a consumer×resource adjacency or diet matrix. No supplementary pairwise matrix was found.
- **Raw size:** four sampling sites and seasonal fish assemblages; no resolved web count · **Aggregation plan:** none; isotope biplots and source proportions do not specify pairwise consumption links.
- **Data type:** stable-isotope community metrics and mixing-model estimates · **Provenance:** empirical field study, not an empirical edge matrix.
- **Hard gates:** peer-reviewed publication pass · **node/edge matrix fail** · **freshwater saturation fail**
- **Scores:** data 2 · story 2 · geography 2 · cost 1 · recognition 1 = **8**
- **Tier:** rejected · **Notes:** The dam-associated shift in trophic diversity is useful narrative context only. Do not connect isotope-overlapping fishes and basal sources into an invented river web.

### Hirfanlı Reservoir fish trophic-guild review — `hirfanli-reservoir-fish-guilds`
- **Biome / Region:** Large freshwater reservoir · Hirfanlı Reservoir, central Anatolia · **Lat/Lng (approx):** 39.20, 33.55
- **Source:** Yoğurtçuoğlu, B., Ekmekçi, F.G. & Karachle, P.K. (2021). A review and assessment of fish trophic levels in a large reservoir of central Anatolia, Turkey. *Marine and Freshwater Research* 72(3):311–320. DOI [10.1071/MF20161](https://doi.org/10.1071/MF20161).
- **Data access:** **INACCESSIBLE as a whole web.** The review synthesizes stomach-content literature for eight native fishes (86 datasets in nine papers), estimates fractional trophic levels and proposes a fish-guild scheme. It does not publish a complete consumer×resource community matrix.
- **Raw size:** eight native fish species / 86 diet datasets · **Aggregation plan:** none; partial fish diets and trophic levels cannot supply basal-to-apex links or a 15-node whole web.
- **Data type:** literature-derived diet summaries and fractional trophic levels · **Provenance:** review/synthesis, not a resolved local network.
- **Hard gates:** peer-reviewed publication pass · **whole-web matrix and richness fail** · **freshwater saturation fail**
- **Scores:** data 2 · story 2 · geography 2 · cost 1 · recognition 1 = **8**
- **Tier:** rejected · **Notes:** Potentially useful corroboration if a separate Hirfanlı matrix emerges; not a licence to assemble a new web from nine isolated studies.

### Lake Beyşehir heavy-metal food-web study — `lake-beysehir-metal-web`
- **Biome / Region:** Large tectonic/karstic freshwater lake · Lake Beyşehir, Konya · **Lat/Lng (approx):** 37.75, 31.50
- **Source:** Altındağ, A. & Yiğit, S. (2005). Assessment of heavy metal concentrations in the food web of lake Beyşehir, Turkey. *Chemosphere* 60(4):552–556. DOI [10.1016/j.chemosphere.2005.01.009](https://doi.org/10.1016/j.chemosphere.2005.01.009).
- **Data access:** **INACCESSIBLE as a resolved community web.** The abstract enumerates water, sediment, plankton and four fishes with metal concentrations; no feeding-link matrix was found.
- **Raw size:** water, sediment, plankton and four fish species · **Aggregation plan:** none; below the 15-node minimum and pairwise diets are unresolved.
- **Data type:** contaminant measurements along a generalized pathway · **Provenance:** empirical environmental-chemistry study, not a resolved network.
- **Hard gates:** peer-reviewed publication pass · **matrix and richness fail** · **freshwater saturation fail**
- **Scores:** data 1 · story 2 · geography 2 · cost 1 · recognition 2 = **8**
- **Tier:** rejected · **Notes:** Metal transfer is not synonymous with a measured feeding web.

### Kızılırmak Delta fuzzy cognitive maps — `kizilirmak-delta-fuzzy-maps`
- **Biome / Region:** Coastal delta/wetland · Kızılırmak Delta, Samsun · **Lat/Lng (approx):** 41.64, 35.995
- **Source:** Özesmi, U. (2006). Ecosystems in the Mind: Fuzzy Cognitive Maps of the Kizilirmak Delta Wetlands in Turkey. arXiv:q-bio/0603022. [Open preprint](https://arxiv.org/abs/q-bio/0603022).
- **Data access:** **INACCESSIBLE as a feeding matrix.** The preprint converts 31 stakeholder cognitive models into adjacency matrices of social-ecological causal beliefs. These are not observed predator–prey interactions.
- **Raw size:** 31 stakeholder models, not a trophic node/link count · **Aggregation plan:** none; stakeholder variables and causal signs cannot be relabelled as species and diets.
- **Data type:** fuzzy cognitive-map causal links · **Provenance:** stakeholder-model synthesis, not an empirical food web and not a peer-reviewed matrix publication.
- **Hard gates:** **provenance/publication and trophic-matrix fail** · wetland would otherwise be unsaturated
- **Scores:** data 1 · story 2 · geography 3 · cost 1 · recognition 2 = **9**
- **Tier:** rejected · **Notes:** The delta remains an attractive future target, but only a published feeding matrix would justify re-screening it.

## Other rejected or out-of-scope leads

- **Anatolian lynx and wolf diet studies** — Mengüllüoğlu et al. (2018), DOI [10.1002/ece3.4439](https://doi.org/10.1002/ece3.4439), and Mengüllüoğlu et al. (2019), DOI [10.7717/peerj.7446](https://doi.org/10.7717/peerj.7446), supply local predator diets, not complete community webs. They may corroborate selected TETRA-EU links but must not be merged into a new synthetic matrix.
- **Soil nematode and onion/agricultural studies** — trophic-guild composition and soil indicators, no resolved soil consumer–resource matrix.
- **Kızılırmak/Yeşilırmak estuarine macrobenthos and Sultan Marshes trophic-status studies** — community/environmental measurements, not resolved feeding links.
- **Isolated GloBI taxon records** — useful for cross-checking individual diets but not a bounded Turkish community web.
- **Mangal Georgia/Armenia flea networks** — outside Turkey and host–parasite scope; no geographic substitution.
- **Existing whole-Europe/boreal metaweb ledger candidates** — not re-scored or duplicated; this Turkey row concerns only a possible Turkish geographic realization of the cited source.

## Verification priorities

1. **Decide provenance first:** determine whether the atlas accepts a clearly labelled range-filtered potential-link metaweb. If not, reject `anatolian-tetrapod-metaweb` and park Turkey; do not relabel it empirical.
2. **Reproduce the Turkish subset:** obtain TETRA-EU interactions, species ids, distribution layer and the O'Connor 46-group table; select one source-defined Turkish ecoregion before any aggregation.
3. **Audit links locally:** use Anatolian lynx/wolf publications only to corroborate or challenge documented links, with every discrepancy reported rather than silently rewritten.
4. **Test aggregation honestly:** retain source groups and natural diet guilds; no charismatic-species cherry-picking, invented producers, or range-overlap-to-feeding conversion.
5. **Do not spend Stage 2 on appendix models unless policy changes:** Black Sea, Marmara, Lamas, Aegean and Mersin are strong sources but fail marine saturation. Their model scenario outputs must never be described as observed removal experiments.

## Recommendation

Advance only `anatolian-tetrapod-metaweb` to independent Stage 2 verification as a **Tier 2, high-curation-risk composite/metaweb**. It is the sole candidate in an unsaturated biome with a citable adjacency matrix and a source-supported aggregation route. If the potential-link provenance or a source-defined ≤25-node Turkish ecoregion is unacceptable, park the country rather than promoting the higher-scoring marine appendices or constructing links from isotope plots, trophic levels and isolated diet papers.
