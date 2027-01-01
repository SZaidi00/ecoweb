# Verification — Atlantic Forest streams, Cananéia (Stage 2 of 3)

**Verified:** 2026-12-21 · **Research file:** `implemented/researched/atlantic-rainforest-streams-research.md` (moved from `implemented/verified/atlantic-rainforest-streams.md`) · **Previous record:** appendix-tier confirmation in `implemented/verified/tropical-terrestrial.md` (superseded for this candidate; that file retains the other tropical-terrestrial verdicts).

## Verdict table

| Candidate | Tier | Verdict | Evidence |
|---|---|---|---|
| `atlantic-rainforest-streams` | 2 (composite, high-curation-risk) | **corrected** — real, obtainable, buildable as planned; four secondary numeric claims wrong | Citation, deposit, and abstract-level claims all verified with closure on the posterior-matrix question; corrections below. Score unchanged at 8 (Tier 2). |

## What was verified

- **Citation exact.** Saito VS, Kratina P, Barbosa G, Ferreira FC, Leal JB, Zemelka G, Sarmento H & Perkins DM (2024), *J. Anim. Ecol.* 93(8):1022–1035, doi:10.1111/1365-2656.14121, PMID 38847240 — all 8 authors, volume/issue/pages match EuropePMC and Crossref. Version of record subscription (`isOpenAccess: N`); OA copies exist (UHerts `uhra.herts.ac.uk/id/eprint/11270`, QMUL accepted manuscript, EcoEvoRxiv preprint 10.32942/X28605).
- **Deposit exact.** Zenodo 10.5281/zenodo.11242668, "Data from: Untangling the complex food webs of tropical rainforest streams", CC BY 4.0, published 2024-05-22. All 4 files present with sizes and MD5s matching the research file (`Gut Content` 134,653 B md5 `2ab65230…` ✓, `Literature` 107,879 B md5 `d4f08832…` ✓, `Individual Size` 243,881 B, `Stable Isotopes` 189,971 B). Both claimed MD5s re-verified on freshly downloaded bytes.
- **Gut file parsed:** 145 fish individuals ✓, 8 species codes (Al, Cl, Di, Gp, Hm, Mc, Mm, Rq) ✓, exactly 5 sites (1, 6, 8, 8B, 8C) ✓, sheets `Original data` + `For_EcoDiet` ✓.
- **Literature file parsed:** `For_Ecodiet` sheet = **276 unique consumer→resource links for 64 consumers — exact match** ✓. `metadata` sheet generalisation rules quoted verbatim in the research file ✓ (incl. the fish-family generalisation rule).
- **Abstract-level claims verbatim:** 307 links among 61 components ✓, meta-web + five individual webs ✓, Bayesian hierarchical model unifying gut content + literature + stable isotopes ✓, bioenergetic/Lotka–Volterra stability ✓, 70% of energy through 10 taxa / 30% through 48 taxa ✓, omnivorous-fish stability story ✓.
- **Posterior matrix question closed (negative).** Research file's "not located" claim is confirmed with evidence: the paper's Data Availability statement points only to the Zenodo deposit, and the Supporting Information list (read from the published-version PDF) is Table S1 (water variables), Table S2 (network indices), Figures S1–S4 (isotopes, size-density, energy-flow proportions, metric correlations), **Data S1 (literature review)** — no link/flux matrix anywhere. The "local retry" upgrade route (data 3) does **not** exist; candidate stays data 1 / total 8 / Tier 2. Weights would require re-running the authors' model — still not allowed.
- **Predator nodes grounded.** `Hoplias_malabaricus` (11 literature-derived resources) and `Synbranchus_marmoratus` (1 literature link, Chironomidae) are genuine web components in the deposit's `For_Ecodiet`/`For_EcoDiet` taxon list — the aggregation plan's mention of them is sourced, not confabulated. Note they are literature-compilation-only nodes (not among the 145 gut-dissected fish); `Rhamdia_quelen` (Rq) *is* a gut-sampled species.

## Corrections to the research file

1. **"48 prey categories" → 44.** The gut `Original data` sheet has 44 prey columns (idx Arthropod_fragments…Unidentified_organic_material). The figure 48 counts all non-ID columns, i.e. 44 prey + 4 `Sum_*` columns.
2. **"presence/absence per individual" → numeric counts.** Cells hold prey counts (0–42; 357 non-zero occurrence cells over 145 fish). Not a presence/absence coding.
3. **"137 observed species→prey-category links" → unreproduced; recount 115.** Straightforward recount gives 115 unique species×prey-category pairs including the two non-resolved aggregate columns `Arthropod_fragments`/`Unidentified_organic_material` (106 excluding them; 157 at species×prey×site level). No counting convention in the deposit yields 137 — treat 115 as the Stage-3 starting count.
4. **"1,124 records with evidence type and source" → 654 populated records.** The `Original data` sheet's nominal 1,125 rows include ~444 empty trailing rows; populated content = 654 record rows (529 unique `link.id`, ids 1–529 non-contiguous) + a 23-row footer listing 12 "TAXA WITHOUT LITERATURE DATA" taxa.
5. **Fish-species phrasing.** The 8 gut-sampled species are small characids/knifefish/catfish (e.g. *Deuterodon iguape*, *Gymnotus pantherinus*, *Mimagoniates microlepis*, *Characidium lanei*, *Acentronichthys leptos*, *Hollandichthys multifasciatus*, *Rhamdia quelen*); *Hoplias malabaricus* and *Synbranchus marmoratus* enter the web only via the authors' literature compilation. Stage 3 must label them as literature-only nodes (*Synbranchus* has a single literature link — flag its evidentiary weight).

## Missed candidates

None. (The JAE blog post "Diversity begets stability in Atlantic rainforest stream food webs" is coverage of this same paper, not a new candidate.)

## Stage-3 notes

- Build path stands: qualitative composite union of gut-observed + literature links from the open deposit; no weights; composite badge with the authors' generalisation rules disclosed.
- Raw material is smaller than the research file implied: ~115 gut links (8 fish consumers only — invertebrate consumers are NOT gut-resolved in the deposit; their links come from the literature file and isotope inference) + 276 literature links across 64 consumers. Basal/invertebrate trophic structure rests on the literature compilation + stable-isotope file (189,971 B, not yet parsed — Stage 3 should read it).
- ≤25-node aggregation plan (→ ~22 nodes incl. fish, EPT grazers/collectors, predatory Odonata/Megaloptera, beetles, chironomids/simuliids, *Macrobrachium*, crabs, tadpoles, biofilm/leaf litter/moss/terrestrial invertebrates) remains plausible; no salmon-rule issue identified at Stage 2.
- Site coordinates for the pin: paper reports five stretches in the Cananéia watershed; exact stretch coordinates were not in the full text read — Stage 3 should take them from the deposit's `Individual Size`/`Stable Isotopes` sheets.

---

## Stage-3 implementation addendum — `atlantic-rainforest-streams` (2026-12-26)

Built per the verified spec as a **qualitative composite input-link union** from the open Zenodo 11242668 deposit (all four XLSX files re-downloaded; MD5s matched the Zenodo API `md5:` checksums). Shipped as `data/webs/freshwater/atlantic-rainforest-streams.json` (`biome: freshwater`, `provenance: composite`): **25 nodes** (8 `species` — 7 gut-sampled species + literature-only *Hoplias malabaricus* — and 17 `functional-group` pools), **146 edges, 100% qualitative**, **0 isolated nodes**. Not the posterior EcoDiet 61/307 matrix (confirmed absent from deposit and SI); zero weights used or back-computed.

Exact link accounting (all recorded in `licenseNote`):
- Literature `For_Ecodiet`: 276 unique pairs → 273 with named (non-`"NA"`) resources → minus 2 links of omitted consumers (*Synbranchus marmoratus*→Chironomidae and `Sl`→Chironomidae) = 271 → minus 7 intra-caddisfly-pool links (*Synoestropsis* self-link + 6 *Synoestropsis*→other Trichoptera) = 264 cross-pool links → **121 unique node-level edges** after pooling.
- Gut `Original data`: 115 unique species×prey-category pairs (44 prey columns, 4 `Sum_*` excluded; verified starting count 115 reproduced) → minus 3 links of unresolved fish code `Mc` (3 individuals at site 8C, never named in deposit) and 8 links to `Arthropod_fragments` / `Unidentified_organic_material` → 104 mapped links → **47 unique node-level edges** after pooling. Overlap of 22 gives 121 + 47 − 22 = **146** union edges.

Judgment calls / flags for human eyes (all disclosed in `licenseNote`):
1. **Literature generalisation inflation:** the authors' rule expanded coarse literature diets to all locally found genera, so e.g. perlid stoneflies and caddisflies carry biofilm/moss links and *Hoplias*/*Rhamdia* carry broad link lists. Composite badge + qualitative edges + prominent disclosure; consumers were not gut-sampled.
2. **Omissions:** *Synbranchus marmoratus* omitted as a node (sole link Chironomidae — single-link literature-only weight flagged at Stage 2); `Sl` omitted (unresolved abbreviation, 1 link, δ15N ~4.64 but no taxonomic identity in `Original data`); `Mc` omitted (unresolved species code); unresolved fragment columns omitted rather than forced into a taxon.
3. **`Crabs` → display name `Freshwater crabs`:** node id is `crabs`, but display name `Freshwater crabs` avoids joining a pre-existing bridged `Crabs`/`Shrimps` cross-web species-index group.
4. **Trophic levels:** structural equal-weight prey-averaging (basal producer/detritus fixed at 1.0), not isotope TP; 7 mild inversions (predatory Odonata/Megaloptera pool at 3.26 eaten by generalist fish at 2.96–3.20) disclosed.
5. **Pin:** representative watershed point −24.9, −47.9 (Stage-1 spec); exact stretch lat/lng are not reported in the open deposit or open full text (only five 2nd–3rd-order stretches <3 km apart, S8 altitudinal stretches at 24/45/88 m).

Verification: `npm run validate:data` PASS (101 webs; our file has only the 7 disclosed inversion warnings, 0 isolated-node warnings; invalid fixtures still exit 1); `npm run test:pipeline` (23 passed), `npm test` (57 passed), `npm run lint`, `npm run build` all green. Headless Chrome E2E on production build passed all checks (map pin click, freshwater card, legend dashed + label, Curated composite badge, focus view, neighbour chip refocus, aggregation statement in info panel, chain view open/close, cascade mode arm/Escape + *biofilm* removal UI showing both collapses, species pages, About Sources outbound link) with 0 page/console errors. Production `simulateRemoval` for removing `biofilm`: 2 waves, 2 collapses (Aquatic beetle larvae, Mayflies & stonefly grazers (EPT grazers)), 7 severe, 11 stressed final states.

Region archive: this was the region's only actionable `verified` row and ≥1 web shipped, so both files moved to `implemented/verified/` and `implemented/researched/`; ledger row paths updated and row flipped to `implemented` with Stage-1/Stage-2 statuses and verdicts unchanged.
