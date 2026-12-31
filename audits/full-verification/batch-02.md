# Batch 02

Webs 11-20 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `bandon-bay` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `barnegat-bay-ewe` | **NEEDS FIXES** | PARTIAL | PARTIAL | NEEDS FIXES | PASS |
| `brouage-mudflat` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `caete-mangrove-estuary` | **NEEDS FIXES** | PASS | NEEDS FIXES | NEEDS FIXES | PASS |
| `cape-ann-tidal-inlet-webs` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `carpinteria-salt-marsh-parasite-web` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `carretas-pereyra` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `celestun-lagoon` | **FAIL** | FAIL | PASS | NEEDS FIXES | PASS |
| `chantuto-panzacola` | **FAIL** | FAIL | NEEDS FIXES | NEEDS FIXES | PASS |
| `chesapeake-bay` | **NEEDS FIXES** | PASS | NEEDS FIXES | NEEDS FIXES | PASS |

## bandon-bay

`data/webs/estuary/bandon-bay.json`: 25 nodes, 137 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. All 137 links rebuilt from Table 5 (2016) of the open paper: 0 different; all 26 trophic levels reproduced
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F056, F098, F121, F146
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F056 (Low): Misspelt Latin and common names shown without a note
- F098 (Low): 198 descriptions open by only repeating the node's name
- F121 (Low): The note says croakers eat 5% crabs; the paper and the web both say 10%
- F146 (Low): More small name and wording slips

## barnegat-bay-ewe

`data/webs/estuary/barnegat-bay-ewe.json`: 25 nodes, 102 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. 92 of 102 links equal the finished model (EcoBase 728); amphipods, blue crab and clams use the report's starting diets. The report (hdl.handle.net/10929/106907) refuses downloads, 403
- Citations: PARTIAL. 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F112
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F112 (Medium): The web uses the report's starting diets, and the note is wrong that only one group changed in the finished model

## brouage-mudflat

`data/webs/estuary/brouage-mudflat.json`: 16 nodes, 32 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. all shares recomputed from Table 6 flows; 0 differences
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F064
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)

## caete-mangrove-estuary

`data/webs/estuary/caete-mangrove-estuary.json`: 19 nodes, 71 links, badge empirical, label "Agent C (foodweb-implement)"

- Source and links: PASS. 71 of 71 links, biomasses and levels equal EcoBase model 189
- Citations: NEEDS FIXES. one cited title altered
- Text: NEEDS FIXES. See F039, F040, F076, F078, F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F039 (Low): Note calls a correct value in the paper an anomaly
- F040 (Medium): Badge says empirical, but data were completed from other mangrove systems
- F051 (Low): Title of a cited paper is altered
- F076 (Low): Source notes shown to visitors contain build notes meant for developers
- F078 (Medium): More webs marked empirical although their diets come from several studies
- F088 (Low): Source button opens raw data, not something a visitor can read

## cape-ann-tidal-inlet-webs

`data/webs/estuary/cape-ann-tidal-inlet-webs.json`: 25 nodes, 88 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## carpinteria-salt-marsh-parasite-web

`data/webs/estuary/carpinteria-salt-marsh-parasite-web.json`: 25 nodes, 152 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. Rebuilt from the original 2011 dataset (Hechinger et al.): 2,187 species links give the same 152 links; levels, bird, fluke and mosquito counts right
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F047
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F047 (Low): Eaten-by counts and lists that do not match the drawn links

## carretas-pereyra

`data/webs/estuary/carretas-pereyra.json`: 25 nodes, 134 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 134/134 links equal Supplementary Table 2 (chiapas.py); badge is a separate finding
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F038, F045, F078
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F038 (Medium): Badge says empirical, but many diets come from other studies
- F045 (Low): Percentages in descriptions refer to one member of a pool, not the node shown
- F078 (Medium): More webs marked empirical although their diets come from several studies

## celestun-lagoon

`data/webs/estuary/celestun-lagoon.json`: 19 nodes, 90 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: FAIL. 2 printed links missing and the note explains the gap wrongly (Table 2 p.241)
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F079
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F016 (High): Two printed diet links are missing, and the note wrongly blames rounding
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs

## chantuto-panzacola

`data/webs/estuary/chantuto-panzacola.json`: 25 nodes, 147 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: FAIL. 2 links missing, 2 not in the source, 1 weight wrong; note blames the source for the web's own column slips (chiapas.py)
- Citations: NEEDS FIXES. paper title is not the real title
- Text: NEEDS FIXES. See F037, F038, F045
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F036 (High): Five numbers put in the wrong column: 2 links missing, 2 links invented, 1 weight wrong
- F037 (Low): White shrimp is not the largest invertebrate stock eaten by fish
- F038 (Medium): Badge says empirical, but many diets come from other studies
- F045 (Low): Percentages in descriptions refer to one member of a pool, not the node shown
- F049 (Medium): The cited paper's title is not its real title

## chesapeake-bay

`data/webs/estuary/chesapeake-bay.json`: 19 nodes, 47 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 47 of 47 links rebuilt from the SCOR flow file, 0 differences; levels and biomass match
- Citations: NEEDS FIXES. foodwebviz year/volume/pages wrong
- Text: NEEDS FIXES. See F064
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F050 (Low): Wrong volume, year or page numbers in citations
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)
