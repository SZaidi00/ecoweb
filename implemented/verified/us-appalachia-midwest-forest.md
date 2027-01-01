# Appalachian & Midwest forests — Stage 2 verification

**Verified:** 2026-12-25 · **Research file:** `implemented/researched/us-appalachia-midwest-forest-research.md` (moved from `implemented/verified/us-appalachia-midwest-forest.md`)
**Stance:** research treated as wrong until proven right. Tier 2 spot check plus independent re-download and parsing of the Mangal matrix and a production-engine cascade test.

## Verdict table

| Candidate | Tier | Verdict | Evidence |
|---|---|---|---|
| `trelease-woods-bird-web` | 2 (score corrected 11 → 10) | **corrected** (remains actionable Tier 2, `verified`) | Citation resolves via Crossref (10.2307/1948602); matrix live and re-downloaded from Mangal API network **1506** (`/api/v2/node?network_id=1506` + `/api/v2/interaction?network_id=1506`): 34 unique nodes, 79 unique qualitative links = 53 `predation` + 25 `herbivory` + 1 `detritivore`, all `value=1`, 0 self-loops, direction `node_from` = consumer → `node_to` = resource. Story/provenance and data-quality score corrections below. |

## `trelease-woods-bird-web` — evidence and corrections

### Citation and matrix location (verified)

- **Citation real and exact:** Twomey, A. C. (Arthur C.) 1945. "The Bird Population of an Elm-Maple Forest with Special Reference to Aspection, Territorialism, and Coactions." *Ecological Monographs* **15**(2): 173–205. DOI `10.2307/1948602` (JSTOR stable `1948602`). Crossref `api.crossref.org/works/10.2307/1948602` returns exact title, author, journal, volume 15, issue 2, pages 173–205 (print date April 1945). Research's Mangal-supplied title is confirmed verbatim. Mangal `reference/122` matches author/year/DOI/pages.
- **Primary paper text not opened:** OpenAlex and Unpaywall report closed access (`is_oa: false`); Wiley PDF returns HTTP 403 Cloudflare challenge; JSTOR returns bot challenge; no repository PDF found. Cohen lab `data_url` (`digitalcommons.rockefeller.edu/.../article/1000/type/native/viewcontent`) is also Cloudflare 403 to scripts.
- **Matrix verified open via database download (permitted route):** Mangal v2 API is live and unauthenticated:
  - Network: `https://mangal.io/api/v2/network/1506` — name `twomey_1945_19341101_1506`, description `"The interactions among bird populations in an elm-maple forest (aestival period), Trelease Woods, Illinois"`, `dataset_id: 123`, `ref_id: 122`, `public: true`, `all_interactions: false`, `geom: null`, date field `1934-11-01`.
  - Nodes: `https://mangal.io/api/v2/node?network_id=1506` → **34 unique node IDs** (`original_name` values below).
  - Interactions: `https://mangal.io/api/v2/interaction?network_id=1506` → **79 rows / 79 unique `(node_from, node_to)` pairs**, 0 self-loops, all `value=1`, all `method="field observation"`, type split **53 predation / 25 herbivory / 1 detritivore** — exact match to Stage 1's node and link counts.
  - Secondary corroboration that Twomey (1945) published a Trelease Woods web: Briand & Cohen 1987 (*Science*, "Environmental Correlates of Food Chain Length") and McGarvey, Dowling & Cohen 2016 (*Am. Nat.*) cite Twomey 1945 for Trelease Woods. Their tables list a larger ~57–60-taxa whole-community web — consistent with Mangal 1506 being the **aestival bird-centred subweb**, not the full multi-season community web.

### What checks out vs what needs correction

- **Node composition (verified):** 9 basal/resource nodes (Acorns, Leaves, Sap, Plant juices, Roots, Bark, Wood, Flowers, Dead organic material — all in-degree 0 as resources and never consumers), 10 invertebrate groups (7 orders: Hemiptera, Orthoptera, Diptera, Homoptera, Lepidoptera, Coleoptera, Hymenoptera; plus Wood-borers, Weevils, and **Arachnids** [omitted from Stage 1's prose list]), 4 mammals (Rabbit, Deermice, Shrew, Fox squirrel), **9 songbird species** (Indigo bunting, Wood thrush, Maryland yellow-throat, Downy woodpecker, Red-headed woodpecker, Crested flycatcher, Tufted titmouse, White-breasted nuthatch, Red-eyed vireo), Barred owl, and Cat. All 9 birds and predators named in Stage 1 are present.
- **Correction 1 — "whole eastern deciduous-forest web" is overstated.** Mangal 1506 is the **aestival-period, bird-centred subweb** from a 24-ha woodlot remnant (Trelease Woods, ~3 mi NE of Urbana, Illinois), with `all_interactions: false`. Provenance is `empirical` (field observation qualitative matrix) for this subweb only; do not claim whole-community or multi-season completeness. Note Briand & Cohen / McGarvey list 57–60 taxa for Trelease Woods, so Stage 3 must scope `meta.name`/location honestly to the Mangal 1506 subweb.
- **Correction 2 — "songbirds between insects and owls" is mostly false structurally.** Only **3 of the 9 songbirds have any recorded predator**: Indigo bunting (eaten by Cat and Barred owl), Downy woodpecker (eaten by Barred owl), and Crested flycatcher (eaten by Red-headed woodpecker, an unusual cross-link present verbatim in the data). **6 of 9 songbirds have 0 predators** (Wood thrush, Maryland yellow-throat, Tufted titmouse, White-breasted nuthatch, Red-eyed vireo, Red-headed woodpecker), and Barred owl's only bird prey are Indigo bunting and Downy woodpecker. Only the Indigo bunting cleanly bridges insects → owl/cat. Honest story hook: an old-growth woodlot food web containing a domestic cat alongside Barred owl at the top (both mean-diet TL 3.50 on raw web), with Indigo bunting linking to both top predators.
- **Correction 3 — data-quality score 3 is too high for this matrix (3 → 2, total 11 → 10; Tier 2 unchanged at 8–11).** All edges are qualitative binary; `all_interactions: false` and predator coverage is conspicuously incomplete. Some diets are biologically implausible as complete diets (Shrew's sole recorded prey is Deermice — so removing Deermice collapses Shrew via a 100% diet loss; Coleoptera is recorded only eating Dead organic material, yet is preyed on by 7 bird species). Max mean-diet TL on raw 34-node web is 3.50; **8 of 34 nodes have 0 predators**.
- **Taxonomy hygiene for Stage 3 (verified hazard):** use Mangal `original_name` (clean label) for display, **never** Mangal `taxonomy.name`. Mangal mis-maps `Homoptera` to `Euthystira brachyptera brachyptera` (a grasshopper infraspecies), `Fox squirrel` to an infraspecies rank, and several basal/plant-part nodes have null or genus-only (`Acorns` → *Quercus*) taxonomies. Many nodes are already coarse guilds (`functional-group` kind for pooled/aggregate nodes; species `kind` only for unmerged bird/mammal species if taxon identity is clean — keep functional-group labelling conservative per house schema).
- **Map pin:** Mangal `geom` is null. Verified external pin for Trelease Woods: **40.1335, −88.1414** (Hanks 2019, *J. Econ. Entomol.* 112(5):2236, Table sites list; Smithsonian ForestGEO describes the 24-ha woodlot 3 mi NE of UIUC campus). Biome: `terrestrial-forest`.

### Aggregation feasibility (tested, not just imagined)

34 raw nodes exceeds the 25 ceiling. A **9-merge → 25-node** plan was tested on the live matrix with **0 self-loops** and **54 unique cross-group qualitative links** (79 − 25 duplicate cross-pool link instances collapsed; no within-pool predation links exist among any merged pair):

1. Sap + Plant juices → `Sap & plant juices` (identical consumer sets)
2. Bark + Wood → `Bark & wood` (identical consumer sets)
3. Wood-borers + Weevils → `Wood-borers & weevils` (identical prey and predator sets)
4. Hemiptera + Homoptera → `Hemiptera (incl. Homoptera)` (taxonomically nested; both herbivores, no cross-links)
5. Red-eyed vireo + Maryland yellow-throat → `Vireo & yellowthroat` (identical 5-prey diets, 0 predators each)
6. Tufted titmouse + White-breasted nuthatch → `Titmouse & nuthatch` (bark/foliage gleaners, no cross-links)
7. Rabbit + Fox squirrel → `Rabbit & squirrel` (herbivorous mammals, both Barred owl prey, no cross-links)
8. Downy + Red-headed woodpecker → `Woodpeckers` (only Picidae species pair)
9. Leaves + Flowers → `Leaves & flowers` (basal resource pool)

**Aggregation gates:** merges only (zero splitting → no salmon-rule invention). Disclose 25 dropped duplicate cross-pool instances as qualitative pooling and 1 mean-diet TL tie/near-inversion in the test plan (`Woodpeckers` mean TL 3.20 vs prey `Crested flycatcher` mean TL 3.20 — avoidable at Stage 3 by alternative songbird pooling or disclosed).

**Production `simulateRemoval` check (`packages/cascade/dist/cascade.js`, qualitative equal-share diets) on the tested 25-node / 54-link graph:**
- Best basal removal: `Leaves & flowers` → collapses 3 herbivores in wave 2 (`Orthoptera`, `Lepidoptera`, `Hymenoptera` — Hymenoptera eats only Leaves and Flowers in the source, so merging them concentrates its entire recorded diet into one node), severe-stresses 4, but **0 predators/birds/owl collapse** in wave 3.
- `Sap & plant juices` removal → collapses 2 (Diptera, Arachnids) across 3 waves, 0 bird collapses.
- `Deermice` removal → collapses only Shrew (artifact of Shrew's single recorded prey link); `Diptera` removal → collapses only Arachnids; `Dead organic material` → collapses only Coleoptera.
- Removing Barred owl or Cat releases prey but causes **0 collapses**. So cascade story is modest bottom-up herbivore loss and prey release, not top-predator ripple — consistent with story score 2 and corrected total **10**.

## Sweep negatives and missed candidates

- Great Smoky Mountains, Cedar Creek and Konza Prairie remain without a located food-web matrix in this file; not re-researched in Stage 2 (verify-only scope).
- **Missed candidates:** none identified during verification.
