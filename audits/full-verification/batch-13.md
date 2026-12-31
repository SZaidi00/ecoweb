# Batch 13

Webs 121-130 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `banc-darguin` | **NEEDS FIXES** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `barents-sea` | **FAIL** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `barra-del-chuy-sandy-beach-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `beaufort-sea` | **NEEDS FIXES** | UNVERIFIED | PARTIAL | NEEDS FIXES | PASS |
| `bolinao-reef-flat-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `burgess-shale-web` | **PASS** | PASS | PASS | PASS | PASS |
| `cape-flattery-intertidal-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `cape-sandy-beach-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `cape-verde-shelf-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `ceara-tide-pool-gjbp1` | **PASS** | PASS | PASS | PASS | PASS |

## banc-darguin

`data/webs/marine/banc-darguin.json`: 25 nodes, 188 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. 188 links rebuilt from Table S2: weights match within 0.0026; 10 undisclosed tiny omissions.
- Citations: PASS. 2 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F009, F046
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F008 (Low): Ten tiny links are dropped without being mentioned
- F009 (Low): Text names a predator that does not eat octopus
- F046 (Medium): Descriptions make false claims about who eats whom

## barents-sea

`data/webs/marine/barents-sea.json`: 25 nodes, 147 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. 146 of 147 links agree with the authors' 1995 model (EcoBase 64); cod is probably missing saithe. Table 4 of CEFAS report 117 still to be opened
- Citations: PASS. EcoBase metadata opened: model number, name, year, groups, author and the cited report agree
- Text: NEEDS FIXES. See F111
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F111 (High): Cod: saithe share looks filed under benthic piscivores

## barra-del-chuy-sandy-beach-ecopath

`data/webs/marine/barra-del-chuy-sandy-beach-ecopath.json`: 20 nodes, 59 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 59/59 links equal Table S4, balanced model (dl_misc.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## beaufort-sea

`data/webs/marine/beaufort-sea.json`: 25 nodes, 162 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: UNVERIFIED. Suprenand et al. 2018 report, PDF at digitalcommons.usf.edu/msc_facpub/261 (the site refuses downloads, 403)
- Citations: PARTIAL. 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet
- Text: NEEDS FIXES. See F045
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F045 (Low): Percentages in descriptions refer to one member of a pool, not the node shown
- F062 (Medium): The backlog list no longer matches what is built

## bolinao-reef-flat-ecopath

`data/webs/marine/bolinao-reef-flat-ecopath.json`: 25 nodes, 98 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 98/98 links equal my own tracing of Fig. 2; inflows add to the printed totals (detritus line moved to moray eels is disclosed)
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## burgess-shale-web

`data/webs/marine/burgess-shale-web.json`: 25 nodes, 72 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 72 links rebuilt from Table S7 (771 links); self 5, within 12; TLs match
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## cape-flattery-intertidal-web

`data/webs/marine/cape-flattery-intertidal-web.json`: 25 nodes, 39 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## cape-sandy-beach-web

`data/webs/marine/cape-sandy-beach-web.json`: 21 nodes, 35 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Mangal entry opened; GlobalWeb list gives the same reference and pages
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## cape-verde-shelf-ecopath

`data/webs/marine/cape-verde-shelf-ecopath.json`: 25 nodes, 160 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 160 links rebuilt from Table 4; 0 differences
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## ceara-tide-pool-gjbp1

`data/webs/marine/ceara-tide-pool-gjbp1.json`: 25 nodes, 123 links, badge composite, label "Agent C (foodweb-implement)"

- Source and links: PASS. All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
