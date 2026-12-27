# China: middle–lower Yangtze — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `china-yangtze` (P2; lead in B4: "Yangtze estuary 2014 … Ecopath")
**Verdict:**
- **Tier 1** candidate: `danjiangkou-reservoir-ecopath`. The open CC BY diet matrix was read in full.
- **Tier 2** candidate: `qiandao-lake-ecopath` (Mangal).
- One reservoir set is appendix (access). One stream web was rejected.

**Scope:** Taihu, Poyang, Dongting, Chaohu, the Three Gorges Reservoir, the Yangtze estuary. Search box: lat 28 to 32.5,
lon 111 to 122.5. Qiandao Lake (Xin'an/Qiantang basin, Zhejiang) sits just outside the Yangtze basin but inside the
box, and no other Part D row covers east-China freshwater, so it is ledgered here.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords yangtze, taihu, poyang, dongting, chaohu, three gorges, changjiang) → 0.
- **Mangal** (box) →
  - **1473** Liu et al. 2007, Lake Qiandaohu Ecopath diet composition (dataset 101);
  - **1589** Huang et al. 2008, Hubei second-order stream benthic macroinvertebrate web (dataset 159).
- **EcoBase** (box) → 445/451 East China Sea (dissemination false; marine; `china-south-china-sea` / East China Sea
  rows). The B4 "Yangtze estuary 2014" model was not found in EcoBase by box.
- **Web search** (verbatim):
  `Ecopath model "Lake Taihu" OR "Poyang Lake" OR "Dongting Lake" OR "Chaohu" OR "Three Gorges Reservoir" OR "Yangtze estuary" functional groups diet composition open access`
  → results:
  - **Danjiangkou Reservoir** EwE (MDPI *Fishes* 2025);
  - Tanghe Reservoir (MDPI *Water* 16:200; Liaoning, so forwarded to `china-northeast`);
  - Lake Qiandao 18-group model (*Acta Hydrobiol. Sin.*);
  - **Huang et al. 2020**, three Yangtze reservoirs (Shuibuya, Geheyan, Gaobazhou) with introduced icefish,
    *Hydrobiologia* 847:3637–3657, DOI 10.1007/s10750-020-04383-y;
  - a large shallow-lake 1950s/1980s/2000s Ecopath (*Ecol. Model.* 2015; KNAW pure record, host blocked).
  - No open model for Taihu, Poyang, Dongting, Chaohu or the estuary surfaced.
  - PMC12334362, which an earlier row thought was Chaohu, is actually **Baiyangdian** (already rejected at 12 groups).

## Candidates

### danjiangkou-reservoir-ecopath — Tier 1 (score 13)
- **Source:** Huang G., Yuan T., Lei H., Guo C., Chen Z., Xiong M., Li C., Chen W., Zhang L., Wang Y., Chen F. 2025,
  "Modeling the Water Source Ecosystem in the Middle Route of the South-to-North Water Diversion Project: Implications
  for Management and Conservation", *Fishes* 10(11):576, DOI 10.3390/fishes10110576, **CC BY 4.0**.
  - The article HTML was saved this session (sha256 cf2fb8ff…).
- **Matrix:** the HTML table "Matrix of diet composition for the DJKR ecosystem model" was parsed in full: **22
  groups (19 consumers × 22 prey)**. Every consumer column sums to 1.000. The diets are based on stable isotopes plus
  literature.
- **Nodes:**
  - fish: mandarin fish, *Culter*, catfish, small carnivorous fish, **icefish *Neosalanx taihuensis*** (introduced),
    common carp, crucian carp, small pelagic fish, small demersal fish, silver carp, bighead carp, bream,
    xenocypridines, grass carp;
  - invertebrates: shrimp *Macrobrachium*, zoobenthos, microzooplankton, Cladocera, Copepoda;
  - basal: submerged plants, phytoplankton, detritus.
  - Usable raw.
- **Story:** the water source for Beijing's South-to-North diversion. The introduced icefish depresses most groups by
  eating zooplankton (41 to 47 % cladocerans and copepods). Silver and bighead carp are stocked as biomanipulators.
- **Scores:** data 3 · story 3 · geography 2 (first East Asian freshwater web) · cost 3 · recognition 2 = **13**.

### qiandao-lake-ecopath — Tier 2 (score 10)
- **Source:** Liu et al. 2007, Lake Qiandaohu (Chun'an County, Zhejiang) Ecopath diet composition, as Mangal network
  1473 (dataset 101).
- **Size:** **16 nodes, 50 weighted links** (33 predation, 9 herbivory, 8 detritivory).
- **Nodes:** *Erythroculter*, *Elopichthys*, *Pseudolaubuca*, bighead and silver carp, common carp, *Xenocypris*,
  *Sinibrama*, other fish, shrimp, molluscs, meiobenthos, zooplankton, phytoplankton, benthic producers, detritus.
- **Story:** a classic biomanipulation lake. Silver and bighead carp were stocked to suppress cyanobacterial blooms.
- **Scores:** data 3 · story 2 · geography 1 (overlaps Danjiangkou) · cost 3 · recognition 1 = **10**.
- The 18-group *Acta Hydrobiol. Sin.* version may be richer. It was not obtained.

## Appendix
- **yangtze-cascade-reservoirs-ecopath** (Huang et al. 2020, *Hydrobiologia*; three models): paywalled (Springer).
  Group counts were not confirmed. **Appendix (access), local-retry.**

## Leads screened and rejected
- **hubei-stream-macroinvertebrate-web** (Huang et al. 2008, Mangal 1589): 20 nodes and 54 binary links, but
  **herbivory and detritivory only**. There are no predator links, so this is a partial basal-consumer subweb.
  **Rejected.**
- Taihu, Poyang, Dongting, Chaohu, Yangtze estuary: no open matrix found in this pass. Gap: these are heavily studied
  in Chinese-language journals and should be revisited with CNKI-indexed sources.
