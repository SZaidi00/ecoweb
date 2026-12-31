# Batch 25

Webs 241-250 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `culbin-sands-lagoon` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `cypress-wetland` | **PASS** | PASS | PASS | PASS | PASS |
| `florida-keys-mangrove-island-webs` | **PASS** | PASS | PASS | PASS | PASS |
| `grand-caricaie-cladietum-control` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `hwange-plankton-metaweb` | **NEEDS FIXES** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `laramie-basin-saline-wetlands` | **FAIL** | FAIL | PASS | NEEDS FIXES | PASS |
| `los-monegros-salt-lakes` | **NEEDS FIXES** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `middle-parana-floodplain` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |
| `veta-la-palma-wetland` | **NEEDS FIXES** | UNVERIFIED | PASS | NEEDS FIXES | PASS |
| `white-river-peatland-soils` | **NEEDS FIXES** | PASS | PASS | NEEDS FIXES | PASS |

## culbin-sands-lagoon

`data/webs/wetland/culbin-sands-lagoon.json`: 24 nodes, 63 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. Paper opened: every weighted and qualitative diet link equals Table 2 (p. 207) and Table 3; the bird links and biomasses come from Mendonca 2007b, Scientia Marina, still to be opened
- Citations: PASS. Source document opened; title, authors, year and pages match
- Text: NEEDS FIXES. See F056, F064, F140
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F056 (Low): Misspelt Latin and common names shown without a note
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)
- F140 (Low): Small slips against the paper's tables

## cypress-wetland

`data/webs/wetland/cypress-wetland.json`: 22 nodes, 94 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 94 of 94 links rebuilt from the wet-season flow file; the 38 others fall under the stated 0.005 cut-off
- Citations: PASS. Both given in the igraphdata manual that was opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F060 (Low): 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns

## florida-keys-mangrove-island-webs

`data/webs/wetland/florida-keys-mangrove-island-webs.json`: 25 nodes, 91 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## grand-caricaie-cladietum-control

`data/webs/wetland/grand-caricaie-cladietum-control.json`: 25 nodes, 110 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. Thesis Appendix 3.4 matrix rebuilt: 166 species, 2,082 links pool to exactly the 110 drawn links; all trophic levels recompute (caricaie.py)
- Citations: PASS. 2 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F035
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F035 (Low): Note's breakdown of left-out links does not add up

## hwange-plankton-metaweb

`data/webs/wetland/hwange-plankton-metaweb.json`: 20 nodes, 147 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. All 2,537 cells rebuilt: 147 of 147 links match, levels right. Two text problems in the findings
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F133, F134
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F133 (Low): Note undercounts the links dropped by grouping
- F134 (Medium): A calanoid copepod is probably filed under 'large rapacious cyclopoids'

## laramie-basin-saline-wetlands

`data/webs/wetland/laramie-basin-saline-wetlands.json`: 16 nodes, 38 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: FAIL. Appendix Table A1: all other diet shares match; caddisfly 0.17 should be 0.07, mayfly 0.60 should be bacteria
- Citations: PASS. 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F104
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F104 (High): Laramie wetland: caddisfly diet mixes two lake types and mayfly food points to the wrong node

## los-monegros-salt-lakes

`data/webs/wetland/los-monegros-salt-lakes.json`: 15 nodes, 37 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. 2004 paper opened: 36 of 37 links match Figure 4B; one link in the figure is missing and one link in the web is not in it. The 2001 paper itself not opened
- Citations: PASS. Source document opened; title, authors, year and pages match
- Text: NEEDS FIXES. See F142
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F142 (Medium): One link differs from the figure the note says was checked link by link

## middle-parana-floodplain

`data/webs/wetland/middle-parana-floodplain.json`: 24 nodes, 67 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. Paper opened: all 67 links follow Table 1 (or Fig. 2 for pirapita, as the note says); the macrophyte removal is the paper's own
- Citations: PASS. Source document opened; title, authors, year and pages match
- Text: NEEDS FIXES. See F135, F136
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F135 (Medium): Six descriptions and the note misread the paper's Fig. 2 diet shares
- F136 (Medium): Three fishes carry another fish's local name

## veta-la-palma-wetland

`data/webs/wetland/veta-la-palma-wetland.json`: 25 nodes, 84 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: UNVERIFIED. Walton et al. 2015, Tables 1-2 (digital.csic.es handle 10261/122436 shows a bot check)
- Citations: PASS. 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: NEEDS FIXES. See F055
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F055 (Low): Wikipedia links to the wrong taxon

## white-river-peatland-soils

`data/webs/wetland/white-river-peatland-soils.json`: 18 nodes, 36 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PASS. 36/36 links equal Table S4 Sphagnum fen control (dl_misc.py)
- Citations: PASS. 2 DOI citation(s) match the record; source without DOI opened
- Text: NEEDS FIXES. See F064, F075, F090
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F064 (High): Biomass is shown in the wrong unit for 16 webs (285 nodes)
- F075 (Low): Tagline says three waves; the collapses happen in two
- F090 (Low): Decomposers placed at level 1 here but at level 2 elsewhere
