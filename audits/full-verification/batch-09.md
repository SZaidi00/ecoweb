# Batch 09

Webs 81-90 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `lake-victoria` | **PASS** | PASS | PASS | PASS | PASS |
| `lake-vortsjarv` | **UNVERIFIED** | UNVERIFIED | PASS | PARTIAL | PASS |
| `lerderderg-intermittent-stream` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `linesville-creek-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `little-rock-lake` | **FAIL** | FAIL | PASS | NEEDS FIXES | PASS |
| `llanos-stream-fish-webs` | **NEEDS FIXES** | UNVERIFIED | PASS | NEEDS FIXES | PASS |
| `maine-forest-stream-web` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `mill-stream-chalk-web` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `minneriya-reservoir-fish-web` | **PASS** | PASS | PASS | PASS | PASS |
| `mulgrave-river` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |

## lake-victoria

`data/webs/freshwater/lake-victoria.json`: 16 nodes, 96 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 96/96 links equal my own reading of Table 2, 1985-86 rows (iclarm.py)
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F062 (Medium): The backlog list no longer matches what is built

## lake-vortsjarv

`data/webs/freshwater/lake-vortsjarv.json`: 23 nodes, 106 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: UNVERIFIED. tinw_a_2031813_sm5047.docx, Table S1 (figshare 19089959, blocked here)
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## lerderderg-intermittent-stream

`data/webs/freshwater/lerderderg-intermittent-stream.json`: 21 nodes, 50 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. 50/50 links equal Mangal network 1089; the paper itself is behind a paywall
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F088 (Low): Source button opens raw data, not something a visitor can read

## linesville-creek-web

`data/webs/freshwater/linesville-creek-web.json`: 19 nodes, 28 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## little-rock-lake

`data/webs/freshwater/little-rock-lake.json`: 20 nodes, 142 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: FAIL. Names and links in the source file are misaligned; see the Critical finding
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F033
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F033 (Critical): The species names in the source file do not belong to its links, so almost every link in this web is attached to the wrong animal
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns

## llanos-stream-fish-webs

`data/webs/freshwater/llanos-stream-fish-webs.json`: 25 nodes, 158 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: UNVERIFIED. Peterson et al. 2017, supplement Table S3 (scielo.br refuses, 403)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F013
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F013 (Low): Trophic level in the text contradicts the data

## maine-forest-stream-web

`data/webs/freshwater/maine-forest-stream-web.json`: 25 nodes, 100 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 100 of 100 pooled links, all pool counts and levels rebuilt from GlobalWeb web 215; Web of Life copy has the same 343 links
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: NEEDS FIXES. See F100
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F100 (Low): Build notes and unfinished template text in public descriptions

## mill-stream-chalk-web

`data/webs/freshwater/mill-stream-chalk-web.json`: 25 nodes, 193 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F012
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F012 (Low): Trophic level in the text contradicts the data

## minneriya-reservoir-fish-web

`data/webs/freshwater/minneriya-reservoir-fish-web.json`: 25 nodes, 89 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 89 weights rebuilt from Table 3 (28 species); 0 differences; TLs, counts, Ti note all reproduce
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## mulgrave-river

`data/webs/freshwater/mulgrave-river.json`: 24 nodes, 82 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. DOI citation matches Crossref; the Mangal entry was opened and names the same paper
- Text: NEEDS FIXES. See F088
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F088 (Low): Source button opens raw data, not something a visitor can read
