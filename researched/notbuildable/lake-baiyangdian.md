**Revisit of:** implemented/researched/asia-research.md (Part B, saturation gate lapsed 2026-12-20)

# Lake Baiyangdian, North China Plain — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`lake-baiyangdian`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (biome-saturation gate)` in `implemented/researched/asia-research.md`: "Wang et al. (2022)
  … *Frontiers in Environmental Science* — open; quantitative food webs at five time points (1958, 1980, 1993, 2009,
  2019) with weighted metrics … Otherwise remarkable — a 60-year, five-snapshot quantitative web series tracking
  hydrological engineering. First in line behind Lake Victoria if a freshwater slot opens." No group count; no scores.
- **Stage 2** (`implemented/verified/asia.md`) confirmed it record-only and corrected the first author to Yang: Yang, W.,
  Fu, X., Li, X. & Yang, Y. 2022, *Front. Environ. Sci.* 10:987600, DOI 10.3389/fenvs.2022.987600.

  No matrix was opened.

**Duplicate check:** no Baiyangdian web in `data/webs/` (`grep -il baiyangdian` → 0). Not built.

## Sweep log
- EuropePMC `search?query=DOI:10.3389/fenvs.2022.987600` → **0 hits**: the Frontiers article is not in PMC. The
  frontiersin.org host is outside this session's network, so the original article page was not opened.
- EuropePMC `search?query=baiyangdian food web ecopath` → 6 hits, incl.:
  - **PMC12334362**: Ecology and Evolution 2025, 15:e71934, DOI 10.1002/ece3.71934. "New Approaches to Assess Food Web
    Stability in Aquatic Ecosystems: A Case Study on Baiyangdian Lake". Uses "outputs from an Ecopath model (1958–2019)".
  - PMC12579968: Ecol. Evol. 2025, 15:e72416, 2023 stable-isotope study. Not a link matrix.
- PMC article page read (abstract, captions, file list). The direct PMC supplement link
  (`/articles/instance/12334362/bin/ECE3-15-e71934-s001.docx`) returned a **reCAPTCHA challenge page** (21,547 B HTML).
  Not bypassed.
- EuropePMC `GET /PMC12334362/supplementaryFiles` → `supp.zip` (597,529 B, sha256
  `09018626759824704aff9ef35ea0315962a27d76a6efcd220d14ed6e2456439b`). It contains `ECE3-15-e71934-s001.docx` (54,154 B,
  sha256 `369cee9c2b4a095350d3b7a8db0996cbef0020667e284c076cffc0d95f6237e7`), parsed with `python-docx`: 16 tables.
  - **Table S2: "Diet matrix of BYD Lake species from the 1950s to 2020s (obtained from Yang et al. (2022))"**, five
    13 × 13 tables (header plus 12 groups) for 1958, 1980, 1993, 2009 and 2019, in %. "The groups as consumers run across
    the columns and groups as prey run down the rows."
  - **The 12 groups:** Detritus, Submerged macrophytes, Phytoplankton, Zooplankton, Meiofauna, Mollusks, Herbivorous
    fish, Filter-feeding fish, Fingerlings, Small omnivorous fish, Large omnivorous fish, Carnivorous fish.
  - Also present: Table S1 (B per period, P/B, Q/B); Table S3 (Ecopath outputs incl. trophic levels, per period);
    Table S4 (Jacobian matrices).

## Candidate

### Lake Baiyangdian, Hebei, China — `lake-baiyangdian`
- **Biome / Region:** freshwater (large shallow lake/marsh complex) · Asia · **Lat/Lng (approx):** 38.9, 116.0
- **Source:** Yang, W., Fu, X., Li, X. & Yang, Y. (2022). Temporal changes of the food web structure and function driven
  by changes in hydrological regimes and water quality in a large shallow lake. *Frontiers in Environmental Science*
  10: 987600. DOI 10.3389/fenvs.2022.987600. Diet matrices republished in the open supplement of the 2025 *Ecology and
  Evolution* 15:e71934 (PMC12334362), Table S2.
- **Data access:** ASSUMED — weighted diet matrices for all five periods obtained and parsed (files and checksums above).
- **Raw size:** **12 groups** (11 living + detritus) per period. ~45–50 non-zero diet cells per period.
- **Aggregation plan:** **none possible.** The source resolution is 12 nodes, and the fish guilds cannot be split
  without sourced diet data.
- **Data type:** weighted · **Provenance:** empirical (single Ecopath model series)
- **Scores:** not scored. Hard gate "plausible aggregation to 15–25 nodes" **fails** (12 < 15).
- **Tier:** **rejected** (richness). The saturation reason has lapsed, but the opened matrix is coarser than Stage 1
  implied.
- **Notes:**
  - The five-snapshot series is a genuine asset: 1958 → 2019 shifts in filter-feeder and detritus loops.
  - It would only become buildable if the product lowered its node floor, or a finer-resolved Baiyangdian model were
    published.
  - **Not to be confused with** the 2023 isotope study (PMC12579968), which is not a link matrix.
