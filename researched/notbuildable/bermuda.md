# Bermuda — Stage 1 sweep: not buildable

**Researched:** 2026-12-21 · **Part D row:** `bermuda` (P3)
**Verdict:** **not buildable.**
- No Tier 1/2 candidate was found.
- No new ledger rows were added.

**Scope:** Harrington Sound and the Bermuda reef platform.
**Search box:** lat 31.5 to 33, lon −65.5 to −64.

## Sweep log
- **`geo.py 31.5 33 -65.5 -64 "Bermuda,Harrington,Sargasso"`:**
  - **Mangal, Web of Life, GATEWAy:** nothing.
  - **EcoBase:** only the ocean-basin North Atlantic models 111/112 (Vasconcellos & Watson 2004), which are off-row.
  - A regex over the EcoBase index for Bermuda and Sargass returned no model.
- **Web search** (verbatim):
  `Bermuda reef OR "Harrington Sound" Ecopath OR "food web" OR "trophic model" lionfish parrotfish diet matrix functional groups`
  → no Bermuda or Harrington Sound web or model. Hits:
  - a 2020 *Front. Mar. Sci.* Bermuda lionfish stable-isotope study (10.3389/fmars.2020.00435). Isotope-only, a single invader's niche, so rejected under precedent.
  - a northern Gulf of Mexico reef EwE with lionfish. Off-row (US Gulf), and not separately ledgered in `us-gulf-florida`; it can be screened there in an addendum.
  - a Puerto Rico reef Ecopath (off-row; the Caribbean rows cover it).

## Rejected (not ledgered)
- **Bermuda lionfish isotope study:** isotope-only, no community matrix.
