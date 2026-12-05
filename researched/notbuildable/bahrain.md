# Region: Bahrain (multi-biome sweep)
**Researched:** 2026-12-04 · **Status:** complete (Stage 1 — NOT BUILDABLE; parked)

**Scope:** Bahrain as one country-scale target: its Arabian Gulf territorial waters and islands; Hawar Islands; the Gulf of Bahrain and Gulf of Salwa; seagrass meadows, reefs/fashts, pearl-oyster beds, mangroves, mudflats and other coastal wetlands, including Tubli Bay, Arad Bay and Askar; and inland desert, sabkha, soil, agricultural, spring and other freshwater systems, including Al-Areen. Transboundary work was included only when Bahrain was an explicit study area. Iranian, Omani, Saudi, Qatari, Kuwaiti and UAE models were not relabelled or cropped into Bahraini webs. No prior `researched`, `verified`, `implemented`, or parked Bahrain entry existed when the sweep began.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: estuary 10, marine 8, freshwater 3, grassland 3, terrestrial-forest 2, desert 1 and wetland 1. Estuary, marine, freshwater and grassland are saturated. There is no Bahraini pin. A resolved desert, island-terrestrial or non-marine wetland web would have the strongest route through the gates; conventional marine, mangrove-estuary and freshwater candidates face saturation independently of matrix access.

**Outcome:** no Tier 1 or Tier 2 candidate. The strongest local story is the Hawar/Bahrain dugong–seagrass system. A peer-reviewed 2026 article supplies an open, quantitative sediment–seagrass–dugong carbon/nitrogen model, while Khamis's thesis and associated papers supply grazing, seagrass-production and occupancy measurements. The model has only three process compartments, not a resolved 15–25-node community web, and marine saturation applies. Other local sources are single-consumer diets, species/habitat inventories, bacterial surveys or contaminant studies. No Bahrain-specific Ecopath model or complete local adjacency/diet matrix was found. Do not reconstruct edges from species lists, isotope plots, trophic labels, carbon flows between three process compartments or isolated diets.

**Access terminology:** `ASSUMED` means a source explicitly locates interaction data but Stage 1 did not obtain and inspect them. `INACCESSIBLE` means no usable resolved community matrix was obtained. Open papers, abstracts, species supplements and model equations do not by themselves establish a consumer–prey matrix. No candidate is marked verified.

## Sweep log

Searches were run 2026-12-04. Strings below are recorded verbatim. A negative result means no resolved Bahraini community food web surfaced; it does not mean that a database lacks individual Bahraini taxon records or regional environmental data.

### Web of Life

- Web queries: `site:web-of-life.es Bahrain food web trophic`; `site:web-of-life.es "Arabian Gulf" OR "Persian Gulf" food web` → no indexed Bahrain/Gulf result.
- Direct catalogue: `https://www.web-of-life.es/api/v1/networks.csv` → 330 rows. All fields were searched for `bahrain`, `manama`, `hawar`, `tubli`, `arad`, `fasht`, `jaradah`, `jaredah`, `durrat`, `sitra`, `muharraq`, `arabian gulf`, `persian gulf` and `gulf of salwa`, with whole-place-name matching. No match occurred. No food-web record had coordinates in the Bahrain bounding box 25.3–26.6°N, 50.0–51.2°E. Substring-only hits such as `Alvarado` were inspected as false positives, not place matches.

### GloBI

- Queries: `site:globalbioticinteractions.org Bahrain food web trophic interactions`; `site:globalbioticinteractions.org "Bahrain" trophic interactions dataset` → no resolved local web; the second returned no results.
- GloBI remains a possible Stage-2 taxon/link cross-check if a primary Bahraini matrix emerges. No bounded community matrix was inferred from GloBI's global taxon records.

### Mangal

- Web query: `site:mangal.io Bahrain food web ecological network` → generic Mangal documentation only.
- Direct APIs: `https://mangal.io/api/v2/dataset?count=10000` → 175 datasets; `https://mangal.io/api/v2/network?count=10000` → 1,487 networks. Records were searched for the same Bahrain place names listed under Web of Life. No genuine match occurred; `Alvarado` again caused substring-only false positives. No network had coordinates in 25.3–26.6°N, 50.0–51.2°E.

### Netzschleuder

- Web query: `site:networks.skewed.de Bahrain food web` → no result.
- Direct catalogue/API: `https://networks.skewed.de/` and `https://networks.skewed.de/api/nets` were searched for `Bahrain`, `Manama`, `Hawar`, `Tubli`, `Arad`, `Fasht`, `Jaradah`, `Jaredah`, `Durrat`, `Sitra`, `Muharraq`, `Arabian Gulf`, `Persian Gulf`, `Gulf of Salwa`, `Kuwait` and `Qatar`; no match. The API returned 829 network names, and the complete catalogue text supplied descriptions for the cross-check.

### Ecopath / EcoBase

- Queries: `Bahrain Ecopath model diet matrix food web`; `"Persian Gulf" Ecopath model diet matrix`; `"Arabian Gulf" Ecopath Bahrain Qatar Saudi model`; `"Arabian Gulf" "trophic model" food web`; `Bahrain "Ecopath with Ecosim"`; `Bahrain "ecosystem model" trophic marine`; `site:ecobase.ecopath.org Bahrain OR Hawar OR Tubli OR "Arabian Gulf" OR "Persian Gulf"`; `Bahrain "food web" "Ecopath" -education -nutrition`; `"Bahrain" "Ecopath" model "functional groups"`; `"Bahrain" "trophic model" filetype:pdf`.
- Direct catalogue: `https://ecobase.ecopath.org/index.php?action=base` was searched for all Bahrain place names plus `Arabian Gulf`, `Persian Gulf`, `Gulf of Salwa`, `Kuwait` and `Qatar`. No Bahraini or whole-Arabian/Persian-Gulf registration occurs. The relevant model found by literature search, Taghavimotlagh et al. (2021), covers the Iranian northern Persian Gulf and is out of scope. The northern Oman Sea model is likewise not Bahraini.

### figshare / Zenodo / Dryad

- Queries: `site:figshare.com Bahrain "food web" trophic`; `site:zenodo.org OR site:datadryad.org Bahrain "food web" trophic`; `site:figshare.com Bahrain trophic interactions dataset ecology`; `site:zenodo.org Bahrain trophic interactions dataset ecology`; `site:datadryad.org Bahrain trophic interactions ecology`; `site:figshare.com OR site:zenodo.org OR site:datadryad.org Hawar seagrass dugong data`.
- No Bahraini resolved trophic-matrix deposit surfaced. Results were unrelated food webs, general repository/category pages, archaeological isotope work, species inventories or non-trophic datasets. A Zenodo workflow for Bahraini pearl-oyster habitat associations is not a feeding matrix.

### Primary literature — broad marine and network discovery

- Queries: `"Bahrain" "food web" ecology`; `Bahrain marine "food web" stable isotope`; `"Bahrain" "trophic network" ecology`; `"Bahrain" "trophic interactions" marine ecosystem`; `"Bahrain" "food web structure"`; `"Bahrain" "diet matrix" ecosystem`; `"Arabian Gulf" "food web" Bahrain`; `"Persian Gulf" "food web" "Bahrain" isotope`; `Bahrain foodweb marine ecology matrix`; `Bahrain "trophic dynamics" food web`; `Bahrain "food chain" marine ecosystem trophic study`; `Bahrain "quantitative food web"`; `"Bahrain" "trophic network" "Arabian Gulf" -conference`.
- Results were habitat/community surveys, isolated diets, archaeological human diets, fisheries indicators, regional reviews and models for other countries. No resolved Bahraini whole-community web surfaced.

### Primary literature — named coastal systems

- Queries: `"Hawar Islands" "food web" trophic`; `"Tubli Bay" "food web" trophic`; `"Gulf of Bahrain" food web trophic`; `"Fasht" Bahrain food web trophic`; `"Askar" Bahrain food web trophic`; `Bahrain seagrass "trophic" food web community`; `Bahrain mangrove "food web" isotope trophic`; `Bahrain coral reef "food web" diet trophic`; `Bahrain wetland "food web" trophic network`; `"Hawar Island" "food web" model matrix`; `"Bahrain" "mangrove food web"`; `"Bahrain" "seagrass food web"`; `"Bahrain" "coral reef food web"`; `"Bahrain" "food web model" marine -carbon -dugong`.
- These searches located the Hawar dugong work, Askar and Arad community surveys, Tubli bacterial work and Bahrain habitat/conservation reports. None supplied a complete local consumer–prey matrix.

### Primary literature — diets, plankton, microbes and contaminants

- Queries: `Bahrain fish assemblage diet "food web"`; `"Bahrain" "trophic levels" marine organisms stable isotope`; `Bahrain "predator prey" matrix ecology food web`; `"Bahrain" "microbial food web"`; `"Bahrain" plankton "food web" trophic`; `"Bahrain" "trophic transfer" food chain marine`; `"Bahrain" "food-web index" zooplankton`; `"Bahrain" "trophic structure" plankton community`; `"Bahrain" "feeding relationships" fish assemblage`; `"Bahrain" fish "stomach contents" diet community`; `"Bahrain" "diet composition" "food web" fish crab shrimp`; `"Bahrain" "feeding ecology" community trophic`; `"Bahrain" "trophic interrelationships"`; `"Bahrain" "food web" "supplementary" ecology`; `"Bahrain" "food web" filetype:pdf marine`; `Bahrain "Arabian Gulf" "network" "trophic" marine food web matrix`; `Bahrain "Arabian Gulf" "adjacency matrix" ecology`; `Bahrain "diet matrix" fish crab shrimp trophic`; `Bahrain "stable isotope analysis" marine food web ecology -archaeology`; `Bahrain "isotope" "food web" -archaeology -human -Qalat`.
- The principal Bahraini diet paper is Zainal's single-species blue-swimmer-crab study. Plankton papers are occurrence/community studies; microbial results include a Kuwaiti pyruvate-bacteria experiment rather than a Bahraini web. Pollutant papers provide concentrations or selected transfer pathways, not community feeding links.

### Primary literature — desert, soil, agriculture and freshwater

- Queries: `Bahrain desert "food web" trophic ecology`; `Bahrain "soil food web" nematode trophic`; `"Al Areen" "food web" trophic ecology`; `"Hawar Islands" terrestrial "food web" ecology`; `Bahrain "date palm" "food web" arthropod`; `Bahrain agriculture "trophic interactions" food web`; `Bahrain freshwater spring "food web" trophic`; `Bahrain "soil" "trophic" nematode community food web`; `"Bahrain" "terrestrial food web"`; `"Bahrain" "freshwater" "trophic" ecology spring`.
- No Bahraini desert, soil, agricultural, island-terrestrial, spring or other freshwater community matrix surfaced. Results were species/conservation inventories, general desert-web material, non-Bahraini soil studies, hydrology and spring heritage. Freshwater saturation would independently apply.

### Citation and specific-record follow-up

- Queries: `"Bahrain, Arabian Gulf" "10" "945" JMSE`; `site:mdpi.com/2077-1312/10/7/945 Bahrain`; `"Natural food and feeding of the commercial blue swimmer crab" DOI`; `"Natural food and feeding" "Bahrain" Zainal PDF`; `"Integrating megafauna into blue carbon strategies" Schmitz AlMealla citation volume`; `"Long-term persistence of large dugong groups" 2023 DOI authors`; `"Bacterial community and some physico-chemical characteristics" Bahrain DOI authors`; `"Baseline ecological survey of Huwar Islands" DOI 2007`; `"Marine biotopes of Askar coastal area" DOI author 2022`; `"Bahrain" "food web" "Al-Wedaei" OR "Naser" OR "Zainal"`; `"Bahrain" "food web" "Khamis" OR "AlMealla"`.
- These checks established the citations and raw-data scope recorded below. They did not reveal an edge matrix.

**Documents and records actually inspected:** the complete Web of Life networks CSV; complete Mangal dataset and network APIs; complete Netzschleuder catalogue/API; complete EcoBase catalogue; the open [Schmitz & AlMealla 2026 article](https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2026.1816090/full), including Figure 1, Tables 1–3, methods and supplement descriptions; the open [Khamis 2023 doctoral thesis](https://www.tdx.cat/bitstream/handle/10803/689436/AK_PhD_THESIS.pdf?sequence=1&isAllowed=y), including its table of contents, abstract and Hawar study descriptions; the complete open [Ali 2022 Askar paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9289856/); the complete open [Naser 2022 intertidal paper](https://www.mdpi.com/2077-1312/10/7/945), including its data-availability statement; the complete open [Shraim et al. 2017 UAE reef-fish diet paper](https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2017.00285/full), used to reject a Bahrain-attribution false positive; the abstract for [Zainal 2013](https://doi.org/10.1016/j.jaubas.2012.09.002); and the abstract for [Al-Sayed et al. 2005](https://doi.org/10.1016/j.marpolbul.2004.10.002). Zainal's publisher full text returned HTTP 403 and the University of Bahrain item required JavaScript; no unseen diet detail is claimed.

## Tier 1 — build next

None.

## Tier 2 — backlog

None.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. A numerical score never overrides a hard-gate failure.

| Candidate id | Ecosystem | Raw data / access | Scores | Total | Verdict / decisive gate |
|---|---|---|---|---:|---|
| `hawar-dugong-seagrass` | Hawar/Bahrain seagrass meadows and dugong aggregations | Open 3-compartment C/N process model + field grazing/production studies; community matrix **INACCESSIBLE** | 2, 3, 3, 1, 2 | 11 | **Appendix** — 3 compartments; no community web; marine saturation |
| `bahrain-blue-crab-diet` | Bahraini coastal blue swimmer crab | 196 stomachs in diet analysis; single-consumer diet only | — | — | **Rejected** — partial subweb; no whole-community matrix; marine saturation |
| `bahrain-intertidal-inventories` | Arad, Askar, Hawar and reclaimed intertidal habitats | Species, abundance, biotope and environmental data; no feeding edges | — | — | **Rejected** — inventories, not a food web; marine/estuary saturation |
| `tubli-mangrove-microbial` | Tubli Bay mangrove/tidal channel | Six-station bacterial and physicochemical survey; no consumer–prey matrix | — | — | **Rejected** — microbial community measurements only; estuary saturation |
| `bahrain-plankton-microbial` | Bahraini plankton and lower-trophic coastal systems | Occurrence/community and lower-web discussions; no local pairwise matrix | — | — | **Rejected** — no resolved web or sufficient established richness; marine saturation |
| `bahrain-desert-terrestrial` | Al-Areen, Hawar terrestrial, desert, sabkha, soil and farms | Conservation/species studies only; no resolved community matrix | — | — | **Rejected** — no terrestrial food-web data |
| `bahrain-freshwater-springs` | Bahraini springs and other non-marine waters | Hydrology, heritage and habitat records only | — | — | **Rejected** — no whole-web matrix; freshwater saturation |

## Appendix — recorded, not planned

### Hawar/Bahrain dugong–seagrass system — `hawar-dugong-seagrass`
- **Biome / Region:** Hyper-arid subtropical marine seagrass meadow · Bahraini waters around Hawar Islands and the 145 km² focal dugong occupancy area, with a transboundary Bahrain–Qatar component · **Lat/Lng (approx):** 25.65, 50.75 (Hawar area)
- **Source:** Schmitz, O.J. & AlMealla, R.K. (2026). Integrating megafauna into blue carbon strategies: dugongs could enhance seagrass carbon storage. *Frontiers in Marine Science* 13:1816090. [DOI 10.3389/fmars.2026.1816090](https://doi.org/10.3389/fmars.2026.1816090). Field context: Khamis, A., Abdulla, A., D'Souza, E., Kelkar, N., Arthur, R., Al Khalifa, E., Bader, H. & Alcoverro, T. (2023). Long-term persistence of large dugong groups in a conservation hotspot around Hawar Island, Kingdom of Bahrain. *Aquatic Conservation: Marine and Freshwater Ecosystems* 33:592–605. [DOI 10.1002/aqc.3936](https://doi.org/10.1002/aqc.3936). Khamis, A. (2023). *Dugong-Seagrass Interactions in the Arabian Peninsula: Dugong Feeding Grounds as a Conservation Management Unit*. PhD thesis, Universitat de Barcelona. [Open thesis](https://www.tdx.cat/bitstream/handle/10803/689436/AK_PhD_THESIS.pdf?sequence=1&isAllowed=y).
- **Data access:** **INACCESSIBLE as a resolved community web.** The 2026 article is fully open. Figure 1 and Table 1 explicitly define sediment, seagrass and dugong compartments and their C/N stocks and flows. Supplementary Materials S1/S2 contain equilibrium and uncertainty calculations. The article states that Bahrain/Gulf-specific parameters were rarely available and draws many values from other tropical seagrass systems. The thesis provides grazing, production, recovery, occupancy and environmental measurements, not a consumer-by-resource community matrix.
- **Raw size:** 3 process compartments in the quantitative model; field chapters consider three seagrass taxa plus dugongs and environmental/human-use covariates · **Aggregation plan:** none. The model is already far below the 15-node minimum; adding fishes, invertebrates, microbes or predators from general knowledge would fabricate a new web.
- **Data type:** weighted/modelled carbon and nitrogen process flows plus empirical grazing and habitat measurements; not a diet matrix · **Provenance:** literature-parameterized process model with field validation/context, not an empirical network.
- **Hard gates:** published/citable: pass · complete node/edge community matrix obtainable: **fail** · plausible 15–25-node aggregation: **fail** · trophic layout: only a sediment–seagrass–dugong process chain · biome not saturated: **fail** for marine.
- **Scores:** data 2 · story 3 · geography 3 · cost 1 · recognition 2 = **11**
- **Tier:** appendix · **Notes:** Exceptional narrative potential: aggregations of about 700 dugongs, intense grazing, seasonal seagrass recovery and modelled enhancement of carbon capture/storage. Those model outputs are not observed food-web cascades. Revisit only if a separate, coherent Bahraini community matrix with at least 15 source-defined nodes is published and marine policy permits promotion.

## Rejected in sweep

### Bahraini blue-swimmer-crab diet — `bahrain-blue-crab-diet`
Zainal, K.A.Y. (2013). Natural food and feeding of the commercial blue swimmer crab, *Portunus pelagicus* (Linnaeus, 1758) along the coastal waters of the Kingdom of Bahrain. *Journal of the Association of Arab Universities for Basic and Applied Sciences* 13:1–7. [DOI 10.1016/j.jaubas.2012.09.002](https://doi.org/10.1016/j.jaubas.2012.09.002). The abstract reports 196 stomachs used in diet analysis and categories including crustaceans, molluscs, fish, polychaetes and plant material. This is one omnivorous consumer's diet, not a bounded coastal community matrix. Even obtaining the full diet table would not resolve other consumers or their links; marine saturation also applies.

### Bahraini intertidal and subtidal community inventories — `bahrain-intertidal-inventories`
Naser, H.A. (2022). Community Structures of Benthic Macrofauna in Reclaimed and Natural Intertidal Areas in Bahrain, Arabian Gulf. *Journal of Marine Science and Engineering* 10:945. [DOI 10.3390/jmse10070945](https://doi.org/10.3390/jmse10070945), reports 5,137 individuals and 43 species across Nurana, Karbabad, Sayah and Arad Bay. Its supplement contains species and abundance data, not feeding links. Ali, T.S. (2022). Marine biotopes of Askar coastal area, east of Bahrain. *Saudi Journal of Biological Sciences* 29:103364. [DOI 10.1016/j.sjbs.2022.103364](https://doi.org/10.1016/j.sjbs.2022.103364), maps five biotopes using 69 video stations and eight SCUBA surveys; its species-richness observations are not edges. Zainal, K., Al-Sayed, H., Ghanem, E., Butti, E. & Nasser, H. (2007). Baseline ecological survey of Huwar Islands, The Kingdom of Bahrain. *Aquatic Ecosystem Health & Management* 10:290–300, is likewise a macrobenthic baseline. Pooling these inventories would create nodes without measured interactions.

### Tubli Bay mangrove microbial survey — `tubli-mangrove-microbial`
Al-Sayed, H.A., Ghanem, E.H. & Saleh, K.M. (2005). Bacterial community and some physico-chemical characteristics in a subtropical mangrove environment in Bahrain. *Marine Pollution Bulletin* 50:147–155. [DOI 10.1016/j.marpolbul.2004.10.002](https://doi.org/10.1016/j.marpolbul.2004.10.002). Six stations were sampled for bacterial groups and environmental conditions. Bacterial occurrence/functional categories and sewage gradients do not resolve who consumes whom. No mangrove fish/invertebrate diet matrix was found, and estuary/marine saturation applies.

### Bahraini plankton and microbial lower-web leads — `bahrain-plankton-microbial`
Plankton papers located by the sweep describe abundance, diversity, distribution or trophic status rather than a local adjacency matrix. The 2026 zooplankton food-web-index paper cites Naser's Bahrain intertidal study but is not itself a Bahraini food web. Al-Sarawi, Mahmoud & Radwan (2008), *Marine Biology* 154:373–381, [DOI 10.1007/s00227-008-0937-8](https://doi.org/10.1007/s00227-008-0937-8), concerns pyruvate-utilizing bacteria in Kuwait, not Bahrain. Neither route supplies a resolved Bahraini 15–25-node web.

### Bahraini desert, soil, agricultural and island-terrestrial systems — `bahrain-desert-terrestrial`
Searches covering Al-Areen, Hawar terrestrial habitats, desert/sabkha, soils, nematodes, date palms and agricultural trophic interactions found conservation inventories and general ecological roles, not a local feeding matrix. The open desert biome and Arabian oryx, raptor, reptile or island narratives are not grounds for a memory-based composite.

### Bahraini springs and non-marine waters — `bahrain-freshwater-springs`
Searches of freshwater springs and other non-marine waters found hydrology, heritage and habitat records, not resolved consumer–prey data. No whole-community matrix or natural 15–25-node grouping was located. Freshwater saturation independently applies.

## Other exclusions and false positives

- **Northern Persian Gulf Ecopath model:** Taghavimotlagh, Vahabnezhad & Shojaei (2021), *Regional Studies in Marine Science* 42:101639, [DOI 10.1016/j.rsma.2021.101639](https://doi.org/10.1016/j.rsma.2021.101639), is Iranian and out of scope; its 32 groups cannot be relabelled as Bahraini.
- **Northern Oman Sea and Omani artificial-reef models:** real regional models but outside Bahrain and already represented in the Asia/Oman records.
- **Southern Arabian Gulf reef-fish diets:** Shraim et al. (2017), *Frontiers in Marine Science* 4:285, [DOI 10.3389/fmars.2017.00285](https://doi.org/10.3389/fmars.2017.00285), studied three fishes at Saadiyat, UAE. Its FAO guide citation mentions Bahrain but does not make the dataset Bahraini; it is also a three-consumer subweb.
- **Qatari mangrove–seagrass and lower-web models:** useful regional comparisons recorded separately in `researched/notbuildable/qatar.md`, not evidence for a Bahraini matrix.
- **Northern Arabian Gulf contaminant transfer and Iraqi fish diets:** selected pathways or non-Bahraini consumers, not a local whole web.
- **Archaeological isotope studies at Qal'at al-Bahrain:** human/animal dietary history, not a present-day ecological community web.
- **Pearl-oyster, reef, mangrove and microplastic datasets:** habitat associations, occurrence or contaminant measurements, not trophic matrices.

## Recommendation

Park Bahrain under `researched/notbuildable/` and do not repeat the sweep without explicit new evidence. There is nothing to send to independent Stage 2 verification. Revisit triggers are: (1) a Bahrain-specific whole-community model with an obtainable diet/adjacency matrix; (2) a coherent Hawar seagrass-community consumer–prey table with at least 15 source-defined nodes; or (3) a published Bahraini desert, soil, agricultural or non-marine wetland matrix. A richer single-species diet table alone is insufficient. Until such evidence exists, stop after this Stage 1 record.
