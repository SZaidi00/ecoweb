# Batch 15

Webs 141-150 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `eastern-tropical-pacific-tuna-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `eritrea-reef-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `falkland-shelf-squid-ewe` | **NEEDS FIXES** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `faroe-shelf-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `french-frigate-shoals` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `gom-seep-macrobenthos` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `guaymas-seep-clam-bed` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `gulf-of-corinth-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `gulf-of-gabes-ecopath` | **PASS** | PASS | PASS | PASS | PASS |
| `gulf-of-maine-1977-ecopath` | **PASS** | PASS | PASS | PASS | PASS |

## eastern-tropical-pacific-tuna-ecopath

`data/webs/marine/eastern-tropical-pacific-tuna-ecopath.json`: 25 nodes, 170 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 170 links rebuilt from Table 3a; the 5 misplaced printed cells confirmed on the page and disclosed; 0 differences
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## eritrea-reef-ecopath

`data/webs/marine/eritrea-reef-ecopath.json`: 19 nodes, 138 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 138/138 links equal Table 2 (laytxt.py); all columns add to 1.00
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## falkland-shelf-squid-ewe

`data/webs/marine/falkland-shelf-squid-ewe.json`: 25 nodes, 157 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: NEEDS FIXES. 157 links and weights rebuilt exactly from Table S2 csv + Table 4; 1 disclosed tiny omission; 'Diet by weight' wording wrong
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F023
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F023 (Medium): Descriptions say 'Diet by weight', but the source used frequency of occurrence

## faroe-shelf-ecopath

`data/webs/marine/faroe-shelf-ecopath.json`: 20 nodes, 119 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 119/119 links equal Table 2 (laytxt.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## french-frigate-shoals

`data/webs/marine/french-frigate-shoals.json`: 15 nodes, 42 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. Paper opened: every drawn link and weight equals Table 1 p. 6; five self shares and all biomasses match Tables 3-4 (bottom fishes 377 confirmed from Fig. 1)
- Citations: PASS. Source document opened; title, authors, year and pages match
- Text: NEEDS FIXES. See F046, F064, F095, F137
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F046 (Medium): Descriptions make false claims about who eats whom
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)
- F095 (Medium): Reef fishes text describes a different fish group
- F137 (Low): Text claims the paper does not make

## gom-seep-macrobenthos

`data/webs/marine/gom-seep-macrobenthos.json`: 16 nodes, 28 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. USGS report opened (ch. 3-4): every feeding link follows the isotope text in sections 3.3.3 and 3.4; site depths, positions, core counts and abundance shares match Tables 3.1-3.2 and section 4.3
- Citations: PASS. Source document opened; title, authors, year and pages match
- Text: NEEDS FIXES. See F143
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F143 (Low): Small slips against the papers

## guaymas-seep-clam-bed

`data/webs/marine/guaymas-seep-clam-bed.json`: 21 nodes, 18 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 18 links match Table 4 and p. text for S_VesA; every isotope figure matches S1 Table
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F020
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F020 (Low): Four animals drawn with no food, and the note does not say so

## gulf-of-corinth-ecopath

`data/webs/marine/gulf-of-corinth-ecopath.json`: 25 nodes, 183 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 183/183 links equal Table S2 pooled (greek.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## gulf-of-gabes-ecopath

`data/webs/marine/gulf-of-gabes-ecopath.json`: 25 nodes, 157 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 157/157 links equal the pooled supplement table (supp2.py)
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## gulf-of-maine-1977-ecopath

`data/webs/marine/gulf-of-maine-1977-ecopath.json`: 25 nodes, 142 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 142 links rebuilt from Tables 2-41 and text diets; weighted pools recomputed
- Citations: PASS. 0 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
