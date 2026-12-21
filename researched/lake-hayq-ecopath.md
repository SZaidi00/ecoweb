**Revisit of:** researched/notbuildable/ethiopia.md (Part B, saturation gate lapsed 2026-12-20)

# Lake Hayq Ecopath model, Ethiopia — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`lake-hayq-ecopath`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1** (`researched/notbuildable/ethiopia.md`): appendix (freshwater saturation). Scores 3, 3, 3, 3, 1 = 13.
- Access was "ASSUMED (strong) … Mangal returned the complete 15-node list and 42 directed weighted links … The
  publisher article is restricted and the alternative PHAIDRA dissertation download was bot-challenged."
- **Stage 2:** none.

**Duplicate check:** no Hayq web in `data/webs/` (`grep -il hayq` → 0). Not built.

## Sweep log
- `GET https://mangal.io/api/v2/network/1464` → `fetahi_et_al_2011_20071001_1464`, dataset 94. Description: "Food web
  structure and diet composition based on an Ecopath model in Lake Hayq, Ethiopia". Point (39.711, 11.345), date
  2007-10-01, `all_interactions: false`. `net.json`, 398 B, sha256 `3f7f0087…6004`.
- `GET https://mangal.io/api/v2/node?network_id=1464&count=1000` → **15 nodes** (`nodes.json`, 5,248 B, sha256
  `e877ce55…351e`).
- `GET https://mangal.io/api/v2/interaction?network_id=1464&count=1000` → **42 links** (`int.json`, 22,644 B, sha256
  `699bacb6…36ca`).
  - Attribute: `diet composition` (weighted) for all 42.
  - Method: "laboratory observation, literature and model".
  - Types: predation 25, herbivory 9, detritivore 8.
- **Direction check.** In this dataset `node_to` is the **consumer** and `node_from` is the prey. Grouping by `node_to`
  gives diet rows that **sum to 1.00 for all 13 consumers** (tilapia 1.01). Grouping the other way gives nonsense, with
  sums up to 4.06.
  - This is the opposite of Mangal networks 1522 (Heimdalsvatn) and 1511 (Gatun), where `node_from` is the consumer.
    Stage 3 must check direction per dataset.
- **Self-loop:** 1 (zoobenthos 0.08), leaving **41 between-group links**.
- **Not opened:** the primary article (Elsevier, paywalled; Table 4 is the feeding matrix per the earlier sweep). The
  PHAIDRA thesis was not retried: it was bot-challenged in the earlier sweep and its host is not allowed here. The
  Mangal values have not been compared with the printed Table 4.

## Candidate

### Lake Hayq Ecopath model (2007–2009), South Wollo, Ethiopia — `lake-hayq-ecopath`
- **Biome / Region:** freshwater (tropical highland lake, ~1,900 m) · Africa (Ethiopian Highlands) · **Lat/Lng:**
  11.345, 39.711
- **Source:** Fetahi, T., Schagerl, M., Mengistou, S. & Libralato, S. (2011). Food web structure and trophic
  interactions of the tropical highland lake Hayq, Ethiopia. *Ecological Modelling* 222(3):804–813. DOI
  10.1016/j.ecolmodel.2010.09.038. Digitised in Mangal (dataset 94 / network 1464 / reference 93).
- **Data access:** ASSUMED. The live Mangal API returns all nodes and weighted links (checksums above), and the diet
  rows sum to 1.00. The paper is paywalled.
- **Raw size:** 15 nodes / 41 weighted links (plus 1 self-loop).
  - **Basal (2):** phytoplankton, detritus.
  - **Microbes and zooplankton (7):** bacteria, ciliates, rotifers, nauplii, *Thermocyclops*, *Mesocyclops*,
    cladocerans.
  - **Benthos (1):** zoobenthos.
  - **Fish (4):** Nile tilapia (introduced), carp, *Garra*, catfish.
  - **Top (1):** fish-eating birds (tilapia 0.73, carp 0.21, *Garra* 0.06).
- **Aggregation plan:** → **15 nodes, usable raw** (1:1). This is at the floor, so nothing can be pooled. Zooplankton,
  zoobenthos and birds are source-defined pools and each needs an aggregation statement.
- **Data type:** weighted (diet fractions) · **Provenance:** empirical field data, laboratory observation and
  literature, within an Ecopath balance
- **Scores:** data 3 · story 3 · geography 3 · cost 3 · recognition 1 = **13**
- **Tier:** **1**
- **Notes:**
  - **Story 3:**
    - Introduced Nile tilapia is 73% of the fish-eating birds' diet.
    - Tilapia itself is mostly phytoplankton (0.50), so phytoplankton → tilapia → birds is a short, strong chain.
    - Catfish is the zooplanktivore, feeding on cyclopoids and cladocerans.
    - There is a clear microbial loop (bacteria → ciliates → rotifers → *Mesocyclops*).
  - **Geography 3:** this would be the first Ethiopian or Horn-of-Africa web, and the first tropical highland lake. Lake
    Victoria and Lake Chad are pending.
  - **Data caveats:**
    - Mangal's automatic taxonomy is wrong for several groups. For example, "Cladocerans" maps to *Dilar nevadensis*.
      Use `original_name` only.
    - The values must be reconciled against the paper's Table 4 at Stage 2.
  - **Tier change:** appendix → **Tier 1** (13). Saturation has lapsed, and the Mangal pull was re-run, its direction
    resolved and its diet sums checked.
