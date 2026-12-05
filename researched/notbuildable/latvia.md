# Region: Latvia — terrestrial, freshwater, wetland and coastal Baltic systems
**Researched:** 2026-12-05 · **Status:** complete (Stage 1 — NOT BUILDABLE under current gates; parked)

**Scope:** Latvia as one country-scale target, including forests, forest-floor and soil systems, raised bogs, inland lakes and rivers, and locally bounded Latvian Baltic coastal webs. Country-scale scope is consistent with the earlier Finland, Poland, Germany, Ireland and Netherlands sweeps. Whole-Baltic models already in the ledger were not relabeled as Latvian. Gulf of Riga models were retained only where the source explicitly identifies the gulf or its Latvian coast. European or global metawebs were not treated as local Latvian community webs. Pollination-only and host–parasitoid-only networks are outside the current product surface.

**Previous records:** No Latvia file or candidate was present in `researched/`, `researched/notbuildable/`, `verified/`, `implemented/` or the sweep ledger. Existing whole-Baltic and European candidates were not re-scored, and no verified or implemented columns were changed.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: marine 8 (saturated), freshwater 3 (saturated), grassland 3 (saturated), estuary 10 (saturated), terrestrial forest 2, wetland 1 and desert 1. No Latvian web is live. Marine, freshwater, grassland and estuarine candidates are therefore appendix-only even when their matrices and numerical scores are strong. A source-honest terrestrial-forest web remains eligible; a bog-lake model still has to meet the 15-node richness gate regardless of whether it is described as freshwater or wetland.

**Outcome:** NOT BUILDABLE — no Tier 1 or Tier 2 candidate. The strongest resolved local dataset is the Gulf of Riga temporal metaweb: 34 nodes, 207 referenced trophic links, local biomass time series and modeled energy fluxes, with a public Dryad workbook. It is blocked by marine saturation and would need careful 34→25 aggregation. The Teici bog-lake Ecopath models have open supplementary diet matrices but only 11, 13 and 9 groups including detritus, below the 15-node minimum. The Gulf of Riga coast Ecopath model has only 12 groups. The 13-lake network-analysis study provides functional indicators but no public resolved matrices. Searches found no empirical 15–25-node Latvian terrestrial community matrix.

**Access terminology:** `ASSUMED` means a citable source and concrete matrix location were found but the matrix was not independently curated or fully reconciled with the primary paper in Stage 1. `INACCESSIBLE` means the required node/edge data were not obtained. Neither label is Stage-2 verification. Some public catalogs and metadata were inspected at discovery level; this does not change the Stage-1 `ASSUMED` label.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. “Matrix” means the node/link, feeding-preference, flow or diet data needed for curation, not merely a food-web figure, isotope series, abundance table or network metric. A numerical score does not override a hard-gate failure.

| Candidate id | Ecosystem | Biome | Raw size | Data access | Scores | Total | Tier / decisive gate |
|---|---|---|---:|---|---|---:|---|
| `gulf-of-riga-temporal-web` | Gulf of Riga offshore temporal metaweb | Brackish marine | 34 taxa / 207 trophic links | ASSUMED strong; Dryad workbook and companion tutorial | 3, 3, 2, 2, 2 | 12 | Appendix — marine saturation |
| `teici-bog-lakes` | Tolkajas, Ciematnieka and Vertezis bog lakes | Bog-lake freshwater/wetland | 11, 13 and 9 groups incl. detritus | ASSUMED strong; open Supplementary Tables 2–4 | 3, 3, 3, 1, 1 | 11 | Appendix — richness + freshwater saturation |
| `gulf-of-riga-coast-ecopath` | Gulf of Riga coast, 1990 | Coastal brackish marine | 12 Ecopath groups + 1 fleet | ASSUMED strong; paper diet appendix and EcoBase 491 | 3, 2, 2, 1, 2 | 10 | Appendix — richness + marine saturation |
| `latvian-lake-network-metrics` | Thirteen Latvian lakes, including three pristine bog lakes | Freshwater lakes | 13 lake models; group counts not established | INACCESSIBLE resolved matrices; data on request | 2, 2, 2, 1, 1 | 8 | Appendix — matrix access + freshwater saturation |
| `latvian-terrestrial-community-web` | Forest, forest-floor, soil, bog and other terrestrial systems | Temperate/boreal terrestrial | No resolved community web found | INACCESSIBLE; no local empirical edge matrix located | 1, 2, 3, 1, 1 | 8 | **Rejected — no resolved community matrix** |
| `riga-urban-microbial-web` | Shallow urban lakes and reservoirs around Riga | Microbial freshwater | Component/community measurements; no resolved web count | INACCESSIBLE feeding edges; no pairwise matrix | 1, 1, 2, 1, 1 | 6 | **Rejected — partial microbial indicators + no matrix** |
| `gulf-of-riga-future-ewe` | Gulf of Riga future-food-web scenarios | Coastal brackish marine | Not established from a full model | INACCESSIBLE model/matrix; conference abstracts only | 1, 3, 2, 1, 2 | 9 | **Rejected — provenance + access + marine saturation** |

## Sweep log

Searches were run 2026-12-05. Query strings below are recorded verbatim. A zero-hit result means that no resolved Latvian community matrix surfaced; it does not prove that a database has no Latvian taxon records. Direct APIs, archives and document probes are logged separately from web queries.

### Web of Life

- Web query: `site:web-of-life.es Latvia food web` → no useful result.
- Direct catalog/API: `https://www.web-of-life.es/api/v1/networks.csv` → HTTP 200, 330 network rows. All fields were searched for `latvia`, `latvian`, `riga`, `teici`, `teiči`, `engure`, `daugava`, `gauja`, `venta`, `salaca`, `lipe`, `lielupe`, `jūrmala`, `vidzeme`, `latgale`, `kemeri`, `ķemeri`, `slitere` and `slītere` → no matching network. No Latvian food web was present.

### GloBI

- Web query: `site:globalbioticinteractions.org Latvia food web` → a wolf-diet record (`Food habits of wolves Canis lupus in Latvia`) and generic database pages, not a bounded whole-community web.
- API probes used `GET https://api.globalbioticinteractions.org/interaction?sourceDOI=<doi>&interactionType=eats&resultType=json` for `10.1111/1365-2656.13447`, `10.1007/s10750-024-05525-2`, `10.1016/j.pocean.2009.04.017` and `10.1016/j.ecolind.2023.111016`. Each returned HTTP 200 with an identical 586,032-byte generic interaction payload; no source-specific interaction count was inferred.
- GloBI remains useful for Stage-2 taxon-level cross-checks, especially wolf and fish diets, not as a replacement for a resolved local community matrix.

### Mangal

- Web query: `site:mangal.io Latvia food web` → no result.
- Direct APIs: `GET https://mangal.io/api/v2/dataset?count=10000` → 175 datasets; `GET https://mangal.io/api/v2/network?count=10000` → 1,487 networks. All serialized fields were searched using the scope terms listed under Web of Life → no matching dataset or network.

### Netzschleuder

- Web query: `site:networks.skewed.de Latvia "food web"` → generic catalog results, not a Latvian ecological web.
- Direct catalog API: `https://networks.skewed.de/api/nets` → 829 network names; the only scope-term match was `latvia_company_ownership`, a non-ecological network. No Latvian food web was present.

### Ecopath / EcoBase publications and aquatic network models

- Broad queries: `Latvia Ecopath "Gulf of Riga" model diet matrix`; `"Latvia" Ecopath lake food web model`; `Latvia lake "trophic model" Ecopath Cremona`; `site:ecobase.ecopath.org Latvia Ecopath "Gulf of Riga"`.
- Gulf of Riga queries: `Latvia "Gulf of Riga" Ecopath diet composition Tomczak 2009`; `"Gulf of Riga" "12 common functional groups" diet matrix`; `"Gulf of Riga coast" EcoBase model number 12 groups`; `"Gulf of Riga" Ecopath Putnis Gruduls 2020 model groups`; `"Gulf of Riga" "Scenario-based simulation" Ecopath full paper`; `"Scenario-based simulation of the Gulf of Riga future food web" Putnis Gruduls`.
- Teici/lake queries: `"Lake food web structure" Teici supplementary Ecopath groups diet`; `"Teici" "Ecopath" "functional groups"`; `"Latvia" "food-web" "functional groups"`; `"13 lakes" Latvia Ecopath "functional groups"`.
- Thirteen-lake study queries: `"13 lakes in Latvia" "food web"`; `Latvia "bioenergetic food web approach" lakes`; `Matiss Zagars thesis food web Latvia lakes Ecopath`; `"Functional ecological metrics of good ecological quality" supplementary food web Latvia 13 lakes`; `"Functional ecological metrics" Zagars Cremona Latvia DOI`; `"111016" "food web" Latvia matrix supplementary`; `"S1470160X23011585" pdf`; `"Functional ecological metrics of good ecological quality" PDF Zagars Labuce Peipers`; `"Functional ecological metrics of good ecological quality" "Data availability"`.
- EcoBase's full 492-model index was opened and searched. The sole Latvian entry is model 491, `Tomczak_1990_GulfRiga`: 240 km², 1990, 12 Ecopath groups and one fleet. Direct model URL: `https://ecobase.ecopath.org/php/protect/base_model.php?lang=&provenance=web&ident=&pass=&action=base&model=491`. No Teici or other Latvian lake model was registered.
- The 2009 Tomczak et al. paper prints the Gulf of Riga coast diet-composition matrix in its appendix, but harmonizes the model to only 12 common groups. The 2023 thirteen-lake paper states that data will be made available on request; no public per-lake diet or adjacency matrix was located. Putnis-led 2013/2020 Ecopath presentations are conference materials, not a full peer-reviewed model publication with an obtainable matrix.

### figshare / Zenodo / Dryad / other open repositories

- Broad queries: `"Latvia" "food web" site:zenodo.org OR site:figshare.com OR site:datadryad.org`; `"Latvia" "trophic network" site:zenodo.org OR site:figshare.com OR site:datadryad.org`; `"Latvia" "food web" site:figshare.com "trophic"`; `"Latvia" "food web" site:zenodo.org "matrix"`.
- Gulf dataset query: `"Disentangling temporal food web dynamics" Gulf of Riga Dryad metaweb`.
- Dryad record `10.5061/dryad.6t1g1jwwn` is public CC0 and explicitly describes an Excel workbook containing a species list, food web, food-web references, fluxweb parameters and body masses. Version 105539 has one file, `Gulf_of_Riga_food_web_data.xlsx` (58,393 bytes). The direct API file-download probe returned HTTP 401, so the workbook itself was not parsed. The companion R tutorial independently displays 34 nodes and 207 links and identifies the same Dryad deposit.
- Zenodo 12649407 concerns zooplankton dynamics in eastern Latvian lakes, not feeding links. Figshare results were ICES reports, presentations and monitoring material, not a new resolved community matrix. The European tetrapod metaweb deposit is broader than Latvia and was not relabeled as a local web.

### Primary literature — terrestrial, forest-floor and bog systems

- Broad queries: `Latvia "trophic network" OR "trophic interactions" food web`; `Latvia forest "food web" soil trophic matrix`; `Latvia bog "food web" terrestrial trophic interactions`; `Latvia "soil food web" OR "detrital food web"`; `Latvia terrestrial "trophic web" OR "food-web" community`; `"Latvia" "trophic groups" "food web" terrestrial`; `"Latvian" "food web" trophic ecology matrix`; `"Latvia" "food web" "adjacency matrix"`; `"Latvia" "feeding interactions" "food web" community`.
- General matrix/ecosystem queries: `"Latvia" "food web" matrix trophic ecology forest lake river`; `"Latvia" "food web" "trophic links" lake`; `"Latvia" "food web" Daugava Engure Lielupe Gauja`.
- These searches found taxon-specific wolf diets, contaminant pathways, isotope and community studies, but no empirical Latvian forest, forest-floor, soil or raised-bog community matrix with both producers and consumers. Single-predator diets and trophic-position measurements were not assembled into a synthetic country-wide web.

### Primary literature — lakes, urban microbial systems and coastal webs

- Initial query: `Latvia "food web"` → the Teici Ecopath paper and its institutional records.
- Thirteen-lake, Teici and Gulf searches are logged under Ecopath above. Additional coastal query: `"Gulf of Riga" food web Kortsch 2021 1981 2014 number species links` → the Kortsch et al. paper, Dryad dataset and companion tutorial.
- Urban microbial queries: `"Microbial Food Web Components" Riga Latvia matrix`; `"Microbial Food Web Components as Potential Indicators" DOI` → Līcīte et al. (2015), which investigates microbial components as ecological-quality indicators, not a resolved consumer–resource matrix.
- The 2025 food-web robustness paper reuses the Kortsch Gulf of Riga time series; it is not an additional local web. Gulf of Riga physical reanalysis, habitat mapping and biomonitoring deposits supply environmental or abundance data, not new feeding matrices.

### Location and citation corroboration

- Queries: `Teici Nature Reserve coordinates Lake Tolkajas Ciematnieka Vertezis`; `Gulf of Riga coordinates centre latitude longitude`.
- Teici's Ramsar listing places the reserve at 56°35′37″N, 26°29′36″E (56.5936, 26.4933); this is a reserve-level approximate pin, not a claim of a particular lake centroid. The Gulf of Riga pin is an approximate gulf center at 57.75, 23.50.

**Documents and records actually inspected:** Web of Life networks CSV; Mangal dataset/network APIs; Netzschleuder catalog; GloBI API responses; EcoBase full index and model 491; [Kortsch et al. (2021) Dryad metadata and file manifest](https://datadryad.org/dataset/doi:10.5061/dryad.6t1g1jwwn), [companion R tutorial](https://rfrelat.github.io/BalticFoodWeb.html) and [publisher record](https://besjournals.onlinelibrary.wiley.com/doi/10.1111/1365-2656.13447); [Zagars et al. Teici open article and supplement manifest](https://link.springer.com/article/10.1007/s10750-024-05525-2); [Zagars et al. thirteen-lake article record](https://www.sciencedirect.com/science/article/pii/S1470160X23011585); [Tomczak et al. article record](https://www.sciencedirect.com/science/article/abs/pii/S0079661109000251); [Līcīte et al. University of Latvia record](https://research.lu.lv/lv/publications/microbial-food-web-components-as-potential-indicators-of-urban-hy/); [Ramsar Teici listing](https://rsis.ramsar.org/ris/740). Discovery-level access is not independent Stage-2 verification.

---

## Tier 1 — build next

None under the current gates.

## Tier 2 — backlog

None under the current gates.

---

## Appendix — recorded, not planned under current gates

### Gulf of Riga offshore temporal food web — `gulf-of-riga-temporal-web`
- **Biome / Region:** Brackish offshore marine · Gulf of Riga, Latvia/Estonia, with Latvian biomonitoring and diet compilation central to the dataset · **Lat/Lng (approx):** 57.75, 23.50
- **Source:** Kortsch, S., Frelat, R., Pecuchet, L., Olivier, P., Putnis, I., Bonsdorff, E., Ojaveer, H., Jurgensone, I., Strāķe, S., Rubene, G., Krūze, Ē. & Nordström, M.C. (2021). Disentangling temporal food web dynamics facilitates understanding of ecosystem functioning. *Journal of Animal Ecology* 90(5):1205–1216. DOI [10.1111/1365-2656.13447](https://doi.org/10.1111/1365-2656.13447). Data: Dryad DOI [10.5061/dryad.6t1g1jwwn](https://doi.org/10.5061/dryad.6t1g1jwwn).
- **Data access:** **ASSUMED (strong).** Dryad's public manifest identifies `Gulf_of_Riga_food_web_data.xlsx` with the food web, pairwise references, taxon list and model parameters. The companion tutorial prints the complete network dimensions and node classifications. The workbook download returned HTTP 401 in this sweep and was not parsed.
- **Raw size:** 34 taxa / 207 trophic links; yearly snapshots use 1981–2014 in the main paper, while tutorial metadata covers the longer 1979–2016 monitoring span · **Aggregation plan:** choose one documented period or the full metaweb, then pool 34 → ~22–25 nodes only within source-supported benthos, fish, phytoplankton, zooplankton and detritus groups; retain cod, herring/sprat and the major basal pathways where the source supports them. Do not merge decades silently or present modeled fluxes as measured diet percentages.
- **Data type:** qualitative referenced feeding links plus local biomass time series and modeled energy-flux weights · **Provenance:** composite empirical synthesis — local monitoring and body masses plus gut-content interactions compiled from Baltic literature.
- **Hard gates:** peer-reviewed publication and concrete matrix location pass provisionally · 34→25 aggregation plausible but nontrivial · explicit trophic layout pass · **marine-saturation fail (8 live)**
- **Scores:** data 3 · story 3 · geography 2 · cost 2 · recognition 2 = **12**
- **Tier:** appendix (marine-saturation gate) · **Notes:** Best resolved Latvian lead if marine coverage reopens. Cod is the sole top predator in the tutorial network, and long-term herring/sprat, benthos and detritus pathways offer a strong regime-change story. Cannibalism is deliberately omitted. Fluxweb weights are equilibrium-model outputs, not observed diets. Stage 2 must obtain the workbook, preserve per-link references and decide whether a single metaweb or a defensible temporal snapshot is in scope.

### Teici Nature Reserve bog-lake Ecopath models — `teici-bog-lakes`
- **Biome / Region:** Pristine ombrotrophic raised-bog seepage lakes · Tolkajas, Ciematnieka and naturally fishless Vertezis, Teici Nature Reserve · **Lat/Lng (approx):** 56.5936, 26.4933 (reserve-level)
- **Source:** Zagars, M., Christoffersen, K.S. & Cremona, F. (2025; online 2024). Lake food web structure in Teici Nature reserve, Latvia: fish presence shapes functioning of pristine bog lake food webs. *Hydrobiologia* 852:323–339. DOI [10.1007/s10750-024-05525-2](https://doi.org/10.1007/s10750-024-05525-2).
- **Data access:** **ASSUMED (strong).** The open article identifies Supplementary Tables 2–4 as the diet compositions for the three lakes and lists two public DOCX supplements. The numerical matrices were not independently transcribed. Underlying datasets are otherwise available from the corresponding author on request.
- **Raw size:** Tolkajas 10 biotic groups + detritus = 11; Ciematnieka 12 + detritus = 13; Vertezis 8 + detritus = 9 · **Aggregation plan:** none that satisfies the 15-node minimum. Do not combine the three lakes into one web or split pooled zooplankton, macroinvertebrate or perch-stanza groups using unrelated studies.
- **Data type:** weighted diet compositions and modeled organic-matter flows; fish stomach contents are measured, while invertebrate diets use specialist knowledge and literature · **Provenance:** empirical Ecopath field-model synthesis with stated soft-parameter calibration.
- **Hard gates:** peer-reviewed open publication and supplement location pass · **15-node richness fail for every lake** · trophic/flow structure pass · **freshwater saturation fail (3 live)**; richness still fails if labeled wetland
- **Scores:** data 3 · story 3 · geography 3 · cost 1 · recognition 1 = **11**
- **Tier:** appendix (richness and freshwater-saturation gates) · **Notes:** Excellent scientific story but not an atlas-sized web. Removing perch changes benthic predator structure; terrestrial insects supply up to 44% and 38% of adult fish diet by mass in Tolkajas and Ciematnieka respectively. Fishless Vertezis shifts consumption toward benthos and detritus. These results do not justify adding nodes or merging distinct lakes to cross the richness threshold.

### Gulf of Riga coast Ecopath model — `gulf-of-riga-coast-ecopath`
- **Biome / Region:** Shallow exposed coastal brackish marine · Latvian Gulf of Riga coast, 1990 model · **Lat/Lng (approx):** 57.30, 23.60 (southern/central gulf coastal approximation)
- **Source:** Tomczak, M.T., Müller-Karulis, B., Järv, L., Kotta, J., Martin, G., Minde, A., Põllumäe, A., Razinkovas, A., Strake, S., Bucas, M. & Blenckner, T. (2009). Analysis of trophic networks and carbon flows in south-eastern Baltic coastal ecosystems. *Progress in Oceanography* 81(1–4):111–131. DOI [10.1016/j.pocean.2009.04.017](https://doi.org/10.1016/j.pocean.2009.04.017). EcoBase model 491, `Tomczak_1990_GulfRiga`.
- **Data access:** **ASSUMED (strong).** The article appendix has a named Gulf of Riga coast diet-matrix table, and an earlier manuscript is publicly indexed. EcoBase confirms model identity and size. The numerical matrix was not independently transcribed.
- **Raw size:** 12 common Ecopath groups and one fishing fleet; 240 km² model area · **Aggregation plan:** none that satisfies the atlas minimum. The source deliberately harmonized five coastal systems to 12 groups; do not split birds, fish, plankton or benthos using unrelated local diet papers.
- **Data type:** weighted diet composition and annual carbon flows · **Provenance:** empirical Ecopath model synthesis.
- **Hard gates:** peer-reviewed publication and matrix location pass provisionally · **15-node richness fail** · trophic/flow structure pass · **marine-saturation fail**
- **Scores:** data 3 · story 2 · geography 2 · cost 1 · recognition 2 = **10**
- **Tier:** appendix (richness and marine-saturation gates) · **Notes:** Macrophyte detritus, benthic production, birds and fisheries provide regional context, but the published 12-group model cannot be padded into a valid atlas web. Keep it distinct from the 34-node offshore Kortsch metaweb.

### Thirteen-Latvian-lake ecological-network comparison — `latvian-lake-network-metrics`
- **Biome / Region:** Thirteen temperate/boreal freshwater lakes, including the three Teici bog lakes · Latvia · **Lat/Lng (approx):** 56.9, 24.7 (country-level only; individual lake pins not established)
- **Source:** Zagars, M., Labuce, A. & Peipers, J. (2023). Functional ecological metrics of good ecological quality — Needs of managers and data from pristine lakes. *Ecological Indicators* 155:111016. DOI [10.1016/j.ecolind.2023.111016](https://doi.org/10.1016/j.ecolind.2023.111016).
- **Data access:** **INACCESSIBLE as resolved per-lake matrices in this sweep.** The open article record reports bioenergetic food-web and Ecological Network Analysis metrics across 13 lakes. Its data-availability statement says data will be made available on request. No public diet matrices, adjacency lists or model archive were found. The three Teici lakes are separately represented by their later open supplements and must not be double-counted.
- **Raw size:** 13 lake models; per-lake group and link counts not established from resolved matrices · **Aggregation plan:** deferred until the model files or complete matrices are obtained. Network-level connectance, throughput and cycling metrics cannot be reverse-engineered into edges.
- **Data type:** modeled energy/organic-matter flows and derived network indicators; underlying diet data unavailable · **Provenance:** empirical field-data-based network models, but not an obtained link dataset.
- **Hard gates:** peer-reviewed publication pass · **matrix obtainability and exact richness unconfirmed** · trophic/network interpretation present · **freshwater-saturation fail**
- **Scores:** data 2 · story 2 · geography 2 · cost 1 · recognition 1 = **8**
- **Tier:** appendix (access and freshwater-saturation gates) · **Notes:** Revisit only if the authors supply per-lake model matrices and at least one non-Teici lake independently meets all gates. Do not use the three Teici supplements to imply access to the other ten models.

---

## Rejected in sweep

### Latvian terrestrial community webs — `latvian-terrestrial-community-web`
- **Source:** Country-wide primary-literature, database and repository sweep documented above; no single resolved community-web source was found.
- **Why rejected:** Latvian wolf-diet records, stable-isotope studies, contaminant pathways, habitat observations and taxon inventories provide useful evidence about particular consumers or resources but not a local producer-to-predator matrix. No Latvian record appeared in Web of Life, Mangal or Netzschleuder. A terrestrial web cannot be manufactured by joining unrelated national diet studies. This is the most important unsaturated-biome gap for any future evidence-led revisit.

### Riga urban microbial-indicator study — `riga-urban-microbial-web`
- **Source:** Līcīte, V., Boikova, E., Botva, U., Grauda, D. & Buholce, L. (2015). Microbial Food Web Components as Potential Indicators of Urban Hydroecosystems. *Proceedings of the Latvian Academy of Sciences, Section B* 69(3):98–104. DOI [10.1515/prolas-2015-0014](https://doi.org/10.1515/prolas-2015-0014).
- **Why rejected:** the study evaluates microbial food-web components as indicators of urban hydroecosystem quality. It does not supply a resolved 15–25-node consumer–resource matrix. Microbial abundances, size classes and community composition are not pairwise feeding links; freshwater is also saturated.

### Gulf of Riga future Ecopath/Ecosim conference models — `gulf-of-riga-future-ewe`
- **Source:** Putnis, I. & Gruduls, J. (2020). Scenario-based simulation of the Gulf of Riga future food web using the Ecopath with Ecosim modelling approach. Conference abstract, Riga, 30–31 January 2020. Related earlier presentation: Putnis, I. (2013). Food web dynamics of the Gulf of Riga: the role of herring. [ICES Library record](https://ices-library.figshare.com/articles/conference_contribution/Food_web_dynamics_of_the_Gulf_of_Riga_the_role_of_herring/24753267).
- **Why rejected:** the located materials are conference abstracts/presentations. No full peer-reviewed model paper, numerical diet matrix or model repository was obtained. Scenario descriptions, herring-focused narratives and predicted future states do not establish an auditable published web; marine coverage is additionally saturated. Revisit only if a full citable model and matrix are published.

## Other rejected or out-of-scope leads

- **Whole-Baltic Harvey/Sandberg/Tomczak models** — existing `baltic-sea-ecopath` coverage or broader-than-Latvia systems; no duplicate ledger row.
- **European tetrapod metaweb** — broad potential-link synthesis, not a Latvian local community matrix; no duplicate or relabeled candidate.
- **Latvian wolf and other single-species diet records** — useful Stage-2 cross-checks only; not whole-community webs.
- **Eastern Latvian zooplankton dynamics deposit (Zenodo 12649407)** — community time series, not trophic edges.
- **Latvian stable-isotope, mercury and other contaminant studies** — trophic-position or exposure evidence, not resolved feeding matrices.
- **Gulf of Riga physical reanalysis and biomonitoring deposits** — environmental, occurrence or biomass data without a new feeding matrix.
- **Pollination and host–parasitoid networks** — outside the current product surface.

## Recommendation

Park Latvia at `researched/notbuildable/latvia.md`; do not repeat the sweep unless the user explicitly requests it or new evidence changes a gate. This is a richness/access/provenance and saturation verdict, not a claim that Latvia lacks food-web research.

If marine coverage reopens, obtain and inspect the Dryad Gulf of Riga workbook first and test a source-honest 34→25 aggregation without confusing modeled fluxes with measured diets. The most valuable unsaturated-biome revisit would be a newly published empirical Latvian forest, forest-floor, soil or bog-terrestrial matrix. Teici and the Gulf of Riga coast model should not be promoted by pooling separate ecosystems or splitting source groups, and the thirteen-lake indicator study should not be reverse-engineered from summary network metrics.
