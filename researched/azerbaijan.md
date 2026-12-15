# Region: Azerbaijan — Caucasus terrestrial mosaic, inland waters & Caspian coast
**Researched:** 2026-12-05 · **Status:** complete (Stage 1 — awaiting independent verification)

**Scope:** Azerbaijan as one country-scale target, including the Greater and Lesser Caucasus, Talysh/Hyrcanian systems, Nakhchivan, Kura–Aras rivers and reservoirs, inland lakes and wetlands, and the Azerbaijani Caspian coast. Whole-Caspian models are retained only as explicitly transboundary candidates; models confined to Iranian or other countries' waters are not relabelled as Azerbaijani. Country-scale scope follows the existing Turkey, Germany, Ireland, Netherlands, Poland, Saudi Arabia and Spain sweeps. Pollination-only and host–parasite/parasitoid-only networks are outside the current product surface.

**Previous records:** No Azerbaijan file or candidate was present in `researched/`, `researched/notbuildable/`, `verified/`, `implemented/` or the sweep ledger. The earlier Asia sweep recorded only “Caspian Sea — no dedicated Ecopath model surfaced” in `implemented/researched/asia-research.md`; that was a lead, not an Azerbaijan candidate. No verified or implemented columns were changed.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: estuary 10, marine 8, freshwater 3 and grassland 3 (all saturated), terrestrial-forest 2, wetland 1 and desert 1. No Azerbaijani, Caucasus or Caspian web is live. Conventional marine and freshwater candidates are therefore appendix-only even when a matrix exists. A source-honest terrestrial web remains eligible.

**Outcome:** buildable only through one backlog/high-curation-risk route — no Tier 1 and one Tier 2 candidate, `azerbaijan-tetrapod-metaweb`. The 2026 European local-food-web analysis explicitly includes Azerbaijan and supplies a route from the published TETRA-EU potential-interaction matrix to spatially filtered local webs. This is not a locally observed community matrix. One whole-Caspian qualitative loop-analysis web is appendix-only because it has 11 compartments and marine is saturated. Six other leads were rejected for out-of-scope geography, missing whole-web matrices, partial-consumer scope or interaction type.

**Access terminology:** `ASSUMED` means a citable source and concrete matrix location were found, but the matrix was not independently curated or reconciled with the primary publication in Stage 1. `INACCESSIBLE` means the required node/edge data were not obtained. Neither label is Stage-2 verification. Public pages, APIs and papers inspected at discovery level do not change the Stage-1 `ASSUMED` label.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. “Matrix” means the node/link, feeding-preference, flow or diet data needed for curation, not merely a food-web figure, isotope series, trophic-level estimate or species-abundance table. A numerical score never overrides a hard-gate failure.

| Candidate id | Ecosystem | Biome | Raw size | Data access | Scores | Total | Tier / decisive gate |
|---|---|---|---:|---|---|---:|---|
| `azerbaijan-tetrapod-metaweb` | Azerbaijani terrestrial tetrapod subset of the extended European local potential webs | Caucasus forest–steppe/shrub/grassland mosaic | 1,151 taxa in TETRA-EU; 1,136 interacting species and 46 groups in derived analysis; Azerbaijan subset not counted | ASSUMED; Dryad/Zenodo adjacency and group files located; spatial filtering required | 2, 3, 3, 1, 2 | 11 | **2 — high-curation-risk; potential/nonlocal links** |
| `caspian-loop-analysis` | Whole Caspian Sea qualitative loop-analysis food web | Transboundary brackish marine/inland sea | 11 compartments; eight alternative matrices | ASSUMED strong; open paper Fig. 1 and Supporting Appendix C identified | 2, 3, 2, 1, 2 | 10 | Appendix — richness + marine saturation + whole-basin scope |
| `iranian-caspian-ecopath` | Iranian southern Caspian coastal Ecopath model | Coastal marine; outside Azerbaijan scope | 25 species/groups in conference abstract | INACCESSIBLE numerical matrix; abstract only | — | — | **Rejected — out of scope + conference-only lead + matrix access + marine saturation** |
| `mingachevir-varvara-crayfish` | Mingachevir and Varvara reservoir crayfish diet subweb | Freshwater reservoir | One focal consumer with age/biotope diets and general predator statements | INACCESSIBLE whole-web matrix; open paper inspected | — | — | **Rejected — single-consumer subweb + freshwater saturation** |
| `kura-aras-aquatic-web` | Kura–Aras rivers, floodplains and reservoirs | Freshwater river/wetland | Inventories and selected-species studies; no resolved web size | INACCESSIBLE community matrix | — | — | **Rejected — no resolved whole web + freshwater saturation** |
| `azerbaijan-wetland-webs` | Aggol, Sarysu, Kyzylagaj and other inland/coastal wetlands | Wetland/freshwater | Bird, fish, plankton and benthos inventories; no resolved web size | INACCESSIBLE community matrix | — | — | **Rejected — no resolved whole web; unsaturated wetland label cannot replace edges** |
| `azerbaijan-terrestrial-field-web` | Caucasus, Talysh/Hyrcanian, steppe, desert and soil field systems | Terrestrial mosaic | Species ecology, inventories and selected trophic accounts; no resolved web size | INACCESSIBLE local observed matrix | — | — | **Rejected — no resolved field web; only the separate metaweb route remains** |
| `azerbaijan-aphelinid-web` | Azerbaijan aphelinid parasitoid–host network | Agricultural/natural terrestrial host–parasitoid surface | 62 parasitoid species with host lists | ASSUMED for host–parasitoid links; Table 1 inspected, but not a food-web matrix | — | — | **Rejected — host–parasitoid-only surface + no producer-to-predator community web** |

## Sweep log

Searches were run 2026-12-05. Query strings below are recorded verbatim. A zero-hit result means that no resolved Azerbaijani community matrix surfaced; it does not prove that a database has no Azerbaijani taxon records. Direct APIs, archives and document probes are logged separately from web queries.

### Web of Life

- Web queries: `site:web-of-life.es "Caspian" food web`; `site:mangal.io Azerbaijan food web Caspian` (the latter also served as a Mangal web query). No Azerbaijan/Caspian result surfaced.
- Direct food-web API: `GET https://www.web-of-life.es/get_networks.php?interaction_type=FoodWebs` → 16,613 interaction rows. Full JSON text searches for `Azerbaijan`, `Caspian`, `Kura`, `Mingachevir` and `Caucasus` each returned zero. The rows use generic network ids, so the search is not treated as proof of geographic absence without location metadata.

### GloBI

- Web queries: `site:globalbioticinteractions.org Azerbaijan Caspian food web`; `site:depot.globalbioticinteractions.org Azerbaijan trophic interactions food web`; `GloBI Azerbaijan eats interactions Caspian`; `site:globalbioticinteractions.org "TETRA-EU"`.
- The [GloBI data documentation](https://www.globalbioticinteractions.org/data) was inspected. Search results included isolated taxon-interaction pages and TETRA-EU, not a bounded Azerbaijani community matrix. TETRA-EU's underlying Dryad publication remains the source to verify; GloBI is not an independent local-web citation.

### Mangal

- Web queries: `site:mangal.io Azerbaijan food web Caspian`; `"Azerbaijan" "food web" "Mangal"`; `"Caspian" site:mangal.io/api/v2/network` → no relevant result.
- Direct full catalogue: `GET https://mangal.io/api/v2/network?count=1000&page=0` and `...&page=1` → all 1,487 networks. Full-record searches for `Azerbaijan`, `Caspian`, `Kura`, `Mingachevir`, `Caucasus` and `Absheron` returned zero. `Aras` produced substring false positives such as `varassin`, not Aras River records.
- Direct spatial screen of point geometries for 44–52°E, 38–42.5°N found networks 1035, 1050 and 1012. All are `hadfield_2014` dataset 72 host–flea networks, not food webs; they are outside the current product surface. Null-geometry records were covered by the full-text search.

### Netzschleuder

- Web query: `site:networks.skewed.de Caspian food web Azerbaijan` → no result.
- The [complete catalogue](https://networks.skewed.de/) was downloaded as text (1,674,331 characters) and searched for `Azerbaijan`, `Caspian`, `Kura`, `Mingachevir`, `Caucasus` and `Absheron`; all counts were zero. Generic GloBI/Mangal mirrors were not treated as independent candidates.

### Ecopath / EcoBase publications and aquatic models

- Broad queries: `Caspian Sea Ecopath model diet matrix trophic model`; `Mingachevir reservoir food web trophic Azerbaijan Ecopath`; `"Caspian Sea" "Ecopath"`; `"Caspian Sea" "food web model" trophic`; `site:ecobase.ecopath.org Caspian Sea model`; `"Caspian Sea" "Ecopath parameters" ecosystem`; `"Caspian Sea" "trophic model" fishbase`; `"Caspian Sea" "Ecopath" ecosystem model sturgeon kilka`; `"Caspian Sea" "mass-balance" trophic model`; `"Caspian Sea" "food web" matrix`; `"Caspian Sea" "trophic network" model`.
- Project/model queries: `"Caspian Sea" "ecological pathway model"`; `Caspian Sea Ecopath CEP ecosystem based management aquatic bioresources model`; `"Caspian Sea" "Ecopath" "Azerbaijan" model`; `site:archive.iwlearn.org/caspianenvironment.org Ecopath Caspian model report`; `"Azerbaijan" "Ecopath" -Caspian`; `"Mingechevir" Ecopath model`; `"Mingəçevir" "trophic" reservoir`.
- Named Iranian lead: `"Marine Food Web Dynamics of Small-Sized Pelagic Fish in the Caspian Sea"`; `"Caspian Sea" Vahabnezhad food web dynamics model`; `"Food web structure and small pelagic fish interactions" Caspian Ecopath groups`; `"Marine food web dynamics" Caspian 2017 Vahabnezhad Ecopath functional groups`; `"A mass-balance Ecopath model of coastal areas in the Caspian Sea"`.
- Conference lineage: `"Caspian Sea ecosystem" "Ecopath 30 years"`; `"Caspian Sea ecosystem" "p. 60-62" Ecopath`; `"Caspian Sea" "Ecopath 30 Years Conference"`; `"Caspian Sea ecosystem" "Steenbeek" "Piroddi"`.
- The complete [EcoBase catalogue](https://ecobase.ecopath.org/index.php?action=base) was downloaded (368,755 characters) and searched for `Azerbaijan`, `Caspian`, `Kura`, `Mingachevir`, `Caucasus`, `Absheron` and `Varvara`; all counts were zero. The [Caspian GEF project record](https://iwlearn.net/iw-projects/3620) confirms an ecosystem-based-management programme involving all five littoral states, but is not itself a model or diet matrix.
- The open PICES 2017 book of abstracts was inspected. It explicitly locates the 25-species Ecopath model in **Iranian waters**, supplies selected results, and prints no diet matrix. It is not an Azerbaijani candidate.

### figshare / Zenodo / Dryad

- Broad queries: `site:zenodo.org Azerbaijan "food web" OR "trophic network"`; `site:figshare.com Azerbaijan "food web" OR "trophic"`; `site:datadryad.org Azerbaijan "food web" OR "trophic"`.
- Tetrapod follow-up: `Azerbaijan tetrapod food web local networks TETRA-EU`; `"Contrasting Roles of Threatened and Non-threatened Species in European Food Webs"`; `"Contrasting Roles" "Azerbaijan" local food webs grid cells`; `"Tetra-EU" Azerbaijan local food webs`; `Galiana 2021 local European potential food webs dataset grid Azerbaijan`; `"Azerbaijan" "local potential food webs"`; `"TETRA-EU 1.0" 1151 1136 links 46000`.
- Citation follow-up: `"The spatial scaling of food web structure across European biogeographical regions" DOI`; `Galiana 2021 local potential food webs 10 x 10 km Europe DOI`; `"Contrasting Roles of Threatened and Non-Threatened Species" e70133 authors 2026`.
- The [2026 paper's figshare deposit](https://figshare.com/articles/online_resource/The_Role_of_Threatened_Species_in_Food_Web_Structure_Across_Europe/27969351) explicitly includes Azerbaijan. Its API lists raster/shapefile outputs and code, not a single ready-made Azerbaijan adjacency file. The linked [code repository](https://github.com/FMestre1/red_listed_networks) describes local-web construction from TETRA-EU and species distributions.
- [TETRA-EU Dryad 10.5061/dryad.jm63xsj7b](https://datadryad.org/dataset/doi:10.5061/dryad.jm63xsj7b), [O'Connor et al. Zenodo 4308658](https://zenodo.org/records/4308658) and [Dryad 10.5061/dryad.bcc2fqz79](https://datadryad.org/dataset/doi:10.5061/dryad.bcc2fqz79) locate the adult potential-predation adjacency, species ids and 46-group classification. `Metaweb_adults.csv` is explicitly a binary potential predator×prey matrix. No additional Azerbaijani community-matrix deposit surfaced.
- Zenodo also hosts Azerbaijani aphelinid host–parasitoid papers. Those deposits do not become whole food webs merely because host lists are tabulated.

### Primary literature — Caspian and coastal systems

- Broad queries: `Azerbaijan "food web" trophic network ecosystem`; `Azerbaijan Caspian Sea food web trophic interactions`; `Azerbaijan Caspian food web "Mamedov" kilka sturgeon seal`; `"Azerbaijan" "food-web" ecology`; `"Azerbaijan" "trophic interactions" ecosystem food`; `"Azerbaijan" "diet matrix" food web`.
- Loop-analysis follow-up: `"The decline of kilkas, sturgeons and seals in the Caspian Sea" network species`; `"Loop analysis model of the Caspian Sea ecosystem"`; `"Caspian Sea" Bodini Scotti "trophic network" 2024`.
- Invasion/process follow-up: `"Caspian Sea" "food web model" trophic`; `"Caspian Sea" "food web" matrix`; `Azerbaijan Caspian Sea food web trophic interactions`. The open Roohi et al. southern-Caspian time-series paper documents *Mnemiopsis*, mesozooplankton and kilka changes but no resolved community edge matrix. It is supporting narrative evidence, not a candidate matrix.
- The complete open [Bodini et al. 2024 paper](https://doi.org/10.1016/j.marpolbul.2024.116091) was inspected as PDF text. Fig. 1 defines 11 compartments and points to eight alternative signed community matrices in Supporting Appendix C. The comb jelly is treated as a press driver, not as an extra interactive node in the main compartment list.

### Primary literature — rivers, lakes, reservoirs and wetlands

- Broad queries: `Kura River Azerbaijan food web trophic network stable isotope`; `Mingachevir reservoir food web trophic Azerbaijan Ecopath`; `"Azerbaijan" "food web" reservoir lake`; `"Azerbaijan" "food web structure" lake`; `"Azerbaijan" "stable isotope" aquatic food web`; `"Kura" "food web" Azerbaijan fish`; `"Aggol" "food web" Azerbaijan`; `Azerbaijan wetland food web Kizil Agach trophic network`.
- Named-water follow-up: `"Mingachevir" "food web" trophic`; `"Varvara reservoir" "food web"`; `"Kizilagaj" "food web" trophic`; `"Kyzylagaj" "food web"`; `Azerbaijan lake food web "Mingachevir" diet composition fish zooplankton`.
- Crayfish follow-up: `"Ecological peculiarities and food spectrum research" Gulieva DOI`.
- The complete open Gulieva & Gulieva paper was inspected. It reports crayfish ontogeny, biotope/age-dependent diet percentages and general predator statements. It does not resolve a reservoir community matrix. Zooplankton, macroinvertebrate, fish-parasite, hydrological and conservation studies found for Mingachevir, Varvara, Kura–Aras, Aggol and other wetlands are likewise not whole-web edge data.

### Primary literature — terrestrial, forest, steppe and soil systems

- Broad queries: `Caucasus Azerbaijan terrestrial food web trophic network soil`; `Azerbaijan Hirkan forest food web trophic interactions`; `"Azerbaijan" "soil food web"`; `"Azerbaijan" "trophic network" ecology`; `"Caucasus" "food web" trophic network Azerbaijan`; `"Hyrcanian" "food web"`.
- Parasitoid follow-up: `"The trophic links of Aphelinids" Azerbaijan authors journal`; `"The trophic relationship of afelinides" Azerbaijan`.
- No locally observed Caucasus/Hyrcanian/steppe/desert/soil community matrix surfaced. The [Mustafayeva host table](https://cyberleninka.ru/article/n/the-trophic-relationship-of-afelinides-hymenoptera-aphelinidae-in-azerbaijan) is a genuine resolved host–parasitoid list, but it is a different interaction surface and lacks the producer-to-predator community structure required here.

### Russian and Azerbaijani language cross-checks

- Russian queries: `Азербайджан "пищевая сеть" экосистема`; `Азербайджан "трофическая сеть"`; `Каспийское море "трофическая сеть" модель`; `Мингечаурское водохранилище "пищевая сеть"`; `Мингечаурское водохранилище "трофическая" структура`.
- Azerbaijani/Turkish queries: `Azərbaycan "qida şəbəkəsi" ekosistem`; `Azərbaycan "trofik şəbəkə"`; `Xəzər dənizi "qida şəbəkəsi"`; `"Azerbaycan" "besin ağı" ekosistem`.
- Results were textbooks, species ecology, trophic-guild inventories and general Caspian accounts, not an additional resolved Azerbaijani matrix.

**Documents and records actually inspected:** Web of Life food-web JSON; GloBI data documentation; complete Mangal network catalogue and spatial records; complete Netzschleuder catalogue text; complete EcoBase catalogue; Caspian GEF project record; PICES 2017 abstract book; Bodini et al. 2024 open PDF; Roohi et al. southern-Caspian full text; Gulieva & Gulieva 2021 open PDF; Mustafayeva 2015 full text/table; Mestre et al. figshare record/API and GitHub code description; TETRA-EU Dryad record; O'Connor et al. Zenodo/Dryad records; Galiana et al. 2021 open methods. Discovery-level access is not independent Stage-2 verification.

---

## Tier 1 — build next

None.

## Tier 2 — backlog

### Azerbaijani terrestrial tetrapod metaweb — `azerbaijan-tetrapod-metaweb`
- **Biome / Region:** Caucasus forest–steppe/shrub/grassland terrestrial mosaic · Azerbaijan, with the final extent restricted to a source-defined ecoregion or spatially coherent set of local cells · **Lat/Lng (approx):** 40.3, 47.7 (country centroid only; final pin requires the selected source-defined extent)
- **Source:** Mestre, F., Galiana, N., Bastazini, V.A.G., González-del-Pliego, P. & Araújo, M.B. (2026). Contrasting Roles of Threatened and Non-Threatened Species in European Food Webs. *Diversity and Distributions* 32:e70133. DOI [10.1111/ddi.70133](https://doi.org/10.1111/ddi.70133); data [figshare 27969351](https://doi.org/10.6084/m9.figshare.27969351.v5). Underlying metaweb: Maiorano, L., Montemaggiori, A., Ficetola, G.F., O'Connor, L.M.J. & Thuiller, W. (2020). TETRA-EU 1.0: A species-level trophic metaweb of European tetrapods. *Global Ecology and Biogeography* 29:1452–1457. DOI [10.1111/geb.13138](https://doi.org/10.1111/geb.13138); data DOI [10.5061/dryad.jm63xsj7b](https://doi.org/10.5061/dryad.jm63xsj7b). Derived grouping: O'Connor, L.M.J. et al. (2020). Unveiling the food webs of tetrapods across Europe through the prism of the Eltonian niche. *Journal of Biogeography* 47(1):181–192. DOI [10.1111/jbi.13773](https://doi.org/10.1111/jbi.13773); [Zenodo 4308658](https://doi.org/10.5281/zenodo.4308658). Local-web method lineage: Galiana, N. et al. (2021). *Ecography* 44(5):653–664. DOI [10.1111/ecog.05229](https://doi.org/10.1111/ecog.05229).
- **Data access:** **ASSUMED.** The 2026 figshare record explicitly extends the local potential-web analysis to Azerbaijan. TETRA-EU supplies the literature-derived interaction files; Zenodo describes `Metaweb_adults.csv`, `Spp_Id.txt` and `SBMgroups_spp.csv` (46 trophic groups). The matrices were not independently downloaded, geographically filtered or reconciled link by link in Stage 1. Figshare's listed files are outputs/code rather than a ready-made Azerbaijan matrix.
- **Raw size:** 1,151 tetrapod taxa in TETRA-EU (288 mammals, 509 breeding birds, 250 reptiles, 104 amphibians); 1,136 interacting species in the derived analysis; Galiana's method lineage reports 67,201 potential links among 1,140 species in its version · **Aggregation plan:** select one source-supported Azerbaijani ecoregion or coherent set of local grid cells using the source distribution layer, retain its local species pool, use the published 46-group classification, and merge only within those groups to ~20–24 nodes while retaining source-resolved flagship predators and principal prey. Do not select charismatic species from the whole European pool, infer new edges, or treat range overlap as a feeding observation.
- **Data type:** qualitative binary potential interactions · **Provenance:** composite literature/expert metaweb plus range-based geographic filtering; **not an empirical local food web**.
- **Hard gates:** peer-reviewed publications and concrete matrix locations pass at Stage-1 `ASSUMED` · aggregation plausible only through published spatial/group layers and remains high risk · explicit predator–prey structure present, but the treatment of plants, invertebrates, fish and detritus as external resources for “basal” tetrapods requires a Stage-2 trophic-layout decision · terrestrial biome pass (2 live; Azerbaijan empty)
- **Scores:** data 2 · story 3 · geography 3 · cost 1 · recognition 2 = **11**
- **Tier:** 2 (high-curation-risk) · **Notes:** The only unsaturated-biome lead with an actual underlying adjacency matrix. Caucasus predators and threatened tetrapods offer a potential cascade narrative, but no local field study validates the full subweb. Stage 2 must first decide whether a clearly labelled potential-link metaweb is acceptable, then demonstrate that one source-defined Azerbaijani extent yields a coherent 15–25-node web with honest basal resources. If either fails, park Azerbaijan rather than manufacturing a local empirical web.

---

## Appendix — recorded, not planned under current gates

### Whole Caspian Sea qualitative loop-analysis web, transboundary including Azerbaijan — `caspian-loop-analysis`
- **Biome / Region:** Brackish inland sea/marine basin · whole Caspian Sea, not Azerbaijan's sector alone · **Lat/Lng (approx):** 42.0, 51.0 (basin centroid, not a national pin)
- **Source:** Bodini, A., Pereira, D. & Scotti, M. (2024). The decline of kilkas, sturgeons and seals in the Caspian Sea: The potential of qualitative loop analysis for the cumulative assessment of multiple drivers of stress. *Marine Pollution Bulletin* 200:116091. DOI [10.1016/j.marpolbul.2024.116091](https://doi.org/10.1016/j.marpolbul.2024.116091). Open [institutional PDF](https://air.unipr.it/retrieve/c3024f99-294a-4393-ba51-db13854ef19b/main2.pdf).
- **Data access:** **ASSUMED (strong).** The open paper prints the main network/community matrix in Fig. 1 and states that all eight graph structures and community matrices are in Supporting Appendix C. The supplementary matrices were not independently transcribed.
- **Raw size:** 11 compartments: inorganic nutrients, phytoplankton, benthic algae, microbial loop, zooplankton, benthic invertebrates, kilkas, benthic fish, predatory fish, sturgeons and Caspian seals; three uncertain links generate eight scenarios · **Aggregation plan:** none that honestly reaches 15 nodes. Do not split the authors' trophospecies or add *Mnemiopsis* as a twelfth interactive compartment when the source uses it as a press driver.
- **Data type:** qualitative signed community matrices; not diet weights · **Provenance:** composite literature-derived whole-basin model for the 1990–2010 analysis.
- **Hard gates:** citable open paper and matrix location pass · **15-node richness fail** · trophic structure pass · **marine saturation fail (8 live)** · whole-basin/transboundary scope must remain explicit
- **Scores:** data 2 · story 3 · geography 2 · cost 1 · recognition 2 = **10**
- **Tier:** appendix · **Notes:** Exceptional kilka–sturgeon–Caspian-seal decline story with invasion, fishing, disease and nutrient stressors. That narrative cannot override the small, coarse model and marine gate. Do not crop this into an Azerbaijani-sector web or convert stressor links into feeding edges.

---

## Rejected in sweep

### Iranian southern Caspian coastal Ecopath model — `iranian-caspian-ecopath`
Vahabnezhad, A., Kaymaram, F., Parafkandeh, F. & Daryanabard, G. (2017). Food web structure and small pelagic fish interactions in the Caspian Sea ecosystem, Iranian waters. In *PICES International Symposium 2017: Drivers of dynamics of small pelagic fish resources*, abstract S3-11440, p. 103. [Abstract book](https://meetings.pices.int/publications/book-of-abstracts/2017-Pelagics-Book-of-Abstracts.pdf). The abstract reports a 25-species mass-balance model and dietary information, but prints no matrix and explicitly concerns Iranian coastal waters. No EcoBase record or accessible numerical model was found. It is out of Azerbaijan's scope, grey-literature-only at this stage, and additionally blocked by marine saturation.

### Mingachevir and Varvara reservoir crayfish diet subweb — `mingachevir-varvara-crayfish`
Gulieva, F.R. & Gulieva, L.V. (2021). Ecological peculiarities and food spectrum research of non-fish water products in Mingachavir and Varvara reservoirs in Azerbaijan. *Caspian Journal of Environmental Sciences* 19(4):723–729. DOI [10.22124/cjes.2021.5146](https://doi.org/10.22124/cjes.2021.5146). The open paper provides one consumer's age/biotope diet spectra and general predator examples, not a reservoir-wide consumer×resource matrix. Combining these with plankton and fish inventories would create a synthetic web; freshwater is also saturated.

### Kura–Aras rivers, floodplains and reservoirs — `kura-aras-aquatic-web`
Searches found hydrology, fish biodiversity, fisheries, parasites, macroinvertebrates and selected-species diet accounts, but no resolved river/floodplain community matrix. The Kura's transboundary reach and sturgeon story do not justify connecting isolated taxa and diets into a new web. Freshwater saturation is an additional gate.

### Azerbaijani inland and coastal wetlands — `azerbaijan-wetland-webs`
Aggol, Sarysu, Kyzylagaj and related systems yielded conservation, bird, fish, plankton and benthos inventories rather than resolved food-web edges. Wetland is unsaturated, but relabelling a freshwater assemblage as a wetland cannot substitute for a matrix. Revisit only if a published local consumer–resource matrix is located.

### Azerbaijani terrestrial field systems — `azerbaijan-terrestrial-field-web`
Caucasus, Talysh/Hyrcanian, steppe, semi-desert, desert and soil searches returned species ecology, trophic-guild accounts and inventories, not a resolved local community web. The Tier-2 metaweb is a separate, explicitly modelled/potential-link route and must not be presented as field validation of these systems.

### Azerbaijan aphelinid parasitoid–host network — `azerbaijan-aphelinid-web`
Mustafayeva, G.A. (2015). The trophic relationship of afelinides (Hymenoptera, Aphelinidae) in Azerbaijan. *European Science Review* 1–2:3–7. [Open text](https://cyberleninka.ru/article/n/the-trophic-relationship-of-afelinides-hymenoptera-aphelinidae-in-azerbaijan). Table 1 lists 62 parasitoid species and their phytophage hosts. This is a host–parasitoid network outside the current product surface, not a producer-to-apex food web; host plants and higher predators are not resolved into a community matrix.

## Recommendation

Send only `azerbaijan-tetrapod-metaweb` to independent verification. Verification should decide the potential-link provenance gate before investing in curation, locate the exact Azerbaijani spatial cells/ecoregion in the source workflow, and test whether the published groups produce a coherent 15–25-node web. Keep the whole-Caspian loop model as appendix only. Do not promote the Iranian Ecopath abstract, isolated reservoir diets, wetland inventories or parasitoid–host lists into substitute local food webs.
