**Revisit of:** researched/notbuildable/panama.md (Part B, saturation gate lapsed 2026-12-20)

# Río Guabal quantitative energy-flow web, El Copé, Panama — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`rio-guabal-energy-web`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1** (`researched/notbuildable/panama.md`): appendix (freshwater saturation). Scores 3, 3, 3, 2, 1 = 12.
- Access was "ASSUMED, not verified — the open paper explicitly places per-taxon production attributed to foods in
  Appendix S1 and annual consumption in Appendix S2. Those supplementary tables were not separately obtained or checked."
- **Stage 2:** none.

**Duplicate check:** no Guabal web in `data/webs/` (`grep -il guabal` → 0). Not built.

## Sweep log
- **Pringle-lab author PDF.**
  - `GET https://pringlelab.ecology.uga.edu/wp-content/uploads/2013/12/Frauendorf-et-al.-2013-Freshwater-Biology.pdf`
    was at first refused by the session proxy. The owner approved adding the host to the environment, and the retry
    returned HTTP 200.
  - File: **PDF, 781,886 B, 13 pp., sha256 `6322bd596534b163cf5f87a748a6b51e19df09def914f6d72629bf5f469ff892`**.
    Read with `pdftotext -layout`.
  - The main text has no table of consumer × food values. The quantitative results are in **bar-chart figures only**
    (Figs 1–6: consumption by functional feeding group, by tadpole species, by habitat and by season). Those cannot be
    transcribed under the rule against reconstructing from figures.
  - The "Supporting Information" list (p. 1352) places the data in Wiley online supplements:
    - **S1:** % production attributed to each food type, 18 macroinvertebrate taxa.
    - **S2:** annual consumption of each food type, g AFDM m⁻² yr⁻¹, 18 taxa.
    - **S3:** tadpole consumption, two species.
    - **S4–S5:** diatom taxa in guts.
- **Repository searches** (no deposit found):
  - EuropePMC REST `query="Rio Guabal" OR "Energy flow and the trophic basis"`: no hit for the paper. It is not in PMC.
  - figshare API `{"search_for":"Guabal"}`: only an unrelated PLOS figure.
  - Zenodo `q=Guabal`: only taxonomic treatments.
- **Wiley supporting information:** `onlinelibrary.wiley.com` is not reachable from this session, and the session must
  not request it. Wiley SI files are usually free to download, so this is a network block, not a paywall. Tagged
  **local-retry**.

## Candidate

### Río Guabal energy-flow web, Parque Nacional G.D. Omar Torrijos — `rio-guabal-energy-web`
- **Biome / Region:** freshwater (tropical montane headwater stream) · Central America (El Copé, Coclé, Panama) ·
  **Lat/Lng (approx):** 8.65, −80.60
- **Source:** Frauendorf, T.C., Colón-Gaud, C., Whiles, M.R., Barnum, T.R., Lips, K.R., Pringle, C.M. & Kilham, S.S.
  (2013). Energy flow and the trophic basis of macroinvertebrate and amphibian production in a neotropical stream food
  web. *Freshwater Biology* 58:1340–1352. DOI 10.1111/fwb.12131.
- **Data access:** **INACCESSIBLE (local-retry)**. The weighted consumer × food-type tables are only in Wiley Appendices
  S1–S3, which cannot be reached here. The open author PDF holds the data only as figures.
- **Raw size:** per the paper, 18 macroinvertebrate taxa + 2 tadpoles (*Lithobates warszewitschii*, *Hyloscirtus*)
  consuming ~6–8 food types:
  - amorphous detritus / non-algal biofilm, diatoms, filamentous algae, leaf material (CPOM), fungi, and **"animal
    material"**.
  - About 26–28 compartments in total.
- **Aggregation plan (provisional):** → ~18–22 nodes by keeping dominant taxa and pooling within feeding groups only
  where the appendices show matching diets.
  - **Structural caveat:** predators are recorded as eating generic "animal material", not named prey taxa. The weighted
    web is therefore mainly two-level (basal resources → consumers), with one pooled animal-prey node. Vertical structure
    is weaker than the previous file implied. Stage 2 should check whether S1/S2 split animal prey further.
- **Data type:** weighted (consumption flows) · **Provenance:** empirical (gut contents × secondary production)
- **Hard gates:**
  - citable: pass
  - data obtainable: **fail here** (local-retry)
  - aggregation: plausible pass
  - vertical structure: **marginal** (predator diets pooled as "animal material")
- **Scores:** data 1 · story 3 · geography 3 · cost 2 · recognition 1 = **10**
- **Tier:** **appendix (access)**
- **Notes:**
  - **Story 3:** a chytrid-era stream. Tadpoles (*Lithobates*, *Hyloscirtus*) were extirpated soon after, so this is a
    real "remove the tadpoles" scenario. Non-algal biofilm and one shredder (*Anchytarsus*) dominate energy flow.
  - **Geography 3:** this would be the first Central American freshwater web. If Gatun is built, it would be the second.
  - **Do not** mix in Barnum et al. 2015 pool/riffle adjacency webs.
  - **Tier change:** the previous appendix (saturation) is now **appendix (access)**. Saturation has lapsed, but the
    matrix could not be obtained. If a local agent downloads S1–S3, the score would rise to roughly data 2–3 and the
    candidate becomes Tier 2 (11–12), subject to the vertical-structure caveat.

## Local retry
- Article landing page (Supporting Information tab): https://onlinelibrary.wiley.com/doi/10.1111/fwb.12131
  - Download **Appendix S1, S2 and S3**. S2 is the consumption matrix (g AFDM m⁻² yr⁻¹, 18 taxa × food types). S3 is
    the tadpoles.
  - Record file names, sizes and sha256.
- DOI resolver: https://doi.org/10.1111/fwb.12131
- Do not use any figure-digitised values from the author PDF.
