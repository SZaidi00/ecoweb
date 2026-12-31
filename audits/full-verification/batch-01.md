# Batch 01

Webs 1-10 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `australian-brown-web` | **UNVERIFIED** | PARTIAL | PARTIAL | PARTIAL | PASS |
| `chihuahuan-rabbit-carrion` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `freeling-springs` | **UNVERIFIED** | not started | PARTIAL | PARTIAL | PASS |
| `gulf-of-california-islands` | **NEEDS FIXES** | DEFERRED | PASS | NEEDS FIXES | PASS |
| `namib-fog-oasis` | **UNVERIFIED** | PARTIAL | PARTIAL | PARTIAL | PASS |
| `aiguillon-cove` | **NEEDS FIXES** | not started | PASS | NEEDS FIXES | PASS |
| `apalachicola-bay-ewe` | **PASS** | PASS | PASS | PASS | PASS |
| `bahia-falsa-san-quintin-parasite-web` | **NEEDS FIXES** | not started | PASS | NEEDS FIXES | PASS |
| `bahia-malaga` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `bamboung` | **PASS** | PASS | PASS | PASS | PASS |

## australian-brown-web

`data/webs/desert/australian-brown-web.json`: 19 nodes, 29 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Herbivore densities match Table S1; fauna_data.csv is on Dryad (403) and paper text is closed
- Citations: PARTIAL. 4 DOI citation(s) match; 10 citation(s) without DOI not opened yet
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## chihuahuan-rabbit-carrion

`data/webs/desert/chihuahuan-rabbit-carrion.json`: 21 nodes, 40 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## freeling-springs

`data/webs/desert/freeling-springs.json`: 17 nodes, 48 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: not started. 
- Citations: PARTIAL. 3 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns

## gulf-of-california-islands

`data/webs/desert/gulf-of-california-islands.json`: 17 nodes, 27 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: DEFERRED. The 1995 article is only a page scan on PMC and the 1996 article's open copy is at ib.berkeley.edu, which this session cannot reach
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F091
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F091 (Low): Trophic levels that do not fit the web's own links, not mentioned

## namib-fog-oasis

`data/webs/desert/namib-fog-oasis.json`: 25 nodes, 61 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Taxa match supplement Appendix 1; diet Tables 2-4 are on nature.com (blocked)
- Citations: PARTIAL. 2 DOI citation(s) match; 2 citation(s) without DOI not opened yet
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## aiguillon-cove

`data/webs/estuary/aiguillon-cove.json`: 16 nodes, 26 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: not started. 
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F064, F076
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)
- F076 (Low): Source notes shown to visitors contain build notes meant for developers

## apalachicola-bay-ewe

`data/webs/estuary/apalachicola-bay-ewe.json`: 24 nodes, 197 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 197/197 links equal the pooled supplement table (supp2.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## bahia-falsa-san-quintin-parasite-web

`data/webs/estuary/bahia-falsa-san-quintin-parasite-web.json`: 25 nodes, 140 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: not started. 
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F047
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F047 (Low): Eaten-by counts and lists that do not match the drawn links

## bahia-malaga

`data/webs/estuary/bahia-malaga.json`: 18 nodes, 48 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Web diets return all 17 trophic levels printed in the journal supplement; main-text Table 3 itself (link.springer.com/article/10.1007/s10750-017-3300-6/tables/3) needs idp.springer.com
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## bamboung

`data/webs/estuary/bamboung.json`: 25 nodes, 205 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 205 links rebuilt from Annexe 5; only the 2 disclosed trace links undrawn
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
