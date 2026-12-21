**Revisit of:** implemented/researched/africa-research.md (Part B, saturation gate lapsed 2026-12-20)

# Lake Turkana (open-water ecosystem), Kenya — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`lake-turkana`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (biome-saturation gate)` in `implemented/researched/africa-research.md`. Source: "Kolding, J.
  (1993). Trophic interrelationships and community structure at two different periods of Lake Turkana: a comparison
  using the ECOPATH II box model + recent isotope work on energy-channel coupling (2025, open at PMC) … the
  boom-and-bust *O. niloticus* fishery of a desert lake is a good story if ever revisited." No group count; no scores.
- **Stage 2** (`implemented/verified/africa.md`) confirmed it record-only: pp. 116–123 in ICLARM CP 26, exact title.

  No matrix was opened.

**Duplicate check:** no Lake Turkana web in `data/webs/` (`grep -il turkana` → 0). Not built.

## Sweep log
- Open scan of ICLARM CP 26 from the WorldFish Digital Archive (hdl 20.500.12348/2905). `cp26.pdf`, 6,991,183 B, sha256
  `5b4da9358fd3b31b920f1008483d4808cb85618acb211f7af4b21666ba84b353`, downloaded for the `lake-victoria` revisit.
- Chapter at **PDF pp. 127–134** (book pp. 116–123), rendered with `pdftoppm` and read visually (scan; no text layer).
  - **Table 1** (book p. 118): input parameters for the two ECOPATH II models (1973, 1987) of the open-water Lake
    Turkana ecosystem. It lists **8 groups**: 1 *Lates* spp., 2 Tigerfish, 3 Small pelagic, 4 Benthic fish,
    5 *Synodontis schall*, 6 Zooplankton, 7 Phytoplankton, 8 Detritus. An external Import also appears.
  - **Table 2** (book p. 119): diet compositions for the two models; consumers 1–6 × prey 1–8 + Import.
  - Also present: Table 3 (predation mortality breakdown) and flow diagrams for 1973 and 1987 (Figs. 2–3).
- The 2025 isotope study (open at PMC) was not opened. It is a stable-isotope energy-channel study, not a link
  matrix, so it is not a build source under the salmon rule.

## Candidate

### Lake Turkana open-water ecosystem, northern Kenya — `lake-turkana`
- **Biome / Region:** freshwater (closed-basin desert alkaline lake) · Africa · **Lat/Lng (approx):** 3.6, 36.1
- **Source:** Kolding, J. (1993). Trophic interrelationships and community structure at two different periods of Lake
  Turkana, Kenya: a comparison using the ECOPATH II box model. pp. 116–123 in Christensen, V. & Pauly, D. (eds)
  *Trophic Models of Aquatic Ecosystems*. ICLARM Conf. Proc. 26.
- **Data access:** ASSUMED — weighted diet table (Table 2) printed in the open WorldFish scan.
- **Raw size:** **8 groups** (6 consumers).
- **Aggregation plan:** **none possible.** The source resolution is 8 nodes, and pooled groups ("Small pelagic",
  "Benthic fish", *Lates* spp.) cannot be split without sourced diet data.
- **Data type:** weighted · **Provenance:** empirical
- **Scores:** not scored. Hard gate "plausible aggregation to 15–25 nodes" **fails** (8 < 15).
- **Tier:** **rejected** (richness). Saturation has lapsed, but the model is too coarse.
- **Notes:**
  - The Stage 1 story hook ("boom-and-bust *O. niloticus* fishery") is not represented as a group in this open-water
    model. Tilapia is not one of the 8 groups; the model covers the pelagic system.
  - **Revisit only via a different, higher-resolution Turkana model** (new lead).
