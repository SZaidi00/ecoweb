# Region: Estonia — terrestrial, freshwater, wetland and Estonian coastal waters
**Researched:** 2026-12-05 · **Status:** complete (Stage 1 — NOT BUILDABLE under current gates; parked)

**Scope:** Estonia as one country-scale target, including hemiboreal/boreal forest and other terrestrial systems, inland lakes and rivers, peatlands and coastal wetlands, and locally bounded Estonian Baltic waters. The transboundary Gulf of Riga metaweb is retained because the gulf is shared by Estonia and Latvia. Whole-Baltic models already in the ledger (`baltic-sea-ecopath`) and systems in Lithuanian, Latvian, Finnish, Swedish or Russian waters without a resolved Estonian local web were not relabeled as Estonian. Pollination-only and host–parasitoid-only networks are outside the current product surface.

**Previous records:** No Estonia file or candidate was present in `researched/`, `researched/notbuildable/`, `verified/`, `implemented/` or the sweep ledger. Existing Baltic, European and boreal candidates were not re-scored, and no verified or implemented columns were changed.

**Repo context at sweep time:** 28 live webs in `data/webs/index.json`: marine 8 (saturated), freshwater 3 (saturated), grassland 3 (saturated), estuary 10 (saturated), terrestrial forest 2, wetland 1 and desert 1. No Estonian web is live. Marine, freshwater, grassland and estuarine candidates are therefore appendix-only even when their matrices and numerical scores are strong. A source-honest terrestrial, forest-soil or non-estuarine wetland web would remain eligible.

**Verdict:** NOT BUILDABLE — no Tier 1 or Tier 2 candidate. The strongest candidate is the 23-group Lake Võrtsjärv Ecopath model, whose open supplement prints a complete weighted diet table. It fits the node ceiling without aggregation and has a strong pikeperch/macrozoobenthos story, but freshwater is saturated. The Gulf of Riga supplies a documented 34-node/207-link metaweb and open data record, but marine is saturated. Pärnu Bay has only 12 harmonized Ecopath groups and is also marine-saturated. No resolved Estonian terrestrial, forest-soil, peatland or non-estuarine wetland community matrix surfaced. Isotope, diet, community-inventory and contaminant studies were not converted into synthetic feeding links.

**Access terminology:** `ASSUMED` means a citable source and concrete matrix location were found, but the matrix was not independently verified or reconciled for curation in Stage 1. `INACCESSIBLE` means the required node/edge data were not obtained. Neither label is Stage-2 verification. The Võrtsjärv supplementary DOCX and the Võrtsjärv isotope paper were opened at discovery level; this does not change their Stage-1 status.

## Candidate table

Scores are data quality, story, geography, aggregation cost and recognition in that order. “Matrix” means the node/link, feeding-preference, flow or diet data needed for curation, not merely a food-web narrative, isotope biplot or species-abundance table. A numerical score does not override a hard-gate failure.

| Candidate id | Ecosystem | Biome | Raw size | Data access | Scores | Total | Tier / decisive gate |
|---|---|---|---:|---|---|---:|---|
| `lake-vortsjarv-ecopath` | Lake Võrtsjärv whole-lake Ecopath model | Freshwater lake | 23 groups including detritus; 17 consumer columns | ASSUMED strong; open Table S1 diet DOCX downloaded and read | 3, 3, 2, 3, 2 | 13 | Appendix — freshwater saturation |
| `gulf-of-riga-metaweb` | Gulf of Riga temporal food-web metaweb | Coastal brackish marine | 34 nodes / 207 links | ASSUMED strong; Dryad workbook listed and public tutorial documents matrix | 3, 3, 2, 2, 2 | 12 | Appendix — marine saturation |
| `parnu-bay-ecopath` | Pärnu Bay, NE Gulf of Riga | Coastal brackish marine | 12 common Ecopath groups + fishing fleet | ASSUMED; peer-reviewed model, EcoBase record and open ICES predecessor | 3, 2, 2, 1, 2 | 10 | Appendix — richness + marine saturation |
| `lake-vortsjarv-benthic-isotopes` | Lake Võrtsjärv benthic isotope study | Freshwater benthic subweb | Two broad trophic compartments; no resolved link count | Full paper obtained; no pairwise feeding matrix | 2, 2, 2, 1, 1 | 8 | **Rejected — richness + no edge matrix + freshwater saturation** |
| `lake-peipsi-food-web` | Lake Peipsi/Peipus and connected basins | Transboundary freshwater lake | Not established from a resolved matrix | INACCESSIBLE complete community matrix; diet/process studies only | 2, 2, 2, 1, 2 | 9 | **Rejected — no resolved matrix + freshwater saturation** |
| `haapsalu-matsalu-bays` | Haapsalu and Matsalu Bays, Väinameri | Coastal marine/wetland bays | Not established from a resolved matrix | INACCESSIBLE complete matrix; subscription chapter preview and separate taxon studies | 2, 3, 2, 1, 2 | 10 | **Rejected — no resolved matrix + marine saturation** |
| `estonian-terrestrial-webs` | Estonian forests, soils, meadows and peatlands | Terrestrial/forest/wetland | No resolved local web found | No published local consumer–resource matrix identified | 1, 2, 3, 1, 1 | 8 | **Rejected — no resolved community matrix** |

## Sweep log

Searches were run 2026-12-05. Query strings below are recorded verbatim. A zero-hit result means that no resolved Estonian community matrix surfaced; it does not prove that a database contains no Estonian taxon records. Direct APIs, archives and document probes are logged separately from web queries.

### Web of Life

- Web query: `site:web-of-life.es Estonia "food web"` → no results.
- Direct catalog: `https://www.web-of-life.es/api/v1/networks.csv` → 330 network rows. All fields were searched for `estonia`, `estonian`, `võrts`, `vorts`, `peipsi`, `pärnu`, `parnu`, `matsalu`, `riga`, `saaremaa`, `hiiumaa` and `baltic`; no matching network was returned. No Estonian food web or other local interaction web was identified.

### GloBI

- Web query: `site:globalbioticinteractions.org Estonia food web trophic` → a generic taxon search and unrelated datasets, not an Estonian whole-community matrix.
- Source-specific API probes used `GET https://api.globalbioticinteractions.org/interaction?interactionType=eats&resultType=json&sourceDOI=<doi>` for `10.1080/20442041.2022.2031813`, `10.1111/csp2.12931`, `10.1111/1365-2656.13447` and `10.1016/j.pocean.2009.04.017`. Each returned HTTP 403 with a 17-byte body, so no source-specific interaction count was inferred.
- GloBI remains a possible Stage-2 taxon-level cross-check, not a substitute for the source supplements or archives.

### Mangal

- Web query: `site:mangal.io Estonia food web network` → no results.
- Direct APIs: `GET https://mangal.io/api/v2/dataset?count=10000` → 175 datasets; `GET https://mangal.io/api/v2/network?count=10000` → 1,487 networks. Records were searched for `estonia`, `estonian`, `võrts`, `vorts`, `peipsi`, `pärnu`, `parnu`, `matsalu`, `riga`, `saaremaa` and `hiiumaa`; no matching dataset or network was returned.

### Netzschleuder

- Web query: `site:networks.skewed.de Estonia food web foodweb` → the general catalog and the unrelated `estonia_company_ownership` network.
- Direct catalog API: `https://networks.skewed.de/api/nets` → 829 network names. Searches for the scope terms above plus `baltic` found only `estonia_company_ownership`; no Estonian ecological food web was present.

### Ecopath / EcoBase and coastal network models

- Broad queries: `Estonia Ecopath food web model diet matrix`; `Estonia "food web" trophic network matrix ecosystem`; `Estonia "Matsalu" "food web" trophic model`; `Estonia "Pärnu Bay" "food web" Ecopath`; `Estonia "Gulf of Riga" "food web" Ecopath diet matrix`; `Estonia "Lake Peipsi" "food web" trophic model matrix`.
- Registry queries: `site:ecobase.ecopath.org Estonia Võrtsjärv Ecopath`; `site:ecobase.ecopath.org "ParnuBay" OR "Pärnu" OR "Gulf of Riga"`; `"Parnu Bay" EcoBase model groups`; `"GulfRiga" "EcoBase" "12" groups`.
- Pärnu/Gulf queries: `"Pärnu Bay" "12" "Ecopath" groups diet`; `"Haapsalu" "food web" "ECOPATH"`; `"Matsalu Bay" "ECOPATH" model`; `Estonia coastal "trophic network model" ECOPATH sandy coast`; `"Trophic network model of exposed sandy coast" Estonia`; `"Trophic network model of exposed sandy coast: Linking continental and marine water ecosystems" DOI`.
- The full [EcoBase index](https://ecobase.ecopath.org/) was opened and searched. It lists `Tomczak_1990_GulfRiga` for the Latvian Gulf of Riga coast and `Tomczak_1990_ParnuBay` for Pärnu Bay, Estonia, both linked to Tomczak et al. (2009). The Võrtsjärv model was not found in that index. Whole-Baltic entries were not duplicated as Estonian candidates.
- The open [ICES CM 2005/M:01 report](https://www.ices.dk/sites/pub/CM%20Doccuments/2005/M/M0105.pdf) confirms a common 12-compartment structure for five systems, including Pärnu Bay and an exposed Gulf of Riga coast site. It documents three producer groups, two zooplankton groups, two benthic consumer groups, three fish groups, birds and detritus, plus a fishing fleet. The later peer-reviewed paper is the primary citation.
- The 2017 exposed-sandy-coast model (DOI `10.1016/j.ecss.2017.04.030`) is a 40-living-group Lithuanian/southeastern Baltic study by Razinkovas-Baziukas and colleagues, not an Estonian local web; it was excluded rather than promoted from regional keyword overlap.

### figshare / Zenodo / Dryad and other repositories

- Broad queries: `Estonia "food web" site:zenodo.org OR site:figshare.com OR site:datadryad.org`; `Estonia "trophic network" site:zenodo.org OR site:figshare.com OR site:datadryad.org`; `Estonia "food web" "Ecological Archives"`; `Estonia "food web" site:github.com trophic`.
- Candidate-specific queries: `"Lake Võrtsjärv" "food web" site:zenodo.org OR site:figshare.com OR site:datadryad.org`; `"Gulf of Riga" "food web" site:zenodo.org OR site:figshare.com OR site:datadryad.org`; `"Pärnu Bay" "food web" site:zenodo.org OR site:figshare.com OR site:datadryad.org`; `"Võrtsjärv" Ecopath diet matrix supplementary data`.
- Figshare API record `10.6084/m9.figshare.19089959.v2` lists the public CC BY 4.0 supplement to Bhele et al. (2022). The DOCX file `tinw_a_2031813_sm5047.docx` was downloaded from `https://ndownloader.figshare.com/files/34642438` and read in memory. It is Table S1, “Diet composition of all the consumers in Lake Võrtsjärv in Ecopath model,” with 23 prey/resource rows including detritus and predator columns 6–22. File `34642441` contains Table S2 summary statistics, not another diet matrix.
- Dryad API record `10.5061/dryad.z34tmpgk2` for Kuparinen et al. (2023) lists `LakeVorts_links.txt`, labels, body sizes and other model files. Zenodo `10.5281/zenodo.7787761` supplies the associated software. These are a derivative ATN version of the Võrtsjärv system, not an additional ecosystem candidate.
- Dryad API record `10.5061/dryad.6t1g1jwwn` for Kortsch et al. (2021) lists the public CC0 workbook `Gulf_of_Riga_food_web_data.xlsx`, with species list, food web, food-web references, fluxweb parameters and body masses. The companion tutorial documents 34 nodes and 207 links. Direct Dryad file-download probes returned HTTP 401 in this environment, so the workbook was not opened; access remains ASSUMED rather than verified.
- Zenodo `10.5281/zenodo.15619001` supplies code for the 2025 Tirronen & Kuparinen Võrtsjärv calibration. That paper uses a reduced 14-guild model with 72–75 links and is not a replacement for the 23-group 2022 diet table.

### Primary literature — Võrtsjärv and other freshwaters

- Võrtsjärv model queries: `"Lake Võrtsjärv" Ecopath 23 functional groups diet matrix`; `"Lake Võrtsjärv" "mass-balance trophic model" 23 2019`; `"Võrtsjärv" "23 functional groups"`; `"Generalist invasion in a complex lake food web" Võrtsjärv functional groups feeding matrix`; `"Food web structure in the shallow eutrophic Lake Võrtsjärv"`; `"Food webs in Lake Võrtsjärv" Nõges Agasild Haberman 335 345`; `"Modelling how bottom-up and top-down" Bhele full text PDF`; `"Lake Võrtsjärv" "Food web structure" 1998 Nõges Kisand Järvalt`.
- Võrtsjärv lineage queries: `"Relationships between fisheries, foodweb structure" Võrtsjärv authors DOI`; `"Relationships between fisheries, foodweb structure, and" "Võrtsjärv" 2018`; `"Modelling of large shallow lake food web based on long term monitoring data" Bhele 2018 DOI`; `Estonia "food web" "energy flow" model lake Võrtsjärv 2018`; `Estonia "food web" "matrix" "Võrtsjärv" Bhele Table S1`.
- Other freshwater queries: `Estonia lake "trophic network" model food web matrix -Võrtsjärv -Oulujärvi`; `"Community Food Webs" Estonia Peipsi Võrtsjärv`; `"Lake Peipsi" "community food web" matrix`; `"Lake Peipsi" "food web" Ecopath model`; `Estonia "food web" "Lake Saadjärv" OR "Lake Verijärv" OR "Lake Võrtsjärv"`; `Estonia river "food web" trophic network matrix`; `Estonia "Emajõgi" "food web" trophic network`.
- Institutional/repository queries: `Estonia "food web" site:dspace.emu.ee trophic model`; `Estonia "food web" site:etis.ee trophic network`; `Estonia "food web" "feeding interactions" forest lake matrix`.
- Benthic-isotope queries: `Estonia "benthic foodweb structure" Võrtsjärv stable isotope`; `"Benthic foodweb structure" "Table" Cremona Võrtsjärv 885 894`; `"Benthic foodweb structure" "Fig. 4" Võrtsjärv`.
- Crossref metadata were checked for `10.1080/20442041.2022.2031813`, `10.1111/csp2.12931`, `10.1111/1365-2656.13447`, `10.1016/j.pocean.2009.04.017`, `10.1086/677540` and `10.1002/ece3.71692` to reconcile titles, authors, journals, volumes and pages.
- The 1998 *Limnologica* paper and 2004 *Lake Võrtsjärv* book chapter establish a longer local food-web research lineage. The 2018 Hydrobiologia model, 2022 Ecopath paper, 2023 invasion ATN, 2024 thesis and 2025 calibration are related versions of one system, not separate ecosystem pins. The 23-group 2022 supplement is the clearest matrix source found.
- The Cohen, Briand & Newman *Community Food Webs* catalog was requested as an additional historical check, but the 28.7-MB PDF exceeded the fetch limit and a streamed download timed out. No absence claim is made from that failed probe. No Peipsi-specific matrix was found in the database or literature searches.

### Primary literature — terrestrial, forest, soil, peatland and wetland systems

- Broad queries: `Estonia terrestrial forest "food web" trophic interactions`; `Estonia "soil food web" trophic groups matrix`; `Estonia forest "trophic network" community matrix`; `Eesti mets "toiduvõrgustik" troofiline võrgustik`; `Estonia peatland "food web" trophic interactions matrix`; `Estonia wetland "food web" trophic network matrix`; `Estonia "food web" "functional groups" terrestrial forest soil`; `Estonia boreal forest food web dataset trophic links`.
- Matrix/community queries: `Estonia "food web" "adjacency matrix"`; `Estonia "food web" "matrix" ecology -company -payment -economic`; `Estonia "trophic links" forest community data`; `Estonia "soil food-web" forest grassland`; `Estonia "food web" "trophic interactions" dataset community ecology`; `Estonia "food web" "dataset" trophic links ecosystem -economic -company`; `Estonia "food web" "interaction matrix" ecology`; `Estonia "ecological network" trophic food web matrix`; `Estonia "trophic network" terrestrial ecosystem`.
- Habitat queries: `Estonia "Männikjärve" "food web"`; `Estonia "Soomaa" "food web" trophic`; `Estonia "Lahemaa" "food web" trophic interactions`; `Estonia "Karula" "food web" trophic interactions`; `Estonia "food web" "trophic guilds" forest soil community`; `Estonia "meta-food web" OR metaweb terrestrial`; `Estonia forest soil "food web" "Estonian" nematode trophic`; `Estonia carrion "food web" trophic interactions`; `Estonia "terrestrial food web" community trophic`; `Estonia "food web" "stable isotope" community terrestrial forest`; `Estonia "food web" "trophic position" community forest soil`; `Estonia "food web" wetland meadow Matsalu spider collembola trophic`.
- These searches found community inventories, nematode feeding-guild assignments, plant/soil studies, spider/collembola/myriapod assemblages, isotope measurements and broad European metawebs. None supplied an empirical Estonian 15–25-node consumer–resource matrix. Author affiliation with an Estonian institution was not treated as evidence that a study's field sites were in Estonia. Broad potential-link metawebs were not relabeled as local observed webs.

### Primary literature — Estonian coastal and wetland bays

- Queries: `Estonia "Väinameri" "food web" trophic model`; `Estonia "Haapsalu Bay" "food web" trophic network`; `Estonia "Saaremaa" "food web" trophic interactions matrix`; `"Haapsalu and Matsalu Bays" "food web" bottom-up top-down`; `"Food web" "Haapsalu and Matsalu Bays" Schiewer chapter authors`; `"Eutrophication in Coastal Ecosystems" "Haapsalu and Matsalu" Ecopath groups`; `Estonia "food web" "Narva Bay" OR "Tallinn Bay" trophic model`.
- The [Kotta, Jaanus & Kotta chapter](https://doi.org/10.1007/978-3-540-73524-3_11) confirms the Haapsalu/Matsalu system and its research bibliography, but the accessible text is a subscription preview and no resolved diet matrix or repository deposit was located. Separate macrophyte, plankton, fish and invertebrate studies cannot be joined into a synthetic web.
- Baltic food-web indicator reports, invasion studies and single-consumer diet papers provide narrative context, not an additional resolved local matrix. The Gulf of Finland, Baltic Proper and whole-Baltic models were not relabeled as Estonian local webs.

**Documents and records actually inspected:** Web of Life networks CSV; Mangal dataset/network APIs; Netzschleuder catalog API; [EcoBase full index](https://ecobase.ecopath.org/); [Bhele et al. publisher record](https://doi.org/10.1080/20442041.2022.2031813), [figshare API record](https://api.figshare.com/v2/articles/19089959) and supplementary DOCX files; [Tirronen & Kuparinen open article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12222005/) and [Zenodo code record](https://zenodo.org/records/15619001); [Kuparinen et al. article record](https://doi.org/10.1111/csp2.12931), [Dryad API record](https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.z34tmpgk2) and [Zenodo software record](https://zenodo.org/records/7787761); [Kortsch et al. tutorial](https://rfrelat.github.io/BalticFoodWeb.html), [Dryad API record](https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.6t1g1jwwn) and [publisher record](https://doi.org/10.1111/1365-2656.13447); [Tomczak et al. publisher record](https://doi.org/10.1016/j.pocean.2009.04.017) and [open ICES predecessor](https://www.ices.dk/sites/pub/CM%20Doccuments/2005/M/M0105.pdf); [Cremona et al. isotope paper](https://doi.org/10.1086/677540), including the full self-archived PDF; and [Kotta et al. chapter preview](https://doi.org/10.1007/978-3-540-73524-3_11). Discovery-level access is not independent Stage-2 verification.

---

## Tier 1 — build next

None under the current gates.

## Tier 2 — backlog

None under the current gates.

## Appendix — recorded, not planned under current gates

### Lake Võrtsjärv whole-lake Ecopath model — `lake-vortsjarv-ecopath`
- **Biome / Region:** Large, shallow, eutrophic freshwater lake · central/southern Estonia · **Lat/Lng (approx):** 58.28, 26.05
- **Source:** Bhele, U., Öğlü, B., Feldmann, T., Bernotas, P., Agasild, H., Zingel, P., Nõges, P., Nõges, T. & Cremona, F. (2022). Modelling how bottom-up and top-down processes control the major functional groups of biota in a large temperate shallow lake. *Inland Waters* 12(3):368–382. [DOI 10.1080/20442041.2022.2031813](https://doi.org/10.1080/20442041.2022.2031813); [open supplement](https://tandf.figshare.com/articles/dataset/Modelling_how_bottom-up_and_top-down_processes_control_the_major_functional_groups_of_biota_in_a_large_temperate_shallow_lake/19089959). Related invasion version: Kuparinen, A., Uusi-Heikkilä, S., Perälä, T., Ercoli, F., Eloranta, A.P., Cremona, F., Nõges, P., Laas, A. & Nõges, T. (2023). Generalist invasion in a complex lake food web. *Conservation Science and Practice* 5(6):e12931. [DOI 10.1111/csp2.12931](https://doi.org/10.1111/csp2.12931); [Dryad 10.5061/dryad.z34tmpgk2](https://datadryad.org/dataset/doi:10.5061/dryad.z34tmpgk2).
- **Data access:** **ASSUMED (strong), not Stage-2 verified.** The public supplementary Table S1 DOCX was downloaded and read. It prints diet fractions for all consumer columns, with 23 numbered prey/resource rows including detritus. The table was not independently reconciled against the balanced model, earlier 2018 model, 2023 ATN or 2025 reduced calibration.
- **Raw size:** 23 functional groups including detritus; 17 consumer columns in Table S1 · **Aggregation plan:** none required; use the 2022 source groups 1:1 if the biome gate changes. Do not merge the 23-group Ecopath model with the reduced 2023/2025 ATN variants or add Amur sleeper to the uninvaded baseline without an explicit scenario label.
- **Data type:** weighted diet composition plus documented energy-flow summaries · **Provenance:** empirical model synthesis from long-term local monitoring, diets and fisheries data.
- **Hard gates:** peer-reviewed publication pass · matrix location pass provisionally · 23-node richness/ceiling pass · explicit trophic/flow structure pass · **freshwater-saturation fail (3 live)**
- **Scores:** data 3 · story 3 · geography 2 · cost 3 · recognition 2 = **13**
- **Tier:** appendix · **Notes:** Best technical candidate and highest numerical score, but not buildable under the current biome gate. Macrozoobenthos are central to food-web balance; pikeperch and pike life stages, piscivore fishing, detritus and stocked eel provide clear cascade stories. The source reports that plankton changes propagate through the web and that piscivore fishing has marked effects. Preserve fish life-stage resolution and the distinction between measured diets, calibrated dynamics and scenario outcomes.

### Gulf of Riga temporal metaweb — `gulf-of-riga-metaweb`
- **Biome / Region:** Coastal brackish marine gulf · Estonia/Latvia · **Lat/Lng (approx):** 57.70, 23.50
- **Source:** Kortsch, S., Frelat, R., Pecuchet, L., Olivier, P., Putnis, I., Bonsdorff, E., Ojaveer, H., Jurgensone, I., Strāķe, S., Rubene, G., Krūze, Ē. & Nordström, M.C. (2021). Disentangling temporal food web dynamics facilitates understanding of ecosystem functioning. *Journal of Animal Ecology* 90(5):1205–1216. [DOI 10.1111/1365-2656.13447](https://doi.org/10.1111/1365-2656.13447); [Dryad 10.5061/dryad.6t1g1jwwn](https://datadryad.org/dataset/doi:10.5061/dryad.6t1g1jwwn); [matrix tutorial](https://rfrelat.github.io/BalticFoodWeb.html).
- **Data access:** **ASSUMED (strong).** Dryad metadata list the public `Gulf_of_Riga_food_web_data.xlsx` workbook and describe its food-web and reference sheets. The tutorial exposes the same metaweb as `BalticFW.Rdata` and reports its dimensions. The workbook was not opened because direct Dryad file downloads returned HTTP 401 in this environment.
- **Raw size:** 34 nodes / 207 trophic links · **Aggregation plan:** select either the explicitly labeled metaweb or one documented annual realization, then merge only source-supported taxonomic/functional groups to ~22–25 nodes. Do not average decades silently or treat the metaweb as every year's observed local web.
- **Data type:** mixed — qualitative feeding topology, biomonitoring biomasses and modeled energy fluxes · **Provenance:** composite empirical synthesis; feeding interactions compiled from gut-content literature, primarily from the Baltic Sea, and combined with local monitoring.
- **Hard gates:** publication and concrete matrix location pass provisionally · 34→25 aggregation plausible · trophic structure pass · **marine-saturation fail (8 live)**
- **Scores:** data 3 · story 3 · geography 2 · cost 2 · recognition 2 = **12**
- **Tier:** appendix · **Notes:** Long-term change over more than three decades and cod as the sole top predator offer a strong narrative. The tutorial explicitly excludes cannibalism, including known cod cannibalism. Modeled fluxweb flows are not direct diet percentages; retain that distinction. The transboundary scope must remain Estonia/Latvia rather than being presented as solely Estonian.

### Pärnu Bay Ecopath model — `parnu-bay-ecopath`
- **Biome / Region:** Shallow, semi-enclosed brackish coastal bay · NE Gulf of Riga, Estonia · **Lat/Lng (approx):** 58.38, 24.48
- **Source:** Tomczak, M.T., Müller-Karulis, B., Järv, L., Kotta, J., Martin, G., Minde, A., Põllumäe, A., Razinkovas, A., Strake, S., Bucas, M. & Blenckner, T. (2009). Analysis of trophic networks and carbon flows in south-eastern Baltic coastal ecosystems. *Progress in Oceanography* 81(1–4):111–131. [DOI 10.1016/j.pocean.2009.04.017](https://doi.org/10.1016/j.pocean.2009.04.017). Open predecessor: Tomczak, M.T. et al. (2005), *Trophic networks and carbon flows in South Eastern Baltic costal ecosystems*, [ICES CM 2005/M:01](https://www.ices.dk/sites/pub/CM%20Doccuments/2005/M/M0105.pdf). EcoBase model `Tomczak_1990_ParnuBay`.
- **Data access:** **ASSUMED.** The peer-reviewed model, EcoBase identity and open earlier report were located. The open report establishes the common structure and carbon-flow analysis; the complete numerical Pärnu diet matrix was not extracted. A ResearchGate copy of the 2009 article returned HTTP 403.
- **Raw size:** 12 common Ecopath groups plus a fishing fleet · **Aggregation plan:** none that meets the atlas minimum. The model deliberately harmonized five coastal systems to 12 groups; do not split fish, plankton, birds or benthic guilds using unrelated studies.
- **Data type:** weighted diet/carbon-flow model · **Provenance:** empirical Ecopath model synthesis.
- **Hard gates:** publication pass · matrix location provisional · **15-node richness fail** · trophic/flow structure pass · **marine-saturation fail**
- **Scores:** data 3 · story 2 · geography 2 · cost 1 · recognition 2 = **10**
- **Tier:** appendix · **Notes:** Cormorant predation, piscivorous fish, fisheries, macrophyte detritus and eutrophication provide useful regional context. The published 12-group model cannot be padded into an atlas web. Do not substitute the 34-node Gulf of Riga metaweb or the 12-group exposed-coast model as if either were Pärnu Bay.

---

## Rejected scored candidates

### Lake Võrtsjärv benthic stable-isotope study — `lake-vortsjarv-benthic-isotopes`
- **Biome / Region:** Freshwater benthic community · Lake Võrtsjärv · **Lat/Lng (approx):** 58.28, 26.05
- **Source:** Cremona, F., Timm, H., Agasild, H., Tõnno, I., Feldmann, T., Jones, R.I. & Nõges, T. (2014). Benthic foodweb structure in a large shallow lake studied by stable isotope analysis. *Freshwater Science* 33(3):885–894. [DOI 10.1086/677540](https://doi.org/10.1086/677540).
- **Data access:** full self-archived paper inspected; **no pairwise edge matrix exists in the located source**. Tables report isotope signatures and statistical comparisons; Figure 2 is a carbon/nitrogen isotope biplot. The discussion describes two broad trophic compartments, benthic collectors/filterers and predators.
- **Raw size:** two broad trophic compartments in the interpretation; resolved link count absent · **Aggregation plan:** none. Isotope bands and functional feeding groups cannot be converted into consumer-specific feeding edges.
- **Data type:** stable-isotope trophic positions and community measurements · **Provenance:** empirical isotope field study, not a resolved link web.
- **Hard gates:** publication pass · **edge-matrix and richness fail** · only coarse trophic interpretation · **freshwater saturation fail**
- **Scores:** data 2 · story 2 · geography 2 · cost 1 · recognition 1 = **8**
- **Tier:** rejected · **Notes:** Useful context for detrital and methane-derived carbon pathways, but it cannot augment the Ecopath matrix or stand alone as a 15-node web.

### Lake Peipsi/Peipus research collection — `lake-peipsi-food-web`
- **Biome / Region:** Large transboundary freshwater lake system · Estonia/Russia · **Lat/Lng (approx):** 58.70, 27.50
- **Source:** Representative sources include Pihu, E. & Haberman, J., eds. (2001). *Lake Peipsi: Flora and Fauna*. Sulemees, Tartu; and Zingel, P. & Haberman, J. (2008). A comparison of zooplankton densities and biomass in Lakes Peipsi and Võrtsjärv (Estonia): rotifers and crustaceans versus ciliates. In *The Role of Cladocera in the Food Webs of Shallow Lakes*. [DOI 10.1007/978-1-4020-8379-2_18](https://doi.org/10.1007/978-1-4020-8379-2_18).
- **Data access:** **INACCESSIBLE as a complete resolved community matrix.** Searches found fish diets, plankton community comparisons, trophic-status studies, fisheries assessments and process measurements, but no whole-lake edge/diet matrix or model deposit.
- **Raw size:** not established from a resolved matrix · **Aggregation plan:** none without an original source web; do not connect taxa from separate fish, zooplankton and benthos publications by inference.
- **Data type:** community, process and single-consumer diet observations · **Provenance:** empirical research collection, not one published food web.
- **Hard gates:** citable literature pass · **node/edge matrix fail** · richness unconfirmed · trophic interpretation present · **freshwater-saturation fail**
- **Scores:** data 2 · story 2 · geography 2 · cost 1 · recognition 2 = **9**
- **Tier:** rejected · **Notes:** Pikeperch, eutrophication and the transboundary fishery make Peipsi attractive, but those themes do not replace a resolved matrix. Võrtsjärv's outflow connection does not justify merging the two lakes into one synthetic web.

### Haapsalu and Matsalu Bays research collection — `haapsalu-matsalu-bays`
- **Biome / Region:** Shallow coastal brackish bays and fringing wetlands · Väinameri, western Estonia · **Lat/Lng (approx):** 58.90, 23.50
- **Source:** Kotta, J., Jaanus, A. & Kotta, I. (2008). Haapsalu and Matsalu Bays. In Schiewer, U., ed., *Ecology of Baltic Coastal Waters*, Ecological Studies 197, pp. 245–258. [DOI 10.1007/978-3-540-73524-3_11](https://doi.org/10.1007/978-3-540-73524-3_11).
- **Data access:** **INACCESSIBLE as a resolved matrix.** The chapter record and preview are real, but the full chapter is subscription-controlled and no complete pairwise diet matrix or repository deposit was found. Its bibliography points to separate hydrology, macrophyte, plankton, fish and fisheries studies.
- **Raw size:** not established from a resolved matrix · **Aggregation plan:** none; community composition and food-web narrative cannot supply pairwise links.
- **Data type:** qualitative ecosystem synthesis and separate community/process observations · **Provenance:** review chapter, not a single resolved empirical web.
- **Hard gates:** citable chapter pass · **matrix obtainability fail** · richness unconfirmed · trophic structure not resolved · **marine-saturation fail**
- **Scores:** data 2 · story 3 · geography 2 · cost 1 · recognition 2 = **10**
- **Tier:** rejected · **Notes:** Reed beds, migratory birds, eutrophication and flooded meadows offer strong potential stories, including for a future wetland scope. No current source supports an atlas web. Do not relabel the coastal marine model as an unsaturated wetland merely to bypass the gate.

### Estonian terrestrial, forest-soil, meadow and peatland systems — `estonian-terrestrial-webs`
- **Biome / Region:** Hemiboreal/boreal forest, forest floor, alvar and flooded meadows, peatlands · Estonia · **Lat/Lng (approx):** not applicable to a country-wide negative lead
- **Source:** No eligible resolved community web was identified. Representative non-matrix leads include Matsalu flooded-meadow spider, collembolan and myriapod assemblage studies, forest soil/nematode feeding-guild research, and peatland microbial/process studies. These are occurrence, guild or process data rather than consumer–resource matrices.
- **Data access:** **INACCESSIBLE because no resolved local matrix was located.** Web of Life, Mangal and Netzschleuder catalogs had no Estonian local web; repository and primary-literature searches found no suitable deposit.
- **Raw size:** no resolved count · **Aggregation plan:** none. Do not assemble a country-wide web from taxon inventories, traits, isotope clusters or nonlocal European metawebs.
- **Data type:** occurrence, abundance, feeding-guild, isotope or process measurements depending on study · **Provenance:** heterogeneous literature, not a single food web.
- **Hard gates:** **published local matrix fail** · richness and aggregation unconfirmed · no resolved trophic layout · biome itself would pass
- **Scores:** data 1 · story 2 · geography 3 · cost 1 · recognition 1 = **8**
- **Tier:** rejected · **Notes:** This is the key unsaturated-biome gap, not a hidden candidate. A new empirical Estonian terrestrial matrix would justify a fresh look; broad TETRA-EU or other European potential-link networks must not be relabeled as observed Estonian community webs.

## Other rejected or out-of-scope leads

- **Older Võrtsjärv publications** — Nõges et al. (1998) and the 2004 *Lake Võrtsjärv* chapter are historical lineage for the same ecosystem, not additional candidate pins. The obtainable 2022 supplement is the preferred discovery lead.
- **Võrtsjärv ATN/thesis versions** — the 2018, 2023, 2024 and 2025 models reuse or reduce the same lake system. They must not be counted as independent ecosystems or blended into one topology.
- **Exposed sandy-coast Ecopath model** — Razinkovas-Baziukas et al. (2017), DOI `10.1016/j.ecss.2017.04.030`, is Lithuanian/southeastern Baltic, not Estonian.
- **Whole-Baltic, Baltic Proper and Gulf of Finland models** — existing ledger coverage or broader-than-Estonia systems; no duplicate or relabeled candidate.
- **Emajõgi, Saadjärv, Verijärv, small-lake paleo-flow and stream studies** — process, community or single-consumer observations only; no resolved 15–25-node community matrix found. Freshwater is additionally saturated.
- **Estonian coastal indicator and invasion studies** — useful for narrative and cross-checks, but food-web indicators, isotope niches and single-species diets are not complete matrices.
- **Pollination and host–parasitoid networks** — outside the current product surface; no such network was promoted as a food web.

## Recommendation

Park Estonia at `researched/notbuildable/estonia.md`; do not repeat the sweep unless the user explicitly requests it or new evidence changes a gate. This is a saturation/richness/access verdict, not a claim that Estonia lacks food-web research.

If freshwater coverage reopens, inspect the 23-group Bhele et al. Table S1 first and preserve the 2022 Ecopath version without aggregation. If marine coverage reopens, reconcile the Gulf of Riga Dryad workbook against Kortsch et al. and test a source-honest 34→25 aggregation. Pärnu Bay remains below the richness minimum regardless of matrix access. The most valuable new evidence would be a published, locally observed Estonian terrestrial or non-estuarine wetland matrix; no candidate should be promoted by converting isotope bands, taxon inventories, European potential links or separate diet studies into invented edges.
