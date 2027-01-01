# Batch 21

Webs 201-210 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `taputeranga-reef` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `tasmanian-seamounts` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `tasmanian-waters` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `thermaikos-gulf-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `torch-bay-intertidal-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `tropical-epipelagic-parin-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `uvea-atoll` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `visayan-sea-ewe` | **PASS** | PASS | PASS | PASS | PASS |
| `weddell-sea` | **FAIL** | FAIL | PASS | NEEDS FIXES | PASS |
| `west-greenland-shelf` | **FAIL** | FAIL | PASS | PARTIAL | PASS |

## taputeranga-reef

`data/webs/marine/taputeranga-reef.json`: 24 nodes, 72 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 72 links + 5 self-loops match Table 2 page image cell by cell
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F064, F085, F101
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)
- F085 (Low): Empty, garbled or out-of-date passages in source notes
- F101 (Low): Small wrong or garbled statements in descriptions

## tasmanian-seamounts

`data/webs/marine/tasmanian-seamounts.json`: 25 nodes, 110 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 110 of 110 links rebuilt from EcoBase model 407 with 0 differences; biomasses and official levels match
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: NEEDS FIXES. See F079, F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs
- F088 (Low): Source button opens raw data, not something a visitor can read

## tasmanian-waters

`data/webs/marine/tasmanian-waters.json`: 25 nodes, 144 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 144 of 144 links rebuilt from EcoBase model 703 with 0 differences; biomasses and official levels match
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: NEEDS FIXES. See F079, F088, F098, F099, F103, F114
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs
- F088 (Low): Source button opens raw data, not something a visitor can read
- F098 (Low): 198 descriptions open by only repeating the node's name
- F099 (Low): Raw HTML code shown to readers
- F103 (Low): Pins that fall outside the habitat they stand for
- F114 (Low): Note is wrong that every consumer group has an Import share

## thermaikos-gulf-ecopath

`data/webs/marine/thermaikos-gulf-ecopath.json`: 25 nodes, 169 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 169/169 links equal Table A3 pooled by B×Q/B; the 22 undrawn grey-cell links in the note confirmed from the page image (greek.py, grey.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## torch-bay-intertidal-web

`data/webs/marine/torch-bay-intertidal-web.json`: 25 nodes, 43 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. DOI citation matches Crossref; the Mangal entry was opened and names the same paper
- Text: NEEDS FIXES. See F098
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F098 (Low): 198 descriptions open by only repeating the node's name

## tropical-epipelagic-parin-web

`data/webs/marine/tropical-epipelagic-parin-web.json`: 19 nodes, 52 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Mangal entry opened; GlobalWeb list gives the same reference and pages
- Text: NEEDS FIXES. See F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F088 (Low): Source button opens raw data, not something a visitor can read

## uvea-atoll

`data/webs/marine/uvea-atoll.json`: 25 nodes, 93 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 93 links rebuilt from Appendix B p.162; 0 differences
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F096
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F096 (Medium): Descriptions that give an animal the wrong name or group

## visayan-sea-ewe

`data/webs/marine/visayan-sea-ewe.json`: 25 nodes, 190 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 190 links/weights rebuilt exactly from Table S2 + Table 3
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## weddell-sea

`data/webs/marine/weddell-sea.json`: 21 nodes, 45 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: FAIL. Compared with the full source web in GATEWAy; see the Critical finding
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F032
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F032 (Critical): The web was not built from the source: links are missing or absent from it, a whole fish community is left out, and the text misdescribes the source
- F053 (Medium): Shared pages mix animals that are not equivalent
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns

## west-greenland-shelf

`data/webs/marine/west-greenland-shelf.json`: 22 nodes, 119 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: FAIL. 1 printed link missing (Table 2 p.117)
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F017 (High): Printed link Greenland halibut (adult) to toothed whales is missing
