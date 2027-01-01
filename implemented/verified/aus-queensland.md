# Queensland (non-reef) — Stage 2 verification

**Verified:** 2026-12-22 · **Research file:** `implemented/researched/aus-queensland-research.md` (originally `implemented/verified/aus-queensland.md`; archived from `verified/` at Stage 3 on 2026-12-26)
**Stance:** research treated as wrong until proven right. Every load-bearing claim re-derived from fresh downloads of the
primary sources (PLOS full text + S2 bytes, EcoBase official XML web service, Mangal API, Crossref) — not trusted from Stage 1.

## Verdict table

| Candidate | Tier | Verdict | Evidence |
|---|---|---|---|
| moreton-bay-megafauna-ewe | 1 | **confirmed** (2 print-level corrections; matrix fully obtained) | Citation exact; 18 groups verbatim in paper + EcoBase #730; **56 diet links exact in BOTH the paper S2 Table E and the EcoBase XML**; every consumer column reconciles to 1.0000 in the deposit — but the paper's printed S2 Table E has 2 misprinted columns (see corrections) |
| mulgrave-wet-tropics-river-web | 2 | **confirmed** (spot check; data-type note) | Citation exact (CSIRO page); Mangal 1488 live: **66 nodes and 234 interactions exact** (API Content-Range totals); links are presence/absence qualitative, method "stable isotopes and gut content" per interaction records |
| gulf-of-carpentaria-ewe | appendix | **confirmed** (record only) | EcoBase #466 live: reference verbatim Okey et al. 2007 AFMA report, **num_group 83**, **1,029 non-zero diet cells** exact, dissemination_allow=true |
| albatross-bay-ewe | appendix | **confirmed** (record only) | EcoBase #465 live: reference verbatim Okey 2006 CSIRO paper, **num_group 99**, **1,192 non-zero diet cells** exact, dissemination_allow=true |

**Rejections:** none new. Stage 1's Fraser Island rejection sanity-checked and stands — Hadwen & Bunn 2004
(*Mar. Freshw. Res.* **55**:701–708, DOI 10.1071/MF04068, verified via Crossref) is a real dune-lake isotope/autochthonous-carbon
study, no link matrix; rejected per isotope-only precedent.

**Missed candidates:** none.

## moreton-bay-megafauna-ewe — evidence (Tier 1 full check)

**Source:** Fondo E.N., Chaloupka M., Heymans J.J., Skilleter G.A. (2015) *PLOS ONE* **10(12):e0144543**,
DOI 10.1371/journal.pone.0144543 — [full text read](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0144543);
CC BY 4.0, published 2015-12-11. Authors, year, journal, title all exactly as Stage 1 recorded.

**Matrix obtained (two independent routes, both open):**
1. **PLOS S2 File** (`pone.0144543.s002`, 19-page supplement): Table B functional groups, Table D basic parameters (printed
   TLs: seabirds 3.79, dolphins 3.96, sharks 4.26 …), **Table E diet matrix (MB1, with discards)** transcribed by exact PDF
   word coordinates; Tables F/G = second model without discards (MB2).
2. **EcoBase #730** official XML web service (`soap-client.php?no_model=730`): `model_name` "Moreton Bay Ecosystem",
   **reference verbatim** = this paper, `num_group=18`, `dissemination_allow=true`, model_year 1990, bounding box
   BOX(152.92 −27.5, 153.24 −27.01) = Moreton Bay. Balanced-parameter output at the `_output` endpoint.

**Claims that check out exactly:**
- **18 functional groups** — verbatim in paper Table B (seabirds, dolphins, sharks, pelagic fish, demersal fish, omnivores,
  dugongs, turtles, sand crabs, prawns, jellyfish, macrobenthos, zooplankton, seagrass, macroalgae, phytoplankton, discards,
  detritus) and as 18 `<group>` records in the XML. Stage 1's group list matches exactly.
- **56 diet links** — exact match from BOTH routes: 56 non-zero cells in the coordinate-transcribed Table E, and 56 non-zero
  `<proportion>` cells across 13 consumers in the EcoBase XML. 5 of the 56 are cannibalism self-loops (pelagic fish 0.04,
  demersal fish 0.089, omnivores 0.045, macrobenthos 0.005, zooplankton 0.10) → 51 edges under the house self-loop convention.
- **"Diet + import = 1 for every consumer"** — **true of the deposited model**: all 13 consumer columns in the EcoBase XML sum
  to exactly 1.0000 including `diet_imp` (import 0.15 Prawns, 0.20 Turtles; all others 0).
- **Story** — abstract verbatim: scavengers (seabirds, dolphins) decline 3–37% / 2–11% under an abrupt discard ban vs
  gradual reduction; FCI collapse at zero discards. Megafauna/discards/seagrass-bay framing accurate.
- **Aggregation** — 18 groups fits the 15–25 gate raw; **no aggregation needed**. Provenance: single-study Ecopath model,
  diets from cited Moreton Bay literature (Table C sources) — empirical badge per previous Ecopath implementations.

**Corrections (print-level, Stage-3 actionable):**
- The paper's **printed S2 Table E is internally misprinted in 2 of 13 consumer columns** (its own Sum row claims 1
  everywhere): **Pelagic fish** prints 0.950 — the deposit instead carries **Sand crabs 0.10** (the print shows a Detritus
  0.05 cell the deposit does not); **Omnivores** prints 0.982 — the deposit adds **Pelagic fish 0.002 + Demersal fish 0.016**
  (= the exact 0.018 shortfall). Transcribe from the EcoBase #730 XML (dissemination_allow=true, reference-identical) and
  disclose the print discrepancies per the house verbatim-print convention — do not silently "fix" the paper table, and do not
  treat its printed Sum row as ground truth for those two columns.
- Model year is **1990** per EcoBase (matches the paper's 1990 baseline scenario); area field "1" in the XML is evidently
  normalized/placeholder — the paper's study-area coordinates govern the pin.

## mulgrave-wet-tropics-river-web — evidence (Tier 2 spot check)

**Source:** Rayner T.S., Pusey B.J., Pearson R.G., Godfrey P.C. (2010) *Mar. Freshw. Res.* **61(8):909–917**,
DOI 10.1071/MF09202 — [CSIRO page](https://www.publish.csiro.au/mf/MF09202) verified: authors, journal, volume/issue/pages,
publication date 2010-08-13 all exact.

- **Mangal network 1488** (`rayner_et_al_2010_20040401_1488`, "Food web structure of a wet Tropic river (Mulgrave River),
  Australia", public): **66 nodes exact** (Content-Range `items 0-65/66`), **234 interactions exact** (Content-Range
  `items 0-99/234`). Both Stage-1 numbers reproduce exactly from the live API.
- **Method** — every interaction record carries `method: "stable isotopes and gut content"`, matching Stage 1's
  "gut contents, with isotopes as support" and the abstract ("combined gut-content and stable-isotope analyses").
- **Data type (note, not an error):** links are **qualitative** — attribute `presence/absence`, value 1; no diet fractions in
  the deposit. A 66→≤25 pool would be all-qualitative edges.
- Geography: point 145.8646 E, −17.1203 S = Mulgrave River, Wet Tropics, Queensland — inside the sweep box. Node list mixes
  resolved fish species (33 spp.), higher-taxa invertebrate groups and basal pools (detritus, diatoms, aquatic macrophytes,
  terrestrial vegetation, fruit…).

## Appendix (record only)

- **gulf-of-carpentaria-ewe — EcoBase #466** live: "Gulf of Carpentaria", Australia, area 700,000 km², model_year 1990,
  reference verbatim "Okey T.A., Griffiths S., Pascoe S., Kenyon R., Miller M., Dell Q., Pillans R., Buckworth R.C., Gribble N.,
  Engstrom N., Bishop J., Milton D., Salini J., Stevens J. (2007). The effect of illegal foreign fishing on the ecosystem in
  the Gulf of Carpentaria… Final Report to AFMA Project 2006/825". **num_group 83**, **1,029 non-zero diet cells** (both exact),
  dissemination_allow=true. Stays appendix on size (83 groups ≫ 25 ceiling; heavy pooling).
- **albatross-bay-ewe — EcoBase #465** live: "Albatross Bay", area 5,788 km², model_year 1986, reference verbatim "Okey T.A.
  (2006). A trophodynamic ecosystem model of Albatross Bay, Gulf of Carpentaria: revealing a plausible fishing explanation for
  prawn catch declines, CSIRO Marine and Atmospheric Research Paper". **num_group 99**, **1,192 non-zero diet cells** (both
  exact), dissemination_allow=true. Stays appendix on size.

Note for the record: both appendix deposits are openly disseminated on EcoBase — their appendix status is purely the size gate,
not an access gate.

## Stage 3 implementation outcome (2026-12-26)

Region complete and archived — both actionable `verified` candidates implemented (0 remaining actionable `verified` rows;
the 2 appendix rows `gulf-of-carpentaria-ewe` and `albatross-bay-ewe` remain `confirmed (record only)` and are non-actionable).
Both files moved: `implemented/verified/aus-queensland.md` → `implemented/verified/aus-queensland.md` and
`implemented/researched/aus-queensland-research.md` → `implemented/researched/aus-queensland-research.md`; ledger file paths updated (statuses/verdicts in Researched/Verified columns unchanged).

- **`moreton-bay-megafauna-ewe` → `implemented` — `data/webs/marine/moreton-bay.json`** (18 nodes, 51 edges, 100% weighted / 0% qualitative, 0 isolated; `biome: marine`, `provenance: empirical`).
  - Live `ecobase.ecopath.org` timed out from this network at Stage 3 (75s connect timeout on `soap-client.php?no_model=730`), so the EcoBase #730 group/diet record was obtained from the faithful EcoBase model JSON export in GlobalPPREstimation (`common_reference_data/ecobase/models/730_730_Moreton_Bay_Ecosystem_(1990).json`) and cross-checked cell-by-cell against the publisher's open S2 supplement (`pone.0144543.s002` PDF, Table E transcribed by exact PDF word x-coordinates AND verified on a page render).
  - **Correction to Stage-2 print-misprint note:** all 56 non-zero diet cells in the current publisher S2 Table E are **identical** to the EcoBase deposit (0 cell differences, 0 Import differences). Stage-2's reported 2 print discrepancies did not reproduce — in the current PDF Sand crabs `0.1` sits in Pelagic fish column 4, Detritus `0.05` sits in Demersal fish column 5, and Omnivores column 6 prints Pelagic fish `0.002` and Demersal fish `0.016`. All 13 consumer columns satisfy in-web diet + Import = 1.000 exactly. EcoBase record B/PB/QB/EE match S2 Table D within printed rounding (Dugong B printed 0.0075 vs unrounded 0.00752 in deposit).
  - All 18 Table B groups kept 1:1 (4 `kind=species` with single species components [Dugong, Sand crab, Indo-Pacific bottlenose dolphin, Green sea turtle] + 14 `functional-group`, no merges/splits). 5 cannibalism self-loops omitted (Pelagic fish 0.04, Demersal fish 0.089, Omnivores 0.045, Macrobenthos 0.005, Zooplankton 0.10); external Import omitted without renormalisation (Turtles 0.20, Prawns 0.15 — per-node emitted sums disclosed in descriptions). Published Table D TLs and biomasses (t/km² in `metrics.biomass`) verbatim; Ecopath TL recursion with Import at TL 1 reproduces all 18 Table D TLs within max 0.0049. 2 source-omnivory TL inversions (Omnivores 2.75 eating Pelagic fish 3.5 and Demersal fish 3.44).
  - Production `simulateRemoval` & Chrome: removing Seagrass collapses Dugong (loses 80% food, wave 2 ripple; Green sea turtle severe stress); removing Phytoplankton collapses Zooplankton (wave 1), Jellyfish (wave 2), Pelagic fish (wave 3) with ripple into wave 4 (severe stress on dolphins, seabirds, sharks, demersal fish); removing Fishery discards collapses 0 (stresses 7 consumers up to 19% — matches structural alternative prey vs dynamic Ecosim prey-switching lag).
  - Pin (-27.425, 153.367) = centre of paper study-area coordinates (27°01′S–27°50′S, 153°19′E–153°25′E), paper box governing per verified spec.

- **`mulgrave-wet-tropics-river-web` → `implemented` — `data/webs/freshwater/mulgrave-river.json`** (24 nodes [4 species, 20 functional-group], 82 qualitative edges = 100% qualitative, 0 isolated, 0 TL inversions; `biome: freshwater`, `provenance: empirical`).
  - Mangal 1488 re-downloaded in full via live API v2 on 2026-12-26: 66 nodes and 234 interactions exact, all `value=1`, `attribute=presence/absence`, `method="stable isotopes and gut content"`, types 188 predation / 27 herbivory / 13 detritivore / 6 unspecified, `node_from`=consumer → `node_to`=prey, 0 self-loops, 234 unique pairs. Pin = Mangal point (-17.1203, 145.8646).
  - Paper full text confirmed closed at Stage 3: ConnectSci redirects fulltext to `article-abstract`; ResearchOnline@JCU item 16804 landing page explicitly states `PDF (Published Version) - Published Version Restricted to Repository staff only` and PDF URL returns HTTP 401. Curated strictly from the verified Mangal 1488 matrix + open abstract + Mangal metadata (matrix access is NOT blocked; Mangal 1488 is the Stage-2 verified matrix location).
  - **Structural disclosure (bipartite fish-diet web):** all 32 fish consumer labels have 0 incoming links (nothing in the deposit eats any named fish record) and all 34 prey labels have 0 outgoing links (invertebrate diets unlinked). Hence all food chains are length 1 and no multi-wave trophic cascade is possible under ANY aggregation. Generic `Fish` prey pool kept as its own node and never mapped onto fish species (no invented piscivory). Full disclosure in `licenseNote`.
  - Aggregation 66→24 (32 fish → 13 pools, 34 prey → 11 pools; every source label assigned to exactly one node, 0 dropped, 0 species splits, 0 within-pool raw links omitted, 234 cross-pool instances → 82 unique edges). Fish pools along GBIF-verified family/order or explicit grazing guild (sizes 1–5 taxa, every member listed verbatim); prey pools by herbivory-only algal/plant labels, order-level Diptera (merging overlapping general `Diptera` + specific chironomid/dipteran larvae labels so they aren't double-counted), Hemiptera+ families, Decapoda+Macrobrachium, etc. Mangal's noisy species `taxonomy` auto-tags (e.g. `Filamentous algae` → moth genus *Archanara*) ignored except `Herring` family tag Clupeidae (cross-checked); 4 minor `original_name` spelling typos (`Geres filamentosis`, `Giurus margaritacea`, `Leognathus equulus`, `Rediogobius bikolanus`) preserved verbatim in text with GBIF-verified corrections (all ACCEPTED, confidence 99) noted. Source reports no TLs/biomass → `metrics` omitted; basal producers/detritus TL 1, prey-only invertebrates curator baseline TL 2, `fish-prey` baseline 2.5, fish pool TL = round(1 + mean drawn prey TL, 2) (2.65–3.50).
  - Production `simulateRemoval` & Chrome: removing `Fish prey (unresolved)` collapses Giant trevally (100% food lost) + Mangrove jack severe stress (50%) + 7 stressed; removing `Other aquatic insects & water bugs` gives Archerfish severe stress (50%) + 9 stressed; fish removals give 0 collapses and 1-wave prey release (expected from bipartite structure). Story modesty consistent with shipped `lerderderg-intermittent-stream` (also max 1 collapse, 1 wave).
  - Headless Chrome E2E across both webs: **66/66 checks passed**, 0 page errors, 0 console errors (map pins, biome cards, provenance, citations/source links, weighted vs dashed legends, curation details, cascade arming/Escape, focus/chips, aggregation statements, chain view open/close, 6 UI cascade runs with exact summary lines & Restore, cross-web species pages, About Sources outbound links). `npm run validate:data`, `npm run test:pipeline` (23 pass incl. broken fixture failing), `npm test` (57 pass) and `npm run build` all green.
