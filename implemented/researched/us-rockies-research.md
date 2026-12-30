# Rocky Mountains outside the Yellowstone composite — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `us-rockies` (P2)
**Verdict:**
- **Tier 1:** `yellowstone-thermal-spring-web` (12).
- **Tier 2:** `deep-creek-desert-stream-web` and `cement-creek-trout-stream-web`.
- **Appendix:** the Flathead Lake *Mysis* lead (local-retry).

No matrix was found for Yellowstone Lake, Glacier NP or Niwot Ridge.

**Scope:** Yellowstone Lake (lake trout), Glacier NP, Colorado alpine tundra (Niwot Ridge) and Flathead Lake. Search box: lat 35 to 49.5, lon −117 to −102.

`yellowstone-composite` is in A1, so it is not repeated.

## Sweep log
- **Mangal (box):**
  - 1459, Collins et al. 1976, a Yellowstone alkaline thermal spring;
  - 1443, Allan 1982, Cement Creek, Colorado;
  - 1517, Koslucher & Minshall 1973, Deep Creek, Idaho–Utah;
  - 5116 onwards, RMBL pollination 2013–14 (mutualism only; rejected, not ledgered).
- **Web of Life, GATEWAy, EcoBase:** nothing in the box. Prince William Sound, EcoBase 279, is outside it.
- **Web search** (verbatim):
  `"Yellowstone Lake" OR "Flathead Lake" OR "Niwot Ridge" OR "Lake Tahoe" lake trout Mysis food web model Ecopath diet matrix trophic network`
  - It returned USGS Flathead Lake *Mysis*/lake-trout/kokanee pages, "Pelagic food web interactions in a large invaded ecosystem…" (a bioenergetics framing; no matrix seen).
  - It also returned Lake Superior Ecopath items, which are handled in `na-great-lakes`.
  - Nothing for Yellowstone Lake, Niwot Ridge or Tahoe.
  - Lake Tahoe belongs to `us-california-inland`.

## Tier 1

### yellowstone-thermal-spring-web — Tier 1 (score 12)
- **Source:** Collins N.C., Mitchell R., Wiegert R.G. 1976. Functional analysis of a thermal spring ecosystem, with an
  evaluation of the role of consumers. *Ecology* 57(6):1221–1232. DOI 10.2307/1935046. Mangal **1459**.
  The title is completed from the Mangal record; confirm it at verification.
- **Read:** **15 nodes and 43 links** (33 predation, 9 herbivory, 1 parasitism).
  - Basal: blue-green algal–bacterial mat.
  - *Paracoenia turbida* (ephydrid fly) as four life-stage nodes: eggs, larvae, pupae and adults. Also *Lamproscatella*, chironomids, amphipods and tipulids.
  - Predatory mites (*Partnuniella thermalis*, *Thermacarus nevadensis*), *Tachytrechus* (dolichopodid fly), arachnids and birds.
- **Story:** a whole food web built on a hot-spring microbial mat in Yellowstone, where grazing flies and their mite predators control the mat.
- **Caveat:** it sits at the 15-node floor, and four nodes are life stages of one fly. Keep the stages, which is allowed: they have distinct predators.
- **Scores:** data 3 · story 2 · geography 2 · cost 2 · recognition 3 = **12**.

## Tier 2
- **deep-creek-desert-stream-web (9):**
  - **Source:** Koslucher D.G., Minshall G.W. 1973. Food habits of some benthic invertebrates in a northern cool-desert
    stream (Deep Creek, Curlew Valley, Idaho–Utah). *Trans. Am. Microsc. Soc.* 92(3):441 onwards. DOI 10.2307/3225248. Mangal 1517.
  - **Read:** **32 nodes and 140 links** (105 herbivory, 15 detritivory, 20 predation).
  - **Scores:** data 3 · story 1 · geo 2 · cost 2 · rec 1.
- **cement-creek-trout-stream-web (9):**
  - **Source:** Allan J.D. 1982. The effects of reduction in trout density on the invertebrate community of a mountain stream.
    *Ecology* 63(5):1444–1455. DOI 10.2307/1938871. Mangal 1443.
  - **Read:** **19 nodes and 22 links**, all predation. It has brook trout, stoneflies, *Rhyacophila*, mayflies and terrestrial inputs, but **no basal producer or detritus node**. Curation would need to add basal resources from the paper.
  - **Story:** trout removal had surprisingly little effect on the invertebrates.
  - **Scores:** data 2 · story 2 · geo 2 · cost 2 · rec 1.

## Appendix
- **flathead-lake-mysis-web** (local-retry; pubs.usgs.gov is blocked by the allowlist): the USGS Flathead Lake pelagic food web
  studies (*Mysis* invasion, lake trout, kokanee collapse). No diet matrix was seen, and it may be bioenergetics only.
  - Provisional score: data 1 · story 3 · geo 2 · cost 2 · rec 2 = **10**.

## Local retry
- `https://www.usgs.gov/publications/pelagic-food-web-interactions-a-large-invaded-ecosystem-implications-reintroducing-a` and the
  corresponding pubs.usgs.gov record: check for a consumption or diet matrix.

## Not found
- Yellowstone Lake lake-trout EwE, Glacier NP, Niwot Ridge alpine tundra: no web matrix in any database or the search.
