**Revisit of:** implemented/researched/europe-research.md (Part B, saturation gate lapsed 2026-12-20)

# Skipwith Pond, England — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`skipwith-pond`), REGION-CANDIDATES.md Part B1.

**Previous record:** Tier `appendix (hard-gate fail: biome saturation)` in `implemented/researched/europe-research.md`.
Its note said it "Would score ~11 (nearly raw usable, charming ephemeral-pond story)" and recorded ~25 taxa as published,
35 trophic species in later re-analyses. Stage 2 (`implemented/verified/europe.md`) confirmed it record-only: Warren
1989 *Oikos* 55:299–311 exact, DOI 10.2307/3565588, and the cheddar R package ships `SkipwithPond` ("access better than
recorded"). No matrix was opened.

**Duplicate check:** no web in `data/webs/` cites Skipwith or Warren 1989 (`grep -ril skipwith data/webs` → 0). Not built.

## Sweep log
- The cheddar package source (CRAN GitHub mirror `cran/cheddar`, version 0.1-640, commit
  `33d29fafdc4317a58e7eec660283d30fafbc4b90`) was shallow-cloned anonymously. An earlier attempt at
  `raw.githubusercontent.com/cran/cheddar/master/inst/extdata/SkipwithPond/*.csv` returned 404, because the data
  ships as `.RData`, not CSV.
- `data/SkipwithPond.RData` (2,219 B, sha256 `25ed3bb7068799af7c7b94058229581bc337ef9d1cf3b8ae3a6ab223c4f4456e`) was
  parsed with the Python `rdata` 1.1.0 reader. It contains a cheddar `Community` with:
  - properties: title "Skipwith Pond", lat 53.667, long 0.983, habitat Freshwater;
  - `nodes`: 37 × 10, with taxonomy by G. Woodward;
  - `trophic.links`: 381 × 4 (resource, consumer, link.evidence, link.life.stage).
- `man/SkipwithPond.Rd`: source Warren 1989.
- Not queried: Web of Life and Mangal copies (cheddar is the canonical machine-readable copy).

## Candidate

### Skipwith Pond invertebrate web, North Yorkshire, England — `skipwith-pond`
- **Biome / Region:** freshwater (small acidic pond on Skipwith Common) · Europe · **Lat/Lng (approx):** 53.83, −0.98
  - **Pin needs Stage 2:** cheddar's `long` is +0.983. Skipwith Common lies west of Greenwich, so this is probably a
    sign slip. The latitude also differs from the ~53.83 of the common.
- **Source:** Warren, P.H. (1989). Spatial and temporal variation in the structure of a freshwater food web.
  *Oikos* 55: 299–311. DOI 10.2307/3565588. Machine-readable copy: cheddar R package dataset `SkipwithPond`.
- **Data access:** ASSUMED — node and link tables obtained and parsed (file and checksum above). They look complete:
  every one of the 34 consumers has prey.
- **Raw size:** 37 nodes / 381 links. The nodes are 1 basal (Detritus) plus 36 invertebrate taxa: 4 Odonata, 9
  Corixidae (incl. nymphs), 6 Dytiscidae, 6 Chironomidae, plus flatworm, oligochaetes, mites, water spider, cladocerans,
  copepod, *Notonecta*, *Sialis* and 2 caddis. The links include 11 cannibalistic loops; 195 are `Known` and 186
  `Inferred`. 129 links apply to the resource as larva.
- **Aggregation plan:** → ~22 nodes. Keep the large predators as species: *Aeshna*, *Dytiscus*, *Notonecta*,
  *Sialis*, *Argyroneta*. Pool small dragonflies/damselflies (3 spp.), corixids (9), smaller dytiscid adults (4) and
  dytiscid larvae, predatory *Procladius*, non-predatory chironomids (5), oligochaetes (2), microcrustaceans (3), and
  caddis (2). Keep detritus and *Polycelis* and the mites.
- **Data type:** qualitative · **Provenance:** empirical (single study; ~49% of links flagged `Inferred` in cheddar)
- **Scores:** data 2 · story 1 · geography 2 · cost 2 · recognition 1 = **8**
- **Hard gates:** all pass (saturation excluded), with a caveat on trophic structure. The source has **no primary producers**: detritus is the
  only basal node, and algae and macrophytes were not resolved. A vertical layout is still possible, with detritus at
  the bottom. However, about half the links are inferred, and every invertebrate predator is a broad generalist
  (*Aeshna* 32 prey; *Dytiscus* 29; 3 dytiscids 28 each). As a result, removals other than detritus
  are likely to cause little collapse. That is a story weakness, not a gate failure, so the candidate is scored.
- **Tier:** **2 (story-risk)**. The rubric total of 8 is Tier 2, and no hard gate fails, so it goes to the backlog.
  The flagged risk: the web is a one-resource detrital web of near-identical generalist predators. In the cascade
  simulator, removing detritus empties the pond and removing anything else may do little. Stage 2 or Stage 3 should
  run a removal test on the pooled plan before committing build effort (ECOSYSTEMS.md §1 constraint 7).
- **Notes:**
  - **Geography 2:** this would be the first European freshwater web. However, it is north-temperate aquatic, and
    Europe already carries many pins.
  - **Tier change:** appendix → Tier 2 (story-risk). The only recorded reason (saturation) has lapsed, and the matrix
    is now located. The score is 8, not Stage 1's earlier "~11" guess, because the opened data shows a detritus-only base
    and ~49% inferred links.
  - **Upgrade if:** a producer-resolved Skipwith web is found (e.g. Warren's later seasonal webs), or the product adds
    a "detrital web" story mode.
