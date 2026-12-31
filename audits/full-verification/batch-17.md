# Batch 17

Webs 161-170 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `leyte-gulf-reef-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `lough-hyne` | **FAIL** | FAIL | PASS | NEEDS FIXES | PASS |
| `madeira-oceanic-ewe` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `madeira-tidepool-webs` | **PASS** | PASS | PASS | PASS | PASS |
| `maputo-tide-pool-webs` | **PASS** | PASS | PASS | PASS | PASS |
| `monterey-rocky-intertidal-webs` | **PASS** | PASS | PASS | PASS | PASS |
| `moreton-bay` | **PASS** | PASS | PASS | PASS | PASS |
| `ne-venezuela-shelf-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `newfoundland-labrador-shelf-1985` | **PASS** | PASS | PASS | PASS | PASS |
| `north-sea-1981-ecopath` | **PASS** | PASS | PASS | PASS | PASS |

## leyte-gulf-reef-ecopath

`data/webs/marine/leyte-gulf-reef-ecopath.json`: 18 nodes, 96 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 96/96 links equal Table 2 (laytxt.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## lough-hyne

`data/webs/marine/lough-hyne.json`: 25 nodes, 183 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: FAIL. All 183 links reproduced only if an amphipod is counted as zooplankton; see findings
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F028, F029, F056, F080
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F028 (High): Wrong animal: a hydroid is described as a flatworm, and an amphipod is counted as zooplankton
- F029 (Medium): Descriptions contain claims the source does not support
- F056 (Low): Misspelt Latin and common names shown without a note
- F080 (Medium): Zooplankton description claims a collapse that does not happen

## madeira-oceanic-ewe

`data/webs/marine/madeira-oceanic-ewe.json`: 25 nodes, 136 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 136/136 links equal the pooled supplement table (supp2.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F043
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F043 (Medium): Seven seabream species sit in the wrong-sounding node

## madeira-tidepool-webs

`data/webs/marine/madeira-tidepool-webs.json`: 22 nodes, 88 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py)
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## maputo-tide-pool-webs

`data/webs/marine/maputo-tide-pool-webs.json`: 25 nodes, 43 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## monterey-rocky-intertidal-webs

`data/webs/marine/monterey-rocky-intertidal-webs.json`: 25 nodes, 60 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 52 links rebuilt from Mangal 1514 + 8 disclosed additions, checked against Fig. 70 and pp. 70, 72, 126, 132-134
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## moreton-bay

`data/webs/marine/moreton-bay.json`: 18 nodes, 51 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 51 of 51 links rebuilt from EcoBase model 730 with 0 differences; biomasses and official levels match
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## ne-venezuela-shelf-ecopath

`data/webs/marine/ne-venezuela-shelf-ecopath.json`: 16 nodes, 61 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 61 links match Table 4 p.292 page image cell by cell
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## newfoundland-labrador-shelf-1985

`data/webs/marine/newfoundland-labrador-shelf-1985.json`: 25 nodes, 189 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 189 of 189 links rebuilt from EcoBase model 655 with 0 differences; biomasses and official levels match
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## north-sea-1981-ecopath

`data/webs/marine/north-sea-1981-ecopath.json`: 25 nodes, 103 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 103 links rebuilt from Table 2 and Appendix 1; 0 differences
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
