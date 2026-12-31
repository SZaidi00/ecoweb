# Batch 20

Webs 191-200 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `santa-barbara-kelp-forest` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `sao-paulo-tide-pool-cgp3` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `sao-paulo-tide-pool-pgubp3` | **NEEDS FIXES** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `sechura-bay-enso-ewe` | **PASS** | PASS | PASS | PASS | PASS |
| `sene-gambian-shelf` | **PASS** | PASS | PASS | PASS | PASS |
| `south-georgia-krill-foodweb` | **PASS** | PASS | PASS | PASS | PASS |
| `southern-benguela` | **NEEDS FIXES** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `southern-scotia-sea-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `st-lawrence-tide-pool-pp2i3` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `strait-of-georgia-orca-salmon-ecopath` | **PASS** | PASS | PASS | PASS | PASS |

## santa-barbara-kelp-forest

`data/webs/marine/santa-barbara-kelp-forest.json`: 25 nodes, 194 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation; independent AI audit 2026-12-20; approved by the repository owner)"

- Source and links: PASS. All 1,098 nodes and 21,956 links parsed; 194 of 194 pooled links, all pool counts, levels and the 1,585 local rows reproduce
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F084, F085, F146
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F084 (Low): Node-kind count in the source note is wrong
- F085 (Low): Empty, garbled or out-of-date passages in source notes
- F146 (Low): More small name and wording slips

## sao-paulo-tide-pool-cgp3

`data/webs/marine/sao-paulo-tide-pool-cgp3.json`: 24 nodes, 59 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F047, F089
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F047 (Low): Eaten-by counts and lists that do not match the drawn links
- F089 (Low): Prey and predator counts do not match the drawn links

## sao-paulo-tide-pool-pgubp3

`data/webs/marine/sao-paulo-tide-pool-pgubp3.json`: 21 nodes, 65 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. Every link matches GATEWAy PGUBP3; one Low text finding
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F011, F083, F089
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F011 (Low): Predator count contradicts itself
- F083 (Low): Distance between two pins stated wrongly
- F089 (Low): Prey and predator counts do not match the drawn links

## sechura-bay-enso-ewe

`data/webs/marine/sechura-bay-enso-ewe.json`: 21 nodes, 75 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 75/75 links equal Table 4 (1996) of the free AWI copy (taylor.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## sene-gambian-shelf

`data/webs/marine/sene-gambian-shelf.json`: 17 nodes, 58 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. All 58 links are in the authors' model (EcoBase 133); 54 weights equal. In the other 4, EcoBase moves 0.025 to 0.10 to discards; the paper's printed levels (3.8, 3.4, 3.3, 3.3) fit the web's values
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## south-georgia-krill-foodweb

`data/webs/marine/south-georgia-krill-foodweb.json`: 25 nodes, 121 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 121/121 links equal pooled Tables 4a-4b, base model (south_georgia.py); 2 traces of 0.00002 left out, disclosed
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## southern-benguela

`data/webs/marine/southern-benguela.json`: 25 nodes, 161 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. 161 weights match Table S4; 8 tiny links dropped without saying so; seabird TL too low
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F026, F027, F101
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F026 (Low): Eight very small links left out without saying so; anchovy/sardine sentence contradicts itself
- F027 (Low): Trophic level of 'Other seabirds' is an arithmetic artefact
- F101 (Low): Small wrong or garbled statements in descriptions

## southern-scotia-sea-web

`data/webs/marine/southern-scotia-sea-web.json`: 24 nodes, 109 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## st-lawrence-tide-pool-pp2i3

`data/webs/marine/st-lawrence-tide-pool-pp2i3.json`: 23 nodes, 86 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py)
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F081
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F081 (Medium): A limpet is described as a periwinkle-type snail

## strait-of-georgia-orca-salmon-ecopath

`data/webs/marine/strait-of-georgia-orca-salmon-ecopath.json`: 25 nodes, 142 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 142 links rebuilt from Table 2; 0 differences
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
