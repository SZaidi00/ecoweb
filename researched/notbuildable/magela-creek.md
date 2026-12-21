**Revisit of:** implemented/researched/australia-oceania-research.md (Part B, saturation gate lapsed 2026-12-20)

# Magela Creek / Alligator Rivers, Northern Territory — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`magela-creek`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (biome-saturation gate)` in `implemented/researched/australia-oceania-research.md`.
  Source: Douglas, Bunn & Davies 2005 *Marine and Freshwater Research* 56:329–342, "open PDF at Griffith research
  repository", which "Synthesises Magela Creek and other wet-dry tropical food webs … the 2005 paper is a synthesis — a
  usable web would be a labelled composite. The flood-pulse story (one tonne of wet-weight fish production per day in
  Magela Creek at peak) is strong if ever built." No scores.
- **Stage 2** (`implemented/verified/australia-oceania.md`) confirmed it record-only: MFR 56(3):329–342 exact;
  "synthesis paper, not a resolved single web".

  No matrix was opened.

**Duplicate check:** no web in `data/webs/` cites Magela (`grep -il magela data/webs/*/*.json` → 0). Not built.

## Sweep log
- Web search: "Douglas Bunn Davies 2005 "River and wetland food webs in Australia's wet-dry tropics" Griffith research
  repository pdf". Its top Griffith hit (bitstream `0ee5deb7…`, 613,345 B, sha256 `3f271b24…`) was downloaded and turned
  out to be **a different paper**: Warfe et al. 2013 *PLoS ONE* 8:e66240 (food-chain length in seasonally connected
  rivers).
- Griffith DSpace API `GET /server/api/discover/search/objects?query="River and wetland food webs"&dsoType=ITEM` → item
  `f92f21f7-b448-5110-8020-253f26abce84`, handle 10072/4430, DOI 10.1071/MF04084. Rights: "author-manuscript version …
  Reproduced in accordance with the copyright policy of the publisher".
- That item's ORIGINAL bundle has bitstream `29443.pdf`. It was downloaded as `douglas2005.pdf` (184,576 B, sha256
  `9b2a9ac4b31a50841f5a8ce129dfe8409d777e2fc0c4afe60ecd28088dfd8f89`, 42 pp.) and the text extracted with `pypdf`.
- **Content:**
  - Review text, with **only two tables**: Table 1 (stable carbon isotope values of aquatic invertebrates and fish from
    Australasian tropical systems) and Table 2 (stable nitrogen isotope values).
  - Figure captions concern isotope bi-plots and the Magela floodplain.
  - **No node list, no link list, no diet matrix.**
  - The one-tonne-per-day fish-production figure (rainbowfish *Melanotaenia nigrans*, Magela Creek) is confirmed in the
    text (lines ~273–275).
- The same repository search listed related programme papers, none of which was opened here because they are new leads,
  not this candidate. Notable: Jardine et al. 2012 *J. Anim. Ecol.* "Consumer-resource coupling in wet-dry tropical
  rivers"; Pettit/Warfe et al. 2010 MFR "Dynamic stability in dry season food webs within tropical floodplain rivers";
  "New insights into the food web of an Australian tropical river…" 2020 *Sci. Rep.* (10.1038/s41598-020-71331-0).

## Candidate

### Magela Creek wet-dry tropics river–floodplain web, Kakadu, Northern Territory — `magela-creek`
- **Biome / Region:** freshwater (seasonal tropical river and floodplain billabongs) · Australia & Oceania · **Lat/Lng (approx):** −12.6, 132.9
- **Source:** Douglas, M.M., Bunn, S.E. & Davies, P.M. (2005). River and wetland food webs in Australia's wet–dry
  tropics: general principles and implications for management. *Marine and Freshwater Research* 56(3): 329–342.
  DOI 10.1071/MF04084. Open author manuscript: Griffith hdl 10072/4430.
- **Data access:** the paper was obtained, but **no node or edge data exist in it**. It is a review that reports isotope
  values, not a food-web matrix. The "node/edge data obtainable" gate fails at source, not because of a wall.
- **Raw size:** n/a (no web in source).
- **Aggregation plan:** n/a. A Magela web would have to be a `composite` built from the underlying fish-diet studies the
  review cites (e.g. Alligator Rivers Region / Supervising Scientist fish ecology reports). That is a new Stage 1 lead,
  not a revisit.
- **Data type:** n/a · **Provenance:** would be composite
- **Scores:** not scored (hard-gate fail: no node/edge data in source)
- **Tier:** **rejected**, as this source. The previous appendix tier rested only on saturation; opening the paper shows
  it cannot supply a web.
- **Notes:**
  - The flood-pulse and rainbowfish story is confirmed and remains attractive.
  - **Re-enter via a fresh sweep:** the 2020 *Scientific Reports* "New insights into the food web of an Australian
    tropical river" paper (open, Nature host) and Jardine et al. 2012 are the obvious starting points for a buildable
    northern-Australia river web. They should be logged as Part B4 / Part C leads rather than under this id.
