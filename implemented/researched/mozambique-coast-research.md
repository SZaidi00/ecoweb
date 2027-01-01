# Mozambique coast — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `mozambique-coast` (P3)
**Verdict:**
- **Tier 2:** `maputo-tide-pool-webs` (9).
- **Rejected:** `maputo-bay-ecopath` (EcoBase 248, 10 groups).
- **Not found:** no web or model for Inhambane, the Zambezi delta, Bazaruto, Sofala Bank or Quirimbas.

**Scope:** Maputo Bay, Inhambane, the Zambezi delta and Bazaruto. Interior Mozambique is covered by `malawi-mozambique-interior`.
**Search box:** lat −27 to −10, lon 32 to 41.

## Sweep log
- **`geo.py -27 -10 32 41 "Maputo,Sofala,Inhambane,Zambezi,Bazaruto,Quirimbas,Mozambique,Inhaca"`:**
  - **Mangal:** only the Lake Malawi webs (1465–1467), already ledgered.
  - **GATEWAy:** 8 Mozambique marine webs, F1P1–F1P4 and F2P1–F2P4, at about −25.97, 32.99 (the Maputo Bay shore). All edges are cited "Mendonca et al. (2018)". GATEWAy's Lake Malawi web is out of scope.
  - **EcoBase:** 248, Maputo Bay (De Paula e Silva, Sousa & Caramelo 1993), **10 groups**, not disseminated.
  - **Web of Life:** nothing.
- **Web search** (verbatim):
  `Mozambique Ecopath model Sofala Bank OR "Maputo Bay" OR Zambezi delta OR Bazaruto trophic food web diet matrix`
  → no Mozambican Ecopath or diet-matrix web.
  - A UCT thesis on Sofala Bank banana-shrimp larval transport (physical model, not trophic).
  - A 2025 OOS abstract on larval connectivity.
  - A UCT thesis with **Algoa Bay (South Africa) Ecopath models**. That is outside this row; it is forwarded to `south-africa-estuaries` as an addendum (local-retry, `open.uct.ac.za` blocked).

## Tier 2

### maputo-tide-pool-webs — Tier 2 (score 9)
- **Source:** Mendonça V. et al. 2018. This is the same multi-region tide-pool study as `sao-paulo-tide-pool-webs`,
  `madeira-tidepool-webs` and `plymouth-rockpool-webs`. The title and journal are not confirmed this session; confirm at verification.
- **Data:** GATEWAy bundle, foodwebs F1P1–F1P4 and F2P1–F2P4 (Mozambique; two shore sites × four pools).
- **Read:** **45–58 nodes and 179–362 links per pool.** Links are herbivorous or predacious.
  - Per-pool nodes/links: F1P1 54/244, F1P2 48/257, F1P3 47/218, F1P4 49/295, F2P1 58/362, F2P2 45/179, F2P3 53/266, F2P4 52/257.
  - Taxa, from F1P1: gobies and blennies (*Bathygobius fuscus*, *Antennablennius bifilum*); cone snails, *Morula*, *Tenguella*; hermit crab *Clibanarius*, *Metopograpsus*; brittle stars and the cushion star *Parvulastra*; sponges, ascidians and zoanthids; and about 20 macroalgae (*Caulerpa*, *Sargassum*, *Padina*, *Laurencia*, *Dictyota* and others).
- **Aggregation:** 45–58 → about 20 (lump the algae by group and the sessile filter-feeders). Moderate effort.
- **Story:** a tropical Indian Ocean rock pool, a sister to the Atlantic tide-pool sets already ledgered.
- **Scores:** data 3 · story 2 · geography 1 · cost 2 · recognition 1 = **9**.

## Rejected
- **maputo-bay-ecopath:**
  - **Source:** EcoBase 248. De Paula e Silva R., Sousa M.I., Caramelo A.M. 1993, the Maputo Bay ecosystem model (in the ICLARM CP 26 volume; to confirm).
  - **Reason:** 10 groups, below 15, and not disseminated.

## Forwarded
- **Algoa Bay Ecopath** (UCT thesis, `open.uct.ac.za` blocked) → addendum in `implemented/verified/south-africa-estuaries.md`.
