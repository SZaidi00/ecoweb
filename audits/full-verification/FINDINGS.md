# Findings

Nothing has been fixed. Ranked by severity. Generated from `findings.jsonl`.

## Critical (0)

## High (2)

### F001. The app shows "lost X% of its food" figures that are too low

- **Where:** packages/cascade/src/cascade.ts; CascadePanel "The hardest hit, X, lost N%"
- **Evidence:** The engine only reports a new loss when a group moves to a worse state, so later losses in the same state are never shown. End states match my separate implementation in all 5,574 single removals, but 1,167 displayed loss figures are more than 1 point too low. bamboung, remove phytoplankton: ethmalose and shrimps show 30.0%, true final loss 70.0%. apalachicola, remove zoobenthos: red-drum shows 4.3%, true 15.8%.
- **Proposed fix:** Report the final loss of each affected group once the cascade has finished, and use it in the summary sentence.

### F002. Both dataset DOIs, including the source link, do not exist

- **Where:** data/webs/*/azerbaijan-tetrapod-mosaic.json: meta.sourceUrl and citations
- **Evidence:** The doi.org handle service answers "not found" (code 100) for 10.5281/zenodo.5759911 (sourceUrl and second citation) and 10.5281/zenodo.3967895 (first citation). The web’s source button leads nowhere.
- **Proposed fix:** Find the correct dataset record and replace both DOIs in the web and on the About page.

## Medium (5)

### F003. A cited dataset DOI does not exist

- **Where:** data/webs/*/chaco-serrano-fragmentation.json: second citation
- **Evidence:** doi.org handle service answers "not found" (code 100) for 10.5281/zenodo.8277940.
- **Proposed fix:** Correct or remove the DOI.

### F004. Badge says "empirical" for an Ecopath model

- **Where:** data/webs/*/lake-qiandaohu.json: provenance
- **Evidence:** docs/data-format.md line 23 says that if any link or diet came from literature, "as in most Ecopath models", the web is composite. The web’s own note says diet origins (gut contents, literature or balancing) "are not independently verified". Mangal gives the method as "field observation, laboratory analysis and model".
- **Proposed fix:** Change to composite.

### F005. Badge says "empirical" for an Ecopath model compiled from several studies

- **Where:** data/webs/*/baltic-sea.json: provenance
- **Evidence:** The web cites 6 papers for one model. Tomczak et al. 2013 states it uses the Ecopath with Ecosim model of Tomczak et al. 2012. The rule in docs/data-format.md line 23 makes this composite.
- **Proposed fix:** Change to composite.

### F006. Predator counts and percentages in the text do not match the web

- **Where:** data/webs/*/gulf-of-thailand.json: scads, benthos, shrimps
- **Evidence:** scads: text "eaten by 12 predator groups", the web draws 6. benthos: text 16, drawn 14. shrimps: text 15, drawn 11; text says 20% of scad and Spanish mackerel diets, the drawn weights are 0.10 and 0.10.
- **Proposed fix:** Recount from the links and rewrite the three sentences.

### F014. The validator misses several rules it should enforce

- **Where:** scripts/pipeline/validate.py
- **Evidence:** Tested by changing valid files one at a time. Accepted without error: file name different from meta.id, a date of 2026-13-45, a sourceUrl that is not a URL, a producer at trophic level 3, a producer that eats an animal, layout heights that contradict trophic levels, and a citation made only of spaces.
- **Proposed fix:** Add checks for each.

## Low (8)

### F007. Two tiny links are dropped without being mentioned

- **Where:** data/webs/*/baltic-sea.json: licenseNote
- **Evidence:** Temora to cod and Acartia to cod pool to 0.00018 each (0.1 of the cod larvae diet; larvae are 0.2% of cod consumption). They round to 0 and are not drawn. The note does not say so.
- **Proposed fix:** Add one sentence to the note.

### F008. Ten tiny links are dropped without being mentioned

- **Where:** data/webs/*/banc-darguin.json: licenseNote
- **Evidence:** Rebuilding Table S2 gives 198 links; the web draws 188. The ten missing have pooled shares from 0.000001 to 0.00032 (for example mullets to drums-croakers 0.00032) and round to 0.000.
- **Proposed fix:** Add one sentence to the note.

### F009. Text names a predator that does not eat octopus

- **Where:** data/webs/*/banc-darguin.json: node octopus
- **Evidence:** Text: "eaten by groupers, large shelf fishes and coastal selacians". In Table S2 the Shelf L column is 0 for Octopus. The drawn predators are cephalopods 0.040, groupers 0.036, seabreams and sparids 0.012, sharks and rays 0.002.
- **Proposed fix:** Rewrite the sentence from the links.

### F010. Predator count off by one

- **Where:** data/webs/*/gironde-estuary.json: node mysids
- **Evidence:** Text "Nine predators draw on them"; the web draws 8.
- **Proposed fix:** Change to eight, or say which one is not drawn.

### F011. Predator count contradicts itself

- **Where:** data/webs/*/sao-paulo-tide-pool-pgubp3.json: node zooplankton
- **Evidence:** Text says both "eaten by eight consumers" and "7 consumer node(s)". The web draws 7.
- **Proposed fix:** Use seven.

### F012. Trophic level in the text contradicts the data

- **Where:** data/webs/*/mill-stream-chalk-web.json: node worms
- **Evidence:** Text "Trophic level 1 by definition"; data 2.0. The group is an animal (oligochaetes).
- **Proposed fix:** Say the level was set to 2 because the source records no food for it.

### F013. Trophic level in the text contradicts the data

- **Where:** data/webs/*/llanos-stream-fish-webs.json: node fish-pieces
- **Evidence:** Text "Trophic level 2 is set by the curator"; data 2.8.
- **Proposed fix:** Make the text and data agree.

### F015. CI does not run everything CONTRIBUTING says it does

- **Where:** CONTRIBUTING.md, .github/workflows/ci.yml, deploy.yml
- **Evidence:** CONTRIBUTING says CI runs exactly the listed commands, but ci.yml does not run npm run build. deploy.yml deploys on a push to main without waiting for CI.
- **Proposed fix:** Add the build step, and make deploy depend on CI.
