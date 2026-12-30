# Venezuela: Orinoco basin — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `venezuela-orinoco` (P1)
**Verdict:** two **Tier 2** candidates:
- `ne-venezuela-shelf-ecopath`: matrix read from the open source scan.
- `llanos-stream-fish-webs`: open article; the diet supplement was not readable here, so it is **local-retry**.

**Scope:** the Venezuelan Llanos, the Orinoco delta, Lake Valencia, Guri reservoir. Search box: lat 0.6 to 12.5,
lon −73.5 to −59.8. This overlaps `venezuela-coast-abc` (P2) and `trinidad-tobago`.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords orinoco, llanos, valencia, guri, maracaibo, apure, venezuela) → 0.
- **Mangal** →
  - Seifert 1979 *Heliconia bihai* insect community (network 1502, Venezuelan cloud forest): 7 nodes, 11 interactions,
    `all_interactions: false`. Rejected (richness). Not ledgered.
  - Hadfield "Guriev" (Kazakhstan; keyword noise).
- **EcoBase** (box) →
  - **282 "Venezuela shelf"** (16 groups, 1980, dissemination true; Mendoza 1993);
  - 268 Gulf of Paria (ledgered under `trinidad-tobago`);
  - regional and open-ocean models (24, 28/29, 42, 423 Colombia, 459, 460; other rows).
- **Web search** (verbatim):
  `Winemiller 1990 "Spatial and temporal variation in tropical fish trophic networks" Caño Maraca llanos food web matrix data`
  → results:
  - Winemiller 1990, *Ecol. Monogr.* 60(3):331–367 (citation only; no matrix deposit found);
  - **Peterson et al. 2017**, Neotrop. Ichthyol. (SciELO, open);
  - Caño Maraca metacommunity (Neotrop. Ichthyol. 2018, DOI 10.1590/1982-0224-20180074; assemblage structure only);
  - TAMU lab reprints (host blocked).
- **SciELO** (www.scielo.br, allowed): Peterson et al. 2017 HTML read: "Seasonal variation in fish trophic networks in
  two clear-water streams in the Central Llanos region, Venezuela", DOI 10.1590/1982-0224-20160125.

## Candidates

### ne-venezuela-shelf-ecopath — Tier 2 (score 10)
- **Source:** Mendoza J.J. 1993, "A preliminary biomass budget for the northeastern Venezuela shelf ecosystem",
  pp. 285–297 in Christensen & Pauly (eds), *Trophic models of aquatic ecosystems*, ICLARM Conf. Proc. 26.
  - Open WorldFish scan, already held: `dl/cp26/cp26.pdf`, 6,991,183 B, sha256 5b4da935….
  - **Table 4** (book p. 292, PDF p. 303) has the diet composition: 16 prey rows × 13 predator columns. It was read
    from a 150 dpi render.
  - The matrix matches the EcoBase 282 XML to 2 decimals. Spot check: small sharks column, .03/.03/.06/.15/.06/.02/.02/
    .07/.25/.32 vs XML .0275/.03/.055/.15/.0565/.02/.02/.07/.251/.32.
- **Nodes (16):** small sharks, scombrids/barracudas, snappers/groupers, carangids, mackerel, squid, other demersal
  fishes, catfish, grunts, croakers, small pelagics (Spanish sardine *Sardinella aurita*), zooplankton, heterotrophic
  benthos, phytoplankton, benthic producers, detritus.
- **Story:** an Orinoco-plume and upwelling shelf that carries Venezuela's sardine fishery. Small pelagics are a
  wasp-waist node (they are 25 to 74 % of most piscivore diets).
- **Scores:** data 3 · story 2 · geography 1 (marine) · cost 3 · recognition 1 = **10**.
- Belongs as much to `venezuela-coast-abc` (Cariaco/Margarita shelf); it is ledgered once, here.

### llanos-stream-fish-webs — Tier 2 (provisional, score 11; local-retry for the supplement)
- **Source:** Peterson C.C., et al. 2017, *Neotropical Ichthyology* 15(2): e160125, DOI 10.1590/1982-0224-20160125
  (open; SciELO).
  - Two clear-water Central Llanos streams over 4 seasonal surveys: 69 fish species, 20,347 fish, and **4,516 stomachs
    dissected**.
  - The diet data are in supplements S1 and S3 (an xlsx and PDFs on minio.scielo.br).
  - The authors note the webs are fish-centric: there are many nodes but **no links among invertebrates and their
    resources**, as in `minneriya-reservoir-fish-web`.
- **Aggregation:** fish trophic guilds plus food categories → 15–25 nodes, as unions of observed links with
  volumetric weights where the source gives them.
- **Scores (provisional):** data 2 · story 2 (flood-pulse seasonality: diet diversity drops 71 % in the dry season) ·
  geography 3 (first Orinoco/Llanos web) · cost 2 · recognition 2 = **11**.

## Local retry
- **minio.scielo.br** supplement files for article WFMzgXRgRKqtCPhrGMkFjsv: 73eae9a3….xlsx, 3a0ffc8e….pdf,
  5837d891….pdf, a299ef1d….pdf. The host is blocked here, and no host request was made (the user is asleep). Confirm
  that S3 is a species × food-item volumetric table per stream and season.
- Winemiller 1990, *Ecol. Monogr.* 60:331–367 (Caño Maraca, Caño Volcán; large gut-content webs): Wiley/JSTOR,
  paywalled. Check whether an appendix matrix exists. **Low priority.**

## Leads screened and rejected (not ledgered)
- Heliconia phytotelm insect web (Mangal 1502): 7 nodes.
- Caño Maraca metacommunity 2018: assemblage data only.
- Lake Valencia, Guri, Orinoco delta: nothing found.
