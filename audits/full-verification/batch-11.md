# Batch 11

Webs 101-110 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `tuesday-lake` | **FAIL** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `upper-mississippi-dam19-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `upper-peirce-reservoir` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `vilas-temporary-pond-webs` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `welsh-dee-tributaries-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `yellowstone-thermal-spring` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `yorkshire-streams-percival-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `azerbaijan-tetrapod-mosaic` | **FAIL** | PARTIAL | FAIL | NEEDS FIXES | PASS |
| `ex-arable-heathland-succession` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `ithaca-dung-insect-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |

## tuesday-lake

`data/webs/freshwater/tuesday-lake.json`: 16 nodes, 50 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. 50/50 links match GATEWAy Tuesday Lake 1984; location wrong; trophic levels follow no stated method
- Citations: PASS. 2 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F030
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F030 (High): Lake placed in the wrong US state, overruling a correct source
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns

## upper-mississippi-dam19-web

`data/webs/freshwater/upper-mississippi-dam19-web.json`: 21 nodes, 62 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## upper-peirce-reservoir

`data/webs/freshwater/upper-peirce-reservoir.json`: 22 nodes, 101 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. Authors' own matrix (supplement 2, checksum matches) opened: all 101 weights exact, levels reproduced
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F078, F100
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F078 (Medium): More webs marked empirical although their diets come from several studies
- F100 (Low): Build notes and unfinished template text in public descriptions

## vilas-temporary-pond-webs

`data/webs/freshwater/vilas-temporary-pond-webs.json`: 25 nodes, 145 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## welsh-dee-tributaries-web

`data/webs/freshwater/welsh-dee-tributaries-web.json`: 25 nodes, 93 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: NEEDS FIXES. See F109
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F109 (Medium): Notes say the second copy 'gives the same links', but it has more

## yellowstone-thermal-spring

`data/webs/freshwater/yellowstone-thermal-spring.json`: 15 nodes, 43 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## yorkshire-streams-percival-web

`data/webs/freshwater/yorkshire-streams-percival-web.json`: 25 nodes, 71 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## azerbaijan-tetrapod-mosaic

`data/webs/grassland/azerbaijan-tetrapod-mosaic.json`: 25 nodes, 219 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. 431 species confirmed; 147 of 150 guild links are in TETRA-EU 1.0. The matrix actually used (Zenodo 5759911, data-empirical-nar.zip) still has to be opened; Zenodo is refusing this server
- Citations: FAIL. 2 dataset DOIs, incl. the source link, do not exist
- Text: NEEDS FIXES. See F056, F085, F116, F118
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F002 (High): Both dataset DOIs, including the source link, do not exist
- F056 (Low): Misspelt Latin and common names shown without a note
- F085 (Low): Empty, garbled or out-of-date passages in source notes
- F116 (Medium): The web's links do not match the TETRA-EU 1.0 table it cites
- F118 (Medium): Lithuania and Anatolia are blocked because a range layer was 'never deposited', but the ledger's own Azerbaijan web was built from it

## ex-arable-heathland-succession

`data/webs/grassland/ex-arable-heathland-succession.json`: 21 nodes, 53 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 53 links in Fig.1 p.254 all match; 21 biomasses match Table 1
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F064
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)

## ithaca-dung-insect-web

`data/webs/grassland/ithaca-dung-insect-web.json`: 23 nodes, 49 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
