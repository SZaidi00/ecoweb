# Region: Zimbabwe — terrestrial, savanna waterhole, reservoir & Zambezi systems
**Researched:** 2026-12-05 · **Status:** complete (Stage 1 — awaiting independent verification)

**Scope:** Zimbabwe as one country-scale target, including Hwange National Park and its adjacent Sikumi Forest and communal areas, Gonarezhou, Mana Pools, Matusadona, Sengwa and miombo/other terrestrial systems, the Zambezi within Zimbabwe, transboundary Lake Kariba, Lake Chivero/McIlwaine and other reservoirs. Source-defined transboundary extents are retained rather than cropped into Zimbabwe-only observations. Lake Liambezi in Namibia, Upper Zambezi studies outside Zimbabwe and Hirst's eastern Transvaal thesis in South Africa were excluded rather than relabelled as Zimbabwean. Pollination-only and host–parasitoid-only networks are outside the current product surface.

**Previous records:** No Zimbabwe file or candidate was present in `researched/`, `researched/notbuildable/`, `verified/`, `implemented/` or the sweep ledger. The earlier Africa-wide research rejected a three-group Lake Kariba pelagic model. This sweep distinguishes that three-node subsidiary analysis from Machena et al.'s full nine-living-group-plus-detritus model and corrects the record without editing the archived Africa files. No verified or implemented columns were changed.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: estuary 10, marine 8, freshwater 3 and grassland 3 (all saturated), terrestrial-forest 2, wetland 1 and desert 1. No Zimbabwean web is live. Conventional reservoir and savanna candidates are therefore appendix-only even with strong data. A clearly labelled seasonal-wetland or other unsaturated-biome web remains eligible.

**Outcome:** one Tier 1, high-curation-risk candidate: `hwange-plankton-metaweb`. Its open figshare supplement supplies a 108×108 qualitative metaweb used to derive 141 waterhole-month webs. The local species pool is empirical, but feeding links combine literature, personal expertise, taxonomy and allometric inference; the complete species-by-sampling table is not deposited. The defensible route is therefore the published regional metaweb with potential/inferred links explicitly labelled, not a claimed locally observed web. Lake Chivero has an atlas-sized 20-node Mangal web but is blocked by freshwater saturation and reconciliation flags. Lake Kariba has a genuine weighted diet table but only nine living groups plus detritus. Four other leads fail the resolved whole-community-matrix, trophic-depth or biome gates.

**Access terminology:** `ASSUMED` means a citable source and concrete matrix location were found and inspected at discovery level, but the data were not independently curated, transcribed or reconciled in Stage 1. `INACCESSIBLE` means the required resolved community matrix was not obtained. Neither label is Stage-2 verification. No candidate is marked VERIFIED.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. “Matrix” means the node/link, feeding-preference, flow or diet data needed for curation, not merely nutrient measurements, isotope values, network metrics or an abundance table. A numerical score never overrides a hard-gate failure.

| Candidate id | Ecosystem | Biome | Raw size | Data access | Scores | Total | Tier / decisive gate |
|---|---|---|---:|---|---|---:|---|
| `hwange-plankton-metaweb` | Hwange natural and artificial waterholes, 2013 regional plankton metaweb | Semi-arid savanna wetland | 108 matrix rows / 2,537 binary ones; 141 derived local webs | ASSUMED strong; open figshare 108×108 matrix inspected; local occurrence table absent | 2, 3, 3, 2, 2 | 12 | **1 — high-curation-risk; inferred/potential links and aggregation** |
| `lake-chivero-fish-web` | Lake Chivero (formerly McIlwaine), major fish and basal/consumer groups | Freshwater reservoir | 20 nodes / 41 directed interaction records | ASSUMED strong; Mangal 1513 records inspected; `all_interactions:false`; primary chapter not reconciled | 2, 2, 2, 3, 2 | 11 | Appendix — freshwater saturation + database/source reconciliation |
| `lake-kariba-ecopath` | Whole Lake Kariba, Zimbabwe/Zambia | Freshwater reservoir | 9 living groups + detritus = 10 compartments | ASSUMED strong; open Table 1 diet percentages and Table 2 parameters inspected | 3, 3, 2, 1, 3 | 12 | Appendix — richness + freshwater saturation |
| `hwange-herbivore-diet-networks` | Hwange subset of southeastern African large-herbivore diet networks | Savanna plant–herbivore subweb | 30 herbivores and 893 food-plant taxa across 10 sites; Hwange-only matrix not isolated | Open Dryad diet data, but no whole-community web | — | — | **Rejected — two-level partial subweb + grassland saturation** |
| `hwange-megaherbivore-subsidies` | Artificial waterholes and wildlife dung/nutrient inputs | Semi-arid savanna wetland | Dung, nutrient-leaching and fluorescence measurements | INACCESSIBLE as a consumer–resource matrix because none was measured | — | — | **Rejected — process/subsidy study, no feeding edges** |
| `zimbabwe-terrestrial-community-webs` | Gonarezhou, Mana Pools, Sengwa, miombo, soil and other terrestrial systems | Savanna/woodland/soil | Species, habitat and selected-diet studies only | INACCESSIBLE — no resolved local whole-community matrix found | — | — | **Rejected — no resolved web + grassland saturation where applicable** |
| `zimbabwe-other-reservoir-webs` | Malilangwe, Cleveland, Manyame, Mutirikwi, Osborne, Mazvikadei and other reservoirs | Freshwater | Community, habitat, fisheries and water-quality studies | INACCESSIBLE — no additional resolved whole-web matrix found | — | — | **Rejected — no resolved web + freshwater saturation** |

## Sweep log

Searches were run 2026-12-05. Query strings below are recorded verbatim; closely related follow-ups are grouped on the same line. A zero-hit result means that no additional resolved Zimbabwean community matrix surfaced, not that a database has no Zimbabwean taxon records. Direct APIs, archives and document probes are logged separately from web queries.

### Web of Life

- Web query: `site:web-of-life.es Zimbabwe "food web"` → no result.
- Direct catalogue/API: `GET https://www.web-of-life.es/api/v1/networks.csv` → 330 network rows. All fields were searched for `zimbabwe`, `zambezi`, `kariba`, `hwange`, `gonarezhou`, `mana pools`, `matusadona`, `miombo`, `chivero`, `mcilwaine`, `manyame`, `mazoe`, `chimanimani`, `nyanga`, `matobo`, `save river`, `runde` and `limpopo`; no matching record was found.

### GloBI

- Web queries: `site:globalbioticinteractions.org Zimbabwe trophic "food web"`; `GloBI "Lake McIlwaine" OR "Lake Chivero" Marshall`; `GloBI Hwange Hulot "food web"`; `GloBI API sourceDOI interaction parameter accordingTo DOI` → generic aggregation pages and API documentation, no bounded Zimbabwean community dataset.
- Direct source probes used `GET https://api.globalbioticinteractions.org/interaction?type=json.v2&interactionType=eats&sourceDOI=<doi>` for `10.1080/20442041.2020.1754112`, `10.1080/20442041.2021.1935612` and `10.1007/978-94-009-7983-3_14`. Initial responses were byte-identical generic interaction payloads, so the apparent filter was not accepted as evidence of source coverage. Bounded retries with both `sourceDOI` and `accordingTo` returned HTTP 403. No GloBI source-specific count or new candidate was inferred.

### Mangal

- Web query: `site:mangal.io Zimbabwe food web ecological network` → no useful whole-community result.
- Direct APIs: `GET https://mangal.io/api/v2/dataset?count=10000` → 175 datasets; `GET https://mangal.io/api/v2/network?count=10000` → 1,487 networks. Records were searched using the scope terms listed under Web of Life. No network point fell in the Zimbabwe bounding box 25.0–33.2°E, 15.5–22.8°S.
- Dataset 129/network 1513, `marshall_1982`, was the only match: “Food web structure of the major fish species in Lake McIlwaine (now Lake Chivero), Zimbabwe.” `GET /api/v2/dataset/129`, `/network/1513` and `/reference/128` supplied DOI `10.1007/978-94-009-7983-3_14`, pages 156–188 and a legacy `globalwebdb.com` data pointer. Network metadata say `all_interactions:false`.
- `GET /api/v2/node?network_id=1513&count=1000` returned 20 nodes. `GET /api/v2/interaction?network_id=1513&count=10000` returned 41 directed presence/absence records: 35 predation and six detritivory, all labelled “field observation and literature.” One record has value −1. Several taxonomy mappings and original spellings require source reconciliation; nested `/node` and `/interaction` routes returned 404 and were not used to infer data.

### Netzschleuder

- Web query: `site:networks.skewed.de Zimbabwe food web` → no result.
- Direct catalogue API: `GET https://networks.skewed.de/api/nets` → 829 network names/records; no Zimbabwean or named-system entry surfaced. Generic mirrors were not treated as independent candidates.

### Ecopath / EcoBase publications and aquatic models

- Broad queries: `Zimbabwe Ecopath Lake Kariba trophic model diet matrix`; `"A preliminary assessment of the trophic structure of Lake Kariba"`; `"A preliminary assessment of the trophic structure of Lake Kariba" PDF 130 137`; `site:digitalarchive.worldfishcenter.org "Lake Kariba" "Machena" 1993`; `"Lake Kariba" "10 groups" Ecopath diet`; `"Lake Kariba" "Table 2" "diet" Machena Kolding Sanyanga 1993`; `"Lake Kariba" "diet matrix" "10" Machena Kolding Sanyanga`; `"Lake Kariba" "Input diet compositions of each group"`; `ICLARM Conference Proceedings 26 "Trophic Models of Aquatic Ecosystems" PDF 1993`; `Zimbabwe "trophic model" reservoir lake savanna -Kariba`.
- Other-model queries: `Zimbabwe Ecopath "Lake Chivero" OR "Lake McIlwaine" OR "Manyame" OR "Mazowe" trophic model`; `Zimbabwe "food web" 2024 2025 2026 trophic network matrix`; `Zimbabwe "stable isotope" "food web" Hwange Kariba Zambezi`.
- The complete [EcoBase catalogue](https://ecobase.ecopath.org/index.php?action=base) was searched for Zimbabwe, Zambezi, Kariba, Hwange, Gonarezhou, Chivero, McIlwaine, Manyame and Mazoe. Only [model 284, Lake Kariba](https://ecobase.ecopath.org/php/protect/base_model.php?lang=&provenance=web&ident=&pass=&action=base&model=284), matched: Zimbabwe, lake, 1980, 5,364 km², 10 Ecopath groups and one fleet.
- The open ICLARM Conference Proceedings 26 volume was inspected at pp. 130–137. The abstract defines nine major living groups; Table 1 prints input diet percentages and Table 2 adds detritus as group 10. The [FAO Kariba review](https://www.fao.org/4/v6455e/V6455E04.htm) separately prints a three-trophic-group pelagic tigerfish–kapenta–zooplankton diet matrix in Table 9. These are not interchangeable models.
- The 2025 review manuscript *Six decades of ecological research on Lake Kariba: synthesis, knowledge gaps, and future research priorities* was searched for Ecopath, food web, trophic model, diet matrix and stable isotope. It contains no newer matrix and instead calls for multi-taxa surveys and better interspecific-interaction data. Recent single-species crayfish/tigerfish diet studies do not supply a replacement community model.

### figshare / Zenodo / Dryad / HAL and other open repositories

- Broad queries: `Zimbabwe "food web" (site:zenodo.org OR site:figshare.com OR site:datadryad.org) trophic matrix`; `Hwange "food web" (site:zenodo.org OR site:figshare.com OR site:datadryad.org)`; `"Hwange" "food web" (site:figshare.com OR site:zenodo.org OR site:datadryad.org OR site:osf.io) Hulot`; `"Lake Kariba" "food web" (site:figshare.com OR site:zenodo.org OR site:datadryad.org) matrix`; `site:datadryad.org "Hwange" trophic food web`; `site:zenodo.org "Hwange" "food web" Hulot`; `site:zenodo.org "Zimbabwe" "trophic interactions" food web`; `site:figshare.com "Zimbabwe" "food web" trophic`.
- Figshare API searches for `Zimbabwe food web`, `Hwange food web`, `Lake Kariba food web` and `Lake Chivero food web` found the relevant deposit only for Hwange: [figshare 16661213](https://doi.org/10.6084/m9.figshare.16661213.v1). Its API record lists CC BY 4.0 and three files: `tinw_a_1935612_sm4366.docx` (file 30848276), `tinw_a_1935612_sm4114.docx` (30848279) and `tinw_a_1935612_sm3842.txt` (30848282).
- The two Word supplements contain spatial-autocorrelation results/figures and the beta-diversity method, not a species-by-sampling table. The plain-text file is a 108-row by 108-column binary metaweb with 2,537 ones. It has 106 unique row labels: `Eudiaptomus gracilis` and `Trichotria tetractis` each occur twice, while header label `Cymbella sp.` has no identically named row. These are Stage-2 reconciliation gates, not silently corrected errors.
- Zenodo API queries with those four phrases returned broad OR-like result sets rather than exact phrase searches; inspected hits supplied no additional resolved Zimbabwean matrix. Targeted web queries likewise found no relevant Zenodo deposit.
- Dryad API `q=` searches returned one record for Zimbabwe and Hwange, the large-herbivore diet dataset `10.5061/dryad.brv15dvcj`, and zero for Kariba and Chivero. The alternative `query=` parameter returned the entire 73,502-dataset catalogue and was discarded as unfiltered. The herbivore dataset is a real open resource but a partial plant–herbivore surface, not a whole web.
- HAL API record `hal-03826992` supplied the open 2021 manuscript and DOI. The HAL manuscript and the separate CNRS-hosted 2020 paper were both inspected. The 2020 paper uses 57 displayed taxa/tropho-species and 66 matrices; the 2021 study expands to 108 matrix rows and 141 derived local webs. Their versions must not be merged silently.

### Primary literature — Hwange waterholes and terrestrial herbivores

- Initial Hwange queries: `Hwange OR Gonarezhou OR "Mana Pools" "food web" trophic network Zimbabwe`; `Hwange waterholes "food web" matrix Hulot 2020`; `"Temporal changes in food web structure in semiarid waterholes" supplementary data`; `"Temporal changes in food web structure in semiarid waterholes" "Supplemental material"`; `"Hulot" "Msiteli-Shumba" "matrices" data Hwange`; `"Hwange" "66 food webs" data`; `"Hwange" "trophic interactions" plankton data 2022 2023 2024 2025`.
- Matrix/version queries: `"Temporal changes in food web structure" "adjacency"`; `"Temporal changes in food web structure" "species" "links"`; `"Temporal changes in food web structure" 57 species 66 matrices`; `"Spatiotemporal beta diversity of plankton species and their interactions" data supplementary`; `"Spatiotemporal beta diversity" Hulot PDF Hwange`; `"10.1080/20442041.2021.1935612" supplementary food webs data`; `"1935612" "supplemental" "Table" Hwange`; `"1935612_sm"`; `"16661213" Hwange supplementary metaweb`; `"Spatiotemporal beta diversity" "Supplemental Table S2"`; `"Spatiotemporal beta diversity" "matrix" "57"`; `"Spatiotemporal beta diversity" "16 of 44" zooplankton`; `"Spatiotemporal beta diversity" "Food web construction"`; `"Hulot" "1935612" "meta-food web" matrix`; `"tinw_a_1935612_sm3842"`; `"Spatiotemporal beta diversity" "141 food webs"`; `"Hulot" "Hwange" "108" "metaweb"`.
- The full 2020 paper states that 66 binary prey–predator matrices were constructed from literature, expertise, taxonomy and allometry; 16 of 44 zooplankton species required approximations. The full 2021 manuscript states that all observed taxa were used to build a potential-interaction meta-food web, from which 141 local webs were extracted. Only the metaweb, not all 141 local matrices or the complete occurrence table, is deposited.
- Herbivore queries: `"The generality of cryptic dietary niche differences" Hwange Zimbabwe`; `"The generality of cryptic dietary niche differences in diverse large-herbivore assemblages" data`; `"A first assessment of megaherbivore subsidies" DOI`. The PNAS/Dryad study covers about 4,000 fecal samples, 30 herbivores and 893 plant taxa at ten sites. The open 2019 subsidy manuscript measures dung density, nutrient content/leaching and fluorescence excitation–emission matrices, not trophic links.

### Primary literature — Kariba, Chivero and other aquatic systems

- Chivero queries: `"Food web structure of the major fish species in Lake McIlwaine"`; `"Lake McIlwaine" "food web" Marshall 1982 matrix`; `"The fish of Lake McIlwaine" Marshall 1982 food web figure`; `"Lake McIlwaine" "Marshall" "food web structure" fish species`; `"Food web structure" "Lake McIlwaine" "Figure" Marshall`. Mangal supplied the only complete node/link representation found. The Springer chapter page and bibliography were inspected, but the publisher PDF returned HTML rather than the chapter PDF, so no cell-by-cell claim is made about Marshall's printed figure.
- Nonlocal floodplain check: `"Food Web Structure and Trophic Dynamics of a Fish Community in an Ephemeral Floodplain Lake" Zimbabwe` → Peel et al. 2019 concerns Lake Liambezi in Namibia, not Zimbabwe; excluded.
- Other-reservoir queries: `Zimbabwe reservoir "food web" Malilangwe Cleveland Manyame Mutirikwi Osborne Mazvikadei`; `Zimbabwe "trophic network" Hwange Gonarezhou Zambezi Kariba Chivero`; `Zimbabwe "trophic interactions" community matrix savanna soil freshwater`; `Zimbabwe "food web" "adjacency matrix" OR "interaction matrix"`; `Zimbabwe "food web" "trophic network" ecology matrix`. Results are community composition, habitat assessment, water quality, fisheries, parasites and selected diets, not another resolved whole web.

### Primary literature — terrestrial, woodland, soil and nonlocal false positives

- Broad queries: `Zimbabwe terrestrial savanna woodland "food web" trophic interactions`; `Zimbabwe woodland savanna "energy flow" "food web"`; `Sengwa Zimbabwe "food web" trophic structure`; `"Sengwa" "energy flow" trophic ecosystem`; `Miombo Zimbabwe "food web" matrix trophic network`; `Zimbabwe "soil food web" miombo woodland trophic matrix`; `Zimbabwe soil nematode "food web" energy flux`; `Zimbabwe dung carrion termite "food web" trophic interactions`; `Zimbabwe "trophic structure" savanna woodland ecosystem community`.
- Protected-area queries: `"Gonarezhou" "food web" trophic ecology matrix`; `"Mana Pools" "food web" trophic ecology matrix`. No resolved local producer-to-apex matrix surfaced.
- Hirst follow-up: `"Habitat Selection by Large Wild Ungulates" Zimbabwe food web energy flow` → the thesis abstract locates the study in eastern Transvaal, South Africa, and reports habitat selection and production, not a Zimbabwean feeding matrix; excluded.

**Documents and records actually inspected:** Web of Life networks CSV; complete Mangal dataset/network APIs and Chivero dataset/network/reference/node/interaction records; Netzschleuder catalogue API; complete EcoBase catalogue and model 284; open ICLARM volume pp. 130–137 and FAO Kariba Table 9; [Hulot et al. 2020 open CNRS PDF](https://www.za-hwange.cnrs.fr/wp-content/uploads/102-Hulot-et-al.-2020_Inland-Waters.pdf); [Hulot et al. 2021 HAL manuscript](https://hal.sorbonne-universite.fr/hal-03826992/document) and all three figshare supplement files; [Hulot et al. 2019 subsidy manuscript](https://cnrs.hal.science/hal-04250048/document); 2025 Kariba review manuscript; Marshall chapter metadata and Springer record; PNAS large-herbivore Dryad record and abstract; Hirst thesis abstract. Discovery-level inspection is not independent Stage-2 verification.

---

## Tier 1 — build next

### Hwange plankton metaweb, Zimbabwe — `hwange-plankton-metaweb`
- **Biome / Region:** Semi-arid savanna natural and artificial waterholes · Hwange National Park, adjacent Sikumi Forest and communal areas, Zimbabwe · **Lat/Lng (approx):** −19.0, 27.0 (regional pin; individual pans span the study landscape)
- **Source:** Hulot, F.D., Msiteli-Shumba, S., Iung, M., Noûs, C. & Thébault, E. (2021). Spatiotemporal beta diversity of plankton species and their interactions in permanent and temporal waterholes in a semiarid savannah. *Inland Waters* 11(4):508–521. DOI [10.1080/20442041.2021.1935612](https://doi.org/10.1080/20442041.2021.1935612); open supplement DOI [10.6084/m9.figshare.16661213.v1](https://doi.org/10.6084/m9.figshare.16661213.v1). Companion: Hulot, F.D., Msiteli-Shumba, S., Bonhomme, M. & Legendre, S. (2020). Temporal changes in food web structure in semiarid waterholes. *Inland Waters* 10(4):542–550. DOI [10.1080/20442041.2020.1754112](https://doi.org/10.1080/20442041.2020.1754112).
- **Data access:** **ASSUMED (strong), not independently verified.** Figshare file `tinw_a_1935612_sm3842.txt` was downloaded and parsed at discovery level: 108 data rows, each with 108 binary predator/prey cells, totalling 2,537 ones. The two Word supplements contain supporting statistics and methods. The complete species-by-sampling table and 141 individual local matrices are not included. Matrix orientation, labels and version must be reconciled before any aggregation.
- **Raw size:** 108 matrix rows / 2,537 binary ones; 106 unique row labels; 141 derived waterhole-month webs · **Aggregation plan:** → ~22–25 nodes using source-consistent trophic profiles and natural phytoplankton, rotifer, cladoceran and copepod groupings; preserve bacteria, small phytoplankton, protists, POM/DOM, nauplii and ecologically distinct predatory copepods. Use only the 2021 version, and do not pool taxa merely to reach the ceiling.
- **Data type:** qualitative binary potential interactions · **Provenance:** composite — empirical local plankton occurrence pool plus literature, expert, taxonomic and allometric feeding inference; **not an entirely observed local edge list**
- **Hard gates:** peer-reviewed paper and concrete open matrix pass at Stage-1 `ASSUMED` · aggregation is plausible but high risk · explicit trophic levels and basal resources pass · wetland biome pass (1 live; Zimbabwe empty) · full local occurrence data are absent, so only the regional metaweb route passes provisionally
- **Scores:** data 2 · story 3 · geography 3 · cost 2 · recognition 2 = **12**
- **Tier:** 1 (high-curation-risk) · **Notes:** Thirty waterholes were sampled over seven months in 2013. Wet-season webs are richer and more connected; drying simplifies webs, while artificial pumping has little measured effect on most descriptors. Predatory copepods, omnivory and detrital/bacterial pathways offer explainable cascade stories. Stage 2 must decide whether this explicitly inferred metaweb is acceptable, reconcile `Eudiaptomus gracilis` and `Trichotria tetractis` duplicates and the `Cymbella sp.` header/row mismatch, confirm row-prey/column-predator orientation, and produce a source-faithful ≤25-node aggregation. Do not reconstruct 141 local webs without the occurrence matrix, merge the 2020 and 2021 versions, or describe all links as direct Hwange observations. If those tests fail, Zimbabwe has no Tier 1/2 candidate.

## Tier 2 — backlog

None.

---

## Appendix — recorded, not planned under current gates

### Lake Chivero major-fish food web — `lake-chivero-fish-web`
- **Biome / Region:** Eutrophic tropical freshwater reservoir · Lake Chivero (formerly Lake McIlwaine), near Harare, Zimbabwe · **Lat/Lng (approx):** −17.90, 30.79
- **Source:** Marshall, B.E. (1982). The fish of Lake McIlwaine. In Thornton, J.A. (ed.), *Lake McIlwaine: The Eutrophication and Recovery of a Tropical African Man-Made Lake*, pp. 156–188. Springer Netherlands. DOI [10.1007/978-94-009-7983-3_14](https://doi.org/10.1007/978-94-009-7983-3_14). Mangal dataset 129/network 1513 is a database mirror, not the primary citation.
- **Data access:** **ASSUMED (strong).** Mangal supplies 20 named nodes and 41 directed interactions. Network metadata say `all_interactions:false`, and the legacy GlobalWebDB pointer is not a current primary-data route. The records were counted and inspected but not reconciled with Marshall's original chapter figure/table.
- **Raw size:** 20 nodes / 41 directed interaction records · **Aggregation plan:** → 20 nodes, raw, only after source reconciliation; do not add taxa to compensate for missing interactions or split the pooled basal and invertebrate groups.
- **Data type:** qualitative presence/absence · **Provenance:** empirical local field observation and literature synthesis, subject to primary-source confirmation
- **Hard gates:** citable chapter and concrete matrix pass provisionally · 20-node richness and trophic layout pass · **freshwater saturation fail (3 live)** · incomplete-network flag and database anomalies remain
- **Scores:** data 2 · story 2 · geography 2 · cost 3 · recognition 2 = **11**
- **Tier:** appendix · **Notes:** A naturally atlas-sized web spanning phytoplankton, algae, macrophytes, detritus, zooplankton, invertebrates and nine fish taxa, with tigerfish and catfish near the top. Eutrophication/recovery gives useful context. Stage 2 must reconcile one value −1, `all_interactions:false`, original misspellings and clearly suspect taxonomy mappings (including algal rows mapped to `Archanara algae`) before treating the mirror as authoritative. Revisit only if freshwater coverage reopens.

### Lake Kariba ECOPATH II model, Zimbabwe/Zambia — `lake-kariba-ecopath`
- **Biome / Region:** Large tropical reservoir · whole transboundary Lake Kariba · **Lat/Lng (approx):** −16.8, 28.2
- **Source:** Machena, C., Kolding, J. & Sanyanga, R.A. (1993). A preliminary assessment of the trophic structure of Lake Kariba, Africa. In Christensen, V. & Pauly, D. (eds.), *Trophic Models of Aquatic Ecosystems*, ICLARM Conference Proceedings 26, pp. 130–137. [Open volume](https://worldfishcenter.org/publication/trophic-models-aquatic-ecosystems); [EcoBase model 284](https://ecobase.ecopath.org/php/protect/base_model.php?lang=&provenance=web&ident=&pass=&action=base&model=284).
- **Data access:** **ASSUMED (strong).** The open chapter was inspected. Table 1 prints input diet compositions in percent; Table 2 prints biomass, export, P/B, Q/B, ecotrophic efficiency, trophic level and mortality parameters. No transcription or independent cell reconciliation was performed.
- **Raw size:** nine living groups plus detritus = 10 compartments / links not counted · **Aggregation plan:** none that honestly reaches 15 nodes. Do not split the pooled cichlids or add mormyrids/insects from other studies to pad richness; those omissions are explicit in the chapter.
- **Data type:** weighted diet percentages and Ecopath biomass/flow parameters · **Provenance:** empirical/model synthesis from local literature, catches and production estimates, with assumptions documented in the chapter
- **Hard gates:** publication and matrix location pass provisionally · trophic layout passes · **15-node richness fail** · **freshwater saturation fail**
- **Scores:** data 3 · story 3 · geography 2 · cost 1 · recognition 3 = **12**
- **Tier:** appendix · **Notes:** Tigerfish–kapenta–zooplankton and the introduced *Limnothrissa miodon* provide a strong invasion/fishery story. The full model also includes *Synodontis zambezensis*, cichlids, mussels, phytoplankton, macrophytes, periphyton and detritus. The separate FAO three-group pelagic analysis explains the earlier Africa-sweep rejection but must not erase the full ten-compartment model. The 2025 review identifies continuing interaction-data gaps rather than a newer resolved model.

---

## Rejected in sweep

### Hwange large-herbivore diet networks — `hwange-herbivore-diet-networks`
Pansu, J. et al. (2022). The generality of cryptic dietary niche differences in diverse large-herbivore assemblages. *Proceedings of the National Academy of Sciences* 119(35):e2204400119. DOI [10.1073/pnas.2204400119](https://doi.org/10.1073/pnas.2204400119); Dryad [10.5061/dryad.brv15dvcj](https://doi.org/10.5061/dryad.brv15dvcj). This is an excellent taxonomically explicit DNA-metabarcoding resource covering Hwange and nine other sites. It is a plant–herbivore subweb without predators or a complete local producer-to-apex community, not a whole Hwange food web. Do not combine it with the separate plankton metaweb as though both were one sampling design. Grassland is independently saturated.

### Hwange megaherbivore nutrient subsidies — `hwange-megaherbivore-subsidies`
Hulot, F.D., Prijac, A., Lefebvre, J.-P., Msiteli-Shumba, S. & Kativu, S. (2019). A first assessment of megaherbivore subsidies in artificial waterholes in Hwange National Park, Zimbabwe. *Hydrobiologia* 837:161–175. DOI [10.1007/s10750-019-3968-x](https://doi.org/10.1007/s10750-019-3968-x). The open manuscript measures dung densities, carbon/nitrogen/phosphorus content and leaching, plus fluorescence excitation–emission matrices. Those are nutrient-process data, not consumer–prey links. The elephant-centered subsidy narrative can contextualize the metaweb but cannot add feeding edges to it.

### Zimbabwean terrestrial community webs — `zimbabwe-terrestrial-community-webs`
Searches across Gonarezhou, Mana Pools, Matusadona, Sengwa, miombo woodland, soil, carrion/dung and termite systems found protected-area inventories, habitat selection, production, nutrient cycling and selected-diet studies, but no resolved local whole-community matrix. Grassland/savanna candidates also face saturation. No species list or general savanna diet account was converted into a synthetic web.

### Other Zimbabwean reservoir webs — `zimbabwe-other-reservoir-webs`
Malilangwe, Cleveland, Manyame, Mutirikwi, Osborne and Mazvikadei searches returned macroinvertebrate or fish assemblages, habitat-quality assessments, parasites, water quality and fisheries studies. No additional resolved whole-web matrix was found, and freshwater is saturated. Individual diet or isotope studies were not promoted to community webs.

## Other exclusions and false positives

- **Lake Liambezi:** Peel et al. (2019), DOI [10.3389/fenvs.2019.00192](https://doi.org/10.3389/fenvs.2019.00192), is a real floodplain food-web study but located in Namibia; not a Zimbabwean candidate.
- **Hirst (1973) ungulate/energy-flow thesis:** located in eastern Transvaal, South Africa, and focused on habitat selection and productivity; excluded.
- **Upper Zambezi/Okavango datasets:** existing transboundary research and non-Zimbabwean field webs were not relabelled or cropped into a new national candidate.
- **Hydrological, fisheries, contaminant and trophic-level indicators:** useful supporting evidence but not pairwise feeding data.
- **Host–parasitoid, pollination and other non-trophic networks:** outside the current product surface.

## Recommendation

Send `hwange-plankton-metaweb` to independent verification as the sole Tier 1, high-curation-risk candidate. Stage 2 should first decide whether a regional potential-interaction metaweb with literature/expert/allometric links meets the provenance policy, then reconcile the 108-row file and demonstrate a non-arbitrary ≤25-node aggregation. It should not infer the missing local occurrence table or claim a complete directly observed waterhole web.

Chivero and Kariba remain useful appendix records if freshwater policy changes. The PANSU herbivore data, nutrient-subsidy work, terrestrial inventories and other reservoir studies must not be merged into a replacement web. If Hwange fails verification, reclassify the sweep as not buildable rather than manufacturing a candidate.
