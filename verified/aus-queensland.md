# Queensland (non-reef) — Stage 2 verification

**Verified:** 2026-12-22 · **Research file:** `verified/aus-queensland-research.md` (moved from `researched/aus-queensland.md`)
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
