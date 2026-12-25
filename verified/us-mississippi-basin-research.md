# Mississippi, Ohio & Missouri basins (US Midwest inland) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `us-mississippi-basin` (P2)

**Verdict:** two **Tier 1** and five **Tier 2** candidates, four appendix leads, and two rejected.
- **Tier 1:** `upper-mississippi-dam19-web` (13) and `tuesday-lake-webs` (12).
- **Tier 2:**
  - `kentucky-springbrook-web`;
  - `es-george-amphibian-pond-web`;
  - `lake-texoma-cove-web`;
  - `vilas-temporary-pond-webs`;
  - `linesville-creek-web`.

All candidate data are Mangal networks; node and link counts were read through the API this session.

**Scope:**
- the Upper Mississippi pools and the Ohio, Missouri and Illinois rivers;
- plus the basin's lakes, ponds and streams, and the leads forwarded from `na-great-lakes`.

**Search box:** lat 29 to 49, lon −105 to −80.

## Sweep log
- **Mangal** (box):
  - 1458 Carlson 1968;
  - 2463/2464 Cohen et al. 2003 (Tuesday Lake);
  - 1481 Minshall 1967;
  - 1523 Wilbur 1972;
  - 1518 Patten et al. 1975;
  - 1498 Schneider 1997;
  - 1532 Cummins et al. 1966;
  - 1506 Twomey 1945;
  - 1482 Mohr 1943;
  - 1591/1592 Mayse & Price 1978;
  - 1505 Tilly 1968;
  - 19 Roberson 1929 (pollination).
- **GATEWAy:** Tuesday Lake 1984 (50 nodes) and 1986 (51 nodes).
- **Web of Life:** nothing inland.
- **EcoBase:** nothing inland. Mississippi River Delta 779 is coastal, so forwarded.
- **Web search** (verbatim):
  `Ecopath model "Upper Mississippi River" OR "Illinois River" OR "Ohio River" OR "Missouri River" OR "Lake Erie" bighead silver carp food web diet matrix`
  - It returned Kramer et al. 2019 (*Food Webs* 21:e00120), the Asian-carp EwE for four Middle and Upper Mississippi locations.
  - It also returned Zhang et al. 2016 (Lake Erie, which belongs to `na-great-lakes`) and NOAA Great Lakes carp-risk pages.
  - No Missouri River model was found.
- **Citations:** checked on Crossref this session: Carlson, Minshall and Cohen et al. The others come from Mangal reference records.

## Tier 1

### upper-mississippi-dam19-web — Tier 1 (score 13)
- **Source:** Carlson C.A. 1968. Summer bottom fauna of the Mississippi River, above Dam 19, Keokuk, Iowa.
  *Ecology* 49:162–169. DOI 10.2307/1933577. Mangal **1458**.
- **Read:** **21 nodes and 62 links** (49 predation, 7 herbivory, 6 detritivory).
- **Nodes:**
  - burrowing mayflies, Chironomidae, Oligochaeta, *Sialis*, *Gomphus*, *Oecetis*;
  - fingernail clams (Pelecypoda), gastropods, leeches, macrocrustacea, zooplankton, phytoplankton, detritus;
  - benthos-eating fish, piscivorous fish, mammals, and Lesser Scaup.
- **Story:** the big-river benthic web of Pool 19. Diving ducks (scaup) depend on burrowing mayflies and fingernail clams in the river bottom.
- **Scores:** data 3 · story 2 · geography 2 · cost 3 (21 nodes, no aggregation) · recognition 3 = **13**.

### tuesday-lake-webs — Tier 1 (score 12)
- **Source:** Cohen J.E., Jonsson T., Carpenter S.R. 2003. Ecological community description using the food web,
  species abundance, and body size. *PNAS* 100:1781–1786. DOI 10.1073/pnas.232715699.
- **Data:** Mangal **2463** (1984: **50 nodes, 269 links**) and **2464** (1986), plus GATEWAy copies (50 and 51 nodes).
- **Location:** Tuesday Lake, Michigan (UNDERC). Forwarded here from `na-great-lakes`.
- **Story:** a whole-lake manipulation between the two years (the fish community was changed in 1985; details to confirm at verification).
  A before/after pair of webs with body-size data.
- **Scores:** data 3 · story 3 · geography 2 · cost 2 (50 → ~22) · recognition 2 = **12**.

## Tier 2
- **kentucky-springbrook-web (11):** Minshall G.W. 1967. Role of allochthonous detritus in the trophic structure of a woodland
  springbrook community. *Ecology* 48:139–149. DOI 10.2307/1933425. Morgan's Creek, Kentucky. Mangal 1481: **24 nodes and 94 links**.
  - Story: a leaf-litter-fuelled web.
  - Scores: data 3 · story 2 · geo 2 · cost 3 · rec 1.
- **es-george-amphibian-pond-web (11):** Wilbur H.M. 1972. *Ecology* 53:3–21. DOI 10.2307/1935707; the title is to be confirmed.
  E.S. George Reserve, Michigan, woodland ponds. Mangal 1523: **24 nodes and 113 links**.
  - Links: 85 predation, 8 detritivory, 7 herbivory, 7 unspecified and 6 competition. The 6 competition links are dropped; the unspecified ones are to be reviewed.
  - Story: *Ambystoma* salamander larvae as pond predators.
  - Scores: data 3 · story 2 · geo 2 · cost 3 · rec 1.
- **lake-texoma-cove-web (10):** Patten B.C. et al. 1975, Lake Texoma (Oklahoma/Texas, Red River). Mangal 1518: **20 nodes and 80 links**.
  - The Mangal reference record points to Patten's *Systems Analysis and Simulation in Ecology* Vol. 3. The exact chapter is to be confirmed.
  - Scores: data 3 · story 1 · geo 2 · cost 3 · rec 1.
- **vilas-temporary-pond-webs (10):** Schneider D.W. 1997. *Oecologia* 110:567–575. DOI 10.1007/s004420050197; the title is to be confirmed.
  Vilas County, Wisconsin. Mangal 1498: **79 nodes and 1010 links**.
  - Story: temporary-pond permanence gradient.
  - Scores: data 3 · story 2 · geo 2 · cost 2 · rec 1.
- **linesville-creek-web (9):** Cummins K.W., Coffman W.P. et al. 1966. *Verh. Internat. Verein. Limnol.* 16:627–638.
  DOI 10.1080/03680770.1965.11895740. Pennsylvania, Ohio basin. Mangal 1532: **35 nodes and 53 links**.
  - Scores: data 3 · story 1 · geo 2 · cost 2 · rec 1.

## Appendix
- **mississippi-asian-carp-ewe** (local-retry; Elsevier; pubs.usgs.gov is blocked by the allowlist): Kramer N.W. et al. 2019, a food web modeling assessment of Asian carp
  impacts in the Middle and Upper Mississippi River. *Food Webs* 21:e00120. DOI 10.1016/j.fooweb.2019.e00120; the author initials are to be confirmed.
  - It is a four-location EwE. The group count and diet table were not seen.
  - Provisional score: data 1 · story 3 · geo 2 · cost 2 · rec 2 = **10**.
- **urbana-dung-insect-web:** Mohr 1943, Urbana, Illinois. Mangal 1482: 16 nodes and 31 links. An alternate of `ithaca-dung-insect-web`.
- **champaign-soybean-webs:** Mayse & Price 1978. Mangal 1591/1592: 7 and 15 nodes. Too small or borderline, and the story is weak.
- **trelease-woods-bird-web:** Twomey 1945, Illinois elm–maple forest. Mangal 1506: 34 nodes and 79 links. Forwarded to `us-appalachia-midwest-forest`.

## Local retry
- `https://pubs.usgs.gov/publication/70223459`: look for a USGS data release (ScienceBase) of the Kramer et al. 2019 EwE models.

## Rejected
- conesville-cold-spring-web (Tilly 1968): 11 nodes, below 15.
- carlinville-pollination (Roberson 1929): mutualism only.

## Forwarded
- EcoBase 779, the Mississippi River Delta → `us-gulf-florida`.
