# Batch 19

Webs 181-190 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `plymouth-rockpool-webs` | **PASS** | PASS | PASS | PASS | PASS |
| `portuguese-continental-shelf` | **PASS** | PASS | PASS | PASS | PASS |
| `portuguese-tide-pools` | **PASS** | PASS | PASS | PASS | PASS |
| `potter-cove` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `prince-william-sound` | **NEEDS FIXES** | PASS | NEEDS FIXES | NEEDS FIXES | PASS |
| `rocas-atoll-reef` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `ross-sea-shelf-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `san-diego-sand-bottom-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `san-jorge-gulf` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `sanak-intertidal` | **PASS** | PASS | PASS | PASS | PASS |

## plymouth-rockpool-webs

`data/webs/marine/plymouth-rockpool-webs.json`: 19 nodes, 83 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py)
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## portuguese-continental-shelf

`data/webs/marine/portuguese-continental-shelf.json`: 25 nodes, 175 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 175/175 links equal Table S2 pooled by B×Q/B (portugal.py); TLs match Table 3
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## portuguese-tide-pools

`data/webs/marine/portuguese-tide-pools.json`: 23 nodes, 100 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py)
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## potter-cove

`data/webs/marine/potter-cove.json`: 23 nodes, 64 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. All 64 links are in the authors' later 648-link list (GitHub lsaravia/multiweb), so none is invented. Whether any link of the 2018 file is missing needs Appendix_A.xlsx (figshare 4498715)
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F098
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F053 (Medium): Shared pages mix animals that are not equivalent
- F098 (Low): 198 descriptions open by only repeating the node's name

## prince-william-sound

`data/webs/marine/prince-william-sound.json`: 19 nodes, 58 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 58 of 58 links rebuilt from the SCOR file, 0 differences; levels are the report's own (not recomputed exactly because self-feeding is left out)
- Citations: NEEDS FIXES. foodwebviz year/volume/pages wrong
- Text: NEEDS FIXES. See F079
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F050 (Low): Wrong volume, year or page numbers in citations
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs

## rocas-atoll-reef

`data/webs/marine/rocas-atoll-reef.json`: 25 nodes, 111 links, badge empirical, label "Agent C (foodweb-implement)"

- Source and links: PASS. 111 of 111 links rebuilt from EcoBase model 758 with 0 differences; biomasses and official levels match
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: NEEDS FIXES. See F079, F085, F098, F106
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs
- F085 (Low): Empty, garbled or out-of-date passages in source notes
- F098 (Low): 198 descriptions open by only repeating the node's name
- F106 (Low): Rocas Atoll: cephalopod node said to pool squids; one printed link not in the deposit version

## ross-sea-shelf-web

`data/webs/marine/ross-sea-shelf-web.json`: 24 nodes, 38 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. 38 links = Mangal 930 (44) after pooling; Fig. 5 of Smith 2007 not opened (image host blocked)
- Citations: PASS. DOI citation matches Crossref; the Mangal entry was opened and names the same paper
- Text: NEEDS FIXES. See F022
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F022 (Low): Two descriptions name foods the web does not draw

## san-diego-sand-bottom-web

`data/webs/marine/san-diego-sand-bottom-web.json`: 24 nodes, 42 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: NEEDS FIXES. See F109
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F109 (Medium): Notes say the second copy 'gives the same links', but it has more

## san-jorge-gulf

`data/webs/marine/san-jorge-gulf.json`: 22 nodes, 139 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 165 taxa to 22 groups: 139 of 139 pooled links and shares match; the 3 omitted ones are below 0.0005 as stated
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F048, F101
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F048 (Low): Notes say diets were rescaled when they were not; 'single most-eaten prey' claim tied
- F101 (Low): Small wrong or garbled statements in descriptions

## sanak-intertidal

`data/webs/marine/sanak-intertidal.json`: 25 nodes, 238 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 238/238 pooled links and all 25 TLs reproduced from the Netzschleuder copy, 235 groups/1804 links (sanak.py)
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
