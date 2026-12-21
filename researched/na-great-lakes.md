# Laurentian Great Lakes — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `na-great-lakes` (P2; B4 lead: Duffin Creek & Lake Ontario networks, Mangal datasets 158/163, earlier rejected by scope in the Canada sweep)
**Verdict:**
- **Tier 1:** `lake-ontario-offshore-web` (Mangal; pre- vs post-dreissenid periods).
- **Tier 2:** `duffin-creek-seasonal-webs`.
- Appendix: two open Ecopath sources (Lake Erie, Lake Superior) on blocked hosts, marked local-retry. One rejected.

**Scope:** the Lake Erie, Ontario, Michigan, Superior and Huron Ecopath models, Bay of Quinte and Duffin Creek.
Search box: lat 41 to 49.1, lon −92.5 to −75.5.

## Sweep log
- **Web of Life** → 0.
- **Mangal** (box):
  - **1594/1595** Stewart & Sprules 2011, Lake Ontario offshore (1987–91, 2001–05);
  - **1581–1588** Tavares-Cromar & Williams 1996, Duffin Creek (general plus 7 seasonal webs).
  - Inland Michigan/Wisconsin/Pennsylvania webs (Tuesday Lake 2463/2464, Schneider 1997 Vilas County ponds,
    Wilbur 1972 E.S. George Reserve ponds, Cummins et al. 1966 Linesville Creek) are not Great Lakes systems. They are
    forwarded to `us-appalachia-midwest-forest` / `us-northeast-inland` / `us-mississippi-basin`.
- **GATEWAy:** Tuesday Lake 1984/1986 (forwarded as above).
- **EcoBase** (box): **200** Lake Ontario (Halfon & Schito 1993; 14 groups; withheld; ICLARM CP 26:29). The other hits
  were keyword false positives ("ontario", "superior", "michigan" matching other models).
- **Web search** (verbatim):
  `Ecopath model "Lake Huron" OR "Lake Michigan" OR "Lake Erie" OR "Lake Superior" OR "Bay of Quinte" OR "Saginaw Bay" functional groups diet matrix supplementary open access`
  → results:
  - **Lake Erie central basin EwE** (Zhang et al. 2023; supplement with diet tables on graham.umich.edu; 33 groups);
  - **Lake Superior Ecopath 2001–2016** USGS data release (CC0; Appendices A1–A4) with a 2021 *J. Great Lakes Res.* paper;
  - the Ives et al. 2018 Great Lakes food-web synthesis (GLFC; not a matrix);
  - nothing for Huron, Michigan, Quinte or Saginaw.
- **Access:** graham.umich.edu and catalog.data.gov are blocked by the session host allowlist. Mangal works.

## Candidates

### lake-ontario-offshore-web — Tier 1 (score 13)
- **Source:** Stewart T.J., Sprules W.G. 2011. Carbon-based balanced trophic structure and flows in the offshore Lake
  Ontario food web before (1987–1991) and after (2001–2005) invasion-induced ecosystem change. *Ecological Modelling*
  222(3):692–708. DOI 10.1016/j.ecolmodel.2010.10.024. The full title is to be confirmed. Mangal **1594** (1987–91)
  and **1595** (2001–05), dataset 163.
- **Read:**
  - 1594 has **27 nodes and 116 links** (99 predation, 9 herbivory, 8 detritivory).
  - 1595 has **27 nodes and 114 links**.
  - Links are binary. Method: "field and laboratory observation, literature".
- **Nodes:**
  - stocked salmonids: Chinook, coho, rainbow trout, lake trout, brown trout;
  - forage fish: alewife (early-YOY / late-YOY+), rainbow smelt (YOY / 1+), sculpin (juvenile / adult);
  - invertebrates: *Mysis*, *Diporeia*, **dreissenid mussels**, veligers, other benthos, cladocerans (small / large), copepods, rotifers, ciliates, nanoflagellates, heterotrophic bacteria;
  - basal: phytoplankton, DOC, POC, sediment.
- **Story:** zebra and quagga mussels re-engineer a Great Lake. Offshore carbon is shunted to the bottom, *Diporeia*
  collapses, and a food web propped up by stocked Pacific salmon eating invasive alewife is put at risk. The two periods
  give a ready-made before/after.
- **Scores:** data 3 · story 3 · geography 2 (large freshwater lake; North America inland under-represented) · cost 3 · recognition 2 = **13**.
- Note: DOC, POC, sediment and bacteria nodes make it a carbon-flow web. A builder may merge DOC, POC and sediment
  into "detritus", which is lossy (different consumer sets), so it needs a pooling note.

### duffin-creek-seasonal-webs — Tier 2 (score 10)
- **Source:** Tavares-Cromar A.F., Williams D.D. 1996. The importance of temporal resolution in food web analysis:
  evidence from a detritus-based stream. *Ecological Monographs* 66(1):91–113. DOI 10.2307/2963482. Mangal **1581**
  (general) and **1582–1588** (seasonal: Oct 1985 – Oct 1986), dataset 158.
- **Read:**
  - 1581 has **45 nodes and 192 links** (84 detritivory, 92 herbivory, 16 predation).
  - 1582 has **39 nodes and 146 links**.
  - The method is gut content.
- **Nodes:** riffle macroinvertebrates (stoneflies *Agnetina*, *Paragnetina*; caddis *Hydropsyche*, *Dolophilodes*,
  *Glossosoma*; mayflies; chironomids; elmid beetles). Size classes are separate nodes. Basal: diatoms, other algae,
  detritus, vascular plant material, fungal hyphae.
- **Aggregation:** size-class nodes merge to species. This is lossy where the size classes eat different prey, so it
  needs a pooling note.
- **Story:** the classic demonstration that food webs change season by season. It is invertebrate-only, with no fish.
- **Scores:** data 3 · story 2 · geography 2 · cost 2 · recognition 1 = **10**.

## Appendix
- **lake-erie-central-basin-ewe** (access; host blocked; local-retry): Zhang H. et al. 2023 (nutrients and hypoxia
  EwE). Its supplement (graham.umich.edu/media/files/erie-models/Zhang-et-al-Supplemental-2023.pdf) reportedly gives
  biomass, P/B, Q/B and **diet compositions** for **33 groups**: 2 algal, 1 bacterial, 1 protozoan, 5 zooplankton,
  6 benthic, 18 fish. Journal and DOI are to be confirmed.
  - Provisional score: data 2 · story 3 (Lake Erie hypoxia/HABs) · geography 2 · cost 2 · recognition 2 = **11**.
    It is likely Tier 2 once retrieved.
- **lake-superior-ecopath-2001-2016** (access; host blocked; local-retry): a USGS data release, "Compilation of data
  for parameterization of an Ecopath model of Lake Superior at the beginning of the 21st century (2001–2016)", CC0,
  Appendices A1–A4 (likely including diet). The companion paper is *J. Great Lakes Res.* 2021. Group count is unknown.
  - Provisional score: data 2 · story 2 · geography 2 · cost 2 · recognition 2 = **10**.

## Rejected
- **lake-ontario-ecopath-halfon** (ledgered): Halfon E., Schito N. 1993. Lake Ontario food web, an energetic mass
  balance. ICLARM CP 26:29–39. EcoBase 200, **14 groups**, below the floor. It is superseded by Stewart & Sprules anyway.

## Forwarded
- Tuesday Lake (Mangal 2463/2464; GATEWAy 50–51 nodes), Vilas County temporary ponds (Mangal 1498), E.S. George
  Reserve amphibian ponds (Mangal 1523), Linesville Creek (Mangal 1532) → the US inland rows.
