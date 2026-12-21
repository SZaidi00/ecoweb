**Revisit of:** implemented/researched/norway.md (Part B, saturation gate lapsed 2026-12-20)

# Øvre Heimdalsvatn, Jotunheimen, Norway — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`ovre-heimdalsvatn`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1** (`implemented/researched/norway.md`): appendix (freshwater-saturation gate). Scores 2, 2, 1, 3, 1 = 9.
  "The only Norwegian food web found in Mangal and nearly usable at raw size." It warned that the 1969 baseline must not
  be mixed with later (post-minnow) interactions.
- **Stage 2** (`implemented/verified/norway.md`): confirmed (record only). Mangal network 1522 gave 31 nodes / 80 links
  verbatim, and the citation is exact. "Mangal link records were counted but not cross-checked taxon-by-taxon against
  the 1978 paper."

**Duplicate check:** no Heimdalsvatn web in `data/webs/` (`grep -il heimdal data/webs/*/*.json` → 0). Not built.

## Sweep log
- `GET https://mangal.io/api/v2/network/1522` → `larsson_et_al_1978`, dataset 138. Description: "Food web structure of
  the subalpine lake Ovre Heimdalsvatn, Norway". Point (8.864, 61.423), date 1969-01-01, `all_interactions: false`.
  Saved as `net.json` (374 B, sha256 `e090b864…c6c9`).
- `GET https://mangal.io/api/v2/node?network_id=1522&count=1000` → **31 nodes** (`nodes.json`, 11,830 B, sha256
  `9fce276c…7837`).
- `GET https://mangal.io/api/v2/interaction?network_id=1522&count=1000` → **80 interactions** (`int.json`, 53,941 B,
  sha256 `a2e08867…3efd`).
  - Types: predation 52, herbivory 18, detritivore 10.
  - Method: "gut content and literature" for all 80. Attribute: presence/absence for all 80.
  - No self-loops.
- The primary paper (Larsson et al. 1978, *Ecography*/Holarctic Ecology, Wiley) was not opened: Wiley is not reachable
  from this session and the article is not OA. The Mangal record is the data source. The Stage 2 taxon-by-taxon
  cross-check against the paper's figure is still owed.

## Candidate

### Øvre Heimdalsvatn subalpine lake web (IBP site, 1969) — `ovre-heimdalsvatn`
- **Biome / Region:** freshwater (subalpine lake, 1,090 m) · Europe (Jotunheimen, southern Norway) · **Lat/Lng
  (approx):** 61.423, 8.864
- **Source:** Larsson, P., Brittain, J.E., Lien, L., Lillehammer, A. & Tangen, K. (1978). The lake ecosystem of Øvre
  Heimdalsvatn. *Holarctic Ecology* (now *Ecography*) 1(2–3): 304–320. DOI 10.1111/j.1600-0587.1978.tb00965.x. Digitised
  in Mangal (dataset 138 / network 1522 / reference 137).
- **Data access:** ASSUMED. The live Mangal API returns the full node list and edge list (files and checksums above).
- **Raw size:** 31 nodes / 80 directed links.
  - Consumers with diets: brown trout (13 prey), ducks (Anatidae, the same 13 prey as trout), mink and man (trout only),
    *Lepidurus arcticus*, *Gammarus*, *Holopedium*, *Bosmina*, *Cyclops*, *Heterocope*, *Megacyclops*, *Hydra*,
    *Procladius*, and five detritivores (*Nemoura*, *Leptophlebia*, *Mystacides*, *Limnephilus*, *Eiseniella*).
  - Basal: detritus, bacteria, fungi, ciliates, phytoplankton, epiphytic algae, benthic algae, macrophytes.
  - **Five non-basal taxa have no diet links** (*Diura*, *Platambus*, *Lymnaea*, *Eurycercus*, *Rotatoria*). Under the
    salmon rule they cannot be given invented diets.
- **Aggregation plan:** → ~20–22 nodes, using only pools whose members have identical link sets:
  - Detritus + bacteria + fungi + ciliates have identical consumer sets (10 consumers). Pool them as "detritus & microbial
    film", or keep detritus separate.
  - Epiphytic + benthic algae have identical consumers (*Lepidurus*, *Procladius*). Pool them as "periphyton".
  - *Nemoura*, *Leptophlebia*, *Mystacides* and *Limnephilus* have identical diets (detritus, bacteria, fungi, ciliates)
    and identical predators (trout, ducks). Pool them as "detritivorous insect larvae". *Eiseniella* (an oligochaete)
    shares that set and could join or stay separate.
  - *Diura* + *Platambus* both have no diet and the same predators. They could be pooled as "predatory insects", but Stage
    3 must decide whether undescribed-diet nodes are shown or dropped.
  - Keep as single nodes: trout, ducks, mink, man, *Lepidurus*, *Gammarus*, *Holopedium*, *Bosmina*, *Cyclops*,
    *Heterocope*, *Megacyclops*, *Hydra*, *Procladius*, *Lymnaea*, *Eurycercus*, phytoplankton, macrophytes, rotifers.
- **Data type:** qualitative (presence/absence) · **Provenance:** empirical (gut content) with literature-filled links
- **Scores:** data 2 · story 2 · geography 2 · cost 3 · recognition 1 = **10**
- **Tier:** **2**
- **Notes:**
  - **Story 2:**
    - A one-fish lake: brown trout is the only fish, and the arctic tadpole shrimp *Lepidurus* is a classic trout food.
    - Trout and ducks share an identical 13-prey benthic menu, which gives a clean competition story.
    - Weakness: the pelagic micro-web (*Bosmina*, *Cyclops*, rotifers → *Hydra*, *Heterocope*, *Megacyclops*) has no link
      to trout except via *Holopedium*. The three small predators are dead-end tops.
  - **Data 2:**
    - Binary only.
    - Five consumers lack diets.
    - Mangal's taxonomy mapping has errors. Both algal nodes resolve to "*Archanara algae*", a moth. Use `original_name`,
      not the taxonomy field.
    - *Procladius* is recorded as an algae-only feeder, which Stage 2 should check against the paper.
  - **Geography 2 (was 1):** this would be the first European and first Scandinavian lake among the 4 built freshwater
    webs. Those are Itaipu and Tapajós (Brazil) and Little Rock and Tuesday (USA).
  - **Time slice:** the network is dated 1969, before the European minnow (*Phoxinus*) introduction. Keep it as a
    pre-minnow baseline only.
  - **Stage 2 owes:** open the 1978 paper (Wiley; not reachable here) to cross-check the 80 links against its figure.
  - **Tier change:** appendix → **Tier 2** (10). Saturation has lapsed and geography rises from 1 to 2. The Mangal pull
    was re-run and inspected node by node.
