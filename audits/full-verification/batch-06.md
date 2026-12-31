# Batch 06

Webs 51-60 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `xinhuwei-estuary-dolphin-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `yellow-river-estuary` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `ythan-estuary` | **NEEDS FIXES** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `zuari-estuary-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `atlantic-rainforest-streams` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `bridge-brook-lake` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `broadstone-stream` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `chassahowitzka-spring-river-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `danjiangkou-reservoir` | **NEEDS FIXES** | UNVERIFIED | PASS | NEEDS FIXES | PASS |
| `deep-creek-desert-stream` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |

## xinhuwei-estuary-dolphin-ecopath

`data/webs/estuary/xinhuwei-estuary-dolphin-ecopath.json`: 19 nodes, 78 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 78 links and weights rebuilt from Table S4: 0 differences.
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## yellow-river-estuary

`data/webs/estuary/yellow-river-estuary.json`: 24 nodes, 90 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 90 links rebuilt from Table 2 p.151; 0 differences
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F064
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F062 (Medium): The backlog list no longer matches what is built
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)

## ythan-estuary

`data/webs/estuary/ythan-estuary.json`: 25 nodes, 127 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. 127/127 links and trophic levels match GATEWAy's copy; the web read cheddar. Low text findings
- Citations: PASS. 5 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F031
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F031 (Low): Two sentences are not true of the source

## zuari-estuary-ecopath

`data/webs/estuary/zuari-estuary-ecopath.json`: 22 nodes, 148 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 148/148 weights and all trophic levels equal Tables 2 and 4 (zuari.py)
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## atlantic-rainforest-streams

`data/webs/freshwater/atlantic-rainforest-streams.json`: 25 nodes, 146 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 146 of 146 links rebuilt from the Zenodo spreadsheets: 47 gut, 121 literature, 22 in both; 145 fish, 115 and 273 pairs; levels right
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F131
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F131 (Low): Terrestrial invertebrates 'eat' river biofilm and moss because of cockroaches only

## bridge-brook-lake

`data/webs/freshwater/bridge-brook-lake.json`: 24 nodes, 96 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. DOI citation matches Crossref; the Mangal entry was opened and names the same paper
- Text: NEEDS FIXES. See F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns
- F062 (Medium): The backlog list no longer matches what is built
- F088 (Low): Source button opens raw data, not something a visitor can read

## broadstone-stream

`data/webs/freshwater/broadstone-stream.json`: 18 nodes, 86 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 86 of 86 links rebuilt from cheddar pHWebs Broadstone (178 rows, 6 self-links); file SHA-256 equals the one in the note; both poolings are lossless
- Citations: PASS. 6 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F064
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)

## chassahowitzka-spring-river-ecopath

`data/webs/freshwater/chassahowitzka-spring-river-ecopath.json`: 25 nodes, 132 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 132 links and weights rebuilt from Table 4: 0 differences.
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## danjiangkou-reservoir

`data/webs/freshwater/danjiangkou-reservoir.json`: 22 nodes, 114 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: UNVERIFIED. Huang et al. 2025, Fishes 10:576, Tables 1-3 (mdpi.com refuses, 403)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F079, F082
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs
- F082 (Low): Removal percentages in source notes are first-step losses, not the final ones

## deep-creek-desert-stream

`data/webs/freshwater/deep-creek-desert-stream.json`: 18 nodes, 53 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
