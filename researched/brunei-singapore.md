# Brunei & Singapore — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `brunei-singapore` (P3)
**Verdict:**
- **Tier 2:** `singapore-reservoir-6-web` (10, high-curation-risk).
- **Rejected:** `brunei-shelf-ecopath` (EcoBase 192, 13 groups).
- **Not found:** nothing for Brunei Bay, Temburong forest or the Johor Strait.

**Scope:** Brunei Bay, Temburong forest, the Johor Strait and the Singapore reservoirs. Singapore was forwarded here from `sri-lanka` and `cambodia`. The Malaysia sweep covered the neighbouring states.
**Search box:** lat 0.5 to 5.5, lon 103 to 116.

## Sweep log
- **`geo.py 0.5 5.5 103 116 "Brunei,Singapore,Johor,Temasek"`:**
  - **EcoBase:**
    - 192 Brunei Darussalam shelf (Silvestre, Selvanatham & Salleh 1993), **13 groups**, not disseminated.
    - The Malaysian models (155, 169, 304, 305, 414) belong to the Malaysia rows. 469 and 436 are off-row.
  - **Mangal:** 1449 and 1450, West Malaysia *Nepenthes* inquiline webs (Beaver 1985). Off-row and small.
  - **Web of Life, GATEWAy:** nothing.
- **Forwarded lead:** PMC9848559 (**Wilkinson C., Lim R.B.H., Liew J.H., Kwik J.T.B., Tan C.L.Y., Tan H.H., Yeo D.C.J. 2022. Empirical food webs of 12 tropical reservoirs in Singapore. *Biodiversity Data Journal* 10:e86192. DOI 10.3897/bdj.10.e86192. CC BY**). Opened as follows:
  - the Europe PMC REST full-text XML;
  - the Europe PMC `supplementaryFiles` zip.
  - `bdj.pensoft.net` is blocked by the allowlist, but the same files came through Europe PMC, so no local retry is needed.
- **Web search** (verbatim):
  `Brunei Bay OR Temburong OR "Johor Strait" OR "Singapore" mangrove OR forest food web trophic network Ecopath diet matrix`
  → no Brunei or Singapore model. Hits:
  - a Sungai Pulai (Johor) mangrove-mudflat **stable-isotope** study (isotope-only, so rejected; it is also Malaysian);
  - a Brunei Bay fish-diet bachelor thesis cited in a reference list (not a web, not obtainable).

## Tier 2

### singapore-reservoir-6-web — Tier 2 (score 10; high-curation-risk)
- **Source:** Wilkinson et al. 2022, *BDJ* 10:e86192 (above).
- **Data actually published:** of the 12 reservoir webs, **only Reservoir 6 has data files** (Supplementary material 2, `MixingModelInputs_Res6`).
  - Contents: `Reservoir 6 TrophicLinks.csv`, `Reservoir 6 Predation Matrix.csv`, `Reservoir 6 Importance Matrix.csv`, per-taxon isotope inputs, and an R script (Supplementary 1).
  - The paper itself gives, for all 12 reservoirs, the taxon presence table and network indices.
- **Read (Res 6):** `Metadata.csv` lists **22 nodes**:
  - 4 producers: periphyton, phytoplankton, riparian plants, riparian grasses;
  - 7 invertebrate groups: bivalves, gastropods, chironomids, decapods, odonates, trichopterans, copepods;
  - 11 fish, by 2–3-letter codes (CM, COr, CT, OM, GAu, CS, GA, SF, MJ, OG, HB).
  - `TrophicLinks.csv` has **101 links, all flagged important**.
- **Method caveat:** diet fractions are posterior medians from **Bayesian isotope mixing models (simmr)**, with candidate sources informed by gut-content analysis. This is close to the "isotope-only / model-inferred" rejection precedents. A verifier should decide whether GCA-guided mixing-model links count as empirical; the paper calls them "empirical food webs".
- **Curation:** decode the fish codes against the paper's taxon table. The plausible matches are not verified.
  - Res 6 is a forest reservoir (built 1974, sampled Dec 2015–Feb 2016).
  - The species pool across reservoirs includes *Channa micropeltes*, *C. striata*, *Cichla* spp., *Oxyeleotris marmorata*, *Osphronemus goramy*, *Geophagus altifrons*, *Scleropages formosus*, *Potamotrygon motoro* and others.
- **Story:** a tropical city's drinking-water reservoirs run by introduced peacock bass, snakeheads and cichlids, alongside native gobies and arowana.
- **Scores:** data 2 (one of 12 webs; mixing-model weights) · story 3 · geography 2 (freshwater, Singapore) · cost 2 (decode codes) · recognition 1 = **10**.

## Rejected
- **brunei-shelf-ecopath:** EcoBase 192, 13 groups (below 15), not disseminated.
- **Sungai Pulai mangrove isotopes:** isotope-only, Malaysia. Not ledgered.
