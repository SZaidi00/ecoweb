# Findings

Nothing has been fixed. Ranked by severity. Generated from `findings.jsonl`.

## Critical (0)

## High (4)

### F001. The app shows "lost X% of its food" figures that are too low

- **Where:** packages/cascade/src/cascade.ts; CascadePanel "The hardest hit, X, lost N%"
- **Evidence:** The engine only reports a new loss when a group moves to a worse state, so later losses in the same state are never shown. End states match my separate implementation in all 5,574 single removals, but 1,167 displayed loss figures are more than 1 point too low. bamboung, remove phytoplankton: ethmalose and shrimps show 30.0%, true final loss 70.0%. apalachicola, remove zoobenthos: red-drum shows 4.3%, true 15.8%.
- **Proposed fix:** Report the final loss of each affected group once the cascade has finished, and use it in the summary sentence.

### F002. Both dataset DOIs, including the source link, do not exist

- **Where:** data/webs/*/azerbaijan-tetrapod-mosaic.json: meta.sourceUrl and citations
- **Evidence:** The doi.org handle service answers "not found" (code 100) for 10.5281/zenodo.5759911 (sourceUrl and second citation) and 10.5281/zenodo.3967895 (first citation). The web’s source button leads nowhere.
- **Proposed fix:** Find the correct dataset record and replace both DOIs in the web and on the About page.

### F016. Two printed diet links are missing, and the note wrongly blames rounding

- **Where:** celestun-lagoon
- **Evidence:** Source Table 2 p.241: macrocrustaceans = 0.02 of the diet of phytoplankton-feeding fishes (row 14, column 2) and polychaetes = 0.04 of the diet of microcrustaceans (row 16, column 13). Neither link is in data/webs/estuary/celestun-lagoon.json (90 links; source has 92 after self-feeding). licenseNote says those columns sum to 0.98 and 0.96 'from the source's own rounding'; as printed both sum to 1.00. It also says zooplankton and insects sum to 0.99 through rounding; the missing 0.01 in each is printed self-feeding (rows 9 and 12).
- **Proposed fix:** Add the two links (0.02, 0.04) and correct the licenseNote.

### F017. Printed link Greenland halibut (adult) to toothed whales is missing

- **Where:** west-greenland-shelf
- **Evidence:** Source Table 2 p.117: Grl. halibut 5+ = 0.040 of the diet of predator 2 (toothed mammals). The web has no such link; drawn toothed-whale diet sums to 0.73, while licenseNote says 0.770 and says the table was transcribed cell by cell. Adult Greenland halibut therefore wrongly appears to have no predator.
- **Proposed fix:** Add the link with weight 0.04.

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

## Low (10)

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

### F018. One tiny share dropped without being listed

- **Where:** lesser-antilles-pelagic-ecopath
- **Evidence:** Table 3: small mesopelagics 0.0009 of wahoo diet; pooled with mackerels = 0.00004 of mackerels-and-wahoo. Not drawn; licenseNote lists only 12 within-node omissions.
- **Proposed fix:** Mention it in the note.

### F019. Impossible published flow figures repeated without a warning

- **Where:** terminos-seagrass-mangrove
- **Evidence:** Tagline says leaf litter 'drives 82% of flow'; note repeats 5,797.7 t/km2/yr as 82% of total flows next to a total throughput of 9.47 t/km2/yr. The source prints both, but 82% of 9.47 is 7.8, so they cannot both be right. Zooplankton eats 1.34 t/km2/yr and is the largest consumer in Table 1.
- **Proposed fix:** Say that the source figures contradict each other, or drop them from the tagline.
