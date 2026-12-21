# Cambodia — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `cambodia` (P1)
**Verdict:** NOT BUILDABLE as swept. There is one strong access-blocked lead: `tonle-sap-ecopath`, appendix (access),
**local-retry**, provisional score 13.

**Scope:** Tonlé Sap lake and floodplain, the Mekong fisheries, the Cardamoms. Search box: lat 10 to 14.7,
lon 102.3 to 107.7.

## Sweep log
- **Web of Life, Mangal, GATEWAy** (box, plus keywords cambodia, tonle, mekong, cardamom) → 0.
- **EcoBase** (box) → only Gulf of Thailand 60/412 and SW Viet Nam 415 (marine; ledgered elsewhere). No Tonlé Sap model
  is deposited.
- **Web search** (verbatim):
  - `Tonle Sap food web OR "trophic" OR Ecopath fish diet stable isotope "Tonle Sap" OR "Mekong" Cambodia food web structure`
    → hits:
    - Chea et al. 2016 (Ecopath);
    - Pool et al. 2017, *Ecosphere* (isotopic niches, 2010–2014);
    - Kong et al. 2018, *PLOS ONE* (stomach contents of 3 species);
    - Chea's thesis theses.fr 2018TOU30122;
    - core.ac.uk/download/304653048.pdf;
    - PMC9848559 (Singapore; already forwarded to `brunei-singapore`).
  - `Chea Guo Grenouillet Lek 2016 Tonle Sap "food web structure and ecosystem health" Ecopath "functional groups"`
    → the abstract only (CI 0.253, SOI 0.075, detritus 77.9 %, TL range 1 to 3.17 for snakehead). Also Holtgrieve et
    al. 2013, *PLOS ONE* (metabolism, no web) and Chevalier et al. 2023, *STOTEN* (fish declines; Archimer PDF read,
    no web).
- **Crossref:** Chea, Guo, Grenouillet & Lek 2016, "Toward an ecological understanding of a flood-pulse system lake in a
  tropical ecosystem: food web structure and ecosystem health", *Ecol. Model.* 323:1–11, DOI
  10.1016/j.ecolmodel.2015.11.014 (Elsevier).

## Candidate (access-blocked)

### tonle-sap-ecopath — appendix (access), provisional score 13
- The whole-lake Ecopath has a weighted diet matrix. Story and geography would be strong: the flood-pulse lake, the
  world's 4th-largest inland fishery, and no SE Asian freshwater web is built.
- The group count was not confirmed. The abstract gives TL 1 for phytoplankton, macrophytes and detritus, and names
  molluscs and snakehead groups.
- Provisional scores: data 2 · story 3 · geography 3 · cost 3 (assumed) · recognition 2 = 13. If ≥15 groups are
  confirmed, this would rise to Tier 1.

## Local retry
- **Chea et al. 2016**, DOI 10.1016/j.ecolmodel.2015.11.014: Elsevier, not accessible here. Read the functional-group
  table and the diet-composition table, and confirm ≥15 groups.
- **Thesis:** theses.fr 2018TOU30122 (Chea, Univ. Toulouse 2018; likely contains the full model). Blocked here: the host
  is not in the allow-list, and the user is asleep, so no host request was made. Look for the PDF on
  theses.hal.science or oatao.univ-toulouse.fr.
- **core.ac.uk/download/304653048.pdf:** Cloudflare interactive challenge (not bypassed). It may be the thesis or the
  paper's accepted manuscript.

## Leads screened and rejected (not ledgered)
- Pool et al. 2017 (isotope niches), Kong et al. 2018 (3-species diets), Holtgrieve et al. 2013 (metabolism), Chevalier
  et al. 2023 (population trends): none has a pairwise web.
