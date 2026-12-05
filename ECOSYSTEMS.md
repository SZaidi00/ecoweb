# Ecosystem Research Strategy — Food Web Explorer

**Purpose of this document:** Give an agent (human or AI) everything needed to (a) assess the current state of the Food Web Explorer repo, and (b) conduct systematic, repeatable research to find future ecosystems worth adding.

**How to use:** Read Section 1 for project context. For each new region/biome you research, follow the methodology in Section 4 using the template in Section 5. Record findings in the candidate table format in Section 7. Submit additions as a PR against this file or a follow-up `researched/region-*.md`.

---

## 1. Project Context

### What this product is
Food Web Explorer is an open-source interactive atlas of **real, published food webs**. A general audience browses ecosystems on a world map, clicks a species to see its dependencies (what it eats, what eats it), and simulates removing a species to watch effects cascade through the web. Positioning: "interactive documentary of ecosystems" — not a network-analysis tool, not a classroom worksheet.

### Current content (as of this writing)
| Web | Biome | Continent | Provenance | Data type |
|---|---|---|---|---|
| Prince William Sound, Alaska | Marine | N. America | Empirical (foodwebviz / Web of Life) | Weighted flows |
| Serengeti, Tanzania | Grassland | Africa | Empirical (de Visser et al. 2011) | Qualitative |
| Chesapeake Bay, USA | Estuary | N. America | Empirical (NOAA CBFEM Ecopath model) | Weighted diet %s |
| Little Rock Lake, Wisconsin | Freshwater lake | N. America | Empirical (Martinez 1991) | Qualitative |
| Weddell Sea, Antarctica | Polar marine | Antarctica | Composite (Jacob et al. 2011) | Mostly qualitative |
| Tapajós River, Brazil (lower, Santarém reach) | Freshwater river/floodplain | S. America | Empirical (Capitani et al. 2021, Ecopath model) | Weighted diet fractions |

### Design and data constraints (these define what counts as a valid web)

1. **15–25 nodes, hard ceiling.** Enforced by the data validator. Raw webs with more taxa must be aggregated into trophic/functional groups.
2. **Trophic-level vertical layout.** Producers bottom, apex predators top. Webs must have a coherent trophic structure (weeds out purely topological webs with no level info).
3. **The salmon rule (the single most important principle):** node granularity = whatever the source study measured. We never split a pooled group without sourced diet data, and never invent edge weights. Every non-species node carries an explicit aggregation statement. Node kinds: `functional-group` | `species` | `life-stage-group`.
4. **Edges carry `weight` (share of predator's diet, 0–1) or `qualitative: true`.** Qualitative is legitimate and common; the renderer shows dashed edges with a legend entry.
5. **Provenance badges:** `empirical` (single published dataset) or `composite` (assembled from diet literature; must be labeled and explained). Full citation required per web, plus lat/lng for the map.
6. **Honesty rules:** no fabricated data, ever. If a source is inaccessible, STOP and flag — never reconstruct links from memory or secondary summaries. Sources must be peer-reviewed papers, agency reports, or established open databases.
7. **Aesthetics matter:** webs with an iconic flagship story (krill in Antarctica, sea otters in kelp forests, lions in Serengeti) rank higher because the cascade simulation is the product's hero moment. A web where removing one node causes an interesting ripple beats a bigger, flatter web.

### What "done" looks like per web
One JSON in `data/webs/` passing `validate:data` (≤25 nodes, no dangling refs, citations present, aggregation statements on non-species nodes), layout hints curated, registered in `data/webs/index.json`, appearing as a pin on the map, and listed on the About page Sources panel.

---

## 2. Current Landscape (why this gap exists)

The product occupies deliberate white space: educational tools (Gizmos, KiwiBee) are interactive but fake and tiny; research tools (foodwebviz, BEFANA) are real but require Python; data platforms (Web of Life, GloBI, Mangal) hold hundreds of real webs but with utilitarian expert interfaces. **Our competitive moat is curation: taking published webs and making them legible, honest, and explorable.** That means the limiting resource for growth is not engineering — it is finding webs that (a) exist in publishable form, (b) can be aggregated to ≤25 nodes without destroying their story, and (c) add geographic/biome diversity.

**Known data biases to plan around:**
- Aquatic systems (marine, freshwater) are massively over-represented in open food-web data. Terrestrial webs exist but skew qualitative.
- Tropical webs are under-published relative to their biodiversity — expect thin pickings in rainforest and coral reef categories and plan aggregation accordingly.
- Many classic webs (Ythan Estuary, Bridge Brook Lake, St. Martin Island, Benguela) are small enough to use nearly raw.

---

## 3. Source Databases Inventory (search these, in this order)

| Source | What it holds | Access | Notes |
|---|---|---|---|
| **Web of Life** (web-of-life.es) | Hundreds of ecological networks: food webs, pollination, seed dispersal, host-parasite | Free web UI + downloads | Filter by interaction type "food web". Great starting point; each web has a primary citation. |
| **GloBI** (globalbioticinteractions.org) | Species-interaction records aggregated from open datasets; API + explorers | Free API | Best for verifying/cross-checking individual feeding links. Also indexes GoMexSI (Gulf of Mexico) and Mangal. |
| **Mangal** (mangal.io) | Ecological network database with an API | Free API | Good programmatic search by ecosystem type. |
| **Netzschleuder** (networks.skewed.de) | Network science repository incl. famous food webs (Little Rock Lake, Ythan, etc.) | Free downloads | Standard formats; check each entry's citation. |
| **Ecopath with Ecosim models** | Weighted ecosystem models with diet matrices (Chesapeake, many others) | Publications + some model repos (ecopath.org) | The single best source of *weighted* webs. Any published Ecopath model ≥20 groups is a strong candidate. |
| **Primary literature** | J. Anim. Ecol., Ecological Monographs, Oecologia, Food Webs, Advances in Ecological Research | Publisher sites, author sites, supplementary appendices | Often the only route to terrestrial webs. Appendices S1–S4 style link matrices are gold. |
| **figshare / Zenodo / Dryad** | Dataset deposits accompanying papers | Free | Search "food web" + ecosystem name. Frequently contains the machine-readable link matrix the paper used. |

**Search hygiene:** always end at a citable primary source. Database entries are pointers, not citations.

---

## 4. Research Methodology (repeatable per region/biome)

0. **Size the region first.** One sweep = one sub-region = one file. If the target is a continent or any area much larger than the already-implemented webs, don't sweep it whole: propose a split into sub-regions comparable in scope to existing implemented webs (e.g. "North America" → Pacific coast, Great Plains interior, Mexico & Mesoamerica, Atlantic & Gulf estuaries, Boreal forest & Canadian Shield) and get the split approved before sweeping. Record agreed boundaries in the sweep file's scope note so later sweeps don't overlap.
1. **Sweep the databases** (Section 3) for the target region/biome. Query patterns: "food web" + region/ecosystem name; Ecopath + ecosystem; "trophic network" + biome.
2. **Screen candidates against the inclusion criteria** (Section 5). Reject early — don't dig into a web that can't work.
3. **Verify accessibility:** the node list and link matrix (or diet matrix, for Ecopath models) must be obtainable — paper appendix, supplementary, repository deposit, or database download. If not obtainable → status `inaccessible`, note what's missing, stop.
4. **Sketch the aggregation plan:** list the candidate's raw node count and a plausible ≤25-node grouping. If you can't imagine the aggregation without destroying the web's story (e.g. a coral reef with 400 fish species and no natural groupings), mark `high-curation-risk` and move on.
5. **Score and rank** per the rubric in Section 5. Tier 1 = build next; Tier 2 = backlog; Appendix = recorded but not planned.
6. **Write up** using the template in Section 6. One file per region/biome: `researched/<region>.md`.
7. **Human review checkpoint** before any curation begins (per the repo's phase protocol).

---

## 5. Inclusion Criteria & Scoring Rubric

**Hard gates (all must be yes):**
- [ ] Published and citable (peer-reviewed paper, agency report, or established database entry with primary citation)
- [ ] Node/edge data actually obtainable (verified, not assumed)
- [ ] Plausible aggregation to 15–25 nodes
- [ ] Has a trophic structure usable in a vertical layout
- [ ] Biome not already saturated (aim for ≤3 webs per biome until all biomes have ≥2)

**Scoring rubric (1–3 each; higher is better):**

| Criterion | What earns 3 |
|---|---|
| **Data quality** | Weighted diet/flow data documented; or exceptionally clean qualitative matrix |
| **Story potential** | Removing 1–2 nodes produces a dramatic, explainable cascade; flagship/keystone species present |
| **Geographic coverage** | Fills an empty region/biome on the map; not another north-temperate aquatic web |
| **Aggregation cost** | Usable raw (≤30 nodes) or natural functional groups exist in the source |
| **Audience recognition** | Ecosystem people have heard of: Great Barrier Reef, Amazon, Yellowstone |

**Tiers:** 12–15 = Tier 1 (build next) · 8–11 = Tier 2 (backlog) · ≤7 or any hard-gate fail = Appendix only.

---

## 6. Worked Example — Research Template

*This example is real and already executed — use it as the format standard.*

### Region: North America — Estuarine & Coastal
**Researched:** 2026-09 · **Status:** complete (1 web shipped, 1 candidate backlog)

**Sweep log:**
- Web of Life: filtered "food web", searched "estuary", "bay", "marsh" → 11 hits.
- Ecopath publications: searched "estuarine Ecopath" → 4 models with diet matrices.
- Primary literature: searched "salt marsh food web" trophic → 3 papers, 1 with appendix matrix.

**Candidate: Chesapeake Bay (shipped ✅)**
- Source: NOAA Technical Memorandum, "Fisheries Ecosystem Model of the Chesapeake Bay" (Ecopath; 45 functional groups, documented diet compositions).
- Access: verified — model report with per-group diet appendix.
- Aggregation plan: 45 → 22 groups (merge forage fish guilds, split microbes/detritus per model structure).
- Scores: Data quality 3 (weighted diet %) · Story 3 (menhaden bottleneck — classic "most important fish in the sea" cascade) · Geography 2 (N. America already has PWS, but estuary biome new) · Aggregation cost 2 (group merges nontrivial) · Recognition 3. **Total 13 → Tier 1 → shipped.**

**Candidate: Ythan Estuary, Scotland (backlog — recorded for Europe sweep)**
- Source: classic published web (~92 taxa, multiple follow-up papers), downloadable via Netzschleuder.
- Note: very low aggregation cost; strong story (tern declines). Europe coverage currently zero.

**Rejected in sweep:**
- *Gulf of Mexico (GoMexSI)* — data excellent but web too large for 25-node story without arbitrary picking; revisit as composite later.
- *Various marsh webs (qualitative only, <12 nodes)* — fails minimum richness for a satisfying cascade.

---

## 7. Candidate List Format

For every candidate, record:

```markdown
### <Ecosystem name>, <Location>
- **Biome / Region:** · **Lat/Lng (approx):**
- **Source:** <full citation + DOI/URL>
- **Data access:** <where the matrix lives — appendix/figure/file; VERIFIED or ASSUMED>
- **Raw size:** N taxa / M links · **Aggregation plan:** → ~K nodes (one line)
- **Data type:** weighted | qualitative | mixed
- **Provenance:** empirical | composite
- **Scores:** data _ · story _ · geography _ · cost _ · recognition _ = **total**
- **Tier:** 1 / 2 / appendix · **Notes:** <story hook, risks, dependencies>
```

---

## 8. Initial Candidate Shortlist (from prior research — verify before building)

*These are starting leads, pre-screened but not fully verified. Re-run Section 4 steps 3–5 on each before committing.*

### Tier 1 leads
| Ecosystem | Biome | Why | First source to check |
|---|---|---|---|
| **Ythan Estuary, Scotland** | Estuary/coastal | Tiny raw web, famous tern-decline story, Europe = empty on map | Netzschleuder entry + Hall & Raffaelli papers |
| **Bridge Brook Lake, NY** | Freshwater lake | Classic lake web, moderate size, good complement to Little Rock | Web of Life / Martinez-era datasets |
| **Benguela Current, Namibia** | Marine upwelling | Ecopath model w/ weights; Africa marine = empty; dramatic sardine-anchovy story | Shannon et al. Ecopath papers |
| **Yellowstone (terrestrial)** | Temperate forest/grassland | Huge audience draw; must assemble as labeled composite from diet literature | Primary literature sweep; expect composite badge |

### Tier 2 leads
| Ecosystem | Biome | Note |
|---|---|---|
| St. Martin Island, Caribbean | Marine island | Small, classic, tropical marine |
| Sanak intertidal, Alaska | Intertidal | Interesting nearshore story, N. America though |
| Barents Sea | Marine | Ecopath model, weights; polar-adjacent |
| Takapoto atoll lagoon | Coral reef | Tropical marine gap; expect high curation risk |
| Cattle grazing web, Wyoming | Grassland | Terrestrial, tiny, classic — good quick win |
| Skipwith Pond, England | Freshwater | Classic pond web, Europe coverage |
| New Zealand stream webs | Freshwater | Southern hemisphere gap |

### Deliberately out of scope (recorded for completeness)
- Raw GloBI/Mangal mega-webs (100+ species) — fail the ≤25-node gate unless a curated composite is explicitly scoped.
- Pollination / host-parasite networks — different product surface; schema supports them but UI doesn't yet.

---

## 9. Known Gaps to Prioritize in Future Sweeps

1. **Tropical terrestrial** (rainforest) — thinnest published-web coverage; likely composite-only; high audience value.
2. **Coral reefs** — iconic, data messy; aggregation to fish guilds is the only viable path.
3. **Southern hemisphere broadly** — Australia, S. America, S. Africa webs are scarce in the classic canon; check Mangal and regional journals first.
4. **Desert** — no obvious classic web; expect to build a composite from diet studies or leave "Coming soon."
5. **Deep sea / hydrothermal vents** — exciting story, very sparse resolved food webs; treat as research bonus, not pipeline blocker.
6. **N. America interior** — approved 2026-11 for gap-fill sub-region sweeps (the original single-file N. America sweep was coasts-only): Great Plains interior (done → `researched/north-america-great-plains.md`); Mexico & Mesoamerica; Atlantic & Gulf estuaries; Boreal forest & Canadian Shield (pending). Boundaries: coasts & iconic inland stay in `researched/north-america.md`; tundra → tundra-boreal; sub-Arctic seas → arctic-marine; deserts → desert; Caribbean reefs → coral-reefs.

---

## 10. Definition of Done for a Research Sweep

- [ ] All databases in Section 3 swept with logged queries
- [ ] Every candidate screened against hard gates; rejects recorded with reason
- [ ] Tier 1 candidates fully verified (matrix actually obtained, not assumed)
- [ ] Candidate list written in Section 7 format
- [ ] Human review checkpoint passed; Tier 1 list approved for curation
- [ ] PR submitted adding `researched/<region>.md` and updating this file's shortlist
- [ ] Verdict recorded: candidates tiered, or a nothing-buildable sweep parked in `researched/notbuildable/` with ledger paths updated

---

## 11. Sweep Ledger

*One row per candidate, updated stage by stage. Stage 1 (research) writes `researched` + the research file; later stages own `verified` / `implemented`. Research files live in `researched/`, one per sub-region (see the region-sizing rule in Section 4); sweeps that found nothing buildable are parked in `researched/notbuildable/` so they aren't re-swept (re-sweep only on explicit user request). Stage 2 moves the consumed research file to `verified/<region>-research.md` when it finishes a region, so `researched/` always shows only the pending-verification queue. When every candidate of a region has reached `implemented`, Stage 3 archives both files to `implemented/researched/<region>.md` and `implemented/verified/<region>.md` and updates the paths in this table.*

| Candidate | Region | Tier | Researched | Verified | Implemented |
|---|---|---|---|---|---|
| tapajos-river | South America — Amazon river/floodplain | 1 | researched — verified/south-america-research.md | verified — verified/south-america.md (matrix: Springer ESM docx, 35 groups) | implemented — data/webs/tapajos-river.json (24 nodes, weighted) |
| san-jorge-gulf | South America — Patagonian marine | 1 | researched — verified/south-america-research.md | verified — verified/south-america.md (matrix: GitHub EcoComplex/NetworkGolfoSanJorge + Zenodo) | — |
| balbina-forest-islands | South America — Amazon rainforest (terrestrial) | 1 (high-curation-risk) | researched — verified/south-america-research.md | rejected (provenance) — verified/south-america.md (model-inferred links; revisit only if a `modeled` badge is added) | — |
| pantanal-oxbow-lakes | South America — Pantanal wetland lakes | 1 | researched — verified/south-america-research.md | verified — verified/south-america.md (matrix: open Annex A docx, 38–39 compartments) | — |
| upper-parana-floodplain | South America — Paraná river/reservoir | 2 | researched — verified/south-america-research.md | verified (spot check) — verified/south-america.md (diet table in open SciELO PDF) | — |
| strait-of-magellan | South America — sub-Antarctic channel | appendix | researched — verified/south-america-research.md | confirmed (record only) — verified/south-america.md (preprint live, 139 trophic species) | — |
| xisha-islands | Coral reefs — South China Sea | 1 | researched — verified/coral-reefs-research.md | rejected (access) — verified/coral-reefs.md (no supplementary exists; diet matrix never published; revisit only if authors deposit the EwE model) | — |
| uvea-atoll | Coral reefs — New Caledonia lagoon | 1 | researched — verified/coral-reefs-research.md | verified — verified/coral-reefs.md (matrix: open PDF Appendix B, 25×25 diet matrix, 25 groups) | implemented — data/webs/marine/uvea-atoll.json (25 nodes, 93 weighted edges; 1:1 with source groups, no aggregation; diagonal self-loops + Import row omitted as printed non-edges) |
| french-frigate-shoals | Coral reefs — NW Hawaiian Islands | 1 | researched — verified/coral-reefs-research.md | verified — verified/coral-reefs.md (matrix: Table 1 in open PDF, 15 groups, weighted diet %) | — |
| la-parguera | Coral reefs — Caribbean (Puerto Rico) | 1 | researched — verified/coral-reefs-research.md | rejected (access) — verified/coral-reefs.md (Tables A7/A8 verified to exist but walled: BioOne bot-block / UPR login) | — |
| banco-chinchorro | Coral reefs — Caribbean (Mexico) | 1 | researched — verified/coral-reefs-research.md | rejected (access) — verified/coral-reefs.md (electronic appendices D–G verified real but unobtainable; publisher supplement link dead) | — |
| la-parguera (blocked) | Coral reefs — Caribbean (Puerto Rico) | 1 | — | blocked — revisit with BioOne/library access: appendix Tables A7/A8 at DOI 10.18475/cjos.v45i2.a17 | — |
| banco-chinchorro (blocked) | Coral reefs — Caribbean (Mexico) | 1 | — | blocked — revisit via author request (rzf39259@cucba.udg.mx) or if akjournals restores supplement hosting: App. D Tables D3–D7 | — |
| global-reef-fish-webs | Coral reefs — six regions (Pozas-Schacre 2021) | 2 | researched — verified/coral-reefs-research.md | verified (spot check) — verified/coral-reefs.md (Zenodo 5341340 downloaded & parsed; per-region links corrected 491–883) | — |
| west-hawaii-reefs | Coral reefs — Hawai'i | 2 | researched — verified/coral-reefs-research.md | verified (spot check) — verified/coral-reefs.md (Dryad 4sh45 EcopathInputData.xlsx contains diet matrix per manifest; promotes to Tier 1 — open xlsx before building) | — |
| danajon-reef | Coral reefs — Philippines | 2 | researched — verified/coral-reefs-research.md | verified (spot check) — verified/coral-reefs.md (DOI 10.1016/j.jmarsys.2014.05.014; EcoBase model 711: 37 groups + 17 fleets; matrix unopened — paywalled) | — |
| opitz-caribbean-reef | Coral reefs — Caribbean (regional synthesis) | 2 | researched — verified/coral-reefs-research.md | verified (spot check) — verified/coral-reefs.md (Dryad 1mv20r6 matrix parsed: 249×249 binary, 3,313 links) | — |
| moorea-metabarcoding | Coral reefs — French Polynesia | 2 (high-curation-risk) | researched — verified/coral-reefs-research.md | verified (spot check) — verified/coral-reefs.md (Dryad t7pd371 otu_table.csv; 22 spp × 4,341 OTUs exact) | — |
| roopnarine-greater-antilles | Coral reefs — Caribbean (Cayman/Cuba/Jamaica) | 2 | researched — verified/coral-reefs-research.md | verified (spot check) — verified/coral-reefs.md (Dryad c213h: 3× 265×265 matrices + guild key; Mangal 180 mirror) | — |
| moorea-tiahura | Coral reefs — French Polynesia | appendix | researched — verified/coral-reefs-research.md | confirmed (record only) — verified/coral-reefs.md (citation exact; paywalled) | — |
| gbr-gribble-models | Coral reefs — Great Barrier Reef | appendix | researched — verified/coral-reefs-research.md | confirmed (record only) — verified/coral-reefs.md (citations completed; diet matrix in no open document) | — |
| st-martin-island | Coral reefs — Caribbean (classic) | appendix (inaccessible) | researched — verified/coral-reefs-research.md | confirmed (record only; inaccessible) — verified/coral-reefs.md (Ecology 74(4):1216–1233, 44-species island web; absence re-verified) | — |
| takapoto-planktonic | Coral reefs — French Polynesia (planktonic only) | appendix | researched — verified/coral-reefs-research.md | confirmed (record only) — verified/coral-reefs.md (NetIndices Takapoto verified; 2001 ALR companion citation corrected to Niquil et al.) | — |
| caffee-wio-reef | Coral reefs — Western Indian Ocean | appendix | researched — verified/coral-reefs-research.md | confirmed (record only) — verified/coral-reefs.md (Ecol. Modelling 263:326–348; 27 groups; suppl. Table s.1) | — |
| coachella-valley | Desert — Sonoran (Coachella Valley, USA) | 1 | researched — verified/desert-research.md | rejected (access) — verified/desert.md (S=29/L=262/C=0.312 verbatim in Camacho 2007 + Williams & Martinez 2008, but matrix unobtainable: Dunne 2008 supp has NO modern-web matrices; absent from WoL/Netzschleuder/Mangal/Dryad/Zenodo/GitHub; NCEAS DB defunct; Polis 1991 paywalled 10.1086/285208) | — |
| coachella-valley (blocked) | Desert — Sonoran (Coachella Valley, USA) | 1 | — | blocked — revisit with library access to Polis 1991 (Am. Nat. 138:123–155, JSTOR 2462536; reprinted in Foundations of Ecology II) or request NCEAS-era trophic-species compilation from Dunne/Williams/Martinez labs; transcription carries salmon-rule risk | — |
| namib-fog-oasis | Desert — Namib dunes, Namibia | 1 | researched — verified/desert-research.md | verified — verified/desert.md (matrix: Tables 1–4 in-article, Gan et al. 2024 Sci. Rep. 14:13334, PMC11164947; 15 isotope taxa + belowground nematode chain + 4 vertebrate predators via refs; weights = published simmr estimates) | implemented — data/webs/desert/namib-fog-oasis.json (25 nodes, weighted + qualitative) |
| gulf-of-california-islands | Desert — Gulf of California islands, Mexico | 2 (high-curation-risk) | researched — verified/desert-research.md | verified (spot check; corrected) — verified/desert.md (PNAS 92:4382–4386 verbatim, PMC41948; AmNat corrected to 147:396–423, DOI 10.1086/285858 — "813–832" belonged to Polis & Strong 1996; no matrix — composite-only) | — |
| lake-eyre-springs | Desert — Lake Eyre Basin springs, Australia | 2 | researched — verified/desert-research.md | verified (spot check) — verified/desert.md (Moran, Wong & Thompson 2019 Ecol. Evol. 9:11464–11475, PMC6802011 + Dryad 10.5061/dryad.j18jt4n; no link matrix — composite-leaning holds) | implemented — data/webs/desert/freeling-springs.json (17 nodes, 48 edges all qualitative; empirical badge — single study; scoped to Freeling Springs, the source's richest spring, because cross-site isotope baselines rule out pooling; edges implement the source's own functional-feeding-group + two-guild framework from its Table 2/Dryad sheets, goby→snail links gut-content-documented) |
| australian-brown-web | Desert — arid South Australia (Boolcoomatta) | 2 (high-curation-risk) | researched — verified/desert-research.md | verified (spot check; corrected) — verified/desert.md (Wijas, Finlayson & Letnic, Ecosystems 26:969–982, DOI 10.1007/s10021-022-00810-4; no interaction table — composite path confirmed) | — |
| welwitschia-web | Desert — Namib (Welwitschia) | appendix | researched — verified/desert-research.md | confirmed (record only) — verified/desert.md (Dobson, Hutchinson & Batterman 2023, Front. Ecol. Evol. 11:1253084; co-authors added) | — |
| east-pacific-rise-vent | Deep sea — East Pacific Rise hydrothermal vents (9°50′N) | 1 | researched — verified/deep-sea-research.md | rejected (source mismatch) — verified/deep-sea.md (Bergquist et al. 2007 MEPS 330:49-65 is real but is a Juan de Fuca Ridge Main Endeavour Field *Ridgeia* web, not EPR 9°50′N; in-article food-web figure + community/isotope tables; full text via ResearchGate/academia.edu author manuscripts) | — |
| menez-gwen-vent | Deep sea — Mid-Atlantic Ridge hydrothermal vent (Azores) | 1 | researched — verified/deep-sea-research.md | rejected (richness gate) — verified/deep-sea.md (matrix: ITOPF MODELRISK 2023 report Table 6 diet DC + Table 9 params, open PDF; but only 8 functional groups — fails 15–25 gate; mussels not preyed on in-model) | — |
| east-scotia-ridge-vents | Deep sea — Southern Ocean hydrothermal vents (E2/E9) | 1 | researched — verified/deep-sea-research.md | verified — verified/deep-sea.md (OA article: Table 3 per-species δ13C/δ15N/δ34S; 11/10/7 species verbatim; links via Marsh et al. 2012 observations + isotope evidence; no in-paper matrix — per-link ESR-only assembly) | — |
| guaymas-basin-vents-seeps | Deep sea — Gulf of California vents & seeps | 2 (high-curation-risk) | researched — verified/deep-sea-research.md | verified (spot check) — verified/deep-sea.md (PMC5040445: 501 specimens/70 taxa, 5 seep + 4 vent assemblages verbatim; S1 Table per-taxon isotopes + Table 4 inferred interactions) | — |
| gom-seep-macrobenthos | Deep sea — Gulf of Mexico cold seeps | 2 (high-curation-risk) | researched — verified/deep-sea-research.md | verified (spot check) — verified/deep-sea.md (DSR II 57(21-23):1972-1981 exact; Beggiatoa 60–100% verbatim; expanded version open in USGS OFR 2012-1032) | — |
| mar-azores-vent-complexity | Deep sea — Azores triple-junction vents | appendix (inaccessible) | researched — verified/deep-sea-research.md | confirmed (record only) — verified/deep-sea.md | — |
| hadal-trench-megafauna | Deep sea — Mariana & Kermadec trenches | appendix (inaccessible) | researched — verified/deep-sea-research.md | confirmed (record only; corrected) — verified/deep-sea.md (real paper = Tokuda et al. 2020 DSR I 164:103360, OA; Stage-1 DOI …103300 resolves to an unrelated turbidity paper) | — |
| axial-volcano-vents | Deep sea — Juan de Fuca Ridge (NE Pacific) | appendix (inaccessible) | researched — verified/deep-sea-research.md | confirmed (record only) — verified/deep-sea.md | — |
| east-pacific-rise-vent (blocked) | Deep sea — Juan de Fuca Ridge Main Endeavour Field (re-scope) | — | — | blocked — revisit as JdFR Main Endeavour Field: Bergquist et al. 2007 MEPS 330:49-65 (doi:10.3354/meps330049; full text via ResearchGate; in-article "Local food web" figure + enumerated community + isotope tables); for EPR 9°50′N proper see Micheli et al. 2002 Ecol. Monogr. 72(3):365-382 (missed-candidate pointer) | — |
| el-verde-rainforest | Tropical terrestrial — Puerto Rico rainforest (Luquillo) | 1 | researched — researched/tropical-terrestrial.md | — | — |
| sumatra-rainforest-energy-web | Tropical terrestrial — Sumatra lowland rainforest (Jambi) | 1 | researched — researched/tropical-terrestrial.md | — | — |
| bci-seed-predators | Tropical terrestrial — Panama (Barro Colorado Island) | 2 | researched — researched/tropical-terrestrial.md | — | — |
| team-tropical-mammal-webs | Tropical terrestrial — 15 forests, pan-tropical | 2 (high-curation-risk) | researched — researched/tropical-terrestrial.md | — | — |
| el-yunque-understory-web | Tropical terrestrial — Puerto Rico (experimental understory) | 2 | researched — researched/tropical-terrestrial.md | — | — |
| atlantic-rainforest-streams | Tropical terrestrial — Atlantic Forest streams, Brazil | appendix (biome-saturation gate) | researched — researched/tropical-terrestrial.md | — | — |
| amazon-vertebrate-metaweb | Tropical terrestrial — pan-Amazon | appendix (preprint/model-inferred) | researched — researched/tropical-terrestrial.md | — | — |
| bylot-island-tundra | Tundra & boreal — High Arctic tundra (Nunavut, Canada) | 1 | researched — researched/tundra-boreal.md | — | — |
| zackenberg-arctic-web | Tundra & boreal — High Arctic tundra (NE Greenland) | 1 | researched — researched/tundra-boreal.md | — | — |
| bear-island-bjornoya | Tundra & boreal — High Arctic island tundra (Svalbard, Norway) | 1 | researched — researched/tundra-boreal.md | — | — |
| kluane-boreal-forest | Tundra & boreal — boreal forest (Yukon, Canada) | 1 | researched — researched/tundra-boreal.md | — | — |
| varanger-peninsula-coat | Tundra & boreal — sub-Arctic tundra (Norway) | 2 | researched — researched/tundra-boreal.md | — | — |
| barrow-ibp-tundra | Tundra & boreal — coastal tundra (Alaska, USA) | 2 | researched — researched/tundra-boreal.md | — | — |
| svalbard-metaweb | Tundra & boreal — Svalbard archipelago | 2 (high-curation-risk) | researched — researched/tundra-boreal.md | — | — |
| krebs-canadian-arctic-17-sites | Tundra & boreal — pan-Canadian Arctic | appendix | researched — researched/tundra-boreal.md | — | — |
| kevo-mountain-birch | Tundra & boreal — sub-Arctic birch forest (N. Finland) | appendix | researched — researched/tundra-boreal.md | — | — |
| ythan-estuary | Europe — Scottish estuary/coastal | 1 | researched — verified/europe-research.md | verified (corrected) — verified/europe.md (DOI → 10.2307/5416; 83/395 = conservative version, published web 92/421; matrix: cheddar R pkg `YthanEstuary`; Netzschleuder claim dead) | — |
| celtic-sea-shelf | Europe — NE Atlantic shelf sea (Ecopath) | 1 | researched — verified/europe-research.md | verified (corrected) — verified/europe.md (first author Hernvann, not Bentley; 50 groups verbatim; diet matrix in Suppl. App. SB; six 5-yr snapshots 1985–2016 confirmed) | — |
| baltic-sea-ecopath | Europe — brackish shelf sea (Ecopath) | 1 | researched — verified/europe-research.md | verified (corrected) — verified/europe.md (review = Korpinen et al. 2022; ICES CM 2010/L:03 = Fennel NPZD, not a matrix; pinned: Tomczak et al. 2012 Ecol. Model. 230:123–147 + WGSAM 2016 Annex 3 open via archimer — matrix-file gate for Stage 3) | — |
| scotch-broom-silwood | Europe — English terrestrial (Silwood Park) | 2 | researched — verified/europe-research.md | verified — verified/europe.md (154 taxa/370 links/82 trophic species verbatim; Appendix I in open Cohen-lab PDF) | — |
| silwood-grassland | Europe — English grassland | 2 | researched — verified/europe-research.md | verified (citation-level) — verified/europe.md (Ecology 80(3):1044–1055 exact; 61/97 size claim unverified — confirm at Stage 3; Netzschleuder `grassland_web` is Dawah et al. 1995, not this web) | — |
| lough-hyne | Europe — Irish marine lough | 2 | researched — verified/europe-research.md | verified — verified/europe.md (GATEWAy v1.0 CC BY, iDiv 10.25829/idiv.283-3-756 + Netzschleuder `gateway_foodwebs` mirror; 5 modules; composite) | — |
| skipwith-pond | Europe — English pond | appendix (biome-saturation gate) | researched — verified/europe-research.md | confirmed (record only) — verified/europe.md (Oikos 55:299–311, DOI 10.2307/3565588; cheddar `SkipwithPond`) | — |
| broadstone-stream | Europe — English acid stream | appendix (biome-saturation gate) | researched — verified/europe-research.md | confirmed (record only) — verified/europe.md (Woodward & Hildrew 2001 JAE 70(2):273–288 exact; Hildrew et al. 1985 Ecol. Entomol. 10:403–413 exact) | — |
| loch-leven | Europe — Scottish lake | appendix (biome-saturation gate) | researched — verified/europe-research.md | confirmed (record only) — verified/europe.md (Huxham, Raffaelli & Pike 1995 JAE 64(2):168–176 exact) | — |
| irish-sea-ecopath | Europe — Irish Sea | appendix (access unclear) | researched — verified/europe-research.md | confirmed (record only; corrected) — verified/europe.md (source = Bentley et al. 2019 SAMS reports 296/297, not a UHI PhD thesis) | — |
| hauraki-gulf | Australia & Oceania — NZ coastal marine | 1 | researched — verified/australia-oceania-research.md | verified — verified/australia-oceania.md (matrix: NZAEBR-301 App. 5 balanced parameters, open PDF fetched; + AEBR 160 appendices; 48 groups, 12 single-species fish, birds 37 spp., cetaceans 7 spp. — all verbatim) | — |
| otago-harbour-intertidal | Australia & Oceania — NZ intertidal mudflat (parasite-inclusive) | 1 | researched — verified/australia-oceania-research.md | verified — verified/australia-oceania.md (matrix: Ecological Archives E092-173, DOI 10.1890/11-0371.1, GloBI-indexed; 180 nodes / 1,924 typed links / 3+123+19 split — abstract verbatim) | — |
| kerguelen-plateau | Australia & Oceania — sub-Antarctic marine plateau (Heard & McDonald Is.) | 1 | researched — verified/australia-oceania-research.md | verified (corrected) — verified/australia-oceania.md (matrix: Subramaniam et al. 2020 Front. Mar. Sci. 7:641 Tables A1/A2 open, 28 groups verbatim; base model journal corrected to DSR II 174:104787 — not Fisheries Res.; Frontiers first author Subramaniam, not McCormack) | — |
| te-tapuwae-reef | Australia & Oceania — NZ rocky reef marine reserve | 1 | researched — verified/australia-oceania-research.md | verified — verified/australia-oceania.md (matrices: Eddy et al. 2014 Ecol. Model. 275:48–72 Tables 2–3, open PDF fetched — 22 base groups + paua + kina = 24; Pinkerton et al. 2008 JEMBE 367(2):189–203 confirmed) | — |
| east-bass-strait | Australia & Oceania — SE Australia shelf/slope (Ecopath) | 2 | researched — verified/australia-oceania-research.md | verified (spot check) — verified/australia-oceania.md (FRDC 2002-028 open PDF confirmed; EcoBase 406 registry verbatim: 59 groups, 11 fleets; report diet Table 2 unopened — EcoBase download backup) | — |
| north-west-shelf | Australia & Oceania — WA tropical shelf (Ecopath) | 2 | researched — verified/australia-oceania-research.md | verified (spot check; corrected) — verified/australia-oceania.md (citation corrected: "Trophic webs and modelling of Australia's North West Shelf", NWSJEMS TR No. 9, Bulman 2006; Table 7.2.1 unopened — Stage-2 gate stands) | — |
| chatham-rise | Australia & Oceania — NZ oceanic shelf/slope (Ecopath, preliminary) | 2 | researched — verified/australia-oceania-research.md | verified (spot check) — verified/australia-oceania.md (model = grey literature only, Pinkerton 2011 balanced model + 2013 EIA App. 22; no peer-reviewed paper — "preliminary" holds; diet baseline FRR 2002/07 open PDF confirmed; ~49 groups unverified) | — |
| southern-plateau-nz | Australia & Oceania — NZ sub-Antarctic oceanic (Ecopath pilot) | 2 | researched — verified/australia-oceania-research.md | verified (spot check) — verified/australia-oceania.md (JEMBE 289(2):223–262, DOI 10.1016/S0022-0981(03)00045-5, 17-author list; EcoBase ID "151" unconfirmed — Colléter overview list shows #129, registry IDs unreliable) | — |
| nz-stream-webs | Australia & Oceania — NZ South Island streams | appendix (biome-saturation gate) | researched — verified/australia-oceania-research.md | confirmed (record only) — verified/australia-oceania.md (Ecology 84(1):145–161 exact DOI; Netzschleuder fresh_webs live, 26 webs) | — |
| burdekin-dry-tropics-rivers | Australia & Oceania — Queensland dry-tropics rivers | appendix (biome-saturation gate) | researched — verified/australia-oceania-research.md | confirmed (record only; corrected) — verified/australia-oceania.md (first author is Blanchette, not Davis; no Pusey; FWS 33(1):142–158 open at UChicago) | — |
| magela-creek | Australia & Oceania — NT wet-dry tropics (Alligator Rivers) | appendix (biome-saturation gate) | researched — verified/australia-oceania-research.md | confirmed (record only) — verified/australia-oceania.md (MFR 56(3):329–342 exact; Griffith open PDF as recorded) | — |
| murray-billabongs | Australia & Oceania — SE Australia billabongs | appendix (biome-saturation gate) | researched — verified/australia-oceania-research.md | confirmed (record only) — verified/australia-oceania.md (Oecologia 96(1):85–94, DOI 10.1007/BF00318034) | — |
| southern-benguela | Africa — South Africa upwelling shelf (Ecopath) | 1 | researched — implemented/researched/africa-research.md | verified — implemented/verified/africa.md (matrix: figshare Data_Sheet_1 PDF via 10.3389/fmars.2020.00540.s001, Table S4, 49 groups) | implemented — data/webs/marine/southern-benguela.json (25 nodes, weighted) |
| northern-benguela | Africa — Namibia upwelling shelf (Ecopath, regime shift) | 1 | researched — implemented/researched/africa-research.md | verified — implemented/verified/africa.md (matrix: Heymans & Sumaila 2007 FCRR 15(6) + EcoBase 115; 2016 paper has no diet table; DOI corrected) | implemented — data/webs/marine/northern-benguela.json (24 nodes, weighted) |
| banc-d-arguin | Africa — Mauritania shelf + intertidal flats (Ecopath) | 1 | researched — implemented/researched/africa-research.md | verified — implemented/verified/africa.md (matrix: PLoS File S1 docx Table S2; 51 groups; title/DOI corrected) | implemented — data/webs/marine/banc-darguin.json (25 nodes, weighted) |
| okavango-delta | Africa — Botswana seasonal floodplain wetland | 1 | researched — implemented/researched/africa-research.md | rejected (no web in source) — implemented/verified/africa.md (Lindholm 2007 is a paywalled process study; no link/flux matrix) | — |
| sene-gambian-shelf | Africa — Senegal/Gambia upwelling shelf (Ecopath) | 2 | researched — implemented/researched/africa-research.md | verified (spot check) — implemented/verified/africa.md (chapter pp. 57–70 in OA FCRR 12(7), UBC 1.0074805; 13-fold decline = Christensen et al.) | implemented — data/webs/marine/sene-gambian-shelf.json (17 nodes, weighted) |
| senegal-bamboung-mpa | Africa — Senegal mangrove-creek MPA (Ecopath) | 2 | researched — implemented/researched/africa-research.md | verified (spot check) — implemented/verified/africa.md (matrix: Colléter 2010 MSc memoir Annexe 5, open; 2012 Ecol. Model. 232:1–13) | implemented — data/webs/estuary/bamboung.json (25 nodes, weighted) |
| lake-victoria | Africa — East African Great Lake (Nile perch) | appendix (biome-saturation gate) | researched — implemented/researched/africa-research.md | confirmed (record only) — implemented/verified/africa.md (ICLARM CP 26 chapter; EcoBase 235, 16 groups) | — |
| lake-malawi | Africa — East African Great Lake (cichlid radiation) | appendix (biome-saturation gate) | researched — implemented/researched/africa-research.md | confirmed (record only) — implemented/verified/africa.md (Darwall 2010 open PDF, 25 groups; Gownaris link unsupported) | — |
| lake-tanganyika | Africa — East African Great Lake (7-group pilot model) | appendix (biome-saturation gate) | researched — implemented/researched/africa-research.md | confirmed (record only) — implemented/verified/africa.md (ICLARM CP 26, full author list; EcoBase 193, 7 groups) | — |
| lake-turkana | Africa — Kenyan desert lake (ECOPATH II) | appendix (biome-saturation gate) | researched — implemented/researched/africa-research.md | confirmed (record only) — implemented/verified/africa.md (ICLARM CP 26 pp. 116–123, exact title) | — |
| gulf-of-guinea-shelf | Africa — Gulf of Guinea shelf (Ecopath) | appendix (access unclear) | researched — implemented/researched/africa-research.md | confirmed (record only) — implemented/verified/africa.md (EcoBase IDs 388/408 not re-verified; gated by saturation/thin metadata) | — |
| okavango-delta (blocked) | Africa — Botswana Okavango via Bokhutlo 2021 | 1 | — | blocked — open isotope/mixing-model data (Environ. Biol. Fishes 104:1303–1319, OA); links literature-inferred — revisit only alongside a modeled/composite badge decision | — |
| karnataka-arabian-sea | Asia — SW India shelf (Ecopath, 24 groups) | 1 | researched — verified/asia-research.md | verified (corrected) — verified/asia.md (matrix: IJMS 38(1):69–76 open PDF Table 3 diet matrix, 24 groups; Bull. 51 full text eprints/3945; EcoBase 574; "17-fold oil sardine" story stat unverified — use documented boom–bust) | — |
| pearl-river-estuary | Asia — South China megacity estuary (Ecopath) | 1 | researched — verified/asia-research.md | verified (corrected) — verified/asia.md (matrix: Table 2 diet matrix in open Duan et al. 2008 PDF / OCM 52(7):359–367; 26 groups 1997–99; EcoBase 548; 1981/1998 twin models Ecol. Model. 220:2802–2818, open mirror) | — |
| east-china-sea | Asia — East China Sea shelf (Ecopath) | 2 | researched — verified/asia-research.md | verified (spot check; corrected) — verified/asia.md (citation: Progr. Nat. Sci. 19(10):1271–1280, DOI 10.1016/j.pnsc.2009.03.003 — not Acta Oceanol. Sin.; EcoBase 440; diet matrix unopened, paywalled) | — |
| gulf-of-thailand | Asia — Gulf of Thailand pre-trawl baseline (Ecopath) | 2 | researched — verified/asia-research.md | verified (spot check) — verified/asia.md (J. Fish Biol. 53(Suppl. A):128–142, DOI 10.1111/j.1095-8649.1998.tb01023.x; EcoBase 56 = 1963–64 model; matrix via EcoBase, unopened) | — |
| java-sea | Asia — N coast Central Java Sea (Ecopath) | 2 | researched — verified/asia-research.md | verified (spot check; corrected) — verified/asia.md (matrix: Nurhakim 2003 WorldFish CP 67 open PDF Table 3 diet matrix, 27 groups; "Buchary 1999 report" conflation corrected — Buchary is a separate UBC thesis, EcoBase Buchary_1974_JavaSea) | — |
| persian-gulf | Asia — N Persian Gulf, Iran (Ecopath, open) | 2 | researched — verified/asia-research.md | verified (spot check; corrected — is northern OMAN Sea, rename) — verified/asia.md (matrix: Tajzadeh-Namin et al. 2020 IJFS 19(6):2804–2823 open PDF Table 3, 16 groups, pedigree 0.78; correct pin ~25.3N 60.6E) | — |
| lake-baiyangdian | Asia — N China shallow lake, 5-period webs | appendix (biome-saturation gate) | researched — verified/asia-research.md | confirmed (record only; corrected) — verified/asia.md (Yang et al. 2022 Front. Environ. Sci. 10:987600 — first author Yang, not "Wang") | — |
| sea-of-oman-reef | Oman — Al-Batinah artificial reef (Ecopath, open) | appendix (marine saturation + scope) | researched — researched/notbuildable/oman.md (extends verified/asia-research.md) | confirmed (record only) — verified/asia.md (MDPI Sustainability 15(24):16574, 2023) | — |
| arabian-sea-plankton-inverse | Oman / transboundary — Arabian Sea plankton | appendix (richness + scope + access + marine saturation) | researched — researched/notbuildable/oman.md | — | — |
| barr-al-hikman-mudflat | Oman — Barr Al Hikman intertidal wetland | appendix (no resolved community matrix) | researched — researched/notbuildable/oman.md | — | — |
| oman-date-palm-web | Oman — date-palm oasis agroecosystem | appendix (host–parasitoid surface + aggregation) | researched — researched/notbuildable/oman.md | — | — |
| ras-madrakah-demersal-isotopes | Oman — Western Arabian Sea demersal trawl assemblage | appendix (no edge matrix + marine saturation) | researched — researched/notbuildable/oman.md | — | — |
| muscat-demersal-isotopes | Oman — Muscat soft-bottom demersal fish | appendix (partial subweb + no complete matrix + marine saturation) | researched — researched/notbuildable/oman.md | — | — |
| oman-reef-isotopes | Oman — Arabian Sea / Sea of Oman reef fishes | appendix (inaccessible matrix + marine saturation) | researched — researched/notbuildable/oman.md | — | — |
| arabian-sea-microbial-biomass | Oman / transboundary — Arabian Sea microbial plankton | rejected (12 biomass components; no feeding matrix + marine saturation) | researched — researched/notbuildable/oman.md | — | — |
| oman-contaminant-webs | Oman — Gulf/Sea of Oman contaminant pathways | rejected (richness + no resolved edges + marine saturation) | researched — researched/notbuildable/oman.md | — | — |
| omani-fish-catch-trophic | Oman — national landed fish catch | rejected (fisheries indicators, not a food web) | researched — researched/notbuildable/oman.md | — | — |
| oman-desert-terrestrial | Oman — desert, mountain, cave and soil systems | rejected (no resolved terrestrial community web) | researched — researched/notbuildable/oman.md | — | — |
| oman-wadi-freshwater | Oman — wadis, reservoirs and sinkholes | rejected (no resolved web + freshwater saturation) | researched — researched/notbuildable/oman.md | — | — |
| sri-lanka-coast | Asia — Sri Lanka coastal (Ecopath) | appendix (access unclear) | researched — verified/asia-research.md | confirmed (record only; corrected) — verified/asia.md (Haputhantri, Villanueva & Moreau 2008, Estuar. Coast. Shelf Sci.; EcoBase 344 = Sri Lanka coast 2000) | — |
| santa-barbara-kelp-forest | North America — California kelp forest (Scientific Data, open) | 1 | researched — researched/north-america.md | — | — |
| narragansett-bay | North America — Rhode Island estuary (Ecopath, 2 periods) | 2 | researched — researched/north-america.md | — | — |
| sanak-intertidal | North America — Aleutian intertidal (humans-in-web) | 2 | researched — researched/north-america.md | — | — |
| yellowstone-composite | North America — Wyoming montane (composite) | 2 (high-curation-risk) | researched — researched/north-america.md | — | — |
| bridge-brook-lake | North America — Adirondack lake (classic) | appendix (biome-saturation gate) | researched — researched/north-america.md | — | — |
| california-intertidal-parasite-web | North America — California rocky intertidal (1,809 nodes) | appendix (aggregation cost) | researched — researched/north-america.md | — | — |
| weeks-bay | North America — Alabama estuary (seasonal Ecopath) | appendix (provenance) | researched — researched/north-america.md | — | — |
| puget-sound | North America — Washington inland sea (Ecopath) | appendix (geography) | researched — researched/north-america.md | — | — |
| barents-sea | Arctic marine — Barents Sea (Ecopath, cod–capelin cycle) | 1 | researched — verified/arctic-marine-research.md | verified (corrected) — verified/arctic-marine.md (matrices: CEFAS TR117 Table 4/Table 8; Pedersen 2021 Data Sheet 15 Part C, 1950 model; ice algae requires 2021 source) | implemented — data/webs/marine/barents-sea.json (25 nodes, weighted; 41→25 pooled from the 1995 balanced matrix; three "(0.15)" bracketed cells read as 0.015 per the printed column sums — flagged) |
| eastern-bering-sea | Arctic marine — E. Bering Sea shelf (Ecopath, pollock) | 2 | researched — verified/arctic-marine-research.md | verified (spot check; corrected) — verified/arctic-marine.md (TM-178 Tables C4–C26; earlier model 38 groups, 1979–85) | implemented — data/webs/marine/eastern-bering-sea.json (25 nodes, weighted; 38→25 pooled from the 1979–85 TM-130 Appendix B4 matrix — TM-178's preference-cluster tables print no final numeric matrix, so the sanctioned TM-130 fallback was used; 75% salmon Import row omitted as a non-edge) |
| hudson-bay | Arctic marine — Hudson Bay (Ecopath, ice-algae regime shift) | 2 | researched — verified/arctic-marine-research.md | verified (spot check; corrected) — verified/arctic-marine.md (40 groups; Part I supplement S.1 diet percentages) | implemented — data/webs/marine/hudson-bay.json (25 nodes, weighted; 40→25 pooled from Part I supplement S.1; no published trophic levels — computed from the pooled matrix via the Ecopath recursion) |
| west-greenland-shelf | Arctic marine — West Greenland (Ecopath, post-cod regime) | 2 | researched — verified/arctic-marine-research.md | verified (spot check; corrected) — verified/arctic-marine.md (2001 FCRR 9(4), Table 2 p. 117 / EcoBase 168; 21 groups + detritus) | implemented — data/webs/marine/west-greenland-shelf.json (22 nodes, weighted; 1:1 with source groups, no aggregation; 9 diagonal self-loops + Import row omitted as printed non-edges) |
| beaufort-sea | Arctic marine — Beaufort Sea (EwE 1970–2014, ice dependence) | 2 | researched — verified/arctic-marine-research.md | verified (spot check; corrected) — verified/arctic-marine.md (2018 USF technical report; 36 groups; matrix unconfirmed) | — |
| beaufort-sea (blocked) | Arctic marine — Beaufort Sea (EwE 1970–2014, ice dependence) | 2 | — | blocked — Stage-3 attempt 2026-12-05: report PDF is Cloudflare-walled at digitalcommons.usf.edu (cgi/viewcontent.cgi?article=1260&context=msc_facpub); all Wayback captures (2022, 2024 ×2) are 6–8-page front-matter fragments — the 107-pp report's "Biomass, Diets, and Harvesting Rates" supplement holding the diet matrix is in no obtainable capture; no alternate deposit found (Steiner et al. 2019 methods paper has no matrix). Revisit with browser/library access to the USF repository PDF or author request (Suprenand/Ainsworth, USF) | — |
| eastern-chukchi-sea | Arctic marine — E. Chukchi Sea (Ecopath, benthic-dominated) | 2 | researched — verified/arctic-marine-research.md | verified (spot check; corrected) — verified/arctic-marine.md (TM-318 Appendix A1 pp. 165–172; 57 groups) | implemented — data/webs/marine/eastern-chukchi-sea.json (25 nodes, weighted + 11 qualitative; 57→25 pooled from the Appendix A1 matrix; the 18 printed 0.0000 trace cells plus 4 sub-0.0005 pooled links drawn as qualitative edges) |
| baffin-bay-coastal | Arctic marine — Baffin Bay (Ecopath tech report, co-created) | appendix (provenance/preliminary) | researched — verified/arctic-marine-research.md | verified (record only; corrected) — verified/arctic-marine.md (2023 report + peer-reviewed Elementa article + model repo; co-creation/base-model claims corrected) | — |
| western-bering-sea | Arctic marine — W. Bering Sea (Ecopath comparison) | appendix (geography/overlap) | researched — verified/arctic-marine-research.md | verified (record only; corrected) — verified/arctic-marine.md (2002 TM-130; 36/48 groups, diet Tables B5/B6) | — |
| great-plains-saline-wetlands | N. America — Great Plains interior | 2 | researched — researched/north-america-great-plains.md | — | — |
| delta-marsh-carp-cascade | N. America — Great Plains interior (Manitoba Delta Marsh) | appendix (composite path) | researched — researched/north-america-great-plains.md | — | — |
| chaplin-saline-lakes | N. America — Great Plains interior (Saskatchewan saline lakes) | appendix (grey literature) | researched — researched/north-america-great-plains.md | — | — |
| rocky-mountain-saline-wetlands | N. America — interior (Rocky Mountain basin; out of sub-region scope) | appendix (out of scope) | researched — researched/north-america-great-plains.md | — | — |
| prairie-dog-colony-web | N. America — Great Plains interior | appendix (provenance gate) | researched — researched/north-america-great-plains.md | — | — |
| mixed-grass-arthropod-web | N. America — Great Plains interior | appendix (unretrieved lead) | researched — researched/north-america-great-plains.md | — | — |
| rawal-lake | Pakistan — Margalla Hills freshwater reservoir | appendix (11 nodes; biome saturation) | researched — researched/notbuildable/pakistan.md | — | — |
| magellanic-rabbit-steppe | Patagonia — Magellanic/Fuegian steppe & scrub, Chile | 2 (high-curation-risk) | researched — implemented/researched/patagonia.md | verified — implemented/verified/patagonia.md (matrix: GitHub IsidoraAvilaThieme/Magellanic_food_web, Interaction list.xlsx parsed — 535 links exact, 206 linked nodes +1 isolated; rabbit 56 links, 12 predators verbatim; basal-rule herbivore contamination flagged for Stage 3) | implemented — data/webs/grassland/magellanic-rabbit-steppe.json (24 nodes, qualitative; 99 guild edges collapsed from 535 raw links) |
| golfo-nuevo-green-crab | Patagonia — Golfo Nuevo rocky intertidal, Argentina | appendix (biome-saturation gate) | researched — implemented/researched/patagonia.md | confirmed (record only) — verified/patagonia.md (MEPS 713:97–115 exact; figshare 20670378 live with DataBase_Cordonegreencrab.ods) | — |
| lake-moreno | Patagonia — NW Argentine freshwater lake | appendix (biome saturation; inaccessible) | researched — implemented/researched/patagonia.md | confirmed (record only) — verified/patagonia.md (Limnologica 43(2):131–142, 8-author list exact) | — |
| beagle-channel | Patagonia — Argentine sub-Antarctic coastal marine | appendix (biome-saturation gate) | researched — implemented/researched/patagonia.md | confirmed (record only) — verified/patagonia.md (MER 174:105561 exact) | — |
| chilean-patagonia-ewe | Patagonia — Chilean marine shelf/fjord (Ecopath) | appendix (biome saturation; inaccessible) | researched — implemented/researched/patagonia.md | confirmed (record only) — verified/patagonia.md (Prog. Oceanogr. 241:103631 exact; 2026 print) | — |
| south-patagonia-paleo-web | Patagonia — Pleistocene–Holocene terrestrial vertebrates | rejected (model-inferred links) | researched — implemented/researched/patagonia.md | rejected — confirmed — verified/patagonia.md (QSR 250:106696 exact; model-inferred rationale stands) | — |
| patagonia-chinook-subsidy | Patagonia — salmon-centered stream/riparian interactions | rejected (not a community web) | researched — implemented/researched/patagonia.md | rejected — confirmed — verified/patagonia.md (Ecosphere 13(2):e3910 exact; not-a-community-web rationale stands) | — |
| qassinnguit-glacier-foreland | Greenland — low-Arctic glacier foreland (Nuuk/Kobbefjord) | 2 (high-curation-risk) | researched — verified/greenland-research.md | verified (spot check) — verified/greenland.md (citation exact; 130 OTUs/44 spp + survey counts verbatim; Dryad = 2 files, no edge list — Figure 6 transcription required; SEM links partly literature/expert) | — |
| north-water-polynya | Greenland/Canada — northern Baffin Bay polynya | appendix (biome-saturation gate) | researched — verified/greenland-research.md | confirmed (record only) — verified/greenland.md (Arct Sci 10:545-568 + PLOS Climate 3(10):e0000490 exact; base Table 2 matrix unopened) | — |
| northeast-greenland-shelf | Greenland — NE continental shelf (StrathE2E) | appendix (biome-saturation gate; high-curation-risk) | researched — verified/greenland-research.md | confirmed (record only) — verified/greenland.md (GCB 31(4):e70189 exact; >25%/66% abstract-verbatim; Barents-calibrated base verbatim; PURE + GitHub deposits real) | — |
| greenland-deglaciation-ponds | Greenland — W coast glacier-retreat ponds | appendix (biome-saturation gate) | researched — verified/greenland-research.md | confirmed (record only) — verified/greenland.md (Oikos 2026(1):e11415 exact; Dryad n5tb2rc81: data1.csv diet matrices + data2 edge lists, 8+8 ponds) | — |
| young-sound-pelagic | Greenland — NE fjord pelagic carbon budget | appendix (scope/richness) | researched — verified/greenland-research.md | confirmed (record only) — verified/greenland.md (Meddr. Grønland Biosci 58 chapter exact, open PDF; ~8–10 pelagic compartments holds) | — |
| northeast-greenland-epibenthic | Greenland — NE seascape epibenthos | rejected (no edge matrix) | researched — verified/greenland-research.md | rejected — verified/greenland.md (MER 221:108295 exact; Zenodo 21511350 = single TUNU isotopes CSV, no edge data — rejection confirmed) | — |
| northeast-greenland-epibenthic (blocked) | Greenland — NE seascape epibenthos | — | — | blocked — revisit only if the authors deposit a link/mixing-model matrix (paper OA at DOI 10.1016/j.marenvres.2026.108295; current Zenodo deposit is isotope CSV only) | — |
| vatnajokull-nunataks | Iceland — Vatnajökull terrestrial nunataks | 2 (high-curation-risk) | researched — researched/iceland.md | — | — |
| icelandic-waters-ecopath | Iceland — surrounding shelf/EEZ (Ecopath) | appendix (biome-saturation gate) | researched — researched/iceland.md | — | — |
| hengill-stream-webs | Iceland — Hengill geothermal freshwater streams | appendix (biome-saturation gate) | researched — researched/iceland.md | — | — |
| skaftafellsjokull-soil-web | Iceland — Skaftafellsjökull glacier-foreland soil | appendix (richness gate) | researched — researched/iceland.md | — | — |
| myvatn-midge-grassland | Iceland — Mývatn midge-subsidised grassland | rejected (no edge matrix) | researched — researched/iceland.md | — | — |
| myvatn-lake-web | Iceland — Mývatn freshwater lake | rejected (no resolved matrix) | researched — researched/iceland.md | — | — |
| yellow-river-estuary | China — Yellow Sea & Bohai Sea (Yellow River Estuary) | 1 | researched — researched/china-yellow-sea-bohai.md | — | — |
| laizhou-bay | China — Yellow Sea & Bohai Sea (Laizhou Bay) | appendix (biome-saturation gate) | researched — researched/china-yellow-sea-bohai.md | — | — |
| haizhou-bay | China — Yellow Sea & Bohai Sea (Haizhou Bay) | appendix (biome-saturation gate) | researched — researched/china-yellow-sea-bohai.md | — | — |
| southern-yellow-sea | China — Yellow Sea & Bohai Sea (southern shelf) | appendix (access + biome-saturation gate) | researched — researched/china-yellow-sea-bohai.md | — | — |
| bohai-sea-2016 | China — Yellow Sea & Bohai Sea (whole basin, 2016) | appendix (access + biome-saturation gate) | researched — researched/china-yellow-sea-bohai.md | — | — |
| jiaozhou-bay | China — Yellow Sea & Bohai Sea (Jiaozhou Bay) | appendix (access + biome-saturation gate) | researched — researched/china-yellow-sea-bohai.md | — | — |
| bohai-sea-1982 | China — Yellow Sea & Bohai Sea (whole basin, 1982–83) | appendix (richness + biome-saturation gate) | researched — researched/china-yellow-sea-bohai.md | — | — |
| liaohe-estuary-salt-marsh | China — Yellow Sea & Bohai Sea (Liaohe tidal wetland) | appendix (richness gate) | researched — researched/china-yellow-sea-bohai.md | — | — |
| mae-klong-estuary | Thailand — Inner Gulf mangrove estuary | 1 | researched — researched/thailand.md | — | — |
| bandon-bay | Thailand — Gulf of Thailand estuarine bay | 1 | researched — researched/thailand.md | — | — |
| gulf-of-thailand-1973 | Thailand — Gulf coastal shelf (1973 model) | appendix (biome-saturation gate) | researched — researched/thailand.md | — | — |
| coastal-andaman-sea | Thailand — Andaman coastal fisheries | appendix (access + biome-saturation gate) | researched — researched/thailand.md | — | — |
| pasak-jolasid-reservoir | Thailand — newly impounded freshwater reservoir | appendix (access + biome-saturation gate) | researched — researched/thailand.md | — | — |
| ubolratana-reservoir | Thailand — hydropower reservoir | appendix (access + biome-saturation gate) | researched — researched/thailand.md | — | — |
| sakaerat-spider-prey | Thailand — dry-forest understory subwebs | appendix (access + partial-subweb gate) | researched — researched/thailand.md | — | — |
| kyoto-coastal-regime-shift | Japan — Kyoto coast, Sea of Japan (Ecopath) | appendix (biome-saturation gate) | researched — researched/notbuildable/japan.md | — | — |
| suo-nada | Japan — Suo-nada, Seto Inland Sea (Ecopath) | appendix (biome-saturation gate) | researched — researched/notbuildable/japan.md | — | — |
| osaka-bay-anchovy | Japan — Osaka Bay (Ecopath) | appendix (biome-saturation gate) | researched — researched/notbuildable/japan.md | — | — |
| sanriku-demersal | Japan — Sanriku/northern Tohoku demersal (Ecopath) | appendix (biome-saturation gate) | researched — researched/notbuildable/japan.md | — | — |
| eastern-japan-pacific | Japan — eastern Pacific coast / pre-Fukushima (Ecopath) | appendix (access; biome-saturation gate) | researched — researched/notbuildable/japan.md | — | — |
| western-north-pacific-small-pelagics | Japan — western North Pacific off Japan (Ecopath) | appendix (biome-saturation gate; broad scope) | researched — researched/notbuildable/japan.md | — | — |
| lake-toya | Japan — Hokkaido freshwater lake (Ecopath) | appendix (biome-saturation gate; access check) | researched — researched/notbuildable/japan.md | — | — |
| tokyo-bay | Japan — Tokyo estuarine/coastal bay (Ecopath) | appendix (inaccessible matrix) | researched — researched/notbuildable/japan.md | — | — |
| suruga-bay | Japan — Suruga Bay classic epipelagic web | appendix (biome-saturation gate) | researched — researched/notbuildable/japan.md | — | — |
| sendai-bay | Japan — Sendai Bay classic mesopelagic web | appendix (richness; biome-saturation gate) | researched — researched/notbuildable/japan.md | — | — |
| fukushima-forest-detrital | Japan — Fukushima forest detrital chain | appendix (richness; no edge matrix) | researched — researched/notbuildable/japan.md | — | — |
| uljin-marine-ranch | South Korea — East Sea marine ranch | appendix (biome-saturation gate) | researched — researched/notbuildable/south-korea.md | — | — |
| east-sea-minke-whales | South Korea — southwestern East Sea | appendix (biome-saturation gate) | researched — researched/notbuildable/south-korea.md | — | — |
| nakdong-estuary-barrage | South Korea — Nakdong estuary | appendix (14 nodes; richness gate) | researched — researched/notbuildable/south-korea.md | — | — |
| tongyeong-marine-ranch | South Korea — southern marine ranch | appendix (access + biome-saturation gate) | researched — researched/notbuildable/south-korea.md | — | — |
| gwangyang-bay-isotope-web | South Korea — Seomjin estuary/Gwangyang Bay | appendix (richness + pairwise-matrix gate) | researched — researched/notbuildable/south-korea.md | — | — |
| restored-korean-streams | South Korea — national stream monitoring | appendix (freshwater saturation; model-inferred links) | researched — researched/notbuildable/south-korea.md | — | — |
| kf-metaweb | South Korea — national freshwater metaweb | appendix (freshwater saturation; high-curation-risk) | researched — researched/notbuildable/south-korea.md | — | — |
| gwangyang-bay-ecopath | South Korea — Gwangyang Bay preliminary model | appendix (9 nodes; richness gate) | researched — researched/notbuildable/south-korea.md | — | — |
| namyang-reservoir | South Korea — Namyang Reservoir | appendix (10 nodes; richness + freshwater-saturation gate) | researched — researched/notbuildable/south-korea.md | — | — |
| nepenthes-albomarginata-web | Malaysia — West Malaysian tropical phytotelm | 1 | researched — researched/malaysia.md | — | — |
| nepenthes-ampullaria-web | Malaysia — West Malaysian tropical phytotelm | 1 | researched — researched/malaysia.md | — | — |
| west-peninsular-malaysia-coast | Malaysia — west Peninsular continental shelf | appendix (biome-saturation gate) | researched — researched/malaysia.md | — | — |
| sabah-sarawak-coastal | Malaysia — Sabah & Sarawak continental shelves | appendix (biome-saturation gate) | researched — researched/malaysia.md | — | — |
| matang-mangrove-estuaries | Malaysia — Perak mangrove estuaries | appendix (complete edge matrix inaccessible) | researched — researched/malaysia.md | — | — |
| terengganu-coast | Malaysia — Terengganu shallow coastal marine | appendix (richness; access; biome-saturation gate) | researched — researched/malaysia.md | — | — |
| gearagh-forest-floor | Ireland — alluvial woodland/forest floor (Co. Cork) | 2 | researched — researched/ireland.md | — | — |
| lough-neagh-ecopath | Ireland — Northern Ireland freshwater lake | appendix (biome-saturation gate; grey literature) | researched — researched/ireland.md | — | — |
| dublin-bay-energy-flow | Ireland — Dublin Bay intertidal estuary | appendix (richness + access gates) | researched — researched/ireland.md | — | — |
| lough-feeagh-food-web | Ireland — Burrishoole freshwater lake/catchment | rejected (no published web; biome-saturation gate) | researched — researched/ireland.md | — | — |
| carlingford-lough-oyster-model | Ireland/Northern Ireland — coastal lough aquaculture | rejected (partial submodel; no edge matrix) | researched — researched/ireland.md | — | — |
| eden-estuary | Scotland — Fife estuary (benthic Ecopath) | 1 | researched — verified/scotland-research.md | rejected (access) — verified/scotland.md (citation, 41 taxa, 18 waterbirds, benthic-scope caveats all verbatim; diet matrix never published: suppl. App. A–D = sampling/diet-refs/PREBAL/B-PB-QB-EE inputs only, thesis App. 4A–4C = diet refs + bird counts, no EcoBase deposit) | — |
| eden-estuary (blocked) | Scotland — Fife estuary (benthic Ecopath) | 1 | — | blocked — revisit via author request for the balanced EwE model files (Watson/Paterson, St Andrews; Beaumont, PML); paper App. D already supplies all non-diet inputs for the 41 Eden compartments | — |
| culbin-sands-lagoon | Scotland — Moray Firth coastal lagoon | 2 (high-curation-risk) | researched — verified/scotland-research.md | verified (spot check) — verified/scotland.md (all 3 citations resolve: Zool. Stud. 48(2):196–214 + Sci. Mar. 71(4) & 71(3):579–591 open at CSIC; 53-species figure verbatim but from uncited 4th companion Mendonça et al. 2008 ECSS — cite at Stage 3; 2009 Table 2 diet matrix unopened) | — |
| east-scotland-shelf | Scotland — East Coast shelf (1890s/1990s Ecopath) | appendix (biome-saturation gate) | researched — verified/scotland-research.md | confirmed (record only) — verified/scotland.md (Front. Mar. Sci. 12:1646031 open, 6 authors exact; "ECS model comprised 25 functional groups" verbatim; diet matrix = Suppl. Table S3 verbatim) | — |
| west-scotland-shelf | Scotland — West Coast shelf (Ecopath) | appendix (biome-saturation gate) | researched — verified/scotland-research.md | confirmed (record only) — verified/scotland.md (DOI 10.1093/icesjms/fsu149 → ICES JMS 72(2):436 live) | — |
| moray-firth | Scotland — Moray Firth coastal shelf (Ecopath) | appendix (biome-saturation gate) | researched — verified/scotland-research.md | confirmed (record only) — verified/scotland.md (Zenodo 1127906 live with article PDF; Zenodo deposit 2016 vs journal 2015 nuance only) | — |
| gulf-of-nicoya | Costa Rica — Pacific mangrove-fringed estuary | 1 | researched — verified/costa-rica-research.md | verified (corrected) — verified/costa-rica.md (matrix: open UCR PDFs — Wolff 1998 Table 3 + Wolff 2006 Table 1, 21 groups, counted; EcoBase 677 live; printed DOI 10.15517/rbt.v46i6.29645 404s — cite archive URL; 2013-snapshot supp matrix unverified, publisher bot-block) | — |
| golfo-dulce | Costa Rica — deep fjord-like tropical estuary | 1 | researched — verified/costa-rica-research.md | verified (access upgraded) — verified/costa-rica.md (matrix: open UCR PDF Table 3 prey-predator matrix + Table 2 inputs; 20 living + detritus = 21 groups verbatim; EcoBase 53 live) | — |
| jiron-dog-carrion | Costa Rica — premontane humid-forest carrion | 2 | researched — verified/costa-rica-research.md | verified (spot check) — verified/costa-rica.md (Mangal 1471 = 27 nodes/47 links counted live; JSTOR 25009256 live; all_interactions:false — reconcile vs Jirón & Cartín 1981 at Stage 3) | implemented — data/webs/terrestrial-forest/jiron-dog-carrion.json (19 nodes, qualitative; rebuilt from the paper's Fig. 2 after full reconciliation — Mangal's 10×3 predator×larvae expansion and Cochliomyia→Musca remapping rejected) |
| osa-wet-toad-carrion | Costa Rica — wet lowland-forest carrion | 2 | researched — verified/costa-rica-research.md | verified (spot check) — verified/costa-rica.md (Mangal 1461 = 46/127 counted live; Cornaby DOI 10.2307/2989697 Crossref-exact; reconcile vs paper at Stage 3) | implemented — data/webs/terrestrial-forest/osa-wet-toad-carrion.json (17 nodes, qualitative; rebuilt from the paper's Fig. 1 wet panel + appendix after full reconciliation — Mangal's per-species expansion and taxon remappings rejected; OA scan: Zenodo 10.5281/zenodo.10740541) |
| isla-del-coco-shallow | Costa Rica — oceanic-island shallow marine | appendix (biome-saturation gate) | researched — verified/costa-rica-research.md | confirmed (record only) — verified/costa-rica.md (Ecol. Model. 396:74–85 Crossref-exact, 11 authors; Table S3/Appendix A2 unopened) | — |
| costa-rica-dome | Costa Rica — offshore upwelling plankton web | appendix (biome-saturation gate) | researched — verified/costa-rica-research.md | confirmed (record only; corrected) — verified/costa-rica.md (GBC 32(12):1815–1832 per Crossref — not 1815–1834) | — |
| costa-rica-coastal-streams | Costa Rica — Corcovado & Tortuguero coastal streams | appendix (biome saturation; inaccessible matrix) | researched — verified/costa-rica-research.md | confirmed (record only) — verified/costa-rica.md (JTE 27(5):463–476 Crossref-exact) | — |
| guanacaste-dry-toad-carrion | Costa Rica — dry lowland-forest carrion | appendix (trophic-depth gate) | researched — verified/costa-rica-research.md | confirmed (record only) — verified/costa-rica.md (Cornaby 1974 exact; Mangal 1460 = 20/19 counted live) | — |
| osa-heliconia-webs | Costa Rica — Osa phytotelmata | appendix (richness gate) | researched — verified/costa-rica-research.md | confirmed (record only) — verified/costa-rica.md (Am Nat 110(973):461–483 Crossref-exact; Mangal 1500/1501 = 9/8, 7/8 counted live) | — |
| central-chile-upwelling | Chile — central upwelling shelf (33–39°S) | appendix (biome-saturation gate) | researched — researched/notbuildable/chile-central.md | — | — |
| tongoy-bay-scallops | Chile — Tongoy Bay marine aquaculture | appendix (biome-saturation gate) | researched — researched/notbuildable/chile-central.md | — | — |
| san-vicente-bay-meabr | Chile — San Vicente Bay coastal marine | appendix (biome-saturation gate) | researched — researched/notbuildable/chile-central.md | — | — |
| chilean-intertidal | Chile — central rocky intertidal | appendix (biome-saturation gate; aggregation cost) | researched — researched/notbuildable/chile-central.md | — | — |
| chilean-subtidal-reef | Chile — central shallow subtidal reef | appendix (biome-saturation gate; inaccessible edge list) | researched — researched/notbuildable/chile-central.md | — | — |
| chilean-mediterranean-invasives | Chile — Mediterranean sclerophyllous forest/scrub | appendix (inaccessible matrix; high-curation-risk) | researched — researched/notbuildable/chile-central.md | — | — |
| las-chinchillas-rabbit-web | Chile — Las Chinchillas semi-arid reserve | appendix (inaccessible matrix) | researched — researched/notbuildable/chile-central.md | — | — |
| mocha-island-rat-frog | Chile — Mocha Island rat–frog interactions | rejected (partial interaction study; inaccessible matrix) | researched — researched/notbuildable/chile-central.md | — | — |
| gazi-bay | Kenya — southern mangrove–seagrass coastal bay | 1 | researched — implemented/researched/kenya-research.md | corrected — implemented/verified/kenya.md (matrix obtained: thesis Table 10 p. 103, 23 prey × 19 consumer columns, sums = 1, via Wayback capture of elib.suub.uni-bremen.de/edocs/00106467-1.pdf; journal DOI/23 groups/9 trophic levels verbatim; pin −4.42, 39.50 correct but thesis prints 39°50′E — apparent typo, don't cite as printed coords) | implemented — data/webs/estuary/gazi-bay.json (23 nodes, weighted) |
| nyali-mombasa-reef | Kenya — Mombasa fringing-reef lagoon | appendix (biome-saturation gate) | researched — implemented/researched/kenya-research.md | confirmed (record only) — implemented/verified/kenya.md (open FCRR 28(1) PDF fetched: 46 groups verbatim, diet matrix = Table 10, parameters = Table 9; not transcribed) | — |
| ungwana-bay | Kenya — Malindi–Ungwana estuarine/coastal fishery | appendix (MSc-thesis-only model source) | researched — implemented/researched/kenya-research.md | confirmed (record only) — implemented/verified/kenya.md (IHE Delft record archived 2025-06-22; live repo Cloudflare-walled; matrix unretrieved; Munga et al. 2012 Crossref-exact) | — |
| lake-baringo | Kenya — Rift Valley freshwater lake | appendix (richness + biome-saturation gates) | researched — implemented/researched/kenya-research.md | confirmed (record only) — implemented/verified/kenya.md (FME 31(6): e12725 Crossref-exact; Eldoret repo unreachable at verification — Table 3.10 claim stays discovery-level) | — |
| lake-naivasha | Kenya — Rift Valley freshwater lake | appendix (inaccessible matrix + biome-saturation gate) | researched — implemented/researched/kenya-research.md | confirmed (record only) — implemented/verified/kenya.md (Hydrobiologia 321(2): 89–100 Crossref-exact incl. "multispecifies" typo; matrix still inaccessible) | — |
| lake-nakuru | Kenya — Rift Valley alkaline-saline lake | appendix (inaccessible matrix + biome-saturation gate) | researched — implemented/researched/kenya-research.md | confirmed (record only) — implemented/verified/kenya.md (Hydrobiologia 458(1–3): 63–74 Crossref-exact; matrix still inaccessible) | — |
| central-amazon-biomass-flow | Brazil — Central Amazon terra firme rainforest | appendix (6 compartments; no diet matrix) | researched — researched/notbuildable/brazil-amazon-rainforest.md | — | — |
| bdffp-beetle-trophic-web | Brazil — Central Amazon forest-fragment leaf litter | appendix (no edge matrix) | researched — researched/notbuildable/brazil-amazon-rainforest.md | — | — |
| amazon-dark-earth-macrofauna | Brazil — Amazonian Dark Earths and forest soils | appendix (no edge matrix) | researched — researched/notbuildable/brazil-amazon-rainforest.md | — | — |
| lake-burullus | Nile River — Lower Nile & Nile Delta, Egypt (coastal lagoon) | 1 | researched — researched/nile-lower-egypt.md (matrix: open figshare supplement Table S5, 16 compartments; main-text group key pending) | — | — |
| rias-baixas | Spain — Ría de Arousa/Rías Baixas estuarine coastal shelf | 1 | researched — verified/spain-research.md | rejected (access) — verified/spain.md (citations + 23 groups verified verbatim; diet matrix = Table 3 of paywalled MER 157:104933, no OA copy anywhere; 2021 open supplement has input parameters only, no diet composition) | — |
| rias-baixas (blocked) | Spain — Ría de Arousa/Rías Baixas coastal shelf | 1 | — | blocked — revisit with library access to Giralt Paradell et al. 2020 Table 3 (doi:10.1016/j.marenvres.2020.104933) or author request (BDRI); estuarine-vs-marine-shelf classification must also be settled — marine saturation gates it if not estuarine | — |
| veta-la-palma-wetland | Spain — Doñana reconstructed brackish wetland | 1 (high-curation-risk) | researched — verified/spain-research.md | verified (corrected) — verified/spain.md (Tables 1–3 + companion Table 2a/2b/2c confirmed in open CSIC manuscripts; raw size corrected: ~9 mixSIAR consumer groups + ~15 prey categories + ~6 basal sources — "18 fish + 31 macroinvertebrates" appears in neither paper; 94 birds/21 fish = habitat-use counts) | — |
| san-simon-bay | Spain — Ría de Vigo estuarine seagrass/intertidal | 2 | researched — verified/spain-research.md | verified (spot check) — verified/spain.md (citation exact; Mangal 1567 counted live: 26 nodes/70 links; open CSIC manuscript Table 3 = potential/most-/less-plausible sources confirmed) | — |
| los-monegros-salt-lakes | Spain — Los Monegros temporary inland saline wetland | 2 | researched — verified/spain-research.md | verified (spot check) — verified/spain.md (citation exact; Mangal counts live: La Muerte 1994 = 15/38, Piñol 1994 = 13/26, 1996 = 8/14 + 7/12; 15 named La Muerte nodes retrieved; Arctodisptomus/Candela/nematods misspellings real — normalize at Stage 3) | — |
| mar-menor-lagoon | Spain — Murcia coastal hypersaline lagoon/wetland | appendix (inaccessible matrix) | researched — verified/spain-research.md | confirmed (record only) — verified/spain.md (MER 153:104824 citation exact; access restriction stands) | — |
| gredos-alpine-lakes | Spain — Central high-mountain freshwater lakes | appendix (freshwater saturation) | researched — verified/spain-research.md | confirmed (record only) — verified/spain.md (PLOS ONE 10(11):e0143016 exact) | — |
| lake-ciso | Spain — Banyoles stratified microbial freshwater lake | appendix (freshwater saturation; microbial-only scope) | researched — verified/spain-research.md | confirmed (record only) — verified/spain.md (AME 11:279–288 open PDF live; Mangal 1475 = 16/42 counted live) | — |
| andalusian-stream-webs | Spain — Andalusian Mediterranean freshwater streams | appendix (freshwater saturation; inaccessible matrices) | researched — verified/spain-research.md | confirmed (record only) — verified/spain.md (Aquatic Ecology 46:311–324 exact) | — |
| gulf-of-cadiz | Spain — NE Atlantic marine shelf | appendix (marine saturation) | researched — verified/spain-research.md | confirmed (record only) — verified/spain.md (Ecol. Model. 265:26–44 exact; WoL FW_005 live 44/413 weighted; Mangal 91 = 44/413 counted live) | — |
| cantabrian-sea-shelf | Spain — northern marine shelf | appendix (marine saturation) | researched — verified/spain-research.md | confirmed (record only) — verified/spain.md (Ecol. Model. 172:151–174 exact) | — |
| balearic-islands-shelf | Spain — Balearic Islands marine shelf | appendix (marine saturation) | researched — verified/spain-research.md | confirmed (record only) — verified/spain.md (Front. Mar. Sci. 10:1166674 exact, 11 authors) | — |
| ebro-delta-shelf | Spain — Ebro Delta marine coastal shelf | appendix (marine saturation) | researched — verified/spain-research.md | confirmed (record only) — verified/spain.md (Sustainability Science 20:937–959 exact) | — |
| santa-pola-fish-farm | Spain — Alicante marine aquaculture | appendix (marine saturation) | researched — verified/spain-research.md | confirmed (record only) — verified/spain.md (Ecol. Model. 248:135–147 exact) | — |
| iberian-pond-metaweb | Iberian Peninsula — experimental freshwater mesocosms | rejected (model-inferred links; freshwater saturation) | researched — verified/spain-research.md | rejected — confirmed — verified/spain.md (529 taxa / 279,841 potential links / 87% removed verbatim in open BioScience manuscript; model-inferred rationale stands) | — |
| donana-multiplex-network | Spain — Doñana mixed trophic/non-trophic interactions | rejected (not a single resolved food web) | researched — verified/spain-research.md | rejected — confirmed — verified/spain.md (Cambridge chapter exists; multiplex synthesis, not one resolved web — rationale stands) | — |
| egyptian-mediterranean-plankton | Egypt — Mediterranean coastal sea (plankton process model) | appendix (9–10 groups; richness + marine-saturation gates) | researched — researched/notbuildable/egypt-mediterranean.md | — | — |
| schiermonnikoog-soil-succession | Netherlands — Schiermonnikoog salt-marsh/wetland soil | 1 | researched — researched/netherlands.md | — | — |
| hulshorsterzand-soil-succession | Netherlands — Veluwe dune/heathland soil | 1 | researched — researched/netherlands.md | — | — |
| ex-arable-heathland-succession | Netherlands — central Veluwe restored heathland soil | 1 | researched — researched/netherlands.md | — | — |
| wekerom-scots-pine-soil | Netherlands — central temperate coniferous forest soil | 1 (access-dependent) | researched — researched/netherlands.md | — | — |
| lovinkhoeve-farming-soil | Netherlands — Marknesse agricultural grassland soil | appendix (biome-saturation gate) | researched — researched/netherlands.md | — | — |
| soest-pasture-microfauna | Netherlands — Soest abandoned grassland soil | appendix (biome-saturation gate) | researched — researched/netherlands.md | — | — |
| ijsselmeer-ecopath | Netherlands — shallow eutrophic freshwater lake | appendix (freshwater saturation; inaccessible matrix) | researched — researched/netherlands.md | — | — |
| subtidal-wadden-interactions | Netherlands — Dutch subtidal Wadden Sea benthos | appendix (marine saturation; high-curation-risk) | researched — researched/netherlands.md | — | — |
| dutch-wadden-food-web-model | Netherlands — Dutch Wadden Sea whole-system model | appendix (preprint; inaccessible matrix; marine saturation) | researched — researched/netherlands.md | — | — |
| schrama-salt-marsh-assembly | Netherlands — Schiermonnikoog salt-marsh green/brown assembly | rejected (no resolved matrix; richness gate) | researched — researched/netherlands.md | — | — |
| westerschelde-food-chains | Netherlands/Belgium — Westerschelde estuary | rejected (no edge matrix; richness gate) | researched — researched/netherlands.md | — | — |
| dutch-grazing-arthropod-webs | Netherlands — grassland herbivore exclosure experiments | rejected (no edge matrix; biome-saturation gate) | researched — researched/netherlands.md | — | — |
| mondego-benthic | Portugal — Mondego Estuary benthic/seagrass | 1 | researched — researched/portugal.md | — | — |
| ria-de-aveiro | Portugal — Ria de Aveiro estuarine coastal lagoon | 1 | researched — researched/portugal.md | — | — |
| tagus-estuary | Portugal — Tagus Estuary present-day web | 1 (high-curation-risk) | researched — researched/portugal.md | — | — |
| ria-formosa-lagoon | Portugal — Ria Formosa estuarine coastal lagoon | 2 (high-curation-risk) | researched — researched/portugal.md | — | — |
| portuguese-intermittent-estuaries | Portugal — small intermittent estuaries | 2 (high-curation-risk) | researched — researched/portugal.md | — | — |
| portuguese-continental-shelf | Portugal — continental shelf upwelling marine | appendix (marine saturation) | researched — researched/portugal.md | — | — |
| portuguese-tide-pools | Portugal — mainland rocky intertidal tide pools | appendix (marine saturation) | researched — researched/portugal.md | — | — |
| arrabida-mpa | Portugal — Arrábida marine protected area | appendix (marine saturation; aggregation cost) | researched — researched/portugal.md | — | — |
| ria-formosa-reservoir | Portugal — Ria Formosa managed water reservoir | appendix (14 compartments; inaccessible matrix) | researched — researched/portugal.md | — | — |
| sw-portugal-trawl | Portugal — southern/southwestern marine slope trawl ecosystem | rejected (preprint; marine saturation) | researched — researched/portugal.md | — | — |
| white-river-peatland-soils | Canada — boreal forest & Canadian Shield (Ontario peatland soil) | 1 | researched — researched/canada-boreal-shield.md | — | — |
| boreal-tetrapod-metaweb | Canada/N. America — boreal forest biome (literature metaweb) | 2 (high-curation-risk) | researched — researched/canada-boreal-shield.md | — | — |
| great-slave-lake | Canada — boreal forest & Canadian Shield (NWT freshwater) | appendix (freshwater saturation) | researched — researched/canada-boreal-shield.md | — | — |
| great-bear-lake | Canada — boreal forest & Canadian Shield (NWT freshwater) | appendix (13 groups; richness + freshwater saturation) | researched — researched/canada-boreal-shield.md | — | — |
| aspen-parkland-communities | Canada — Aspen Parkland transition (out of sub-region scope) | appendix (out of scope + grassland saturation) | researched — researched/canada-boreal-shield.md | — | — |
| new-brunswick-budworm-web | Canada — Acadian forest (out of sub-region scope) | appendix (scope + host–parasitoid surface + aggregation) | researched — researched/canada-boreal-shield.md | — | — |
| aland-coastal-regime-webs | Finland — Åland coastal Baltic | appendix (marine saturation) | researched — researched/notbuildable/finland.md | — | — |
| formica-aquilonia-detrital | Finland — boreal forest-floor/ant-mound soil | appendix (14 groups; inaccessible matrix) | researched — researched/notbuildable/finland.md | — | — |
| finnish-benthic-enrichment | Finland — Åland fish-farm benthic marine | appendix (inaccessible matrix + marine saturation) | researched — researched/notbuildable/finland.md | — | — |
| lake-pyhajarvi-littoral | Finland — SW freshwater lake littoral | appendix (inaccessible matrix + freshwater saturation) | researched — researched/notbuildable/finland.md | — | — |
| lake-oulujarvi-atn | Finland — boreal freshwater lake | rejected (nonlocal/model-inferred links; freshwater saturation) | researched — researched/notbuildable/finland.md | — | — |
| north-karelia-soil-web | Finland — North Karelia boreal forest soil | rejected (trait-generated links) | researched — researched/notbuildable/finland.md | — | — |
| midtdalsbreen-pioneer-web | Norway — alpine glacier foreland (Hardangerjøkulen) | 1 (high-curation-risk) | researched — implemented/researched/norway.md | verified — implemented/verified/norway.md (matrix: Table 3 of Hågvar & Pedersen 2015 AAAR 47(3):561–572, open BioOne PDF, 11 consumers × 6 food-source categories; Table 1 bryophyte detail; Fig. 16 via 2017 IntechOpen chapter — empirical badge defensible on 2015 source alone) | implemented — data/webs/tundra/midtdalsbreen-pioneer.json (24 nodes, 37 edges, 100% qualitative; 1:1 with Table 3's 11 consumers + Table 1's six-taxon pioneer flora + Fig. 16 carbon pools; first tundra-biome web) |
| porsangerfjorden-red-king-crab | Norway — sub-Arctic marine fjord | appendix (marine-saturation gate) | researched — implemented/researched/norway.md | confirmed (record only) — implemented/verified/norway.md (MEPS 596:13–31 abstract-verbatim: 5 subarea Ecopath models 2009–2011; open supplement resolves; matrix unopened) | — |
| malangen-deep-kelp-subsidy | Norway — Arctic deep-sea fjord | appendix (marine-saturation gate) | researched — implemented/researched/norway.md | confirmed (record only) — implemented/verified/norway.md (J. Marine Systems 203:103268; 10-author list exact; open CSIC supplement live; matrix unopened) | — |
| sorfjord-cod-ecopath | Norway — high-latitude marine fjord | appendix (marine saturation; matrix access) | researched — implemented/researched/norway.md | confirmed (record only) — implemented/verified/norway.md (Ecol. Modelling 214:95–111 abstract-verbatim 27 compartments 1993–96; EcoBase 602 live; 2016 RSMS 3:205–215 companion exact; diet table unopened) | — |
| ovre-heimdalsvatn | Norway — subalpine freshwater lake | appendix (freshwater-saturation gate) | researched — implemented/researched/norway.md | confirmed (record only) — implemented/verified/norway.md (Mangal network 1522 live API: 31 nodes / 80 directed links verbatim; Ecography 1(2-3):304–320 citation exact) | — |
| takvatn-parasite-web | Norway — sub-Arctic freshwater lake | appendix (freshwater saturation; aggregation cost) | researched — implemented/researched/norway.md | confirmed (record only) — implemented/verified/norway.md (Oecologia 204:257–277, OA PMC10907417, 8-author list exact; supplement counts unverified) | — |
| celestun-lagoon | Mexico — Yucatán mangrove estuary | 1 | researched — implemented/researched/mexico-research.md | verified — implemented/verified/mexico.md (matrix: Table 2 of open FCRR 11(6) chapter pp. 237–244; 19 groups counted in Table 1, full 19×16 diet matrix; 1992–94 model distinct from 1993 16-group version) | implemented — data/webs/estuary/celestun-lagoon.json (19 nodes, weighted) |
| terminos-lagoon | Mexico — Campeche whole lagoon-estuary | 1 | researched — implemented/researched/mexico-research.md | rejected (access) — implemented/verified/mexico.md (citation Crossref-exact; EcoBase 243 = 20 groups/1980–90 live; Table III matrix in paywalled Wiley paper, not obtained, no open copy) | — |
| terminos-lagoon (blocked) | Mexico — Campeche whole lagoon-estuary | 1 | — | blocked — revisit with library access to J. Fish Biol. 53(Suppl. A):179–197 (DOI 10.1111/j.1095-8649.1998.tb01026.x) for the Table III diet matrix; EcoBase 243 registry live; habitat-model sibling already verified | — |
| terminos-seagrass-mangrove | Mexico — Términos Lagoon critical habitats | 1 | researched — implemented/researched/mexico-research.md | verified — implemented/verified/mexico.md (matrix: Table 2 of open FCRR 11(6) chapter pp. 245–254; 16 groups counted; 82%/90% mangrove-detritus flows verbatim; EcoBase 289) | implemented — data/webs/estuary/terminos-seagrass-mangrove.json (16 nodes, weighted) |
| chantuto-panzacola | Mexico — Chiapas mangrove lagoon-estuary | 1 | researched — implemented/researched/mexico-research.md | verified — implemented/verified/mexico.md (matrix: Table 4 in open thesis-held Hydrobiologia 827:225–246 article; 34 groups abstract-verbatim; crocodilian TL 4.08; 15°09′N 92°55′W pin exact; EcoBase 745) | implemented — data/webs/estuary/chantuto-panzacola.json (25 nodes, weighted; 34→25 pooled) |
| huizache-caimanero | Mexico — Sinaloa coastal lagoon complex | 1 | researched — implemented/researched/mexico-research.md | verified — implemented/verified/mexico.md (matrix: Mangal network 86 + Netzschleuder CSV, 26 nodes/189 weighted links parsed; citation Crossref-exact; Stage 3: reconcile vs paywalled Table 3 + all_interactions:false flag, justify single merge) | implemented — data/webs/estuary/huizache-caimanero.json (25 nodes, weighted; 26→25 single merge gobioids+mugilids) |
| tampamachoco-lagoon | Mexico — Veracruz mangrove estuary | 1 | researched — implemented/researched/mexico-research.md | rejected (access) — implemented/verified/mexico.md (citation Crossref-exact; EcoBase 154 = 23 groups search-indexed; diet matrix paywalled/author-PDF 403, no deposit; group-mix breakdown unverified) | — |
| tampamachoco-lagoon (blocked) | Mexico — Veracruz mangrove estuary | 1 | — | blocked — revisit with library access to Ecol. Modelling 109(2):141–154 (DOI 10.1016/S0304-3800(98)00011-8) for the diet matrix; EcoBase 154 registry live | — |
| carretas-pereyra | Mexico — Chiapas periodically closed lagoon | 1 | researched — implemented/researched/mexico-research.md | verified (access upgraded) — implemented/verified/mexico.md (matrix: Supplementary Table 2 printed inside open UNAM thesis 0796292; 32 groups verbatim; 2004–15 pooled-period caveat verbatim; Wetlands 41:55; EcoBase 773) | implemented — data/webs/estuary/carretas-pereyra.json (25 nodes, weighted; 32→25 pooled) |
| mandinga-lagoon | Mexico — Veracruz mangrove lagoon | 1 | researched — implemented/researched/mexico-research.md | verified (corrected) — implemented/verified/mexico.md (matrix: Table 2 predator–prey matrix itself, open ICLARM CP 26 pp. 193–196; 20 groups counted; preliminary/no-catch/estimated-phytoplankton caveats verbatim; EcoBase 93) | implemented — data/webs/estuary/mandinga-lagoon.json (20 nodes, weighted) |
| laguna-alvarado | Mexico — Veracruz coastal lagoon | appendix (complete-matrix access) | researched — implemented/researched/mexico-research.md | confirmed (record only) — implemented/verified/mexico.md (2007 + 2018 citations Crossref-exact; Mangal 87/1462 = 30/229 all_interactions:false; EcoBase 699 zero group metadata; 47-group complete-matrix gate stands) | — |
| bahia-de-la-ascension | Mexico — Quintana Roo mangrove/reef-influenced bay | appendix (marine saturation) | researched — implemented/researched/mexico-research.md | confirmed (record only) — implemented/verified/mexico.md (open chapter pp. 255+; Methods "18 functional groups" verbatim; Table 2 diet matrix printed; printed tables carry 19 rows incl. detritus) | — |
| los-tuxtlas-aroid-herbivores | Mexico — Los Tuxtlas rainforest aroid subweb | appendix (trophic-depth/scope gate) | researched — implemented/researched/mexico-research.md | confirmed (record only) — implemented/verified/mexico.md (PMC6722588 open; 8 aroids + 34 insect species abstract-verbatim; host–herbivore subweb, not a whole web) | — |
| tamiahua-lagoon | Mexico — western Gulf coastal lagoon | appendix (13 nodes; richness gate) | researched — implemented/researched/mexico-research.md | confirmed (record only) — implemented/verified/mexico.md (ICLARM CP 26 pp. 181–185 citation verbatim; Table 2 matrix printed, 13 groups counted; short-chains/no-third-order verbatim; EcoBase 318) | — |
| attalea-palm-crown-webs | Panama — central palm-crown tropical terrestrial microhabitats | appendix (inaccessible matrix; aggregation/provenance) | researched — researched/notbuildable/panama.md | — | — |
| gatun-lake-pre-invasion | Panama — Gatun Lake freshwater, pre-invasion | appendix (freshwater saturation) | researched — researched/notbuildable/panama.md | — | — |
| rio-guabal-energy-web | Panama — El Copé montane freshwater stream | appendix (freshwater saturation) | researched — researched/notbuildable/panama.md | — | — |
| taboguilla-intertidal | Panama — Bay of Panama tropical rocky intertidal | appendix (marine saturation) | researched — researched/notbuildable/panama.md | — | — |
| coiba-national-park | Panama — Coiba National Park protected marine ecosystem | appendix (marine saturation; inaccessible matrix) | researched — researched/notbuildable/panama.md | — | — |
| rio-de-la-plata | Argentina/Uruguay — Río de la Plata estuary & adjacent shelf | 1 | researched — researched/argentina.md | — | — |
| middle-parana-floodplain | Argentina — middle Paraná riverine floodplain wetland | 1 | researched — researched/argentina.md | — | — |
| chaco-serrano-fragmentation | Argentina — Chaco Serrano dry-forest remnants | 1 (high-curation-risk) | researched — researched/argentina.md | — | — |
| bahia-blanca-microbial | Argentina — Bahía Blanca estuarine microbial experiments | appendix (richness + partial-subweb gates) | researched — researched/argentina.md | — | — |
| mar-chiquita-isotope-web | Argentina — Mar Chiquita coastal lagoon isotope web | appendix (inaccessible edge matrix) | researched — researched/argentina.md | — | — |
| monte-terrestrial-web | Argentina — Monte Desert terrestrial systems | rejected (no resolved community matrix) | researched — researched/argentina.md | — | — |
| ibera-wetland-web | Argentina — Iberá wetland | rejected (species-specific diets only) | researched — researched/argentina.md | — | — |
| bahia-malaga | Colombia — Pacific mangrove estuary | 1 | researched — researched/colombia.md | — | — |
| malpelo-terrestrial | Colombia — Malpelo Island tropical terrestrial | 2 (high-curation-risk) | researched — researched/colombia.md | — | — |
| san-pedro-pichido | Colombia — San Pedro riverine mangrove | appendix (thesis-only provenance) | researched — researched/colombia.md | — | — |
| cienaga-zapatosa | Colombia — Cesar/Magdalena floodplain wetland | appendix (complete-matrix access) | researched — researched/colombia.md | — | — |
| cienaga-ayapel | Colombia — San Jorge floodplain wetland | appendix (matrix access + aggregation) | researched — researched/colombia.md | — | — |
| yahuarcaca-lake | Colombia — Amazon várzea/floodplain lake | appendix (freshwater saturation) | researched — researched/colombia.md | — | — |
| colombian-dry-forest-anurans | Colombia — Caribbean tropical dry forest subwebs | appendix (partial two-level subweb) | researched — researched/colombia.md | — | — |
| gulf-of-salamanca | Colombia — Caribbean upwelling shelf | appendix (marine saturation) | researched — researched/colombia.md | — | — |
| la-guajira-upwelling | Colombia — Caribbean upwelling shelf | appendix (marine saturation) | researched — researched/colombia.md | — | — |
| gulf-of-tortugas | Colombia — Pacific continental shelf | appendix (marine saturation + aggregation) | researched — researched/colombia.md | — | — |
| mont-saint-michel-bay | France — Normandy estuarine/coastal bay & intertidal wetland | 1 | researched — verified/france-research.md | verified — verified/france.md (matrix: Table 3 of open published PDF, 19 rows = 18 groups + detritus; Crepidula 50% TL2 biomass / 40% PP consumption verbatim; diets mainly expert knowledge — keep on badge) | implemented — data/webs/estuary/mont-saint-michel-bay.json (19 nodes, 59 weighted edges; 18 groups + detritus 1:1 with source, no aggregation) |
| gironde-estuary | France — SW Atlantic estuary | 1 | researched — verified/france-research.md | verified — verified/france.md (matrix: Table 3 of open MEPS PDF; 18 biological compartments verbatim + fisheries/Blayais-NPP impact compartments; 88% detritus verbatim; ESCROpath 2022 DOI resolves — keep versions separate) | — |
| brouage-mudflat | France — Marennes-Oléron intertidal estuarine mudflat | 1 | researched — verified/france-research.md | verified — verified/france.md (matrix: Tables 1–6 of open MEPS PDF; 16 compartments/95 a priori flows/25 zero flows/84% MPB verbatim; LIM mirror file-verified: LIMBrouageMudflat.rda live, .Rd "16 + 3 external, 95 flows") | — |
| seine-estuary-mosaic | France — Normandy estuary/coastal habitat mosaic | 1 | researched — verified/france-research.md | verified (corrected) — verified/france.md (6 models × 15 groups verbatim; CORRECTED access: complete common 15×15 diet matrix printed as Table 2 of open Archimer manuscript; Elsevier suppl. located but holds no per-habitat matrices — access-dependent qualifier drops) | — |
| aiguillon-cove | France — SW Atlantic intertidal estuarine mudflat | 1 | researched — verified/france-research.md | verified — verified/france.md (matrix: Tables 4–5 seasonal flows of open HAL manuscript; 16 compartments/106 a priori fluxes verbatim; 2007 companion DOI resolves; build one of Brouage/Aiguillon, not both) | — |
| canche-estuary | France — eastern English Channel estuary | appendix (inaccessible matrix) | researched — verified/france-research.md | confirmed (record only) — verified/france.md (DOI → ECSS PII S0272771411003428; inaccessible-matrix status stands) | — |
| lake-annecy | France — subalpine freshwater lake | appendix (freshwater saturation; count reconciliation) | researched — verified/france-research.md | confirmed (record only) — verified/france.md (DOI 10.1051/kmae/2009008 → KMAE live; 14-vs-17 count reconciliation stands) | — |
| bay-of-biscay-shelf | France/Spain — NE Atlantic continental shelf | appendix (marine saturation) | researched — verified/france-research.md | confirmed (record only) — verified/france.md (2011 Prog. Oceanogr. 91(4):561–575 + 2014 120:205–215 both confirmed; 2014 title truncated in file — cosmetic) | — |
| port-cros-mpa | France — NW Mediterranean marine protected area | appendix (marine saturation) | researched — verified/france-research.md | confirmed (record only) — verified/france.md (DOI → MEPS 456:201–214 exact) | — |
| ile-nouvelle-restored-marsh | France — Gironde restored estuarine wetland | rejected (no resolved community matrix) | researched — verified/france-research.md | rejected — confirmed — verified/france.md (Crossref exact: Restoration Ecology 33(5):e70071, 10 authors; isotope-only rationale stands) | — |
| bay-of-somme | France — eastern English Channel estuarine/coastal bay | rejected (9 compartments; richness gate) | researched — verified/france-research.md | rejected — confirmed — verified/france.md ("nine trophic compartments" verbatim in abstract; richness rationale stands) | — |
| french-alps-soil-metaweb | France — montane forest/grassland/shrubland soil | rejected (potential links inferred from co-occurrence) | researched — verified/france-research.md | rejected — confirmed — verified/france.md (55 groups/3 resources/383 potential interactions verbatim; potential-link framing confirms rationale) | — |
| french-pond-marsh-metaweb | France — pond & marsh freshwater wetland | rejected (preprint; model-imputed/local potential links) | researched — verified/france-research.md | rejected — confirmed — verified/france.md (Zenodo 16984068 inspected: 61×61 literature matrix + JAGS latent-link imputation + metaweb-filtered local webs; preprint rationale stands) | — |
| german-forest-soil-webs | Germany — temperate forest soil (Biodiversity Exploratories) | 2 (high-curation-risk) | researched — researched/germany.md | — | — |
| messel-shale-food-webs | Germany — early-Eocene fossil lake & forest | 2 (high-curation-risk) | researched — researched/germany.md | — | — |
| jena-experiment-metaweb | Germany — Jena experimental grassland | appendix (grassland saturation; aggregation) | researched — researched/germany.md | — | — |
| lake-constance-pelagic | Germany — Lake Constance pelagic freshwater | appendix (freshwater saturation) | researched — researched/germany.md | — | — |
| sylt-tidal-basin-parasite-web | Germany/Denmark — Sylt intertidal coastal marine | appendix (marine saturation; aggregation) | researched — researched/germany.md | — | — |
| flensburg-fjord-parasite-web | Germany/Denmark — Flensburg brackish coastal marine | appendix (marine saturation; aggregation) | researched — researched/germany.md | — | — |
| sylt-romo-bight-energy-flow | Germany/Denmark — Sylt–Rømø intertidal coastal marine | appendix (marine saturation) | researched — researched/germany.md | — | — |
| german-bight-metaweb | Germany — German Bight coastal marine | appendix (marine saturation) | researched — researched/germany.md | — | — |
| sylt-outer-reef-ecopath | Germany — Sylt Outer Reef coastal marine | appendix (marine saturation) | researched — researched/germany.md | — | — |
| spiekeroog-mesofauna-isotope-web | Germany — Spiekeroog salt-marsh soil | rejected (no resolved consumer–prey matrix) | researched — researched/germany.md | — | — |
| northern-germany-forest-energy-models | Germany — northern temperate forest soil | rejected (4-node model; richness gate) | researched — researched/germany.md | — | — |
| goettingen-solling-beech-isotope-web | Germany — Göttinger Wald & Solling forest soil | rejected (no resolved edge matrix) | researched — researched/germany.md | — | — |
| southern-aral-sea | Uzbekistan/Kazakhstan — Southern Aral saline lake & deltaic wetland | appendix (no resolved matrix) | researched — researched/notbuildable/uzbekistan.md | — | — |
| khorezm-irrigation-lakes | Uzbekistan — Khorezm irrigation-runoff lakes & wetlands | appendix (no resolved matrix; freshwater saturation) | researched — researched/notbuildable/uzbekistan.md | — | — |
| aydar-arnasay-lakes | Uzbekistan — Aydar–Arnasay lake system | rejected (no whole-web matrix; freshwater saturation) | researched — researched/notbuildable/uzbekistan.md | — | — |
| sudochye-lakes | Uzbekistan — Amu Darya delta lake system | rejected (partial community studies; no resolved matrix) | researched — researched/notbuildable/uzbekistan.md | — | — |
| amu-darya-aquatic-web | Uzbekistan — lower Amu Darya & delta | rejected (no resolved community matrix) | researched — researched/notbuildable/uzbekistan.md | — | — |
| kyzylkum-desert-web | Uzbekistan — Kyzylkum desert | rejected (no resolved terrestrial food web) | researched — researched/notbuildable/uzbekistan.md | — | — |
| angren-soil-succession | Uzbekistan — Angren coal-ash landfill soils | rejected (nematode guild diagnostics; no edge matrix) | researched — researched/notbuildable/uzbekistan.md | — | — |
| baikal-pelagic-isotope-web | Russia — Lake Baikal & southern Siberia (pelagic freshwater) | appendix (5 major groups; richness + freshwater saturation) | researched — researched/notbuildable/russia-baikal-southern-siberia.md | — | — |
| baikal-littoral-dataset | Russia — Lake Baikal & southern Siberia (nearshore freshwater) | appendix (no resolved edge matrix; freshwater saturation) | researched — researched/notbuildable/russia-baikal-southern-siberia.md | — | — |
| baikal-pelagic-energy-model | Russia — Lake Baikal & southern Siberia (pelagic freshwater) | appendix (10 compartments; richness + freshwater saturation) | researched — researched/notbuildable/russia-baikal-southern-siberia.md | — | — |
| baikal-methane-seep | Russia — Lake Baikal & southern Siberia (abyssal methane seep) | appendix (no resolved matrix; richness unconfirmed) | researched — researched/notbuildable/russia-baikal-southern-siberia.md | — | — |
| lake-chany-plankton | Russia — Lake Baikal & southern Siberia (saline-lake plankton) | rejected (no resolved matrix; freshwater saturation) | researched — researched/notbuildable/russia-baikal-southern-siberia.md | — | — |
| maloe-solenoe-insect-web | Russia — Lake Baikal & southern Siberia (salt-lake littoral insects) | rejected (predator prey unresolved; no edge matrix) | researched — researched/notbuildable/russia-baikal-southern-siberia.md | — | — |
| west-siberian-forest-steppe | Russia — Lake Baikal & southern Siberia (forest–steppe arthropods) | rejected (isotope niches; no pairwise matrix) | researched — researched/notbuildable/russia-baikal-southern-siberia.md | — | — |
| siberian-saline-lakes | Russia — Lake Baikal & southern Siberia (20 saline lakes) | rejected (broad trophic chains; no resolved matrix) | researched — researched/notbuildable/russia-baikal-southern-siberia.md | — | — |
| novosibirsk-reservoir-biogen | Russia — Lake Baikal & southern Siberia (reservoir plankton model) | rejected (2 biological variables; richness + no resolved web) | researched — researched/notbuildable/russia-baikal-southern-siberia.md | — | — |
| red-sea-ecopath | Saudi Arabia / transboundary — whole Red Sea marine (Ecopath) | appendix (marine saturation; whole-basin scope; matrix unretrieved) | researched — researched/notbuildable/saudi-arabia.md | — | — |
| saudi-red-sea-reef-isotopes | Saudi Arabia — Red Sea coral-reef isotope survey | appendix (no resolved matrix; marine saturation) | researched — researched/notbuildable/saudi-arabia.md | — | — |
| rabigh-lagoon-isotope-web | Saudi Arabia — Rabigh hypersaline mangrove lagoon | appendix (no resolved matrix; richness + biome-saturation gates) | researched — researched/notbuildable/saudi-arabia.md | — | — |
| saudi-arabian-gulf-web | Saudi Arabia — Arabian Gulf coastal marine | rejected (no resolved local web; marine saturation) | researched — researched/notbuildable/saudi-arabia.md | — | — |
| uruq-bani-maarid-desert | Saudi Arabia — Rub' al-Khali & other desert systems | rejected (no resolved terrestrial matrix) | researched — researched/notbuildable/saudi-arabia.md | — | — |
| beesh-dam-freshwater | Saudi Arabia — Beesh Dam & other wadis/reservoirs | rejected (single-species diets; freshwater saturation) | researched — researched/notbuildable/saudi-arabia.md | — | — |
| qassim-potato-tritrophic | Saudi Arabia — Qassim potato agroecosystem | rejected (partial three-level experiment; no resolved web) | researched — researched/notbuildable/saudi-arabia.md | — | — |
| ecuador-small-pelagics | Ecuador — continental Pacific marine | appendix (marine saturation) | researched — researched/notbuildable/ecuador.md | — | — |
| floreana-rocky-reef | Ecuador — Galápagos subtidal rocky reef | appendix (marine saturation) | researched — researched/notbuildable/ecuador.md | — | — |
| bolivar-channel | Ecuador — Galápagos upwelling/rocky reef | appendix (marine saturation) | researched — researched/notbuildable/ecuador.md | — | — |
| darwin-wolf-islands | Ecuador — Galápagos predator-dominated reefs | appendix (marine saturation) | researched — researched/notbuildable/ecuador.md | — | — |
| southeastern-galapagos-shelf | Ecuador — southeastern Galápagos shelf | appendix (marine saturation + aggregation) | researched — researched/notbuildable/ecuador.md | — | — |
| galapagos-penguin | Ecuador — Galápagos penguin-centred coastal marine | appendix (10 groups; richness + marine saturation) | researched — researched/notbuildable/ecuador.md | — | — |
| santa-cruz-legume-networks | Ecuador — Santa Cruz exotic-legume/arthropod associations | rejected (not a resolved feeding matrix) | researched — researched/notbuildable/ecuador.md | — | — |
| yasuni-soil-web | Ecuador — Yasuní Amazonian soil fauna | rejected (12 groups; no pairwise matrix) | researched — researched/notbuildable/ecuador.md | — | — |
| southern-ecuador-soil-isotopes | Ecuador — southern montane-forest soil | rejected (no resolved consumer–resource matrix) | researched — researched/notbuildable/ecuador.md | — | — |
| payamino-bromeliad-community | Ecuador — San José de Payamino bromeliad invertebrates | rejected (community data; no feeding links) | researched — researched/notbuildable/ecuador.md | — | — |
| san-cristobal-sea-lion | Ecuador — San Cristóbal sea-lion feeding records | rejected (single-predator subweb; marine saturation) | researched — researched/notbuildable/ecuador.md | — | — |
| bialowieza-seasonal-vertebrate-web | Poland — Białowieża temperate forest (seasonal vertebrate predator–prey subweb) | 1 (high-curation-risk) | researched — researched/poland.md (matrix: Zenodo 3720260; 145 nodes/501 reported links; 501/498-row reconciliation + partial-subweb scope gates) | — | — |
| great-lagoon-szczecin | Poland — Great Lagoon, Szczecin/Oder estuary | appendix (estuary saturation) | researched — researched/poland.md (45 groups; open book trophic-link matrix + food-composition tables) | — | — |
| puck-bay-ecopath | Poland — Puck Bay coastal Baltic | appendix (12 groups; richness + marine saturation) | researched — researched/poland.md (EcoBase 494; Tomczak et al. 2009 diet appendix) | — | — |
| lake-flosek-liming | Poland — Masurian humic freshwater lake | appendix (matrix access + freshwater saturation) | researched — researched/poland.md (1998 special issue located; no complete resolved matrix obtained) | — | — |
| bialowieza-mammal-isotopes | Poland — Białowieża temperate forest mammal community | rejected (no consumer–resource matrix) | researched — researched/poland.md (Dryad 8kprr4xtv = 687 isotope samples/50 species, no feeding links) | — | — |
| gulf-of-gdansk-ewe | Poland — Gulf of Gdańsk coastal marine | rejected (conference abstract; inaccessible matrix + marine saturation) | researched — researched/poland.md (17 groups described in unreviewed 2019 poster abstract; no model/diet deposit) | — | — |
| polish-forest-carrion-succession | Poland — western temperate forest carrion | rejected (no resolved feeding matrix) | researched — researched/poland.md (carrion composition/residency/succession tables only) | — | — |
| high-himalaya-aeolian-web | Nepal — High Himalayan alpine & aeolian terrestrial | 1 | researched — researched/nepal.md (matrix: Mangal 1593, 26 nodes/30 qualitative links; `all_interactions:false`) | — | — |
| palpa-tomato-arthropod-web | Nepal — Palpa tomato agroecosystems | appendix (thesis-only provenance; matrix unreconciled) | researched — researched/nepal.md | — | — |
| jagadishpur-reservoir-fish-web | Nepal — Kapilvastu freshwater reservoir | appendix (11-node partial subweb; freshwater saturation) | researched — researched/nepal.md | — | — |
| indrawati-river-fish-web | Nepal — Indrawati freshwater river | rejected (partial fish/isotope study; no resolved matrix) | researched — researched/nepal.md | — | — |
| pokhara-lakes-trophic-status | Nepal — Pokhara Valley lakes & Kulekhani reservoir | rejected (trophic-status studies, not food webs) | researched — researched/nepal.md | — | — |
| pyramid-inferior-lake-paleo | Nepal — high-mountain lake paleoecology | rejected (paleo proxy record; no resolved web) | researched — researched/nepal.md | — | — |
| bheri-babai-macroinvertebrates | Nepal — Bheri & Babai freshwater rivers | rejected (occurrence inventory; no feeding edges) | researched — researched/nepal.md | — | — |
| nepal-carnivore-diet-subwebs | Nepal — terrestrial carnivore diet studies | rejected (single-predator diets; no community matrix) | researched — researched/nepal.md | — | — |
| anatolian-tetrapod-metaweb | Turkey — Anatolian terrestrial tetrapod mosaic | 2 (high-curation-risk) | researched — implemented/researched/turkey-research.md (TETRA-EU potential-link matrix; source-defined ecoregion + 46-group aggregation gates) | blocked — implemented/verified/turkey.md (Stage-2 verified: scope + deposits verbatim, Dryad jm63xsj7b "We included Turkey", Zenodo 4308658 46-group files; Stage-3 block 2026-12-05: O'Connor distribution layer never deposited → no source-defined Anatolian species pool obtainable; provenance policy still open — see blocked row) | — |
| anatolian-tetrapod-metaweb (blocked) | Turkey — Anatolian terrestrial tetrapod mosaic | 2 (high-curation-risk) | — | blocked — Stage-3 attempt 2026-12-05: full matrix layer obtained (TetraEU_pairwise_interactions.csv 145,677 links via GloBI mirror github.com/globalbioticinteractions/tetra-eu, byte-size match to Dryad; Metaweb_adults/SBMgroups_spp/Spp_Id via Zenodo 4308658; taxonomy/generic-diet/references via Zenodo 3967895 mirror; O'Connor 2020 OA at HAL hal-02462181). Blocked on: (1) O'Connor ecoregion distribution layer (Maiorano et al. 2013 PLoS ONE e74989 suitability grids × EEA Anatolian region) never deposited — per-ecoregion species pool exists only as Figure 4; substitute pools (GBIF/IUCN/checklists) = forbidden secondary-source reconstruction; Botella et al. 2024 GCB open data (Zenodo 7741947) covers only Alpine/Atlantic/Boreal/Continental/Mediterranean — no Anatolian cells. (2) potential-link metaweb provenance policy remains an open human-checkpoint decision. Revisit: author request for Maiorano-2013 suitability maps or O'Connor ecoregional species lists (Maiorano/Thuiller labs) + human ruling on composite potential-link badge | — |
| black-sea-inner-basin | Turkey/transboundary — inner Black Sea basin | appendix (marine saturation; whole-basin scope) | researched — implemented/researched/turkey-research.md (22 groups; open PeerJ supplement Table S2) | confirmed (record only) — implemented/verified/turkey.md (PeerJ 2023 e15649 + J Mar Syst 2014 134:113–125 Crossref-exact; Table S2 unopened; gates stand) | — |
| sea-of-marmara | Turkey — Sea of Marmara | appendix (marine saturation) | researched — implemented/researched/turkey-research.md (17 groups; Frontiers supplement Table A5) | confirmed (record only) — implemented/verified/turkey.md (Frontiers 2023 9:1076399 + 2024 11:1412656 Crossref-exact; Table A5 unopened; marine saturation stands) | — |
| lamas-region | Turkey — Lamas/Limonlu coastal marine | appendix (marine saturation) | researched — implemented/researched/turkey-research.md (21 groups; open Fishes Appendix Table A2) | confirmed (record only) — implemented/verified/turkey.md (Fishes 2023 8(8):402 Crossref-exact; Table A2 unopened; marine saturation stands) | — |
| aegean-sea-keramidas | Turkey/Greece — whole Aegean Sea | appendix (marine saturation; whole-basin scope) | researched — implemented/researched/turkey-research.md (44 groups; open manuscript supplement Table S4) | confirmed (record only) — implemented/verified/turkey.md (RSMS 2022 56:102704 Crossref-exact; Zenodo 7937996 open PDF live; Table S4 unopened; marine saturation + basin scope stand) | — |
| gulf-of-mersin | Turkey — Gulf of Mersin coastal marine | appendix (marine saturation; matrix/count confirmation) | researched — implemented/researched/turkey-research.md (peer-reviewed Ecopath model; full matrix not obtained) | confirmed (record only) — implemented/verified/turkey.md (J Mar Syst 2020 202:103253 Crossref-exact; matrix/group count still unobtained — do not substitute Lamas; marine saturation stands) | — |
| saros-bay | Turkey — Saros Bay northern Aegean | appendix (grey literature; matrix access; marine saturation) | researched — implemented/researched/turkey-research.md (2022 MSc thesis; group count and diet matrix not obtained) | confirmed (record only) — implemented/verified/turkey.md (thesis record live: İstanbul University, Öksüzoğlu, Sep 2006–Sep 2008 verbatim; matrix/group count unobtained; gates stand) | — |
| black-sea-plankton-petipa | Black Sea/transboundary — epiplankton & bathyplankton | appendix (14 nodes each; partial-subweb + marine saturation) | researched — implemented/researched/turkey-research.md (Mangal 906/907; all_interactions:false) | confirmed (record only) — implemented/verified/turkey.md (Mangal re-counted live: 906 = 14/51, 907 = 14/52, all_interactions:false verbatim; Petipa 1970 = Russian-language work in citation canon, full bibliographic details unpinned as file flags) | — |
| yesilirmak-river-isotope-web | Turkey — upper Yeşilırmak River | rejected (no pairwise matrix; freshwater saturation) | researched — implemented/researched/turkey-research.md (stable-isotope/mixing-model study only) | rejected — confirmed — implemented/verified/turkey.md (MFR 2018 69(9):1453–1471 Crossref-exact; isotope-only rationale stands) | — |
| hirfanli-reservoir-fish-guilds | Turkey — Hirfanlı Reservoir | rejected (partial fish-guild review; freshwater saturation) | researched — implemented/researched/turkey-research.md (8 fish/86 diet datasets; no whole-web matrix) | rejected — confirmed — implemented/verified/turkey.md (MFR 72(3):311–320 Crossref-exact; partial-guild rationale stands) | — |
| lake-beysehir-metal-web | Turkey — Lake Beyşehir | rejected (richness + no resolved matrix; freshwater saturation) | researched — implemented/researched/turkey-research.md (water/sediment/plankton/4 fishes; contaminant measurements only) | rejected — confirmed — implemented/verified/turkey.md (Chemosphere 2005 60(4):552–556 Crossref-exact; no-matrix rationale stands) | — |
| kizilirmak-delta-fuzzy-maps | Turkey — Kızılırmak Delta wetland | rejected (non-trophic stakeholder maps; preprint) | researched — implemented/researched/turkey-research.md (31 social-ecological cognitive models; no feeding matrix) | rejected — confirmed — implemented/verified/turkey.md (arXiv:q-bio/0603022 live; "31 cognitive models" verbatim; non-trophic rationale stands) | — |
| egyptian-red-sea-reef-assemblages | Egypt — Red Sea coral reefs | appendix (no edge matrix; partial fish assemblage; marine saturation) | researched — researched/notbuildable/egypt-red-sea.md | — | — |
| gulf-of-suez-community-web | Egypt — Gulf of Suez & Suez Bay | rejected (no resolved community matrix; marine saturation) | researched — researched/notbuildable/egypt-red-sea.md | — | — |
| egyptian-red-sea-plankton | Egypt — Red Sea plankton/microbial systems | rejected (no complete local web; marine saturation) | researched — researched/notbuildable/egypt-red-sea.md | — | — |
| egyptian-red-sea-mangroves | Egypt — Red Sea mangrove/seagrass systems | rejected (no feeding matrix; estuary/marine saturation) | researched — researched/notbuildable/egypt-red-sea.md | — | — |
| lake-timsah-suez-canal | Egypt — Lake Timsah, Suez Canal | rejected (no resolved food web; trophic-status indices only) | researched — researched/notbuildable/egypt-red-sea.md | — | — |
| gulf-of-aqaba-plankton-isotopes | Egypt — Gulf of Aqaba plankton | rejected (Egyptian attribution unconfirmed; no pairwise matrix; marine saturation) | researched — researched/notbuildable/egypt-red-sea.md | — | — |
| aqaba-reef-carbon-lim | Jordan — northern Gulf of Aqaba fringing reef (out of Egypt scope) | rejected (out of scope; 12/14 nodes; fish excluded; marine saturation) | researched — researched/notbuildable/egypt-red-sea.md | — | — |
| qatar-mangrove-seagrass-isotopes | Qatar — Al Khor & Al Dhakira mangrove–seagrass coastal wetland | appendix (no complete edge matrix; 11 main-study nodes; estuary saturation) | researched — researched/notbuildable/qatar.md | — | — |
| qatar-coastal-carbon-budget | Qatar — coastal phytoplankton–zooplankton–benthos | rejected (conference abstract; partial lower web; no matrix) | researched — researched/notbuildable/qatar.md | — | — |
| qatar-eez-npzd | Qatar — EEZ lower-trophic ecosystem | rejected (4 process compartments; richness + marine saturation) | researched — researched/notbuildable/qatar.md | — | — |
| qatar-arabian-gulf-web | Qatar — Arabian Gulf coast and offshore systems | rejected (no resolved local web; marine saturation) | researched — researched/notbuildable/qatar.md | — | — |
| qatar-desert-terrestrial | Qatar — desert, rawdha, soil and agricultural systems | rejected (no resolved terrestrial community matrix) | researched — researched/notbuildable/qatar.md | — | — |
| qatar-freshwater-wetland | Qatar — ponds, rawdhas and non-marine wetlands | rejected (no whole-web matrix; freshwater saturation) | researched — researched/notbuildable/qatar.md | — | — |
| qatar-contaminant-food-chains | Qatar — EEZ fish contaminant pathways | rejected (richness; no resolved edges; marine saturation) | researched — researched/notbuildable/qatar.md | — | — |
| lake-chad-ecopath | Chad / transboundary — whole Lake Chad freshwater lake (historical Ecopath) | appendix (freshwater-saturation gate) | researched — researched/notbuildable/chad.md (15 compartments incl. detritus; open Table 2 weighted matrix; Stage-1 ASSUMED) | — | — |
| chari-logone-floodplain | Chad — Chari–Logone rivers and floodplain | rejected (no resolved community matrix) | researched — researched/notbuildable/chad.md | — | — |
| lake-fitri | Chad — seasonal lake/wetland | rejected (no resolved matrix; fish-only richness) | researched — researched/notbuildable/chad.md | — | — |
| lake-iro-fisheries | Chad — seasonal freshwater lake | rejected (no local pairwise matrix; nonlocal diet assignments; freshwater saturation) | researched — researched/notbuildable/chad.md | — | — |
| zakouma-savanna | Chad — Zakouma Sudanian savanna | rejected (no resolved matrix; grassland saturation) | researched — researched/notbuildable/chad.md | — | — |
| ouadi-rime-ouadi-achim | Chad — Sahelo-Saharan grassland and reintroduced-antelope reserve | rejected (no resolved community matrix) | researched — researched/notbuildable/chad.md | — | — |
| ennedi-tibesti-desert | Chad — Ennedi, Tibesti and Saharan terrestrial systems | rejected (no resolved terrestrial matrix) | researched — researched/notbuildable/chad.md | — | — |
| ounianga-lakes | Chad — Ounianga freshwater–hypersaline desert lakes | rejected (no resolved matrix; freshwater saturation) | researched — researched/notbuildable/chad.md | — | — |
| hawar-dugong-seagrass | Bahrain — Hawar/Bahrain seagrass meadows | appendix (3 process compartments; no community matrix; marine saturation) | researched — researched/notbuildable/bahrain.md | — | — |
| bahrain-blue-crab-diet | Bahrain — coastal blue swimmer crab | rejected (single-consumer diet; no whole-web matrix; marine saturation) | researched — researched/notbuildable/bahrain.md | — | — |
| bahrain-intertidal-inventories | Bahrain — Arad, Askar, Hawar and reclaimed intertidal habitats | rejected (community inventories; no feeding edges; marine/estuary saturation) | researched — researched/notbuildable/bahrain.md | — | — |
| tubli-mangrove-microbial | Bahrain — Tubli Bay mangrove/tidal channel | rejected (bacterial/physicochemical survey; no trophic matrix; estuary saturation) | researched — researched/notbuildable/bahrain.md | — | — |
| bahrain-plankton-microbial | Bahrain — plankton and lower-trophic coastal systems | rejected (no resolved local matrix; marine saturation) | researched — researched/notbuildable/bahrain.md | — | — |
| bahrain-desert-terrestrial | Bahrain — desert, sabkha, soil, farms and island-terrestrial systems | rejected (no resolved terrestrial community matrix) | researched — researched/notbuildable/bahrain.md | — | — |
| bahrain-freshwater-springs | Bahrain — springs and non-marine waters | rejected (no whole-web matrix; freshwater saturation) | researched — researched/notbuildable/bahrain.md | — | — |
| rasca-forest-soil-webs | Romania — Râşca mountainous temperate forest soil | 2 (high-curation-risk) | researched — researched/romania.md (16 plots; 47 guilds/plot; figshare workbook + matrix-generating R code; source 16-group aggregation; model-reconstructed links) | — | — |
| movile-cave-chemosynthetic | Romania — Movile Cave aquatic & terrestrial subterranean | 2 (high-curation-risk) | researched — researched/romania.md (52 invertebrates; open review feeding accounts; original isotope diagram unreconciled; composite-only path) | — | — |
| lower-danube-literature-web | Romania/transboundary — Lower Danube river & Delta | appendix (freshwater saturation; matrix access; broad scope) | researched — researched/romania.md (Patonai & Jordán 2021 regional web; exact size and full matrix not obtained) | — | — |
| retezat-pelagic-microbial | Romania — Retezat alpine lake pelagic/microbial systems | appendix (partial scope; matrix access; freshwater saturation) | researched — researched/romania.md (2006 multi-lake study record; no resolved matrix obtained) | — | — |
| nw-black-sea-pelagic-fish | Romania — NW Black Sea pelagic fish | rejected (partial three-predator subweb; marine saturation) | researched — researched/romania.md (Bănaru & Harmelin-Vivien 2009 gut/isotope study; no whole-community matrix) | — | — |
| romanian-black-sea-fcm | Romania — coastal plankton/benthos | rejected (correlation-derived links; richness; marine saturation) | researched — researched/romania.md (six components; fuzzy cognitive map from pairwise correlations, not feeding edges) | — | — |
| romanian-soil-nematode-channels | Romania — forest, grassland & scrub soils | rejected (no resolved consumer–resource matrix) | researched — researched/romania.md (Ciobanu et al. 2015 nematode guild/channel percentages only) | — | — |
| danube-delta-benthic-isotopes | Romania — Danube Delta meander-bank benthos | rejected (partial subweb; no pairwise matrix; freshwater saturation) | researched — researched/romania.md (Pacioglu et al. 2022 stable-isotope/community analysis only) | — | — |
| azerbaijan-tetrapod-metaweb | Azerbaijan — Caucasus terrestrial mosaic | 2 (high-curation-risk) | researched — researched/azerbaijan.md (TETRA-EU potential-link matrix; source-defined spatial extent + basal-resource gates) | — | — |
| caspian-loop-analysis | Azerbaijan/transboundary — whole Caspian Sea | appendix (11 compartments; marine saturation; whole-basin scope) | researched — researched/azerbaijan.md (open Fig. 1 + Supporting Appendix C matrices) | — | — |
| iranian-caspian-ecopath | Iran — southern Caspian coastal waters (out of Azerbaijan scope) | rejected (out of scope; conference-only; inaccessible matrix; marine saturation) | researched — researched/azerbaijan.md (25-species PICES 2017 abstract) | — | — |
| mingachevir-varvara-crayfish | Azerbaijan — Kura freshwater reservoirs | rejected (single-consumer diet subweb; freshwater saturation) | researched — researched/azerbaijan.md (open Gulieva & Gulieva 2021 paper) | — | — |
| kura-aras-aquatic-web | Azerbaijan/transboundary — Kura–Aras rivers and floodplains | rejected (no resolved community matrix; freshwater saturation) | researched — researched/azerbaijan.md | — | — |
| azerbaijan-wetland-webs | Azerbaijan — inland and Caspian-coastal wetlands | rejected (no resolved community matrix) | researched — researched/azerbaijan.md | — | — |
| azerbaijan-terrestrial-field-web | Azerbaijan — Caucasus, Hyrcanian, steppe, desert and soil systems | rejected (no locally observed community matrix) | researched — researched/azerbaijan.md | — | — |
| azerbaijan-aphelinid-web | Azerbaijan — terrestrial/agricultural parasitoid–host systems | rejected (host–parasitoid-only surface; no whole food web) | researched — researched/azerbaijan.md (62-species host table) | — | — |
| sulaibikhat-mudflat-isotopes | Kuwait — Sulaibikhat Bay intertidal mudflat | appendix (no complete edge matrix; estuary saturation) | researched — researched/notbuildable/kuwait.md | — | — |
| kuwait-marine-food-web-report | Kuwait — NW Arabian Gulf coastal marine (KISR 5173) | appendix (inaccessible report/matrix; marine saturation) | researched — researched/notbuildable/kuwait.md | — | — |
| kuwait-air-toxics-food-webs | Kuwait — coastal, inland and production zones | rejected (6–7 exposure guilds; assumed diets; no community matrix) | researched — researched/notbuildable/kuwait.md | — | — |
| kuwait-microbial-plankton | Kuwait — coastal and offshore pelagic microbial systems | rejected (no resolved local matrix; active model unpublished; marine saturation) | researched — researched/notbuildable/kuwait.md | — | — |
| kuwait-fish-diet-studies | Kuwait — coastal marine fish consumers | rejected (partial diet subwebs; marine saturation) | researched — researched/notbuildable/kuwait.md | — | — |
| kuwait-coastal-inventories | Kuwait — coastal habitats, reefs and intertidal systems | rejected (community inventories; no feeding edges; marine/estuary saturation) | researched — researched/notbuildable/kuwait.md | — | — |
| kuwait-desert-terrestrial | Kuwait — desert, sabkha, soil and agricultural systems | rejected (no resolved terrestrial community matrix) | researched — researched/notbuildable/kuwait.md | — | — |
| kuwait-freshwater-wetland | Kuwait — Jahra Pools and non-marine waters | rejected (no resolved whole-web matrix) | researched — researched/notbuildable/kuwait.md | — | — |
| lithuanian-tetrapod-metaweb | Lithuania — hemiboreal terrestrial mosaic | 2 (high-curation-risk) | researched — verified/lithuania-research.md (TETRA-EU potential-link matrix + 46-group layer; spatial filtering, basal resources and archive-count reconciliation gates) | verified — verified/lithuania.md (matrices downloaded & parsed: GloBI Zenodo 10.5281/zenodo.15212858 = 145,677 rows / 83,568 pairs, all EUROPE; Zenodo 4308658 adult matrix 1,164 labels / 50,408 ones; 1,140 spp in 46 groups; abstract 1,136 verbatim; Dryad direct 401 — use mirror; 1,164/1,140/1,136 skew = real version difference, Stage-3 gate) | — |
| curonian-lagoon-linked-npzd-ewe | Lithuania/Russian Federation — Curonian estuarine lagoon | appendix (estuary saturation) | researched — verified/lithuania-research.md (23 groups; open Table 2 diet composition; Stage-1 ASSUMED) | confirmed (record only) — verified/lithuania.md (DOI 10.15181/csat.v3i1.1093 exact; open article page live; matrix not re-transcribed, ASSUMED stands) | — |
| lithuanian-sandy-coast-ewe | Lithuania — exposed Baltic sandy coast | appendix (marine saturation; complete-matrix confirmation) | researched — verified/lithuania-research.md (40 living groups; fish-diet supplement located, complete matrix not obtained) | confirmed (record only) — verified/lithuania.md (both DOIs exact: ECSS 195:110–123 + ECSS 296:108591; complete matrix still unobtained) | — |
| curonian-lagoon-comparative-ecopath | Lithuania/Russian Federation — Curonian estuarine lagoon | appendix (12 groups; richness + estuary saturation) | researched — verified/lithuania-research.md (Tomczak et al. 2009 diet appendix + EcoBase 626) | confirmed (record only) — verified/lithuania.md (Tomczak 2009 exact; ICES CM 2005/M:01 open PDF live; EcoBase 626 live with zero group metadata verbatim — registry gap, not absent model) | — |
| lithuanian-coast-comparative-ecopath | Lithuania — open Baltic coast north of Klaipėda Strait | appendix (12 groups; richness + marine saturation) | researched — verified/lithuania-research.md (Tomczak et al. 2009 diet appendix + EcoBase 492) | confirmed (record only) — verified/lithuania.md (EcoBase 492 live verbatim: 12 groups, 1 fleet, 7,000 km², 1990; richness fail stands) | — |
| curonian-macrophyte-isotope-subweb | Lithuania — Curonian Lagoon macrophyte habitats | rejected (partial isotope/SIAR subweb; estuary saturation) | researched — verified/lithuania-research.md | rejected — confirmed — verified/lithuania.md (Water 14(10):1565 exact; abstract confirms SIAR mixing-model design, no community matrix) | — |
| lake-druksiai-isotope-web | Lithuania — Lake Drūkšiai freshwater cooling pond | rejected (no pairwise matrix; freshwater saturation) | researched — verified/lithuania-research.md | rejected — confirmed — verified/lithuania.md (Zoology and Ecology 24(2):160–167 exact, "10." prefix genuinely in title; isotope metrics only) | — |
| lithuanian-mammal-isotopes | Lithuania — human-modified terrestrial mosaic vs Białowieża | rejected (no consumer–resource matrix) | researched — verified/lithuania-research.md (26 species/2,450 hair isotope samples) | rejected — confirmed — verified/lithuania.md (Forest Ecosystems 17:100533, 2026, exact; isotope/guild study, no edge matrix) | — |
| lithuanian-soil-nematode-webs | Lithuania — Kaunas grassland and forest soils | rejected (guild abundances; no feeding edges) | researched — verified/lithuania-research.md (Mendeley 10.17632/6pv5mfh7g8.1) | rejected — confirmed — verified/lithuania.md (Biol. Invasions 17(4):1025–1039 + Data in Brief 57:111098 exact; Mendeley DOI resolves; abundance data, no edges) | — |
| lithuanian-leaf-miner-subweb | Lithuania — Nepticulidae host-plant associations | rejected (two-level partial subweb) | researched — verified/lithuania-research.md | rejected — confirmed — verified/lithuania.md (Biologija 68(2) exact, journal page live; two-level subweb rationale stands) | — |
| lithuanian-willow-galler-enemy-webs | Lithuania — willow-galling sawfly/natural-enemy subwebs | rejected (host–parasitoid surface + partial subwebs) | researched — verified/lithuania-research.md (10 Mangal networks; all_interactions:false) | rejected — confirmed — verified/lithuania.md (Ecology 98(6):1730 exact; all 10 Mangal networks re-queried live, every one all_interactions:false) | — |
| lake-vortsjarv-ecopath | Estonia — large shallow freshwater lake (Ecopath) | appendix (freshwater saturation) | researched — researched/notbuildable/estonia.md (23 groups; open figshare Table S1 weighted diet matrix; Stage-1 ASSUMED) | — | — |
| gulf-of-riga-metaweb | Estonia/Latvia — Gulf of Riga coastal marine | appendix (marine saturation) | researched — researched/notbuildable/estonia.md (34 nodes/207 links; Dryad workbook + tutorial; Stage-1 ASSUMED) | — | — |
| parnu-bay-ecopath | Estonia — Pärnu Bay coastal Baltic | appendix (12 groups; richness + marine saturation) | researched — researched/notbuildable/estonia.md (EcoBase `Tomczak_1990_ParnuBay`; Tomczak et al. 2009 + open ICES predecessor) | — | — |
| lake-vortsjarv-benthic-isotopes | Estonia — Lake Võrtsjärv benthic freshwater | rejected (2 broad compartments; no pairwise matrix + freshwater saturation) | researched — researched/notbuildable/estonia.md (Cremona et al. 2014 full paper inspected; isotope biplots/statistics only) | — | — |
| lake-peipsi-food-web | Estonia/Russia — Lake Peipsi/Peipus freshwater | rejected (no resolved community matrix + freshwater saturation) | researched — researched/notbuildable/estonia.md (diet, plankton, fisheries and process studies only) | — | — |
| haapsalu-matsalu-bays | Estonia — Väinameri coastal bays/wetlands | rejected (no resolved matrix + marine saturation) | researched — researched/notbuildable/estonia.md (Kotta et al. 2008 chapter; separate taxon/process studies only) | — | — |
| estonian-terrestrial-webs | Estonia — forests, soils, meadows and peatlands | rejected (no resolved local community matrix) | researched — researched/notbuildable/estonia.md (negative terrestrial sweep; no local matrix/deposit identified) | — | — |
| gulf-of-riga-temporal-web | Latvia/Estonia — Gulf of Riga offshore marine | appendix (marine saturation) | researched — researched/notbuildable/latvia.md (34 nodes/207 links; Dryad workbook; Stage-1 ASSUMED) | — | — |
| teici-bog-lakes | Latvia — Teici raised-bog lakes | appendix (9–13 groups; richness + freshwater saturation) | researched — researched/notbuildable/latvia.md (open Supplementary Tables 2–4; Stage-1 ASSUMED) | — | — |
| gulf-of-riga-coast-ecopath | Latvia — Gulf of Riga coast | appendix (12 groups; richness + marine saturation) | researched — researched/notbuildable/latvia.md (paper diet appendix + EcoBase 491; Stage-1 ASSUMED) | — | — |
| latvian-lake-network-metrics | Latvia — thirteen freshwater lakes | appendix (matrix access + freshwater saturation) | researched — researched/notbuildable/latvia.md (network indicators only; matrices on request) | — | — |
| latvian-terrestrial-community-web | Latvia — forest, forest-floor, soil and bog terrestrial systems | rejected (no resolved community matrix) | researched — researched/notbuildable/latvia.md | — | — |
| riga-urban-microbial-web | Latvia — Riga urban lakes and reservoirs | rejected (partial microbial indicators; no matrix) | researched — researched/notbuildable/latvia.md | — | — |
| gulf-of-riga-future-ewe | Latvia/Estonia — Gulf of Riga future scenarios | rejected (conference-only; inaccessible matrix + marine saturation) | researched — researched/notbuildable/latvia.md | — | — |
| hwange-plankton-metaweb | Zimbabwe — Hwange semi-arid savanna waterholes | 1 (high-curation-risk) | researched — researched/zimbabwe.md (matrix: open figshare 16661213, 108×108 binary metaweb; inferred/potential links; local occurrence table absent) | — | — |
| lake-chivero-fish-web | Zimbabwe — Lake Chivero/McIlwaine freshwater reservoir | appendix (freshwater saturation; source reconciliation) | researched — researched/zimbabwe.md (Mangal 1513: 20 nodes/41 directed records; `all_interactions:false`) | — | — |
| lake-kariba-ecopath | Zimbabwe/Zambia — whole Lake Kariba freshwater reservoir | appendix (10 compartments incl. detritus; richness + freshwater saturation) | researched — researched/zimbabwe.md (open Table 1 diet percentages; Stage-1 ASSUMED) | — | — |
| hwange-herbivore-diet-networks | Zimbabwe — Hwange plant–herbivore subweb | rejected (partial two-level subweb + grassland saturation) | researched — researched/zimbabwe.md | — | — |
| hwange-megaherbivore-subsidies | Zimbabwe — Hwange artificial-waterhole nutrient subsidies | rejected (process study; no feeding matrix) | researched — researched/zimbabwe.md | — | — |
| zimbabwe-terrestrial-community-webs | Zimbabwe — savanna, woodland, soil and other terrestrial systems | rejected (no resolved local community matrix; grassland saturation where applicable) | researched — researched/zimbabwe.md | — | — |
| zimbabwe-other-reservoir-webs | Zimbabwe — Malilangwe, Manyame and other freshwater reservoirs | rejected (no resolved community matrix + freshwater saturation) | researched — researched/zimbabwe.md | — | — |
| lake-hayq-ecopath | Ethiopia — tropical highland freshwater lake | appendix (freshwater-saturation gate) | researched — researched/notbuildable/ethiopia.md (15 nodes/42 weighted links; Mangal 1464; Stage-1 ASSUMED) | — | — |
| lake-tana-ecopath | Ethiopia — large turbid highland freshwater lake | appendix (freshwater saturation; matrix access) | researched — researched/notbuildable/ethiopia.md (17 groups; closed chapter matrix unretrieved) | — | — |
| lake-koka-ecopath | Ethiopia — Rift Valley freshwater reservoir | appendix (inaccessible matrix + freshwater saturation) | researched — researched/notbuildable/ethiopia.md (peer-reviewed Ecopath model; matrix/group count unretrieved) | — | — |
| rift-valley-lakes-ecopath | Ethiopia — Ziway, Hawassa and Chamo freshwater lakes | appendix (inaccessible matrices + freshwater saturation) | researched — researched/notbuildable/ethiopia.md (2025 comparative Ecopath models; keep lakes separate) | — | — |
| lake-awassa-ecopath | Ethiopia — Rift Valley freshwater lake | appendix (13/14 groups; richness + freshwater saturation) | researched — researched/notbuildable/ethiopia.md (paper 13 groups; EcoBase 76 = 14; matrix unretrieved) | — | — |
| lake-ziway-ecopath | Ethiopia — Rift Valley freshwater lake | appendix (11 groups; thesis-only + freshwater saturation) | researched — researched/notbuildable/ethiopia.md (open thesis Table 6 weighted matrix) | — | — |
| lake-tinshu-abaya-ecopath | Ethiopia — tropical freshwater lake | appendix (7 groups; richness + freshwater saturation) | researched — researched/notbuildable/ethiopia.md (2025 Ecopath model; supporting matrix unretrieved) | — | — |
| bale-afroalpine-food-chain | Ethiopia — Bale Mountains afroalpine terrestrial | rejected (3-level food chain; richness + unresolved community links) | researched — researched/notbuildable/ethiopia.md | — | — |
| abaya-chamo-isotope-webs | Ethiopia — Rift Valley freshwater fish communities | rejected (partial isotope subwebs; no edge matrix + freshwater saturation) | researched — researched/notbuildable/ethiopia.md | — | — |
| lower-omo-fish-diets | Ethiopia — Lower Omo River & Ethiopian Lake Turkana | rejected (partial fish-diet subweb + freshwater saturation) | researched — researched/notbuildable/ethiopia.md | — | — |
| bale-soil-nematode-webs | Ethiopia — Bale forest ground & suspended soils | rejected (nematode-guild diagnostics; no edge matrix) | researched — researched/notbuildable/ethiopia.md | — | — |
| ethiopian-terrestrial-webs | Ethiopia — afroalpine, forest, savanna, dryland & farm systems | rejected (no resolved terrestrial community matrix) | researched — researched/notbuildable/ethiopia.md | — | — |
| ethiopian-river-wetland-webs | Ethiopia — rivers, floodplains & non-lake wetlands | rejected (no resolved community matrix; freshwater saturation) | researched — researched/notbuildable/ethiopia.md | — | — |
| chwaka-bay | Tanzania — Zanzibar mangrove–seagrass coastal bay | appendix (estuary saturation) | researched — researched/notbuildable/tanzania.md | — | — |
| zanzibar-archipelago | Tanzania — Zanzibar archipelago marine fishing area | appendix (marine saturation) | researched — researched/notbuildable/tanzania.md | — | — |
| mwanza-gulf-lake-victoria | Tanzania — Mwanza Gulf, Lake Victoria (1977/1987/2005) | appendix (matrix access + unresolved richness + freshwater saturation) | researched — researched/notbuildable/tanzania.md | — | — |
| wami-estuary-uee | Tanzania — Wami Estuary process model | rejected (7 constituents; nonlocal process parameters + estuary saturation) | researched — researched/notbuildable/tanzania.md | — | — |
| pangani-wami-fish-isotopes | Tanzania — Pangani and Wami estuarine fish subwebs | rejected (partial subwebs + no complete matrix + estuary saturation) | researched — researched/notbuildable/tanzania.md | — | — |
| coastal-tanzania-seagrass-isotopes | Tanzania — coastal seagrass/fisheries isotope pathways | rejected (no pairwise matrix + marine saturation) | researched — researched/notbuildable/tanzania.md | — | — |
| tarangire-mammal-predator-prey | Tanzania — Tarangire large-mammal demography | rejected (partial demographic subweb + grassland saturation) | researched — researched/notbuildable/tanzania.md | — | — |
| serengeti-termitaria-isotopes | Tanzania — Serengeti termite-mound invertebrates | rejected (no pairwise matrix + existing Serengeti + grassland saturation) | researched — researched/notbuildable/tanzania.md | — | — |
| tanzania-other-terrestrial-webs | Tanzania — forests, miombo, mountains, savannas and soils | rejected (no resolved community matrix) | researched — researched/notbuildable/tanzania.md | — | — |
| tanzania-other-inland-waters | Tanzania — other lakes, rivers and wetlands | rejected (no resolved matrix + freshwater saturation where applicable) | researched — researched/notbuildable/tanzania.md | — | — |
