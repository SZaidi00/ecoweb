# Maldives & Lakshadweep atolls — Stage 1 sweep: not buildable

**Researched:** 2026-12-21 · **Part D row:** `maldives-lakshadweep` (P3)
**Verdict:** **not buildable.**
- No Tier 1/2 candidate was found.
- No new ledger rows were added.

**Scope:** the Maldivian atolls and the Lakshadweep lagoons. The coral sweep had no rows here.
**Search box:** lat −1 to 14, lon 71 to 75.

## Sweep log
- **`geo.py -1 14 71 75 "Maldives,Lakshadweep,Kavaratti,Agatti,Laccadive,Baa,Male"`:**
  - **Mangal, Web of Life, GATEWAy:** nothing.
  - **EcoBase:** only the mainland Indian shelf models 574 and 147, which are outside this row.
  - A regex over the EcoBase index for Maldiv, Lakshad, Laccad and Kavaratti returned no model.
- **Web search** (verbatim):
  `Maldives OR Lakshadweep atoll reef Ecopath OR "trophic model" OR "food web" diet matrix functional groups`
  → no Maldives or Lakshadweep mass-balance model or diet matrix. Lakshadweep returned nothing. Maldives hits:
  - a North Malé Atoll predator–planktivore reef study (*Coral Reefs* 2024, DOI 10.1007/s00338-024-02514-8);
  - a stable-isotope study of fishery-target predators' planktonic reliance (PMC);
  - Newcastle PhD theses (Zhu 2019; a reef-predator trophodynamics thesis).

  All of these are isotope-based or partial predator subwebs, so they are rejected under the isotope-only and partial-subweb precedents. None is ledgered.
  - The Uvea atoll Ecopath (New Caledonia) appeared again. It was already forwarded to `melanesia-west-polynesia` from `wio-islands`.
