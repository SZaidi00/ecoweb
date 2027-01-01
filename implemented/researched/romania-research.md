# Region: Romania — terrestrial, subterranean, freshwater, wetland & Romanian coastal waters
**Researched:** 2026-12-05 · **Status:** complete (Stage 1 — awaiting independent verification)

**Scope:** Romania as one country-scale target, including Carpathian and other terrestrial systems, Movile Cave, inland rivers/lakes/wetlands, the Romanian Danube and Danube Delta, and locally bounded Romanian Black Sea waters. Country-scale scope follows the existing Germany, Ireland, Netherlands, Poland, Turkey and other national sweeps. Transboundary Lower Danube and Black Sea models retain their source-defined spatial scope; they are not relabelled as Romanian-only observations. Pollination-only and host–parasitoid-only networks are outside the current product surface.

**Previous records:** No Romania file or candidate was present in `researched/`, `researched/notbuildable/`, `verified/`, `implemented/` or the sweep ledger. The existing `black-sea-inner-basin` and `black-sea-plankton-petipa` rows in `blocked/turkey-research.md` were not duplicated or edited. No verified or implemented columns were changed.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: estuary 10, marine 8, freshwater 3 and grassland 3 (all saturated), terrestrial-forest 2, wetland 1 and desert 1. No Romanian web is live. Conventional marine, estuarine and freshwater candidates are appendix-only even when their numerical scores are strong. Source-honest terrestrial forest soil and subterranean candidates remain eligible.

**Outcome:** buildable only as a backlog/high-curation-risk route — no Tier 1 and two Tier 2 candidates. `rasca-forest-soil-webs` is the most practical lead: 16 Romanian forest plots have open plot-level biomasses, 47 trophic guilds and code that generates plot-specific weighted matrices, with a source-defined aggregation to 16 broad groups. Its links are model-reconstructed rather than directly observed. `movile-cave-chemosynthetic` has the strongest story: an isolated sulfur-/methane-powered cave with 52 listed invertebrates and endemic predators, but a complete cave-wide matrix was not found; any build would be a carefully sourced qualitative composite. `lower-danube-literature-web` and `retezat-pelagic-microbial` are appendix records under access, scope and freshwater-saturation gates. Four fish/isotope, correlation-network and nematode-channel leads were rejected because they do not provide resolved community feeding matrices.

**Access terminology:** `ASSUMED` means a citable source and concrete data location were found, but the matrix was not independently curated or reconciled with the primary publication in Stage 1. `INACCESSIBLE` means the required node/edge data were not obtained. Neither label is Stage-2 verification. Public archives and code inspected at discovery level do not change the Stage-1 `ASSUMED` label.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. “Matrix” means the node/link, feeding-preference, flow or diet data needed for curation, not merely an isotope biplot, correlation network, trophic-level estimate or abundance table. A numerical score never overrides a hard-gate failure.

| Candidate id | Ecosystem | Biome | Raw size | Data access | Scores | Total | Tier / decisive gate |
|---|---|---|---:|---|---|---:|---|
| `rasca-forest-soil-webs` | Râşca mountainous forest plots, Romania | Temperate forest soil | 16 plots; 47 trophic guilds per plot; links not counted | ASSUMED strong; open figshare workbook and matrix-generating R code inspected | 2, 2, 3, 3, 1 | 11 | **2 — high-curation-risk; model-reconstructed links** |
| `movile-cave-chemosynthetic` | Movile Cave aquatic and terrestrial community, Mangalia | Subterranean chemosynthetic | 52 invertebrates (21 aquatic, 31 terrestrial), plus microbial basal groups; links not counted | ASSUMED composite-only; open review and feeding accounts inspected, original diagram not obtained | 2, 3, 3, 1, 2 | 11 | **2 — high-curation-risk; no complete single matrix** |
| `lower-danube-literature-web` | Lower Danube from near the Iron Gate to Sulina, including the Delta | Transboundary river/floodplain | Separate regional web from 37-publication Danube synthesis; exact size not established | ASSUMED weak; paper describes regional matrices, full matrix/deposit not obtained | 2, 3, 2, 2, 3 | 12 | Appendix — freshwater saturation + matrix access + broad transboundary scope |
| `retezat-pelagic-microbial` | Pristine alpine lakes, Retezat Mountains | Alpine freshwater/microbial | Multi-lake pelagic study; resolved matrix size not established | INACCESSIBLE complete matrix; paper record and food-web figures located only | 2, 2, 2, 1, 2 | 9 | Appendix — partial microbial scope + access + freshwater saturation |
| `nw-black-sea-pelagic-fish` | Romanian NW Black Sea pelagic fishes | Coastal marine | Three focal fish predators and their prey categories | INACCESSIBLE whole-community matrix; gut/isotope study only | — | — | **Rejected — partial subweb + marine saturation** |
| `romanian-black-sea-fcm` | Romanian coastal plankton/benthos fuzzy cognitive map | Coastal marine | Six broad biotic components; correlation-derived links | Correlation matrix available, but not observed feeding edges | — | — | **Rejected — inferred correlations + richness + marine saturation** |
| `romanian-soil-nematode-channels` | Romanian forests, grasslands and scrub soils | Terrestrial soil | Nematode herbivore/bacterivore/fungivore guild percentages | INACCESSIBLE consumer–resource matrix; guild/channel summaries only | — | — | **Rejected — no resolved feeding links** |
| `danube-delta-benthic-isotopes` | Danube Delta meander banks, benthic invertebrates | Freshwater river/wetland | Two bank habitats; local benthic taxa and isotope niches | INACCESSIBLE pairwise matrix; isotope/community analysis only | — | — | **Rejected — partial subweb + no edge matrix + freshwater saturation** |

## Sweep log

Searches were run 2026-12-05. Query strings below are recorded verbatim; closely related follow-ups are grouped on the same line. A zero-hit result means that no resolved Romanian community matrix surfaced, not that a database has no Romanian taxon records. Direct APIs, archives and document probes are logged separately from web queries.

### Web of Life

- Web query: `site:web-of-life.es Romania "food web" Danube` → no result.
- Direct catalogue: `GET https://www.web-of-life.es/api/v1/networks.csv` → 330 network rows. All fields were searched for `romania`, `romanian`, `danube`, `dunarea`, `dunărea`, `carpath`, `retézat`, `retezat`, `sulina`, `sinoe`, `razelm`, `razim`, `constanta`, `constanța` and `black sea`; no matching record was found.
- No generic network id was promoted without location evidence.

### GloBI

- Web queries: `site:globalbioticinteractions.org Romania food web trophic Danube`; `GloBI "Patonai" "Danube" trophic interactions`; `site:github.com/globalbioticinteractions Danube Patonai Jordán` → generic interaction pages and no bounded Romanian community dataset.
- Direct source-DOI probes: `GET https://api.globalbioticinteractions.org/interaction?type=json.v2&interactionType=eats&sourceDOI=10.1016/j.fooweb.2021.e00203`; equivalent probes for `10.1038/s41586-026-10455-1` and `10.1126/science.272.5270.1953` each returned HTTP 403. No source-specific interaction count was inferred.
- GloBI remains useful for Stage-2 taxon-level cross-checks, not as a substitute for the Râşca archive or a bounded Danube/Movile matrix.

### Mangal

- Web query: `site:mangal.io Romania food web Danube Delta` → no results.
- Direct APIs: `GET https://mangal.io/api/v2/dataset?count=10000` → 175 datasets; `GET https://mangal.io/api/v2/network?count=10000` → 1,487 networks. Records were searched using the same Romanian place terms as Web of Life.
- The only matches were existing transboundary `petipa_1970` Black Sea networks 906 and 907 (14-node epiplankton/bathyplankton subwebs, `all_interactions:false`). No Romania-labelled or Danube/Carpathian/Movile network was found. The existing Petipa ledger row was not duplicated.

### Netzschleuder

- Web query: `site:networks.skewed.de Romania food web Danube` → no results.
- Direct catalogue API: `GET https://networks.skewed.de/api/nets` → 829 network names/records; no Romania, Danube, Carpathian, Râşca, Movile or Romanian Black Sea entry surfaced. Generic GATEWAy/GloBI/Mangal mirrors were not treated as independent candidates.

### Ecopath / EcoBase publications and aquatic models

- Broad queries: `Romania food web trophic network matrix Danube Delta Ecopath`; `Romanian Black Sea Ecopath food web diet matrix functional groups`; `"Romania" "Ecopath" "functional groups"`; `"Danube Delta" "Ecopath" model food web`; `"Romanian Black Sea" "Ecopath" model`; `"Danube Delta" "Ecopath with Ecosim"`; `"Romanian" "trophic model" lake wetland Ecopath`; `"Romania" "lake" "food web" stable isotope community matrix`.
- Black Sea follow-ups: `"Romanian Black Sea" Ecopath EcoBase Romania model`; `"north-western Black Sea" Ecopath model functional groups diet matrix Romania`; `"Romanian Black Sea" "food web" stable isotope diet links Banaru`; `"Trophic links and riverine effects" "seven" fish species Romania`; `"Trophic links and riverine effects on food webs" gut contents table diet`.
- Danube follow-ups: `"Danube Delta" "food web" "matrix"`; `"Danube Delta" "trophic model" food web functional groups`; `"Integrating trophic data from the literature" Danube River food web data matrix 49 484`; `"Integrating trophic data" "Danube River" supplementary data interactions`; `"Lower Danube" food web Patonai nodes interactions`; `"Lower Danube" "Patonai" "nodes" "interactions"`; `"Lower Danube" food web 2021 37 publications matrix`; `"Patonai" "Jordán" "2021" "Lower" "food web" "Table 2"`; `"Patonai" "Jordán" Danube food web dataset GitHub`; `"e00203" Danube "Supplementary" food web matrix`.
- The complete [EcoBase catalogue](https://ecobase.ecopath.org/index.php?action=base) was opened and searched for Romania, Danube, Black Sea and named-system terms. It contains several whole-Black-Sea models but no Romanian-local or Danube Delta model. Whole-basin models were not cropped into Romanian webs.
- The apparent `49 nodes / 484 interactions` search snippet belongs to an unrelated Lake George paper reproduced on the Danube article page, not to the Danube; it was explicitly discarded.

### figshare / Zenodo / Dryad and other open repositories

- Broad queries: `site:zenodo.org Romania "food web" trophic matrix Danube Carpathian`; `site:datadryad.org Romania "food web" trophic Danube Carpathian`; `"Romania" "food web" site:figshare.com trophic matrix`; `"Romania" "food web" "Dryad" "Zenodo" "figshare" Râşca Movile Danube`; `"Romania" "food web" "Ecological Archives"`.
- Râşca follow-ups: `"Tree community resource economics control soil food web multifunctionality" Romania interaction matrix supplementary data`; `"Tree community resource economics" Henneron 2026 Dryad data food web matrix`; `"Tree community resource economics control soil food web multifunctionality" "Zenodo"`; `"Tree community resource economics control soil food web multifunctionality" "figshare"`; `"Tree community resource economics" "Github" Henneron food web`; `"s41586-026-10455-1" "Data availability"`; `"Tree community resource economics" "Data availability" "31700881"`.
- Figshare API `GET https://api.figshare.com/v2/articles/31700881` confirmed a public CC BY 4.0 RAR (681,198 bytes), file 62751478. The archive was downloaded and listed: 11 files, including `Dataset - Soil food-web fluxes calculation.xlsx` and the matrix/flux R code. The workbook and code were inspected at discovery level.
- Movile follow-ups: `"Movile Cave" "food web" dataset`; `"Movile Cave" "52" "food web" species interactions`; Sarbu/Science and stable-isotope queries listed below. No resolved cave-wide repository matrix was found.
- Dryad's Romanian cave-bear isotope record is paleodiet evidence, not a community feeding matrix. The Brown bear trophic-interaction database found on Zenodo is a single-predator resource, not a Romanian whole-community web.

### Primary literature — Râşca and other terrestrial/soil systems

- Broad queries: `Romania terrestrial food web Carpathian forest soil trophic matrix`; `"Romania" "food web" trophic interactions matrix forest`; `"Romania" "soil food web" "interaction matrix"`; `"Romanian" "food web" "trophic network"`; `"Carpathian" "food web" Romania trophic matrix dataset`; `"Romania" "food web" "energy flux" soil matrix forest`; `"Romania" "food web" "trophic guilds" forest soil empirical matrix`; `"Romanian" "soil food web" trophic interactions beech forest matrix`; `"Romania" "trophic network" forest invertebrates`; `"Romania" "foodweb" ecosystem ecology data`; `"Romania" "grassland" "food web" trophic interactions`.
- Râşca/site queries: `"Tree community resource economics" "Romania" "Retezat" soil food web`; `"Râşca" "food web" "interaction" soil 2026`; `"SoilForEUROPE" Romania site coordinates forest 16 plots`; `"Romania" "SoilForEUROPE" "Fagus" "Quercus" plots`; `"Slătioara" "soil food web" Henneron Romania`; `"Râşca" Romania 47.3 26.05 forest`; `"Romania" "FunDivEUROPE" site location coordinates`; `"Râşca" (Romania)` was corroborated as the mountainous forest site.
- Nematode study queries: `"Patterns of relative magnitudes of soil energy channels" Romania food web matrix`; `"Patterns of relative magnitudes of soil energy channels and their relationships with environmental factors in different ecosystems in Romania"`. The open abstract establishes guild abundance/biomass/metabolic-footprint percentages, not pairwise links.
- The Râşca source supplies local organism/resource biomasses but derives feeding preferences from literature, allometric predator–prey body-mass overlap, protective traits and vertical co-occurrence. It must not be described as a directly observed diet matrix.

### Primary literature — Movile Cave and other subterranean systems

- Queries: `Movile Cave food web trophic network matrix species Romania`; `"Movile Cave" "food web" trophic interactions`; `Romania cave food web trophic matrix Movile invertebrates`; `Sarbu Kane Kinkle 1996 Movile Cave food web stable isotope full text`; `"A chemoautotrophically based groundwater ecosystem" Movile food web figure Sarbu 1996`; `"Movile Cave" "Figure 4" "food web"`; `"Movile Cave" "52" "food web" species interactions`.
- The open Brad et al. review was inspected in full: 52 invertebrates, 37 endemic; 21 aquatic and 31 terrestrial. It gives explicit feeding accounts for microbial grazers, crustaceans, worms, water scorpions, leeches, spiders, beetles and centipedes, and points to the original Sarbu et al. aquatic isotope diagram. It does not print a complete cave-wide matrix.

### Primary literature — rivers, lakes, Delta and coast

- Broad queries: `Romania lake river wetland food web trophic network diet matrix`; `"Danube Delta" "food web" isotope diet interactions Romania`; `"Romania" "river" "food web" trophic interactions community`; `"Danube Delta" food web structure trophic groups matrix Romania fish birds`; `"Danube Delta" "network" "trophic" "adjacency"`; `"Romania" "food web" "Razim" OR "Razelm" OR "Sinoe" trophic`.
- Retezat queries: `"Bacteria and pelagic food webs in pristine alpine lakes" Retezat authors DOI`; `"Retezat Mountains" "food webs" bacteria pelagic nodes links`.
- Delta isotope follow-up: `"Habitat preferences and trophic interactions of the benthic invertebrate communities inhabiting depositional and erosional banks of a meander from Danube Delta (Romania)"`. This is a stable-isotope/community study, not a resolved pairwise web.
- Romanian FCM follow-up: `"Environmental Drivers and Multi-Trophic Assemblages in the Romanian Black Sea: Insights into Food-Web Structure"`. The open paper explicitly builds links from pairwise Pearson correlations; only two correlations are significant. It is not an empirical feeding matrix.
- Miscellaneous exclusion query: `"Romania" "food web" "pollination" excluded trophic network databases` found no additional eligible web.

### Location and citation corroboration

- Crossref API records were opened for `10.1038/s41586-026-10455-1`, `10.3390/d13030128`, `10.1126/science.272.5270.1953`, `10.1016/j.fooweb.2021.e00203`, `10.1071/MF08005`, `10.3390/jmse14080730` and `10.1038/srep17606` to reconcile authors, titles, volumes and pages.
- Movile coordinates were corroborated from the published nematode study record at 43°49.611′N, 28°33.684′E. Râşca coordinates are approximate regional coordinates and require plot-level confirmation before any implementation.

**Documents and records actually inspected:** Web of Life networks CSV; complete Mangal dataset/network APIs; Netzschleuder catalogue API; complete EcoBase catalogue; [Henneron et al. open Nature article](https://pmc.ncbi.nlm.nih.gov/articles/PMC13322958/) and [figshare API/archive](https://doi.org/10.6084/m9.figshare.31700881); [Brad et al. open Movile review](https://www.mdpi.com/1424-2818/13/3/128); [Sarbu et al. Science record](https://www.science.org/doi/10.1126/science.272.5270.1953); [Patonai & Jordán article sections](https://www.sciencedirect.com/science/article/abs/pii/S2352249621000161); [Bănaru & Harmelin-Vivien article record](https://www.publish.csiro.au/mf/mf08005); [Tabarcea et al. open article](https://www.mdpi.com/2077-1312/14/8/730); [Ciobanu et al. PubMed record](https://pubmed.ncbi.nlm.nih.gov/26620189/); [Serpetti et al. whole-Black-Sea model](https://pmc.ncbi.nlm.nih.gov/articles/PMC11734964/); Crossref metadata for the principal DOIs. Discovery-level access is not independent Stage-2 verification.

---

## Tier 1 — build next

None.

## Tier 2 — backlog

### Râşca forest-soil food webs, Romania — `rasca-forest-soil-webs`
- **Biome / Region:** Mountainous temperate forest floor and soil · Râşca/Slătioara–Rarău area, Suceava region, Romania · **Lat/Lng (approx):** 47.3, 26.05 (regional; final pin requires a selected source plot)
- **Source:** Henneron, L., Wardle, D.A., Berg, M.P., Hättenschwiler, S., Bauhus, J., Buscot, F., Coq, S., Decaëns, T., Fromin, N., Ganault, P., Gillespie, L.M., Goldmann, K., Matula, R., Milcu, A., Muys, B., Nahmani, J., Prada-Salcedo, L.D., Scherer-Lorenzen, M., Verheyen, K., Wambsganss, J. & Kardol, P. (2026). Tree community resource economics control soil food web multifunctionality. *Nature* 655(8121):133–140. DOI [10.1038/s41586-026-10455-1](https://doi.org/10.1038/s41586-026-10455-1). Data/code: Henneron et al. (2026), figshare DOI [10.6084/m9.figshare.31700881](https://doi.org/10.6084/m9.figshare.31700881).
- **Data access:** **ASSUMED (strong).** The public RAR was downloaded and inspected. `Dataset - Soil food-web fluxes calculation.xlsx` contains plot metadata, 47 trophic-node definitions, resource/feeding-preference and trait columns, and 47 biomass rows for each of 16 Romanian plots (`ROM01`–`ROM26`, nonconsecutive source ids). The R code multiplies resource-preference, biomass, body-size overlap, protection and vertical-overlap matrices to generate plot-specific weighted feeding matrices and energy fluxes. The code was not executed or independently reconciled link by link in Stage 1.
- **Raw size:** 16 Romanian plots; 47 trophic guilds per plot / links not counted · **Aggregation plan:** choose one source-defined Romanian plot and aggregate 47 guilds into the source's 16 `TrophicGroup` categories: six basal-resource groups plus bacteria, fungi, herbivores, detritivores, microbivores/omnivores and carnivores as defined by the workbook. Do not average all plots, split source guilds with outside knowledge, or select only the most dramatic plot without an explicit ecological rationale.
- **Data type:** weighted model-derived feeding preferences and energy fluxes, based on measured plot biomasses and environmental covariates · **Provenance:** composite/model-assisted empirical synthesis; **not a directly observed local diet matrix**.
- **Hard gates:** peer-reviewed publication and open data/code pass · matrix access is provisionally strong · 47→16 source-defined groups passes richness/layout and gives unusually low aggregation cost · **acceptability of model-reconstructed feeding links remains a provenance decision** · terrestrial-forest biome pass (2 live; Romania empty)
- **Scores:** data 2 · story 2 · geography 3 · cost 3 · recognition 1 = **11**
- **Tier:** 2 (high-curation-risk) · **Notes:** Most practical Romanian lead because all reconstruction inputs and code are open and a 16-node grouping already exists. The story is tree composition and litter/root quality changing brown/green energy channels rather than a charismatic apex-predator cascade. The R header says “six resource and 46 consumer nodes” (52 total), whereas the inspected workbook has 47 numbered nodes (six resources, six microbes and 35 faunal guilds); Stage 2 must reconcile this stale-comment/count discrepancy. If the atlas rejects trait/allometry-generated links, reject this candidate rather than relabelling it empirical.

### Movile Cave chemosynthetic food web, Mangalia, Romania — `movile-cave-chemosynthetic`
- **Biome / Region:** Isolated sulfidic groundwater cave with aquatic and terrestrial compartments · Movile Cave, Mangalia, Constanța County · **Lat/Lng (approx):** 43.82685, 28.5614
- **Source:** Brad, T., Iepure, S. & Sarbu, S.M. (2021). The Chemoautotrophically Based Movile Cave Groundwater Ecosystem, a Hotspot of Subterranean Biodiversity. *Diversity* 13(3):128. DOI [10.3390/d13030128](https://doi.org/10.3390/d13030128). Original isotope/web study: Sarbu, S.M., Kane, T.C. & Kinkle, B.K. (1996). A Chemoautotrophically Based Cave Ecosystem. *Science* 272(5270):1953–1955. DOI [10.1126/science.272.5270.1953](https://doi.org/10.1126/science.272.5270.1953).
- **Data access:** **ASSUMED, composite-only and high risk.** The open review was inspected in full. Tables 2–3 enumerate the invertebrates and the text gives explicit per-taxon feeding observations, including microbial grazers, predator prey and top predators. It also states that Sarbu et al. supplied the first aquatic food-web diagram. No complete cave-wide matrix or repository deposit was found, and the original diagram was not obtained. Stage 2 must retrieve and reconcile that diagram with the review rather than treating the review narrative as a finished adjacency matrix.
- **Raw size:** 52 invertebrate species (21 aquatic, 31 terrestrial; 37 endemic), plus microbial biofilm/bacterioplankton and other basal groups / links not counted · **Aggregation plan:** → ~20–24 nodes by preserving source-resolved flagship predators such as *Cryptops speleorex*, *Nepa anophthalma* and *Haemopis caeca*, and pooling other taxa only where the review supplies equivalent feeding roles. Keep aquatic and terrestrial pathways connected only through explicitly documented links; do not infer every unlisted grazer–predator pair.
- **Data type:** qualitative feeding observations plus stable-isotope evidence · **Provenance:** composite empirical synthesis from local observations, isotope studies and taxonomic literature.
- **Hard gates:** peer-reviewed sources and explicit trophic structure pass · natural taxonomic/functional aggregation is plausible but incomplete link coverage makes it high risk · **single-matrix access is not established; only a source-by-source composite path is provisionally open** · subterranean biome/geography pass
- **Scores:** data 2 · story 3 · geography 3 · cost 1 · recognition 2 = **11**
- **Tier:** 2 (high-curation-risk) · **Notes:** Exceptional hero story: chemosynthetic sulfur- and methane-oxidizing microbes support endemic cave consumers without sunlight, with blind water scorpions, leeches, spiders and the “king of the cave” centipede above them. This is not yet a build-ready dataset. Stage 2 should reject it if the original diagram and review cannot support a coherent 15–25-node web without substantial inference. Do not pad richness using microbial metagenomic co-occurrence or import feeding links from other sulfidic caves.

---

## Appendix — recorded, not planned under current gates

### Lower Danube literature-derived food web, transboundary including Romania — `lower-danube-literature-web`
- **Biome / Region:** Large lowland river and connected floodplain/Delta · Lower Danube from near the Iron Gate to Sulina, including Romanian and other transboundary reaches · **Lat/Lng (approx):** 45.2, 28.8 (delta-endpoint pin only; the source scope is the whole Lower Danube)
- **Source:** Patonai, K. & Jordán, F. (2021). Integrating trophic data from the literature: The Danube River food web. *Food Webs* 28:e00203. DOI [10.1016/j.fooweb.2021.e00203](https://doi.org/10.1016/j.fooweb.2021.e00203).
- **Data access:** **ASSUMED (weak).** Accessible article sections confirm separate Upper/Middle/Lower regional networks derived from 37 publications, a master network and five taxonomic aggregation stages. No full Lower Danube matrix or public deposit was obtained; the direct full-page request later hit publisher blocking. Exact Lower Danube node/link counts were not guessed.
- **Raw size:** Lower regional network, size not established / links not counted · **Aggregation plan:** use the authors' regional network and documented T1–T5 aggregation rather than filtering the whole-Danube master web ad hoc. Preserve the transboundary Lower Danube scope and do not equate it with a Delta-only empirical web.
- **Data type:** qualitative literature-derived links · **Provenance:** composite literature synthesis.
- **Hard gates:** citable source and trophic structure pass · regional matrix access and exact richness remain unresolved · **freshwater saturation fail (3 live)** · broad transboundary scope must remain explicit
- **Scores:** data 2 · story 3 · geography 2 · cost 2 · recognition 3 = **12**
- **Tier:** appendix · **Notes:** Sturgeon, pikeperch, invasive species and river–Delta connectivity offer strong narrative material, but the score cannot override saturation and unresolved matrix access. The 49-node/484-link Lake George values appearing in page snippets are unrelated and must never be attached to this candidate.

### Retezat alpine-lake pelagic microbial webs, Romania — `retezat-pelagic-microbial`
- **Biome / Region:** Pristine high-mountain lake pelagic/microbial communities · Retezat Mountains · **Lat/Lng (approx):** 45.35, 22.85 (regional only)
- **Source:** Straškrábová, V. et al. (2006). Bacteria and pelagic food webs in pristine alpine lakes (Retezat Mountains, Romania). *Transylvanian Review of Systematical and Ecological Research*. [Discovery record](https://www.researchgate.net/publication/272750735_Bacteria_and_pelagic_food_webs_in_pristine_alpine_lakes_Retezat_Mountains_Romania). Full author list, volume/pages and a primary open copy were not recovered in this sweep.
- **Data access:** **INACCESSIBLE as a resolved matrix.** Food-web figures/tables are referenced by discovery records, but no complete consumer–resource matrix or repository deposit was obtained. No node/link count is inferred from those snippets.
- **Raw size:** multi-lake pelagic study; resolved matrix size unknown · **Aggregation plan:** none defensible until the original web and its taxonomic scope are retrieved.
- **Data type:** likely qualitative/process-based microbial food-web evidence; exact edge representation unconfirmed · **Provenance:** empirical field study, subject to source retrieval.
- **Hard gates:** publication record exists · **matrix access fail** · microbial/pelagic-only scope is narrower than a whole-lake web · **freshwater saturation fail**
- **Scores:** data 2 · story 2 · geography 2 · cost 1 · recognition 2 = **9**
- **Tier:** appendix · **Notes:** Retezat's fishless lakes and introduced-fish story are useful context, but introduced-fish papers cannot be used to add edges to an unseen microbial web. Revisit only with the original full paper and a resolved matrix.

## Rejected in sweep

### NW Black Sea pelagic-fish diets and isotopes — `nw-black-sea-pelagic-fish`
Bănaru, D. & Harmelin-Vivien, M. (2009). Trophic links and riverine effects on food webs of pelagic fish of the north-western Black Sea. *Marine and Freshwater Research* 60(6):529–540. DOI [10.1071/MF08005](https://doi.org/10.1071/MF08005). The study resolves diets and isotope variation for sprat, anchovy and horse mackerel across size, season and distance from the Danube. It is a valuable three-predator subweb, not a complete local community matrix; marine is saturated. Do not combine it with unrelated Black Sea Ecopath diets and call the result Romanian-local.

### Romanian Black Sea correlation-based fuzzy cognitive map — `romanian-black-sea-fcm`
Tabarcea, C., Bisinicu, E., Harcota, G.-E., Pantea, E.-D., Totoiu, A., Filimon, A., Abaza, V. & Lazar, L. (2026). Environmental Drivers and Multi-Trophic Assemblages in the Romanian Black Sea: Insights into Food-Web Structure. *Journal of Marine Science and Engineering* 14(8):730. DOI [10.3390/jmse14080730](https://doi.org/10.3390/jmse14080730). Six broad biotic components are linked using Pearson correlations and partial correlations, not feeding observations; only two links are statistically significant. Positive/negative statistical association is not prey→predator direction. Richness, resolved-edge and marine-saturation gates fail.

### Romanian nematode energy-channel summaries — `romanian-soil-nematode-channels`
Ciobanu, M., Popovici, I., Zhao, J. & Stoica, I.-A. (2015). Patterns of relative magnitudes of soil energy channels and their relationships with environmental factors in different ecosystems in Romania. *Scientific Reports* 5:17606. DOI [10.1038/srep17606](https://doi.org/10.1038/srep17606). The paper compares herbivorous, bacterivorous and fungivorous nematode abundance, biomass and metabolic footprints across ecosystems and soil depths. These are guild/channel summaries, not consumer–resource edges; they cannot be expanded into a whole soil web.

### Danube Delta meander-bank benthic isotope study — `danube-delta-benthic-isotopes`
Pacioglu, O. et al. (2022). Habitat preferences and trophic interactions of the benthic invertebrate communities inhabiting depositional and erosional banks of a meander from Danube Delta (Romania). *Global Ecology and Conservation*. [Article record](https://www.sciencedirect.com/science/article/pii/S2351989422002153). The study uses community composition and stable isotopes to compare depositional and erosional banks. Isotope niche width and basal-source differences do not resolve pairwise consumer–prey links. It is also a benthic subweb and freshwater is saturated; no composite was assembled from separate diet papers.
