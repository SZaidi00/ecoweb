# Batch 16

Webs 151-160 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `gulf-of-thailand` | **NEEDS FIXES** | PASS | PARTIAL | NEEDS FIXES | PASS |
| `hauraki-gulf` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `hudson-bay` | **PASS** | PASS | PASS | PASS | PASS |
| `icelandic-waters-ecopath` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `independencia-bay-enso-ewe` | **PASS** | PASS | PASS | PASS | PASS |
| `java-sea` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `karnataka-arabian-sea` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `kerguelen-plateau` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `kzn-bight-thukela-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `lesser-antilles-pelagic-ecopath` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |

## gulf-of-thailand

`data/webs/marine/gulf-of-thailand.json`: 25 nodes, 112 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 112 of 112 links rebuilt from EcoBase model 412 with 0 differences; biomasses and official levels match
- Citations: PARTIAL. DOI and EcoBase 412 match; the 1993 and 2003 book chapters not opened
- Text: NEEDS FIXES. See F006, F045, F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F006 (Medium): Predator counts and percentages in the text do not match the web
- F045 (Low): Percentages in descriptions refer to one member of a pool, not the node shown
- F088 (Low): Source button opens raw data, not something a visitor can read

## hauraki-gulf

`data/webs/marine/hauraki-gulf.json`: 25 nodes, 132 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 119 weighted + 13 trace links rebuilt from Table A10; 0 differences
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F064, F085, F101
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)
- F085 (Low): Empty, garbled or out-of-date passages in source notes
- F101 (Low): Small wrong or garbled statements in descriptions

## hudson-bay

`data/webs/marine/hudson-bay.json`: 25 nodes, 182 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 182/182 links equal the percentages printed in supplement S.1 (hudson.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F053 (Medium): Shared pages mix animals that are not equivalent

## icelandic-waters-ecopath

`data/webs/marine/icelandic-waters-ecopath.json`: 25 nodes, 204 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 204 links rebuilt from Tables 30-32; 0 differences; 10 rounded-away shares disclosed
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F064
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F063 (Low): Research files in the wrong folder
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)

## independencia-bay-enso-ewe

`data/webs/marine/independencia-bay-enso-ewe.json`: 20 nodes, 73 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 73/73 links equal Table 4 (1996) of the free AWI copy (taylor.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## java-sea

`data/webs/marine/java-sea.json`: 25 nodes, 174 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 174 links rebuilt from Table 3 p.306; 0 differences; misprint handling and trace cells disclosed
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F056
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F056 (Low): Misspelt Latin and common names shown without a note

## karnataka-arabian-sea

`data/webs/marine/karnataka-arabian-sea.json`: 24 nodes, 165 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. Typed from the scanned Table 3; the disclosed column repair makes every column sum to 1 and returns every printed trophic level (karnataka.py)
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F120
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F062 (Medium): The backlog list no longer matches what is built
- F120 (Low): Karnataka still has a (blocked) row although the web is built

## kerguelen-plateau

`data/webs/marine/kerguelen-plateau.json`: 25 nodes, 134 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 134 links/weights rebuilt exactly from Data Sheet 1 Tables A1/A2
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F085, F103
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F085 (Low): Empty, garbled or out-of-date passages in source notes
- F103 (Low): Pins that fall outside the habitat they stand for

## kzn-bight-thukela-ecopath

`data/webs/marine/kzn-bight-thukela-ecopath.json`: 25 nodes, 141 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 141 links and weights rebuilt from S3 Table: 0 differences.
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## lesser-antilles-pelagic-ecopath

`data/webs/marine/lesser-antilles-pelagic-ecopath.json`: 25 nodes, 171 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 171 links rebuilt from Table 3; 0 weight differences; one 0.004% share dropped without saying so
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F018
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F018 (Low): One tiny share dropped without being listed
