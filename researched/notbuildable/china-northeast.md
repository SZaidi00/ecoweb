# China — Heilongjiang & Jilin (with Liaoning inland) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `china-northeast` (P2)
**Verdict:** NOT BUILDABLE as swept. One appendix lead, `tanghe-reservoir-ecopath`, is open access, but its diet matrix is unpublished.

**Scope:** the Amur/Heilong River, Zhalong wetland, Changbai Mountain forest and Xingkai/Khanka Lake. The search box was widened to lat 38 to 53.5, lon 115 to 135 to take in inland Liaoning, which no other row covers. The Bohai/Yellow Sea is already `implemented/verified/china-yellow-sea-bohai*`.

## Sweep log
- **Web of Life, Mangal, GATEWAy, EcoBase** (box, plus keywords heilongjiang, jilin, liaoning, songhua, xingkai, khanka, changbai, tanghe, bohai, liao river, amur):
  - Mangal 1010/1011/1024/1061 are flea–small-mammal host–parasite networks (Hadfield 2014). They are not food webs.
  - EcoBase 210 (Bohai Sea) is out of row and already covered.
  - EcoBase 33/428/134 (Central Pacific) are off-target.
- **Web search 1** (verbatim):
  `Ecopath OR "food web" Xingkai OR Khanka OR Songhua OR "Zhalong" OR "Jingpo Lake" OR "Tanghe Reservoir" OR "Chagan Lake" functional groups trophic model northeast China`
  → Tanghe Reservoir (MDPI Water 16:200). The other hits were out-of-row Chinese reservoirs and lakes: Danjiangkou, Qiandao, Chaohu, and the S–N diversion channel.
- **Web search 2** (verbatim):
  `"Lake Khanka" OR "Xingkai Lake" OR "Chagan Lake" OR "Jingbo Lake" OR "Songhua River" OR "Amur River" Ecopath model OR "stable isotope food web" fish`
  → no model for Khanka, Chagan, Jingpo, Songhua or Amur.

## Candidates
### tanghe-reservoir-ecopath — appendix (data not obtainable: diet matrix unpublished)
- **Source:** Qiu L., Qiu Y., Peng L., Shen J., Li G., Li J. 2024. Enhancing Fishery Management in Tanghe Reservoir, China: Insights from Food Web Structure and Ecosystem Analysis. *Water* 16(2):200. DOI 10.3390/w16020200. CC BY 4.0.
- **System:** Tanghe Reservoir, Liaoyang, Liaoning. Survey 2021–2022; EwE 6.6.5.
- **What was read** (MDPI HTML; saved locally, not committed):
  - Table 2 lists 18 groups: catfish, other carnivorous fishes, carp, crucian carp, pond smelt, sharpbelly, bighead carp, silver carp, Acheilognathus, Pseudorasbora parva, other fishes, herbivorous fishes, shrimp, zoobenthos, zooplankton, phytoplankton, macrophyte, detritus.
  - Table 3 gives B, P/B, Q/B, EE and TL.
  - There is **no diet-composition table** and no supplement.
  - The Data Availability statement says further data are available "from the corresponding author" on request.
  - Figure 3 (the flow diagram) is the only place links appear. Reading links off a figure is not allowed.
- **Gates:** citable yes. **Data obtainable: no** (on request only). 18 groups is enough. Trophic structure is present.
- **Provisional score, if a matrix became available:** data 1, story 2 (stocking-driven carp fishery, introduced pond smelt), geography 2 (freshwater reservoir), cost 2, recognition 1 = **8**.
- **Unblock path:** ask the corresponding author (Shen J., Huazhong Agricultural University) for the DC matrix. This is outside scope for this agent. It is not a local-retry item, because no walled copy exists.

## Leads screened and rejected (not ledgered)
- **Zhalong wetland, Changbai forest, Amur/Songhua, Khanka/Xingkai, Chagan, Jingpo:** no food-web model found. Chinese-language (CNKI) and Russian-language Khanka literature were not searched. These are a known gap.
- **Mangal Hadfield flea networks:** host–parasite only, with no producers. They fail the trophic-structure gate.
