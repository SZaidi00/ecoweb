# Mali, Niger, Burkina Faso (western Sahel) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `sahel-west` (REGION-CANDIDATES.md, Africa, P1)
**Verdict:** NOT BUILDABLE as swept. No Tier 1 or Tier 2 candidate. One freshwater reservoir Ecopath model is appendix
(access), local-retry.

**Scope:**
- **In scope:** the Inner Niger Delta, the Sélingué and Manantali reservoirs (Mali), the Bagré, Kompienga and Lake Bam
  reservoirs (Burkina Faso), the W–Arly–Pendjari parks, and Sahelian temporary ponds. Search box: lat 10 to 20, lon −17
  to 16.
- **Out of scope:** the coastal hits in the box (Senegal, Gambia, Guinea, Mauritania) are coast rows already covered
  (`sene-gambian-shelf` and `senegal-bamboung-mpa` are built). Chad is covered by the `chad` sweep and
  `lake-chad-ecopath`.

## Sweep log
- **Web of Life, Mangal, GATEWAy** (box, plus keywords niger, mali, burkina, senegal, gambia, bagre, sahel, volta,
  selingue, manantali, kainji, guiers, saloum) → 0.
- **EcoBase** (391-model list) → only coastal or shelf models (Bamboung 179/180; Gambia 49–51; Guinea 646/725/726;
  Guinée-Bissau 57; Mauritania 98/650/651/689; Senegambia 133; Sierra Leone 135/136; Nigeria 517; NW Africa 118;
  Central Atlantic 28/29), plus Lake Chad 283 (already ledgered). **No inland Sahel model.**
- **Web search** (verbatim):
  - `Villanueva Ouedraogo Moreau 2006 Bagré reservoir Ecopath trophic relationships Burkina Faso` → no open copy.
    - Villanueva's lagoon comparison (Archimer 1631, Ébrié/Nokoué; belongs to `gulf-of-guinea-west` and other rows);
    - a Ghana review (journals.ug.edu.gh) citing "Reservoir Bagré (Villanueva, Ouedraogo, & Moreau, 2006)".
  - `"Trophic relationships in the recently impounded Bagré reservoir" pdf` → no copy of the paper.
  - `"Inner Niger Delta" OR Sélingué OR Manantali OR "Lake Bam" OR Kompienga food web OR Ecopath trophic model` →
    - Sélingué/Manantali seasonal fish stable isotopes (2005, *Isotopes Environ. Health Stud.*, DOI
      10.1080/10256010500131734);
    - Kuper et al. 2003, an integrated Inner Niger Delta model.
  - `"food web" Sahel temporary pond OR Pendjari OR "W National Park" OR Arly Burkina Faso Niger Mali invertebrates
    amphibians trophic` →
    - Zongo & Boussim (Burkina pond algae and tadpole predation);
    - Kaboré et al. 2022, *Front. Conserv. Sci.* (wetland bio-indicators);
    - Dalu et al. 2017 (a South African pond, out of region).
- **Crossref:**
  - Villanueva, M.C., Ouedraogo, M. & Moreau, J. (2006). Trophic relationships in the recently impounded Bagré
    reservoir in Burkina Faso. *Ecological Modelling* 191:243–259. DOI 10.1016/j.ecolmodel.2005.04.031.
  - Kuper, M., Mullon, C., Poncet, Y. & Benga, E. (2003). *Ecol. Model.* 164:83–102. DOI 10.1016/S0304-3800(03)00006-1.
  - Minoungou et al. 2023. Trophic structure of the fish community in the Samandeni Reservoir. *Open J. Ecol.* 13:621–632.
    DOI 10.4236/oje.2023.139038.
- **Archimer** search for a Bagré author copy (`/search?q=Bagré`) → 404. The Lake Kivu author manuscript (same first
  author; see `rwanda-burundi-kivu`) does not cite Bagré, so the group count is not obtainable second-hand. It would not
  be used in any case.

## Leads screened and rejected
- **Sélingué / Manantali isotopes** (2005): seasonal fish δ15N shifts; no link list. **Rejected (no web).**
- **Inner Niger Delta integrated model** (Kuper et al. 2003): a hydrology–fishery–land-use simulation, not a
  trophic web. **Rejected (no trophic structure).**
- **Samandeni Reservoir fish trophic structure** (Minoungou et al. 2023): fish trophic guilds only. **Rejected (partial,
  fish only).**
- **Burkina temporary ponds; Sahel wetland bio-indicators:** anecdotal predation and monitoring lists. **Rejected (no
  web).**
- **W–Arly–Pendjari, Inner Niger Delta birds, Aïr:** no terrestrial web, composite or diet matrix found. **No lead.**

## Appendix lead — `bagre-reservoir-ecopath`
- **Source:** Villanueva, Ouedraogo & Moreau (2006), *Ecol. Model.* 191:243–259, DOI 10.1016/j.ecolmodel.2005.04.031.
- **Data access:** **INACCESSIBLE (local-retry)**. Elsevier paywall; no author copy found (Archimer search 404). Group
  count and diet table not seen.
- **Story:** a newly impounded Sahelian reservoir (filled in 1993), with generalist fish replaced over time. There is no
  African reservoir web in the build, and freshwater has only 4 webs.
- **Provisional scores (unverified):** data 1, story 3, geography 3, cost 2, recognition 1 = 10. Tier 2 at best, only
  if at least 15 groups and an open diet matrix are confirmed.
- **Recorded tier:** **appendix (access), local-retry.**

## Local retry
- https://doi.org/10.1016/j.ecolmodel.2005.04.031: look for an institutional or author copy (IRD Horizon, ResearchGate,
  HAL).
- Record the number of groups, the diet-table number, and the file size and sha256.
