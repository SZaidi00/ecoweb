# Vietnam — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `vietnam` (P1; lead from B4: "SW Viet Nam coast (EcoBase 318)")
**Verdict:** one low **Tier 2** candidate (`sw-vietnam-shelf-ecopath`). One Ecopath was rejected on richness. Isotope
studies were noted.

**Scope:** the Mekong delta, the SW coast, Tam Giang–Cau Hai lagoon, Ha Long Bay and Cat Ba, Nha Trang, Can Gio, and
Cat Tien. Search box: lat 8 to 23.5, lon 102 to 110.

## Sweep log
- **Web of Life, Mangal, GATEWAy** (box, plus keywords vietnam, mekong, ha long, halong, tam giang, can gio,
  nha trang, cat tien) → 0.
- **EcoBase** (box) →
  - **415 "South West Viet nam"** (15 groups, 1994, dissemination true; the B4 note's "318" is a mis-ID: 415 is the
    only SW Vietnam model);
  - 408/409 Beibu Gulf (16 and 20 groups, dissemination false; belong to `china-south-china-sea`);
  - 410 North South China Sea (38 groups, 1970; transboundary; belongs to `china-south-china-sea`);
  - 60/412 Gulf of Thailand (already ledgered).
- **Web search** (verbatim):
  - `Vietnam Ecopath model "Tam Giang" OR "Can Gio" OR "Mekong delta" OR "Nha Trang" OR "Ha Long" trophic model functional groups diet matrix`
    → Van et al. 2010 (Mekong coastal Ecopath, open via Archimer); a Ghent thesis TOC (Pham Viet Anh); a 2026 ECSS
    linear inverse model (no access checked); Frontiers fmars.2023.1277226 (Crossref: Dongzhaigang Bay, Hainan, so out
    of row).
  - `"Tam Giang" lagoon OR "Can Gio" mangrove OR "Nha Trang Bay" OR "Cat Ba" food web stable isotope OR Ecopath OR "gut content" fish trophic Vietnam`
    → isotope and fatty-acid studies only: Can Gio 2019 (MNHN/HAL hal-02188751); Red River mangrove fish, 23 species
    in 5 feeding groups (Hydrobiologia 2014); Ba Ria–Vung Tau trace-element work. None has a pairwise matrix.

## Candidate

### sw-vietnam-shelf-ecopath — Tier 2 (score 8)
- **Source:** EcoBase model 415 "South West Viet nam".
  - Reference: Christensen V., Garces L., Silvestre G., Pauly D. (2003), *Fisheries impact on the South China Sea large
    marine ecosystem: a preliminary analysis using spatially-explicit methodology*. pp. 51–62 in Silvestre et al.
    (eds), WorldFish Conf. Proc. 67.
  - The chapter was not opened this pass. The reference is as EcoBase gives it.
  - XML retrieved via `soap-client.php?no_model=415` (26,118 B).
- **Nodes:** 15 groups, at the richness floor:
  - Large predators, Tuna, Demersal predators, Medium pelagics, Other pelagics, small pelagics, Leiognathids, Reef fish,
    Other small demersals, Cephalopods, Crustaceans, Zoobenthos, Zooplankton, Phytoplankton, Detritus.
  - The diet matrix is fully populated in the XML; every consumer has prey > 0.
- **Concerns:**
  - The diets are template-like (round fractions such as 0.75/0.15/0.10 and 0.9/0.1).
  - It is a regional spatial-model sub-box, not a site study.
  - It is marine (heavily represented), and the Gulf of Thailand is already built next door.
- **Scores:** data 2 · story 1 · geography 1 · cost 3 · recognition 1 = **8**.

## Leads screened and rejected
- **mekong-delta-coastal-ecopath:** Van, Phuong, Dinh, Villanueva & Moreau 2010, *Asian Fisheries Science*
  23:208–223.
  - Open PDF: archimer.ifremer.fr/doc/00143/25419/23570.pdf, 200,689 B, sha256 41e5f9ca….
  - It has 14 groups including Detritus, with the diet matrix in Table 4. **Rejected (richness, <15).**
- **Can Gio, Red River mangrove, Ba Ria isotopes:** no pairwise links. Not ledgered.
- **Tam Giang–Cau Hai, Ha Long, Cat Tien:** nothing found.
