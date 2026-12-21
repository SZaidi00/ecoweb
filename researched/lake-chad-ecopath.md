**Revisit of:** researched/notbuildable/chad.md (Part B, saturation gate lapsed 2026-12-20)

# Lake Chad ECOPATH II model ("normal" period), Chad/Cameroon/Niger/Nigeria — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`lake-chad-ecopath`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1** (`researched/notbuildable/chad.md`): appendix (freshwater-saturation gate). Scores 3, 3, 3, 3, 3 = 15.
- Access was "ASSUMED, not independently verified … Table 2 … prints those groups plus detritus … no transcription was
  performed here".
- **Stage 2:** none.

**Duplicate check:** no Lake Chad web in `data/webs/` (`grep -il chad` → 0). Not built.

## Sweep log
- **Source file.** The open ICLARM Conference Proceedings 26 scan was already downloaded from the WorldFish digital
  archive for the `lake-victoria` revisit: `cp26.pdf`, 6,991,183 B, sha256
  `5b4da9358fd3b31b920f1008483d4808cb85618acb211f7af4b21666ba84b353`. No new download was needed.
- **Location in the scan.** The chapter is book pp. 153–158 = PDF pp. 164–169. The PDF page is the book page + 11, as
  in the Victoria revisit. The pages are scanned images: `pdftotext` returns nothing.
- **Pages read.**
  - Rendered pp. 164–169 at 45 dpi for orientation (contact sheet).
  - Rendered PDF p. 169 at 200 dpi and read **Table 2**: "Feeding matrix of species groups in Lake Chad from Lauzanne
    (1983) in % (weight)". The table is crisp and every cell is legible.
  - Also seen:
    - Table 1 (p. 156; input/output parameters for the "normal" period).
    - Fig. 2 (p. 157; the flow diagram, shown for orientation only and not used for data).
- **Table 2 shape.** 15 prey rows × 12 predator columns (groups 1–12). Rows 13–15 (phytoplankton, macrophytes, detritus)
  are basal.
- **Column checks.** **Every column sums to 100**, checked by hand:
  - col 1: 1+20+5+5+10+10+10+35+4;
  - col 4: 2.5+2.5+20+70+5;
  - col 10: 1+1+1+1+1+95;
  - and so on for the other nine columns.
- **Cell counts.** 74 non-zero cells:
  - 5 diagonal (cannibalism or within-group feeding): *Lates* 1, medium predators 1, small predators 1, benthic
    invertebrates 1, insects 15;
  - **69 between-group links**.
- **Not re-queried:** EcoBase model 283. Stage 1 recorded it as 15 groups, consistent with this table.

## Candidate

### Lake Chad whole-lake Ecopath model, 1970–72 "normal" phase — `lake-chad-ecopath`
- **Biome / Region:** freshwater (shallow Sahelian lake) · Africa (Chad/Cameroon/Niger/Nigeria) · **Lat/Lng (approx):**
  13.1, 14.5
- **Source:**
  - Palomares, M.L.D., Horton, K. & Moreau, J. (1993). An ECOPATH II model of the Lake Chad system. In Christensen, V. &
    Pauly, D. (eds.), *Trophic Models of Aquatic Ecosystems*, ICLARM Conf. Proc. 26: 153–158.
  - Diet data from Lauzanne, L. (1983), *Monographiae Biologicae* 53: 489–518, DOI 10.1007/978-94-009-7266-7_16.
- **Data access:** ASSUMED. Table 2 was read in full from the open WorldFish scan (file and checksum above) and the
  column sums check out.
- **Raw size:** 15 groups / 69 weighted links (plus 5 self-loops).
  - **Fish (8):** *Lates niloticus*, medium predators, small predators, *Alestes macrolepidotus*, benthivores,
    detritivores, zooplanktivores, *Sarotherodon galilaeus*.
  - **Invertebrates (4):** shrimps, benthic invertebrates, insects, zooplankton.
  - **Basal (3):** phytoplankton, macrophytes, detritus.
- **Aggregation plan:** → **15 nodes, usable raw** (1:1). This is exactly at the floor, so nothing can be pooled.
  - Drop the self-loops at Stage 3.
  - The fish guilds ("medium predators", "small predators", "benthivores" and so on) are source-defined pools. Each
    needs an aggregation statement from the chapter's text, which lists member genera for some guilds (p. 156).
- **Data type:** weighted (diet % by weight) · **Provenance:** empirical diet synthesis (Lauzanne 1983) inside an Ecopath
  model
- **Scores:** data 3 · story 3 · geography 3 · cost 3 · recognition 3 = **15**
- **Tier:** **1**
- **Notes:**
  - **Story 3:**
    - *Sarotherodon* (tilapia) is 35% of *Lates*' diet, so it is the Nile perch's key prey.
    - *Alestes macrolepidotus* eats 70% macrophytes.
    - Detritus carries the detritivores, shrimps and benthic invertebrates.
    - The lake's later shrinkage gives an unmatched real-world context.
  - **Geography 3:** this would be the first Sahelian/African freshwater web. Lake Victoria (also Tier 1, same CP 26
    volume) is pending, not built.
  - **Recognition 3:** Lake Chad's shrinkage is globally known.
  - **Time slice:**
    - The abstract says 1969–72, but the methods and EcoBase say 1970–72. Preserve this discrepancy for Stage 2.
    - The model is the "normal" period only. Do not mix it with drought-phase ("Lesser Chad") communities.
  - **Tier change:** appendix → **Tier 1** (15). Saturation has lapsed, and Table 2 has now been read and checked rather
    than only located.
