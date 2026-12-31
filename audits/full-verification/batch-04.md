# Batch 04

Webs 31-40 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `knysna-estuary-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `long-island-ddt-estuary-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `mae-klong-estuary` | **UNVERIFIED** | UNVERIFIED | PASS | PARTIAL | PASS |
| `mandinga-lagoon` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `mondego-benthic` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `mont-saint-michel-bay` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `narragansett-bay` | **PASS** | PASS | PASS | PASS | PASS |
| `nokoue-lagoon-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `otago-harbour-intertidal` | **PASS** | PASS | PASS | PASS | PASS |
| `pamlico-oligohaline-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |

## knysna-estuary-web

`data/webs/estuary/knysna-estuary-web.json`: 15 nodes, 26 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Mangal entry opened; GlobalWeb list gives the same reference and pages
- Text: NEEDS FIXES. See F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F088 (Low): Source button opens raw data, not something a visitor can read

## long-island-ddt-estuary-web

`data/webs/estuary/long-island-ddt-estuary-web.json`: 24 nodes, 34 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## mae-klong-estuary

`data/webs/estuary/mae-klong-estuary.json`: 21 nodes, 77 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: UNVERIFIED. noaa_40650_DS1.pdf, chapter p. 1, Tables 2-4 (repository.library.noaa.gov refuses downloads, 403)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## mandinga-lagoon

`data/webs/estuary/mandinga-lagoon.json`: 20 nodes, 71 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 71 links + TLs + biomass match Table 2 p.196 and Table 1 page image; badge see findings
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F079
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F079 (Medium): Empirical badge justified by a rule that contradicts the docs

## mondego-benthic

`data/webs/estuary/mondego-benthic.json`: 24 nodes, 98 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F062 (Medium): The backlog list no longer matches what is built

## mont-saint-michel-bay

`data/webs/estuary/mont-saint-michel-bay.json`: 19 nodes, 59 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 59/59 links equal Table 3 (humboldt_msm.py)
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F091, F146
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F091 (Low): Trophic levels that do not fit the web's own links, not mentioned
- F146 (Low): More small name and wording slips

## narragansett-bay

`data/webs/estuary/narragansett-bay.json`: 15 nodes, 67 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 2018 block of Table 2 compared cell by cell by eye; 0 differences
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## nokoue-lagoon-ecopath

`data/webs/estuary/nokoue-lagoon-ecopath.json`: 25 nodes, 181 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 181/181 links equal Tables 2 and 4 of the open manuscript (lagoons.py)
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## otago-harbour-intertidal

`data/webs/estuary/otago-harbour-intertidal.json`: 25 nodes, 173 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. Rebuilt from the original data files (checksums equal the official archive): 173/173 links, 1,865 source rows; pooling and polychaete rule reproduced
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## pamlico-oligohaline-web

`data/webs/estuary/pamlico-oligohaline-web.json`: 18 nodes, 38 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Mangal entry opened; GlobalWeb list gives the same reference and pages
- Text: NEEDS FIXES. See F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F088 (Low): Source button opens raw data, not something a visitor can read
