# Batch 10

Webs 91-100 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `nz-pine-harvest-stream-webs` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `nz-stream-webs` | **PASS** | PASS | PASS | PASS | PASS |
| `ovre-heimdalsvatn` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `peri-lake-coastal-web` | **PASS** | PASS | PASS | PASS | PASS |
| `potreirinho-creek` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `rheidol-stream-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `river-cam-fish-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `sitios-novos-reservoir` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `skipwith-pond` | **PASS** | PASS | PASS | PASS | PASS |
| `tapajos-river` | **PASS** | PASS | PASS | PASS | PASS |

## nz-pine-harvest-stream-webs

`data/webs/freshwater/nz-pine-harvest-stream-webs.json`: 23 nodes, 64 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## nz-stream-webs

`data/webs/freshwater/nz-stream-webs.json`: 25 nodes, 131 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## ovre-heimdalsvatn

`data/webs/freshwater/ovre-heimdalsvatn.json`: 22 nodes, 39 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## peri-lake-coastal-web

`data/webs/freshwater/peri-lake-coastal-web.json`: 25 nodes, 143 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. All 928 January links of Appendix S2 rebuilt and pooled: 143 of 143 match; 418 gut and 510 literature links, 97 source nodes, levels match the drawn web
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## potreirinho-creek

`data/webs/freshwater/potreirinho-creek.json`: 25 nodes, 100 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. DOI citation matches Crossref; the Mangal entry was opened and names the same paper
- Text: NEEDS FIXES. See F088, F096
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F088 (Low): Source button opens raw data, not something a visitor can read
- F096 (Medium): Descriptions that give an animal the wrong name or group

## rheidol-stream-web

`data/webs/freshwater/rheidol-stream-web.json`: 25 nodes, 131 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F055, F086
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F055 (Low): Wikipedia links to the wrong taxon
- F086 (Low): Species-page counts in source notes are out of date

## river-cam-fish-web

`data/webs/freshwater/river-cam-fish-web.json`: 22 nodes, 48 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F086
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F086 (Low): Species-page counts in source notes are out of date

## sitios-novos-reservoir

`data/webs/freshwater/sitios-novos-reservoir.json`: 25 nodes, 122 links, badge empirical, label "Agent C (foodweb-implement)"

- Source and links: PASS. 122 of 122 links rebuilt from EcoBase model 744 with 0 differences; biomasses and official levels match
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: NEEDS FIXES. See F079, F098
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs
- F098 (Low): 198 descriptions open by only repeating the node's name

## skipwith-pond

`data/webs/freshwater/skipwith-pond.json`: 22 nodes, 158 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 158 of 158 pooled links and the 195/185 evidence split rebuilt from GlobalWeb web 351
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F062 (Medium): The backlog list no longer matches what is built

## tapajos-river

`data/webs/freshwater/tapajos-river.json`: 24 nodes, 154 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 154/154 links equal the pooled supplement table (supp2.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
