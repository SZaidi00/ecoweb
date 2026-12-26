# Verification — Bridge Brook Lake, Adirondacks NY (Stage 2 of 3)

**Verified:** 2026-12-24 · **Research file:** `verified/bridge-brook-lake-research.md` (moved from `researched/bridge-brook-lake.md`) · **Ledger row:** `bridge-brook-lake` (Part B1 revisit)

**Outcome:** **1 Tier 2 candidate** checked in full → ledger `verified` (**verdict: `corrected`**). Matrix obtained and parsed directly; all hard gates pass; access upgraded **ASSUMED → VERIFIED**. Score **8 → Tier 2** stands. **No `blocked` rows.**

## Verdict table

| id | Tier | verdict | evidence | corrections |
|---|---|---|---|---|
| `bridge-brook-lake` | 2 | **corrected** (access ASSUMED→VERIFIED) | Citation real and exact: Havens, K. (1992), "Scale and Structure in Natural Food Webs", *Science* 257(5073):1107–1109, DOI `10.1126/science.257.5073.1107` (Crossref + PubMed PMID 17840281 exact; Mangal reference 15 matches). PubMed abstract: 50 pelagic webs sampled consistently across Adirondack lakes, species range 10–74, links/species scaling — matches dataset 15 description and 50 networks in dataset. **Matrix obtained from Mangal API** (dataset 15 `havens_1992`, network **1222**, description "Food web of pelagic communities of small lakes and ponds of the Bridge Brook Lake", `geom` point `[−74.6625, 43.6]` exact, `date` 1984-06-01, `all_interactions: true`): **75 unique nodes** (node download 30,484 B, sha256 `1e4235bb6618a32b2009bd11bcac88b1099a0528042449032ac86aeb06a1bb78` — **byte-identical to Stage 1**) and **553 unique interactions / 553 unique `(node_from,node_to)` pairs** (335 predation, 216 herbivory, 2 detritivore — all exact; `method: literature` 553/553, `attribute.name: presence/absence`, `value: 1` on 553/553). Direction confirmed `node_from` = consumer, `node_to` = resource/prey (e.g. `Catostomus commersoni → benthic detritus`; note interaction `direction` metadata field reads `"unknown"` — ignore it). **0 isolated nodes**; every node with outgoing feeding links has ≥1 prey. **7 fish species** exact; **13 microphagous rotifers + *Asplanchna*** = 14 rotifers; **4 *Daphnia*** exact. **25/107 cross-check independently reproduced:** collapsing nodes with identical (prey set, predator set) gives **25 trophic species / 107 directed links including 3 trophic-species self-loops = 104 non-self links**. **Stage 1's 24-pool plan verified:** exact partition covers all 75 taxa once → **24 pools, 96 non-self links**, 3 pools acquire internal self-links on pooling (*brook trout*, *cyclopoid copepods*, *Leptodora*). Freshwater count = **4** in `data/webs/index.json` (Little Rock, Tuesday, Tapajós, Itaipu); Little Rock (46.0, −89.7 WI) and Tuesday (46.23, −89.53 WI) confirmed north-temperate N. American lakes → geography 1 justified. No web in `data/webs/` cites Havens or Bridge Brook (0 grep hits). | (1) Approximate composition counts made exact: crustacean zooplankton = **13 crustacean species + copepod nauplii = 14 crustacean nodes** (not "~10": 2 calanoids + 3 cyclopoids + *Leptodora* + 3 small cladocerans + 4 *Daphnia* + nauplii); phytoplankton = **36 taxa** (not "~38") plus `nanoflagellates`. (2) **Self-loops:** 5 raw self-loops exist — brook trout, `C. vernalis`, `Mesocyclops edax`, `Tropocyclops parsinus`, `Leptodora kindtii` (must be omitted per house convention; the 107-link figure **includes 3 trophic-species self-loops**). (3) **Mangal abbreviated/typo names must be resolved via node ID / `taxonomy.name`, never genus prefix:** `C. vernalis` = ***Cyclops vernalis*** (cyclopoid copepod with 23 prey, **not** phytoplankton despite `C.` prefix); `C. unicornis` = ***Conochilus unicornis*** (a **rotifer** in the 13-member rotifer pool, **not** *Ceratium*); `D. sertularia` = ***Dinobryon sertularia*** (**chrysophyte**, **not** *Daphnia*); `C. erosa` = *Cryptomonas erosa* and `C. crucifera` = *Crucigenia crucifera* (different guilds); `C. tetrapaedia` (taxonomy null) sits in the 27-taxon 6-pred green-algal phytoplankton set; `P. wisconsinense` (taxonomy null) sits in the 3-taxon 9-pred dinoflagellate set with *Gymnodinium palustre* and `P. inconspicuum` (*Parvodinium inconspicuum*) — treat as dinoflagellate by guild; `M. sp.` = *Mallomonas* (chrysophyte); `T. multicrinis` (taxonomy null) sits in the exact 13-member rotifer set; Mangal typos `Epishura lacustris` (taxon *Epischura lacustris*), `Bosmina longirsotris` (*longirostris*), `Tetraedrom minimum` (*Tetraedron*), `Oocyctis` (*Oocystis*) — clean display labels allowed, keep `original_name` mapping. Accepted synonyms via Mangal `taxonomy`: `Notropis cornutus`→*Luxilus cornutus*, `Ictalurus nebulosus`→*Ameiurus nebulosus*, `Diaptomus minutus`→*Leptodiaptomus minutus*, `Tropocyclops parsinus`→*Tropocyclops prasinus*. (4) **Story framing corrected:** pooled **Daphnia removal causes 0 secondary extinctions** (starvation rule) — Daphnia is only 1 of 12 pooled prey of fish fry and 7–11 pooled prey of minnows; **cryptomonads + nanoflagellates removal causes 2 secondary extinctions** (copepod nauplii + microphagous rotifers; small cladocerans survives via *Holopedium*'s 33-algal diet after union). Do **not** market a "Daphnia bottleneck collapse" hook; Stage 1's caveat on union-of-links blunting cascades is confirmed. Score 8 / Tier 2 unchanged. |

## Verified matrix location & retrieval recipe (for Stage 3)

- **Source endpoints (live 2026-12-24, open, no auth):**
  - Metadata: `https://mangal.io/api/v2/network/1222`
  - Nodes (75): `https://mangal.io/api/v2/node?network_id=1222&count=1000` (30,484 B; sha256 `1e4235bb6618a32b2009bd11bcac88b1099a0528042449032ac86aeb06a1bb78` — deterministic across runs).
  - Links (553): `https://mangal.io/api/v2/interaction?network_id=1222&count=1000` (362,773 B; **553 unique interaction IDs and 553 unique `(node_from, node_to)` pairs**).
- **Checksum caveat (important):** the interaction JSON **array order is non-deterministic across sessions** (observed shas `ba831ebe…` [Stage 1], `651ad895…`, `282c7c86…`, all 362,773 B and with **100% canonical-identical 553 rows**). **Do not assert a raw-file sha256 on interactions** — assert `len == 553`, `len(set((node_from, node_to))) == 553`, and the type split `335/216/2`.
- **Pagination trap:** offset paging (`offset=0,100,200,…`) on default order **overlaps pages and drops IDs** (one run yielded only 500 unique IDs). Use single-shot `count=1000` and assert 553 unique IDs **and** 553 unique pairs; if paging, dedupe by `interaction.id` and fetch missing IDs from `/api/v2/interaction/<id>`.

## Verified 24-pool partition (75 taxa → 24 pools → 96 non-self qualitative links)

All members keyed below by exact Mangal `original_name` (use node IDs to avoid any ambiguity). Union of member links; omit within-pool self-links; **qualitative binary** (`qualitative: true`), no weights invented; `empirical` single-study provenance with explicit disclosure that **all feeding links are literature-assigned by Havens** (`method: literature`) and link presence/absence has no diet fractions.

| Pool (display suggestion) | Exact `original_name` members | Size |
|---|---|---|
| Brook trout | `Salvelinus fontinalis` | 1 |
| Creek chub | `Semotilus atromaculatus` | 1 |
| Golden shiner | `Notemigonus crysoleucas` | 1 |
| Pumpkinseed | `Lepomis gibbosus` | 1 |
| Common shiner | `Notropis cornutus` | 1 |
| Benthic detritivorous fish | `Catostomus commersoni`, `Ictalurus nebulosus` | 2 |
| Fish fry | `fish fry` | 1 |
| Fish eggs | `fish eggs` | 1 |
| *Leptodora* | `Leptodora kindtii` | 1 |
| *Asplanchna* | `Asplanchna sp.` | 1 |
| Copepod nauplii | `copepod nauplii` | 1 |
| Calanoid copepods | `Epishura lacustris`, `Diaptomus minutus` | 2 |
| Cyclopoid copepods | `C. vernalis`, `Mesocyclops edax`, `Tropocyclops parsinus` | 3 |
| *Daphnia* | `D. catawba`, `D. dubia`, `D. longiremis`, `D. retrocurva` | 4 |
| Small cladocerans | `Bosmina longirsotris`, `Diaphanosoma birgei`, `Holopedium gibberum` | 3 |
| Microphagous rotifers | `Kelicottia bostoniensis`, `K. longispina`, `Keratella cochlearis`, `K. crassa`, `K. taurocephala`, `T. multicrinis`, `Gastropus stylifer`, `Polyarthra euryptera`, `P. remata`, `P. vulgaris`, `Conochiloides dossuarius`, `C. unicornis`, `Colletheca mutabilis` | 13 |
| Cryptomonads & nanoflagellates | `Cryptomonas ovata`, `C. erosa`, `nanoflagellates` | 3 |
| Dinoflagellates | `Gymnodinium palustre`, `P. inconspicuum`, `P. wisconsinense` | 3 |
| Desmids | `Cosmarium sp.`, `Staurastrum sp.`, `Spondylosium planum` | 3 |
| Diatoms | `Cyclotella glomerata`, `Cyclotella sp.`, `Melosira sp.`, `Rhizosolenia eriensis`, `Tabellaria fenestrata` | 5 |
| Green algae | `Ankistrodesmus falcatus`, `Botryococcus braunii`, `C. crucifera`, `C. rectangularis`, `C. tetrapaedia`, `Crucigenia quadrata`, `Dictyosphaerium pulchellum`, `Elakatrothrix gelatinosa`, `Oocyctis sp.`, `Pediastrum tetras`, `S. quadricauda`, `Schroederia setigera`, `Sphaerocystis schroeteri`, `Tetraedrom minimum` | 14 |
| Chrysophytes | `Chrysosphaerella longispina`, `D. sertularia`, `Dinobryon bavaricum`, `M. sp.` | 4 |
| Cyanobacteria | `Anacystis incerta`, `Aphanocapsa sp.`, `Aphanothece sp.`, `Chroococcus limneticus`, `Merismopedia tenuissima` | 5 |
| Benthic detritus | `benthic detritus` | 1 |

**Lossless vs union-pooled pools:** benthic fish, cyclopoid copepods, *Daphnia*, and microphagous rotifers are each **single trophic species in the source** (identical member prey+predator sets) → pooling them loses **0** cross-pool links. Union pooling in **small cladocerans** (*Holopedium* 33 phytoplankton prey vs *Bosmina*/*Diaphanosoma* 3 microphagous prey) and **calanoid copepods** (*Epischura* raptorial 18-prey diet vs *Diaptomus* 33-prey herbivorous diet) merges distinct diets — disclose union-of-links rule in aggregation statements.

### Alternative: source trophic-species collapse (no manual guild choices)
Collapsing on identical (prey set, predator set) gives **25 trophic species / 104 non-self links (107 incl. 3 self-loops)** — fits the 15–25 gate at the exact 25-node ceiling, is lossless by definition, and is the published compilation structure. Caveat: several trophic-species labels are broad taxon bundles (e.g. the 27-taxon 6-pred phytoplankton group spanning green algae/diatoms/cyanobacteria/chrysophytes) — Stage 1's 24 named guild pools are more legible, so 24 pools is recommended; either is valid.

### Trophic levels & cascade notes for Stage 3
- **9 basal pools** (0 outgoing links after self-loop omission): the 7 plankton pools (`Cryptomonads & nanoflagellates`, `Dinoflagellates`, `Desmids`, `Diatoms`, `Green algae`, `Chrysophytes`, `Cyanobacteria`) plus `Benthic detritus` and `Fish eggs` (both have 0 outgoing links — disclose fish eggs treated as a non-feeding resource compartment, TL 1 by recursion, biologically animal eggs).
- **Mutual predation in source (real, not a pooling artifact):** all 3 cyclopoids eat `Leptodora kindtii` AND *Leptodora* eats all 3 cyclopoids (6 predation links verified). Keep the cycle; naive recursion without self-loops still loops on a self-loop if un-omitted — after omitting self-loops, simple prey-mean fixed-point iteration converges in 15 iterations to brook trout **TL 3.94** (apex), common shiner 3.09, pumpkinseed 3.28, golden shiner 3.36, creek chub 2.99, fish fry 2.90, *Leptodora* 3.01, cyclopoids 3.05 (**1 TL inversion**: cyclopoids 3.05 > *Leptodora* 3.01 — disclose). Also check vertical layout handles this inversion cleanly.
- **Cascade realism:** under starve-when-all-prey-gone on the 24-pool web, single-node removals yield: Daphnia → 0 secondary extinctions; brook trout → 0 (top predator, eats 6 fish/fish pools + fish fry); cryptomonads+nanoflagellates → 2 secondary extinctions (copepod nauplii, microphagous rotifers). Removing cryptomonads and/or *Daphnia* is not a flagship-collapse story — consistent with Tier 2 backlog (score 8).
- **Map pin:** `lat: 43.6`, `lng: -74.6625` (Mangal `geom`, lon-first array `[−74.6625, 43.6]`). Sampling date **1984-06-01**; data published in Havens (1992), *Science* 257:1107–1109 (links literature-assigned). Duplicate/alternates: 49 other Adirondack Havens lake webs are **already ledgered** as `adirondack-havens-lake-webs` (appendix, `researched/us-northeast-inland.md`) — do not double-count or re-sweep them under this id.

## Missed-candidate pointers

**None.** The 49 companion Adirondack lake webs in Mangal 1216–1265 were already identified and ledgered by Agent A's earlier sweep (`adirondack-havens-lake-webs`, appendix alternates); Netzschleuder has no Bridge Brook/Havens entry under those names (checked `/api/nets`), so Mangal 1222 is the canonical machine-readable copy.
