# Batch 22

Webs 211-220 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `west-hawaii-reefs` | **UNVERIFIED** | not started | PASS | PARTIAL | PASS |
| `western-aleutians-otter-web` | **NEEDS FIXES** | PARTIAL | PARTIAL | NEEDS FIXES | PASS |
| `western-antarctic-peninsula` | **NEEDS FIXES** | not started | PARTIAL | NEEDS FIXES | PASS |
| `western-bering-sea` | **NEEDS FIXES** | not started | PARTIAL | NEEDS FIXES | PASS |
| `western-channel-ecopath` | **NEEDS FIXES** | not started | PARTIAL | NEEDS FIXES | PASS |
| `bialowieza-seasonal-vertebrate-web` | **NEEDS FIXES** | not started | PASS | NEEDS FIXES | PASS |
| `chaco-serrano-fragmentation` | **NEEDS FIXES** | not started | NEEDS FIXES | NEEDS FIXES | PASS |
| `duke-forest-rotting-log-webs` | **UNVERIFIED** | PARTIAL | PARTIAL | PARTIAL | PASS |
| `gearagh-forest-floor` | **PASS** | PASS | PASS | PASS | PASS |
| `hainich-beech-soil` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |

## west-hawaii-reefs

`data/webs/marine/west-hawaii-reefs.json`: 25 nodes, 159 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: not started. 
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## western-aleutians-otter-web

`data/webs/marine/western-aleutians-otter-web.json`: 15 nodes, 26 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PARTIAL. 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F098
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F098 (Low): 198 descriptions open by only repeating the node's name

## western-antarctic-peninsula

`data/webs/marine/western-antarctic-peninsula.json`: 25 nodes, 114 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: not started. 
- Citations: PARTIAL. 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F098, F102
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F098 (Low): 198 descriptions open by only repeating the node's name
- F102 (Medium): Map pin is on the wrong side of the Antarctic Peninsula

## western-bering-sea

`data/webs/marine/western-bering-sea.json`: 25 nodes, 156 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: not started. 
- Citations: PARTIAL. 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F045, F101
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F045 (Low): Percentages in descriptions refer to one member of a pool, not the node shown
- F101 (Low): Small wrong or garbled statements in descriptions

## western-channel-ecopath

`data/webs/marine/western-channel-ecopath.json`: 25 nodes, 168 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: not started. 
- Citations: PARTIAL. 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F108
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F108 (Medium): With a biome filter on, faded pins still catch the click and open webs you filtered out

## bialowieza-seasonal-vertebrate-web

`data/webs/terrestrial-forest/bialowieza-seasonal-vertebrate-web.json`: 25 nodes, 69 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: not started. 
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F085
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F085 (Low): Empty, garbled or out-of-date passages in source notes

## chaco-serrano-fragmentation

`data/webs/terrestrial-forest/chaco-serrano-fragmentation.json`: 19 nodes, 37 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: not started. 
- Citations: NEEDS FIXES. zenodo.8277940 does not exist
- Text: NEEDS FIXES. See F097
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F003 (Medium): A cited dataset DOI does not exist
- F097 (Low): Two leaf-miner texts say '0 individuals' where another node gives the count

## duke-forest-rotting-log-webs

`data/webs/terrestrial-forest/duke-forest-rotting-log-webs.json`: 24 nodes, 27 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PARTIAL. 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## gearagh-forest-floor

`data/webs/terrestrial-forest/gearagh-forest-floor.json`: 25 nodes, 112 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## hainich-beech-soil

`data/webs/terrestrial-forest/hainich-beech-soil.json`: 25 nodes, 111 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F090
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F090 (Low): Decomposers placed at level 1 here but at level 2 elsewhere
