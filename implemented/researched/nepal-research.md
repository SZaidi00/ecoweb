# Region: Nepal — High Himalaya, terrestrial, agroecosystem, freshwater & wetland systems
**Researched:** 2026-12-04 · **Status:** complete (Stage 1 — awaiting independent verification)

**Scope:** Nepal as one country-scale target, including the High Himalayan alpine and aeolian zones, forests and farms, Terai wetlands, rivers, lakes and reservoirs. Country-scale scope is consistent with previous Germany, Ireland, Malaysia, Poland and Thailand sweeps. Transboundary Himalayan studies were included only when a Nepalese study area or network location was explicit. Pollination-only and host–parasite-only networks were excluded from the food-web product surface.

**Previous records:** No Nepal file or candidate was present in `researched/`, `researched/notbuildable/`, `verified/`, `implemented/` or the sweep ledger. No verified or implemented columns were changed.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: estuary 10, marine 8, freshwater 3, grassland 3, terrestrial forest 2, desert 1 and wetland 1. Estuary, marine, freshwater and grassland are saturated. No Nepalese or High Himalayan alpine/aeolian web is live, so that terrestrial route fills both a geographic and biome gap.

**Outcome:** one Tier 1 candidate and no Tier 2 candidate. Swan's (1961) High Himalaya web is mirrored by Mangal as 26 nodes and 30 directed qualitative field-observation links. Its alpine and wind-blown-detritus-based aeolian pathways are unusually well aligned with the atlas's cascade format and need only a one-node aggregation. The main cautions are the original-article paywall, `all_interactions:false`, several unreliable Mangal taxonomy mappings, and the need to preserve the paper's two-elevation-zone scope. Two other candidates are appendix-only and five leads are rejected for missing community matrices or other hard-gate failures.

**Access terminology:** `ASSUMED` means a citable source and concrete node/link or diet-data location were found but the data were not independently reconciled with the primary publication in Stage 1. `INACCESSIBLE` means the required node/edge data were not obtained. Neither label is Stage-2 verification. API records counted during discovery remain `ASSUMED`.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. A numerical score does not override a hard-gate failure.

| Candidate id | Ecosystem | Biome | Raw data / access | Scores | Total | Tier / decisive gate |
|---|---|---|---|---|---:|---|
| `high-himalaya-aeolian-web` | High Himalayas below and around Mount Everest; alpine + aeolian zones | High-mountain terrestrial | 26 nodes / 30 qualitative links; **ASSUMED strong**, complete Mangal 1593 node/link responses | 2, 3, 3, 3, 3 | 14 | **1** |
| `palpa-tomato-arthropod-web` | Sundargaon and Madanpokhara tomato farms, Palpa | Agroecosystem / terrestrial arthropods | 42 and 44 arthropod taxa; connectance 0.127 and 0.095; **ASSUMED limited**, thesis figures/metrics but no reconciled edge list | 2, 2, 3, 2, 1 | 10 | Appendix — thesis-only provenance + matrix reconciliation |
| `jagadishpur-reservoir-fish-web` | Jagadishpur Ramsar reservoir | Freshwater reservoir, partial fish subweb | 5 fish species × 6 stomach-content categories; **ASSUMED**, open Fig. 3 diet percentages, no whole-community matrix | 2, 2, 3, 2, 1 | 10 | Appendix — 11-node partial subweb + freshwater saturation |
| `indrawati-river-fish-web` | Indrawati River fish community | Freshwater river, partial fish subweb | 54 fish from 4 named taxa; isotope and stomach-content study; complete diet matrix **INACCESSIBLE** | 1, 2, 3, 1, 1 | 8 | **Rejected — partial subweb + access + freshwater saturation** |
| `pokhara-lakes-trophic-status` | Phewa, Begnas, Rupa and Kulekhani waters | Freshwater lakes/reservoir | Nutrient, chlorophyll and trophic-state measurements; no feeding matrix | 1, 1, 2, 1, 2 | 7 | **Rejected — trophic status is not a food web** |
| `pyramid-inferior-lake-paleo` | Lake Pyramid Inferior, 5,067 m | High-mountain lake paleoecology | 3,500-year pigment + chironomid carbon-isotope record; no resolved community edges | 1, 2, 3, 1, 2 | 9 | **Rejected — paleo proxy record, not a resolved web** |
| `bheri-babai-macroinvertebrates` | Bheri and Babai river systems | Freshwater rivers | 56 families / 21,866 specimens; occurrence CSV, no feeding links | 1, 2, 3, 1, 1 | 8 | **Rejected — inventory, not a food web** |
| `nepal-carnivore-diet-subwebs` | Chitwan, Annapurna and other Nepalese carnivore studies | Terrestrial predator–prey subwebs | Multiple single-predator diet datasets; no bounded community matrix | 2, 3, 3, 1, 2 | 11 | **Rejected — no resolved whole-community matrix** |

## Sweep log

Searches were run 2026-12-04. Query strings below are recorded verbatim. Negative means no additional resolved Nepalese community matrix surfaced; it does not mean the databases lack Nepalese taxon records.

### Web of Life

- Web query: `site:web-of-life.es Nepal food web` → no result.
- Direct catalog/API: `https://www.web-of-life.es/api/v1/networks.csv` → 330 rows. All fields were searched for `nepal`, `himalaya`, `himalayan`, `kathmandu`, `pokhara`, `phewa`, `rara`, `koshi`, `kosi`, `chitwan`, `bardia`, `annapurna`, `langtang`, `sagarmatha`, `everest`, `karnali`, `indrawati`, `jagadishpur` and `palpa`. No Nepalese food web occurred. Two `rara` substring hits were Brazilian seed-dispersal references to *Ararajuba*, not Lake Rara.

### GloBI

- Queries: `site:globalbioticinteractions.org Nepal food web trophic`; `site:globalbioticinteractions.org "10.1038/scientificamerican1061-68"`; `site:globalbioticinteractions.org "Swan" "Himalayas"`.
- Results were generic interaction-search pages rather than a bounded Nepalese community web. GloBI remains useful for Stage-2 link-level taxon checks, not as a substitute for Swan's matrix or the Mangal mirror.

### Mangal

- Web query: `site:mangal.io Nepal food web network` → no indexed result; the direct API was decisive.
- Direct APIs: `GET https://mangal.io/api/v2/dataset?count=10000` → 175 datasets; `GET https://mangal.io/api/v2/network?count=10000` → 1,487 networks. Records were searched for the same Nepalese place names plus `bheri` and `babai`, and by the bounding box 80–89°E, 26–31°N.
- The only in-scope network was `swan_1961`, dataset 162/network 1593, at 27.886425404328, 87.090682983398. `GET /api/v2/reference/159` supplied Swan's DOI and citation. `GET /api/v2/node?network_id=1593&count=10000` returned 26 nodes; the corresponding interaction request returned 30 directed presence/absence links. All have method `field observation`; types are 13 predation, 12 herbivory, 2 detritivory, 2 scavenging and 1 unspecified. Network metadata say `all_interactions:false`.
- Citation follow-up queries: `Mangal "swan_1961" food web Himalaya`; `Swan 1961 Himalaya food web`; `Lawrence Swan 1961 Himalayas ecology food web`; `"Swan" "1961" "Himalaya" ecology`; `"Swan 1961" "food web"`; `"Himalaya" "Swan" "food web"`; `"Swan_1961" food web`; `"swan_1961" "1593" Mangal`; `"Food web structure in the High Himalayas"`.

### Netzschleuder

- Queries: `site:networks.skewed.de Nepal food web`; `site:networks.skewed.de "swan_1961"`; `site:networks.skewed.de "High Himalayas" food web` → no result.
- The complete catalog page and `GET https://networks.skewed.de/api/nets` (829 entries) were searched for `nepal`, `himalaya`, `swan_1961`, `phewa`, `rara`, `koshi`, `chitwan`, `annapurna`, `langtang`, `sagarmatha`, `everest`, `karnali` and `palpa`; no match. The live Mangal API is therefore the access route for this sweep, not a claimed Netzschleuder mirror.

### Ecopath / EcoBase

- Queries: `Nepal Ecopath food web model diet matrix`; `"Nepal" "diet matrix" Ecopath OR Ecosim`; `"Phewa Lake" food web trophic model`; `"Nepal" "trophic matrix"`; `"Nepal" "predator-prey matrix"`.
- The complete EcoBase catalogue (`http://ecobase.ecopath.org/index.php?action=base`; 368,755 characters) was searched for `nepal`, `himalaya`, `himalayan`, `phewa`, `rara`, `koshi`, `chitwan`, `bardia`, `annapurna`, `langtang`, `sagarmatha`, `everest`, `karnali`, `indrawati`, `jagadishpur`, `palpa`, `kulekhani` and `pokhara`. No Nepalese model was listed. Regional Bay of Bengal and other Asian models were not relabeled as Nepal.

### figshare / Zenodo / Dryad

- Queries: `site:zenodo.org Nepal "food web"`; `site:figshare.com Nepal "food web"`; `site:datadryad.org Nepal "food web"`; `site:zenodo.org "High Himalayas" food web Swan`; `site:figshare.com "High Himalayas" food web`; `site:datadryad.org "High Himalayas" food web`.
- No additional Nepalese whole-web matrix deposit surfaced. Results were unrelated interaction datasets, species diets, reports or non-trophic data.

### Primary literature — broad and High Himalaya

- Broad queries: `Nepal "food web" matrix trophic network`; `Nepal Himalayan "food web" alpine terrestrial`; `Himalaya Nepal "soil food web" nematode`; `"Nepal" "food web structure"`; `"Nepal Himalaya" "food web"`; `"Himalayan" "trophic network" Nepal`; `"Nepal" "trophic interactions" ecosystem`; `"Nepal" glacier foreland food web invertebrate`; `"Shrinking glaciers drive the reorganisation of river food webs" Nepal`; `"Nepal" "river food webs" glacier`; `"Nepal" "food web" isotopes`; `"Nepal" "food-web" arthropod`; `"Nepal" "soil food web"`; `"Nepal" "aboveground food web"`; `"Nepal" "quantitative food web"`; `"Nepal" "trophic food web" community`; `"Nepal" "food web" dataset`; `"Nepal" "food web" supplementary data`.
- Named-place queries: `"Rara Lake" food web trophic`; `"Koshi Tappu" food web`; `"Langtang" "food web"`; `"Annapurna" "food web"`; `"Sagarmatha" "food web"`; `"Chitwan" "food web" trophic`; `"Bardia" "food web" trophic`.
- Swan citation/data queries: `Lawrence W Swan "The ecology of the high Himalayas" Scientific American 205 68 DOI`; `"The Ecology of the High Himalayas" PDF`; `site:scientificamerican.com "The Ecology of the High Himalayas"`; `"The ecology of the high Himalayas" "68" "78"`; `"Swan" "ecology of the high Himalayas" 1961 food web diagram`; `"Lawrence W. Swan" "1961" "Scientific American" 205`; `"Ecology of High Himalayas" "Scientific American" DOI`; `"Rolwaling" "food web" Swan`; `"aeolian" "food web" "Swan" 1961 Himalaya`; `"The Ecology of the High Himalayas" filetype:pdf -site:researchgate.net`; `"scientificamerican1061-68" pdf`; `"24937104" Swan Himalayas food web`; `"wind-blown organic debris" "snow leopard" Swan`; `"Machilanus" "Himalaya" food web`.
- Swan's article and Crossref record confirm the citation and the alpine/aeolian story. The publisher's accessible page provides only the standfirst; no original food-web figure was read. No Nepalese glacier-foreland, soil, snow-leopard or mammal metaweb with a complete local matrix was found.

### Primary literature — Palpa agroecosystem

- Queries: `"Plant protection nepal" "food web" Palpa Sharma`; `"Madanpokhara" "food web"`; `"Sundargaon" "food web"`; `"Sharad Sharma" "food web" tomato Nepal`; `"Sharad Sharma Thesis" Palpa food web`; `"connectance" "Sundargaon"`; `"food web" "Palpa" arthropod farming systems`; `"Arthropod diversity" tomato "Madanpokhara"`; `"Food web and community structure of arthropods in tomato fields of Palpa District, Nepal"`; `"Food web and community structure" "Palpa"`; `"Food web" "Arthropods in Tomato Fields" Nepal`; `"Sharad Sharma" "Claus P. W. Zebitz"`; `"Arthropods in Tomato Fields of Palpa"`; `"Sundargaon" "connectance" food web"`; `"0.127" "0.095" "food web"`; `"4.18" "5.33" "food web" arthropod`; `"Food web and community structure of arthropods" Sharma 2012`; `"Sharad Sharma" "Food web and community structure" year`.
- The thesis title, supervisor, site-level taxon counts, connectance values and a section titled “Food web pattern for mixed farming system” are search-indexed. No peer-reviewed article version or institutional repository record was found, and no complete pairwise matrix was reconciled. It remains appendix-only.

### Primary literature — freshwater and carnivore diet leads

- Freshwater queries: `Nepal lake river stream "food web" trophic`; `"Glacier dynamics influenced carbon flows" food web data`; `"Mercury Concentrations in the Fish Community from Indrawati River" food web diet table`; `"Indrawati River" food web stomach contents`; `"Trophic Status of Lake Phewa and Kulekhani Reservoir, Nepal" authors DOI`; `"Bioaccumulation of mercury in fishes of Jagadishpur Reservoir" DOI`; `"Mercury concentrations in commercial fish species of Lake Phewa" food web diet`; `"Trophic status of Tilitso" authors 1995 Himalayan lake`; `"Trophic Status of Lake Clusters of Pokhara Valley" authors DOI`.
- Carnivore queries: `"Food webs reveal coexistence mechanisms and community organization in carnivores"`; `"Food webs reveal coexistence" Nepal data`; `"Nepal" carnivore food web coexistence matrix`; `"Nepal" multi-species food web diet network`.
- Lu et al. (2023) is a Qinghai–Tibet Plateau study, not a Nepalese local web. Nepalese tiger, snow-leopard, bear and other carnivore papers provide single-consumer diets or coexistence data. The aquatic studies provide trophic state, isotope positions, contaminant transfer, selected stomach contents or occurrence inventories, not 15–25-node community matrices.

**Documents and records actually inspected:** Web of Life networks CSV; complete Mangal dataset/network catalogs; Mangal dataset 162, network 1593, reference 159, all 26 node records and all 30 interaction records; Netzschleuder full catalog/API; complete EcoBase catalog; [Swan article landing page](https://www.scientificamerican.com/article/the-ecology-of-the-high-himalayas/), [DOI/Crossref record](https://doi.org/10.1038/scientificamerican1061-68) and JSTOR pointer 24937104; [Sharad Sharma thesis record](https://www.academia.edu/4275572/Sharad_Sharma_Thesis) and [abstract record](https://www.academia.edu/5591245/Plant_protection_nepal_arthropods_farming_system_nepal_sharad_sharma_palpa_insect_disease_nepal_european_journal_of_agricltural_sciences_bell_press_vol_10_plant_protection_nepal); [Pandey et al. Indrawati article record](https://link.springer.com/article/10.1007/s00128-017-2161-z); [Acharya et al. Jagadishpur open PDF](https://www.nepjol.info/index.php/njes/article/download/34370/27016); [Belle et al. abstract record](https://publications.slu.se/?file=publ/show&id=93867); [Khatri et al. Bheri/Babai open article and CSV description](https://pmc.ncbi.nlm.nih.gov/articles/PMC8843947/); [Phewa/Kulekhani article record](https://www.accscience.com/journal/AJWEP/18/3/10.3233/AJW210028). Discovery-level access is not independent Stage-2 verification.

---

## Tier 1 — build next

### High Himalaya alpine and aeolian web, Nepal — `high-himalaya-aeolian-web`
- **Biome / Region:** High-mountain terrestrial; typical alpine community around 15,000 ft and the higher aeolian community based on wind-blown organic matter · Mount Everest / eastern Nepal Himalaya · **Lat/Lng (approx):** 27.8864, 87.0907 (Mangal point; original study-area footprint and elevation zones must be checked)
- **Source:** Swan, L.W. (1961). The Ecology of the High Himalayas. *Scientific American* 205(4):68–78. DOI [10.1038/scientificamerican1061-68](https://doi.org/10.1038/scientificamerican1061-68). Mangal dataset 162, network 1593, reference 159; JSTOR 24937104. The publisher standfirst explicitly distinguishes the plant-and-animal alpine community around 15,000 ft from the higher community founded on wind-blown organic matter.
- **Data access:** **ASSUMED (strong).** Mangal returned the complete 26-node list and 30 directed presence/absence interactions at discovery level. All are labeled `field observation`. The original article is subscription-walled and its printed food-web diagram was not independently compared with the API. Stage 2 must perform that reconciliation and resolve `all_interactions:false`; no Stage-2 verification is claimed here.
- **Raw size:** 26 nodes / 30 qualitative links · **Aggregation plan:** 26 → 25 by pooling `Pollen` with `Flowering plants` as a sourced plant-resource group, with an explicit aggregation statement. Retain wind-blown organic debris and dead carcasses as distinct detrital resources. Stage 2 may choose another source-faithful single merge but must not delete a node merely to fit the ceiling.
- **Data type:** qualitative presence/absence; predation, herbivory, detritivory and scavenging plus one unspecified link · **Provenance:** empirical published field-observation web mirrored by Mangal
- **Hard gates:** established database with full primary citation pass · concrete node/link access provisional pass · 26 → 25 aggregation pass · trophic layout pass · biome/geography pass (no live alpine/aeolian web)
- **Scores:** data 2 · story 3 · geography 3 · cost 3 · recognition 3 = **14**
- **Tier:** 1 · **Notes:** Exceptional atlas fit. Wind-blown debris, pollen, carcasses and flowering plants support pathways through springtails, anthomyiid flies, mites, centipedes and a salticid spider, while bharal, pika, mice, yak, snow partridge and their predators occupy the alpine portion. Snow leopard, wolf, fox, weasel, lammergeier and yellow-billed chough provide recognizable upper nodes. Removing wind-blown organic debris versus flowering plants should produce distinct, explainable cascades without inventing weights.
- **Stage-2 cautions:** Use Mangal `original_name` values, not its automatic taxonomy blindly. `Pollen` is mapped to *Zaprochilus australis*, `Mice` to *Sphodromerus mus*, `Pseudois nahura` requires spelling reconciliation, and `Machilanus (flea)` requires checking against Swan's original terminology. Confirm API direction (consumer → resource), the single unspecified fungi–pollen link, and whether all 30 links appear in the printed web. Do not imply that every taxon co-occurs at one elevation: preserve Swan's alpine versus aeolian zonation in layout, labels and copy.

## Tier 2 — backlog

None. No other candidate passes all current hard gates.

---

## Appendix — recorded, not planned

### Palpa tomato-arthropod webs, Nepal — `palpa-tomato-arthropod-web`
- **Biome / Region:** Subtropical hill tomato agroecosystems; mixed, integrated and commercial farms · Lowland Sundargaon and Madanpokhara Highland, Palpa District · **Lat/Lng (approx):** 27.81, 83.56 (Madanpokhara only; Sundargaon pin not established)
- **Source:** Sharma, Sharad (date not established from the accessible record). *Food Web and Community Structure of Arthropods in Tomato Fields of Palpa District, Nepal*. Universität Hohenheim, Institute of Phytomedicine thesis; supervisor Claus P.W. Zebitz. [Author-posted thesis record](https://www.academia.edu/4275572/Sharad_Sharma_Thesis).
- **Data access:** **ASSUMED (limited).** Search-indexed thesis text reports 42 and 44 arthropod taxa, connectance 0.127 and 0.095, average links per species 4.18 and 5.33, and food-web-pattern sections. A complete edge list was not parsed and no institutional repository or peer-reviewed version was found.
- **Raw size:** 42 Sundargaon and 44 Madanpokhara arthropod taxa; link totals not established · **Aggregation plan:** potentially 42/44 → ~20 nodes by the thesis's own pest, predator, parasitoid and omnivore groupings, but only after the actual figures/matrices are read. Do not infer edges from abundance tables.
- **Data type:** apparently qualitative community webs plus abundance/diversity data · **Provenance:** thesis field study; peer-reviewed provenance not established
- **Hard gates:** citable thesis located but current peer-reviewed/agency/database provenance gate fails · complete matrix gate unresolved · aggregation plausible · trophic layout likely · unsaturated agroecosystem route pass
- **Scores:** data 2 · story 2 · geography 3 · cost 2 · recognition 1 = **10**
- **Tier:** appendix · **Notes:** Worth revisiting only if an institutional thesis copy with readable web figures or a peer-reviewed matrix publication is found. Mixed-versus-commercial farming could be a useful management story, but connectance metrics alone are not edge data.

### Jagadishpur Reservoir fish subweb, Nepal — `jagadishpur-reservoir-fish-web`
- **Biome / Region:** Eutrophic lowland reservoir / Ramsar wetland · Kapilvastu · **Lat/Lng:** 27.6208, 83.0981 (paper: 27°37.174′N, 83°05.833′E)
- **Source:** Acharya, P., Sharma, C.M., Kang, S., Tripathee, L., Guo, J., Paudyal, R., Zhang, Q., Bhattarai, H. & Sillanpää, M. (2019). Bioaccumulation of mercury in fishes of Jagadishpur Reservoir, Nepal. *Nepal Journal of Environmental Science* 7:17–23. DOI [10.3126/njes.v7i0.34370](https://doi.org/10.3126/njes.v7i0.34370).
- **Data access:** **ASSUMED.** The complete open article was read. Figure 3 shows mean-volume diet percentages for five fish species across worms, detritus, aquatic plants, fish, insects and unidentified items. Figure 2 is an isotope-position plot, not an adjacency matrix; exact diet values are graphical rather than tabulated.
- **Raw size:** 5 fish species + 6 diet categories = at most 11 partial-subweb nodes · **Aggregation plan:** none that meets the 15-node minimum without adding unmeasured community members.
- **Data type:** weighted stomach-content volumes for selected fish plus stable isotopes · **Provenance:** empirical partial fish study
- **Hard gates:** publication pass · selected diet data pass but whole-community matrix fail · 15-node richness fail · trophic layout partial · freshwater saturation fail
- **Scores:** data 2 · story 2 · geography 3 · cost 2 · recognition 1 = **10**
- **Tier:** appendix · **Notes:** Do not expand this contaminant-transfer study into a reservoir-wide web from memory. The paper itself notes missing representatives of the food chain and a lack of prey-baseline isotope data.

## Rejected in sweep

### Indrawati River fish community — `indrawati-river-fish-web`
Pandey, A., Sharma, C.M., Kang, S., Zhang, Q., Tripathee, L., Guo, J., Li, X., Sun, S., Paudyal, R., Acharya, P. & Sillanpää, M. (2017). Mercury Concentrations in the Fish Community from Indrawati River, Nepal. *Bulletin of Environmental Contamination and Toxicology* 99:500–505. DOI [10.1007/s00128-017-2161-z](https://doi.org/10.1007/s00128-017-2161-z). The abstract reports 54 fish representing *Schizothorax richardsonii* and three *Barilius* species, with stable isotopes and stomach contents used for mercury transfer. This is a small fish/contaminant subweb, not a resolved river community matrix; the full article and any detailed diet table were inaccessible. Freshwater saturation is an additional gate.

### Pokhara Valley lakes and Kulekhani trophic-status studies — `pokhara-lakes-trophic-status`
Gurung et al. (2021), “Trophic Status of Lake Phewa and Kulekhani Reservoir, Nepal,” *Asian Journal of Water, Environment and Pollution* 18(3):49–57, DOI [10.3233/AJW210028](https://doi.org/10.3233/AJW210028), and Shrestha & Malla (2022), “Carlson's Trophic State Index for the Assessment of Trophic state of Phewa, Begnas and Rupa Lakes in Kaski district, Nepal,” DOI [10.3126/jes.v8i1.53651](https://doi.org/10.3126/jes.v8i1.53651), measure nutrients, chlorophyll, Secchi depth and trophic state. “Trophic” here means eutrophication status, not consumer–prey links. Related Tilitso, Rara and Pokhara limnological papers likewise did not supply a resolved community matrix. No Ecopath model was found in EcoBase.

### Lake Pyramid Inferior paleo-carbon record — `pyramid-inferior-lake-paleo`
Belle, S., Musazzi, S. & Lami, A. (2018). Glacier dynamics influenced carbon flows through lake food webs: evidence from a chironomid δ13C-based reconstruction in the Nepalese Himalayas. *Hydrobiologia* 809:285–295. DOI [10.1007/s10750-017-3477-8](https://doi.org/10.1007/s10750-017-3477-8). The 3,500-year record uses sediment pigments and chironomid carbon isotopes to infer reliance on aquatic primary production. It is a valuable climate story but has no resolved node/edge community web and cannot support curation.

### Bheri and Babai macroinvertebrate inventory — `bheri-babai-macroinvertebrates`
Khatri, K., Gurung, S., Jha, B.R. & Khadka, U.R. (2022). Benthic macroinvertebrates assemblages of glacial-fed (Bheri) and rain-fed (Babai) rivers in western Nepal in the wake of proposed inter-basin water transfer. *Biodiversity Data Journal* 10:e79275. DOI [10.3897/BDJ.10.e79275](https://doi.org/10.3897/BDJ.10.e79275). The open supplement contains seasonal family occurrences and catches: 56 families and 21,866 specimens. It contains no consumer–resource pairs. Converting family co-occurrence or general feeding guilds into edges would fabricate a web; freshwater saturation also applies.

### Nepalese carnivore diet and coexistence subwebs — `nepal-carnivore-diet-subwebs`
Examples include Bhandari, S., Chalise, M.K. & Pokharel, C.P. (2017), “Diet of Bengal Tigers (*Panthera tigris tigris*) in Chitwan National Park, Nepal,” DOI [10.1515/eje-2017-0008](https://doi.org/10.1515/eje-2017-0008), and the open Asiatic black-bear diet study DOI [10.1002/ece3.4926](https://doi.org/10.1002/ece3.4926). These and snow-leopard, wolf and leopard papers measure individual predator diets, overlap or spatiotemporal coexistence. They do not constitute one bounded, source-resolved 15–25-node community matrix. Combining separate studies into a charismatic mammal web would be a new composite requiring a separately scoped research decision, not an empirical web discovered by this sweep. Lu et al. (2023), DOI [10.1016/j.cub.2022.12.049](https://doi.org/10.1016/j.cub.2022.12.049), is outside Nepal in the Qinghai–Tibet Plateau and was not promoted on Himalayan similarity.

## Recommendation

Advance only `high-himalaya-aeolian-web` to independent Stage-2 verification. Verification should open Swan's original article, reconcile every Mangal node and link against the printed web, resolve the taxonomy and completeness flags, confirm the geographic/elevation scope, and approve a source-faithful 26 → 25 aggregation. Keep the Palpa thesis and Jagadishpur fish subweb as records only. Do not assemble substitutes from lake inventories, isotope plots or separate charismatic-carnivore diets.
