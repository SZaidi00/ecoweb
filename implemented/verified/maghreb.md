# Verification — Maghreb (Morocco, Western Sahara, Algeria, Tunisia) (Stage 2 of 3)

**Verified:** 2026-12-24 · **Verifier:** Agent B (`foodweb-verify`) · **Source under check:** `implemented/verified/maghreb.md` (Stage-1 sweep dated 2026-12-21; moved on completion to `implemented/researched/maghreb-research.md`)
**Ledger cross-check:** all **4** Maghreb rows in `ECOSYSTEMS.md` §11 (lines 817–820) exist and match `implemented/verified/maghreb.md`: `gulf-of-gabes-ecopath` (Tier 2, score 11) and 3 appendix rows (`morocco-atlantic-ecopath-1985`, `moroccan-mediterranean-ewe`, `nador-lagoon-ecopath`). No extra Maghreb rows exist in the ledger.
**Stance:** research treated as wrong until proven right. The Tier 2 candidate received a **full matrix audit** (diet links, self-loops, `diet_imp` Import, `detritus_fate` flag, `group_seq` mapping, trophic-level cross-check against official balanced `tl`, isolation/topology, a concrete 41→25 whole-group merge and `simulateRemoval` cascade port). Appendix rows were checked at record-only depth, except `moroccan-mediterranean-ewe` where Stage 1's specific local-retry URL was fetched and the full PDF read to close the local-retry question definitively.

## Access environment notes (verified this session)

- **Live EcoBase hosts unreachable / domain lapsed** (same as recorded in `blocked/italy.md`):
  - `http://www.ecobase.org/` redirects to `https://www.buydomains.com/lander/ecobase.org?...` (domain-for-sale lander; final HTTP 403).
  - `https://ecobase.ecopath.org/` and `http://sirs.agrocampus-ouest.fr/EcoBase/php/webser/soap-client.php` both time out on TCP connect (6 s connect timeout exceeded).
- **Working EcoBase access route = pinned public mirror of official EcoBase SOAP caches** (GitHub `idocarmel1/GlobalPPREstimation` at commit **`7b2989fa2afce05130a198f67901d94c48cf7eec`**, 2026-10-04; re-downloaded and sha256-verified this session):
  - Per-model input diet JSON (equivalent to `model_diet_datas.json[model_number]`; both verified identical by `==` and group-by-`group_seq`):
    `https://raw.githubusercontent.com/idocarmel1/GlobalPPREstimation/7b2989fa2afce05130a198f67901d94c48cf7eec/common_reference_data/ecobase/models/<file>.json`
  - Combined input cache: `.../source_data/model_diet_datas.json` — 29,147,099 B, sha256 `0291588b98c858fcab00a3e2e8acfb3f015ce0685514e40fc6238831fc849b3b`
  - Metadata cache: `.../source_data/model_metadatas.json` — 614,131 B, sha256 `d4565656be940d04acbf539c0fb92a90916bb6e99d0735eea5c114980347a06d`
  - Official balanced output (`tl` etc.): `.../source_data/model_datas.json` — 2,517,977 B, sha256 `4842104a0e82b19cbda7f6e0999d82a3859037eada51eef30c8a7dd2cce67f7d`
  - **Cache format caveats (critical for Stage 3):** JSON `group` array order is **scrambled** (not `group_seq` order) — always index by `int(group_seq)` (and `int(prey_seq)`); `diet_descr` is a dict `{"diet": [...]}` for consumers, but **empty string / non-dict** for non-consumers, and `diet` is a **single dict (not a list)** when a consumer has only 1 prey row — normalize types before iterating. `group_name` strings can contain `&amp;` — HTML-unescape.
  - Because this is a third-party cache of the official SOAP output, record the pinned commit + sha256 in provenance/notes and cite EcoBase model number + Hattab et al. 2013 as the model reference.
- **`ricerca.ogs.it` is reachable from this environment** (contrary to Stage 1's blocked-host note): the Aboussalam 2026 PDF downloaded at HTTP 200.
- **Springer endpoints return HTTP 503** (`link.springer.com` article & PDF pages and `static-content.springer.com` ESM URLs all return an 8,734 B HTTP 503 HTML bot-challenge page here) — Springer ESM supplements could not be checked.
- **Hattab 2013 paper full text not obtained**: Elsevier closed (`tdm` license in Crossref; OpenAlex `closed`; HAL record `hal-04374562` has `openAccess_bool: false`, metadata-only; Elsevier API requires key). Abstract obtained verbatim from NASA ADS mirror on `science.gov` (and corroborated by ScienceDirect snippet). This is fine: the matrix is from open EcoBase 739 (`dissemination_allow: "true"`), not from paper tables.

## Verdict table

| Candidate id | Tier | Verdict | Evidence (checked this stage) | Corrections / Stage-3 caveats |
|---|---|---|---|---|
| `gulf-of-gabes-ecopath` | 2 (score 11) | **confirmed** (full matrix audit; access route re-pointed to pinned mirror) | Citation exact via Crossref `10.1016/j.jmarsys.2013.04.017`: Hattab T., Ben Rais Lasram F., Albouy C., Romdhane M.S., Jarboui O., Halouani G., Cury P., Le Loc'h F. (2013), *J. Mar. Syst.* **128:159–174** (Dec 2013), Elsevier BV (paywalled / TDM-only license). EcoBase 739 mirror: `num_group` 41, `dissemination_allow: "true"`, **413 non-zero `proportion` cells** (exact match). 36 consumers; all 36 consumer columns sum with `diet_imp` to **0.999527–1.000450** (3-dp rounding). Official `tl` in `model_datas['739']` reproduced from in-web diets (self-loop-excluded linear solve with in-web renormalization) to **max abs diff 3.8e-05 across all 41 groups** — proves `prey_seq ↔ group_seq` mapping. `group_seq → group_name` map identical between input and output caches. 0 isolated groups after omitting self-loops. Concrete 41→25 whole-group trial merge gives 187 cross-pool links, 0 isolated nodes, and a 6-collapse cascade on removing zooplankton. Score 11 Tier 2 stands. | **413 cells = 404 off-diagonal links + 9 self-loops** (omit 9 self-loops per house convention; list below). `diet_imp` (Import) > 0 on **3 groups**: Atlantic bluefin tuna `0.42` (in-web sum 0.58), Small tuna `0.40` (in-web sum 0.5996), Sea birds `0.143` (in-web sum 0.8569) — diets sum to 1 **only including Import**; Dolphins has `diet_imp = 0`. Omit Import without renormalization per house convention, record in `metrics.import` + node description (`docs/data-format.md` allows partial outgoing sums; `simulateRemoval` normalizes in-web intake). Model period = **2000–2005 average state** (abstract verbatim; metadata `model_year: "2000"`, `model_period: "5"`), area **24,889 km²**, `whole_food_web: "false"` — disclose modeled shelf scope honestly. Story corrections: *Posidonia* biomass is tiny in XML (**0.0458 t/km²**, grazed by 8 groups), so don't present Posidonia as the biomass base; abstract's keystone groups are **low/medium TL groups (zooplankton, benthic molluscs, polychaetes) and sharks** + detrital bentho-pelagic coupling + bottom trawling (widest-ranging impacts); "most trawled Mediterranean shelf" not verbatim in abstract — use "highly exploited / intensively bottom-trawled". Sharks (`tl` 4.355) and Small tuna (`tl` 4.419) also sit at top TL alongside bluefin (4.381) and dolphins (4.339). Pin/scope: metadata `geographic_extent` `BOX(10.1088 33.3935, 13.4973 35.2426)` center ≈ **11.80°E, 34.32°N** — extends east to 13.50°E (slightly outside Stage 1's own 11.6°E search box); disclose pin basis (model box center vs Gulf of Gabès proper ~10.8°E, 34.2°N). Use pinned mirror URLs below. |
| `morocco-atlantic-ecopath-1985` | appendix (score 7; template groups) | **confirmed (record only; self-loop breakdown & extent noted)** — stays appendix | Stanford R., Lunn K. & Guénette S. (2001) "A preliminary ecosystem model for the Atlantic coast of Morocco for the mid-1980s", pp. 314–344 in Guénette, Christensen & Pauly (eds.), *Fisheries Impacts on North Atlantic Ecosystems: Models and Analyses*, Fisheries Centre Research Reports **9(4)**, University of British Columbia — corroborated via FishBase ref 43426, Colléter et al. 2013 ref. 90, Sea Around Us bibliography (title variant "A preliminary model...") and EcoBase reference string. No DOI. EcoBase 654 mirror (`models/654_654_Morocco_(1985).json`): `dissemination_allow: "true"`, `num_group: "38"`, **345 non-zero `proportion` cells** (exact match to "345 diet links"), 36 consumers all summing with `diet_imp` to **1.0000000 ± 1.5e-7**. Generic size-class bin groups confirmed verbatim (`Sm. demersal`, `Med. demersal`, `Med. demersal comm.`, `Lg. demersal comm.`, `V. lg. demersal comm.`, etc.). Score 7 appendix stands. | **345 cells = 331 off-diagonal links + 14 self-loops** (omit 14 self-loops if ever built). 6 groups carry small `diet_imp` (0.0010–0.1569). Metadata `model_year` `"1985"`, `model_period` `"2"` (EcoBase web listing period **1985–1987**), `area` **586,900 km²**, `ecosystem_type` `"open ocean"`, `whole_food_web` `"true"`. Domain box `BOX(-20.4147 20.2568, -5.4065 35.9831)` runs from 20.26°N to 35.98°N and −20.41°E to −5.41°E — includes a large open-ocean/Atlantic Sahara span south of Morocco proper (down to ~20°N), so scope description must be honest. Generic template bins + score 7 keep it appendix; not promoted. |
| `moroccan-mediterranean-ewe` | appendix (access; local-retry; provisional 9) | **confirmed (record only; OGS local-retry closed negatively — NO numeric diet matrix in PDF; proprietary license confirmed)** — stays appendix | Citation exact via Crossref `10.1007/s42974-026-00301-9`: Aboussalam S., Khalil K., Erzini K., Libralato S., Ouissoule I., El Kabdani Y., Elkalay K. (2026), "Structure and functioning of the Moroccan Mediterranean marine ecosystem: a trophic perspective", *Community Ecology* **27(1):57–75** (published online 1 Apr 2026; Crossref license TDM-only). **40 functional groups confirmed** in abstract and Table 1 (21 fish + 12 invertebrates + 2 primary producers + 2 detritus + marine mammals + seabirds + turtles = 40). OGS PDF (`https://ricerca.ogs.it/retrieve/a4d13e8f-da21-447a-8e40-34c2c907d5d1/s42974-026-00301-9.pdf`, HTTP 200, **2,784,056 B**, sha256 `a21d15ebf4e158a3c96f0a4a3df43a7e64f237cce6fd6fa7358ba455f19e8c32`, 21 PDF pages = pp. 57–75) read in full. Table 1 (pp. 62–63) gives TL, Biomass, P/B, Q/B, EE, P/Q, OI only (reference + 1000 Monte Carlo replicate medians/IQRs). **Fig. 2 (p. 64, PDF p. 8) diet matrix is a color-intensity heatmap with NO numbers in cells** (colorbar 0.00–1.00 only; verified by extracting the 300-dpi JPEG image directly and viewing it) — weights cannot be obtained without fabricating them. | **Stage 1's OGS local-retry is closed — retrying that URL will NOT yield a diet matrix.** PDF copyright verbatim: **"© Akadémiai Kiadó Zrt. 2026"** and "Springer Nature or its licensor ... holds exclusive rights to this article under a publishing agreement" — **proprietary / all rights reserved, NOT CC-BY** (Stage 1's "Licence: TDM only" matches Crossref; OpenAlex `is_oa: hybrid` flag is contradicted by the PDF copyright page). Paper notes supplementary material exists online, but all Springer/ESM URLs return HTTP 503 from this environment — ESM contents unverified. Any future revisit needs a numeric ESM diet table fetched from an unblocked network OR native EwE model / author diet file (and clean reuse terms). Minor paper quirk: Study site text prints "longitudes 6° and 2° east" — geographically Cap Spartel to Moroccan-Algerian border is **~6°W to ~3°W (west, not east)**; use ~5°W, 35.5°N if ever pinned. Stays appendix (no promotion). |
| `nador-lagoon-ecopath` | appendix (access; group count unknown; local-retry) | **confirmed (record only; multi-habitat multi-period scope clarified; group count still unknown)** — stays appendix | Citation exact via Crossref `10.1016/j.ecss.2016.01.004`: Bocci M., Brigolin D., Pranovi F., Najih M., Nachite D., Pastres R. (2016; **6 authors**, Stage 1 listed first 4 + et al.), "An Ecosystem Approach for understanding status and changes of Nador lagoon (Morocco): application of food web models and ecosystem indices", *Estuarine, Coastal and Shelf Science* **171:133–143** (March 2016), Elsevier BV. Abstract verified on institutional repository IRIS Ca' Foscari (`https://iris.unive.it/handle/10278/3674733`, HTTP 200 metadata page; copyright `(C) 2016 Elsevier Ltd. All rights reserved`). OpenAlex & Semantic Scholar both report `closed` access (no open PDF). Group count not stated in abstract or repository metadata — **still unknown**. Stays appendix. | Model structure clarification from verified abstract: paper applies food web models **separately per habitat** of Nador lagoon ("As the Lagoon includes different habitats, the methodology was applied to each of them") and compares **present (2000–2010) vs past (1980s) scenarios** using Ecological Network Analysis indices (TST, TR, TPP/TR, cycling efficiency, CCI) + sensitivity analysis — so it is a set of habitat- and period-specific food webs, not one single unpartitioned `nador-lagoon-ecopath` web. Diet tables / group counts still require Elsevier full text (local-retry stands; check whether any habitat × period model has ≥15 resolved groups and a printed/appendix diet matrix). |

**Summary of outcomes:** Tier 1: none in sweep. Tier 2: **1 checked → 1 confirmed** (`gulf-of-gabes-ecopath`), 0 corrected-tier, 0 rejected → **1 Tier 2 row → `verified`**. Appendix: **3 rows record-only checked** (all citations real, specific corrections above, **all remain appendix**; OGS local-retry on Moroccan Mediterranean closed without numeric matrix). Rejected rows in ledger: none. **No new `blocked` rows** (no Tier 1/2 candidate rejected or paywall-blocked; 1 verified candidate survives so region goes to `verified/`, not `blocked/`).

---

## Detailed Stage-3 build spec — `gulf-of-gabes-ecopath` (Tier 2, **confirmed** → ledger `verified`)

### Primary source, citation & provenance
- Citation (Crossref exact, matches EcoBase reference verbatim):
  Hattab T., Ben Rais Lasram F., Albouy C., Romdhane M.S., Jarboui O., Halouani G., Cury P. & Le Loc'h F. (2013). "An ecosystem model of an exploited southern Mediterranean shelf region (Gulf of Gabes, Tunisia) and a comparison with other Mediterranean ecosystem model properties." *Journal of Marine Systems* **128:159–174**. DOI `10.1016/j.jmarsys.2013.04.017`.
- EcoBase model **739** (`model_name: "Gulf of Gabes"`, `country: "Tunisia"`, `author: "Tarek Hattab"`, `doi: "https://doi.org/10.1016/j.jmarsys.2013.04.017"`). Metadata flags: `dissemination_allow: "true"`, `is_fitted: "true"`, `ecosim: "true"`, `ecospace: "true"`, `fisheries: "true"`, `whole_food_web: "false"`, `aquaculture: "false"`, `currency_units: "WetWeight"`, `ecosystem_type: "Continental shelf"`, `area: "24889"` (km²), `num_digits: "3"`. Description in metadata: "The model represents the average state of the ecosystem ... between **2000 and 2005**. It includes 41 functional groups ... and also considers the fishing activities in the area (five fleets...)".
- Abstract (verbatim via NASA ADS / science.gov mirror, also indexed on ScienceDirect):
  - 41 functional groups "from phytoplankton to higher trophic levels (e.g., fishes, birds, and mammals)" plus 5 fishing fleets (fleets are **not** separate groups among the 41 XML groups — the 41 groups are the ecological functional groups listed below; `Discards` and `Detritus` are groups 40 and 41).
  - Model state: average between **2000 and 2005**.
  - Keystone groups per abstract: **"Low and medium trophic levels (i.e., zooplankton, benthic molluscs, and polychaetes) and sharks were identified as playing key ecosystem roles and were classified as keystone groups."**
  - Coupling: "an important bentho-pelagic coupling in the system due to the links between plankton and benthic invertebrates through detritus".
  - Ecosystem maturity/exploitation: least mature (earliest stages of ecosystem development) of the four compared Mediterranean shelf models (southern Catalan, northern-central Adriatic, northern Aegean, Gulf of Gabès) — "suggested that this is due, at least in part, to the impacts of fishing"; **"Bottom trawling was identified as having the widest-ranging impacts across the different functional groups and the largest impacts on some commercially-targeted demersal fish species"**; "highly exploited" per exploitation indices & stock assessments; unlikely to be fished sustainably.
- **Provenance badge:** `empirical` per house precedent for single-model published Ecopath diet webs (`chesapeake-bay`, `baltic-sea` both `empirical`; `docs/data-format.md` provenance enum). Do not add fleet nodes from outside the 41-group diet matrix.

### Exact matrix files for Stage 3 (pinned commit `7b2989fa2afce05130a198f67901d94c48cf7eec`)
- **Input diet matrix (`soap-client.php` mirror `group_descr`):**
  `https://raw.githubusercontent.com/idocarmel1/GlobalPPREstimation/7b2989fa2afce05130a198f67901d94c48cf7eec/common_reference_data/ecobase/models/739_739_Gulf_of_Gabes_(2000).json`
  - **147,706 bytes**, sha256 **`d3aea93679f0fa659f7625bb6c0c667ad8857b0b79cd078c6180a7397ad9eca8`** (verified HTTP 200; identical JSON to `model_diet_datas.json['739']`).
- **Official balanced parameters & `tl` (`soap-client_output.php` mirror):**
  `https://raw.githubusercontent.com/idocarmel1/GlobalPPREstimation/7b2989fa2afce05130a198f67901d94c48cf7eec/common_reference_data/ecobase/source_data/model_datas.json`
  - **2,517,977 bytes**, sha256 **`4842104a0e82b19cbda7f6e0999d82a3859037eada51eef30c8a7dd2cce67f7d`**, entry `['739']` (`group` list has `group_name`, `group_seq`, `tl`, `biomass`, `ee`, `pb`, `qb`, `other_mort`).
- **Metadata:** `.../source_data/model_metadatas.json` (sha256 `d4565656…`), entry `['739']['model']`.
- **Mapping & parsing rules:**
  - Map strictly by **`group_seq`** (1..41). The `<group>` list order in JSON is scrambled (first element is seq 17 `Alien shrimps`, second is seq 9 `Amphipoda and Isopoda`, etc.). `prey_seq` is the same 1..41 `group_seq` integer (proved biologically and by official `tl` match to 3.8e-05).
  - `diet_descr` is `{"diet": [...]}` for consumers, but **empty string `""`** for non-consumers; `diet` is a **dict** rather than list if only 1 prey entry. Handle both.
  - XML `biomass`, `pb`, `qb` available per group; `tl` from `model_datas['739']` (or `baltic-sea`-style node `trophicLevel` from official `tl` rounded 2 dp for unmerged nodes). For merged pools, compute and document weighted/mean TL per house rule and check trophic-level inversion warnings (`docs/data-format.md` says inversions warn only — confirm intent and disclose omnivory).

### All 41 groups in exact `group_seq` order (with official `tl` and `biomass`)
| `group_seq` | Group name (`group_name`, unescaped) | Official `tl` | `biomass` (wet t/km²) |
|---|---|---|---|
| 1 | Phytoplankton | 1.000000 | 7.65 |
| 2 | Macro-algae | 1.000000 | 2.18786144 |
| 3 | *Posidonia oceanica* | 1.000000 | 0.04575908 |
| 4 | Micro and mesozooplankton | 2.104651 | 8.4596 |
| 5 | Macrozooplankton | 3.093024 | 3.463 |
| 6 | Foraminifera | 2.000000 | 0.3676 |
| 7 | Invertebrate suspension feeders | 2.724710 | 7.3821 |
| 8 | Polychaetes | 2.360743 | 4.4158 |
| 9 | Amphipoda and Isopoda | 2.000000 | 5.4639 |
| 10 | Echinoderms | 2.327425 | 4.5261 |
| 11 | Benthic molluscs | 2.353141 | 4.2584 |
| 12 | Crabs | 3.210774 | 2.089 |
| 13 | Benthic cephalopods | 3.701010 | 0.5523 |
| 14 | Benthopelagic cephalopods | 4.224644 | 0.065 |
| 15 | Mantis shrimp | 3.716261 | 0.5603 |
| 16 | Caramote prawn | 3.279259 | 0.1311 |
| 17 | Alien shrimps | 2.868169 | 0.124933 |
| 18 | Deep shrimps | 3.270382 | 0.0363 |
| 19 | Horse mackerel | 3.663313 | 1.55 |
| 20 | European pilchard | 3.121967 | 3.8288 |
| 21 | Round sardinella | 3.125424 | 1.85 |
| 22 | European anchovy | 3.081454 | 0.7 |
| 23 | Picarel | 3.103547 | 0.6179 |
| 24 | Bogue | 3.200014 | 0.5385 |
| 25 | Benthic invertebrate feeders (1) | 3.537100 | 0.2104 |
| 26 | Benthic invertebrate feeders (2) | 3.391099 | 0.0494 |
| 27 | Mullets | 3.304790 | 0.0854 |
| 28 | Piscivorous Fish | 4.212898 | 0.0666 |
| 29 | Sparidae | 3.313365 | 0.2155 |
| 30 | Macro-carnivorous Fish (1) | 4.026183 | 0.1886 |
| 31 | Macro-carnivorous Fish (2) | 4.055727 | 0.0516 |
| 32 | Rays (1) | 4.059869 | 0.3627 |
| 33 | Rays (2) | 3.780258 | 0.1334 |
| 34 | Sharks | 4.355038 | 0.1928 |
| 35 | Small tuna | 4.418758 | 0.0737 |
| 36 | Medium pelagic fish | 4.118415 | 1.462 |
| 37 | Atlantic bluefin tuna | 4.380568 | 0.23 |
| 38 | Dolphins | 4.338850 | 0.0797 |
| 39 | Sea birds | 3.771729 | 0.0021 |
| 40 | Discards | 1.000000 | 0.3809287 |
| 41 | Detritus | 1.000000 | 30 |

(Full `biomass` for every group is in the pinned JSON — pull from there directly rather than transcribing.)

### Diet weights, self-loops, Import & flags audit
- **413 non-zero `proportion` cells** = **404 off-diagonal links + 9 diagonal self-loops**. Stage 1's "413 non-zero diet links" is the raw non-zero cell count including cannibalism self-loops. **Omit the 9 self-loops** per house convention (`prey` ≠ `predator`):
  - seq 5 `Macrozooplankton`: `0.1`
  - seq 8 `Polychaetes`: `0.045`
  - seq 10 `Echinoderms`: `0.0125`
  - seq 11 `Benthic molluscs`: `0.005`
  - seq 12 `Crabs`: `0.129934371`
  - seq 13 `Benthic cephalopods`: `0.03996608`
  - seq 14 `Benthopelagic cephalopods`: `0.01`
  - seq 30 `Macro-carnivorous Fish (1)`: `0.002995769`
  - seq 33 `Rays (2)`: `0.007611513`
- **`diet_imp` (Import) row:** > 0 on exactly 3 groups. All 36 consumer columns sum (in-web `proportion` + `diet_imp`) to **0.999526947 – 1.000449515** (normal 3-dp rounding of `num_digits=3` model input). Consumers without Import (33 groups) — including `Dolphins` (seq 38, `diet_imp = 0`, in-web sum 1.0) and `Sharks` (seq 34, `diet_imp = 0`) — already sum to 1 in-web.
  - seq 37 `Atlantic bluefin tuna`: `diet_imp = 0.42`, in-web sum `0.58` (top in-web prey: European pilchard 0.155, Horse mackerel 0.145, Round sardinella 0.1, European anchovy 0.06).
  - seq 35 `Small tuna`: `diet_imp = 0.4`, in-web sum `0.59963467` (top in-web prey: Horse mackerel 0.14, European pilchard 0.129).
  - seq 39 `Sea birds`: `diet_imp = 0.143`, in-web sum `0.85689401` (top in-web prey: Discards 0.24, Benthic cephalopods 0.1906, Sparidae 0.1168).
  - **House convention:** omit the Import column **without renormalizing** raw emitted edge weights (so raw weights remain true source diet shares 0–1), disclose per-node omitted Import share in node `description` and record `import` in node `metrics` (`docs/data-format.md` line 74 `metrics.import`). Note `simulateRemoval` in `packages/cascade/src/cascade.ts` normalizes a consumer's incoming weighted edges by their sum (`share = weight / weightedSum`), so omitted Import does not artificially starve apex nodes in cascade simulations — they redistribute across their in-web prey. Do not add a synthetic "Import" species node or renormalize weights silently.
- **`detritus_fate` flag:** `detritus_fate = "1"` occurs on 9 non-zero cells — **all 9 are prey_seq = 41 (`Detritus`)** links (0 on non-detritus prey), and `Detritus` rows carry flag 1 even at `proportion = 0`. Per house convention (Italy/Eritrea precedent), **keep all 9 real Detritus diet links** as weighted consumer→detritus edges.
- **Non-consumers (5 basal/non-living groups with zero diet and `diet_imp = 0`):** seq 1 `Phytoplankton`, 2 `Macro-algae`, 3 `Posidonia oceanica`, 40 `Discards`, 41 `Detritus`. All 36 other groups are consumers. **36 consumer groups + 5 non-consumers = 41.**
- **Topology (raw, excluding self-loops):** **0 isolated groups** (every one of the 41 groups is either eaten by another group or eats another group). `Discards` (40) has 14 predator groups, but 13 of those 14 links have tiny weight `0.001` (`0.0007` for Amphipoda) — only `Sea birds` has a substantive discards share (`0.24`); keep weights verbatim (never threshold away small links unless merging pools, and disclose).

### Story, nodes & edge weights (verified numbers for accurate descriptions)
- **Posidonia is present but small:** seq 3 *Posidonia oceanica* has `biomass = 0.04576` t/km² (vs Macro-algae 2.19, Phytoplankton 7.65, Detritus 30) and **8 off-diagonal predators**: Sparidae 0.1425, Alien shrimps 0.1224, Echinoderms 0.025, Macro-carnivorous Fish (1) 0.0051, Benthic cephalopods 0.0017, Piscivorous Fish 0.0017, Benthic invertebrate feeders (1) 0.0015, Medium pelagic fish 0.0002. *Posidonia* is a genuine node and is eaten by Alien shrimps and Sparidae, but do **not** describe it as the dominant producer base (that framing belonged to Portofino, not Gabès).
- **Detrital & bentho-pelagic pathway:** `Detritus` (41) is eaten by **9 groups** with large shares: Amphipoda & Isopoda **0.749**, Foraminifera **0.64**, Polychaetes **0.48**, Echinoderms **0.4113**, Invertebrate suspension feeders **0.374**, Micro & mesozooplankton **0.3**, Benthic molluscs **0.215**, Crabs **0.1799**, Mullets **0.158** — strong empirical support for the paper's detritus-mediated bentho-pelagic coupling story.
- **Alien shrimps (17, Lessepsian):** `biomass` 0.1249 t/km², TL **2.868**, eaten by **15 predator groups** (largest: Macro-carnivorous Fish (2) 0.1171, Piscivorous Fish 0.0958, Rays (1) 0.08, Sharks 0.0355, Macro-carnivorous Fish (1) 0.0303), and itself eats *Posidonia* (0.1224), Discards (0.001) etc. If merged with native shrimps (16/18), the species-level "invasive alien shrimp" hook is diluted — **keep `Alien shrimps` unmerged** if using the invasion hook, or state pooling honestly. (Paper's alien-shrimp modeling detail is in the matrix group name `Alien shrimps` verbatim; "Lessepsian" is the standard Mediterranean term for these Red Sea migrants — verify exact species label in paper text if obtained, else label functional group `Alien shrimps` per source granularity.)
- **Apex nodes by official `tl`:** Small tuna (seq 35) **4.419**, Atlantic bluefin tuna (37) **4.381**, Sharks (34) **4.355**, Dolphins (38) **4.339**, Benthopelagic cephalopods (14) 4.225, Piscivorous Fish (28) 4.213. `Dolphins` feeds on European pilchard 0.35, Horse mackerel 0.27, European anchovy 0.14, Round sardinella 0.073, Picarel 0.065 (all `diet_imp = 0`).
- **Keystone & fishing story (abstract-verbatim):** feature **zooplankton / low-TL benthic invertebrates / sharks as keystones + bottom-trawl pressure + detrital bentho-pelagic coupling** alongside bluefin tuna and dolphins as top-TL predators. Soften "the most trawled Mediterranean shelf" (superlative not in abstract) to "highly exploited, intensively bottom-trawled southern Mediterranean shelf" unless paper body text confirms the superlative.

### Aggregation & hard gates (whole-group merges only — no salmon-rule splits)
- Hard gates: 41 → **15–25** pools via whole source functional-group merges only (pooling guilds/stanzas already defined by the source; never split a group). 15–25 node gate achievable cleanly (illustrative 25-pool plan below verified at exactly 25 nodes).
- **Note on Stage 1's merge estimate:** merging *only* the `(1)/(2)` pairs and small pelagics is **not** enough to get 41 ≤ 25. There are only 3 explicit `(1)/(2)` pairs (`Benthic invertebrate feeders` 25/26, `Macro-carnivorous Fish` 30/31, `Rays` 32/33 — the pair names are distinct `(1)` and `(2)` labels in XML, not generic duplicate labels). Getting to ≤25 requires **9–17 additional guild consolidations** (e.g. zooplankton {4,5}, cephalopods {13,14}, clupeoids {20,21,22}, small bottom-fish {23,24} or picarel/bogue with horse mackerel, benthic invertebrate guilds). Cost 2 in scoring is appropriate.
- **Illustrative trial merge tested this stage (25 pools — at the hard ceiling; Stage 3 may merge 1–2 more guilds to reach 23–24 for layout breathing room):**
  1. {1} Phytoplankton
  2. {2} Macro-algae
  3. {3} *Posidonia oceanica*
  4. {40} Discards
  5. {41} Detritus
  6. {4,5} Zooplankton (micro/meso + macro)
  7. {7,11} Suspension feeders & benthic molluscs
  8. {8,9} Polychaetes & amphipods/isopods
  9. {6,10} Foraminifera & echinoderms
  10. {12,15} Crabs & mantis shrimp
  11. {16,18} Native shrimps (caramote & deep) — keeps {17} Alien shrimps 1:1
  12. {17} Alien shrimps
  13. {13,14} Cephalopods (benthic & benthopelagic)
  14. {19} Horse mackerel
  15. {20,21,22} Clupeoids (pilchard, round sardinella, anchovy)
  16. {23,24} Picarel & bogue
  17. {25,26,27} Benthic invertebrate feeders & mullets (or keep 27 separate and drop pool count elsewhere — Stage 3 choice)
  18. {28,30,31} Piscivorous & macro-carnivorous fish
  19. {29} Sparidae
  20. {32,33} Rays (1)&(2)
  21. {34} Sharks (kept 1:1 — keystone + top predator)
  22. {35,36} Small tuna & medium pelagic fish
  23. {37} Atlantic bluefin tuna
  24. {38} Dolphins
  25. {39} Sea birds
- **Method tested for pooled weights (Q-weighting):** consumer intake rate `Q_j = biomass_j × qb_j` (`Q/B` from input XML). Pool consumer diet share for prey pool `q` = `Σ_{j∈pool} Q_j × (Σ_{k∈q} p_jk) / Σ_{j∈pool} Q_j`, summing over prey source groups mapped to `q`, dropping within-pool (`q == pool`) and self links after pooling, keeping raw (un-renormalized) shares so weights remain direct Q-weighted source diet proportions. For `biomass_habitat_area` / `habitat_area` fields in XML: `habitat_area` is 1 for these groups (`biomass` already per km² — verified on Alien shrimps `habitat_area = 1`, `biomass = biomass_habitat_area`). Official `tl` on unmerged groups rounded 2 dp from `model_datas['739']`; for merged consumer pools used Q-weighted mean of official `tl` (non-consumers TL = 1.0).
- **Results of trial 25-pool merge:**
  - **25 pools covering all 41 source groups exactly once**; **187 cross-pool weighted links**; **0 isolated nodes**; all 5 non-consumer pools (Phytoplankton, Macro-algae, Posidonia, Discards, Detritus) are eaten by at least one pool.
  - **21 trophic-level inversions** (`trophicLevel` of prey pool > predator pool, out of 187 edges), mostly low-TL benthic invertebrate pools eating higher-TL zooplankton/cephalopod pools (e.g. Polychaetes/amphipods TL ~2.14 eating Zooplankton pool TL ~2.41, Cephalopods pool TL ~3.91 being eaten by lower-TL consumers). Validator treats inversions as warnings, not failures, but Stage 3 must confirm/disclose omnivory and avoid pooling adjacent-TL invertebrate guilds in ways that invert keystone layout ordering (layout `y` should follow `trophicLevel` per `docs/data-format.md`).
  - **Cascade check (exact Python port of `packages/cascade/src/cascade.ts` `simulateRemoval` on this trial 25-node/187-edge graph, incoming-weight normalized diet shares, thresholds severe ≥ 0.30 / collapsed > 0.70):**
    - **Remove Zooplankton pool {4,5}: 6 collapsed nodes across waves 1–3 (4 waves emitted incl. wave-4 release-only effects)** — wave 1: `Clupeoids` (0.925) and `Picarel & bogue` (0.980) collapse, `Horse mackerel` severe (0.658); wave 2: `Horse mackerel` (0.768) and `Small tuna & medium pelagic fish` (0.804) collapse, `Cephalopods` severe (0.369), `Atlantic bluefin tuna` severe (0.634), `Dolphins` severe (0.628); wave 3: `Atlantic bluefin tuna` (0.903) and `Dolphins` (0.903) collapse. This matches the paper's abstract finding that low/medium TL groups are keystones — an excellent, verified hero cascade.
    - Other single removals in this trial merge had **0 collapses** (wave-1 severe effects only): Phytoplankton removal → 2 severe; Detritus removal → 4 severe; Suspension feeders & benthic molluscs → 2 severe; Polychaetes & amphipods/isopods → 1 severe; Foraminifera & echinoderms → 1 severe; Crabs & mantis shrimp → 1 severe; Clupeoids → 4 severe.
    - Reminder: `simulateRemoval` is a structural dependency simulation (preys of removed/collapsed nodes get `released`; consumers exceeding thresholds collapse); Stage 3 must re-run on its final node set/weights via the real TS package or app.

### Geography, biome & pin
- Biome: `marine` (`geography 1` marine-saturation score stands; retired saturation gate does not block).
- Country/location: Gulf of Gabès, Tunisia (southern Tunisia / central Mediterranean, Maghreb). First Maghreb/North African Mediterranean marine web in the atlas (checked `data/webs/index.json` — 90 built webs; existing North/West African coastal webs are `banc-darguin` (Mauritania, 20°N, −16.5°E), `sene-gambian-shelf` (Senegal/Gambia), `bamboung` (Senegal estuary); other African marine webs are Gazi Bay (Kenya), Benguela ×2; European Mediterranean webs like Portofino are N. Mediterranean). Stage 1's claim of "first North African / southern Mediterranean web" is **accurate** among currently built webs.
- **Pin coordinates (disclose basis):** EcoBase metadata `geographic_extent` = `BOX(10.1088035 33.3934809, 13.4973098 35.2425730)` → box center ≈ **34.32°N, 11.80°E** (model area 24,889 km²). Note box east edge 13.50°E and center longitude 11.80°E are slightly east of Gulf of Gabès proper (whose bay center is around **34.0–34.3°N, 10.3–10.8°E**) and center is just east of Stage 1's own search box limit 11.6°E. Either pin at the EcoBase model box center (**34.318°N, 11.803°E**) and state "EcoBase model extent center" in notes, or pin in Gulf of Gabès proper (~34.2°N, 10.8°E) and state that the modeled box spans 10.11°–13.50°E, 33.39°–35.24°N. Do not mix an unlabeled bay pin with an unexplained extent.

### Score & tier check
- Data 3 (weighted diet proportions verified in EcoBase 739, all consumer columns reconcile to 1 with Import) · Story 3 (verified keystone low-TL/zooplankton cascade with 6 collapses incl. bluefin & dolphins, bottom trawling + detrital coupling + alien shrimp, though Posidonia is minor) · Geography 1 (marine saturation; North Africa southern Med is new on map, keeping score 1 per rubric note on heavily represented marine biome — Stage 1 chose 1, conservative and consistent) · Cost 2 (41 → ≤25 needs real guild merges beyond the 3 `(1)/(2)` pairs; Q-weighting + TL-inversion care needed) · Recognition 2 (Gulf of Gabès known regionally, *Posidonia*/bluefin recognizable) = **11 → Tier 2 (8–11)** stands.

---

## Appendix record-only details (Stage-3 non-actionable notes)

### `morocco-atlantic-ecopath-1985` (EcoBase 654) — stays appendix
- Matrix file (pinned commit `7b2989fa2afce05130a198f67901d94c48cf7eec`):
  `https://raw.githubusercontent.com/idocarmel1/GlobalPPREstimation/7b2989fa2afce05130a198f67901d94c48cf7eec/common_reference_data/ecobase/models/654_654_Morocco_(1985).json`
  - **109,762 bytes**, sha256 **`720572bd1d9b9cff3aa0bd7f93b0beaa9e0b9ea14e900f81ce5ff7508cd33951`** (verified HTTP 200, identical to `model_diet_datas.json['654']`).
- **38 groups**, 331 off-diagonal links + 14 self-loops (self-loops on seq 3, 7, 8, 14, 16, 17, 20, 21, 23, 27, 29, 31, 33, 37). All 36 consumer diets sum to 1 with small `diet_imp` (6 groups: seq 10 Detrital feeders imp 0.1279, seq 14 Sm. demersal imp 0.1569, seq 15, 18, 26, 31). In-web-renormalized TL linear solve matches official `tl` to max abs diff 0.0025. 0 isolated nodes. If ever used, omit the 14 self-loops and note that 18+ groups are generic size-class catch-all bins (`Med. demersal comm.`, `Lg. demersal comm.`, etc.) rather than recognizable named species — weak story and audience recognition (story 1, recognition 1). Domain box also spans 20.26°–35.98°N (down into Western Sahara / Atlantic tropics-subtropics transition) and −20.41°–−5.41°E, 586,900 km², `open ocean`.

### `moroccan-mediterranean-ewe` (Aboussalam et al. 2026) — stays appendix; OGS local-retry closed
- Full citation: Aboussalam S., Khalil K., Erzini K., Libralato S., Ouissoule I., El Kabdani Y. & Elkalay K. (2026), "Structure and functioning of the Moroccan Mediterranean marine ecosystem: a trophic perspective", *Community Ecology* **27(1):57–75**, DOI `10.1007/s42974-026-00301-9`, published online 1 April 2026.
- Verified facts from the PDF:
  - Model area 2000–2003 reference period (abstract), expert-balanced Ecopath + Monte Carlo iterative food-web reconstruction (1,000 replicates; pedigree 0.49). 40 functional groups (Table 1 numbered 1–40: 1 Phytoplankton … 21 Pelagic sharks, 22 Demersal sharks and rays, 23 Bluefin tuna, 30 Swordfish, 32 Hake, 36 Marine mammals, 37 Seabirds, 38 Sea turtles — plus 2 producers [Phytoplankton, "Benthic macrophite" sic], detritus & discards; Fig. 3 flow diagram additionally plots named fishing fleets such as Moroccan bottom trawl, Moroccan artisanal, Spanish purse seine, Portuguese longline, etc.).
  - Top trophic positions: swordfish TL 4.85 (4.85 printed; Table 1 4.85 / 4.81 abstract mentions swordfish 4.85 and bluefin 4.81 in text vs Table 1 Bluefin tuna 4.82 / text 4.81 — text p. 61 prints "swordfish with TL of 4.85 and bluefin tuna with TL of 4.81" while Table 1 prints Bluefin tuna `4.82 [4.68;0.14]` and Swordfish `4.85`; minor internal rounding difference in the paper itself). Keystone species per abstract/conclusion: pelagic sharks, large pelagic fishes, hake (abstract & conclusion) / bluefin tuna also mentioned in MTI conclusion paragraph. Story text (abstract) emphasizes high detritus flows and exports, overexploited stocks and artisanal fleet negative impacts — real story, but **no numeric diet matrix obtainable from the article PDF** (Fig. 2 is a color-only heatmap).
- **Revisit condition (replaces generic OGS local-retry):**
  1. Fetch Springer supplementary ESM files from a network that is not blocked by Springer's HTTP 503 bot wall (`https://link.springer.com/article/10.1007/s42974-026-00301-9` Supplementary Information section → `static-content.springer.com` MediaObjects `42974_2026_301_MOESM*`) and check whether a numeric diet matrix / `.ewemdb` / `.xml` EwE model is included; **or**
  2. Obtain the native EwE model file or a numeric diet table directly from the authors / an open data deposit.
  3. Note license for reuse: article is © Akadémiai Kiadó Zrt. (proprietary), so numeric tables in proprietary ESM carry normal published-table citation/fair-use considerations — verify license terms before curation. Do **not** digitize heatmap colors from Fig. 2 (no numbers printed → invented precision).

### `nador-lagoon-ecopath` (Bocci et al. 2016) — stays appendix
- Full citation: Bocci M., Brigolin D., Pranovi F., Najih M., Nachite D. & Pastres R. (2016), "An Ecosystem Approach for understanding status and changes of Nador lagoon (Morocco): application of food web models and ecosystem indices", *Estuarine, Coastal and Shelf Science* **171:133–143**, DOI `10.1016/j.ecss.2016.01.004`.
- Verified access state: closed Elsevier journal article; IRIS Ca' Foscari record `10278/3674733` has metadata + abstract only (no downloadable PDF bitstream found on page); OpenAlex `closed`, Semantic Scholar `CLOSED`. Group counts and diet matrices not verified — **group count remains unknown**. Any local-retry of the Elsevier full text must check which habitat × scenario model (1980s vs 2000–2010 across Nador lagoon habitats) has 15–25 groups and a printed diet table, and whether separate habitat webs can or should stand alone under the salmon rule.

### Non-ledgered Stage-1 rejects / database sweep notes
- Stage 1's sweep log claims for Web of Life, Mangal, GATEWAy and non-Maghreb EcoBase hits (Gulf of Cádiz FW_005, Tenerife pollination 1598, Madeira 783, Mauritania 650/651/689 where `banc-darguin` is already built, Maspalomas 95 with 7 groups, open-ocean 28/29) were not re-swept (Stage-2 rule: never re-run research). Non-buildable scope areas (Atlas, Saharan oases, Merja Zerga, Dakhla, Ichkeul, Bizerte, Ghar El Melh, Boughrara) not re-investigated beyond noting no new evidence surfaced against Stage 1's finding. Existing `data/webs` entries (`banc-darguin`, `bamboung`, `sene-gambian-shelf`) confirm those regions are already built and outside the actionable Maghreb gap.

## Missed-candidate pointers (pointers only — NOT investigated beyond these lines)
- **Nador lagoon alternatives inside Bocci et al. 2016:** the paper models **multiple habitat-specific webs × two periods (1980s, 2000–2010)** in one published Elsevier article (`10.1016/j.ecss.2016.01.004`). Already represented by ledger row `nador-lagoon-ecopath`, so not a new candidate row — just a pointer for local-retry: check individual habitat models rather than expecting a single pooled lagoon web.
- **Other Gulf of Gabès Ecospace follow-ups mentioned in citing literature:** Hattab/Halouani group published Ecospace applications on Gulf of Gabès (e.g. Abdou et al. 2016 *Aquatic Living Resources* 29, and Abdou et al. 2016 *Marine Policy* 69 — surfaced in reference lists during search). These reuse/extend the same 41-group Hattab Ecopath model — **not new candidate rows**, pointers only for Stage 3 background reading on spatial/fleet scenarios if freely accessible.
- No genuinely new unledgered food-web candidates surfaced during verification.

## Ledger & conveyor actions (this stage)

- `ECOSYSTEMS.md` §11 lines 817–820 updated:
  - `gulf-of-gabes-ecopath` (Tier column stays `2`): Verified column → `verified (full matrix audit) — implemented/verified/maghreb.md (...)` with exact mirror commit/sha256, self-loop and `diet_imp` caveats, story/pin corrections.
  - 3 appendix rows (Tier columns left unchanged per house precedent): Verified column → `confirmed (record only...) — implemented/verified/maghreb.md (...)` with the verified corrections (self-loop counts for 654; OGS local-retry closed with no numeric diet matrix + proprietary license for Aboussalam; multi-habitat/period scope & closed access for Bocci).
  - All **4** Researched-column paths updated from `researched — implemented/verified/maghreb.md` to `researched — implemented/researched/maghreb-research.md`. Implemented columns untouched (`—` for all 4). `implemented/` untouched.
  - **No `blocked` rows added.**
- `REGION-CANDIDATES.md` row 306 (`maghreb`) status path updated to point at `implemented/researched/maghreb-research.md` + `implemented/verified/maghreb.md` so no dangling `implemented/verified/maghreb.md` reference remains.
- Conveyor move: `implemented/verified/maghreb.md` → `implemented/researched/maghreb-research.md` (normal `verified/` destination because 1 actionable verified Tier 2 candidate survives; `blocked/` conveyor exception does not apply).

**Next:** run `/foodweb-implement` in a new chat for **`gulf-of-gabes-ecopath`** (EcoBase 739 from pinned GitHub mirror at commit `7b2989fa2afce05130a198f67901d94c48cf7eec` — do **not** try live `ecobase.org`; map by `group_seq`; omit 9 self-loops → 404 raw off-diag links; omit `diet_imp` Import without renormalization and record `metrics.import` for bluefin 0.42, small tuna 0.40, seabirds 0.143; aggregate 41 → 15–25 whole source groups only with Q = B×Q/B pooling weights, keeping Alien shrimps and Sharks distinct; feature zooplankton/low-TL keystone + bottom-trawl/detritus-coupling story with verified 6-collapse zooplankton-removal cascade, not a Posidonia-dominance story; disclose model box center pin 11.803°E, 34.318°N and 2000–2005 model period). The 3 appendix rows stay appendix; do not implement `moroccan-mediterranean-ewe` from heatmap Fig. 2.
