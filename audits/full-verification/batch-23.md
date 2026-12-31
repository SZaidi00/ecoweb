# Batch 23

Webs 221-230 of 250, at commit `2affd569`. Built from `status.json` and `findings.jsonl` by `scripts/batches.py`.

| Web | Overall | Source and links | Citations | Text, place, badge | Removal and browser |
|---|---|---|---|---|---|
| `hulshorsterzand-soil-succession` | **PASS** | PASS | PASS | PASS | PASS |
| `jiron-dog-carrion` | **UNVERIFIED** | PARTIAL | PARTIAL | PARTIAL | PASS |
| `nepenthes-albomarginata-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `nepenthes-ampullaria-web` | **NEEDS FIXES** | PARTIAL | PASS | NEEDS FIXES | PASS |
| `osa-wet-toad-carrion` | **FAIL** | NEEDS FIXES | PASS | NEEDS FIXES | PASS |
| `oxshott-pine-insect-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `rasca-forest-soil` | **NEEDS FIXES** | PARTIAL | NEEDS FIXES | NEEDS FIXES | PASS |
| `sumatra-rainforest-energy-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |
| `team-tropical-mammal-webs` | **PASS** | PASS | PASS | PASS | PASS |
| `trelease-woods-bird-web` | **UNVERIFIED** | PARTIAL | PASS | PARTIAL | PASS |

## hulshorsterzand-soil-succession

`data/webs/terrestrial-forest/hulshorsterzand-soil-succession.json`: 16 nodes, 34 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. 34 links equal Added Table 2 for the groups present in the authors' dataset file (soil.py)
- Citations: PASS. 1 DOI citation(s) match the record; source without DOI opened
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## jiron-dog-carrion

`data/webs/terrestrial-forest/jiron-dog-carrion.json`: 19 nodes, 19 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PARTIAL. 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## nepenthes-albomarginata-web

`data/webs/terrestrial-forest/nepenthes-albomarginata-web.json`: 20 nodes, 44 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. DOIs match; Netzschleuder entry opened (20 nodes, 44 links)
- Text: NEEDS FIXES. See F090
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F090 (Low): Decomposers placed at level 1 here but at level 2 elsewhere

## nepenthes-ampullaria-web

`data/webs/terrestrial-forest/nepenthes-ampullaria-web.json`: 19 nodes, 55 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. DOI citation matches Crossref; the Mangal entry was opened and names the same paper
- Text: NEEDS FIXES. See F090
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F090 (Low): Decomposers placed at level 1 here but at level 2 elsewhere

## osa-wet-toad-carrion

`data/webs/terrestrial-forest/osa-wet-toad-carrion.json`: 17 nodes, 17 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: NEEDS FIXES. Paper opened: 15 links match Fig. 1; scarab-to-ant link missing, and 'fly eggs eat the toad' is not in the figure. The 39 listed species add up to the paper's 39
- Citations: PASS. DOI citation matches Crossref; the Mangal entry was opened and names the same paper
- Text: NEEDS FIXES. See F126
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F126 (High): One observed feeding link is missing and one link is not in the source

## oxshott-pine-insect-web

`data/webs/terrestrial-forest/oxshott-pine-insect-web.json`: 23 nodes, 48 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## rasca-forest-soil

`data/webs/terrestrial-forest/rasca-forest-soil.json`: 16 nodes, 76 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation, human-reviewed)"

- Source and links: PARTIAL. Guild-to-group pooling matches Supplementary Table 5 (3/3/2/6/11/7 guilds) and every food type drawn is allowed there; plot ROM13 weights need figshare 31700881
- Citations: NEEDS FIXES. Potapov pages wrong
- Text: NEEDS FIXES. See F046, F090
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
- F046 (Medium): Descriptions make false claims about who eats whom
- F050 (Low): Wrong volume, year or page numbers in citations
- F090 (Low): Decomposers placed at level 1 here but at level 2 elsewhere

## sumatra-rainforest-energy-web

`data/webs/terrestrial-forest/sumatra-rainforest-energy-web.json`: 25 nodes, 230 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Compared at the paper's own block level (Source Data): standing weights of birds, canopy and soil arthropods equal; earthworm 4.491 = paper's 5.133 x 7/8 (one site without worms); soil diets agree within 0.03; earthworm diet equal. Per-node links need figshare 24648438
- Citations: PASS. 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## team-tropical-mammal-webs

`data/webs/terrestrial-forest/team-tropical-mammal-webs.json`: 19 nodes, 42 links, badge composite, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PASS. Rebuilt from supplement sheet VB: 42 of 42 links, 0 missing, 0 extra; all levels match
- Citations: PASS. 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page)
- Text: PASS. All text read and recomputed from the web; source table opened.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip

## trelease-woods-bird-web

`data/webs/terrestrial-forest/trelease-woods-bird-web.json`: 25 nodes, 54 links, badge empirical, label "Food Web Explorer contributors (AI-assisted curation)"

- Source and links: PARTIAL. Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened.
- Citations: PASS. Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web
- Text: PARTIAL. All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full.
- App: PASS. Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip
