# Bangladesh (inland) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `bangladesh-inland` (REGION-CANDIDATES.md, South Asia, P1)
**Verdict:** NOT BUILDABLE as swept. The B4 lead (Kaptai Lake) has **13 groups**, so it is rejected. An earlier Kaptai
model (2020) is appendix (access), local-retry.

**Scope:**
- **In scope:** Kaptai Lake (reservoir), the Sylhet haor basin (Hakaluki, Tanguar), and the Padma floodplain and
  Chalan Beel. Search box: lat 20.5 to 26.7, lon 88 to 92.7.
- **Covered elsewhere:** the Bay of Bengal marine models (14 and 19 groups) belong to coastal rows. The Sundarbans is
  the mangrove/estuary row.

## Sweep log
- **Web of Life, Mangal, GATEWAy** → 0 (the `india-himalaya-northeast` box covers Bangladesh's northern half; no
  Bangladeshi hits).
- **EcoBase 790 "Kaptai Lake Ecosystem", opened:** `GET soap-client.php?no_model=790` → **XML 34,581 B, sha256
  `0fc3f939c434c89632baf32064752481371ae8b6115c05f1eda8a1cfe190ac97`**. `dissemination_allow` true.
  - **13 groups:** carp, snakehead, minnows, clupeid, catfish, tilapia, knifefish, *Anabas*, prawn, insects/larvae,
    zooplankton, phytoplankton, detritus.
  - The diet matrix is complete. Reference: Chakma, Ali & Alam (2026). Ecosystem modeling of Kaptai Lake, Bangladesh:
    a trophic mass-balance approach using the Ecopath framework. *Inland Waters*, DOI 10.1080/20442041.2026.2764145.
  - The Part C/B4 note recorded this as a "15-group" matrix. **The EcoBase file has 13 groups**; this sweep corrects
    that note here.
- **Web search** (verbatim):
  - `Bangladesh haor OR "Hakaluki" OR "Tanguar" OR Padma OR "Chalan Beel" OR Sundarbans freshwater Ecopath OR "food
    web" trophic model groups` →
    - Khatun et al. 2020, a preliminary Kaptai trophic model (*J. Oceanol. Limnol.* 39:223–241,
      DOI 10.1007/s00343-020-9284-5);
    - two Bay of Bengal Ecopath models (14 and 19 groups; marine);
    - Hakaluki and Tanguar fish-diversity and trophic-guild papers (*Conservation* 2022; *Heliyon* 2022; PMC7855352,
      PMC9713348).
- **Khatun et al. 2020:** `GET https://link.springer.com/article/10.1007/s00343-020-9284-5` → 3,038 B "Client
  Challenge" (JavaScript bot check). **Not bypassed.** Recorded as local-retry.

## Leads screened and rejected
- **Kaptai Lake 2026 Ecopath** (EcoBase 790): **13 groups < 15.** Pooling is not an option in reverse; splitting
  is forbidden (salmon rule). **Rejected (13 < 15).**
- **Hakaluki, Tanguar haor:** fish species lists and trophic-guild proportions; no pairwise links.
  **Rejected (no web).**
- **Padma / Chalan Beel:** nothing found. **No lead.**

## Appendix lead — `kaptai-2020-ecopath`
- **Source:** Khatun, Barman, Yi, Lupa, Zahangir & Liu (2020/2021), *J. Oceanol. Limnol.* 39:223–241.
- **Data access:** INACCESSIBLE here (Springer bot challenge; local-retry). Group count unknown. If it uses more than
  15 groups with a published diet table, it supersedes the 13-group 2026 model.
- **Provisional scores (unverified):** data 1, story 2 (a hydro reservoir that flooded the Chittagong Hill Tracts),
  geography 3, cost 2, recognition 1 = 9.
- **Recorded tier:** **appendix (access), local-retry.**

## Local retry
- https://doi.org/10.1007/s00343-020-9284-5: record the group count, the diet-table number, and the file size and
  sha256.
