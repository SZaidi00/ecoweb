# Lake Chad ECOPATH II model ("normal" period) — Stage 2 verification

**Verified:** 2026-12-24 · **Research file:** `implemented/researched/lake-chad-ecopath-research.md` (moved from `implemented/verified/lake-chad-ecopath.md`)
**Stance:** research treated as wrong until proven right. The open WorldFish ICLARM CP 26 scan was independently
re-downloaded, byte- and SHA-256-verified, and Table 2 (scan has no text layer) transcribed independently from 250- and
400-dpi renders with per-column sums and programmatic link/self-loop/isolation checks.
**Scope:** the single candidate `lake-chad-ecopath` from `implemented/verified/lake-chad-ecopath.md` (ledger row
`lake-chad-ecopath`, `ECOSYSTEMS.md` l.650). Only the 1970–72 "normal"-phase model was checked; the drought phase was
never modeled and is not part of this candidate.

## Verdict table

| Candidate id | Tier | Verdict | Evidence | Corrections |
|---|---|---|---|---|
| `lake-chad-ecopath` | 1 (score 15) | **corrected** (matrix fully obtained and verified; Tier 1 confirmed, score 15 holds) | Citation, open WorldFish PDF (exact 6,991,183 bytes + SHA-256 match), **Table 2** ("Feeding matrix of species groups in Lake Chad from Lauzanne (1983) in % (weight)") on book **p. 158 = PDF p. 169**, and raw 15-node usability all verified. All **12 consumer predator columns sum to 100%** (rows 1–15 are 15 prey groups; groups 13–15 phytoplankton, macrophytes, detritus are basal and have no predator columns). Table 1 (book p. 156 = PDF p. 167) supplies biomass/P/B/Q/B/EE/GE parameters for the 14 living groups; guild membership lists confirmed in chapter text (book pp. 155–156). | **Link and self-loop counts were wrong:** verbatim non-zero cells = **74**, but diagonal self-loops = **6**, not 5 — Stage 1 missed the **Zooplankton 5% self-loop (prey row 12 × predator col 12)**. Removing self-loops leaves **68 between-group weighted links**, not 69 (raw self-loop list: *Lates* 1%, medium predators 1%, small predators 1%, benthic invertebrates 1%, insects 15%, **zooplankton 5%**). Stage 1's col-10 check string `1+1+1+1+95` sums to 99, not 100 — there are actually **five** 1% cells above detritus 95% in col 10 (rows 10, 11, 12, 13, 14), so the col-10 sum of 100 is right. Minor access-label contradiction ("ASSUMED" despite Table 2 read in full) resolved to **VERIFIED**. Data-access hard gate is **closed**. |

## Verified source and access

- **Citation (verbatim from chapter title and running citation block, book p. 153 = PDF p. 164):**
  Palomares, M.L.D., K. Horton & J. Moreau (1993). "An ECOPATH II model of the Lake Chad system", p. 153–158. In
  V. Christensen & D. Pauly (eds.), *Trophic Models of Aquatic Ecosystems*. ICLARM Conf. Proc. 26, 390 p. ICLARM
  Contribution No. 917 (footnote on p. 153). **Exact as cited by Stage 1.** Next chapter's references/text start after
  p. 158; chapter pages are 153–158 = PDF pp. 164–169 (PDF page = book page + 11, confirmed on every page).
- **Diet source citation (confirmed via Crossref and chapter reference list on book p. 158 = PDF p. 169):**
  Lauzanne, L. (1983). "Trophic relations of fishes in Lake Chad", p. 489–518. In J.P. Carmouze, J.R. Durand & C. Lévêque
  (eds.), *Lake Chad: ecology and productivity of a shallow tropical ecosystem*. W. Junk, The Hague. Series:
  *Monographiae Biologicae* **53**: 489–518. DOI **`10.1007/978-94-009-7266-7_16`** resolves (Crossref title, author
  Laurent Lauzanne, year 1983, pages 489–518 all match). Lauzanne 1983 itself was not needed for the matrix: the chapter's
  Table 2 explicitly reproduces the feeding matrix "from Lauzanne (1983)".
- **Open PDF (independently re-downloaded HTTP 200, no login):**
  - Handle `https://hdl.handle.net/20.500.12348/2905` (WorldFish Digital Archive item *Trophic models of aquatic
    ecosystems*, ICLARM 1993, Open access).
  - Bitstream URL: `https://digitalarchive.worldfishcenter.org/server/api/core/bitstreams/7bbcce86-4ac9-48fa-bf43-eccad96d9f82/content`
  - Size: **6,991,183 bytes**; SHA-256: **`5b4da9358fd3b31b920f1008483d4808cb85618acb211f7af4b21666ba84b353`** — both
    exact matches to Stage 1. `pdfinfo`: 402 pages, unencrypted, 611×841 pt, scanned images with no text layer.
  - **Rights / attribution:** front matter (PDF p. 3) prints ISBN 971-1022-84-2 and publisher (ICLARM, Manila, with ICES
    and DANIDA) but **no Creative Commons license and no © line on that page** (same as Lake Victoria verification).
    Open-access agency proceedings scan: give full attribution to Palomares, Horton & Moreau (1993), ICLARM Conf. Proc.
    26, and cite the WorldFish archive URL; do not label it CC-BY.
- **EcoBase model 283:** not re-queried (Stage 1 recorded 15 groups, consistent with Table 1's 14 living groups + detritus).
  Moot for data access because the primary printed matrix is fully obtained above.

## Verified Table 2 transcription (values in % by weight, verbatim; weights = value ÷ 100)

**Orientation (Stage 1 correct):** **prey are rows (1–15)**, **predators are numbered columns (1–12)**. Column header
numbers match prey group numbers 1–12 only — prey rows 13–15 (phytoplankton, macrophytes, detritus) are basal and have
no diet rows. `-` = 0.

Column key (predators):
`1` *Lates niloticus* · `2` Medium predators · `3` Small predators · `4` *Alestes macrolepidotus* · `5` Benthivores ·
`6` Detritivores · `7` Zooplanktivores · `8` *Sarotherodon galilaeus* · `9` Shrimps · `10` Benthic invertebrates ·
`11` Insects · `12` Zooplankton.

| Row / prey group | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | Off-self predators eating this prey |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1. *Lates niloticus* | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2. Medium predators | 20 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 |
| 3. Small predators | 5 | 10 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2 |
| 4. *Alestes macrolepidotus* | 5 | 5 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| 5. Benthivores | 10 | 5 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| 6. Detritivores | 10 | 10 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| 7. Zooplanktivores | 10 | 24 | 20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| 8. *Sarotherodon galilaeus* | 35 | 10 | 10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3 |
| 9. Shrimps | 4 | 25 | 5 | 2.5 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5 |
| 10. Benthic invertebrates | 0 | 5 | 5 | 2.5 | 70 | 5 | 0 | 0 | 0 | 1 | 10 | 0 | 6 |
| 11. Insects | 0 | 5 | 24 | 20 | 2 | 3 | 0 | 0 | 0 | 1 | 15 | 0 | 6 |
| 12. Zooplankton | 0 | 0 | 0 | 0 | 1 | 1 | 70 | 1 | 10 | 1 | 19 | 5 | 7 |
| 13. Phytoplankton | 0 | 0 | 0 | 0 | 1 | 1 | 15 | 84 | 1 | 1 | 1 | 84 | 8 |
| 14. Macrophytes | 0 | 0 | 0 | 70 | 20 | 5 | 5 | 10 | 1 | 1 | 25 | 1 | 9 |
| 15. Detritus | 0 | 0 | 0 | 5 | 3 | 85 | 10 | 5 | 88 | 95 | 30 | 10 | 9 |
| **Predator col sum (%)** | **100** | **100** | **100** | **100** | **100** | **100** | **100** | **100** | **100** | **100** | **100** | **100** | |
| **nz cells in col (incl. self)** | **9** | **10** | **9** | **5** | **7** | **6** | **4** | **4** | **4** | **6** | **6** | **4** | **74 total** |
| **Off-self links in col** | **8** | **9** | **8** | **5** | **7** | **6** | **4** | **4** | **4** | **5** | **5** | **3** | **68 total** |

**Matrix checksums (computed from the table above):**
- **74 non-zero cells** total − **6 self-loops** = **68 weighted off-self edges**.
- **Self-loops omitted** (prey = predator node): (1,1) *Lates* 1.0%, (2,2) medium predators 1.0%, (3,3) small predators
  1.0%, (10,10) benthic invertebrates 1.0%, (11,11) insects 15.0%, (12,12) zooplankton 5.0%. In Stage 3 JSON orientation
  (`prey` → `predator`), these are 6 diagonal `prey == predator` pairs.
- **Column sums are all 100% including self-loops.** Sum of retained edge weights per predator after self-loop omission
  (verbatim weights, NOT renormalized): `[0.99, 0.99, 0.99, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 0.99, 0.85, 0.95]` for
  consumers 1–12 respectively. Note **insects retain only 0.85** because cannibalism is 15% of their diet. Per
  `docs/data-format.md` ("weight = prey's share of predator's diet, taken directly from the cited source") and house
  practice (e.g. Lake Victoria), keep `weight = value ÷ 100` verbatim and disclose omitted self-loops and residual diet
  sums in `licenseNote`; do not invent replacement links. (If the cascade engine renormalizes a predator's incoming
  weights internally, that is engine behavior, not a data edit.)
- **No isolated nodes:** off-self prey count per consumer 1–12 = `[8, 9, 8, 5, 7, 6, 4, 4, 4, 5, 5, 3]` and off-self
  predator count per node 1–15 = `[0, 1, 2, 3, 3, 3, 3, 3, 5, 6, 6, 7, 8, 9, 9]`. Every node has at least one off-self
  connection; *Lates niloticus* has **0 non-cannibal predators** (it is the sole top apex — once its 1% self-loop is
  omitted nothing eats it) and eats 8 non-self prey groups.
- **Vertical structure (computed trophic levels, producers/detritus = 1):**
  - With self-loops, columns ÷ 100: *Lates* **3.57**, medium predators **3.46**, small predators **3.46**, Alestes **2.36**,
    benthivores **2.80**, detritivores **2.11**, zooplanktivores **2.74**, *Sarotherodon* **2.01**, shrimps **2.11**,
    benthic invertebrates **2.04**, insects **2.53**, zooplankton **2.05**; basal 13–15 = **1.0**.
  - With self-loops omitted and columns renormalized to 1: *Lates* **3.54**, medium predators **3.42**, small predators
    **3.38**, Alestes **2.32**, benthivores **2.79**, detritivores **2.10**, zooplanktivores **2.70**, *Sarotherodon*
    **2.01**, shrimps **2.10**, benthic invertebrates **2.02**, insects **2.34**, zooplankton **2.00**.
  - Clean top-to-bottom ordering (*Lates* apex > medium/small predators > benthivores/zooplanktivores > lower consumers >
    basal groups). Fig. 2 (book p. 157 = PDF p. 168, rotated page) plots boxes on this same trophic-level axis (~3.5 for
    *Lates*, ~3.45 medium/small predators, down to 1.0 detritus/phytoplankton/macrophytes).

## Node aggregation, `kind`, and Table 1 parameter checks (no salmon-rule issues)

**15 nodes, 1:1 with the source's model groups — zero pooling, zero splitting, zero invented resolution.** Meets the
15–25 gate exactly at the floor. All group names and numbers below follow **Table 2 numbering** (1–12 consumers, 13–15 basal).

- **Guild membership / aggregation statements verified from chapter text:**
  - **Medium predators (2):** *Bagrus* sp. and *Hydrocynus* sp. (book p. 156 left col).
  - **Small predators (3):** *Eutropius* spp. and *Schilbe* sp. (p. 156 left col).
  - ***Alestes macrolepidotus* box (4) — functional-group nuance:** text (p. 156 left col) says *"The box, represented by
    Alestes macrolepidotus, includes fish species more or less strongly associated with macrophytes and which thus
    ingest periphyton."* It is **not** strictly a single-species box. Recommend `kind: "functional-group"` with an
    aggregation statement naming *A. macrolepidotus* and macrophyte-associated periphyton-ingesting fishes (display name
    can stay "*Alestes macrolepidotus* group" or "Macrophyte-associated fishes (*Alestes* group)" if curator prefers;
    `kind: species` without noting the pool would understate the source's box definition).
  - **Benthivores (5):** *Synodontis* spp., *Heterotis* spp. and *Hyperopisus* sp. (p. 156 left col).
  - **Detritivores (6):** *Citharinus* sp., *Oistichodus* sp. [printed spelling on p. 156 crop; refers to *Distichodus*] and
    *Labeo* spp.
  - **Zooplanktivores (7):** *Alestes baremoze*, *Brachysynodontis* spp. and *Hemisynodontis* sp. (p. 156 left col).
  - ***Sarotherodon galilaeus* box (8) — also a pool:** text (p. 156 left col) says *"The box represented by Sarotherodon
    galilaeus refers to exclusive phytoplanktivores."* Recommend `kind: "functional-group"` with aggregation statement
    ("group represented by *S. galilaeus* pooling exclusive phytoplanktivores") — or, if `species` is used for the named
    representative, still state the pool explicitly in `description`.
  - **Shrimps (9):** *Caridina* sp. and *Macrobrachium* sp. (book p. 155 left col, PDF p. 166). `functional-group`.
  - **Benthic invertebrates (10):** sediment-bottom benthos (molluscs, worms, sediment insects per Lévêque et al. 1983;
    model box B = 18.6 t·km⁻² ww, p. 154–155). `functional-group`.
  - **Insects (11):** vegetation/periphyton-associated insects (chironomids, hemipterids, odonatids, ephemerotids,
    lepidopterids, etc.); model assumption (p. 154–155) that Lauzanne's "terrestrial insects" in fish diets are
    vegetation-associated insects. `functional-group`; disclose this modeling assumption in description/licenseNote if
    insects feature in narrative.
  - **Zooplankton (12):** functional group (Saint-Jean 1983 estimates, p. 154). **Phytoplankton (13)** and
    **Macrophytes (14)** → `functional-group` (or `kind` consistent with other producers in the repo; aggregation
    statement needed for `functional-group`). **Detritus (15)** → `functionalRole: "detritus"`, TL 1.
  - **Only *Lates niloticus* (1)** is cleanly a single species (`kind: "species"`, *Lates niloticus*), per p. 156
    ("The top predator considered here, *Lates niloticus*, is separated from…").

- **Table 1 order ≠ Table 2 order — map parameters by group name, never by row position!**
  - Table 1 order (book p. 156 = PDF p. 167) is: 1 *Lates niloticus*, 2 Medium predators, 3 Small predators,
    4 *Alestes macrolepidotus*, 5 Benthivores, **6 Zooplanktivores, 7 *Sarotherodon galilaeus*, 8 Detritivores**,
    9 Shrimps, 10 Benthic invertebrates, 11 Insects, 12 Zooplankton, 13 Phytoplankton, 14 Macrophytes.
  - Table 2 order has **6 Detritivores, 7 Zooplanktivores, 8 *Sarotherodon***. Positions 6–8 are permuted between the two
    tables.
- **Table 1 biomass values (`metrics.biomass`, in t·km⁻² — text states wet weight, t·km⁻² ww, for macrophytes 2,000, benthos
  18.6, zooplankton 3.40):**
  - *Lates niloticus* **2.43** (in parentheses in Table 1 = estimated by ECOPATH II per caption); Medium predators
    **3.00**; Small predators **2.52**; *A. macrolepidotus* **3.63**; Benthivores **1.98**; Zooplanktivores **5.16**;
    *S. galilaeus* **5.25**; Detritivores **2.12**; Shrimps **2.89**; Benthic invertebrates **18.60** (unbracketed, direct
    estimate); Insects **9.30**; Zooplankton **3.40**; Phytoplankton **2.25**; Macrophytes **2000.00**.
  - **Detritus has no row in Table 1** (14 rows only, all living groups) and **no `B =` value inside its Fig. 2 box**.
    Omit `metrics.biomass` on detritus (do not derive/invent one).
  - Table 1 also prints catch (total 6.4 t·km⁻² in 1971, footnote a), P/B, Q/B (footnote b: from equation on p. 155;
    footnote e experimental for *Lates* and *S. galilaeus*), EE and GE. Note EE for benthic invertebrates is `(0.15)` and
    phytoplankton `(0.77)` / macrophytes `(0.10)` in brackets = Ecopath-estimated. Bracketed P/B values (e.g. *Lates*
    `(0.43)`) are estimated, not independent field measurements. Provenance remains **`empirical`** (one published
    Ecopath model; diet matrix from Lauzanne 1983 stomach-content synthesis, other parameters compiled from the 1983
    Carmouze/Durand/Lévêque monograph contributions — standard Ecopath empirical provenance per house convention).

## Time slice, geography, and story checks

- **Time-slice discrepancy confirmed in source (Stage 1 flag correct):**
  - **1969–1972** appears in the abstract (p. 153: "normal" phase, "the period between 1969 and 1972"), in the macrophyte
    paragraph (p. 154: "'normal' Chad period around 1969–1972"), and in the Fishery section (p. 155 left col).
  - **1970–1972** appears explicitly for the model in Materials and Methods (p. 155: "The Lake Chad model presented here
    was based on the 'normal' period 1970-1972" and "parameters … refer to the 'normal' Chad in 1970-1972").
  - Use **1970–1972** as the model period (with a note that the chapter's abstract/text also give 1969–1972 for the
    "normal" phase; catches are 1971 per Table 1 footnote a). Model is the **"normal" period only** — do not mix with
    the 1973–1977 drought phase (text explicitly says parameters for other periods were unavailable and the model
    represents only one phase, pp. 155–156/158).
- **Spatial scope and pin:** chapter abstract says "energy flow diagram for the whole lake"; intro (p. 153) gives lake
  coordinates **12°–14°20′N, 13°–15°20′E**, enclosed basin area 25,000 km² (and 25,000–25,000+ km² basin; normal-period
  open water 18,000–21,000 km² in 1969–72, p. 154). Proposed pin **(lat 13.1, lng 14.5)** lies well inside the historical
  lake basin — verified. Region transboundary (Chad/Cameroon/Niger/Nigeria) is geographically accurate.
- **Biome / coverage:** `freshwater` correct (shallow Sahelian lake, mean depth 4 m). `data/webs/index.json` currently has
  **90 webs**, of which **4 are `freshwater`** (Itaipu Reservoir, Little Rock Lake, Tapajós River, Tuesday Lake — none in
  Africa). No Lake Chad web exists in `data/webs/`. So **"first African `freshwater`-biome web" holds today** (note:
  `lake-victoria` is also verified Tier 1 and pending implementation — if Victoria ships first, Chad is the first
  **Sahelian / west-central African freshwater** web, still a strong geographic-coverage 3). Hwange is tagged `wetland`,
  and African marine/estuary webs exist, so phrase the claim as "first African freshwater web", not "first African web".
- **Story claims verified against columns:**
  - **"Sarotherodon is 35% of *Lates*' diet — key prey": TRUE.** Col 1: *Sarotherodon galilaeus* **35%** is the single
    largest prey item of *Lates* (next: medium predators 20%, benthivores/detritivores/zooplanktivores 10% each, small
    predators & *Alestes* 5% each, shrimps 4%, cannibalism 1%). Removing *Sarotherodon* directly cuts 35% of the apex's
    raw diet — good apex-basal link narrative.
  - **"*Alestes macrolepidotus* eats 70% macrophytes": TRUE** (prey row 14 macrophytes, predator col 4 = **70%**; plus
    insects 20%, shrimps 2.5%, benthic invertebrates 2.5%, detritus 5%). Qualify in prose as the "*A. macrolepidotus*
    macrophyte-associated box", per p. 156.
  - **"Detritus carries detritivores, shrimps and benthic invertebrates": TRUE** — detritus is **85%** of detritivore
    diet (col 6), **88%** of shrimp diet (col 9), and **95%** of benthic-invertebrate diet (col 10); it is also 30% of
    insect diet (col 11). Phytoplankton is **84%** of both *Sarotherodon* (col 8) and zooplankton (col 12) diets.
  - **Cascade framing (honest for Stage 3):** removing *Lates* (apex) releases its prey rather than collapsing them.
    Strong removal candidates to test in `simulateRemoval` (do not promise a collapse untested): **detritus** (base of
    the 85–95% detritus diet guilds and a major prey of benthivores/zooplanktivores/insects), **phytoplankton** (84% of
    zooplankton and *Sarotherodon* diets), or **zooplankton / benthic invertebrates** (major intermediate links). Removing
    *Sarotherodon* hits Nile perch's largest single prey item and medium/small predators (10% each).
  - Lake shrinkage context is well documented inside the chapter itself (pp. 153–155: 18,000–21,000 km² open water in
    1969–72 → north basin isolated in 1973 → ~1,500 km² open water by 1974 and ~9,000 km² inundated in 1976; macrophytes
    expanding and fish community shifting from migratory species toward marsh species, catch-efficiency and anoxia
    effects). Recognition 3 justified.

## Scores re-check (rubric Section 5)

- **Data quality 3:** verified weighted diet % matrix from published Ecopath model, all columns sum 100, plus biomass
  parameters. Holds.
- **Story potential 3:** flagship apex Nile perch, globally famous lake shrinkage context, strong single-link diet
  dependencies (Sarotherodon 35% of Lates; phytoplankton 84%; detritus 85–95% of basal consumer guilds). Holds — keep
  specific cascade claims tied to engine runs at Stage 3.
- **Geographic coverage 3:** empty Sahelian region on map and `freshwater` biome absent in Africa (subject to Lake Victoria
  shipping order noted above). Holds.
- **Aggregation cost 3:** 15 nodes 1:1 usable raw. Holds.
- **Recognition 3:** Lake Chad shrinkage globally known. Holds.
- **Total 15 → Tier 1. Hard gates all pass.**

## Missed candidates

None (Stage 2 conducted no new candidate sweep; single-candidate revisit file).

## Stage 3 summary (actionable spec)

- **Build candidate:** `lake-chad-ecopath` — **15 nodes, 1:1 with Palomares, Horton & Moreau (1993) Table 2** (book p. 158
  = PDF p. 169), model period **1970–1972** (disclose abstract's 1969–1972 phrasing).
- **Matrix and edges:** use the verified Table 2 above; `weight = value ÷ 100` verbatim, **omit the 6 self-loops** →
  **68 weighted edges**, **0 isolated nodes**. Retained per-consumer weight sums range 0.85–1.00 (insects 0.85 after
  dropping its 15% cannibalism self-loop) — disclose verbatim weights + 6 omitted self-loops in `licenseNote`; do not
  invent filler links. Map by Table 2 node order; **do not map Table 1 rows positionally for groups 6–8**.
- **Nodes & metrics:** `biome: "freshwater"`, `provenance: "empirical"`, `lat: 13.1, lng: 14.5` (representative point
  inside the lake; basin 12–14.33°N, 13–15.33°E). `metrics.biomass` from Table 1 (t·km⁻² wet weight) for all **14 living
  groups** listed above; **omit on detritus**. Use `functional-group` + explicit genus/composition aggregation statements
  for guilds and basal pools (including the *A. macrolepidotus* and *S. galilaeus* boxes as discussed); `Lates niloticus`
  is `species`. Name honestly as Lake Chad whole-lake ("normal" phase) model (whole-lake per abstract), not drought Chad.
- **Citations / attribution:** cite Palomares, Horton & Moreau (1993), ICLARM Conf. Proc. 26, pp. 153–158 (primary matrix
  and parameters) and Lauzanne (1983), *Monographiae Biologicae* 53:489–518, DOI `10.1007/978-94-009-7266-7_16` (underlying
  diet compilation reproduced in Table 2). `sourceUrl` = WorldFish open bitstream or handle `https://hdl.handle.net/20.500.12348/2905`.
  Open agency scan, **no CC license printed** — full attribution in `licenseNote` (plus Lauzanne provenance, omitted
  self-loops, and verbatim-weight sums).
