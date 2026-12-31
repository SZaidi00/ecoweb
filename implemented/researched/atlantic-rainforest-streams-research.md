**Revisit of:** implemented/researched/tropical-terrestrial-research.md (Part B, saturation gate lapsed 2026-12-20)

# Atlantic Forest stream food webs, Cananéia, São Paulo, Brazil — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`atlantic-rainforest-streams`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix` in `implemented/researched/tropical-terrestrial-research.md`. Source: Saito et al. 2024 *J. Anim. Ecol.*,
  "Stable meta-web of 61 components / 307 links with energy-proportional link weights; 5 local webs".
  - Scores: data 3 · story 2 · geography 3 · cost 2 · recognition 1 = **11**, "but fails the biome-saturation hard
    gate … Genuinely good weighted tropical data, blocked only by bookkeeping."
- **Stage 2** (`implemented/verified/tropical-terrestrial.md`) confirmed it record-only: Saito, Kratina, Barbosa, Ferreira, Leal,
  Zemelka, Sarmento & Perkins 2024, *J. Anim. Ecol.* 93(8):1022–1035, doi:10.1111/1365-2656.14121, PMID 38847240;
  61 components / 307 links / 5 webs verbatim.

  No data were opened.

**Duplicate check:** no Atlantic Forest or Cananéia web in `data/webs/` (`grep -il "cananeia\|atlantic forest"` → 0).
The Brazilian freshwater webs built so far are Tapajós (Amazon river) and Itaipu (reservoir), which are different
systems. Not built.

## Sweep log
- EuropePMC `EXT_ID:38847240 AND SRC:MED` → abstract only; `isOpenAccess: N`; no PMC copy. The abstract confirms the
  method: "a Bayesian Hierarchical approach unifying three sources of information (gut content analysis, literature
  compilation and stable isotope data)", then a bioenergetic model for fluxes.
- Zenodo API `q="tropical rainforest streams" Saito` → **record 11242668**, "Data from: Untangling the complex food webs
  of tropical rainforest streams", DOI 10.5281/zenodo.11242668, CC BY 4.0, published 2024-05-22.
  - Downloaded: `Gut Content data from Cananeia.xlsx` (134,653 B, md5 `2ab65230ad23277984bfcb7270c103e1`) and
    `Literature data from Cananeia.xlsx` (107,879 B, md5 `d4f0883250b7e812ac3e663da8b086d3`). Both md5s match Zenodo's
    listed checksums.
  - Not downloaded: Individual Size (243,881 B) and Stable Isotopes (189,971 B).
- **Contents:**
  - **Gut content:** 145 fish individuals of 8 species, 5 stream sites (1, 6, 8, 8B, 8C) × 48 prey categories,
    presence/absence per individual → 137 observed species→prey-category links. A `For_EcoDiet` sheet reformats these.
  - **Literature:**
    - `For_Ecodiet` sheet: 276 unique consumer→resource links for 64 consumers.
    - `Original data` sheet: 1,124 records with evidence type and source.
    - The `metadata` sheet states the authors' generalisation rules. For example, "When identification was in a
      coarser level, we considered all taxa within that level as a possible interaction", and fish-eating links were
      generalised to the prey fish's family.
- **Not in the deposit:** the paper's **posterior meta-web (61 components / 307 links) and its energy-flux weights**.
  These are EcoDiet / bioenergetic-model outputs. The Wiley supporting information was not checked (Wiley host not
  tried; the article is subscription).

## Candidate

### Cananéia Atlantic Forest streams (5 stretches), São Paulo, Brazil — `atlantic-rainforest-streams`
- **Biome / Region:** freshwater (tropical rainforest headwater streams) · South America · **Lat/Lng (approx):** −24.9, −47.9
  (Cananéia watershed; site coordinates for Stage 2)
- **Source:** Saito, V.S., Kratina, P., Barbosa, G., Ferreira, F.C., Leal, J.B., Zemelka, G., Sarmento, H. & Perkins, D.M.
  (2024). Untangling the complex food webs of tropical rainforest streams. *Journal of Animal Ecology* 93(8): 1022–1035.
  doi:10.1111/1365-2656.14121. Data: Zenodo 10.5281/zenodo.11242668.
- **Data access:** ASSUMED for the **input** link data (opened, listed above). The **published web itself (posterior
  307-link matrix and weights) was not located.**
- **Raw size:** 61 components / 307 links (published web). The open inputs cover 64 literature consumers / 276 links,
  plus 8 fish species with 137 gut-observed links.
- **Aggregation plan:** → ~22 nodes. Keep the ~8 fish species (incl. the predators *Hoplias malabaricus*, *Rhamdia
  quelen* and *Synbranchus*). Pool aquatic insects by order or functional feeding group (EPT grazers and collectors,
  predatory Odonata/Megaloptera, beetles, chironomids/simuliids), plus *Macrobrachium*, crabs and tadpoles. Basal:
  biofilm, leaf litter, moss, terrestrial invertebrates.
- **Data type:**
  - If built from the deposit: qualitative union of gut-observed and literature links. Edge weights would require
    re-running the authors' model, which is not allowed.
  - Weighted only if the posterior matrix is found.
- **Provenance:** composite. Literature links include the authors' own taxonomic generalisations, which must be disclosed.
- **Scores:** data 1 · story 2 · geography 2 · cost 1 · recognition 2 = **8**
- **Tier:** **2 (composite, high-curation-risk)**
- **Notes:**
  - **Score change** versus the earlier 11:
    - **Data 3 → 1:** the "energy-proportional link weights" are model outputs and are not in the open deposit.
    - **Geography 3 → 2:** this would be a third Brazilian freshwater web after Tapajós and Itaipu.
    - **Cost 2 → 1:** the web must be assembled from inputs.
    - **Recognition 1 → 2:** the Atlantic Forest is widely known.
  - **Story:** the paper's finding that mobile omnivorous fish stabilise the web suits the removal simulator, but only
    if the published structure is used.
  - **Upgrade to data 3 (total 10, still Tier 2)** if the posterior meta-web matrix is found in the Wiley SI.
  - **Tier change:** appendix → Tier 2. Saturation has lapsed and open link data are located, with a strong caveat.

## Local retry (upgrade route)
- **Try:** the Wiley supporting information for doi:10.1111/1365-2656.14121 (onlinelibrary.wiley.com → "Supporting
  Information"; SI files are often free even when the article is not). Look for the posterior link matrix (61 × 61 or
  edge list with fluxes) for the meta-web and the 5 local webs.
- Also check the authors' GitHub or OSF for EcoDiet output files. Do not use paywalled full text without access.
