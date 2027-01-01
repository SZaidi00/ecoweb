# IMPLEMENTATION AUDIT — HEAD `2e5ad2b` ("north america updates")
**Date (UTC):** 2026-12-20 · **Auditor stance:** independent read-only Stage-4 audit
**Scope requested:** TARGET blank → default (`git diff HEAD` + `HEAD`) · **Scope resolved:** the working tree was clean, so the scope is commit `2e5ad2b` only. That commit contains: the new web `santa-barbara-kelp-forest` (ledger candidate of the same id, region `north-america`); a chain-path enumeration cap in `packages/cascade/src/focus.ts` and its test; matching copy in `ChainOverlay.tsx`; an `AboutPage.tsx` source entry; the ledger Implemented cell; and regenerated web and species indexes (19 new species entries, 10 modified, 0 deleted).
**Overall disposition:** **NOT APPROVED**
**Counts:** Critical 0 · High 2 · Medium 6 · Low 6 · Unverified-claim items 2 (included in the Medium count as F-08)
**Bottom line:** The web's scientific content is sound. Every one of its 196 edges, all 25 trophic levels and the full 492-species partition reproduce exactly from the source CSVs, with zero unaccounted cells and no invented weights. However, the same commit ships two High defects that users see. First, the new chain-path cap makes "Trace to producers" list 2,000 near-duplicate rows (the sea otter has only 49 distinct rows), skewed toward whichever prey sorts first, under a heading that says "Every path" and with no cap notice. Second, the species index's "Sea urchins" entry now shows a sea-star description and counts 5 or 7 ecosystems depending on the page. The tagline promises the otter → urchin → kelp cascade, but no removal collapses anything. Two non-feeding associations are drawn as "Eats". It cannot be certified that the GitHub mirror is byte-identical to Dryad v9, because Dryad refuses automated downloads.

## 1. Baseline, environment, and read-only attestation
- HEAD before = after = `2e5ad2b0befb30e73af9a1e301d462f040389fee`. `git status --short` was empty before and after the audit phase. Only gitignored paths were added (`node_modules/`, `*/dist/`, `.pytest_cache/`, `__pycache__/`), from `npm ci`, the build and the pytest run. No repo file was edited during the audit phase and nothing was committed or pushed. **Note:** this report and `audits/AUDIT-REGISTER.md` were added *after* the audit phase, at the user's explicit request.
- Versions: Node v22.23.5 (matches CI 22), Python 3.13.18 (CI uses 3.12), jsonschema 4.26.0, and the pre-installed Playwright/Chromium. The puppeteer-core/Chrome path from the brief does not exist on this Linux container, so the browser tests used Playwright as the documented equivalent.
- Scratch files are in `/tmp/claude-0/s/154870937678/scratchpad/` (`dl/`, `scripts/`, `logs/`, `shots/`).
- Out of scope: the other 87 webs, which were covered only by the repo-wide validate/zod/index checks.

## 2. Per-web audit summary table
| Candidate | Web file & meta.id | Ledger R / V / I | Nodes | Edges | Primary source & matrix | Matrix obtained? | Reconciliation | Verdict | C/H/M/L |
|---|---|---|---|---|---|---|---|---|---|
| santa-barbara-kelp-forest (Tier 1) | `data/webs/marine/santa-barbara-kelp-forest.json` (stem = id, folder = biome ✓) | researched / verified / implemented — paths resolve ✓ | 25 (2 species, 2 life-stage groups, 21 functional groups) ✓ 15–25 | 196: 0 weighted, 100% qualitative, 0 isolated, 48 TL inversions, 0 duplicate pairs, 0 self-loops | Morton et al. 2021 Sci Data 8:99; Dryad 10.25349/D9JG70 `1_Nodes.csv` + `2_Links.csv` | Yes, from the GitHub mirror `Anna-Nirvana/kelp-web` (SHA-256 matches the curator's claim). Dryad itself: 403 | 100% of cells and edges, by script | **FAIL** | 0/2/6/6 |

## 3. Findings

### F-01 · High · PROVEN DISCREPANCY · code regression / chain view
- **Location:** `packages/cascade/src/focus.ts:108-153,190-225` (added in `2e5ad2b`); `apps/web/src/components/ChainOverlay.tsx:60-104`.
- **Claim made:** `focus.ts` says "heaviest-first walk only needs enough to fill the node budget plus a representative remainder count". The overlay heading says "Every path from Sea otter down to the producers it depends on." The ledger says "rawPaths 2,000-path enumeration cap added … to unfreeze chain view; 43/43 headless-Chrome E2E checks pass".
- **Evidence:** I ran `buildDependencyChains` on all 25 nodes (using temporary audit scripts `cascade.ts` and `chain2.ts`, not retained in the repository).
  - 21 of 25 nodes return `pathsCapped: true` with **2,000 rendered paths and `omittedPaths: 0`**.
  - The overlay only shows its "…and N+ more" notice when `omittedPaths > 0`, so the cap is never disclosed.
  - Sea otter: 2,000 rows, only **49 distinct**. 1,996 rows start with "Polychaetes, brittle stars & other benthos" and 4 with "Abalone". **Sea urchins never appear** (no row passes through urchins, crabs, sea stars, etc.).
  - Sea urchins: 1,996 of 2,000 rows go via "Predatory snails & nudibranchs"; giant kelp appears as a direct row once.
  - Pinnipeds: 2,000 of 2,000 rows go via "Predatory reef fishes".
  - The cause: depth-first search in id order on all-qualitative ties exhausts the cap inside the first prey's subtree.
  - Browser check: the overlay contains 2,000 `<li>` elements, no "more paths" text, and no urchin.
  - 48 rendered rows end at a non-producer (`white-seabass → … → zooplankton`, a cycle dead end).
- **Impact:** For the flagship node, the "what it depends on" view leaves out the otter → urchin → kelp chain that the exhibit is built around, while claiming to show every path. It also floods the overlay with duplicates.
- **Remediation (not applied):**
  - De-duplicate collapsed segment sequences.
  - Enumerate breadth across direct prey (round-robin per first hop) before going deep.
  - Report `pathsCapped` in the UI even when `omittedPaths == 0`, and soften "Every path" when capped.
  - Add a test that asserts every direct prey is represented and no rendered rows are duplicates.
  - Re-run the browser check.

### F-02 · High · PROVEN DISCREPANCY · species index
- **Location:** `data/species/entries/sea-urchins.json` (description and `sourceWeb` changed in `2e5ad2b`); `SpeciesPanel.tsx:137-143` vs `SpeciesEntryPage.tsx:88`.
- **Claim made:** Entry "Sea urchins", kind functional-group, description "Ochre star (Pisaster ochraceus), pink sea star …".
- **Evidence:**
  - The component holds 7 occurrences: Gazi Bay urchins, Lough Hyne grazers *and* starfish-brittlestars, San Jorge echinoderms, **SBC `sea-stars` and SBC `sea-urchins`**, and West Hawaii urchins.
  - SBC "Sea stars" joins through the normalized key `sea stars` (Lough Hyne `starfish-brittlestars`), which already sat in the Sea-urchins component. The longest-description rule then picked the SBC sea-star text.
  - Browser: the SBC urchin and sea-star nodes both say "Appears in **5** ecosystems", while `#/species/sea-urchins` says "Appears in **7** ecosystems".
  - The merge path existed before this commit, which already showed a Lough Hyne starfish description. This commit adds two SBC nodes to the wrong entry and replaces the visible description.
- **Impact:** Users who follow "Sea urchins" land on a page describing sea stars, and the ecosystem count is wrong.
- **Remediation:** Break the transitive merge so starfish/brittlestar and echinoderm pools are not grouped with urchins (in `synonyms.json` and the relevant `alsoKnownAs`/displayName keys). Fix the count mismatch between `webCount` and `occurrences.length`. Regenerate the index.

### F-03 · Medium · JUDGMENT / POLICY CONCERN · tagline vs model behaviour
- **Location:** `meta.tagline`, "Sea otters, urchins and giant kelp anchor California's classic kelp-forest cascade…".
- **Evidence:** I ran `simulateRemoval` for all 25 nodes. **0 of 25 removals collapse any node**; the maximum is 2 severe (removing small reef fishes). Removing the sea otter marks 9 prey "released", with no knock-on to kelp. Removing giant kelp stresses 9 consumers. The sea otter is also Presence.code E (locally extirpated), and the tagline does not say so.
- **Remediation:** Reword the tagline, e.g. say the otter is historical and that Cascade mode shows structural effects only.

### F-04 · Medium · PROVEN DISCREPANCY · non-feeding links shown as "Eats"
- **Location:** edges `sea-stars → benthic-invertebrates` and `predatory-gastropods → sessile-filter-feeders`.
- **Evidence:** Both edges are supported **only** by non-predation rows in `2_Links.csv`:
  - `Arctonoe vittata` (scale worm) on `Dermasterias imbricata` and `Henricia leviuscula`: code 20, which the curator's own licenseNote calls a "commensal scale-worm host-association".
  - `Lithophaga plumula` (rock-boring date clam) on `Kelletia kelletii`: code 6.

  In the UI, "Polychaetes … & other benthos" eat sea stars and "Sessile filter feeders" eat predatory snails. The licenseNote's general caveat ("read as consumes resource from") does not make a commensal association a feeding link.
- **Remediation:** Drop rows with codes 20 and 6 between free-living nodes, or exclude these two edges. The official code definitions are still unverified (see §9).

### F-05 · Medium · PROVEN DISCREPANCY · WebPanel copy
- **Location:** `WebPanel.tsx:43-50`, using the first non-species node `giant-kelp`.
- **Evidence:** The browser shows "for example, 'Giant kelp' pools several species". Giant kelp is a `life-stage-group` of the single species *Macrocystis pyrifera*.
- **Remediation:** Choose a `functional-group` node for the example (code change), or reorder the nodes.

### F-06 · Medium · JUDGMENT / POLICY CONCERN · locality / empirical-badge framing
- **Evidence:** Of the 9,135 retained free-living links, only 1,587 have a `localities` field that mentions Santa Barbara or the Channel Islands. That count comes from a crude string match, so treat it as indicative. The first rows cite Hopkins Marine Life Refuge (Monterey), Washington, Norway and Baja. The badge tooltip reads "Comes from a single published investigation of one place". The licenseNote calls the web a "regional topological METAWEB" but never says the link evidence was compiled from literature across each species' range.
- **Remediation:** Add one sentence to the licenseNote and node notes saying that links are literature-compiled across species' ranges. Decide by human ruling whether `empirical` is the right badge.

### F-07 · Medium · JUDGMENT / POLICY CONCERN · human-gate evidence
- `meta.curator` says "(AI-assisted curation, human-reviewed)".
- The Stage-2 note 4 gate reads: "Confirm a marine slot is free, or gate on the human-review exception".
- Stage 3 resolved it by reasoning that the literal §5 rule ("≤3 … until all biomes have ≥2") has lapsed, which matches the `bylot-island-tundra` precedent.
- The only human trail is the repo owner's commit `2e5ad2b`. No review record was found. Severity is Medium because this is a preference gate, not an honesty gate. Ask a human to confirm.

### F-08 · Medium · UNVERIFIED CLAIM · source authenticity and code definitions
- Dryad `https://datadryad.org/api/v2/datasets/doi%3A10.25349%2FD9JG70` returned HTTP 403 "Forbidden" from the site itself, after the host was allowed.
- `www.nature.com` redirects to `idp.nature.com`, which is blocked.
- Mirror files: `1_Nodes.csv` is 539,989 B (SHA-256 `95604960…ffac36`) and `2_Links.csv` is 2,989,775 B (SHA-256 `68b8df51…634e11`). Both match the curator's claims.
- Strong corroboration: the mirror reproduces the abstract counts exactly (1,098 nodes, 549 free-living + 549 symbiont, 21,956 links).
- Not proven: byte-identity to Dryad v9, the meanings of interaction codes 4, 6, 14 and 20, the Presence.code definitions, the CC0 licence, and the quoted energy-transfer guidance.
- Crossref **did** verify both citations: authors, title, Sci Data 8(1):99 dated 2021-04-08 under CC BY 4.0, and Ecol Monogr 92(2):e1506 under CC BY 4.0.

### Low
- **L-01:** The `detritus-bacteria` description says "combining detritus with its bacterial decomposers at TL 1.0", but its TL is 1.25. The licenseNote explains 1.25 correctly.
- **L-02:** The legend shows "Line width = share of diet" on a web with 0 weighted edges. This is pre-existing `LegendBar` behaviour.
- **L-03:** Sea otter's iNaturalist link differs between webs (`41860-Enhydra_lutris` here vs `41438-Enhydra-lutris` in Prince William Sound). Which ID is correct is unverified because inaturalist.org is not reachable.
- **L-04:** `white-seabass` is labelled `top-consumer` but has 7 in-web predators, because its juvenile stage is preyed on. This is defensible but worth a note.
- **L-05:** The ledger's "43/43 headless-Chrome E2E checks pass" did not catch F-01 or F-05. This is a process note.
- **L-06 (pre-existing, repo-level):** `AboutPage.tsx:618` says "A consumer that loses its last food path collapses", but the engine collapses at >70% diet loss. `tokens.ts:103` says "dies out too".

## 4. Source-to-JSON reconciliation — `santa-barbara-kelp-forest`
- **Source files:** `raw.githubusercontent.com/Anna-Nirvana/kelp-web/main/data/{1_Nodes,2_Links}.csv`, HTTP 200, `text/plain`, sizes and hashes as in F-08, retrieved 2026-12-20. The mirror README says only "Force-directed visualization…" and the repo has no LICENSE file.
- **Raw tables:** 1,098 nodes (549 `free.living` covering 492 species; 549 `symbiont` covering 451 sp.IDs, while the abstract says 450 species, a source-level detail) and 21,956 links.
  - Interaction codes across all links: 1 = 8,100, 3 = 1,252, 4 = 53, 5 = 78, 6 = 351, 12 = 2,210, 14 = 9,871, 20 = 41.
  - 18 duplicate pairs, of which 4 are between free-living nodes.
  - 17 free-living self-loops.
  - Presence E: 7 free-living nodes (matches the claim). Presence I: 0 free-living nodes (matches the claim).
- **Partition accounting (cells = link rows):**

| Bucket | Rows | Disposition |
|---|---|---|
| Symbiont-touching (excluded by scope) | 12,821 | excluded, disclosed |
| Within-pool, including 17 self-loops and 4 within-pool duplicate rows | 375 | omitted; per-pool counts match the licenseNote exactly |
| Cross-pool instances | 8,760 | → 196 unique (prey pool, predator pool) pairs |
| UNACCOUNTED | **0** | |

  The free-living codes match the claim: 1 = 7,994, 3 = 1,119, 14 = 15, 20 = 4, 4 = 2, 6 = 1.
- **Edges:** 196 expected vs 196 in the JSON. 0 missing, 0 extra, 0 duplicates, 0 self-loops, 0 weights, 0 zero-weight edges.
  - 2 edges are supported only by non-predation codes (F-04).
  - 13 edges are supported only by Presence-E nodes, mostly the sea otter's (disclosed).
- **Node partition:** The pool → Node.ID / sp.ID lists in `meta.licenseNote` were parsed and checked against `1_Nodes.csv`. All 492 free-living sp.IDs are assigned exactly once, all 549 free-living Node.IDs are assigned exactly once, there are no node/species mapping inconsistencies, no symbiont is mapped, and the 25 pools equal the 25 JSON nodes. `kind` is accurate: `species` is used only for Enhydra lutris (1 node) and Pelecanus occidentalis (1 node).
- **Trophic levels:** I re-ran the stated recursion (zero-prey nodes = 1, consumer = 1 + unweighted mean prey TL, over 549 free-living nodes, converged in 43 iterations), averaged per species and then per pool. The max abs diff from the JSON is **0.00** for all 25 nodes, and there are 48 inversions, as disclosed.
- **Spot claims verified against the rows:**
  - Sea otter's prey list (urchins at confidence 1, 6 abalones, crabs, lobster, sea stars, cabezon, etc.).
  - White seabass: the adult has 4 fish prey and the juvenile has 4 mysids.
  - Brown pelican has 12 prey.
  - Urchin predators include horn shark and sheephead.
  - Every "draws food from N / eaten by M" count in the descriptions matches the JSON.
- **Metrics:** none (correct; the source has no biomass data), so the UI unit trap does not apply.
- **Provenance and citations:** Citations were verified by Crossref (F-08). `sourceUrl` = the DOI of the open paper, labelled "Machine-readable source →". The paper is not itself machine-readable, while the Dryad deposit, which would be, is login-gated. This is borderline and folded into F-08.
- **Pin:** 34.3, −119.8 lies in the Santa Barbara Channel, inside the stated boundary (−120.476 to −119.065). The browser map pin sits on the southern California coast. Biome `marine` displays as "Marine".

## 5. Cascade, focus, and chain recomputation
- 25 of 25 removals were tested. The most collapses from any single removal is **0**; 0 removals produce a collapse, and every removal affects at least 2 nodes. The strongest is small-reef-fishes: 2 severe, 9 stressed, 16 released. The sea otter gives 9 released and nothing else.
- Claimed-removal checks: the tagline's "classic cascade" is not shown by the engine (F-03). No numeric cascade claims appear elsewhere.
- Because the web is 100% qualitative, every prey gets an equal share. There are no W ≥ 1 or renormalization artefacts.
- Focus: the browser "Eats" and "Eaten by" lists for sea otter, giant kelp, sea urchins and sea stars match the edge direction. The sea otter has 0 predators, matching the JSON.
- Chains: see F-01.

## 6. Species index and generated data
- `build_index.py` on a /tmp copy produced output identical to `data/webs/index.json`. `build_species_index.py --out-dir /tmp` produced an identical index and identical entries. `synonyms.json` is untouched. No species slugs were deleted or renamed.
- Merge components that touch this web:
  - `amphipods-isopods` (with San Jorge) and `sea-otter` (with Prince William Sound) are fine.
  - `detritus` (65 occurrences) and `sharks-rays` (5) are generic pools; their merges are pre-existing.
  - `sea-urchins` is wrong (F-02).
- zod check: 88 web files, 0 failures; the index parsed OK.

## 7. Ledger, trail, human gates, conveyor
- The ledger row changed only in its Implemented cell. Stage ownership was respected, and the path resolves.
- The region `north-america` still has 3 actionable Tier-2 `verified` rows (narragansett-bay, sanak-intertidal, yellowstone-composite), so leaving both region files in `verified/` is **correct**.
- Commit scope matches its title ("north america updates").
- Human gates:

| Gate | Requirement | External human evidence | Framing truthful? | Severity |
|---|---|---|---|---|
| Marine saturation | Stage-2 note 4: confirm slot free or gate on human review | Owner commit only; no review record | licenseNote discloses the reasoning | Medium (F-07) |

- Stage-2 quality: its claims (matrix location, counts, the warning not to use GloBI `kelpforest`) held where checkable. Its "Cloudflare" access caveat was confirmed (the site's own 403).
- Reproducibility: the conversion script is not committed. The source hashes are recorded in the licenseNote.

## 8. Automated commands and browser evidence
| Command / scenario | Result |
|---|---|
| `npm run validate:data` | exit 0; 88 webs, 795 warnings repo-wide. The target has 48 inversion warnings, all source-intrinsic and disclosed (TLs reproduced). |
| `validate.py` on the target | exit 0 |
| 4 `invalid-*` fixtures | all rejected (exit 1) ✓ |
| `valid` / `warnings-only` fixtures | exit 0 / exit 0 with 2 warnings ✓ |
| `npm test` | 5 files, 47 tests passed |
| `npm run test:pipeline` | 9 Vitest tests + 23 pytest tests passed |
| `npm run lint` / `npm run build` | exit 0 / exit 0 |
| zod over all webs | 88 files, 0 failures, index ok |
| Validator/schema tampering | none in the diff (only `focus.ts` and its test changed in packages) |

Browser run: `vite preview` at `http://127.0.0.1:5199/`, a temporary `e2e.cjs` audit script, not retained in the repository.
- Map pin found and clicked → `#/web/santa-barbara-kelp-forest`, canvas present.
- Biome page lists the web.
- 25 species-list buttons, equal to 25 nodes.
- h2 equals the web name.
- `sourceUrl` anchor has `_blank` and `noopener noreferrer`.
- 4 focus deep links work.
- Chain opens and closes (F-01).
- Cascade: Escape disarms; removing the otter shows "released" lines, the disclaimer text and a working Restore.
- Species entry page (F-02).
- About entry present with correct href, rel and an accurate note.
- **0 page errors, 0 console errors, 0 failed requests, 0 HTTP ≥ 400 responses.**

Screenshots `shots/map.png` and `shots/web.png` were viewed: the pin is on the SoCal coast; band placement is 4/4/4/7/6, matching the licenseNote; labels are legible; edges are dense but readable. `chain-otter.png`, `cascade-otter.png` and `species-urchins.png` were captured and their content was checked through the DOM.

## 9. What could not be verified
- **Mirror vs Dryad v9 byte identity, CC0 licence, file manifest:** `datadryad.org` API returns 403 "Forbidden" from the site (bot protection). This would be resolved by getting the Dryad v9 file digests through a browser session and comparing them to the SHA-256 values above.
- **Interaction codes 4/6/14/20, Presence-code definitions, energy-transfer quote:** the paper page at `www.nature.com` redirects to `idp.nature.com`, which is blocked. Check against the open PMC copy or a browser.
- **Sea otter iNaturalist taxon ID:** `inaturalist.org` is not allowed.

## 10. Final disposition and remediation plan
- The web data (edges, partition, TLs) is accurate and can stay live. The **user-facing defects F-01 and F-02 should be fixed promptly**. F-01 affects every dense web that hits the cap, not only this one.
- Fix order:
  1. F-01: chain de-duplication, breadth across first hops, a cap notice, and a test.
  2. F-02: split the urchin/star merge and fix the count mismatch.
  3. F-04: remove the 2 non-feeding edges.
  4. F-05: WebPanel example node.
  5. F-03: reword the tagline.
  6. F-06: add a locality disclosure.
  7. F-07: a human confirms the saturation gate.
  8. L-01 to L-03.
- The ledger can stay `implemented` once the fixes land. No file moves are needed.
- Re-verification: re-run the chain checks on all nodes, the species-index diff, the browser scenarios for the chain and the species page, and the full validation. Whoever applies the fixes should not certify their own work.
