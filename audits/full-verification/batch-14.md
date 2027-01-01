# Batch 14

Webs 131-140 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `celtic-sea-shelf` | **FAIL** | FAIL | PASS | NEEDS FIXES | PASS |
| `chatham-rise` | **NEEDS FIXES** | UNVERIFIED | PARTIAL | NEEDS FIXES | PASS |
| `chengjiang-shale-web` | **PASS** | PASS | PASS | PASS | PASS |
| `danajon-reef` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `del-mar-kelp-bed-web` | **FAIL** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `east-bass-strait` | **NEEDS FIXES** | PARTIAL | PARTIAL | NEEDS FIXES | PASS |
| `east-scotia-ridge-vents` | **NEEDS FIXES** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `eastern-bering-sea` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `eastern-chukchi-sea` | **UNVERIFIED** | UNVERIFIED | PASS | PARTIAL | PASS |
| `eastern-scotian-shelf-1980` | **PASS** | PASS | PASS | PASS | PASS |

## celtic-sea-shelf

`data/webs/marine/celtic-sea-shelf.json`: 25 nodes, 230 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: FAIL. 73 of 230 weights and 15 links differ from paper Table B2; built from another version (EcoBase 754, blocked here)
- Citations: PASS. 3 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F025, F085
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F024 (High): Diet numbers do not match the paper the web cites
- F025 (Low): Detritus is drawn eating phytoplankton
- F085 (Low): Empty, garbled or out-of-date passages in source notes

## chatham-rise

`data/webs/marine/chatham-rise.json`: 25 nodes, 118 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: UNVERIFIED. Pinkerton 2013, Appendix 22 of the Chatham Rock Phosphate application (epa.govt.nz refuses)
- Citations: PARTIAL. 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F064, F079, F085, F090, F100
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs
- F085 (Low): Empty, garbled or out-of-date passages in source notes
- F090 (Low): Decomposers placed at level 1 here but at level 2 elsewhere
- F100 (Low): Build notes and unfinished template text in public descriptions

## chengjiang-shale-web

`data/webs/marine/chengjiang-shale-web.json`: 25 nodes, 65 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 65 links rebuilt from Table S6 (559 links); self 20, within 60; TLs reproduce with the disclosed Table S8 fix
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## danajon-reef

`data/webs/marine/danajon-reef.json`: 25 nodes, 208 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 208 of 208 links rebuilt from EcoBase model 711 with 0 differences; biomasses and official levels match
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: NEEDS FIXES. See F079, F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs
- F088 (Low): Source button opens raw data, not something a visitor can read

## del-mar-kelp-bed-web

`data/webs/marine/del-mar-kelp-bed-web.json`: 21 nodes, 41 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: NEEDS FIXES. Paper opened: 28 of 41 links match Figure 9 (p. 683). 13 links and 3 nodes are not in that figure; they come from the database copy, and one of them looks like a misread line
- Citations: PASS. Source document opened; title, authors, year and pages match
- Text: NEEDS FIXES. See F141
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F141 (High): Thirteen links and three groups are not in the figure the note cites

## east-bass-strait

`data/webs/marine/east-bass-strait.json`: 25 nodes, 170 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Same groups as EcoBase 406, but that is the 2009 re-balanced version (squid, zooplankton and others changed), as the note says. FRDC report 2002-028 needed
- Citations: PARTIAL. 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F079, F085, F100
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs
- F085 (Low): Empty, garbled or out-of-date passages in source notes
- F100 (Low): Build notes and unfinished template text in public descriptions

## east-scotia-ridge-vents

`data/webs/marine/east-scotia-ridge-vents.json`: 15 nodes, 12 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. 12 links supported by Reid 2013/Marsh 2012; isotope figures match Table 3; densities and sightings belong to field E9, not E2
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F021, F085
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F021 (Medium): Field E9 observations are presented as field E2
- F085 (Low): Empty, garbled or out-of-date passages in source notes

## eastern-bering-sea

`data/webs/marine/eastern-bering-sea.json`: 25 nodes, 179 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. NOAA report opened: 179 of 179 links rebuilt from Table B4, one weight off by 0.003; self shares and Table 4 trophic levels match
- Citations: PASS. Source document opened; title, authors, year and pages match
- Text: NEEDS FIXES. See F138
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F138 (Low): Wrong 'largest' claims and one weight

## eastern-chukchi-sea

`data/webs/marine/eastern-chukchi-sea.json`: 25 nodes, 155 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: UNVERIFIED. noaa_9107_DS1.pdf, Table 2 and Table A1 pp. 165-172 (repository.library.noaa.gov refuses, 403)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## eastern-scotian-shelf-1980

`data/webs/marine/eastern-scotian-shelf-1980.json`: 25 nodes, 245 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 245 of 245 links rebuilt from EcoBase model 40 with 0 differences; biomasses and official levels match
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
