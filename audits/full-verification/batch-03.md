# Batch 03

Webs 21-30 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `coorong-south-lagoon` | **PASS** | PASS | PASS | PASS | PASS |
| `crystal-river-power-plant-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `ebrie-lagoon-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `elkhorn-slough-macginitie-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `florida-bay-ewe` | **PASS** | PASS | PASS | PASS | PASS |
| `gazi-bay` | **NEEDS FIXES** | UNVERIFIED | PARTIAL | NEEDS FIXES | PASS |
| `gironde-estuary` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `golfo-dulce` | **FAIL** | NEEDS FIXES | NEEDS FIXES | NEEDS FIXES | PASS |
| `gulf-of-nicoya` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `huizache-caimanero` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |

## coorong-south-lagoon

`data/webs/estuary/coorong-south-lagoon.json`: 25 nodes, 151 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 151 links rebuilt from Appendix C at 6 decimals; 0 differences; TLs and biomass match Table 4
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## crystal-river-power-plant-web

`data/webs/estuary/crystal-river-power-plant-web.json`: 15 nodes, 31 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Mangal entry opened; GlobalWeb list gives the same reference and pages
- Text: NEEDS FIXES. See F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F088 (Low): Source button opens raw data, not something a visitor can read

## ebrie-lagoon-ecopath

`data/webs/estuary/ebrie-lagoon-ecopath.json`: 25 nodes, 194 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 194/194 links equal Tables 1 and 3 of the open manuscript (lagoons.py)
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## elkhorn-slough-macginitie-web

`data/webs/estuary/elkhorn-slough-macginitie-web.json`: 25 nodes, 46 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## florida-bay-ewe

`data/webs/estuary/florida-bay-ewe.json`: 25 nodes, 148 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 148/148 links equal Table 6.3 scaled to 100%; 271 non-zero entries; trophic levels return Table 6.9 (florida_bay.py)
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## gazi-bay

`data/webs/estuary/gazi-bay.json`: 23 nodes, 108 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: UNVERIFIED. Tuda 2018 thesis 00106467-1.pdf, Table 10 p. 103 (elib.suub.uni-bremen.de answered 503)
- Citations: PARTIAL. 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F046, F079, F091, F096
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F046 (Medium): Descriptions make false claims about who eats whom
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs
- F091 (Low): Trophic levels that do not fit the web's own links, not mentioned
- F096 (Medium): Descriptions that give an animal the wrong name or group

## gironde-estuary

`data/webs/estuary/gironde-estuary.json`: 18 nodes, 67 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 67 links rebuilt from Table 3; 0 differences
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F010, F056, F064
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F010 (Low): Predator count off by one
- F056 (Low): Misspelt Latin and common names shown without a note
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)

## golfo-dulce

`data/webs/estuary/golfo-dulce.json`: 21 nodes, 110 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. Paper opened: 107 of 110 links match the printed Table 3; 1 wrong link, 2 missing (F110). Tables 1-2 biomasses and rates match
- Citations: NEEDS FIXES. Paper opened: the printed title is 'A pilot trophic model for Golfo Dulce...'; the web drops 'pilot'
- Text: NEEDS FIXES. See F046, F110, F128, F144
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F046 (Medium): Descriptions make false claims about who eats whom
- F053 (Medium): Shared pages mix animals that are not equivalent
- F110 (High): Small demersal fish are drawn eating the wrong animal, and one carangid link is missing
- F128 (Low): The cited paper title drops a word
- F144 (Medium): Fish eaten by top predators is 1,000 times too small

## gulf-of-nicoya

`data/webs/estuary/gulf-of-nicoya.json`: 21 nodes, 113 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 113/113 links equal Wolff 2006 Table 1 (118 cells, every column adds to 1.00) (caete.py)
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F047, F076, F101
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F047 (Low): Eaten-by counts and lists that do not match the drawn links
- F051 (Low): Title of a cited paper is altered
- F053 (Medium): Shared pages mix animals that are not equivalent
- F076 (Low): Source notes shown to visitors contain build notes meant for developers
- F101 (Low): Small wrong or garbled statements in descriptions

## huizache-caimanero

`data/webs/estuary/huizache-caimanero.json`: 25 nodes, 171 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F045, F089, F096
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F045 (Low): Percentages in descriptions refer to one member of a pool, not the node shown
- F089 (Low): Prey and predator counts do not match the drawn links
- F096 (Medium): Descriptions that give an animal the wrong name or group
