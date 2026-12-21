# Sweden — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `sweden` (P2)
**Verdict:** NOT BUILDABLE as swept. One appendix lead, `kattegat-ewe-pilot`, is marked local-retry because its host
is blocked. The Swedish benthic trophic networks were rejected as link-inferred. There are no inland (lake, tundra,
alvar) leads.

**Scope:** Lake Erken, Abisko subarctic, Gotland alvar and the Swedish west coast. The Baltic proper is already built
(`baltic-sea-ecopath`). Finland swept the Bothnian Bay. Search box: lat 55 to 69.1, lon 11 to 24.2.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords sweden, swedish, abisko, uppsala, vanern, vattern, gotland, oland, stockholm, bothnia, kalix, ume, lund, scania, tornetrask, asko) → 0.
- **Mangal:**
  - 909 Elberling & Olesen 1999, Latnjajaure flower visitors (pollination only);
  - 1051 Hadfield flea networks (host–parasite);
  - 1533 Kuusela 1979 (Finland, already handled by the Finland sweep).
- **EcoBase:** Baltic 188/608 (`baltic-sea-ecopath` built); Tomczak Gulf of Riga-region 492–494 (12 groups; already
  ledgered under Lithuania/Estonia/Poland); others off-row.
- **Web search** (verbatim):
  `Sweden "food web" OR Ecopath "Lake Erken" OR Abisko OR "Gullmar" OR Kattegat OR "Himmerfjärden" OR "Öland" OR "Gotland" OR "Lake Mälaren" diet matrix trophic network published`
  → results:
  - Garrison et al. benthic invertebrate trophic networks (Zenodo 6584963, Dryad; *Ecol. Evol.* 2022, DOI 10.1002/ece3.8975);
  - the SLU Aqua 2026 Baltic EwE description (Baltic already built);
  - a **Kattegat EwE/ENA pilot** (Swedish Institute for the Marine Environment report 2025:3);
  - the Baltic Proper Ecopath supplement (*Ambio* 2018, already covered).
  - Nothing for Erken, Abisko, Gotland, Öland or Mälaren.
- **Access:** havsmiljoinstitutet.se is blocked by the session host allowlist. The Zenodo API works.

## Candidates
### kattegat-ewe-pilot — appendix (access; host blocked; local-retry)
- Belgrano A., Tomczak M.T. 2025. Kattegat food-web pilot assessment for MSFD descriptor D4 using EwE and Ecological
  Network Analysis. Swedish Institute for the Marine Environment (SIME) report 2025:3.
  https://www.havsmiljoinstitutet.se/sites/default/files/2025-06/sime-report-2025-3.pdf
- Group count and diet-matrix publication are unknown. The search snippet names cod, plaice, seals and benthos.
- Provisional score: data 1 · story 2 (Kattegat cod collapse) · geography 1 (marine) · cost 2 · recognition 1 = **7**.

## Leads screened and rejected
- **swedish-coast-benthic-trophic-networks** (ledgered as rejected): Garrison et al. 2022. Per the Zenodo
  description, the webs were "constructed from biodiversity monitoring data and **known trophic links**", meaning
  literature links projected onto local species lists. That is link extrapolation, rejected per the model-inferred
  precedent. It is also benthic-invertebrate-only, a partial subweb.
- Lake Erken, Abisko/Torneträsk (the Latnjajaure Mangal network is pollination only), Gotland/Öland alvar, Mälaren,
  Gullmar fjord: no food-web data found. This is a gap.

## Local retry
- `kattegat-ewe-pilot`: fetch the SIME PDF above. Check the group count and whether the diet matrix is tabulated.
