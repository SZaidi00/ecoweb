# England & Wales — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `england-wales` (P2)
**Verdict:** **ten Tier 2** candidates, all read from open databases (GATEWAy, Mangal, EcoBase). Two are appendix
alternates and three are rejected. `broadstone-stream`, `skipwith-pond` and the Silwood webs were already ledgered
and are not repeated.

**Scope:** Lake Windermere, River Thames, Wytham Woods, Severn estuary, Norfolk Broads and the Welsh uplands. Search
box: lat 49.9 to 55.9, lon −6 to 2. The English shelf seas had no Part D row and no ledger entry: the North Sea was
searched in `europe-research.md` with no hit, and Scotland covered only the Scottish shelves. So the open EcoBase
North Sea and Western Channel models are ledgered here.

## Sweep log
- **Web of Life** → 0.
- **Mangal** (box) — England and Wales webs:
  - 3258 Percival & Whitehead 1929;
  - 1470 Broadstone (already ledgered);
  - 1520 Hartley 1948, River Cam;
  - 1524 Jones 1950, River Rheidol;
  - 1472/1531 Jones 1949, Clydach;
  - 1590 Badcock 1949, Welsh Dee tributaries;
  - 1536 Askew 1975, Wytham oak galls;
  - 1537 Warren 1989, Skipwith (already ledgered);
  - 1566 Richards 1926, Oxshott pine;
  - 1493 Robinson 1953, Sheffield elm flux.
  - 1477/1478 are New England (keyword false positive).
- **GATEWAy** (box):
  - Layer et al. (2010) streams: Afon Hafren 2005, Broadstone, Dargall Lane (Scotland), Duddon Pike Beck, Hardknott Gill, Mill Stream, Mosendale Beck, Old Lodge;
  - Gray et al. (2015)/Thompson et al. (2017) chalk streams: Bure, Loddon, Lyde, Test, Wensum;
  - Mendonça et al. (2018) Plymouth rock pools: MBP1–4, WP1–4;
  - Ythan (Scotland; not this row);
  - Skipwith Pond (already ledgered).
- **EcoBase** (box), all dissemination true:
  - Western Channel 403/526;
  - North Sea 457 (1991), 680 (1981) and 413 (1974);
  - Irish Sea 448 (already ledgered as `irish-sea-ecopath`);
  - Celtic Sea 734/735/754 (`celtic-sea-shelf` is built);
  - Thames 157 (13 groups, withheld; CP 26 Mathews, "Mark 2").
  - English Channel 43/44 and North Sea 114/293 are withheld. French models belong to the France row.
- **No web search was needed:** the databases yielded more than enough candidates. Windermere, the Norfolk Broads and
  the Severn estuary produced no network and were not pursued further. This is a gap.

## Candidates (Tier 2)

### hardknott-gill-acid-stream-web — Tier 2 (score 11)
- **Source:** Layer et al. (2010), as compiled in GATEWAy (CC BY; local bundle). Primary: Layer K., Riede J.O.,
  Hildrew A.G., Woodward G. 2010, food-web structure and stability in streams across a pH gradient, *Adv. Ecol. Res.* 42.
  The full reference is to be confirmed at verification. Edge methodology: "published account".
- **Read:** **Hardknott Gill** (Lake District) has **42 nodes and 382 links** (11 producers, 28 invertebrates, brown
  trout, 2 detritus).
- **Alternates in the same set:**
  - Duddon Pike Beck: 31 nodes, 191 links;
  - Mosendale Beck: 21 nodes, 85 links;
  - Afon Hafren 2005 (Plynlimon, source of the Severn): 22 nodes, 109 links;
  - Old Lodge (Ashdown Forest): 21 nodes, 87 links.
  - Dargall Lane (Galloway, 20 nodes) is Scottish and out of row.
- **Story:** acid rain. Upland streams along a pH gradient lose grazers and fish as acidity rises, so food chains shorten.
- **Scores:** data 3 · story 2 · geography 2 (stream freshwater; Broadstone ledgered) · cost 3 · recognition 1 = **11**.

### mill-stream-chalk-web — Tier 2 (score 11)
- **Source:** Layer et al. (2010) via GATEWAy (as above). **Mill Stream**, Dorset (50.68 N 2.18 W; River Frome catchment).
- **Read:** **82 nodes and 1443 links**: 29 diatom producers, 41 invertebrates, CPOM/FPOM, and **10 fish** (brown
  trout, grayling, pike, eel, chub, dace, roach, gudgeon, flounder…).
- **Aggregation:** diatoms pool to 2–3 nodes. The lumping is lossy unless prey and predator sets match, which needs a
  pooling note.
- **Story:** English chalk streams are a globally rare habitat. It has a full fish guild, from grayling to pike and eel.
- **Scores:** data 3 · story 3 · geography 2 · cost 2 · recognition 1 = **11**.

### rheidol-stream-web — Tier 2 (score 11)
- **Source:** Jones J.R.E. 1950. A further ecological study of the River Rheidol: the food of the common insects of
  the main-stream. *J. Anim. Ecol.* 19(2):159–174. DOI 10.2307/1525. Mangal **1524**.
- **Read:** **25 nodes and 131 links** (66 herbivory, 53 predation, 12 detritivory).
- **Story:** a mid-Wales upland river. Its historical metal-mine pollution, and Jones's surveys of its recovery, should
  be confirmed from the paper before it is used as the story.
- **Scores:** data 3 · story 2 · geography 2 · cost 3 · recognition 1 = **11**.

### river-cam-fish-web — Tier 2 (score 11)
- **Source:** Hartley P.H.T. 1948. Food and feeding relationships in a community of fresh-water fishes. *J. Anim.
  Ecol.* 17(1):1–14. DOI 10.2307/1604. Mangal **1520** (River Cam, Barrington).
- **Read:** **22 nodes and 48 links** (25 herbivory, 23 predation).
- **Story:** a classic gut-content study of a lowland English coarse-fish community (roach, perch, pike, gudgeon, minnow, eel…).
- **Scores:** data 3 · story 2 · geography 2 · cost 3 · recognition 1 = **11**.

### north-sea-1981-ecopath — Tier 2 (score 11)
- **Source:** Christensen V. 1995. A model of trophic interactions in the North Sea in 1981, the Year of the Stomach.
  *Dana* 11:1–28 (volume per memory; confirm at verification; EcoBase gives pp 1–28). EcoBase **680** (dissemination true; XML sha256 41f777e2…).
- **Read:** **29 groups and 124 links**. All diets plus imports sum to 1.
- **Story:** built on ICES's 1981 international "Year of the Stomach" sampling programme, the stomach dataset behind
  multispecies fisheries assessment.
- **Scores:** data 3 · story 3 · geography 1 (marine shelf) · cost 2 · recognition 2 = **11**.

### welsh-dee-tributaries-web — Tier 2 (score 10)
- **Source:** Badcock R.M. 1949. Studies in stream life in tributaries of the Welsh Dee. *J. Anim. Ecol.* 18(2):193–208.
  DOI 10.2307/1599. Mangal **1590**.
- **Read:** **36 nodes and 138 links** (70 herbivory, 47 predation, 21 detritivory).
- **Scores:** data 3 · story 2 · geography 2 · cost 2 · recognition 1 = **10**.

### oxshott-pine-insect-web — Tier 2 (score 10)
- **Source:** Richards O.W. 1926. Studies on the ecology of English heaths III: animal communities of the felling and
  burn successions at Oxshott Heath, Surrey. *J. Ecol.* 14(2). DOI 10.2307/2256021. The exact title is to be
  confirmed. Mangal **1566** ("insect community on young pine").
- **Read:** **23 nodes and 48 links** (39 predation, 5 herbivory, 4 parasitism).
- **Story:** a terrestrial-forest web, a biome that is under-represented (7 built). It is thin on producers.
- **Scores:** data 3 · story 1 · geography 2 · cost 3 · recognition 1 = **10**.

### yorkshire-streams-percival-web — Tier 2 (score 9)
- **Source:** Percival E., Whitehead H. 1929. A quantitative study of the fauna of some types of stream-bed.
  *J. Ecol.* 17(2):282–314. DOI 10.2307/2256044. Mangal **3258** (West Riding of Yorkshire).
- **Read:** **61 nodes and 203 links** (86 herbivory, 111 predation, 6 detritivory).
- **Scores:** data 3 · story 1 · geography 2 · cost 2 · recognition 1 = **9**.

### plymouth-rockpool-webs — Tier 2 (score 9)
- **Source:** Mendonça et al. (2018), as compiled in GATEWAy. It is the same tide-pool study series as the Madeira and
  Mozambique pools forwarded earlier. The primary reference is to be confirmed.
- **Read:** 8 webs at Mount Batten (MBP1–4) and Wembury (WP1–4), Plymouth:
  - MBP1: 34 nodes, 215 links;
  - MBP3: 37 nodes, 353 links;
  - WP1: 39 nodes, 367 links;
  - WP3: 35 nodes, 289 links;
  - MBP2/4 and WP2/4: 19–27 nodes.
- **Scores:** data 3 · story 1 · geography 1 (marine) · cost 3 · recognition 1 = **9**.

### western-channel-ecopath — Tier 2 (score 8)
- **Source:** Araújo J.N., Mackinson S., Ellis J.R., Hart P.J.B. 2005. An Ecopath model of the western English Channel
  ecosystem with an exploration of its dynamic properties. Cefas Science Series Technical Report (number to confirm at verification). EcoBase **526** (1973) and
  **403** (1993) (sha256 9ffe9aa9… / f6707e96…).
- **Read:** **52 groups and 424 links** in each. Diets plus imports sum to 1.
- **Scores:** data 3 · story 2 (Plymouth long-term series; Russell cycle) · geography 1 · cost 1 (52 → ~22) · recognition 1 = **8**.

## Appendix
- **clydach-calcareous-stream-web:** Jones J.R.E. 1949. *J. Anim. Ecol.* 18:142–159. DOI 10.2307/1596. Mangal 1472
  (29 nodes, 105 links) and 1531 (16 nodes, 57 links). Same author and region as Rheidol; an alternate.
- **north-sea-1991-ecopath:** Mackinson S., Daskalov G. 2008. An ecosystem model of the North Sea to support an
  ecosystem approach to fisheries management. Cefas Science Series Technical Report (number to confirm at verification). EcoBase 457, **68 groups and 930 links**,
  dissemination true (sha256 e2e17798…). An alternate to the 1981 model, at heavy aggregation cost. North Sea 413
  (1974, 32 groups) is not ledgered separately.

## Rejected
- **english-chalk-stream-extrapolated-webs** (Bure 95, Loddon 105, Lyde 110, Test 121, Wensum 127 nodes; Gray et al.
  2015 / Thompson et al. 2017): the GATEWAy methodology is **"gut content, extrapolated from similar taxa"**. These are
  link-extrapolated webs, rejected per the model-inferred precedent (iberian-pond-metaweb).
- **wytham-oak-gall-parasitoid-web** (Askew 1975; Mangal 1536): 16 nodes, 45 of 48 links parasitism. It is a
  host–parasitoid subweb with no producer base.
- **sheffield-elm-flux-web** (Robinson 1953; Mangal 1493): 9 nodes.
