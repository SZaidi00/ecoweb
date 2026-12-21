# Levant (Israel, Jordan, Lebanon, Syria, Palestine) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `levant` (REGION-CANDIDATES.md, Middle East, P1)
**Verdict:** NOT BUILDABLE as swept. No candidate with obtainable data. The strongest lead (the Lake Kinneret 29-group
Ecopath) is appendix (access), **local-retry**. The provisional score is 12, so it would be Tier 1-grade if the matrix is
obtained.

**Scope:**
- **In scope:** Lake Kinneret (Sea of Galilee), the Hula wetland, the Dead Sea springs and oases, the Negev and Arava,
  and the Azraq oasis. Search box: lat 29 to 37.5, lon 34 to 39.5.
- **Covered elsewhere:** `aqaba-reef-carbon-lim` (Jordan; rejected) and the Cyprus shelf (EcoBase 746; a Cyprus row).

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords kinneret, galilee, hula, israel, jordan, lebanon, syria, negev, azraq,
  dead sea) → 0.
- **Mangal** → only keyword noise (Kopelke sawfly webs in Norway, matched on "jordan" in "Fjordane").
- **EcoBase**:
  - **230 Lake Kinneret**: 14 groups, reference year 1980, `dissemination_allow` false. Walline, Pisanty, Gophen &
    Berman 1993, ICLARM CP 26, book p. 103.
  - 746 Cyprus shelf: another row.
- **Web search** (verbatim):
  - `Lake Kinneret Ecopath model food web Gal OR Makler-Pick diet matrix groups` →
    - Ofir et al. 2016, *Ecol. Model.* 320:145–157 (two static models, 1990–93 vs 2006–10, around a regime shift);
    - Ofir et al. 2017, *Ecol. Model.* 348:14–24 (biomanipulation EwE scenarios);
    - an iEMSs 2016 conference abstract (BYU ScholarsArchive), which states **"29 groups … 7 phytoplankton groups,
      3 zooplankton functional groups, all commercial fish species and top predators like the catfish and cormorant"**;
    - Makler-Pick & Gal 2017, *Biology* 6:22 (a hydrodynamic-ecological model, not a diet matrix).
  - `Negev OR "Hula" OR Azraq OR "Dead Sea" spring food web trophic network arthropods OR macroinvertebrates Israel
    Jordan community` →
    - Furth 1983, *Hydrobiologia* 102:3–25 (a Dead Sea oasis aquatic insect inventory);
    - an Arava arthropod food-source paper (*J. Arid Land*, s40333-021-0009-1);
    - Negev spider intraguild predation (five species);
    - marbled crayfish trophic ecology in ephemeral streams (HUJI).
- **Crossref:**
  - Ofir, E., Gal, G., Goren, M., Shapiro, J. & Spanier, E. (2016). DOI 10.1016/j.ecolmodel.2015.08.026.
  - Ofir et al. (2017). DOI 10.1016/j.ecolmodel.2016.12.019.
  - Both carry the Elsevier user licence only (not open access).
  - Also found: *The Pelagic Food Web*, in *Lake Kinneret: Ecology and Management* (Springer 2014), DOI
    10.1007/978-94-017-8944-8_17. Springer TDM licence, behind the Springer identity redirect.
- **BYU ScholarsArchive** (iEMSs abstract): host not allowed. The owner is unavailable to approve hosts overnight, so
  no host request was made and it is marked local-retry.

## Leads screened and rejected
- **Lake Kinneret 1980 ECOPATH II** (Walline et al. 1993; EcoBase 230): **14 groups < 15.** **Rejected (14 < 15)**, as
  for Lake George and Lake Kivu from the same volume.
- **Dead Sea oasis entomofauna** (Furth 1983): inventory. **Rejected (no web).**
- **Negev spiders; Arava arthropods; marbled crayfish:** single-guild or single-species trophic studies. **Rejected
  (partial subweb).**
- **Hula, Azraq:** no web or diet matrix found. **No lead.**

## Appendix lead — `lake-kinneret-ecopath`
- **Source:** Ofir et al. (2016), *Ecol. Model.* 320:145–157, DOI 10.1016/j.ecolmodel.2015.08.026. Companion:
  Ofir et al. 2017.
- **Model:** two balanced Ecopath models (1990–93 and 2006–10) with **about 29 groups**: 7 phytoplankton, 3
  zooplankton, the commercial fish species (including the endemic Kinneret bleak *Mirogrex terraesanctae*, St Peter's
  fish/tilapia, and the catfish *Clarias*), cormorants, detritus and bacteria. The group count is from the conference
  abstract via the search snippet, not yet read.
- **Data access:** **INACCESSIBLE (local-retry).** Elsevier paywall; the BYU abstract host is not reachable here; no
  open author copy found. The diet matrix may be in the paper's supplementary data (unverified).
- **Gates (provisional):** citable; about 29 groups pass richness, with a sourced aggregation (phytoplankton groups
  could be pooled if needed); full trophic structure. Data is the failing gate.
- **Provisional scores (unverified):** data 1, story 3 (the Sea of Galilee; a regime shift; the endemic bleak; a
  biblical fishery), geography 3 (no Middle East freshwater web is built), cost 2, recognition 3 = **12**. Tier 1 if the
  matrix is obtained (data would then score at least 2).
- **Recorded tier:** **appendix (access), local-retry.** Highest priority for local retry among the Part D leads so far.

## Retry pass (2026-12-21)
- After the owner allowed `scholarsarchive.byu.edu`: `GET …/iemssconference/2016/Stream-A/50/` → HTML 47,757 B. The
  abstract confirms **"29 groups in the model that included 7 phytoplankton groups, 3 zooplankton functional groups,
  all commercial fish's species and top predators like the catfish and cormorant birds"**. It is an abstract only, with
  no matrix.
- The matrix is still behind the Elsevier paywall: **local-retry** stands.

## Local retry
1. https://doi.org/10.1016/j.ecolmodel.2015.08.026: the paper plus any "Appendix A. Supplementary data" (the diet
   composition table). Also check the corresponding author's (Gal, Kinneret Limnological Laboratory) or the University
   of Haifa CRIS page (cris.haifa.ac.il) for an accepted manuscript.
2. https://scholarsarchive.byu.edu/iemssconference/2016/Stream-A/50: confirm the group list.
3. https://doi.org/10.1016/j.ecolmodel.2016.12.019 (2017 EwE paper): may repeat the diet matrix.
- Record the group names, which period's model, the diet-table location, and the file size and sha256.
