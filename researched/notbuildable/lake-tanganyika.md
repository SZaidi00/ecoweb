**Revisit of:** implemented/researched/africa-research.md (Part B, saturation gate lapsed 2026-12-20)

# Lake Tanganyika (Burundi sector, pelagic), East Africa — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`lake-tanganyika`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (biome-saturation gate; also too coarse)` in `implemented/researched/africa-research.md`:
  "Moreau, J. & Nyakageni, B. — pelagic trophic model, Burundi sector (7 Ecopath groups; EcoBase 193) … 7 groups is
  below satisfying cascade richness even before the saturation gate. A modern, higher-resolution model would be needed."
- **Stage 2** (`implemented/verified/africa.md`) confirmed it record-only, with the full author list: Moreau, Nyakageni,
  Pearce & Petit 1993, pp. 138–143 in ICLARM CP 26; EcoBase 193 = 7 groups. "Stays appendix — saturated + 7 groups too
  coarse, as recorded."
- **Note:** this candidate carried a second, non-saturation reason (coarseness). Part B listed it anyway, so it is
  re-assessed here.

**Duplicate check:** no Lake Tanganyika web in `data/webs/` (`grep -il tanganyika` → 0). Not built.

## Sweep log
- Open scan of ICLARM CP 26 from the WorldFish Digital Archive (hdl 20.500.12348/2905). Bitstream
  `7bbcce86-4ac9-48fa-bf43-eccad96d9f82` → `cp26.pdf`, 6,991,183 B, sha256
  `5b4da9358fd3b31b920f1008483d4808cb85618acb211f7af4b21666ba84b353`, downloaded for the `lake-victoria` revisit.
- Chapter at **PDF pp. 149–154** (book pp. 138–143), rendered with `pdftoppm` and read visually (scan; no text layer).
  - **Table 3** (book p. 140): diet composition (% by weight) of the major trophic groups, for the 1974–1976 and
    1980–1983 periods (caption paraphrased from a low-resolution render). 5 consumer rows × 7 prey columns, with sources.
  - **Table 1** (book p. 139) lists the **7 model groups**: *Lates* spp. (3 capitaines: *L. mariae*, *L. microlepis*,
    *L. angustifrons*, pooled), *Luciolates stappersii*, *Limnothrissa miodon*, *Stolothrissa tanganicae*,
    zooplankton, phytoplankton, detritus.
  - Also present: Table 2 (Q/B), Table 4 (production/biomass/food intake), Table 5 (mixed trophic impacts), and flow
    charts (Figs. 2–3) for both periods.
- EcoBase 193 not re-queried: the printed matrix supersedes it, and Stage 2 already confirmed the 7 groups.
- Not searched: modern higher-resolution Tanganyika models (e.g. later EwE models of the whole lake). That would be a
  new lead, not this candidate.

## Candidate

### Lake Tanganyika pelagic zone, Burundi sector — `lake-tanganyika`
- **Biome / Region:** freshwater (Rift great lake, pelagic) · Africa · **Lat/Lng (approx):** −3.9, 29.3
- **Source:** Moreau, J., Nyakageni, B., Pearce, M. & Petit, P. (1993). Trophic relationships in the pelagic zone of
  Lake Tanganyika (Burundi sector). pp. 138–143 in Christensen, V. & Pauly, D. (eds) *Trophic Models of Aquatic
  Ecosystems*. ICLARM Conf. Proc. 26.
- **Data access:** ASSUMED — the weighted diet matrix (Table 3) is printed and legible in the open WorldFish scan.
- **Raw size:** **7 groups** / ~17 non-zero diet cells (5 consumers).
- **Aggregation plan:** **none possible.** The source resolution is 7 nodes, and the salmon rule forbids splitting
  pooled groups (e.g. the three *Lates* species) without sourced diet data.
- **Data type:** weighted · **Provenance:** empirical
- **Scores:** not scored. Hard gate "plausible aggregation to 15–25 nodes" **fails** (7 < 15).
- **Tier:** **rejected** (richness). The saturation reason has lapsed, but the source is too coarse for the product's
  15-node floor.
- **Notes:** The story would be clupeids (*Stolothrissa*/*Limnothrissa*) ↔ *Luciolates*/*Lates*, the backbone of the
  lake's fishery. **Revisit only via a different, higher-resolution Tanganyika model** (new Stage 1 lead).
