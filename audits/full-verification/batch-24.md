# Batch 24

Webs 231-240 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `bylot-island-tundra` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `herschel-island-tundra` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `high-himalaya-aeolian` | **NEEDS FIXES** | PARTIAL | PARTIAL | NEEDS FIXES | PASS |
| `midtdalsbreen-pioneer` | **NEEDS FIXES** | UNVERIFIED | PASS | NEEDS FIXES | PASS |
| `nenets-tundra` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `qassinnguit-glacier-foreland` | **FAIL** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `svalbard-metaweb` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `yamal-tundra-web` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `zackenberg-arctic-web` | **PASS** | PASS | PASS | PASS | PASS |
| `baia-da-onca` | **PASS** | PASS | PASS | PASS | PASS |

## bylot-island-tundra

`data/webs/tundra/bylot-island-tundra.json`: 19 nodes, 61 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 61 of 61 links equal Table A2 panel A (figshare 3553761, checksum matches); the one self share 0.16 left out as stated
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F098
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F098 (Low): 198 descriptions open by only repeating the node's name

## herschel-island-tundra

`data/webs/tundra/herschel-island-tundra.json`: 23 nodes, 55 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py)
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F093
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F093 (Low): The same insects are placed at different levels in three webs from one paper

## high-himalaya-aeolian

`data/webs/tundra/high-himalaya-aeolian.json`: 25 nodes, 30 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy, and Swan's Himalayan Journal article opened: it supports the aeolian half (debris, fungi, springtails, flies, spider, glacier flea). The 1961 Scientific American article itself not opened
- Citations: PARTIAL. 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F090, F096, F143
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F090 (Low): Decomposers placed at level 1 here but at level 2 elsewhere
- F096 (Medium): Descriptions that give an animal the wrong name or group
- F143 (Low): Small slips against the papers

## midtdalsbreen-pioneer

`data/webs/tundra/midtdalsbreen-pioneer.json`: 24 nodes, 37 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: UNVERIFIED. Hagvar & Pedersen 2015, Tables 1-3 (tandfonline.com, AAAR0014-046). Companion paper opened: its midge and springtail prey agree with the web
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F090, F129
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F090 (Low): Decomposers placed at level 1 here but at level 2 elsewhere
- F129 (Medium): Empirical badge although one link comes from literature and is only 'possible'

## nenets-tundra

`data/webs/tundra/nenets-tundra.json`: 24 nodes, 71 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py)
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F093, F103
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F093 (Low): The same insects are placed at different levels in three webs from one paper
- F103 (Low): Pins that fall outside the habitat they stand for

## qassinnguit-glacier-foreland

`data/webs/tundra/qassinnguit-glacier-foreland.json`: 16 nodes, 32 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. Figure 6 re-read (14, 22 and 37 prey as printed): 30 of 32 links right, 5 missing, 2 not in the source
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F046, F096, F123, F124
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F046 (Medium): Descriptions make false claims about who eats whom
- F096 (Medium): Descriptions that give an animal the wrong name or group
- F123 (High): 7 of the 32 links are wrong: 5 missing, 2 invented, including the beetle and spider eating each other
- F124 (Low): Two claims in the descriptions contradict the paper's own numbers

## svalbard-metaweb

`data/webs/tundra/svalbard-metaweb.json`: 24 nodes, 61 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. All 61 links rebuilt by hand from supplement Table S3: 0 missing, 0 extra; 11 omitted rows as stated
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F122
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F122 (Low): Seabirds node says 14 species; the table the links come from has 13

## yamal-tundra-web

`data/webs/tundra/yamal-tundra-web.json`: 22 nodes, 64 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py)
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F093
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F093 (Low): The same insects are placed at different levels in three webs from one paper

## zackenberg-arctic-web

`data/webs/tundra/zackenberg-arctic-web.json`: 25 nodes, 86 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. All 230 animal links (Table S1) and 21 plant links (own reading of Roslin Fig 2A) rebuilt: 86 of 86 match, all trophic levels match
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## baia-da-onca

`data/webs/wetland/baia-da-onca.json`: 24 nodes, 123 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 123/123 links equal pooled Annex A Table A1 (210 cells, dl_misc.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F071 (Low): Text runs out of the card for 92 webs, and 6 cards are cut by the map edge
