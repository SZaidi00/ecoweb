# Batch 22

Webs 211-220 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `west-hawaii-reefs` | **UNVERIFIED** | UNVERIFIED | PASS | PARTIAL | PASS |
| `western-aleutians-otter-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `western-antarctic-peninsula` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `western-bering-sea` | **NEEDS FIXES** | PARTIAL | PARTIAL | NEEDS FIXES | PASS |
| `western-channel-ecopath` | **NEEDS FIXES** | PASS | PARTIAL | NEEDS FIXES | PASS |
| `bialowieza-seasonal-vertebrate-web` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `chaco-serrano-fragmentation` | **NEEDS FIXES** | PARTIAL | NEEDS FIXES | NEEDS FIXES | PASS |
| `duke-forest-rotting-log-webs` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `gearagh-forest-floor` | **PASS** | PASS | PASS | PASS | PASS |
| `hainich-beech-soil` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |

## west-hawaii-reefs

`data/webs/marine/west-hawaii-reefs.json`: 25 nodes, 159 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: UNVERIFIED. jpe13105-sup-0001-AppendixS1-S5.docx, Tables S2.1-S2.2 (onlinelibrary.wiley.com). The open 2013 companion is a different 33-group model
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## western-aleutians-otter-web

`data/webs/marine/western-aleutians-otter-web.json`: 15 nodes, 26 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. DOI citation matches Crossref; the Mangal entry was opened and names the same paper
- Text: NEEDS FIXES. See F098
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F098 (Low): 198 descriptions open by only repeating the node's name

## western-antarctic-peninsula

`data/webs/marine/western-antarctic-peninsula.json`: 25 nodes, 114 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 114 of 114 links rebuilt from EcoBase model 756 with 0 differences; biomasses and official levels match
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: NEEDS FIXES. See F098, F102
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F098 (Low): 198 descriptions open by only repeating the node's name
- F102 (Medium): Map pin is on the wrong side of the Antarctic Peninsula

## western-bering-sea

`data/webs/marine/western-bering-sea.json`: 25 nodes, 156 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. All 156 links are in the authors' model (EcoBase 175), most weights equal; forage fish and squid diets differ from EcoBase but the printed level (3.4) fits the web. NOAA report table B5 still to be opened
- Citations: PARTIAL. 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F045, F101
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F045 (Low): Percentages in descriptions refer to one member of a pool, not the node shown
- F101 (Low): Small wrong or garbled statements in descriptions

## western-channel-ecopath

`data/webs/marine/western-channel-ecopath.json`: 25 nodes, 168 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 168 of 168 links agree with the author's model (EcoBase 403) within 0.003; the 5 tiny omitted links are listed in the note; levels match. Thesis scan not needed for the numbers
- Citations: PARTIAL. CEFAS report 125 confirmed by EcoBase 403; the 2006 thesis not opened
- Text: NEEDS FIXES. See F108
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F108 (Medium): With a biome filter on, faded pins still catch the click and open webs you filtered out

## bialowieza-seasonal-vertebrate-web

`data/webs/terrestrial-forest/bialowieza-seasonal-vertebrate-web.json`: 25 nodes, 69 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 69 of 69 links and weights rebuilt from the authors' archive on GitHub (tag v1.1; same archive as Zenodo 3720260): 441 summer links, 21 predators, 115 prey. Levels are curator baselines, as the note says
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F085
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F085 (Low): Empty, garbled or out-of-date passages in source notes

## chaco-serrano-fragmentation

`data/webs/terrestrial-forest/chaco-serrano-fragmentation.json`: 19 nodes, 37 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Raw data opened (checksum matches): 82 rows, 97 species, 37/37 links and all totals right. The code-to-species names are in Table S1 (jane13998-sup-0001-Supinfo.docx, onlinelibrary.wiley.com), still to be opened
- Citations: NEEDS FIXES. zenodo.8277940 does not exist
- Text: NEEDS FIXES. See F097, F127
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F003 (Medium): A cited dataset DOI does not exist
- F097 (Low): Two leaf-miner texts say '0 individuals' where another node gives the count
- F127 (Low): Two leaf-miner groups are said to have '0 individuals'

## duke-forest-rotting-log-webs

`data/webs/terrestrial-forest/duke-forest-rotting-log-webs.json`: 24 nodes, 27 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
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
