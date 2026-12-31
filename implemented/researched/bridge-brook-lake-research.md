**Revisit of:** implemented/researched/north-america-research.md (Part B, saturation gate lapsed 2026-12-20)

# Bridge Brook Lake, Adirondacks NY — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`bridge-brook-lake`), REGION-CANDIDATES.md Part B1.

**Previous record:** Tier `appendix (biome-saturation gate)`. Original file (`implemented/researched/north-america-research.md`,
Appendix) recorded only the citation lineage: "Havens, K. — classic pelagic lake web (25 nodes / 107 links in
standard compilations; Dunne et al. 2008 lineage), downloadable via network repositories", and parked it with
"freshwater saturated (Little Rock, Tuesday, Tapajós live)". It had no scores. Stage 2 (`implemented/verified/north-america.md`)
confirmed it record-only: Havens 1992 *Science* 257:1107–1109 is Crossref-exact. No matrix was opened.

**Duplicate check:** no web in `data/webs/` cites Havens or Bridge Brook (`grep -ril "bridge brook\|havens" data/webs`
→ 0 hits). No ledger Implemented cell names it. Not built.

## Sweep log
- Mangal API `GET https://mangal.io/api/v2/dataset?q=havens` → dataset 15 `havens_1992` ("Pelagic communities of
  small lakes and ponds of the Adirondack").
- `GET https://mangal.io/api/v2/network?dataset_id=15&count=100` → 50 lake networks. Network **1222** = "Food web of
  pelagic communities of small lakes and ponds of the Bridge Brook Lake", point (−74.6625, 43.6), date 1984-06-01.
- `GET https://mangal.io/api/v2/node?network_id=1222&count=1000` → `bbl_nodes.json` (30,484 B,
  sha256 `1e4235bb6618a32b2009bd11bcac88b1099a0528042449032ac86aeb06a1bb78`): **75 nodes**.
- `GET https://mangal.io/api/v2/interaction?network_id=1222&count=1000` → `bbl_int.json` (362,773 B,
  sha256 `ba831ebeb3d2542bdef5d8a6f851a13cde2ab6082feb98199244377b587ebd3f`): **553 interactions**
  (335 predation, 216 herbivory, 2 detritivore), every one `method: literature`, attribute presence/absence, value 1.
  Direction: `node_from` = consumer (e.g. *Catostomus commersoni* → benthic detritus).
- Not re-checked: Web of Life / Netzschleuder copies of the 25-trophic-species version (Mangal species-level copy is the
  more useful build input; the trophic-species version would be a Stage 2 cross-check).

## Candidate

### Bridge Brook Lake pelagic web, Adirondack Mountains, New York, USA — `bridge-brook-lake`
- **Biome / Region:** freshwater (small oligotrophic lake, pelagic) · North America · **Lat/Lng (approx):** 43.60, −74.66
  (Mangal network 1222 point)
- **Source:** Havens, K. (1992). Scale and structure in natural food webs. *Science* 257(5073): 1107–1109.
  DOI 10.1126/science.257.5073.1107. Data copy: Mangal dataset 15 `havens_1992`, network 1222 (1984-06-01 sampling).
- **Data access:** ASSUMED — machine-readable node and link lists downloaded from the Mangal API (files and checksums
  above); the network looks complete (every node is linked, every consumer has prey). Not cross-checked against the
  paper or the 25-trophic-species compilations. That is Stage 2's job.
- **Raw size:** 75 nodes / 553 links: 7 fish species (brook trout *Salvelinus fontinalis*, creek chub, golden shiner,
  pumpkinseed, common shiner, white sucker, brown bullhead), fish fry, fish eggs, ~10 crustacean zooplankton, ~14
  rotifers, copepod nauplii, ~38 phytoplankton taxa, nanoflagellates, benthic detritus. The standard compilations
  lump these into 25 trophic species / 107 links.
- **Aggregation plan:** → ~24 nodes, by taxonomic or trophic guild using the source's own taxa, with no splits: keep the
  5 pelagic fish as species; pool white sucker + brown bullhead (each has a single detritus link) as benthic fish;
  keep fish fry, fish eggs, *Leptodora*, *Asplanchna*, copepod nauplii; pool calanoids (*Epischura*, *Diaptomus*),
  cyclopoids (3 spp.), *Daphnia* (4 spp.), small cladocerans (*Bosmina*, *Diaphanosoma*, *Holopedium*), microphagous
  rotifers (13 spp.); phytoplankton → cryptomonads + nanoflagellates, dinoflagellates, desmids, diatoms, green algae,
  chrysophytes, cyanobacteria; plus benthic detritus. Pooled links are the union of member links; every pooled node
  gets an aggregation statement.
- **Data type:** qualitative · **Provenance:** empirical (single published dataset; links were assigned from the
  literature by Havens, which must be disclosed)
- **Scores:** data 2 · story 2 · geography 1 · cost 2 · recognition 1 = **8**
- **Tier:** 2
- **Notes:**
  - **Data 2:** clean, complete presence/absence matrix, but literature-assigned links and no weights.
  - **Story 2:** the hook is a brook-trout-topped pelagic web where a *Daphnia* / cryptomonad bottleneck feeds fish fry
    and minnows. That is a decent removal demonstration, but there is no flagship species, and union-of-links
    qualitative pooling tends to blunt collapse cascades.
  - **Geography 1:** freshwater is the most under-represented biome (4 webs). But this would be a third
    north-temperate North American lake after Little Rock and Tuesday Lake, which the rubric explicitly marks down.
  - **Cost 2:** 75 → 24 follows natural guilds, and the source's own trophic-species lumping is a guide.
  - **Recognition 1:** famous only within food-web theory.
  - **Tier change:** appendix → Tier 2. The only recorded reason (saturation) has lapsed, and the matrix is now
    located. The score keeps it in the backlog rather than Tier 1.
