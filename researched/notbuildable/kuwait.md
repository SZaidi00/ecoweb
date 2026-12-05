# Region: Kuwait (multi-biome sweep)
**Researched:** 2026-12-05 · **Status:** complete (Stage 1 — NOT BUILDABLE; parked)

**Scope:** Kuwait as one country-scale target: its Arabian Gulf territorial waters and islands; Kuwait Bay and Sulaibikhat Bay; Bubiyan, Failaka and Umm Al-Namil; Al-Khiran and other coastal lagoons; intertidal mudflats, salt marsh, sabkha, reefs and seagrass systems; and inland desert, soil, agricultural, Jahra Pools and other non-marine waters. Transboundary work was included only when Kuwait was an explicit study area. Iranian, Omani, Saudi, Bahraini, Qatari and UAE systems were not relabelled or cropped into Kuwaiti webs. No prior `researched`, `verified`, `implemented`, or parked Kuwait entry existed when the sweep began.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: estuary 10, marine 8, freshwater 3, grassland 3, terrestrial-forest 2, desert 1 and wetland 1. Estuary, marine, freshwater and grassland are saturated. There is no Kuwaiti pin. A resolved desert or non-marine wetland web would have the strongest route through the gates; conventional marine, semi-estuarine and freshwater candidates face saturation independently of matrix access.

**Outcome:** no Tier 1 or Tier 2 candidate. The strongest lead is Sulaibikhat Bay. The complete open 2006 paper provides four producer categories and 19 consumer taxa with carbon-isotope values, selected gut/faecal observations and pairwise source-mixing estimates, but no complete consumer–prey matrix. Its 23 isotope categories fit the size window numerically, not as a resolved web. Al-Zaidan's thesis adds community and grazing evidence, but its abstract does not establish a matrix and the 109 MB PDF returned HTTP 403. The 1997 KISR marine-food-web report was found only in bibliographies and could not be obtained. A 2024 air-toxics assessment uses only six or seven exposure-receptor guilds per zone with assumed equal/exclusive diets, not an observed community web. No Kuwait-specific Ecopath model or resolved desert, soil, agricultural or non-marine wetland matrix was found. Do not reconstruct links from isotope values, species lists, trophic labels, contaminant transfer or isolated diets.

**Access terminology:** `ASSUMED` means a source explicitly locates interaction data but Stage 1 did not obtain and inspect them. `INACCESSIBLE` means no usable resolved community matrix was obtained. Open papers, abstracts, isotope tables and project descriptions do not by themselves establish a consumer–prey matrix. No candidate is marked verified.

## Sweep log

Searches were run 2026-12-05. Strings below are recorded verbatim. A negative result means no resolved Kuwaiti community food web surfaced; it does not mean that a database lacks individual Kuwaiti taxon records or regional environmental data. Three initial literature requests returned HTTP 429 and were rerun successfully: `Kuwait Bay trophic model food web Ecopath`; `Kuwait desert "trophic interactions" predator prey community`; `"Kuwait" fish "stomach contents" diet community`.

### Web of Life

- Web query: `site:web-of-life.es Kuwait food web trophic` → no result.
- Direct catalogue: `https://www.web-of-life.es/api/v1/networks.csv` → 330 rows. All fields were searched for `kuwait`, `sulaibikhat`, `sulaybikhat`, `khor al`, `kuwait bay`, `bubiyan`, `failaka`, `arabian gulf` and `persian gulf`. No match occurred. No record had coordinates in the Kuwait bounding box 28.4–30.2°N, 46.4–49.2°E.

### GloBI

- Query: `site:globalbioticinteractions.org Kuwait food web trophic interactions` → a generic species-interaction search page, not a bounded Kuwaiti community web.
- GloBI remains a possible Stage-2 taxon/link cross-check if a primary Kuwaiti matrix emerges. No local web was inferred from global taxon records.

### Mangal

- Web query: `site:mangal.io Kuwait food web ecological network` → generic Mangal documentation only.
- Direct APIs: `https://mangal.io/api/v2/dataset?count=10000` → 175 datasets; `https://mangal.io/api/v2/network?count=10000` → 1,487 networks. Records were searched for the same Kuwait place names listed under Web of Life. No match occurred, and no network had coordinates in 28.4–30.2°N, 46.4–49.2°E.

### Netzschleuder

- Web query: `site:networks.skewed.de Kuwait food web` → no result.
- Direct catalogue/API: `https://networks.skewed.de/api/nets` returned 829 network names. The complete `https://networks.skewed.de/` catalogue and API were searched for `Kuwait`, `Sulaibikhat`, `Sulaybikhat`, `Kuwait Bay`, `Bubiyan`, `Failaka`, `Arabian Gulf` and `Persian Gulf`; no match occurred.

### Ecopath / EcoBase

- Queries: `Kuwait Ecopath model diet matrix food web`; `site:ecobase.ecopath.org Kuwait OR Sulaibikhat OR "Arabian Gulf" OR "Persian Gulf"`; `Kuwait Bay trophic model food web Ecopath`; `"Kuwait" "Ecopath with Ecosim" OR EcoBase OR EwE marine model`; `"Kuwait" "linear inverse" food web model`; `"Kuwait" "ecological network analysis" food web`.
- Direct catalogue: `https://ecobase.ecopath.org/index.php?action=base` was searched for `Kuwait`, `Sulaibikhat`, `Sulaybikhat`, `Bubiyan`, `Failaka`, `Arabian Gulf` and `Persian Gulf`. No Kuwaiti registration occurs. The search-indexed `m_EEZ=638` URL was also opened and resolved to generic EcoBase documentation, not a Kuwaiti model. The regional models found by literature search are Iranian or Omani and out of scope.

### figshare / Zenodo / Dryad / GitHub

- Queries: `site:figshare.com OR site:zenodo.org OR site:datadryad.org Kuwait "food web" trophic`; `site:zenodo.org Kuwait trophic interactions dataset ecology`; `site:datadryad.org Kuwait trophic interactions ecology`; `site:figshare.com Kuwait trophic interactions dataset ecology`; `site:figshare.com OR site:zenodo.org OR site:datadryad.org "Sulaibikhat" food web`; `site:github.com Kuwait "food web" trophic matrix`.
- No Kuwaiti resolved trophic-matrix deposit surfaced. Results were generic interaction databases, unrelated trophic studies or non-network environmental records.

### Primary literature — broad and network discovery

- Queries: `Kuwait "food web" ecology trophic matrix`; `Kuwait "trophic network" ecology food web`; `Kuwait "food web structure" marine ecosystem`; `Kuwait "diet matrix" marine ecology`; `Kuwait "adjacency matrix" food web trophic`; `Kuwait "trophic interactions" community food web`; `Kuwait "quantitative food web"`; `Kuwait marine "food web" stable isotope trophic`; `"Kuwait" "food web" "supplementary" ecology`; `"Kuwait" "food web" filetype:pdf marine`.
- Results were the Sulaibikhat study, air-toxics exposure models, habitat/community reviews, isolated diets, microbial experiments, plankton surveys and models for other countries. No additional resolved Kuwaiti whole-community matrix surfaced.

### Sulaibikhat Bay, Kuwait Bay, thesis and KISR report follow-up

- Queries: `Kuwait Sulaibikhat Bay food web Al-Zaidan 2006`; `"Sulaibikhat Bay" "food web" matrix supplementary`; `"Role of microbial mats in Sulaibikhat Bay" PDF`; `"Kuwait Bay" "food web" matrix`; `"Microbial mats: a source of primary production" Al-Zaidan thesis PDF`; `Al-Zaidan 2002 thesis Sulaibikhat food web matrix`; `"Al-Zaidan" "Microbial mats" "2002" thesis food web table`; `"Ecological significance of the marine food web" Kuwait`; `"KISR 5173" food web`; `"Dynamic Oceanography" "Ecological Significance of the Marine Food Web" PDF`.
- The 2006 article and all six tables were obtained. The thesis record and abstract were obtained; its direct PDF returned HTTP 403 through both retrieval routes. KISR's open *Fathoming the Northwestern Arabian Gulf* book was downloaded and its full extracted text searched. It contains only a bibliographic entry for KISR 5173, not the report or a matrix. No report deposit or supplementary edge list was found.

### Other named coastal systems

- Queries: `"Bubiyan" food web trophic`; `"Failaka" food web trophic`; `"Green Island" Salmiya "Failaka Island" food web mercury`; `"Reliance on benthic affinity prey" Kuwait`.
- Results were plankton/community studies, fisheries accounts and biodiversity reviews. ResearchGate figure results juxtaposed unrelated study locations and could not be used as evidence of a Kuwaiti isotope web. No complete local matrix surfaced.

### Fish and invertebrate diets

- Queries: `"Kuwait" fish "stomach contents" diet community`; `"The food and feeding habits of the silver pomfret" Kuwait`; `"Food habits and diet composition of some fish of Kuwait" PDF`; `"Feeding on intertidal microbial mats by postlarval tiger shrimp" Kuwait`.
- These searches located single-consumer and fish-only diet studies plus a controlled postlarval-shrimp feeding experiment. They do not resolve a whole coastal community.

### Microbial, plankton and contaminant pathways

- Queries: `"Kuwait" "microbial food web"`; `"Kuwait" plankton "food web" trophic`; `"Pyruvate-utilizing bacteria as potential contributors to the food web"`; `"Pelagic microbial food web dynamics in Kuwaiti waters"`; `"Ocean Acidification-Mediated Food Chain Transfer of Polonium" Kuwait`.
- The active KFAS project describes a future minimum-food-web model from viruses to fish larvae, with a 1 December 2024–30 November 2027 project period. Existing bacterial, plankton and polonium studies measure community composition, substrate use or selected transfer pathways, not a resolved community matrix.

### Desert, soil, agriculture and non-marine wetlands

- Queries: `Kuwait desert "food web" trophic ecology`; `Kuwait "soil food web" nematode trophic`; `Kuwait desert "trophic interactions" predator prey community`; `"Kuwait" "terrestrial food web"`; `Kuwait sabkha soil "food web" trophic matrix`; `Kuwait agriculture "trophic web" natural enemies matrix`; `Kuwait freshwater "food web" trophic ecology`; `Kuwait freshwater wetland "food web" Jahra`; `"Jahra Pools" food web trophic`.
- Results were species/habitat inventories, plant and soil studies, generic trophic-role statements and the low-richness air-toxics model. No Kuwaiti desert, soil, agricultural, Jahra Pools or other non-marine community matrix surfaced. A wetland classification could avoid freshwater saturation, but the absent matrix is decisive.

### Citation and specific-record follow-up

- Queries: `"Country-Wide Ecological Health Assessment" Kuwait food web supplementary`; `"Kuwait's marine biodiversity" Edmonds 2021 DOI`.
- These checks established the full citations and data scope below. No supplement containing a resolved Kuwaiti matrix was found.

**Documents and records actually inspected:** the complete Web of Life networks CSV; complete Mangal dataset and network APIs; complete Netzschleuder catalogue/API; complete EcoBase catalogue; the complete open [Al-Zaidan et al. 2006 article](https://www.int-res.com/articles/meps2006/308/m308p027.pdf), including Tables 1–6; the [Al-Zaidan thesis record and abstract](https://research.bangor.ac.uk/en/studentTheses/microbial-mats-a-source-of-primary-production-on-mudflats-of-the-/), although its PDF returned HTTP 403; the complete open [KISR *Fathoming the Northwestern Arabian Gulf* book](https://www.kisr.edu.kw/media/filer_public/d7/f7/d7f77a5e-9ab4-4339-b3f3-057c990d45e1/fathoming_book_20_sep_optimized.pdf), including its KISR 5173 bibliography entry; the open [Munshed et al. 2024 article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10820021/), including food-web methods, equal/exclusive diet assumptions, case-study receptor counts, limitations and data availability; the [KFAS pelagic microbial project record](https://research.kfas.org.kw/en/projects/pelagic-microbial-food-web-dynamics-in-kuwaiti-waters-northwester/); the [Dadzie et al. silver-pomfret abstract](https://onlinelibrary.wiley.com/doi/abs/10.1046/j.1439-0426.2000.00150.x); and the [Edmonds et al. 2021 abstract and citation](https://pubmed.ncbi.nlm.nih.gov/33360724/). No unseen thesis, report or paywalled content was used to infer links or counts.

## Tier 1 — build next

None.

## Tier 2 — backlog

None.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. A numerical score never overrides a hard-gate failure.

| Candidate id | Ecosystem | Raw data / access | Scores | Total | Verdict / decisive gate |
|---|---|---|---|---:|---|
| `sulaibikhat-mudflat-isotopes` | Sulaibikhat Bay intertidal mudflat | Open paper: 4 producer + 19 consumer isotope categories; selected gut/faecal links; complete community matrix **INACCESSIBLE** | 2, 3, 3, 3, 2 | 13 | **Appendix** — no complete edge matrix; estuary saturation |
| `kuwait-marine-food-web-report` | NW Arabian Gulf / Kuwaiti coastal marine | KISR 5173 agency report cited repeatedly; report, node list and matrix **INACCESSIBLE** | 1, 2, 3, 1, 2 | 9 | **Appendix** — report and matrix not obtained; richness unassessable; marine saturation |
| `kuwait-air-toxics-food-webs` | Kuwait coastal, inland and production zones | 7 coastal and 6 inland/production exposure-receptor groups; equal/exclusive diet scenarios | — | — | **Rejected** — richness, assumed diets and no resolved empirical community matrix |
| `kuwait-microbial-plankton` | Kuwaiti pelagic microbial and plankton systems | Bacterial/plankton surveys, selected experiments and an active future model; no matrix | — | — | **Rejected** — no resolved local web; model results unpublished; marine saturation |
| `kuwait-fish-diet-studies` | Kuwaiti coastal marine fish consumers | Single-species and fish-only stomach-content studies | — | — | **Rejected** — partial consumer subwebs, not a whole web; marine saturation |
| `kuwait-coastal-inventories` | Kuwaiti reefs, seagrass, mudflats and other coastal habitats | Occurrence, abundance, habitat and threat assessments; no feeding edges | — | — | **Rejected** — inventories/reviews, not a food web; marine/estuary saturation |
| `kuwait-desert-terrestrial` | Kuwaiti desert, sabkha, soil and farms | Species, vegetation, soil and low-richness exposure-model evidence only | — | — | **Rejected** — no resolved terrestrial community matrix |
| `kuwait-freshwater-wetland` | Jahra Pools and other non-marine waters | Habitat, bird and hydrology records only | — | — | **Rejected** — no whole-web matrix |

## Appendix — recorded, not planned

### Sulaibikhat Bay microbial-mat mudflat, Kuwait — `sulaibikhat-mudflat-isotopes`
- **Biome / Region:** Hyper-arid intertidal mudflat and salt marsh in a semi-estuarine bay · Sulaibikhat Bay, southern Kuwait Bay · **Lat/Lng (approx):** 29.35, 47.85
- **Source:** Al-Zaidan, A.S.Y., Kennedy, H., Jones, D.A. & Al-Mohanna, S.Y. (2006). Role of microbial mats in Sulaibikhat Bay (Kuwait) mudflat food webs: evidence from δ13C analysis. *Marine Ecology Progress Series* 308:27–36. [DOI 10.3354/meps308027](https://doi.org/10.3354/meps308027). Related thesis: Al-Zaidan, A.S.Y. (2002). *Microbial mats: a source of primary production on mudflats of the North-Western Arabian Gulf*. PhD thesis, University of Wales, Bangor. [Institutional record](https://research.bangor.ac.uk/en/studentTheses/microbial-mats-a-source-of-primary-production-on-mudflats-of-the-/).
- **Data access:** **INACCESSIBLE as a resolved community web.** The complete article was inspected. Table 3 contains four primary-producer categories and 19 consumers with δ13C values. Table 2 covers faecal evidence for six species; the gut analysis covers nine species; Table 5 gives pairwise cyanobacteria-versus-diatom/phytoplankton/*Salicornia* mixing fractions for ten consumers. These are not a complete consumer-by-resource diet or adjacency matrix. The thesis abstract reports 33 macro-species in community sampling and mat consumption by 9 of 13 faunal species tested, but the thesis PDF returned HTTP 403 and no matrix was obtained.
- **Raw size:** 23 producer/consumer isotope categories in Table 3 / complete links not resolved · **Aggregation plan:** no size reduction would be needed if a complete matrix existed; at present there is no valid aggregation plan. Do not convert isotope proximity or pairwise source fractions into consumer–consumer edges or combine the thesis community count with the article's isotope taxa as though they were one network.
- **Data type:** carbon stable-isotope measurements, qualitative gut/faecal evidence and pairwise source-mixing estimates; not a complete diet matrix · **Provenance:** empirical field study; any cross-paper assembly would be composite.
- **Hard gates:** published/citable: pass · complete node/edge matrix obtainable: **fail** · plausible 15–25-node aggregation: numerically plausible but unresolved · trophic layout: partial feeding-guild evidence only · biome not saturated: **fail** for estuary.
- **Scores:** data 2 · story 3 · geography 3 · cost 3 · recognition 2 = **13**
- **Tier:** appendix · **Notes:** Strong local story: diatom/cyanobacteria mats support endemic crabs and commercially important shrimp and fishes on an otherwise sparsely vegetated, reclaimed coastline. Revisit only if the thesis, authors or another source provide a coherent consumer–prey table and the estuary-saturation policy permits promotion. The article's isotope table alone is insufficient.

### Kuwaiti marine-food-web report, NW Arabian Gulf — `kuwait-marine-food-web-report`
- **Biome / Region:** Coastal and offshore marine / northwestern Arabian Gulf · Kuwaiti waters · **Lat/Lng (approx):** 29.5, 48.0 (regional pointer only)
- **Source:** Al-Yamani, F.Y., Durvasula, R., Ismail, W., Al-Rifaie, K., Al-Saeed, T., Al-Yaqout, A. & Al-Omran, L. (1997). *Dynamic Oceanography of the Northwestern Waters of the Arabian Gulf: Ecological Significance of the Marine Food Web*. Final Report, Kuwait Institute for Scientific Research, Report No. KISR 5173. Bibliographic record in KISR's open [*Fathoming the Northwestern Arabian Gulf*](https://www.kisr.edu.kw/media/filer_public/d7/f7/d7f77a5e-9ab4-4339-b3f3-057c990d45e1/fathoming_book_20_sep_optimized.pdf).
- **Data access:** **INACCESSIBLE.** The report title and citation are well attested in KISR and later literature, but the report itself was not found or obtained. No node list, link matrix, diet matrix or supplementary model file was located. The open KISR book supplies only the bibliography entry.
- **Raw size:** unknown · **Aggregation plan:** none until the report and source-defined groups are obtained. A food-web title is not evidence that a resolved 15–25-node community matrix exists.
- **Data type:** unknown · **Provenance:** agency report; empirical/modelled scope cannot be established from the accessible record.
- **Hard gates:** published/citable agency report: pass · node/edge matrix obtainable: **fail** · plausible aggregation: unassessable · trophic layout: unassessable · biome not saturated: **fail** for marine.
- **Scores:** data 1 · story 2 · geography 3 · cost 1 · recognition 2 = **9**
- **Tier:** appendix · **Notes:** Revisit only through a full KISR/library/author copy that contains an actual resolved matrix with suitable richness. Do not reconstruct the report from primary-production, phytoplankton or zooplankton papers that cite it.

## Rejected in sweep

### Kuwait air-toxics exposure food webs — `kuwait-air-toxics-food-webs`
Munshed, M., Van Griensven Thé, J., Fraser, R., Matthews, B. & Elkamel, A. (2024). Country-Wide Ecological Health Assessment Methodology for Air Toxics: Bridging Gaps in Ecosystem Impact Understanding and Policy Foundations. *Toxics* 12(1):42. [DOI 10.3390/toxics12010042](https://doi.org/10.3390/toxics12010042). The Kuwait case study names local biota but reports seven coastal receptor groups and six receptor groups in each of the inland and production zones. Its calculations explicitly assume equal or exclusive diets, 100% contaminated food/media and equal exposure within guilds. These are exposure scenarios, not measured diet fractions or a resolved empirical community web. The coastal model also faces marine saturation; the inland models fail richness independently.

### Kuwaiti microbial, plankton and selected contaminant pathways — `kuwait-microbial-plankton`
Al-Sarawi, H.A., Mahmoud, H.M. & Radwan, S.S. (2008). Pyruvate-utilizing bacteria as potential contributors to the food web in the Arabian Gulf. *Marine Biology* 154:373–381. [DOI 10.1007/s00227-008-0937-8](https://doi.org/10.1007/s00227-008-0937-8), counts and isolates bacteria using selected low-molecular-weight substrates; it does not resolve a community web. Behbehani, M. et al. (2023). Ocean Acidification-Mediated Food Chain Transfer of Polonium between Primary Producers and Consumers. *Toxics* 11(1):14. [DOI 10.3390/toxics11010014](https://doi.org/10.3390/toxics11010014), is a selected experimental transfer pathway. The KFAS project *Pelagic microbial food web dynamics in Kuwaiti waters, Northwestern Arabian Gulf* is active from 1 December 2024 to 30 November 2027 and proposes a minimum-food-web model, but no published matrix or model output was found. Plankton occurrence and community papers likewise provide no pairwise edges.

### Kuwaiti fish-diet studies — `kuwait-fish-diet-studies`
Dadzie, S., Abou-Seedo, F. & Al-Qattan, E. (2000). The food and feeding habits of the silver pomfret, *Pampus argenteus* (Euphrasen), in Kuwait waters. *Journal of Applied Ichthyology* 16(2):61–67. [DOI 10.1046/j.1439-0426.2000.00150.x](https://doi.org/10.1046/j.1439-0426.2000.00150.x), examines 738 stomachs and reports broad diet categories and percentages. Euzen, O. (1987). Food habits and diet composition of some fish of Kuwait. *Kuwait Bulletin of Marine Science* 9:65–85, covers multiple fishes but remains a fish-consumer diet study. Neither resolves producers, invertebrate consumers and higher predators into a bounded whole-community matrix; marine saturation independently applies.

### Kuwaiti coastal and marine inventories — `kuwait-coastal-inventories`
Edmonds, N.J., Al-Zaidan, A.S., Al-Sabah, A.A., Le Quesne, W.J.F., Devlin, M.J., Davison, P.I. & Lyons, B.P. (2021). Kuwait's marine biodiversity: Qualitative assessment of indicator habitats and species. *Marine Pollution Bulletin* 163:111915. [DOI 10.1016/j.marpolbul.2020.111915](https://doi.org/10.1016/j.marpolbul.2020.111915), reviews occurrence, distribution and threats. Al-Zaidan et al. (2003), *Journal of Arid Environments* 54(1):115–124, documents endemic Sulaibikhat macrofauna and conservation status. Benthic, reef, seagrass, macroalgal and metagenomic studies found in the sweep similarly provide taxon/habitat data, not feeding links. Pooling inventories would create nodes without measured interactions.

### Kuwaiti desert, soil and agricultural systems — `kuwait-desert-terrestrial`
Searches covering desert communities, sabkha, soils, nematodes, farms and natural enemies found species inventories, vegetation/soil studies and isolated ecological roles rather than a local consumer–prey matrix. The air-toxics guild model is rejected separately above. Arabian mammal, raptor, reptile and arthropod narratives are not grounds for a memory-based composite, despite the open desert biome and strong geographic value.

### Jahra Pools and Kuwaiti non-marine waters — `kuwait-freshwater-wetland`
Searches of Jahra Pools and other non-marine waters found habitat, bird, hydrology and conservation records, not a complete consumer–prey matrix. A future resolved wetland web could fill an open biome and geographic gap, but present evidence does not establish nodes, edges or trophic structure. No species list was converted into a synthetic web.

## Other exclusions and false positives

- **Northern Persian Gulf Ecopath model:** Taghavimotlagh, Vahabnezhad & Shojaei (2021), *Regional Studies in Marine Science* 42:101639, [DOI 10.1016/j.rsma.2021.101639](https://doi.org/10.1016/j.rsma.2021.101639), is Iranian and out of scope; it cannot be relabelled as Kuwaiti.
- **Northern Oman Sea and other regional models:** real models but outside Kuwait; no geographic substitution.
- **Qatari, Bahraini, Saudi and UAE diets or habitat studies:** useful comparisons already handled in their own sweeps, not Kuwaiti evidence.
- **ResearchGate figure recommendations:** pages mixing Kuwaiti and non-Kuwaiti study locations were checked as discovery leads only; no location or matrix was inferred from a figure thumbnail.
- **FishBase/SeaLifeBase and broad diet compilations:** possible taxon cross-checks, not a bounded local Kuwaiti matrix.
- **Archaeological, fisheries-status, microbiome and pollutant inventories:** component or human-focused data, not resolved present-day ecological community webs.

## Recommendation

Park Kuwait under `researched/notbuildable/` and do not repeat the sweep without explicit new evidence. There is nothing to send to independent Stage 2 verification. Revisit triggers are: (1) obtain Al-Zaidan's thesis or an author matrix and confirm that it resolves a coherent 15–25-node Sulaibikhat community; (2) obtain KISR 5173 and confirm that it contains a usable diet/adjacency matrix; (3) a published, obtainable matrix from the active pelagic microbial project, subject to marine-saturation policy; or (4) a new Kuwaiti desert, soil, agricultural or non-marine wetland community matrix. A richer isolated diet or isotope table alone is insufficient. Until such evidence exists, stop after this Stage 1 record.
