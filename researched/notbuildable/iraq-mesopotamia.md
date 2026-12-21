# Iraq (Mesopotamian marshes, Shatt al-Arab) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `iraq-mesopotamia` (REGION-CANDIDATES.md, Middle East, P1)
**Verdict:** NOT BUILDABLE as swept. No candidate with obtained data. A cluster of open-access but host-blocked marsh
fish-diet studies is appendix (access), **local-retry**.

**Scope:** the Central, Hammar and Hawizeh marshes, the Shatt al-Arab, and the Tigris–Euphrates. Search box: lat 29 to
37.5, lon 38.5 to 48.7.

## Sweep log
- **Web of Life, Mangal, GATEWAy, EcoBase** (box, plus keywords iraq, mesopotam, tigris, euphrates, shatt, hammar,
  hawizeh, basra) → 0.
- **Web search** (verbatim):
  - `Mesopotamian marshes OR "Shatt al-Arab" OR "Hammar marsh" OR "Hawizeh" Iraq "food web" OR Ecopath OR "trophic"
    fish diet` → no Ecopath model. Fish-diet studies found:
    - *Trophic nature and feeding relationships among Al-Hammar marsh fishes* (11 species, 2006; e-Marefa BIM-116945);
    - *Specialization, competition and diet overlap of fish assemblages in the recently restored southern Iraqi marshes*
      (Al-Huweyza, Suq Al-Shuyoukh, East Al-Hammar, 2009; e-Marefa BIM-115581);
    - Al-Huwaiza cyprinid larval diets (2011);
    - a Chybayish marsh thesis ("five principal pathways of energy flow in the food web");
    - *Shatt al-Arab trophic relationships among 14 fish species* (10 native, 4 non-native; 2023);
    - a Kadhim PhD thesis (University of Florence repository, flore.unifi.it).
  - The hosts (faculty.uobasrah.edu.iq, iasj.rdd.edu.iq, jcoagri.uobaghdad.edu.iq, search.emarefa.net,
    flore.unifi.it) are not reachable here. The owner is unavailable to approve hosts overnight, so no host request was
    made and none were opened.

## Leads screened and rejected
- **Al-Huwaiza cyprinid larvae diets:** one life stage of a few species. **Rejected (partial subweb).**
- **Shatt al-Arab, Tigris–Euphrates mainstem:** apart from the 14-species diet-overlap paper (below), no web found.

## Appendix lead — `mesopotamian-marsh-fish-diets`
- **Sources (to be resolved):**
  - Al-Hammar 11-species feeding-relationships paper (*Basrah J.*, 2006);
  - restored-marsh diet-overlap paper (2009);
  - Shatt al-Arab 14-species study (2023);
  - Chybayish marsh thesis.
- **Data access:** **INACCESSIBLE here (local-retry).** These are open regional journals and repositories, blocked only
  by this session's network.
- **Expected content (unverified):** fish species × food-category tables (%IRI or %volume), giving 11–14 fish plus
  roughly 8–12 food categories (detritus, macrophytes, algae, zooplankton, insects, shrimp, fish). Fish-centred, like
  `lake-malawi-rocky-shore`.
- **Gates:** richness probably at least 15 (unverified). Trophic depth: piscivores (*Silurus*, *Barbus*/*Luciobarbus*)
  over omnivores over food categories. Aggregation: food categories are the source's own groups.
- **Provisional scores (unverified):** data 1, story 3 (the marshes' draining in the 1990s and restoration after 2003),
  geography 3 (no Middle East wetland web is built), cost 2, recognition 2 = 11.
- **Recorded tier:** **appendix (access), local-retry.** Re-score once a table is read.

## Retry pass (2026-12-21)
After the owner allowed the regional hosts:
- `faculty.uobasrah.edu.iq/…/1609225310.pdf` → PDF 283,282 B, sha256
  `716379cdfe5cf29029069ef60bd9db89b6324901d1bd02f08ba67d2eabf1fc50`.
  - Mohamed et al. 2012, *Ecohydrol. Hydrobiol.* 12(1):65–74, DOI 10.2478/v10104-012-0006-2 (Chybayish marsh fish
    assemblage).
  - Diets are given **only as an IRI bar figure (Fig. 2)**. **Rejected (figures only; partial fish subweb).**
- `faculty.uobasrah.edu.iq/…/1693733477.pdf` → PDF 1,365,997 B, sha256
  `8b6263c9aec4ad6e030fd33c14fa09394cccdec3097de1a0b637ac88105cbb37`.
  - Mohamed & Abood 2021, *World J. Adv. Res. Rev.* (14 Shatt al-Arab fish species).
  - Diet IRI is given **only in Fig. 2**. The tables hold Levins breadth (Table 2), Jaccard overlap (Table 3) and a
    comparison (Table 4). **Rejected (figures only; partial fish subweb).**
- e-Marefa records BIM-116945 (*Marsh Bulletin* 1(1):9–18, 2006; 11 Al-Hammar species) and BIM-115581 (*Marsh
  Bulletin* 4(1):21–35, 2009). Bibliographic pages only; full text is a subscription (walled; not bypassed).
- `iasj.rdd.edu.iq` PDFs: the connection closed mid-exchange twice (network failure). Still **local-retry**.
- **Kadhim thesis, opened:** `flore.unifi.it/retrieve/e398c37e-…/Kadhim Final thesis.pdf` → **PDF 7,434,582 B,
  201 pp., sha256 `aa005e286baab57517edfe50e21b470aa78b48b5bff567a1283f6a4f17c3cc10`**.
  - Al-Zireg, K.J.L. (2019). *Functional diversity and some ecological aspects of fish community in Hawr Ad Dalmaj
    marsh, Southern Iraq.* PhD thesis, University of Florence.
  - Its food web is **Fig. 7, "Principal pathways of energy flow in the food web of fish"**, a schematic of fish guilds.
    The only diet table is for one species (*Planiliza abu*).
  - **Rejected (schematic figure only; no matrix).**
- `mesopotamian-marsh-fish-diets` stays **appendix (access), local-retry**, now narrowed to the two *Marsh Bulletin*
  papers.

## Local retry
- Open the e-Marefa records BIM-116945 and BIM-115581, and the uobasrah.edu.iq publication PDFs 1609225310.pdf and
  1693733477.pdf. Find which holds the 11-species Al-Hammar table and the 2009 restored-marsh table.
- Open the iasj.rdd.edu.iq 2024 PDFs (481448f0…, fd929550…) and the Kadhim thesis
  (https://flore.unifi.it/retrieve/e398c37e-c8e3-179a-e053-3705fe0a4cff/).
- For the best table, record the species × food-category matrix location, the counts, and the file size and sha256.
