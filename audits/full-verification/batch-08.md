# Batch 08

Webs 71-80 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `laguna-de-bay-fishpen-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `lake-chad` | **PASS** | PASS | PASS | PASS | PASS |
| `lake-constance-pelagic` | **PASS** | PASS | PASS | PASS | PASS |
| `lake-hayq` | **UNVERIFIED** | PARTIAL | PARTIAL | PARTIAL | PASS |
| `lake-malawi-rocky-shore` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `lake-malawi` | **PASS** | PASS | PASS | PASS | PASS |
| `lake-ontario-offshore-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `lake-qiandaohu` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `lake-texoma-cove-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `lake-trichonis-ecopath` | **UNVERIFIED** | UNVERIFIED | PASS | PARTIAL | PASS |

## laguna-de-bay-fishpen-ecopath

`data/webs/freshwater/laguna-de-bay-fishpen-ecopath.json`: 16 nodes, 52 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 52 links checked against Table 3 p.79 and Fig. 4 p.82; column-shift correction confirmed from flows
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## lake-chad

`data/webs/freshwater/lake-chad.json`: 15 nodes, 68 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 68/68 links equal my own reading of Table 2 (iclarm.py)
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## lake-constance-pelagic

`data/webs/freshwater/lake-constance-pelagic.json`: 24 nodes, 107 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 107/107 links equal the FRED 1135 table (constance.py)
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## lake-hayq

`data/webs/freshwater/lake-hayq.json`: 15 nodes, 41 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PARTIAL. DOI and Mangal entry match; the Vienna dissertation not opened
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## lake-malawi-rocky-shore

`data/webs/freshwater/lake-malawi-rocky-shore.json`: 25 nodes, 68 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. 68/68 links equal Mangal network 1466; the one left out is disclosed; the paper itself is behind a paywall
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## lake-malawi

`data/webs/freshwater/lake-malawi.json`: 25 nodes, 128 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## lake-ontario-offshore-web

`data/webs/freshwater/lake-ontario-offshore-web.json`: 22 nodes, 74 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## lake-qiandaohu

`data/webs/freshwater/lake-qiandaohu.json`: 16 nodes, 48 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. DOI citation matches Crossref; the Mangal entry was opened and names the same paper
- Text: NEEDS FIXES. See F004, F078, F082, F086, F088, F100
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F004 (Medium): Badge says "empirical" for an Ecopath model
- F078 (Medium): More webs marked empirical although their diets come from several studies
- F082 (Low): Removal percentages in source notes are first-step losses, not the final ones
- F086 (Low): Species-page counts in source notes are out of date
- F088 (Low): Source button opens raw data, not something a visitor can read
- F100 (Low): Build notes and unfinished template text in public descriptions

## lake-texoma-cove-web

`data/webs/freshwater/lake-texoma-cove-web.json`: 20 nodes, 80 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## lake-trichonis-ecopath

`data/webs/freshwater/lake-trichonis-ecopath.json`: 22 nodes, 109 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: UNVERIFIED. Petriki et al. 2021, Water 13:3329, Tables 1 and A4 (mdpi.com refuses, 403)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
