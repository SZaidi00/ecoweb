# Batch 05

Webs 41-50 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `pearl-river-estuary` | **NEEDS FIXES** | PASS | PARTIAL | NEEDS FIXES | PASS |
| `port-phillip-bay` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `rio-de-la-plata` | **FAIL** | FAIL | PASS | NEEDS FIXES | PASS |
| `san-simon-bay` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `sapelo-salt-marsh-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `seine-southern-channel` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `sirinhaem-estuary` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `st-marks-seagrass-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `tapong-bay-lagoon-ecopath` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `terminos-seagrass-mangrove` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |

## pearl-river-estuary

`data/webs/estuary/pearl-river-estuary.json`: 25 nodes, 136 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 136 of 136 links equal Table 2 (pure.port.ac.uk PDF p. 17); every column sums to 1; levels and biomasses equal Table 1
- Citations: PARTIAL. 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F048, F077, F098, F132
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F048 (Low): Notes say diets were rescaled when they were not; 'single most-eaten prey' claim tied
- F077 (Low): Note says the diets were rescaled, but they were not
- F098 (Low): 198 descriptions open by only repeating the node's name
- F132 (Low): Note says diets were rescaled, but they were not

## port-phillip-bay

`data/webs/estuary/port-phillip-bay.json`: 25 nodes, 164 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 164 of 164 links rebuilt from EcoBase model 431 with 0 differences; biomasses and official levels match
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: NEEDS FIXES. See F076, F078, F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F076 (Low): Source notes shown to visitors contain build notes meant for developers
- F078 (Medium): More webs marked empirical although their diets come from several studies
- F088 (Low): Source button opens raw data, not something a visitor can read

## rio-de-la-plata

`data/webs/estuary/rio-de-la-plata.json`: 25 nodes, 169 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: FAIL. Table 2A read from the page picture: shrimps->adult weakfish 0.171 drawn as zooplankton; 3 links not in source, 2 missing, 2 more wrong weights (rio_plata.py)
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F042, F056, F078, F085, F096, F146
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F041 (High): Adult striped weakfish is drawn eating plankton; the source says shrimps (17%)
- F042 (Medium): Several diet percentages in the descriptions are wrong
- F056 (Low): Misspelt Latin and common names shown without a note
- F078 (Medium): More webs marked empirical although their diets come from several studies
- F085 (Low): Empty, garbled or out-of-date passages in source notes
- F096 (Medium): Descriptions that give an animal the wrong name or group
- F146 (Low): More small name and wording slips

## san-simon-bay

`data/webs/estuary/san-simon-bay.json`: 25 nodes, 43 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. 40 of 43 links are in the Mangal copy (net 1567); the other 3 are the ones the note says Mangal omits. Table 3 itself needs the accepted manuscript at digital.csic.es handle 10261/44477 (blocked)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## sapelo-salt-marsh-web

`data/webs/estuary/sapelo-salt-marsh-web.json`: 20 nodes, 60 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## seine-southern-channel

`data/webs/estuary/seine-southern-channel.json`: 15 nodes, 64 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 64/64 links equal Table 2; trophic levels and biomasses equal the Fosse Sud columns (laytxt.py)
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F064
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)

## sirinhaem-estuary

`data/webs/estuary/sirinhaem-estuary.json`: 25 nodes, 153 links, badge composite, label "Agent C (foodweb-implement)"

- Source and links: PASS. 149/149 printed Table 5 cells match; the web's 5 further links are EcoBase traces <=0.0005, disclosed (wide.py)
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F098
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F098 (Low): 198 descriptions open by only repeating the node's name

## st-marks-seagrass-web

`data/webs/estuary/st-marks-seagrass-web.json`: 25 nodes, 121 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## tapong-bay-lagoon-ecopath

`data/webs/estuary/tapong-bay-lagoon-ecopath.json`: 18 nodes, 84 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: NEEDS FIXES. See F146
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F146 (Low): More small name and wording slips

## terminos-seagrass-mangrove

`data/webs/estuary/terminos-seagrass-mangrove.json`: 16 nodes, 70 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 70 links rebuilt from Table 2 p.249; 0 differences; TLs match Table 1
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F019
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F019 (Low): Impossible published flow figures repeated without a warning
- F052 (High): One species page joins two different fish
