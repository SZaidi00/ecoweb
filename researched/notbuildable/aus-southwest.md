# SW Western Australia — Stage 1 sweep: not buildable

**Researched:** 2026-12-21 · **Part D row:** `aus-southwest` (P2)

**Verdict:**
- **No Tier 1/2 candidate.**
- The two disseminated EcoBase models (Cockburn Sound, Jurien Bay) have 73–80 groups. Aggregating them to about 22 nodes is not plausible without splitting or pooling decisions, so they go to the appendix on size.
- There is no matrix for Peel-Harvey, Shark Bay, kwongan or jarrah forest.

**Scope:** Peel-Harvey estuary, kwongan heath, Swan River, jarrah forest, Shark Bay. The continental pass ran one Shark Bay query and found nothing.

**Search box:** lat −35.5 to −24, lon 112 to 120.

## Sweep log
- **EcoBase:**
  - 774 Cockburn Sound: Lozano-Montes, Loneragan, Fourie & Wise 2024; 73 groups.
  - 456 Jurien Bay: Lozano-Montes, Loneragan, Babcock & Jackson 2011; 80 groups.
- **Mangal, Web of Life, GATEWAy:** nothing in the box. Mangal 1593 matched the keyword "Swan" but is a Himalayan web.
- **Web search** (verbatim):
  `"Peel-Harvey" OR "Swan River estuary" OR "Shark Bay" OR "Swan-Canning" OR jarrah forest food web model OR Ecopath OR "trophic network" diet matrix Western Australia`
  → results:
  - A DBCA generalised Swan estuary food web. It is conceptual, not a matrix.
  - A WAMSI 4.3.1b PhD on trophic interactions in the Swan–Canning and Wilson Inlet estuaries. It uses stomach contents and isotopes; the published dataset is diet data, not a link matrix.
  - The Cockburn Sound and Jurien Bay EwE models.
  - The North West Shelf JEMS EwE (data.gov.au).
  - A CSIRO Kimberley EwE with 59 groups, which belongs to `aus-top-end-kimberley`.
  - Nothing for Peel-Harvey, Shark Bay or the jarrah forest.

## Appendix
- **cockburn-sound-ewe:** EcoBase 774 (Lozano-Montes et al. 2024; 73 groups). Size.
- **jurien-bay-ewe:** EcoBase 456 (Lozano-Montes et al. 2011; 80 groups). Size; marine-reserve closure story.
- **kimberley-mse-ewe:** CSIRO Kimberley EwE (Boschetti et al.; 59 groups, data-source PDF on per.marine.csiro.au). Size. It belongs to `aus-top-end-kimberley`.
- **nw-shelf-jems-ewe:** North West Shelf Joint Environmental Management Study EwE (data.gov.au dataset). Not opened. Probably large.
