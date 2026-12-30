# US Northeast inland (New York & New England) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `us-northeast-inland` (P2)
**Verdict:** two **Tier 2** candidates:
- `maine-forest-stream-web` (Web of Life);
- `ithaca-dung-insect-web` (Mangal).

Two appendix leads:
- the Havens Adirondack 50-lake set, an alternate of the already-ledgered `bridge-brook-lake`;
- the Lake Champlain EwE (Elsevier, local-retry).

Coastal Cape Ann and rocky-shore webs are forwarded to `us-atlantic-estuaries`.

**Scope:** the Adirondack lakes, Hubbard Brook, Lake Champlain and Mirror Lake. Search box: lat 40.4 to 47.5, lon −80 to −66.9.

## Sweep log
- **Web of Life** (box): **FW_011** Maine stream (Thompson & Townsend 2003).
- **Mangal** (box):
  - **1216–1265**, Havens 1992, 50 Adirondack lake pelagic webs (Bridge Brook = 1222);
  - **1507/1508**, Valiela 1974, cattle-dung insect community (Ithaca);
  - coastal: Dexter 1947 Cape Ann ×5 (1104–1108), Edwards 1982 Hodgkin's Cove (1463), Menge & Sutherland 1976 (1477/1478; 5 and 8 nodes);
  - Woodwell 1967 Long Island estuary (26) and Kremer 1978 Narragansett (93; `narragansett-bay` ledgered);
  - Great Lakes networks already handled in `na-great-lakes`.
- **GATEWAy:** the Havens Adirondack lakes again (e.g. Alford 56, Balsam 50, Beaver 56, Big Hope 61 nodes).
- **EcoBase:** nothing inland.
- **Web search** (verbatim):
  `"Lake Champlain" OR "Hubbard Brook" OR "Mirror Lake" OR "Oneida Lake" OR "Cayuga Lake" Ecopath OR "food web" model diet matrix trophic network published`
  → **Lake Champlain EwE** (Lesser et al. 2024, *J. Great Lakes Res.* 50(1):102249), UVM Sea Grant project pages, and
  a Marsden et al. EcoEvoRxiv review. Nothing for Hubbard Brook, Mirror Lake, Oneida or Cayuga.

## Candidates

### maine-forest-stream-web — Tier 2 (score 10)
- **Source:** Thompson R.M., Townsend C.R. 2003. Impacts on stream food webs of native and exotic forest: an
  intercontinental comparison. *Ecology* 84(1):145–161 (pages confirmed from the Web of Life metadata; DOI to be confirmed). Web of Life **FW_011** (Maine site).
- **Read:** **105 nodes and 343 links**, binary. It includes "Terrestrial invertebrates" inputs and stonefly predators (*Acroneuria*).
- **Story:** whether forest type (native vs exotic plantation) reshapes stream food webs. The Maine site is the
  North American arm of an NZ/US comparison.
- **Scores:** data 3 · story 2 · geography 2 (stream; North American inland) · cost 2 (105 → ~22) · recognition 1 = **10**.

### ithaca-dung-insect-web — Tier 2 (score 10)
- **Source:** Valiela I. 1974. Composition, food webs and population limitation in dung arthropod communities during
  invasion and succession. *American Midland Naturalist* 92. The title is to be confirmed. Mangal **1507** (1-day pat)
  and **1508** (5-day pat).
- **Read:** 1507 has **26 nodes and 61 links** (25 detritivory, 36 predation).
- **Story:** a brown (detritus-based) terrestrial web. Flies, beetles, mites and predatory staphylinids colonise a cow
  pat over days. It is a succession story, with dung as the basal resource.
- **Scores:** data 3 · story 1 · geography 2 (terrestrial detrital) · cost 3 · recognition 1 = **10**.

## Appendix
- **adirondack-havens-lake-webs:** Havens K. 1992. Scale and structure in natural food webs. *Science* 257:1107–1109.
  Mangal 1216–1265 and GATEWAy, 49 lakes besides Bridge Brook, up to ~61 nodes. They are alternates of the
  already-ledgered `bridge-brook-lake` (same source). A multi-lake acidification-gradient comparison would be the
  reason to build any of them.
- **lake-champlain-ewe** (access; Elsevier; local-retry): Lesser J.S. et al. 2024. Whole-lake food web model indicates
  alewife invasion fueled lake trout restoration and altered patterns of trophic flow. *J. Great Lakes Res.* 50(1):102249.
  DOI 10.1016/j.jglr.2023.102249. Group count and diet table were not seen.
  - Provisional score: data 1 · story 3 · geography 2 · cost 2 · recognition 2 = **10**.

## Forwarded
- Cape Ann (Dexter 1947; 19–37 nodes), Hodgkin's Cove (13 nodes) and the Maine rocky shores (5 and 8 nodes) →
  `us-atlantic-estuaries` (P3). The Woodwell 1967 Long Island estuary → same.

## Not found
- Hubbard Brook, Mirror Lake (NH), Oneida and Cayuga lakes: no food-web matrix found.
