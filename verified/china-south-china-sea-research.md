# China — South China Sea shelf (Beibu Gulf, Daya Bay, Hainan, Hong Kong, Macau) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `china-south-china-sea` (P3)
**Verdict:**
- **Tier 2:** `northern-south-china-sea-ecopath` (9) and `dongzhaigang-mangrove-bay-ecopath` (8, high-curation-risk).
- **Appendix:** `beibu-gulf-ecopath-1997` (EcoBase not disseminated) and `beibu-gulf-marine-ranching-ecopath` (diet in a Springer supplement; local-retry).

**Scope:** the Beibu Gulf (Ecopath 1960/1998), Daya Bay, Hainan, Hong Kong waters and Macau.
- `pearl-river-estuary` is built.
- `xisha-islands` was rejected in the coral sweep.
- Taiwan models are covered by the `taiwan` row.

**Search box:** lat 5 to 24, lon 105 to 121.

## Sweep log
- **`geo.py 5 24 105 121 "South China Sea,Beibu,Tonkin,Pearl River,Hainan,Daya,Xisha,Nansha,Sanya,Hong Kong,Zhanjiang,Paracel,Spratly"`:**
  - **EcoBase:**
    - 408 Beibu Gulf 1997, 20 groups (Chen, Qiu, Jia & Xu 2008), **not disseminated**.
    - 409 Beibu Gulf 1997, 16 groups (Chen, Qiu & Jia 2006), not disseminated.
    - **410 Northern South China Sea**, 38 groups (Cheung 2007), disseminated.
    - Also in the box but outside this row: 469 Pauly 1980 South China Sea (13 groups, open ocean); Taiwan 267, 453 and 454 (in `taiwan`); Philippines, Vietnam, Malaysia and Brunei models (in other rows).
  - **Mangal:** 89 Tapong Bay (Taiwan; already ledgered). 1102 is a mis-geocoded Australian web.
  - **Web of Life, GATEWAy:** nothing.
- **EcoBase 410 diet check** (proportion + import ≈ 1): no group off by more than 0.02.
- **Web search** (verbatim):
  `Ecopath model "Daya Bay" OR "Beibu Gulf" OR "Hainan" OR "Hong Kong" trophic structure functional groups diet composition open access`
  → hits:
  - Jiang et al. 2023 (Dongzhaigang Bay, Hainan; *Front. Mar. Sci.*), opened;
  - Cheng, Yu et al. 2025 (Beibu Gulf marine ranching; *J. Oceanol. Limnol.*; ORBi copy), opened;
  - a Daya Bay Ecopath mention on an unofficial host (not followed);
  - **nothing for Hong Kong or Macau.**
- **Opened:**
  - the frontiersin.org full-text HTML for 10.3389/fmars.2023.1277226 (Table 2, the diet matrix, is printed in the article);
  - the ORBi PDF of 10.1007/s00343-025-4285-z (the diet matrix is in Supplementary Tables S3/S4, not in the PDF).

## Tier 2

### northern-south-china-sea-ecopath — Tier 2 (score 9)
- **Source:** Cheung W.W.L. 2007. *Vulnerability of marine fishes to fishing: from global overview to the Northern South
  China Sea.* PhD thesis, University of British Columbia. EcoBase **410** (1970s model; shelf; China/Viet Nam).
- **Read (EcoBase):** **38 groups and 434 links**, diets clean.
  - Top predators and large animals: pelagic and demersal sharks and rays, other mammals, seabirds, sea turtles.
  - Large croakers and hairtail, each split into adult and juvenile.
  - Other fish: groupers, snappers, threadfin breams, bigeyes, lizardfish, melon seed, pomfret, and pelagic and demersal fish by size.
  - Invertebrates and base: cephalopods, jellyfish, shrimps, crabs, benthic crustaceans, polychaetes, echinoderms, sessile invertebrates, zooplankton, phytoplankton, benthic producers, detritus.
- **Aggregation:** 38 → about 22, merging the size and stage splits.
- **Story:** the Hong Kong and Guangdong shelf before collapse, built as the reference for one of the world's most overfished seas.
- **Scores:** data 3 · story 2 · geography 1 · cost 2 · recognition 1 = **9**.

### dongzhaigang-mangrove-bay-ecopath — Tier 2 (score 8; high-curation-risk)
- **Source:** Jiang C., Pauly D., Wang W., Du J., Cheng J., Wang M. 2023. A preliminary model of the mangrove ecosystem of
  Dongzhaigang Bay, Hainan, (China) based on Ecopath and Ecospace. *Front. Mar. Sci.* 10:1277226. CC BY 4.0.
- **Read:**
  - **Table 1:** 28 groups.
    - Bay-wide: seabirds, omnivores, small and large carnivores, detritivores, shrimps, small and large crabs, the mangrove clam *Polymesoda erosa*, other molluscs.
    - Then omnivores, carnivores, polychaetes, zooplankton, primary producers and detritus, **replicated for three zones**: mangrove (I), mudflat (II) and deep (III).
  - **Table 2:** the diet matrix is printed in the article. Producer columns 14, 18 and 22 are omitted.
  - **Caveats:**
    - Diets are "mainly from FishBase and SeaLifeBase, as modified to achieve balance."
    - Groups are generic trophic guilds.
    - The zone replicates collapse to about 15 distinct types.
- **Story:** a Ramsar mangrove bay on Hainan with no sharks or mammals, so seabirds and bony fish are the top predators.
- **Scores:** data 2 (literature-based diets) · story 1 (generic guilds) · geography 1 · cost 2 (choose zoned or collapsed) · recognition 2 = **8**.

## Appendix
- **beibu-gulf-ecopath-1997:**
  - **Source:** Chen Z.Z., Qiu Y.S., Jia X.P., Xu S.N. 2008. Using an ecosystem modeling approach to explore possible ecosystem impacts of fishing in the Beibu Gulf, northern South China Sea. *Ecosystems*, pp. 1318–1334 (the volume is not given). DOI 10.1007/s10021-008-9200-x. Citation as in the EcoBase index record. EcoBase 408, 20 groups.
  - **Status:** not disseminated, and the paper is on Springer (access). The 16-group 2006 version is EcoBase 409.
  - **Provisional score:** data 1 · story 2 · geo 1 · cost 3 · rec 2 = **9**. Held in the appendix until the matrix is seen.
- **beibu-gulf-marine-ranching-ecopath** (local-retry, Springer ESM):
  - **Source:** Cheng C., Yu H. et al. 2025. Ecological characteristics and carrying capacity analysis of marine ranching ecosystem in Beibu Gulf based on Ecopath model. *J. Oceanol. Limnol.* DOI 10.1007/s00343-025-4285-z.
  - **Read (ORBi PDF):** paired ranching and control-area models, with 25 and 20 functional groups.
  - **Missing:** diets come from the literature plus FishBase, and are in Supplementary Tables S3/S4, which are not in the PDF.
  - **Provisional score:** data 1 · story 1 · geo 1 · cost 2 · rec 1 = **6**.

## Local retry
- Springer ESM for 10.1007/s00343-025-4285-z, Tables S3/S4 (the Beibu ranching diet matrices).
- The Chen et al. 2008 Beibu Gulf diet table (Springer).
