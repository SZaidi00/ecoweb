# Batch 18

Webs 171-180 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `north-west-shelf` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `northern-benguela` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `northern-california-current-webs` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `northern-gulf-st-lawrence-1985` | **PASS** | PASS | PASS | PASS | PASS |
| `northern-humboldt-enso-ewe` | **PASS** | PASS | PASS | PASS | PASS |
| `northern-oman-sea` | **FAIL** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `northern-south-china-sea-1970` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `oregon-washington-upwelling-pelagic-web` | **PASS** | PASS | PASS | PASS | PASS |
| `pacific-upwelling-plankton-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `pagasitikos-gulf-ecopath` | **PASS** | PASS | PASS | PASS | PASS |

## north-west-shelf

`data/webs/marine/north-west-shelf.json`: 25 nodes, 182 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 182 links rebuilt from Table 4.5.1; 0 differences; TLs and biomass match Table 7.2.1
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F056, F085
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F056 (Low): Misspelt Latin and common names shown without a note
- F085 (Low): Empty, garbled or out-of-date passages in source notes

## northern-benguela

`data/webs/marine/northern-benguela.json`: 24 nodes, 148 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 148 of 148 links equal EcoBase model 115; 13 shares of 0.00025 or less not drawn
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: NEEDS FIXES. See F048, F103, F113
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F048 (Low): Notes say diets were rescaled when they were not; 'single most-eaten prey' claim tied
- F103 (Low): Pins that fall outside the habitat they stand for
- F113 (Low): 13 very small diet shares are left out without saying so

## northern-california-current-webs

`data/webs/marine/northern-california-current-webs.json`: 25 nodes, 228 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## northern-gulf-st-lawrence-1985

`data/webs/marine/northern-gulf-st-lawrence-1985.json`: 25 nodes, 177 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 177 of 177 links rebuilt from EcoBase model 116 with 0 differences; biomasses and official levels match
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## northern-humboldt-enso-ewe

`data/webs/marine/northern-humboldt-enso-ewe.json`: 25 nodes, 110 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 110/110 links equal pooled La Nina rows of Table 3 (humboldt_msm.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## northern-oman-sea

`data/webs/marine/northern-oman-sea.json`: 16 nodes, 84 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. internal contradiction found (finding logged); Table 3 at jifro.ir/article-1-4312-en.pdf still needed
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F079, F091, F101
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F044 (High): Links do not match the web's own text; some diet shares are missing or on the wrong fish
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs
- F091 (Low): Trophic levels that do not fit the web's own links, not mentioned
- F101 (Low): Small wrong or garbled statements in descriptions

## northern-south-china-sea-1970

`data/webs/marine/northern-south-china-sea-1970.json`: 25 nodes, 225 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 225 of 225 links rebuilt from EcoBase model 410 with 0 differences; biomasses and official levels match
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: NEEDS FIXES. See F098, F103
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F098 (Low): 198 descriptions open by only repeating the node's name
- F103 (Low): Pins that fall outside the habitat they stand for

## oregon-washington-upwelling-pelagic-web

`data/webs/marine/oregon-washington-upwelling-pelagic-web.json`: 25 nodes, 88 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 88 links and weights compared with Table 5 on the page image (p. 111): 0 differences.
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## pacific-upwelling-plankton-web

`data/webs/marine/pacific-upwelling-plankton-web.json`: 16 nodes, 44 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. 44/44 links equal Mangal network 1284; the paper itself is behind a paywall
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## pagasitikos-gulf-ecopath

`data/webs/marine/pagasitikos-gulf-ecopath.json`: 25 nodes, 168 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 168 links/weights rebuilt from Table A3; the one-row repair of 2 columns confirmed (gives printed TLs 2.31, 4.46)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
