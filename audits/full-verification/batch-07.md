# Batch 07

Webs 61-70 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `duffin-creek-seasonal-webs` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `es-george-amphibian-pond-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `gatun-lake-pre-invasion` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `great-slave-lake` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `gredos-alpine-lakes` | **PASS** | PASS | PASS | PASS | PASS |
| `hardknott-gill-acid-stream-web` | **PASS** | PASS | PASS | PASS | PASS |
| `hengill-stream-webs` | **PASS** | PASS | PASS | PASS | PASS |
| `itaipu-reservoir` | **UNVERIFIED** | UNVERIFIED | PASS | PARTIAL | PASS |
| `ivishak-spring-stream` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `kentucky-springbrook-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |

## duffin-creek-seasonal-webs

`data/webs/freshwater/duffin-creek-seasonal-webs.json`: 25 nodes, 100 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## es-george-amphibian-pond-web

`data/webs/freshwater/es-george-amphibian-pond-web.json`: 24 nodes, 107 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## gatun-lake-pre-invasion

`data/webs/freshwater/gatun-lake-pre-invasion.json`: 17 nodes, 32 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## great-slave-lake

`data/webs/freshwater/great-slave-lake.json`: 19 nodes, 77 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 77/77 weights and all trophic levels equal Tables 2-3 (great_slave.py)
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F098, F100
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns
- F098 (Low): 198 descriptions open by only repeating the node's name
- F100 (Low): Build notes and unfinished template text in public descriptions

## gredos-alpine-lakes

`data/webs/freshwater/gredos-alpine-lakes.json`: 25 nodes, 108 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 108 links rebuilt from S3 (534 links) + corrected S1 names; self 3, within 2; TLs and counts match
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F062 (Medium): The backlog list no longer matches what is built

## hardknott-gill-acid-stream-web

`data/webs/freshwater/hardknott-gill-acid-stream-web.json`: 25 nodes, 112 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## hengill-stream-webs

`data/webs/freshwater/hengill-stream-webs.json`: 17 nodes, 56 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F063 (Low): Research files in the wrong folder

## itaipu-reservoir

`data/webs/freshwater/itaipu-reservoir.json`: 23 nodes, 102 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: UNVERIFIED. Angelini et al. 2006, Table 2 p. 256 (scielo.br refuses, 403; repositorio.ufrn.br refuses, 403)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## ivishak-spring-stream

`data/webs/freshwater/ivishak-spring-stream.json`: 18 nodes, 48 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. 48/48 links equal Mangal network 1526; the paper itself is behind a paywall
- Citations: PASS. DOI citation matches Crossref; the Mangal entry was opened and names the same paper
- Text: NEEDS FIXES. See F085, F098
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F085 (Low): Empty, garbled or out-of-date passages in source notes
- F098 (Low): 198 descriptions open by only repeating the node's name

## kentucky-springbrook-web

`data/webs/freshwater/kentucky-springbrook-web.json`: 24 nodes, 94 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
