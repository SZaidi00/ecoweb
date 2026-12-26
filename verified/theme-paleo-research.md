# Fossil food webs — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `theme-paleo` (thematic cross-cut)
**Verdict:**
- **Tier 2 (high-curation-risk):** `dinosaur-park-formation-web` (11), `burgess-shale-web` (10), `chengjiang-shale-web` (9).
- **Appendix:** `polish-basin-triassic-jurassic-webs`.
- `messel-shale-food-webs` is already ledgered (blocked at Stage 3).
- No fossil web can have observed feeding for most links. These three state their evidence link by link or group by group, which is why they are kept.

## Sweep log
- **Databases** (`geo.py`, keyword match, no box; plus a comparison of the whole Mangal and EcoBase indexes with the ledger): nothing for fossil, Cambrian, shale, Cretaceous or Permian.
- **Web searches** (verbatim):
  - `fossil food web dataset species feeding links Burgess Shale Chengjiang Messel OR Cretaceous OR Permian OR Pleistocene paleo food web supplementary matrix`
  - `Hell Creek OR Karoo OR "Dinosaur Park" OR "La Brea" OR "Rancho La Brea" paleo food web species trophic links published dataset Roopnarine`
  - `Dinosaur Provincial Park food web "tyrannosaurs were dragons, not lions" thesis McGill trophic links species list matrix`

## Tier 2
- **dinosaur-park-formation-web (11, high-curation-risk):**
  - **Source:** Demers-Potvin A. 2025. *The Biodiversity of the Dinosaur Provincial Park Ecosystem and its Vicinity in the Late Cretaceous (Campanian) of Western Canada Through Space, Time, and Energy Flow.* Thesis, McGill University. Chapter 4 and Appendix V. PDF open at mcgill.scholaris.ca (all rights reserved).
  - **Read:** Table 4.2 gives the web at several sizes. The full Megaherbivore Assemblage Zone 1a web has 194 nodes and 3,376 links. The "trophic species" version has **87 nodes and 745 links**.
  - **No matrix is printed.** The matrices were kept in an Excel file that I did not find in the thesis or online. Appendix V (pp. 423–458) justifies nodes and links in prose, group by group. Best route: **ask the author for the matrix**. Rebuilding from Appendix V is possible but slow.
  - **Evidence:** stomach contents, bite marks, tooth wear, isotopes, jaw mechanics and body size, ranked by group in Table 4.1. Plant and insect links partly borrow from the Messel web.
  - **Caveat:** Appendix V describes a plant-detailed version being prepared for a second paper, not exactly the version analysed in Chapter 4.
  - **Story:** *Gorgosaurus* changes diet as it grows (young juvenile, juvenile, adult), among hadrosaurs, horned dinosaurs, crocodilians and champsosaurs. The strongest "deep time" option.
  - **Scores:** data 2 · story 3 · geo 2 · cost 1 · rec 3 = **11**.
- **burgess-shale-web (10, high-curation-risk):**
  - **Source:** Dunne J.A., Williams R.J., Martinez N.D., Wood R.A., Erwin D.H. 2008. Compilation and network analyses of Cambrian food webs. *PLoS Biology* 6(4):e102. DOI 10.1371/journal.pbio.0060102. Table S7.
  - **Read:** **142 taxa, 771 links**, each rated by the authors: **360 "possible", 410 "probable" and only 1 "certain"**. Most links are expert judgement from body form, not direct evidence. Evidence per taxon is in Table S2.
  - **Story:** *Anomalocaris* and the first complex animal food webs, 505 million years ago.
  - **Scores:** data 1 · story 3 · geo 2 · cost 1 (142 → ~25) · rec 3 = **10**.
- **chengjiang-shale-web (9, high-curation-risk):**
  - **Source:** same paper, Table S6; evidence in Table S1.
  - **Read:** **85 taxa, 559 links** (375 "possible", 158 "probable", 26 "certain"). A few more links are certain here than at Burgess, but two thirds are only "possible".
  - **Story:** the older sister site in Yunnan, China, about 520 million years ago. Smaller, so cheaper to trim, but less known. Build one of the two Cambrian webs, not both.
  - **Scores:** data 1 · story 3 · geo 2 · cost 1 · rec 2 = **9**.

## Appendix
- **polish-basin-triassic-jurassic-webs (matrix not confirmed):** Qvarnström M. et al. 2024. Digestive contents and food webs record the advent of dinosaur supremacy. *Nature* 636:397–403. DOI 10.1038/s41586-024-08265-4. Data: figshare 26103031. Links come from fossil droppings and vomit across 5 assemblages, which is unusually direct evidence. Supplementary Tables 1–13 were not read (download incomplete), so node counts are unknown. **Worth a second look.**

## Rejected
- **End-Cretaceous networks** (*Science Advances* 2022, DOI 10.1126/sciadv.add5040; authors to confirm): 15 guilds, undirected, inferred by a statistical model.
- **Mid-Cambrian Raymond Quarry** (Swain, Devereux & Fagan 2021, *iScience* 24:102271): links inferred from abundance patterns.
