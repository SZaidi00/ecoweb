# Verification — Atlantic Forest streams, Cananéia (Stage 2 of 3)

**Verified:** 2026-12-21 · **Research file:** `verified/atlantic-rainforest-streams-research.md` (moved from `researched/atlantic-rainforest-streams.md`) · **Previous record:** appendix-tier confirmation in `verified/tropical-terrestrial.md` (superseded for this candidate; that file retains the other tropical-terrestrial verdicts).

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
