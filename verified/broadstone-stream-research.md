**Revisit of:** implemented/researched/europe-research.md (Part B, saturation gate lapsed 2026-12-20)

# Broadstone Stream, Ashdown Forest, England — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`broadstone-stream`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (hard-gate fail: biome saturation)` in `implemented/researched/europe-research.md`.
  It "would score ~12 on merit — the documented invasion of the dragonfly *Cordulegaster boltonii* into a
  25-year-studied invertebrate web is one of the best removal-cascade stories in Europe". Sources named:
  - Hildrew, Townsend & Hasham 1985;
  - Woodward & Hildrew 2001;
  - six seasonal webs said to be in the R `dynsbm` package.
- **Stage 2** (`implemented/verified/europe.md`) confirmed it record-only:
  - Woodward & Hildrew 2001 *J. Anim. Ecol.* 70(2):273–288 exact;
  - Hildrew et al. 1985 *Ecol. Entomol.* 10:403–413 exact;
  - the dynsbm claim was not checked.

  No matrix was opened.

**Duplicate check:** no web in `data/webs/` cites Broadstone (`grep -il broadstone data/webs/*/*.json` → 0). Not built.

## Sweep log
Three open machine-readable versions were found:

1. **cheddar `pHWebs` → `Broadstone`** (Layer, Riede, Hildrew & Woodward 2010). Source: CRAN GitHub mirror `cran/cheddar`
   0.1-640, commit `33d29faf…`, `data/pHWebs.RData` (13,953 B, sha256
   `cd1ed36a190c3477c57a1b82375b78d2d73f9c549bac49d6e62aaf6fe674164c`), parsed with Python `rdata` 1.1.0.
   - Properties: code BRO, pH 5.5, lat 51.08, long 0.053.
   - **25 nodes / 178 links** (6 cannibal loops), with body mass M and density N per node. Categories: 6 diatom
     producers, CPOM, FPOM, 16 invertebrates, 1 vertebrate (*Salmo trutta*).
   - **Vertically complete:** every primary consumer has links to diatoms and/or detritus.
2. **cheddar `BroadstoneStream`** (Woodward, Speirs & Hildrew 2005, *Adv. Ecol. Res.* 36:85–135): `data/BroadstoneStream.RData`
   (2,235 B, sha256 `f48ca0c7d75954f947ed8e815cddbcd63c0d58f386ca73c17b3cc79df19fe0f1`).
   - 37 nodes / 132 links, but **only the 9 predators have prey links**. The 28 primary consumers (incl. Algae, CPOM,
     FPOM) have none, so the web is predator-only and unusable as a vertical web without inventing basal links.
     Useful as a cross-check.
3. **Mangal dataset 98 `hildrew_et_al_1985`, network 1470** ("Food web structure of an iron-rich stream (Broadstone
   stream), England", date 1974-04-01). Queries: `GET https://mangal.io/api/v2/network?q=hildrew`, then node and
   interaction endpoints with `network_id=1470`.
   - 24 nodes / 91 links, incl. FPOM, CPOM and iron bacteria.
   - This is the **pre-invasion** web: no *Cordulegaster*, no trout.

- Mangal `q=woodward` and `q=broadstone` → 0 datasets.
- The dynsbm package was not checked. The cheddar copies supersede it.

## Candidate

### Broadstone Stream, Ashdown Forest, East Sussex, England — `broadstone-stream`
- **Biome / Region:** freshwater (acidic headwater stream, pH ~5.5) · Europe · **Lat/Lng (approx):** 51.08, 0.05
  (cheddar pHWebs properties)
- **Source:** Layer, K., Riede, J.O., Hildrew, A.G. & Woodward, G. (2010). Food web structure and stability in 20
  streams across a wide pH gradient. *Advances in Ecological Research* 42: 265–299. DOI 10.1016/B978-0-12-381363-3.00005-8.
  - Machine-readable copy: cheddar `pHWebs$Broadstone`.
  - Context and invasion history: Woodward & Hildrew 2001 *J. Anim. Ecol.* 70:273–288.
  - Pre-invasion comparison web: Hildrew et al. 1985 (Mangal 1470).
- **Data access:** ASSUMED — node and link tables obtained and parsed (files and checksums above). The web looks complete.
- **Raw size:** 25 nodes / 178 links (incl. 6 self-loops).
- **Aggregation plan:** → 20–25 nodes; usable raw at the 25-node ceiling. Option: pool the 6 diatom taxa (identical
  consumer sets in the source) into one "benthic diatoms" node and the 3 Simuliidae entries into "blackflies" →
  ~18 nodes. Both pools are lossless, because members share identical link sets.
- **Data type:** qualitative · **Provenance:** empirical (single study; Layer et al. built links from gut contents plus
  literature, which needs disclosure at Stage 2)
- **Scores:** data 2 · story 2 · geography 2 · cost 3 · recognition 1 = **10**
- **Tier:** 2
- **Notes:**
  - **Story:**
    - Brown trout and the golden-ringed dragonfly *Cordulegaster boltonii* sit at the top. *Cordulegaster* is the
      large invader that colonised this famously studied stream in the 1990s.
    - The removal toggle ("take the invader out") is a genuine documented natural experiment, with the 1974
      pre-invasion web available as a companion.
    - But the predators are broad generalists. Removing them releases prey rather than collapsing anything, so
      the cascade hook is milder than Stage 1's "~12" suggested.
  - **Geography 2:** this would be the first European stream web, but it is north-temperate aquatic.
  - **Cost 3:** the web is usable raw.
  - **Tier change:** appendix → Tier 2. The only recorded reason (saturation) has lapsed, and the matrix is now located.
  - **Stage 2:**
    - Layer et al. 2010 DOI and pages 265–299 already match Crossref; re-confirm the volume number (42).
    - Confirm that trout presence at Broadstone (N = 0.03 m⁻²) is from the source and not a cheddar artefact.
    - Check the link-evidence method.
