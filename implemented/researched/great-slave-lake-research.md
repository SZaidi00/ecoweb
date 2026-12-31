**Revisit of:** implemented/researched/canada-boreal-shield-research.md (Part B, saturation gate lapsed 2026-12-20)

# Great Slave Lake, Northwest Territories, Canada — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`great-slave-lake`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (freshwater saturation)` in `implemented/researched/canada-boreal-shield-research.md`: "19 Ecopath groups
  | ASSUMED strong; open report Table 3 diet matrix | 3, 3, 1, 3, 2 | 12". The Methods resolved 19 (not 23) groups.
- **Stage 2** (`implemented/verified/canada-boreal-shield.md`) confirmed it record-only: Janjua & Tallman 2015, *Can. Tech. Rep.
  Fish. Aquat. Sci.* **3138** (Fs97-6/3138E-PDF), with the report number corrected. "Freshwater-saturation gate stands;
  not opened further."

**Duplicate check:** no Great Slave Lake web in `data/webs/` (`grep -il "great slave"` → 0). Not built.

## Sweep log
- `GET https://publications.gc.ca/site/eng/search/search.html?ast=Fs97-6%2F3138E-PDF` → record 9.802679: "A mass-balanced
  ecopath model of Great Slave Lake to support an ecosystem approach to fisheries management: preliminary results / by
  M.Y. Janjua and R.F. Tallman", c2015.
- `GET https://publications.gc.ca/collections/collection_2015/mpo-dfo/Fs97-6-3138-eng.pdf`:
  - First request → Government of Canada "Information Archived on the Web" interstitial (HTML, 18,500 B) with a
    "Continue to publication" link to the same URL.
  - Second request, carrying the site's session cookie → **PDF, 1,161,111 B, 40 pp., sha256
    `c48139703c5f22d29e7bde4867bdd9362e033ed033d24ce6512c972e2025bd01`**. Open government publication; no login.
- Text extracted with `pdftotext -layout` (born-digital, no OCR needed).
  - **Table 2** (p. 24): balanced parameters (TL, B, P/B, Q/B, EE, P/Q, harvest) for 19 groups.
  - **Table 3** (p. 25): "Balanced diet matrix for the Great Slave Lake ecosystem Ecopath model showing proportions of
    each prey in the diet of predators". 17 predator columns × 19 prey rows + Import. **The Sum row is 1.00 for all 17
    columns.**
  - Also present: Tables 4–8 (trophic transfer, TE, network indices, flux totals, PPR).

## Candidate

### Great Slave Lake ecosystem (whole-lake Ecopath), NWT, Canada — `great-slave-lake`
- **Biome / Region:** freshwater (large sub-Arctic boreal lake; deepest in North America) · North America (Canadian
  Shield) · **Lat/Lng (approx):** 61.6, −114.0
- **Source:** Janjua, M.Y. & Tallman, R.F. (2015). A mass-balanced Ecopath model of Great Slave Lake to support an
  ecosystem approach to fisheries management: preliminary results. *Canadian Technical Report of Fisheries and Aquatic
  Sciences* 3138. Fisheries and Oceans Canada. Fs97-6/3138E-PDF.
- **Data access:** ASSUMED — weighted diet matrix printed as extractable text in the open report (file and checksum
  above). Columns sum to 1.00.
- **Raw size:** 19 groups. 17 consumers: lake trout, northern pike, inconnu, walleye, burbot, ciscoes, sculpins, lake
  whitefish, Arctic grayling, round whitefish, suckers, chub, other fish, mysids, zooplankton, amphipods, other benthos.
  Plus primary production and detritus. ~75 non-zero diet cells, plus an Import row.
- **Aggregation plan:** → 19 nodes, **usable raw** (1:1). Stage 2 decides how to treat Import, which matters for Arctic
  grayling (0.37 import) and chub (0.20). Cannibalism cells (pike, walleye) are self-loops to omit.
- **Data type:** weighted · **Provenance:** empirical (agency Ecopath model; report is labelled "preliminary results")
- **Scores:** data 3 · story 2 · geography 2 · cost 3 · recognition 2 = **12**
- **Tier:** **1**
- **Notes:**
  - **Story:**
    - Four apex piscivores (lake trout, inconnu, pike, walleye) plus burbot all lean on ciscoes, whitefish and "other
      fish".
    - The benthic amphipod and "other benthos" pathway feeds whitefish, sculpins and suckers.
    - Removing amphipods or ciscoes should ripple to the top, and the subsistence/commercial fishery gives a human angle.
    - But no single flagship cascade → 2 (was 3).
  - **Geography 2 (was 1):** this would be the first sub-Arctic or boreal lake. The existing North American lakes
    (Little Rock, Tuesday) are north-temperate, and this would be the first freshwater pin north of 60°.
  - **Recognition 2:** Great Slave Lake is one of the world's ten largest lakes.
  - **Caveat for Stage 2:** the report title says "preliminary results". Check for a later peer-reviewed version of
    the same model.
  - **Tier change:** appendix → **Tier 1** (12). Saturation has lapsed and the matrix is now opened and checked.
