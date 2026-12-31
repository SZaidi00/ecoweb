**Revisit of:** implemented/researched/australia-oceania-research.md (Part B, saturation gate lapsed 2026-12-20)

# New Zealand stream webs (Taieri River tributaries, South Island) — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`nz-stream-webs`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (biome-saturation gate)` in `implemented/researched/australia-oceania-research.md`.
  It cited Thompson & Townsend 2003 *Ecology* 84:145–161 (26 stream webs, NZ + Maine + North Carolina) as "adjacency
  matrices downloadable from Netzschleuder (`fresh_webs` collection …)", with raw sizes 49–110 nodes per web. Its note:
  "a single NZ stream (e.g. Dempsters, seasonal set Au/Sp/Su) aggregates cleanly to ~20 nodes". No scores.
- **Stage 2** (`implemented/verified/australia-oceania.md`) confirmed it record-only: exact DOI; `fresh_webs` was
  live at that time.

  No matrix was opened.

**Duplicate check:** no web in `data/webs/` cites Taieri, Townsend or Thompson (`grep -il "taieri\|townsend"` → 0). Not built.

## Sweep log
- Netzschleuder catalogue `GET https://networks.skewed.de/api/nets?full=True` (2026-12-21) → **no `fresh_webs` entry any
  more**. The NZ stream webs now appear inside `gateway_foodwebs` (GATEWAy 1.0) and as unnamed `iwdb/food_web_thompson_*`
  networks. The GATEWAy entry's description says its ten Taieri webs "match the corresponding `food_web_thompson_*`
  networks of `iwdb` … with the same or nearly the same number of links".
- Web of Life metadata `GET https://www.web-of-life.es/get_network_info.php`:
  - FW_013_01–05: Thompson & Townsend 2003, Otago;
  - FW_014_01–04: Townsend et al. 1998, Otago;
  - FW_015_01–04: Thompson & Townsend 2000, Otago.

  All unweighted. Not downloaded, because GATEWAy carries taxon names.
- **GATEWAy** `gateway_foodwebs.csv.zip` (1,274,012 B, sha256
  `f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba`) unzipped: `nodes.csv` 3,803,528 B and
  `edges.csv` 14,384,647 B. Ten Taieri-tributary webs, all citing Townsend et al. (1998):

  | Web | Nodes | Links |
  |---|---|---|
  | Blackrock | 88 | 375 |
  | Broad | 96 | 565 |
  | Canton | 111 | 708 |
  | Dempsters | 111 | 966 |
  | German | 87 | 353 |
  | Healy | 100 | 634 |
  | Kye Burn | 102 | 629 |
  | Little Kye Burn | 80 | 371 |
  | Stony | 114 | 832 |
  | Sutton | 88 | 423 |

- **Dempsters Stream** examined in detail: 111 nodes = 47 primary producers (algal taxa) + 1 detritus + 59 invertebrates
  + 4 vertebrates. The vertebrates are brown trout *Salmo trutta*, the native flathead galaxias *Galaxias depressiceps*,
  longfin eel *Anguilla dieffenbachii* and upland bully *Gobiomorphus breviceps*; the koura crayfish *Paranephrops* is
  among the invertebrates. Links: 966 (736 herbivorous, 192 predacious, 38 detritivorous). Coordinates −45.188, 170.622.

## Candidate

### Dempsters Stream (Taieri River catchment), Otago, New Zealand — `nz-stream-webs`
- **Biome / Region:** freshwater (upland tussock-grassland stream) · Australia & Oceania · **Lat/Lng (approx):** −45.19, 170.62
- **Source:**
  - Townsend, C.R., Thompson, R.M., McIntosh, A.R., Kilroy, C., Edwards, E. & Scarsbrook, M.R. (1998). Disturbance,
    resource supply, and food-web architecture in streams. *Ecology Letters* 1(3): 200–209. DOI 10.1046/j.1461-0248.1998.00039.x (Crossref-matched).
  - Machine-readable copy: GATEWAy 1.0 (Brose et al. 2019) via Netzschleuder `gateway_foodwebs`.
  - The ledger's original citation (Thompson & Townsend 2003, *Ecology* 84:145–161) covers the same research programme
    (Web of Life FW_013).
  - Stage 2 must pick one primary citation per stream.
- **Data access:** ASSUMED — node and link lists with taxon names obtained (file and checksum above). They look
  complete: every consumer is linked, and producers and detritus are present.
- **Raw size:** 111 nodes / 966 links (Dempsters). Smaller option with three vertebrates (trout, *Galaxias*, longfin
  eel): Little Kye Burn, 80 nodes / 371 links.
- **Aggregation plan:** → ~22 nodes.
  - Producers: pool the 47 algal taxa into ~3 algal guilds (diatoms, filamentous greens, cyanobacteria), using the
    source's own taxonomy. Keep detritus and terrestrial invertebrates.
  - Fish and crayfish: keep the 4 fish and koura as species.
  - Invertebrates: pool the 59 taxa into ~12 order or feeding guilds. Examples: grazing mayflies (*Deleatidium* kept
    as a species, since it is the hub); other mayflies; stoneflies; net-spinning caddis; cased caddis; predatory
    hydrobiosid caddis; dobsonfly *Archichauliodes*; chironomids; blackflies; snail *Potamopyrgus*; beetles; worms.
  - Links: pooled links are the union of member links.
  - Main loss: algal resolution, where 736 of 966 links are herbivory.
- **Data type:** qualitative · **Provenance:** empirical (gut-content based, one study)
- **Scores:** data 2 · story 2 · geography 3 · cost 1 · recognition 1 = **9**
- **Tier:** 2
- **Notes:**
  - **Story:**
    - Introduced brown trout sits atop a native web alongside galaxiids, longfin eel and koura. That is the classic NZ
      trout-invasion setting.
    - But the source records **no fish-eats-fish links** at Dempsters: trout here eats 26 invertebrate taxa, not
      galaxiids. So the famous trout→galaxias displacement is competition, not a predation edge the simulator can
      show.
    - Removing *Deleatidium* (a hub grazer eaten by every fish) is the best cascade candidate.
  - **Geography 3:** this would be the first Southern-Hemisphere temperate freshwater web and the first Oceania
    freshwater pin.
  - **Cost 1:** 111 → 22 is a heavy pool, especially for the algae.
  - **Tier change:** appendix → Tier 2. Saturation has lapsed and the matrix is now located. Stage 1's earlier
    `fresh_webs` pointer is stale: the collection is gone from Netzschleuder.
