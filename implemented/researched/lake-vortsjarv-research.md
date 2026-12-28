**Revisit of:** researched/notbuildable/estonia.md (Part B, saturation gate lapsed 2026-12-20)

# Lake Võrtsjärv whole-lake Ecopath model, Estonia — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`lake-vortsjarv-ecopath`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1** (`researched/notbuildable/estonia.md`): appendix (freshwater saturation). Scores 3, 3, 2, 3, 2 = 13.
- The earlier sweep downloaded and read Table S1, but "the table was not independently reconciled against the balanced
  model".
- **Stage 2:** none.

**Duplicate check:** no Võrtsjärv web in `data/webs/` (`grep -il vortsj` → 0). Not built.

## Sweep log
- **figshare record.** `GET https://api.figshare.com/v2/articles/19089959` → "Modelling how bottom-up and top-down
  processes control the major functional groups of biota in a large temperate shallow lake", **CC BY 4.0**.
  - 11 files: 9 JPG figures, plus `tinw_a_2031813_sm5047.docx` (16,265 B) and `tinw_a_2031813_sm5046.docx`
    (14,587 B; Table S2 summary statistics per the previous sweep).
- **Table S1 download.** `GET https://ndownloader.figshare.com/files/34642438` → HTTP 200, `tinw_a_2031813_sm5047.docx`.
  - **16,265 B, md5 `f3e407f1a46d3de2f57294e60369f48a`** (matches figshare's `computed_md5`).
  - sha256 `bd439ee036f85230963e8717d0c71efe59c6d7d4fd8d5f4ccd45043f1ea11b57`.
- **Table S1 contents.** Parsed with python-docx: "Table S1. Diet composition of all the consumers in Lake Võrtsjärv in
  Ecopath model." It is a native Word table, not an image.
  - 23 prey rows × 17 predator columns (groups 6–22).
  - **Column sums 0.97–1.01**, which is printed rounding: group 12 = 0.97, group 9 = 0.98, the others are 0.99–1.01.
  - **111 non-zero cells.** 5 of them are on the diagonal:
    - protozooplankton 0.189;
    - perch 0.010;
    - pikeperch larva 0.025;
    - pike larva 0.024;
    - pike juvenile 0.016.
  - That leaves **106 between-group links**. One printed "0.000" cell (white bream in eel's diet) is not counted.

## Candidate

### Lake Võrtsjärv Ecopath model — `lake-vortsjarv-ecopath`
- **Biome / Region:** freshwater (large shallow eutrophic lake) · Europe (central/southern Estonia) · **Lat/Lng
  (approx):** 58.28, 26.05
- **Source:** Bhele, U., Öğlü, B., Feldmann, T., Bernotas, P., Agasild, H., Zingel, P., Nõges, P., Nõges, T. & Cremona,
  F. (2022). Modelling how bottom-up and top-down processes control the major functional groups of biota in a large
  temperate shallow lake. *Inland Waters* 12(3):368–382. DOI 10.1080/20442041.2022.2031813. Supplement: figshare
  10.6084/m9.figshare.19089959 (CC BY 4.0).
- **Data access:** ASSUMED. Table S1 was opened from the open figshare supplement (checksums above), and its column sums
  were checked.
- **Raw size:** 23 groups / 106 weighted links (plus 5 self-loops).
  - **Basal (6):** large phytoplankton, small phytoplankton, emergent macrophyte, floating macrophyte, submerged
    macrophyte, detritus.
  - **Invertebrates (3):** protozooplankton, metazooplankton, macrozoobenthos.
  - **Fish (14):**
    - ruffe, roach, bleak, white bream, bream, smelt, perch;
    - eel (stocked);
    - pikeperch larva, juvenile and adult;
    - pike larva, juvenile and adult.
- **Aggregation plan:** → **23 nodes, usable raw** (1:1).
  - Keep the life stages. They carry the cannibalism and ontogeny story.
  - If Stage 3 needs fewer nodes, the three macrophyte groups (each eaten only by macrozoobenthos, group 8) can be
    pooled losslessly into "macrophytes", giving 21 nodes. The diet weight is the sum of the three cells.
  - Drop the self-loops at Stage 3.
- **Data type:** weighted (diet fractions) · **Provenance:** empirical Ecopath synthesis from long-term monitoring and
  fisheries data
- **Scores:** data 3 · story 3 · geography 2 · cost 3 · recognition 2 = **13**
- **Tier:** **1**
- **Notes:**
  - **Story 3:**
    - Ruffe and bream are the main prey of pikeperch (adult: ruffe 0.230, bream 0.176) and pike (adult: ruffe 0.273,
      bream 0.234).
    - Stocked eel is a non-native top consumer. Adult pike (0.099) and adult pikeperch (0.10) eat it.
    - Protozooplankton is a hub for almost every fish.
    - Piscivore fishing and eel stocking are natural removal and addition scenarios.
  - **Geography 2:** this would be the first Baltic-region lake. Other European lake candidates are pending (Constance,
    Heimdalsvatn, Gredos), and none is built.
  - **Variants:** do not mix with the 2018 model, the 2023 ATN (Amur sleeper invasion) or the 2025 reduced calibrations.
    This is the 2022 uninvaded baseline.
  - **Tier change:** appendix → **Tier 1** (13). Saturation has lapsed, and the matrix has been re-downloaded (md5 matches
    figshare) and reconciled by column sums.
