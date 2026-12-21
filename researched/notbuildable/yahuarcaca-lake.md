**Revisit of:** implemented/researched/colombia-research.md (Part B, saturation gate lapsed 2026-12-20)

# Yahuarcaca lake system, Colombian Amazon — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`yahuarcaca-lake`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1** (`implemented/researched/colombia-research.md`): appendix (freshwater saturation). Scores 2, 3, 3, 2, 3 =
  13. "A complete source-resolved seasonal edge matrix was not independently obtained or counted"; the raw size was
  "not extracted".
- **Stage 2** (`implemented/verified/colombia.md`): confirmed (record only). The citation matches Crossref exactly. The
  "DOI redirects to revistas.unisucre.edu.co, which currently serves an anti-bot challenge page". The complete seasonal
  matrix was never obtained.

**Duplicate check:** no Yahuarcaca web in `data/webs/` (`grep -il yahuarcaca` → 0). The Amazon web already built,
`tapajos-river`, is a different system.

## Sweep log
- **Crossref.** `GET https://api.crossref.org/works/10.24188/recia.v4.n1.2012.298` returned:
  - title: "Análisis de las relaciones tróficas en un lago de inundación de la amazonia colombiana";
  - **licence CC BY-SA 4.0**;
  - full-text link `https://revistas.unisucre.edu.co/index.php/recia/article/viewFile/298/340` (application/pdf, VoR).
- **DOI resolver.** `GET https://doi.org/10.24188/recia.v4.n1.2012.298` → 302 to
  `https://revistas.unisucre.edu.co/index.php/recia/article/view/298`. That host is not reachable from this session.
  Stage 2 recorded that it serves an anti-bot challenge, which must not be bypassed. The PDF was **not opened**.
- **Repository searches** (no deposit of the trophic matrix found):
  - Zenodo `q=Yahuarcaca&size=10`: taxonomic and parasite records only.
  - figshare `{"search_for":"Yahuarcaca"}`: figures from parasite and fish-distribution papers.
  - EuropePMC `query=Yahuarcaca`: parasites, cladocerans, the *Sci. Total Environ.* conservation case study (2020,
    DOI 10.1016/j.scitotenv.2020.138186) and carbon accumulation. No trophic-web data.
- **Prieto Piraquive (2018) doctoral thesis** (aacademica.org): that host is not allowed here. Not opened.

## Candidate

### Yahuarcaca lake system, Leticia, Colombian Amazon — `yahuarcaca-lake`
- **Biome / Region:** freshwater (Amazon várzea floodplain lake) · South America (Amazonas, Colombia) · **Lat/Lng
  (approx):** −4.19, −69.95
- **Source:** Andramunio-Acero, C. & Caraballo, P. (2012). Análisis de las relaciones tróficas en un lago de inundación
  de la Amazonia colombiana. *Revista Colombiana de Ciencia Animal (RECIA)* 4(1):102–120. DOI
  10.24188/recia.v4.n1.2012.298. CC BY-SA 4.0.
- **Data access:** **INACCESSIBLE (local-retry)**. The article is open access, but its host is blocked here and serves
  a bot challenge. The matrix size and format are still unknown.
- **Raw size:** unknown (not extracted in either sweep). The previous file describes seasonal networks: basal producers,
  first- and second-order consumers, and piscivores.
- **Aggregation plan:** deferred. Pick one season (high or low water), never merge them, and aggregate to 15–25 nodes
  only from the opened matrix.
- **Data type:** qualitative/mixed (stomach content + local knowledge) · **Provenance:** empirical + fisher knowledge
- **Hard gates:** citable: pass · **data obtainable: fail here (local-retry)** · aggregation and vertical structure:
  unknown
- **Scores:** data 1 · story 3 · geography 3 · cost 2 · recognition 3 = **12**
- **Tier:** **appendix (access)**
- **Notes:**
  - **Tier change:** the previous appendix (saturation) is now **appendix (access)**. Saturation has lapsed, but the
    data gate still fails.
  - If a local agent opens the PDF and finds a transcribable network table (not just a figure), re-score data to 2–3.
    That would make it a likely Tier 1/2, as a várzea counterpart to the built Tapajós web.
  - If the network exists only as a drawn figure, it stays appendix (no reconstruction from figures).

## Local retry
- Article PDF (open, CC BY-SA): https://revistas.unisucre.edu.co/index.php/recia/article/viewFile/298/340
- Landing page: https://revistas.unisucre.edu.co/index.php/recia/article/view/298
- Thesis (secondary, high/low-water networks): https://www.aacademica.org/efprietop/13.pdf?view
- Record whether the trophic relations are in a **table** (transcribable) or a **figure** only. Record the node and link
  counts per season, file size and sha256.
