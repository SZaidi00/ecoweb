# Region: Tanzania — terrestrial, freshwater, wetland and Tanzanian coastal waters
**Researched:** 2026-12-05 · **Status:** complete (Stage 1 — NOT BUILDABLE under current gates; parked)

**Scope:** Tanzania as one country-scale target, including Zanzibar and locally bounded Tanzanian coastal waters, mangrove/estuarine systems, inland rivers and lakes, Eastern Arc and other forests, miombo, savannas, soils and Mount Kilimanjaro. Country-scale scope follows the existing Kenya, Nepal, Poland, Romania and Thailand sweeps. Transboundary models retain their source-defined extent. Pollination-only and host–parasitoid-only networks are outside the current product surface.

**Previous records:** Serengeti is already implemented at `data/webs/grassland/serengeti.json`; it was not re-candidated. The earlier Africa sweep owns `lake-victoria`, `lake-tanganyika` and `lake-malawi`, and those rows/files were not edited. The Tanzania-specific Mwanza Gulf models are a distinct spatial/temporal dataset and are recorded here without changing the broader Lake Victoria row. Tanzanian subsets of `global-reef-fish-webs` and the regional `caffee-wio-reef` model were not repackaged as new empirical local webs. No Tanzania file was present in `researched/`, `researched/notbuildable/`, `verified/` or `implemented/`.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: estuary 10, marine 8, freshwater 3 and grassland 3 (all saturated), terrestrial-forest 2, wetland 1 and desert 1. Serengeti is the only Tanzanian pin. Conventional marine, estuarine, freshwater and savanna candidates are therefore appendix-only regardless of numerical score. A source-honest forest, forest-soil or non-estuarine wetland web would remain eligible.

**Outcome:** NOT BUILDABLE — no Tier 1 or Tier 2 candidate. Three appendix candidates have real weighted models: Chwaka Bay (23 source groups; estuary saturation), the Zanzibar archipelago (34 groups and an open diet workbook; marine saturation), and Mwanza Gulf (three historical Ecopath snapshots; matrix access, unresolved richness and freshwater saturation). Seven other leads were rejected because they are coarse process models, partial diet/isotope subwebs, demographic predator–prey studies or negative sweeps without a resolved community matrix. No links were reconstructed from isotope spacing, species inventories, food-web narratives or general ecological knowledge.

**Access terminology:** `ASSUMED` means a citable source and concrete matrix location were found, but the matrix was not independently reconciled and verified for curation in Stage 1. `INACCESSIBLE` means the required numerical node/edge data were not obtained. Discovery-level inspection of an open workbook does not change the Stage-1 label. No candidate is marked VERIFIED.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. “Matrix” means the node/link, flow or diet data needed for curation, not an isotope biplot, trophic-level estimate, abundance table or narrative figure alone. A numerical score never overrides a hard-gate failure.

| Candidate id | Ecosystem | Biome | Raw size | Data access | Scores | Total | Tier / decisive gate |
|---|---|---|---:|---|---|---:|---|
| `chwaka-bay` | Chwaka Bay mangrove–seagrass bay, Unguja, Zanzibar | Estuarine coastal bay | 23 functional groups | ASSUMED; peer-reviewed model and thesis Tables 4.2–4.3 identified, matrix not obtained | 3, 3, 3, 3, 2 | 14 | Appendix — estuary saturation |
| `zanzibar-archipelago` | Unguja, Pemba and the source-defined Zanzibar fishing area | Tropical marine | 34 groups; 34 prey rows × 31 consumer columns | ASSUMED strong; open supplementary XLSX downloaded and read | 3, 3, 3, 2, 3 | 14 | Appendix — marine saturation |
| `mwanza-gulf-lake-victoria` | Mwanza Gulf, Lake Victoria, 1977/1987/2005 | Freshwater lake | Three Ecopath snapshots; exact group count not safely established | INACCESSIBLE numerical diet matrix; supplements A–C inspected by metadata | 2, 3, 3, 1, 3 | 12 | Appendix — matrix access + unresolved richness + freshwater saturation |
| `wami-estuary-uee` | Wami Estuary, Saadani | Estuarine process model | 7 model constituents | Open thesis inspected; transfer-rate model, not a community diet matrix | — | — | **Rejected — richness + nonlocal process parameters + estuary saturation** |
| `pangani-wami-fish-isotopes` | Pangani and Wami estuarine fishes | Estuarine partial subwebs | Selected predatory and prey fishes only | Open papers inspected; no whole-community matrix | — | — | **Rejected — partial fish subwebs + no complete matrix + estuary saturation** |
| `coastal-tanzania-seagrass-isotopes` | Coastal Tanzanian seagrass and adjacent habitats | Coastal marine | Selected fishes/invertebrates and basal sources | Dissertation/articles located; isotope/mixing-model data, not a resolved edge matrix | — | — | **Rejected — no pairwise matrix + marine saturation** |
| `tarangire-mammal-predator-prey` | Tarangire Ecosystem large mammals | Savanna grassland | Lion, wildebeest, zebra and giraffe focal nodes | Open paper inspected; densities and calf survival, no complete feeding matrix | — | — | **Rejected — partial demographic subweb + grassland saturation** |
| `serengeti-termitaria-isotopes` | Serengeti termite-mound invertebrates | Savanna soil/invertebrate subweb | Multiple inquiline taxa; no resolved edge list | Isotope study located; no consumer–resource matrix | — | — | **Rejected — no pairwise matrix + existing Serengeti + grassland saturation** |
| `tanzania-other-terrestrial-webs` | Eastern Arc, Kilimanjaro, miombo, Ngorongoro, Ruaha, Selous/Nyerere, forests and soils | Terrestrial/forest/grassland | No resolved local web found | No published local 15–25-node consumer–resource matrix identified | — | — | **Rejected — no resolved community matrix** |
| `tanzania-other-inland-waters` | Rukwa, Manyara, Eyasi, Natron, Malagarasi, Rufiji and other inland waters | Freshwater/wetland | No resolved local web found | No published local whole-community matrix identified | — | — | **Rejected — no resolved matrix; freshwater saturation where applicable** |

## Sweep log

Searches were run 2026-12-05. Query strings below are verbatim; closely related follow-ups are grouped on the same line. Negative means no additional resolved Tanzanian community matrix surfaced, not that a database lacks Tanzanian taxon records. Direct APIs and document probes are logged separately from web queries.

### Web of Life

- Web query: `site:web-of-life.es Tanzania "food web" Serengeti` → no result.
- Direct catalogue: `GET https://www.web-of-life.es/api/v1/networks.csv` → 330 network rows. All fields were searched for `tanzania`, `zanzibar`, `serengeti`, `chwaka`, `mafia`, `rufiji`, `pangani`, `kilimanjaro`, `udzungwa`, `uluguru`, `ngorongoro`, `tarangire`, `manyara`, `ruaha`, `selous`, `nyerere`, `tanganyika`, `victoria`, `nyasa`, `rukwa`, `eyasi` and `natron`; no matching record was returned.

### GloBI

- Web query: `site:globalbioticinteractions.org Tanzania "food web" trophic network` → no result.
- API query follow-up: `GloBI API sourceDOI accordingTo interaction query DOI parameter` → API documentation/discussion only.
- Direct `accordingTo=doi:<DOI>` interaction probes for `10.1016/j.jmarsys.2018.01.002`, `10.1016/j.rsma.2024.103802` and `10.1890/11-0941.1` each returned zero records. Probes using `sourceDOI`/`sourceDoi` returned the same generic 1,024-record response for every DOI, demonstrating that those filters were not applied; no source-specific inference was made from them.
- GloBI remains useful for Stage-2 taxon-level checks, not as a substitute for a bounded Tanzanian matrix.

### Mangal

- Web query: `site:mangal.io Tanzania food web ecological network` → no result. Follow-up `Tanzania "food web" "Mangal" network Serengeti Zanzibar` produced unrelated mangrove text and no network.
- Direct APIs: `GET https://mangal.io/api/v2/dataset?count=10000` → 175 datasets; `GET https://mangal.io/api/v2/network?count=10000` → 1,487 networks. The same Tanzanian place terms used for Web of Life were searched.
- The only matches were three existing `fryer_1959` Lake Nyasa/Malawi networks in Malawi (1465–1467), all `all_interactions:false`. No Tanzanian network was found. These were not duplicated or relabelled as Tanzanian.

### Netzschleuder

- Web query: `site:networks.skewed.de Tanzania food web Serengeti` → no result.
- Direct catalogue API: `GET https://networks.skewed.de/api/nets` → 829 network names. The only Tanzania match was `kenya_tanzania_bombings`, a non-ecological network. No Chwaka, Zanzibar or other Tanzanian biological web was present. The already-implemented Serengeti was not promoted from an old mirror claim.

### Ecopath / EcoBase and broad discovery

- Initial queries: `Tanzania Ecopath model diet matrix trophic groups marine estuary lake`; `Tanzania "food web" matrix trophic network dataset published`; `Tanzania "food web" "adjacency matrix" savanna forest lake estuary`; `site:ecobase.ecopath.org Tanzania Ecopath Zanzibar Rufiji Mafia`.
- Coastal model queries: `Tanzania marine "trophic model" Ecopath Zanzibar Mafia Rufiji`; `"Tanzania" "Ecopath" "functional groups"`; `"Zanzibar" "food web" trophic model matrix`; `"Mafia Island" "food web" trophic matrix`; `"Rufiji" "food web" trophic network matrix`.
- Final exclusion queries: `Tanzania "food web model" -Serengeti -Chwaka -Zanzibar -Mwanza -Wami`; `Tanzania "trophic model" -Serengeti -Chwaka -Zanzibar -Mwanza -Wami -Victoria -Tanganyika`; `Tanzania "food-web" "network" savanna forest river lake -Serengeti -Chwaka -Zanzibar -Mwanza`.
- The complete [EcoBase catalogue](https://ecobase.ecopath.org/index.php?action=base) was downloaded and searched for all scope terms. Tanzania-local entries were Downing models 544, 545 and 546 for Mwanza Gulf in 1977, 1987 and 2005. Their registry pages report zero entered Ecopath groups/fleets, so no raw count was inferred from EcoBase. Existing Lake Victoria, Lake Tanganyika and Lake Malawi entries were cross-referenced, not duplicated.
- Crossref API title searches reconciled the Chwaka, Zanzibar and Mwanza citations and DOIs.

### Chwaka Bay

- Discovery queries: `"Chwaka Bay" Ecopath diet matrix functional groups Rehren 2018`; `"Modelling the Multispecies Fishery of Chwaka Bay" authors DOI`; `"Chwaka Bay" "diet composition" Ecopath Table`; `"Holistic assessment" "Chwaka" filetype:pdf`.
- Matrix follow-ups: `"Chwaka Bay" "23 functional groups" diet matrix`; `"Chwaka Bay" "Diet composition" Rehren Table 2018`; `"Modelling the Multispecies Fishery" Rehren "diet matrix"`; `"Chwaka Bay" "Diet matrix of the Chwaka Bay food-web model"`; `"Diet matrix" "Chwaka" "Part 2"`; `"Chwaka Bay" "Table 3.2" diet matrix Rehren`; `"Rehren" "Chwaka" "23" "Table" "diet" matrix thesis`; `"Chwaka Bay" "Table 4.2" "Diet matrix"`; `"Chwaka Bay food-web model" "Part 1" "Part 2"`; `"Chwaka Bay" Ecopath "seabirds" "23" groups`.
- The peer-reviewed model has 23 functional groups and nine discrete Lindeman trophic levels. Search-indexed thesis contents identify Table 4.2 (input parameters) and Table 4.3 (diet matrix, two parts; Part 1 on p. 98). ResearchGate's thesis PDF returned HTTP 403, and Bremen's repository presented an Anubis browser challenge. Matrix values were not transcribed.

### Zanzibar archipelago

- Queries: `"Exploring the ecosystem structure of Zanzibar archipelago" functional groups diet matrix authors DOI`; `"Zanzibar archipelago" Ecopath "diet composition" 2024`; `"Zanzibar" "34 functional groups" diet composition matrix xlsx`; `"Zanzibar model" "S1 Table" "Diet composition matrix"`.
- The open article text establishes 34 functional groups and ten fishing gears. Direct supplement probes found `https://ars.els-cdn.com/content/image/1-s2.0-S2352485524004353-mmc1.xlsx` live (16,443 bytes); DOCX/PDF/ZIP variants returned 404.
- The XLSX was downloaded and read at discovery level. Its title is “Diet composition matrix for all functional groups for Zanzibar model”; it has 34 named prey/resource rows, 31 numbered consumer columns and a printed sum row. Column sums are approximately 1. No independent model reconciliation was performed.

### Mwanza Gulf and Lake Victoria

- Discovery queries: `"Collapse and reorganization of a food web of Mwanza Gulf" diet matrix functional groups supplementary`; `"Mwanza Gulf" "diet composition" Ecopath Table 1977 1987 2005`; `"Collapse and reorganization" Downing Mwanza PDF`; `"Seeing the water for the fish" Downing 2012 PDF`; `site:edepot.wur.nl Downing "Mwanza Gulf" food web`.
- Count/table follow-ups: `"Mwanza" "Downing" "trophic groups" 1977 1987 2005 12`; `"Mwanza Gulf" Ecopath "groups" "detritus" Downing 2012`; `"Mwanza Gulf" "Table 1" "Trophic group" "diet" Downing`; `"Mwanza Gulf" "Ecopath" "14" groups Downing`; `"Mwanza Gulf" "Ecopath" "15" groups Downing`; `"Mwanza Gulf" "Ecopath" "12" groups Downing`; `"Downing_1977_LakeVictoria" groups`; `"12 trophic groups coexisted" Mwanza`; `"Mwanza Gulf" "Piscivores" "Detritivores" "Phytoplankton" "Table 2"`; `"Downing et al. 2012" "12 trophic groups"`; `"Mwanza Gulf" "1977" "trophic groups" "zooplankton" "detritus"`.
- The article and three EcoBase identities are confirmed. Wiley PDF routes returned HTTP 403. The public figshare collection API (`GET https://api.figshare.com/v2/collections/3295286/articles`) lists Appendix A (parameter definitions), Appendix B (parameter sources) and Appendix C (dynamic equations/biomass/growth rates), not a diet matrix. Main-article search indexing identifies diet ranges and group diets, but a complete numerical matrix was not obtained.
- The phrase “at least 12 trophic groups” in related cichlid papers refers to historical haplochromine cichlid diversity, not a verified Ecopath model size; it was not used as the candidate's raw count.
- Recent-paper queries: `"food web changes in Mwanza Gulf" Ecosystems 2024`; the open [King et al. article](https://doi.org/10.1007/s10021-024-00908-x) and its Zenodo pointer `10.5281/zenodo.10870087` were checked. It is a sediment-core pigment/cladoceran/biogeochemical reconstruction, not another resolved consumer–resource matrix. Direct Zenodo page extraction returned HTTP 403; no unseen files were characterized.

### Wami, Pangani, Rufiji and other estuaries

- Broad queries: `Tanzania mangrove estuary "food web" trophic network matrix Rufiji Pangani Wami`; `Tanzania seagrass "food web" stable isotope diet matrix Chwaka Zanzibar`; `Tanzania freshwater "food web" trophic network Pangani Rufiji Wami Malagarasi`.
- Wami queries: `"Wami Estuary" "UEE model" food web Wolanski functional groups`; `"The trophic food web of the Wami Estuary" model paper`; `"Wami estuary" "food web" trophic model Tanzania`; `"Wami Estuary" UEE "fish" "shrimp" "detritus" zooplankton food web`.
- Kiwango's open thesis PDF was downloaded from the NM-AIST institutional bitstream and read. Figure 20 and Table 8 define nutrients, phytoplankton, zooplankton, shrimp/benthic animals, zooplanktivorous fish, detritus and carnivorous fish. The text explicitly says local biomass-transfer, predator-saturation and switch-off values are unavailable and adopts Chilika Lagoon parameters. This is a seven-constituent ecohydrological process model, not a 15-node empirical community web.
- The open Wami/Pangani fish study reports four predatory fishes plus the phytodetritivore *Valamugil buchanani*, stomach contents, isotopes and niche metrics. The earlier Pangani paper studies two juvenile predators. Neither supplies a whole-estuary matrix.
- Rufiji searches found zooplankton, mangrove-carbon, prawn, sediment and fisheries studies, not a resolved delta-wide food-web matrix.

### Other inland waters and Mara false positive

- Queries: `Tanzania lake "food web" Ecopath "Lake Manyara" OR "Lake Rukwa" OR "Lake Eyasi" OR "Lake Natron"`; `Tanzania Lake Rukwa Lake Manyara "trophic model" food web matrix`.
- Mara queries: `"Trophic structure of an African savanna river and organic matter"`; `"10.1111/fwb.13163" food web data matrix`; `"Mara River" "food web" trophic structure quantitative matrix`; `"Mara River" "food web" supplementary data diet isotope`.
- The Mara source is explicitly a Kenyan stable-isotope/community study, not a Tanzanian local matrix. Rukwa/Manyara searches found phytoplankton, limnology and fisheries material only. No additional resolved Tanzanian inland-water web was found.

### figshare / Zenodo / Dryad

- Broad queries: `site:figshare.com OR site:zenodo.org OR site:datadryad.org Tanzania "food web" trophic`; `site:figshare.com Tanzania Ecopath Chwaka Zanzibar Mwanza "food web"`; `site:zenodo.org Tanzania Ecopath Chwaka Zanzibar Mwanza "food web"`; `site:datadryad.org Tanzania "food web" Serengeti Kilimanjaro Chwaka`.
- Follow-ups: `Tanzania "food web" "Dryad" dataset Serengeti termitaria`; `Tanzania "food web" "Zenodo" dataset Serengeti Zanzibar`; `Tanzania "food web" "figshare" Serengeti Zanzibar Chwaka`.
- The useful unique deposits were Mwanza's Wiley figshare appendices, Zanzibar's publisher supplement and the Mwanza paleo-data pointer, all described above. Other results were the already-implemented Serengeti figure, non-trophic networks, occurrence data or unrelated systems. No additional Tanzanian whole-web matrix deposit surfaced.

### Coastal fish habitat and isotope studies

- Queries: `"Fisheries Food Webs" "Coastal Tanzania" trophic structure author`; `Tanzania coastal "food webs" "energetic pathways"`.
- Hernandez's LSU dissertation page was read. Chapters address habitat use, trophic structure, mercury and mangrove carbon subsidies with stable isotopes and mixing models. No resolved community adjacency/diet matrix is identified on the repository page. These are partial fish/habitat pathways, not an alternative to the Chwaka or Zanzibar Ecopath matrices.

### Terrestrial, savanna, forest and soil literature

- Broad queries: `Tanzania terrestrial "food web" trophic network matrix forest savanna Ngorongoro Tarangire Ruaha Selous`; `Tanzania "food web" "interaction matrix" arthropod soil forest`; `Tanzania "trophic network" forest Udzungwa Uluguru Kilimanjaro food web dataset`; `Tanzania "quantitative food web" terrestrial arthropods savanna forest`; `Tanzania Eastern Arc "food web" matrix trophic interactions forest`; `Tanzania miombo "food web" trophic network matrix Issa Ugalla`; `Tanzania Mount Kilimanjaro "food web" network trophic interactions dataset`; `Tanzania "predator-prey" "food web" network large mammal matrix`.
- Soil/termite queries: `Tanzania Kilimanjaro "soil food web" trophic matrix energy flux`; `Tanzania "soil food web" Serengeti energy flux trophic groups`; `"Serengeti" "soil food web" matrix trophic interactions`; `Tanzania termitaria "food web" trophic interactions matrix species`; `"Trophic interactions among invertebrates in termitaria" Serengeti full text`.
- Named savanna queries: `"Ngorongoro" "food web" trophic network published`; `"Tarangire" "food web" trophic interactions network`.
- Searches found the existing Serengeti webs, isotope-based termitaria research, single-predator or plant–herbivore diets, cavity-nesting Hymenoptera antagonist networks, plant–pollinator networks, species inventories and habitat/occupancy studies. None supplied an additional source-resolved whole-community matrix. The open Tarangire paper was inspected: it models giraffe calf/neonate survival against lion and migratory-prey densities, not a complete feeding web.

**Documents and records actually inspected:** Web of Life networks CSV; complete Mangal dataset/network APIs; Netzschleuder catalogue API; complete EcoBase catalogue and models 544–546; Crossref records for the three principal models; [Yahya et al. article](https://www.sciencedirect.com/science/article/pii/S2352485524004353) and its open supplementary XLSX; [Downing et al. article record](https://esajournals.onlinelibrary.wiley.com/doi/10.1890/11-0941.1), EcoBase entries and figshare API appendices; [Kiwango et al. article record](https://www.sciencedirect.com/science/article/abs/pii/S1642359317300447) and open NM-AIST thesis PDF; [Mwijage et al. open Wami/Pangani study](https://www.pagepressjournals.org/index.php/aiol/article/view/aiol.2021.9987); [Lee et al. open Tarangire study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5167056/); [Hernandez's LSU dissertation record](https://repository.lsu.edu/gradschool_dissertations/5591/); and [King et al.'s open Mwanza paleo study](https://link.springer.com/article/10.1007/s10021-024-00908-x). Discovery-level inspection is not Stage-2 verification.

---

## Tier 1 — build next

None under the current gates.

## Tier 2 — backlog

None under the current gates.

## Appendix — recorded, not planned under current gates

### Chwaka Bay, Zanzibar — `chwaka-bay`
- **Biome / Region:** Tropical mangrove–seagrass coastal bay, provisionally estuarine · Unguja Island, Zanzibar · **Lat/Lng (approx):** −6.17, 39.43
- **Source:** Rehren, J., Wolff, M. & Jiddawi, N. (2018). Holistic assessment of Chwaka Bay's multi-gear fishery – Using a trophic modeling approach. *Journal of Marine Systems* 180:265–278. [DOI 10.1016/j.jmarsys.2018.01.002](https://doi.org/10.1016/j.jmarsys.2018.01.002). Matrix backup: Rehren, J. (2017). *Modelling the Multispecies Fishery of Chwaka Bay, Zanzibar — Basis for Exploration of Use and Conservation Scenarios*. PhD dissertation, University of Bremen; Tables 4.2–4.3.
- **Data access:** **ASSUMED, not verified.** The article/model and 23-group count are established. Search-indexed thesis contents identify Table 4.2 as input parameters and Table 4.3 as the two-part diet matrix. Direct ResearchGate PDF access returned 403 and Bremen's current repository route is browser-challenged. No cells were transcribed.
- **Raw size:** 23 functional groups / links not extracted · **Aggregation plan:** use all 23 source groups 1:1 if the matrix is obtained; do not split pooled fish or invertebrate guilds.
- **Data type:** weighted Ecopath diet fractions · **Provenance:** empirical/model synthesis using local fisheries, stomach-content, stable-isotope and literature inputs; exact per-cell provenance requires the thesis.
- **Hard gates:** peer-reviewed publication pass · concrete matrix location provisional pass · raw 23-node size pass · nine trophic levels pass · **estuary-saturation fail (10 live)**; if Stage 2 instead classifies it as marine, that biome is also saturated.
- **Scores:** data 3 · story 3 · geography 3 · cost 3 · recognition 2 = **14**
- **Tier:** appendix · **Notes:** Lowest-curation-cost Tanzanian lead and a first-priority revisit if an estuary slot opens. Mangroves, seagrass and macroalgae support invertebrates and a multi-gear fishery, giving habitat-removal and gear-cascade stories. Do not merge this bay model with the archipelago model or reconstruct its diet matrix from Lugendo et al.'s separate juvenile-fish habitat study.

### Zanzibar archipelago marine ecosystem — `zanzibar-archipelago`
- **Biome / Region:** Tropical archipelago, shelf and fishing area including Unguja and Pemba · Zanzibar, Tanzania · **Lat/Lng (approx):** −6.0, 39.4
- **Source:** Yahya, B.M., Couce, L., Yahya, S.A.S. & Castro, J.J. (2024). Exploring the ecosystem structure of Zanzibar archipelago, trophic flows and fisheries interaction by using a mass balance modelling approach. *Regional Studies in Marine Science* 78:103802. [DOI 10.1016/j.rsma.2024.103802](https://doi.org/10.1016/j.rsma.2024.103802). [Open supplementary diet workbook](https://ars.els-cdn.com/content/image/1-s2.0-S2352485524004353-mmc1.xlsx).
- **Data access:** **ASSUMED (strong), not Stage-2 verified.** The XLSX was downloaded and read. It contains 34 named prey/resource rows from toothed whales through detritus, 31 numbered predator columns and a sum row; sums are approximately 1. It was not reconciled against the balanced model, group table or sources.
- **Raw size:** 34 functional groups; 34 prey rows × 31 consumer columns / links not counted · **Aggregation plan:** → ~23–25 nodes using source-defined fish and invertebrate guild merges while retaining turtles, sharks/rays, tunas, cetaceans, cephalopods and key basal groups where possible. Exact merges require independent review.
- **Data type:** weighted Ecopath diet fractions · **Provenance:** empirical/model synthesis from published reports and local fisheries information; paper pedigree index 0.532.
- **Hard gates:** peer-reviewed publication and open matrix pass provisionally · 34→25 aggregation plausible · trophic structure pass · **marine-saturation fail (8 live)**
- **Scores:** data 3 · story 3 · geography 3 · cost 2 · recognition 3 = **14**
- **Tier:** appendix · **Notes:** Strong open-data revisit for a marine slot. Pelagic cephalopods, sharks/rays, turtles, tuna and toothed whales are model-identified keystones, while ten fishing gears create clear intervention narratives. Preserve the full archipelago/source-defined fishing scope; do not crop the matrix into an Unguja-only or Chwaka-only web. Non-consumer rows and detritus require the same schema review as other Ecopath models.

### Mwanza Gulf historical food webs, Lake Victoria — `mwanza-gulf-lake-victoria`
- **Biome / Region:** Freshwater gulf of a large tropical lake · Mwanza, Tanzania · **Lat/Lng (approx):** −2.60, 32.90
- **Source:** Downing, A.S., van Nes, E.H., Janse, J.H., Witte, F., Cornelissen, I.J.M., Scheffer, M. & Mooij, W.M. (2012). Collapse and reorganization of a food web of Mwanza Gulf, Lake Victoria. *Ecological Applications* 22(1):229–239. [DOI 10.1890/11-0941.1](https://doi.org/10.1890/11-0941.1). EcoBase models 544/545/546 represent 1977, 1987 and 2005. Supplements: figshare collection [3295286](https://wiley.figshare.com/collections/_/3295286).
- **Data access:** **INACCESSIBLE as a complete numerical diet matrix.** Wiley full-text/PDF routes were blocked. Figshare appendices A–C contain parameter definitions, parameter sources and dynamic equations/biomass/growth rates, not the diet matrix. Search indexing identifies main-article diet/group tables, but they were not obtained.
- **Raw size:** three yearly Ecopath snapshots; exact group count not established from an obtained source · **Aggregation plan:** unresolved until the original group/diet tables are retrieved. Do not use the separate “12 haplochromine trophic groups” statement as the model size or split pooled groups to reach 15.
- **Data type:** weighted Ecopath mass balances plus a connecting dynamic model · **Provenance:** empirical/model synthesis from Mwanza fish, fishery and production literature.
- **Hard gates:** peer-reviewed publication pass · **matrix obtainability fail** · **15-node richness unresolved** · trophic structure pass in principle · **freshwater-saturation fail (3 live)**
- **Scores:** data 2 · story 3 · geography 3 · cost 1 · recognition 3 = **12**
- **Tier:** appendix · **Notes:** Exceptional Nile perch/haplochromine collapse-and-reorganization story across three snapshots, but the matrix and richness gates cannot be waived. This record complements rather than overwrites the existing broader `lake-victoria` row. King et al. (2024), DOI [10.1007/s10021-024-00908-x](https://doi.org/10.1007/s10021-024-00908-x), adds sediment pigments and cladoceran remains, not the missing consumer–prey matrix.

---

## Rejected in sweep

### Wami Estuary UEE process model — `wami-estuary-uee`
Kiwango, H., Njau, K.N. & Wolanski, E. (2018). The application of nutrient budget models to determine the ecosystem health of the Wami Estuary, Tanzania. *Ecohydrology & Hydrobiology* 18:107–119. [DOI 10.1016/j.ecohyd.2017.10.002](https://doi.org/10.1016/j.ecohyd.2017.10.002). The open thesis and article describe nutrients, phytoplankton, zooplankton, shrimp, zooplanktivorous fish, detritus and carnivorous fish—seven constituents. The thesis explicitly adopts Chilika Lagoon transfer/predator parameters because local values are unavailable. This coarse nutrient/flow model fails richness and is not an empirical local diet matrix; estuary saturation independently applies. Hippo/mangrove scenarios are process inputs, not additional resolved trophic nodes.

### Pangani and Wami selected-fish diet/isotope studies — `pangani-wami-fish-isotopes`
Mwijage, A.P. et al. (2021). Diet and isotopic metrics of predatory and prey fish in two estuaries with different degrees of anthropogenic disturbances: the case study of Wami and Pangani rivers in Tanzania. *Advances in Oceanography and Limnology* 12(2). [DOI 10.4081/aiol.2021.9987](https://doi.org/10.4081/aiol.2021.9987); and Mwijage, A.P., Shilla, D.A. & Machiwa, J.F. (2018), *Journal of Biological Research–Thessaloniki* 25:13, [DOI 10.1186/s40709-018-0084-4](https://doi.org/10.1186/s40709-018-0084-4). These are valuable selected-fish stomach/isotope studies, not whole-community matrices. Isotope niches and diet categories for four predators plus one prey fish (or two juvenile predators) cannot be expanded into a complete estuarine web. Estuary saturation also applies.

### Coastal Tanzanian seagrass/fisheries isotope pathways — `coastal-tanzania-seagrass-isotopes`
Hernandez, M.F. (2021). *Fisheries Food Webs: Quantifying Habitat-use, Trophic Structure, and Energetic Pathways in Coastal Tanzania*. LSU PhD dissertation. [DOI 10.31390/gradschool_dissertations.5591](https://doi.org/10.31390/gradschool_dissertations.5591). The dissertation and related papers quantify habitat use, seagrass energetic pathways, mercury and mangrove subsidies using stable isotopes/mixing models. They do not provide a resolved community edge matrix. Matich et al. (2017), *Journal of Fish Biology* 91:490–509, similarly infers trophic redundancy among nearshore seagrass fishes from isotopes. No pairwise feeding links were inferred; marine is saturated.

### Tarangire large-mammal predator–prey demography — `tarangire-mammal-predator-prey`
Lee, D.E., Kissui, B.M., Kiwango, Y.A. & Bond, M.L. (2016). Migratory herds of wildebeests and zebras indirectly affect calf survival of giraffes. *Ecology and Evolution* 6(23):8402–8411. [DOI 10.1002/ece3.2561](https://doi.org/10.1002/ece3.2561). The open paper is a strong apparent-mutualism story involving lions, wildebeest, zebra and giraffe, but its data are transect densities, predator/prey ratios and giraffe survival. It does not publish a complete large-mammal diet matrix, basal producers or other community pathways. It cannot be padded into a whole web, and grassland is saturated.

### Serengeti termitaria isotope subweb — `serengeti-termitaria-isotopes`
de Visser, S.N., Freymann, B.P. & Schnyder, H. (2008). Trophic interactions among invertebrates in termitaria in the African savanna: a stable isotope approach. *Ecological Entomology* 33:758–764. [DOI 10.1111/j.1365-2311.2008.01029.x](https://doi.org/10.1111/j.1365-2311.2008.01029.x). The study uses isotope evidence to explore inquiline feeding guilds and potential interactions; no resolved pairwise consumer–resource matrix was located. Isotope spacing cannot be converted into edges. Serengeti is already implemented and grassland is saturated, so this is not an additional candidate.

### Other Tanzanian terrestrial systems — `tanzania-other-terrestrial-webs`
No resolved additional community matrix was found for Udzungwa, Uluguru or other Eastern Arc forests, Mount Kilimanjaro, Issa/Ugalla miombo, Ngorongoro, Ruaha, Selous/Nyerere, forest/soil systems or other savannas. Search results were inventories, occupancy/habitat studies, individual diets, isotope measurements or non-trophic networks. Kilimanjaro plant–pollinator networks and cavity-nesting Hymenoptera host–antagonist systems are outside the current food-web surface. No broad Afrotropical potential-link metaweb was relabelled as a local observed Tanzanian web.

### Other Tanzanian inland waters — `tanzania-other-inland-waters`
No resolved community matrix was found for Lake Rukwa, Lake Manyara, Lake Eyasi, Lake Natron, the Malagarasi or Rufiji inland reaches, or other rivers/wetlands. Results were limnology, phytoplankton, fisheries, hydrology, zooplankton, sediment and species-composition studies. The Mara River isotope paper (DOI [10.1111/fwb.13163](https://doi.org/10.1111/fwb.13163)) is explicitly Kenyan and was not used as Tanzanian evidence. Existing Lake Victoria, Tanganyika and Nyasa/Malawi records remain owned by earlier sweeps. Freshwater saturation applies to any conventional lake candidate even if a matrix later appears.

## Recommendation

Park Tanzania under `researched/notbuildable/` and do not repeat the sweep without explicit new evidence or a policy change. Chwaka Bay and the Zanzibar archipelago are genuine high-scoring models and should not be lost: Chwaka is the best low-aggregation revisit, while Zanzibar already has an open weighted workbook. Mwanza requires the original numerical model before any node-count claim. None can be promoted while its biome remains saturated. The most useful genuinely new evidence would be a resolved Tanzanian forest, forest-soil, miombo or non-estuarine wetland community matrix. There is no Tier 1/2 candidate to send to Stage 2 now.
