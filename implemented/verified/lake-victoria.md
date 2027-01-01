# Lake Victoria, Kenyan waters (Nyanza / Winam Gulf) — Stage 2 verification

**Verified:** 2026-12-24 · **Research file:** `implemented/researched/lake-victoria-research.md` (moved from `implemented/verified/lake-victoria.md`)
**Stance:** research treated as wrong until proven right. The primary WorldFish ICLARM CP 26 scan was independently
re-downloaded, checksum-verified, and Table 2 was transcribed from 300- and 400-dpi renders with per-cell pixel-position
and row-sum checks (PDF has no text layer).
**Scope:** the single candidate `lake-victoria` from `implemented/verified/lake-victoria.md` (ledger row `lake-victoria`,
`ECOSYSTEMS.md` l.301). The separate appendix row `mwanza-gulf-lake-victoria` (l.737) belongs to
`researched/notbuildable/tanzania.md` and is outside this file's scope.

## Verdict table

| Candidate | Tier (Stage 1 revisit) | Verdict | Evidence / corrections |
|---|---|---|---|
| `lake-victoria` | 1 (score 15; upgraded from old appendix) | **corrected** (matrix fully obtained and transcribed; Tier 1 confirmed, scores 15 hold) | Citation, open WorldFish PDF (exact bytes + SHA-256), 16-group weighted matrix (Table 2, book p. 149 = PDF p. 160) and raw 16-node usability all **verified**. Stage 1's diet matrix was still marked `ASSUMED` and is now transcribed in full below. Corrections: (1) Nile perch 1971–72 haplochromine diet is **70.0% total** = 35.0% predatory + 10.0% planktivorous + **25.0% benthivorous** dwarf breams — **dagaa is 2.0%, not 25%** (Stage 1's "25% dagaa" misread column 7 as dagaa; dagaa is col 8); 1985–86 lake prawn = **66.0%** is correct. (2) Exact non-zero diet cells (all 16 prey columns, verbatim) = **96** in 1971–72 and **103** in 1985–86 ("~100 per period" close); omitting the **7 self-loops per period** per house convention gives **89** and **96** weighted links, and detritus is one of the 16 model nodes so detritus-feeding links are real edges. (3) **Snoutfishes & squeakers 1971–72 row sums to 95.0%, not 100.0%** (confirmed at 400 dpi; genuine 5% shortfall in printed row); all other 17 period-specific/shared rows sum to 100.0%. (4) Model area is **4,200 km²** in the shallow, intensively exploited Kenyan sector around Nyanza (now Winam) Gulf — **not whole Lake Victoria** and not the 70,000 km² shown in EcoBase's model metadata; chapter explicitly warns the models do not apply to the lake as a whole. (5) Cascade framing needs period care: in 1971–72 Nile perch biomass **B = 0.004 t·km⁻²** (Table 4 rounds to 0.0; Nile tilapia B = 0.03, printed 0.0), and in 1985–86 haplochromines are already depleted (**B = 0.2 / 0.1 / 0.2** vs 3.0 / 1.9 / 3.6 in 1971). Stage 2 gate on data access is **closed**; no blocker remains. |

## Verified source and access

- **Citation (verbatim from chapter title/citation block, PDF p. 155 = book p. 144, and Contents on PDF p. 4):**
  Moreau, J., W. Ligtvoet & M.L.D. Palomares (1993). "Trophic Relationship in the Fish Community of Lake Victoria, Kenya,
  with Emphasis on the Impact of Nile Perch (*Lates niloticus*)" [running citation spells it "Trophic relationship…"]. In:
  V. Christensen & D. Pauly (eds.), *Trophic Models of Aquatic Ecosystems*. **ICLARM Conf. Proc. 26, pp. 144–152** (390 p.
  proceedings; next chapter starts p. 153, confirmed in Contents). ISBN 971-1022-84-2 (also 9711022842 in repository),
  ISSN 0115-4435, ICLARM Contribution No. 638. **Exact as cited by Stage 1.**
- **Open PDF (independently re-downloaded HTTP 200, no login):**
  - Handle `https://hdl.handle.net/20.500.12348/2905` → item UUID `8f825e14-2c83-41d1-b9d1-e6a5cdac8fc8`; repository REST
    metadata confirms title *Trophic models of aquatic ecosystems*, `dc.date.issued` 1993, publisher ICLARM, and
    `cg.identifier.status` = **`Open access`**.
  - Bitstream URL used (matches Stage 1):
    `https://digitalarchive.worldfishcenter.org/server/api/core/bitstreams/7bbcce86-4ac9-48fa-bf43-eccad96d9f82/content`
  - Size: **6,991,183 bytes** (exact match to Stage 1). SHA-256:
    **`5b4da9358fd3b31b920f1008483d4808cb85618acb211f7af4b21666ba84b353`** (exact match, suffix included).
  - `pdfinfo`: **402 pages**, unencrypted, 611×841 pt, scan with no text layer. Page mapping for Arabic-numbered pages:
    **PDF page = book page + 11** (verified on book pp. 144, 145, 148, 149, 150, 151, 152).
  - **Rights / attribution:** front matter (PDF p. 3) prints ISBN/ISSN and publisher (ICLARM, Manila; co-published with
    ICES and DANIDA) but **no Creative Commons license and no © line on that page**. It is an open-access agency
    proceedings scan — cite Moreau et al. (1993) / ICLARM Conf. Proc. 26 in full with attribution (standard agency-report
    treatment, not CC-BY-labeled data).
- **Matrix location:** **Table 2**, "Diet composition (%) of the groups of species in the Kenyan waters of Lake Victoria.
  Where no years are given, the same estimates are used for both periods." — book **p. 149** = **PDF p. 160**.
  - Orientation: **predators are rows** (13 consumer groups), **prey are columns** (groups **1–13** + **Phytoplankton** +
    **Benthic producers** + **Detritus** = 16 prey columns). Stage 1's row/column orientation statement is correct.
  - Zero cells are printed either as `-` or as an empty cell; both mean 0 and are written as `0` below.
- **Supporting tables/figures in the same chapter:**
  - **Table 1** (book p. 148 = PDF p. 159): scientific names, annual catch, EE, P/B (both periods), footnotes on group
    composition (e.g. catfishes 1/4 *Bagrus* + 3/4 *Clarias*; other tilapiines 80% *O. esculentus* in 1971, later replaced
    by *O. leucostictus* with *Tilapia zillii* introduced; haplochromine catch partitioned 25% predatory / 10%
    phytoplanktivorous / 65% benthivorous).
  - **Table 3** (book p. 150 = PDF p. 161): Q/B and W∞/K parameters (Q/B differs from Table 1's P/B-based ratios — use
    Q/B from Table 3 if computing consumption; text notes 20% unassimilated food assumed).
  - **Table 4** (book p. 151 = PDF p. 162): Biomass, gross efficiency, food intake for **15 groups** (both periods) —
    **no Biomass row for Detritus** (so omit `metrics.biomass` on detritus or source it explicitly; do not invent).
    Table 4 rounds tiny 1971 biomasses to `0.0`; **Fig. 2 boxes** (book p. 146 = PDF p. 157) give Nile perch **B = 0.004**
    and Nile tilapia **B = 0.03** t·km⁻² for 1971. Table 4 food intakes are unscaled by printed 0.95 Snoutfishes row —
    treat them as Ecopath model outputs, not a re-derivation of raw Table 2 percentages.
  - **Figs. 2 and 3** (book pp. 146–147 = PDF pp. 157–158): flow diagrams for 1971–72 and 1985–86. Both show **16 boxes**
    (13 consumers + Phytoplankton + Benthic producers + Detritus, with Detritus having an Import flow). Boxes are
    positioned on a trophic-level axis (Nile perch top, ~3.3–3.5 region).
- **EcoBase 235:** Stage 1 reported EcoBase 235 = "Lake Victoria 1971", 16 groups, metadata-only ("Datas for this model
  are not available"). In this session `ecobase.ecopath.org` timed out twice (HTTP 000 after 25–30 s on
  `soap-client.php?no_model=235`), so the EcoBase non-availability response was **not** independently re-reproduced.
  This is **moot**: the primary printed Table 2 matrix is fully obtained from the open WorldFish PDF above.

## Verified Table 2 transcription (values in %, verbatim; weights = value / 100)

Column key (prey groups 1–13 match consumer group numbers 1–13, then 14–16 basal):
`1` Nile perch · `2` Catfishes · `3` Lungfish · `4` Snoutfishes & squeakers · `5` Predatory dwarf breams ·
`6` Planktivorous dwarf breams · `7` Benthivorous dwarf breams · `8` Dagaa · `9` Nile tilapia · `10` Other tilapiines ·
`11` Zooplankton · `12` Lake prawn · `13` Macrozoobenthos · `14` Phytoplankton · `15` Benthic producers · `16` Detritus.

### Period A — 1985–86 (recommended primary web; every consumer row sums to 100.0)

| # | Predator (consumer) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 Phyto | 15 Benth | 16 Det | Row sum | nz (all) | nz excl self |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nile perch | 5.0 | 1.0 | 0.5 | 0.5 | 0.3 | 0.2 | 0.5 | 10.0 | 8.0 | 0.5 | 2.5 | 66.0 | 5.0 | 0 | 0 | 0 | 100.0 | 13 | 12 |
| 2 | Catfishes | 4.0 | 1.0 | 0.5 | 0.5 | 0.1 | 0.2 | 0.2 | 10.0 | 4.0 | 0.5 | 3.0 | 22.0 | 50.0 | 0 | 0 | 4.0 | 100.0 | 14 | 13 |
| 3 | Lungfish | 0.5 | 0.5 | 0.5 | 0.5 | 0.1 | 0.1 | 0.3 | 4.0 | 2.0 | 0.5 | 5.0 | 15.0 | 60.0 | 1.0 | 5.0 | 5.0 | 100.0 | 16 | 15 |
| 4 | Snoutfishes & squeakers | 0 | 0.5 | 0.5 | 0.5 | 0.1 | 0.1 | 0.3 | 5.0 | 4.0 | 0.5 | 5.0 | 7.0 | 70.0 | 0 | 1.5 | 5.0 | 100.0 | 14 | 13 |
| 5 | Predatory dwarf breams | 0 | 0 | 0 | 0 | 5.0 | 10.0 | 10.0 | 60.0 | 0 | 0 | 8.0 | 5.0 | 2.0 | 0 | 0 | 0 | 100.0 | 7 | 6 |
| 6 | Planktivorous dwarf breams | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.0 | 0 | 2.0 | 50.0 | 25.0 | 21.0 | 100.0 | 5 | 5 |
| 7 | Benthivorous dwarf breams | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.0 | 10.0 | 60.0 | 0 | 8.0 | 2.0 | 100.0 | 5 | 5 |
| 8 | Dagaa | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 45.0 | 5.0 | 5.0 | 35.0 | 5.0 | 5.0 | 100.0 | 6 | 6 |
| 9 | Nile tilapia | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.0 | 3.0 | 0 | 85.0 | 5.0 | 5.0 | 100.0 | 5 | 5 |
| 10 | Other tilapiines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3.0 | 2.0 | 0 | 45.0 | 30.0 | 20.0 | 100.0 | 5 | 5 |
| 11 | Zooplankton | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5.0 | 0 | 0 | 95.0 | 0 | 0 | 100.0 | 2 | 1 |
| 12 | Lake prawn | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40.0 | 0 | 5.0 | 10.0 | 25.0 | 20.0 | 100.0 | 5 | 5 |
| 13 | Macrozoobenthos | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10.0 | 1.0 | 10.0 | 5.0 | 45.0 | 29.0 | 100.0 | 6 | 6 |

Groups 6–13 are shared by both periods (Table 2 note: "Where no years are given, the same estimates are used for both
periods"); their rows are repeated in Period B below only for completeness.

### Period B — 1971–72 (pre-boom contrast; 12 rows sum to 100.0, group 4 sums to **95.0**)

| # | Predator (consumer) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 Phyto | 15 Benth | 16 Det | Row sum | nz (all) | nz excl self |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Nile perch | 1.0 | 8.0 | 2.0 | 2.0 | 35.0 | 10.0 | 25.0 | 2.0 | 1.0 | 10.0 | 1.0 | 1.0 | 2.0 | 0 | 0 | 0 | 100.0 | 13 | 12 |
| 2 | Catfishes | 0 | 5.0 | 2.0 | 2.0 | 5.0 | 5.0 | 15.0 | 2.0 | 0 | 5.0 | 3.0 | 5.0 | 50.0 | 0 | 0 | 1.0 | 100.0 | 12 | 11 |
| 3 | Lungfish | 0 | 2.0 | 2.0 | 2.0 | 1.0 | 2.0 | 2.0 | 2.0 | 0 | 2.0 | 5.0 | 10.0 | 60.0 | 0 | 5.0 | 5.0 | 100.0 | 13 | 12 |
| 4 | Snoutfishes & squeakers | 0 | 1.0 | 1.0 | 1.0 | 0.5 | 0.5 | 3.0 | 3.0 | 0 | 4.0 | 5.0 | 70.0 | 0 | 0 | 1.0 | 5.0 | **95.0** | 12 | 11 |
| 5 | Predatory dwarf breams | 0 | 0 | 0 | 0 | 10.0 | 12.0 | 18.0 | 45.0 | 0 | 0 | 5.0 | 5.0 | 5.0 | 0 | 0 | 0 | 100.0 | 7 | 6 |
| 6 | Planktivorous dwarf breams | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.0 | 0 | 2.0 | 50.0 | 25.0 | 21.0 | 100.0 | 5 | 5 |
| 7 | Benthivorous dwarf breams | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 20.0 | 10.0 | 60.0 | 0 | 8.0 | 2.0 | 100.0 | 5 | 5 |
| 8 | Dagaa | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 45.0 | 5.0 | 5.0 | 35.0 | 5.0 | 5.0 | 100.0 | 6 | 6 |
| 9 | Nile tilapia | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 2.0 | 3.0 | 0 | 85.0 | 5.0 | 5.0 | 100.0 | 5 | 5 |
| 10 | Other tilapiines | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 3.0 | 2.0 | 0 | 45.0 | 30.0 | 20.0 | 100.0 | 5 | 5 |
| 11 | Zooplankton | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 5.0 | 0 | 0 | 95.0 | 0 | 0 | 100.0 | 2 | 1 |
| 12 | Lake prawn | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 40.0 | 0 | 5.0 | 10.0 | 25.0 | 20.0 | 100.0 | 5 | 5 |
| 13 | Macrozoobenthos | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 10.0 | 1.0 | 10.0 | 5.0 | 45.0 | 29.0 | 100.0 | 6 | 6 |

**Matrix checksums (computed from tables above):**
- **1985–86:** 103 verbatim non-zero diet cells; **7 self-loops** (Nile perch 5.0%, Catfishes 1.0%, Lungfish 0.5%,
  Snoutfishes & squeakers 0.5%, Predatory dwarf breams 5.0%, Zooplankton 5.0%, Macrozoobenthos 10.0%) → **96 weighted
  edges** after self-loop omission. These 96 edges include **10 links into the Detritus node** (col 16 non-zero in
  consumers 2, 3, 4, 6, 7, 8, 9, 10, 12, 13 — Catfishes, Lungfish, Snoutfishes, Planktivorous and Benthivorous dwarf
  breams, Dagaa, Nile tilapia, Other tilapiines, Lake prawn and Macrozoobenthos). Basal groups 14–16 have no diet rows.
  All 13 consumer rows sum to 100.0% (float-exact apart from 1e-14 representation on row 4). Off-self incoming link
  counts per prey node 1–16 = `[2, 3, 3, 3, 4, 5, 5, 5, 4, 4, 12, 10, 9, 8, 9, 10]` → **0 isolated nodes**.
- **1971–72:** 96 verbatim non-zero diet cells; **7 self-loops** (Nile perch 1.0%, Catfishes 5.0%, Lungfish 2.0%,
  Snoutfishes & squeakers 1.0%, Predatory dwarf breams 10.0%, Zooplankton 5.0%, Macrozoobenthos 10.0%) → **89 weighted
  edges** after self-loop omission (includes 10 links to Detritus; off-self incoming counts per node 1–16 =
  `[0, 3, 3, 3, 4, 5, 5, 5, 1, 4, 12, 10, 8, 7, 9, 10]` — Nile perch has 0 non-cannibal predators in 1971–72 once its
  self-loop is omitted, but retains 12 outgoing feeding links so it is not isolated).
  12 consumer rows sum to 100.0%; **group 4 Snoutfishes & squeakers sums to 0.95**
  (cell values verbatim; its largest item is col 12 Lake prawn 70.0%, col 13 Macrozoobenthos is `-` = 0 — column position
  confirmed by blob centers at x=1598 [col 12] and dash at x=1710 [col 13]). No unmodelled "Import" diet row exists in
  Table 2 (unlike some Ecopath models): the 5% gap is a printed shortfall. Stage 3 options: keep weights verbatim as
  `0.70, 0.05, …` (edge weights sum 0.95 for that consumer, disclosed in `licenseNote`) — preferred house-style fidelity
  — or explicitly normalize row 4 by ÷0.95 with disclosure. Do **not** invent a 5% prey link to fill the gap.

## Structure, node kinds, geography and story checks

- **Aggregation & salmon rule:** **16 nodes 1:1 with the source model — no pooling, no splitting, no invented
  resolution.** Meets the 15–25 gate (15 floor, 25 ceiling). No salmon-rule issue: every node is a group Moreau et al.
  modeled and parameterized in Table 1.
  - `kind` / taxonomy from Table 1 (book p. 148): **5 `species`** named by binomial in Table 1 — Nile perch
    (*Lates niloticus*), Lungfish (*Protopterus aethiopicus*), Dagaa (*Rastrineobola argentea*), Nile tilapia
    (*Oreochromis niloticus*), Lake prawn (*Caridina nilotica*, full binomial also confirmed in Hart & Allanson 1981
    reference title on p. 152 — completes Stage 1's "*Caridina*"). **11 `functional-group`** with aggregation
    statements from Table 1: Catfishes (*Bagrus* + *Clarias*), Snoutfishes & squeakers (*Synodontis* + mormyrids), 3
    dwarf-bream haplochromine guilds (predatory / planktivorous / benthivorous), Other tilapiines (*Oreochromis* spp.
    mix per Table 1 footnotes f–g), Zooplankton, Macrozoobenthos, Phytoplankton, Benthic producers, Detritus. (Stage 3 may
    keep aggregation statements brief even on `species` nodes, per validator requirements.)
- **Trophic levels (structural recursion from matrix, basal Phyto/Benthic/Det = TL 1):**
  - 1985–86 (with self-loop feedback, rows ÷ sum): Nile perch **3.51**, Catfishes 3.34, Lungfish 3.17, Snoutfishes 3.20,
    Predatory breams 3.59, Planktivorous breams 2.05, Benthivorous breams 3.11, Dagaa 2.61, Nile tilapia 2.07, Other
    tilapiines 2.06, Zooplankton 2.05, Lake prawn 2.48, Macrozoobenthos 2.24. Without self-loop feedback (self-loop
    omitted): Nile perch **3.27**, all consumers 1.95–3.35.
  - 1971–72 (row 4 normalized ÷0.95, with self-loop feedback): Nile perch **4.10**, Predatory breams 3.69, Catfishes 3.54,
    others 2.05–3.41; with self-loops omitted and row 4 ÷0.95: Nile perch **3.81**, consumers 1.95–3.81.
  - Coherent vertical trophic structure in both periods (producers/detritus bottom, Nile perch & haplochromine
    predators top). Only minor guild-level omnivory inversions (e.g. benthivorous/predatory breams vs snoutfishes),
    normal for freshwater guild webs. Source's fisheries mean trophic level is stated in text on book p. 150 as **3.98**
    (early 1970s) and **4.10** (mid-1980s) — that is the *fishery catch* mean TL, not Nile perch's individual TL; do not
    confuse the two.
- **Spatial scope & pin (correction):** Chapter p. 145 (PDF p. 156) explicitly restricts the models to "only the shallow
  and intensively exploited Kenyan sector of the lake (Fig. 1). Thus, these models do not apply to the lake as a whole."
  Table 1 footnote a gives **4,200 km²** (Kenyan waters); Fig. 1 maps Nyanza Gulf (former Kavirondo Gulf; modern **Winam
  Gulf**) and adjacent Kenyan waters roughly between the equator and 1°S around 34°06′E. EcoBase's model card area of
  70,000 km² (Stage 1 sweep log) refers to whole-lake area metadata and should not be cited as the modeled area.
  Proposed pin **(−0.3, 34.5)** lies inside Winam Gulf and is appropriate. Name the web e.g. **Lake Victoria (Kenyan /
  Nyanza Gulf waters)** rather than whole-lake Lake Victoria; model periods **1971–72 and 1985–86** (Nyanza Gulf boom
  context: Nile perch catch rate 169 kg·h⁻¹ trawl high in Nyanza Gulf, Nile perch ~90% of catch weight in boom period per
  p. 144 text).
- **Biome / provenance:** `freshwater` (great lake) and `empirical` (single published ECOPATH II model; diet rows compiled
  from cited stomach-content studies — per-row Source column in Table 2: Moreau 1982; Ogari & Dadzie 1988; Greenwood 1966;
  Ssentongo & Welcomme 1985; Welcomme 1985; Fryer & Iles 1972; Greenwood 1974; Trewavas 1983; Payne 1986; Lévêque 1979;
  Hart & Allanson 1981; Lévêque et al. 1983). Correct as claimed.
  - Geographic-coverage check: `data/webs/index.json` currently has **4 `freshwater` webs** (Itaipu, Little Rock Lake,
    Tapajós, Tuesday Lake — none in Africa). (One Zimbabwe plankton web, `hwange-plankton-metaweb`, is tagged `wetland`.)
    So "first African freshwater-biome web" holds for `biome: freshwater`; keep claim phrased that way.
- **Story & period choice (corrected nuance for Stage 3):**
  - Nile perch diet shift is real and dramatic once columns are read correctly: haplochromine dwarf breams **70.0%**
    (35 predatory + 10 planktivorous + 25 benthivorous) in **1971–72** vs **1.0%** (0.3 + 0.2 + 0.5) in **1985–86**, while
    **lake prawn jumps 1.0% → 66.0%** and dagaa 2.0% → 10.0%. Haplochromine biomasses (Table 4, t·km⁻²) collapse
    3.0→0.2 (predatory), 1.9→0.1 (planktivorous), 3.6→0.2 (benthivorous), while Nile perch B rises 0.004→17.2 and Nile
    tilapia B rises 0.03→12.1. (Note: Nile tilapia B also increased strongly — success is not attributed by Moreau et al.
    solely to predation; competition and fishing pressure on haplochromines are discussed on p. 150.)
  - **Recommend 1985–86 as primary** (agrees with Stage 1): Nile perch is a genuine flagship apex with substantial B
    (17.2 t·km⁻²), and all 13 rows sum to 100.0 (avoids the 1971 group-4 0.95 shortfall in the shipped web). Put the
    1971–72 haplochromine-dominated pre-boom numbers in narrative/prose (single JSON web per house convention).
  - **Cascade honesty for Stage 3:** do not promise a specific collapse without running it. Removing **Nile perch**
    (apex predator) primarily *releases* lake prawn/dagaa prey in 1985–86 rather than collapsing consumers. Removing
    **haplochromine nodes in 1985–86** removes groups that are already tiny in the 1985 web (only 1% of Nile perch diet
    remains). Strong candidate cascade hubs to test in 1985–86: **lake prawn** (eaten by Nile perch 66%, catfishes 22%,
    lungfish 15%, etc.), **dagaa** (60% of predatory bream diet, 45% zooplanktivory contrast, eaten by lungfish/catfish/
    Nile perch), **phytoplankton** (base for zooplankton 95%, Nile tilapia 85%, dagaa 35%, planktivorous breams 50%),
    and **macrozoobenthos** (50% catfish diet, 60% lungfish & 70% snoutfishes diets in 1985). In 1971–72 haplochromines
    are 70% of Nile perch and 25% of catfish diet, but Nile perch 1971 biomass is B = 0.004 t·km⁻² (biomass-sensitive
    cascade rules would barely register Nile perch in 1971).

## Companion / alternative model check (Stage 1 open Stage-2 item #3 and retry note)

- **Natugonza et al. (2016) journal citation verified via Crossref:** Vianny Natugonza, Richard Ogutu-Ohwayo, Laban
  Musinguzi, Benedicto Kashindye, Steingrímur Jónsson (2016), "Exploring the structural and functional properties of the
  Lake Victoria food web, and the role of fisheries, using a mass balance model", *Ecological Modelling* **342:161–174**,
  DOI `10.1016/j.ecolmodel.2016.10.002` (published Dec 2016). Not opened (paywall not tested further) — **not needed**.
- **The GRÓ-FTP report URL that failed in Stage 1's session IS reachable here (HTTP 200):**
  `https://www.grocentre.is/static/gro/publication/313/document/vianny15prf.pdf` downloaded cleanly:
  **1,532,023 bytes**, SHA-256 `0a5c8499ee49e4431a126a5f5da6c0d9d79174f4108a72efd871e46252ba6536`, 50 pages, embedded
  text (Vianny Natugonza, UNU Fisheries Training Programme / GRÓ-FTP final project, 2014 whole-lake model).
  - **18 functional groups** (Table 1): groups **1–15 consumers** (1 Fish eating birds, 2 Adult Nile perch >40 cm, 3
    Juvenile Nile perch <40 cm, 4 Catfishes, 5 Marbled lungfish, 6 Snoutfishes & squeakers, 7 Zooplanktivorous dwarf
    breams, 8 Detritivorous dwarf breams, 9 Other dwarf breams, 10 Dagaa, 11 Nile tilapia, 12 Other tilapias and
    cyprinids, 13 Lake prawn, 14 Insects and Molluscs, 15 Zooplankton) + groups **16 Phytoplankton, 17 Benthic producers,
    18 Detritus**. 18 nodes raw fits 15–25 at 1:1 with **no aggregation**; splits Nile perch into two sourced
    life-stage groups (adult/juvenile split IS in the source — salmon-rule compliant).
  - Diet matrices printed in the report: **Table 3** = mass-balanced adjusted diet composition (proportions 0–1,
    **orientation is opposite to Moreau: `Prey \ predator` — rows are prey, columns are predators**); **Appendix 1** =
    original literature diet composition with an explicit printed caveat that *"values in the columns that do not add
    to one have been truncated for clarity. No truncation of data was done in ECOPATH."* So use **Table 3** (not
    Appendix 1) if this model is ever built, and disclose that it is the **adjusted balanced** matrix from a training
    report (grey literature) rather than the peer-reviewed 2016 paper's supplement, and that diets draw on mixed
    literature years rather than a single stomach-survey campaign.
  - **Verdict on companion:** genuinely obtainable as a matrix, but **not recommended over Moreau Table 2** for this
    slot: it is a single modern snapshot (~2014) after the Nile perch/haplochromine transition has already happened, so
    it lacks the 1971–72 vs 1985–86 before/after Nile-perch story that is Lake Victoria's iconic hook. Keep Moreau 1993
    (Table 2, 1985–86 primary) as the Tier 1 build; Natugonza is a verified backup only.

## Missed candidates

None (Stage 2 did not conduct a new candidate sweep).

## Stage 3 summary (actionable spec)

- **Build candidate:** `lake-victoria` — **16 nodes, 1:1 with Moreau et al. (1993) Table 2**, primary period **1985–86**.
- **Matrix:** Period A table above, weights = value ÷ 100, **omit 7 self-loops** → **96 weighted edges**, **0 isolated
  nodes** (all 16 nodes have ≥2 off-self incoming predation links in 1985–86; detritus has 10 consumers). Provenance `empirical`, biome
  `freshwater`, pin `(-0.3, 34.5)` (Winam / Nyanza Gulf, Kenyan sector), `metrics.biomass` from Table 4 (t·km⁻²) where
  present (omit on detritus; if Nile tilapia 1971 contrast is quoted use 0.03 from Fig. 2 — 1985 B values in Table 4 are
  non-zero for all 15 living groups).
- **Narrative disclosure (put in web notes / `licenseNote`):** modeled area 4,200 km² Kenyan sector (not whole lake);
  Table 2 stomach-content-derived Ecopath diets; 7 self-loops omitted; all Period A rows sum 1.000; 1971–72 pre-boom
  contrast (70% haplochromines vs 1% and lake prawn 1%→66%) from Table 2 Period B (note Snoutfishes 1971 row sums 0.95 in
  source if quoted); open WorldFish scan of ICLARM Conf. Proc. 26 (no CC license printed, full attribution given).
