# Batch 12

Webs 111-120 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `magellanic-rabbit-steppe` | **FAIL** | FAIL | PASS | NEEDS FIXES | PASS |
| `schiermonnikoog-soil-succession` | **PASS** | PASS | PASS | PASS | PASS |
| `scotch-broom-silwood` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `serengeti` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `shortgrass-prairie` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `aleutian-islands-1963` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `angola-shelf` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `azores-open-ocean-ewe` | **FAIL** | NEEDS FIXES | PASS | PARTIAL | PASS |
| `baffin-bay` | **UNVERIFIED** | PASS | PARTIAL | PASS | PASS |
| `baltic-sea` | **NEEDS FIXES** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |

## magellanic-rabbit-steppe

`data/webs/grassland/magellanic-rabbit-steppe.json`: 24 nodes, 99 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: FAIL. Table 1S rebuilt: 70 non-plant links match, 2 fox links not in source
- Citations: PASS. DOI matches; the GitHub deposit was opened
- Text: NEEDS FIXES. See F096, F105
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F096 (Medium): Descriptions that give an animal the wrong name or group
- F105 (High): Magellanic steppe: two fox links are not in the source table

## schiermonnikoog-soil-succession

`data/webs/grassland/schiermonnikoog-soil-succession.json`: 17 nodes, 36 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 36 links equal Added Table 2 for the groups present in the authors' dataset file (soil.py)
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## scotch-broom-silwood

`data/webs/grassland/scotch-broom-silwood.json`: 20 nodes, 49 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. Paper opened: Appendix 1 rebuilt as 154 taxa and 370 links; 16 within pools, 354 across, 49 of 49 pooled links
- Citations: PASS. Source document opened; title, authors, year and pages match
- Text: NEEDS FIXES. See F078, F096, F139
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F078 (Medium): More webs marked empirical although their diets come from several studies
- F096 (Medium): Descriptions that give an animal the wrong name or group
- F139 (Low): Two descriptions contradict the appendix

## serengeti

`data/webs/grassland/serengeti.json`: 25 nodes, 65 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. Transcription has 86 nodes and 547 links as published; 65 of 65 drawn links match, 0 missing or extra
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F115
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns
- F115 (Low): Three small text faults

## shortgrass-prairie

`data/webs/grassland/shortgrass-prairie.json`: 17 nodes, 38 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. 38 links match Olff 2009 Fig 5a; Hunt 1987 and van Altena Table A1 (biomass) not opened
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F064, F079, F090
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F053 (Medium): Shared pages mix animals that are not equivalent
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs
- F090 (Low): Decomposers placed at level 1 here but at level 2 elsewhere

## aleutian-islands-1963

`data/webs/marine/aleutian-islands-1963.json`: 25 nodes, 179 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 179 of 179 links rebuilt from EcoBase model 252 with 0 differences; biomasses and official levels match
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: NEEDS FIXES. See F098
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F098 (Low): 198 descriptions open by only repeating the node's name

## angola-shelf

`data/webs/marine/angola-shelf.json`: 25 nodes, 116 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. 116/116 links equal the open Web of Life copy FW_003 (127 cells); the paper itself (doi 10.3989/scimar.2011.75n2309) could not be opened: the journal site's certificate fails
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F101
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns
- F101 (Low): Small wrong or garbled statements in descriptions

## azores-open-ocean-ewe

`data/webs/marine/azores-open-ocean-ewe.json`: 25 nodes, 163 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: NEEDS FIXES. Draft diets in Data Sheet 1 are transcribed correctly, but the finished table (Supp. Table 1) is open and differs: 12 links missing, 5 extra, 25 weights off (azores.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F034 (High): Built from the authors' draft diets although the finished diet table is open to download

## baffin-bay

`data/webs/marine/baffin-bay.json`: 25 nodes, 127 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 127 of 127 links agree with the authors' model (EcoBase 763) within printed rounding; 4 shares of 0.005 or less print as 0 in the report
- Citations: PARTIAL. 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## baltic-sea

`data/webs/marine/baltic-sea.json`: 16 nodes, 48 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. 48 links rebuilt from Table S2: weights match; 2 undisclosed tiny omissions.
- Citations: PASS. 6 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F005, F078
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F005 (Medium): Badge says "empirical" for an Ecopath model compiled from several studies
- F007 (Low): Two tiny links are dropped without being mentioned
- F078 (Medium): More webs marked empirical although their diets come from several studies
