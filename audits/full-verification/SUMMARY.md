# Full verification: summary

Independent check of the whole repository at commit `2affd5690c8ec0a603178833f57537d1cc3318ea`. Nothing outside `audits/` was changed.

**Status: not finished.** 5,351 of 6,432 checks have a final verdict (83%). The rest need files that could not be downloaded, or a decision that was not re-made. They are listed below, so nothing here should be read as "all clear" for those items.

## Results

| Web verdict | Webs |
|---|---|
| PASS | 73 |
| NEEDS FIXES | 117 |
| FAIL | 19 |
| UNVERIFIED | 41 |

FAIL means a Critical or High finding, or a failed source check. UNVERIFIED means no fault was found, but a source could not be opened in full. A web marked NEEDS FIXES or FAIL can also have an unopened source; the batch files say which.

| Finding severity | Count |
|---|---|
| Critical | 2 |
| High | 23 |
| Medium | 41 |
| Low | 81 |

| Area | Items | Final verdict | PASS | NEEDS FIXES | FAIL | PARTIAL | UNVERIFIED |
|---|---|---|---|---|---|---|---|
| Web links and weights against the source | 250 | 172 | 146 | 16 | 10 | 65 | 13 |
| Web citations | 250 | 238 | 230 | 7 | 1 | 12 | 0 |
| Web text, levels, pin, badge | 250 | 208 | 74 | 134 | 0 | 42 | 0 |
| Species pages joining several webs | 605 | 605 | 597 | 7 | 1 | 0 | 0 |
| Species pages in one web | 3130 | 2855 | 2827 | 28 | 0 | 275 | 0 |
| About page entries | 252 | 234 | 216 | 17 | 1 | 18 | 0 |
| ECOSYSTEMS.md rows | 941 | 285 | 255 | 30 | 0 | 656 | 0 |
| Other documents and research files | 388 | 388 | 200 | 188 | 0 | 0 | 0 |
| Code and validator | 96 | 96 | 82 | 14 | 0 | 0 | 0 |
| Commands (build, test, lint, validate) | 11 | 11 | 9 | 2 | 0 | 0 | 0 |
| App in a real browser | 259 | 259 | 255 | 3 | 1 | 0 | 0 |

PARTIAL means some of the check was done. For most ECOSYSTEMS.md rows it means the paths, DOIs and numbers agree with the linked note, but the decision to accept or reject the web was not made again.

At the audited commit all commands finish without errors: `npm ci`, `build`, `test`, `lint`, `validate:data` (250 webs, 2,037 warnings) and `test:pipeline` (33 passed). `index.json` and `data/species` match the build output exactly. The removal simulation agreed with a separate implementation on the end state of all 5,574 single removals; the percentages it shows do not (F001).

## Webs to fix first

- `azerbaijan-tetrapod-mosaic`: F002
- `azores-open-ocean-ewe`: F034
- `barents-sea`: F111
- `celestun-lagoon`: F016
- `celtic-sea-shelf`: F024
- `chantuto-panzacola`: F036
- `del-mar-kelp-bed-web`: F141
- `golfo-dulce`: F110
- `laramie-basin-saline-wetlands`: F104
- `little-rock-lake`: F033
- `lough-hyne`: F028
- `magellanic-rabbit-steppe`: F105
- `northern-oman-sea`: F044
- `osa-wet-toad-carrion`: F126
- `qassinnguit-glacier-foreland`: F123
- `rio-de-la-plata`: F041
- `tuesday-lake`: F030
- `weddell-sea`: F032
- `west-greenland-shelf`: F017

## All findings, ranked

Full evidence for each is in [FINDINGS.md](FINDINGS.md) under the same number.

### Critical (2)

| No. | Where | Problem | Proposed fix |
|---|---|---|---|
| F032 | weddell-sea | The web was not built from the source: links are missing or absent from it, a whole fish community is left out, and the text misdescribes the source | Rebuild from the open GATEWAy copy with a stated pooling, or withdraw the page until then. |
| F033 | little-rock-lake | The species names in the source file do not belong to its links, so almost every link in this web is attached to the wrong animal | Withdraw the page or rebuild it from a copy where names and links agree (the original table of Martinez 1991, Ecological Monographs 61). Do not reuse the Netzschleuder/KONECT names with these links. |

### High (23)

| No. | Where | Problem | Proposed fix |
|---|---|---|---|
| F001 | packages/cascade/src/cascade.ts; CascadePanel "The hardest hit, X, lost N%" | The app shows "lost X% of its food" figures that are too low | Report the final loss of each affected group once the cascade has finished, and use it in the summary sentence. |
| F002 | data/webs/*/azerbaijan-tetrapod-mosaic.json: meta.sourceUrl and citations | Both dataset DOIs, including the source link, do not exist | Find the correct dataset record and replace both DOIs in the web and on the About page. |
| F016 | celestun-lagoon | Two printed diet links are missing, and the note wrongly blames rounding | Add the two links (0.02, 0.04) and correct the licenseNote. |
| F017 | west-greenland-shelf | Printed link Greenland halibut (adult) to toothed whales is missing | Add the link with weight 0.04. |
| F024 | celtic-sea-shelf | Diet numbers do not match the paper the web cites | Rebuild the web from Table B2/B4 of the paper (or state plainly that EcoBase holds a different version, and why it is preferred). |
| F028 | lough-hyne | Wrong animal: a hydroid is described as a flatworm, and an amphipod is counted as zooplankton | Move Turbularia to Anemones, corals & hydroids and Colomastix to Amphipods; remove the false link; recompute trophic levels and counts. |
| F030 | tuesday-lake | Lake placed in the wrong US state, overruling a correct source | Set the location to Michigan, USA and delete the sentence that calls the source wrong. Recheck the pin (46.23, -89.53; the dataset gives 46.2167, -89.5333). |
| F034 | azores-open-ocean-ewe | Built from the authors' draft diets although the finished diet table is open to download | Rebuild the web from Supplementary Table 1 and rewrite the note. |
| F036 | chantuto-panzacola | Five numbers put in the wrong column: 2 links missing, 2 links invented, 1 weight wrong | Fix the five cells, correct the note and delete the validator exception. |
| F041 | rio-de-la-plata | Adult striped weakfish is drawn eating plankton; the source says shrimps (17%) | Correct the six cells, the weakfish description and the note. |
| F044 | northern-oman-sea | Links do not match the web's own text; some diet shares are missing or on the wrong fish | Re-read Table 3 of Tajzadeh-Namin et al. 2020, rebuild all 13 columns, then recalculate trophic levels. |
| F052 | species page: pinfish | One species page joins two different fish | Rename the Terminos node (e.g. 'Sea bream (Archosargus rhomboidalis)') and rebuild the index. |
| F064 | app: Species panel, Scientific details (apps/web/src/components/SpeciesPanel.tsx) | Biomass is shown in the wrong unit for 16 webs (285 nodes) | Add a unit field to the web file (or drop the unit from the label) and show that. |
| F066 | app: web page on a phone (apps/web/src/pages/WebPage.tsx) | On a phone the food web cannot be seen or used | Stack the panel under the canvas on narrow screens. |
| F067 | app: web page, browser Back during a removal (WebPage.tsx) | The result of removing a species in one web is shown on another web | Reset the cascade state when webId changes. |
| F070 | app: world map (apps/web/src/components/MapLanding.tsx) | Many map pins open the wrong web, and 25 cannot be opened with the mouse at all | Keep pins the same screen size when zooming, shrink the click circle, and spread or group close pins. |
| F104 | webs: laramie-basin-saline-wetlands | Laramie wetland: caddisfly diet mixes two lake types and mayfly food points to the wrong node | Set zooplankton -> caddisfly-larvae to 0.07, change detritus -> mayfly-nymphs to bacteria -> mayfly-nymphs, recompute levels, correct the 0.94-0.96 sentence. |
| F105 | webs: magellanic-rabbit-steppe | Magellanic steppe: two fox links are not in the source table | Remove the two links, change 99 to 97, and drop 'even fruit' (or cite a source for it). |
| F110 | golfo-dulce | Small demersal fish are drawn eating the wrong animal, and one carangid link is missing | Change serranids 0.10 to portunid crabs 0.04 for small demersals, add benthos-small 0.02 to carangids, recompute the levels, and rewrite the two descriptions and the note. |
| F111 | barents-sea | Cod: saithe share looks filed under benthic piscivores | Re-read the juvenile cod column of Table 4 (pp. 23-25, CEFAS report 117). If it agrees with EcoBase, add saithe-to-cod 0.024 and lower benthic-piscivores-to-cod to 0.013. |
| F123 | qassinnguit-glacier-foreland | 7 of the 32 links are wrong: 5 missing, 2 invented, including the beetle and spider eating each other | Add the 5 links, remove the 2, rewrite the four descriptions, recalculate the levels, and re-run the cascade text. |
| F126 | osa-wet-toad-carrion | One observed feeding link is missing and one link is not in the source | Add scarab -> ant links (Deltochilum and other scarabs to the ant nodes, stating the source gives groups only) and remove toad-carrion -> dipteran-eggs, or show eggs as a stage without a feeding link and say so. |
| F141 | del-mar-kelp-bed-web | Thirteen links and three groups are not in the figure the note cites | Remove purple-sea-urchin -> tealia-anemone unless another source supports it, and fix both descriptions and the levels above it. For the other 12 links and 3 nodes, say plainly that they come from the database, not the figure, and set the badge to composite if they cannot be found in the paper. |

### Medium (41)

| No. | Where | Problem | Proposed fix |
|---|---|---|---|
| F003 | data/webs/*/chaco-serrano-fragmentation.json: second citation | A cited dataset DOI does not exist | Correct or remove the DOI. |
| F004 | data/webs/*/lake-qiandaohu.json: provenance | Badge says "empirical" for an Ecopath model | Change to composite. |
| F005 | data/webs/*/baltic-sea.json: provenance | Badge says "empirical" for an Ecopath model compiled from several studies | Change to composite. |
| F006 | data/webs/*/gulf-of-thailand.json: scads, benthos, shrimps | Predator counts and percentages in the text do not match the web | Recount from the links and rewrite the three sentences. |
| F014 | scripts/pipeline/validate.py | The validator misses several rules it should enforce | Add checks for each. |
| F021 | east-scotia-ridge-vents | Field E9 observations are presented as field E2 | Say in the note and in the four descriptions that these counts and sightings are from the E9 field, 440 km away. |
| F023 | falkland-shelf-squid-ewe | Descriptions say 'Diet by weight', but the source used frequency of occurrence | Replace 'Diet by weight' with 'Diet shares (from how often each food was found)', and say so in the note. |
| F029 | lough-hyne | Descriptions contain claims the source does not support | Rewrite these descriptions from the source list only. |
| F038 | carretas-pereyra | Badge says empirical, but many diets come from other studies | Change provenance to composite and add a Badge line to the note. |
| F040 | caete-mangrove-estuary | Badge says empirical, but data were completed from other mangrove systems | Change provenance to composite. |
| F042 | rio-de-la-plata | Several diet percentages in the descriptions are wrong | Recompute the percentages from the links and drop the two false statements. |
| F043 | madeira-oceanic-ewe | Seven seabream species sit in the wrong-sounding node | Add seabreams to the name/description of bottom-fish, or rename the reef node (its breams are Diplodus and Oblada). |
| F046 | golfo-dulce,rasca-forest-soil,french-frigate-shoals,banc-darguin,qassinnguit-glacier-foreland,gazi-bay | Descriptions make false claims about who eats whom | Correct each sentence to the drawn links. |
| F049 | chantuto-panzacola | The cited paper's title is not its real title | Use the real title in the web and on the About page. |
| F053 | species pages: shrimps, amoebae, krill, large pelagics, central mudminnow, plant roots, plant & root beetles | Shared pages mix animals that are not equivalent | Show overlaps as 'related pages' instead of merging; keep single species apart from group pages. |
| F054 | species pages: missed joins | The same species or group is split over several pages because names differ by a plural, '&', or a Latin name in brackets | Normalise plurals, '&'/'and', hyphens and bracketed Latin names when building the index, then review the 199 families. |
| F057 | apps/web/src/pages/AboutPage.tsx (Datasets & references) | The databases most webs come from are not credited on the About page | Add Mangal, GATEWAy, EcoBase, GlobalWeb and Netzschleuder with links. |
| F059 | ECOSYSTEMS.md section 1 'Current content' | The table of current webs is out of date and wrong | Remove the table or generate it from data/webs. |
| F062 | REGION-CANDIDATES.md | The backlog list no longer matches what is built | Regenerate counts and statuses from the ledger; fix the part letters and paths. |
| F068 | app: web page opened on a species (GraphView.ts, fitView and viewBeforeFocus) | After opening a species link, clearing the species can leave the web cut off | Fit the view before the first applyState call. |
| F078 | scotch-broom-silwood,rio-de-la-plata,port-phillip-bay,upper-peirce-reservoir | More webs marked empirical although their diets come from several studies | Change the four badges to composite and adjust the badge sentence in each licenseNote. |
| F079 | danjiangkou-reservoir,rocas-atoll-reef,tasmanian-seamounts,tasmanian-waters,chatham-rise,east-bass-strait,danajon-reef | Empirical badge justified by a rule that contradicts the docs | Check where the diets came from in each paper. Unless all came from that study's own fieldwork, change to composite. |
| F080 | lough-hyne | Zooplankton description claims a collapse that does not happen | Remove the sentence or state the real result. |
| F081 | st-lawrence-tide-pool-pp2i3 | A limpet is described as a periwinkle-type snail | Say 'tortoiseshell limpet, a true limpet'. |
| F087 | all 250 web pages | Node names on the web drawing are hard to read on laptop screens | Set a minimum label size (about 11 px) and hide or shorten labels that would overlap. |
| F092 | ECOSYSTEMS.md, docs/research.md, packages/schema | The project's own files give conflicting rules for the empirical badge | Use the data-format.md wording in all four places. |
| F095 | french-frigate-shoals | Reef fishes text describes a different fish group | Rewrite the four texts from the paper; move the deep-slope species list to Bottom fishes only. |
| F096 | several webs | Descriptions that give an animal the wrong name or group | Correct each name; for scotch-broom, potreirinho and chaco say what the source printed and what the animal is. |
| F102 | western-antarctic-peninsula | Map pin is on the wrong side of the Antarctic Peninsula | Move the pin to the western shelf, for example near the Palmer LTER grid, and say it is representative. |
| F108 | app: map biome filter (apps/web/src/components/MapLanding.tsx) | With a biome filter on, faded pins still catch the click and open webs you filtered out | Give faded pins pointer-events: none (or do not draw them), and draw the shown pins last. |
| F109 | san-diego-sand-bottom-web, welsh-dee-tributaries-web | Notes say the second copy 'gives the same links', but it has more | State the -1 links in both notes, as the ithaca and duke pages do, and correct the octopus sentence. |
| F112 | barnegat-bay-ewe | The web uses the report's starting diets, and the note is wrong that only one group changed in the finished model | Use the finished (balanced) diets from EcoBase 728, or correct the note to name all three nodes and give the values. |
| F116 | azerbaijan-tetrapod-mosaic | The web's links do not match the TETRA-EU 1.0 table it cites | Say plainly that links come from Galiana's 50 percent matrix, not from TETRA-EU 1.0, and that vulture links stand for carcass feeding found only in that matrix. Check the 26 against the .RData file. |
| F117 | ECOSYSTEMS.md blocked rows | 14 blocked rows can be opened today: their stated reason is no longer true | Move these rows back to the build queue with the new source location, or say why each is still not wanted. Models 452 and 289 have diet columns that do not add to 1, so check those first. |
| F118 | ECOSYSTEMS.md L700, L633 | Lithuania and Anatolia are blocked because a range layer was 'never deposited', but the ledger's own Azerbaijan web was built from it | Re-test both rows against the Galiana archive, or say why the all-habitat version is not acceptable there when it was for Azerbaijan. |
| F129 | midtdalsbreen-pioneer | Empirical badge although one link comes from literature and is only 'possible' | Mark the web composite and call this link possible, from literature (or remove it). |
| F134 | hwange-plankton-metaweb | A calanoid copepod is probably filed under 'large rapacious cyclopoids' | Have the family checked (WoRMS or GBIF). If calanoid, move it to the calanoid node or reword both descriptions. |
| F135 | middle-parana-floodplain | Six descriptions and the note misread the paper's Fig. 2 diet shares | Correct the shares in pimelodus-maculatus, macrobrachium-borellii, trichodactylus-borellianus, pterodoras-granulosus, hoplias-malabaricus, ageneiosus-brevifilis, limnoperna-fortunei and the licenseNote; mention that Fig. 2 also draws seston to predatory invertebrates. |
| F136 | middle-parana-floodplain | Three fishes carry another fish's local name | Rename to Boga (Megaleporinus obtusidens), Boga lisa (Schizodon borellii) and Manyayerba or 'Cyphocharax platanus'; fix the genus sentence. |
| F142 | los-monegros-salt-lakes | One link differs from the figure the note says was checked link by link | Check the 2001 paper's matrix. If it agrees with Figure 4B, swap the link and recompute the levels of Hexarthra, Branchinectella and Agabus. Delete the two sentences about Agabus cannibalism. |
| F144 | golfo-dulce | Fish eaten by top predators is 1,000 times too small | Write 'about 1,133 t'. |

### Low (81)

| No. | Where | Problem | Proposed fix |
|---|---|---|---|
| F007 | data/webs/*/baltic-sea.json: licenseNote | Two tiny links are dropped without being mentioned | Add one sentence to the note. |
| F008 | data/webs/*/banc-darguin.json: licenseNote | Ten tiny links are dropped without being mentioned | Add one sentence to the note. |
| F009 | data/webs/*/banc-darguin.json: node octopus | Text names a predator that does not eat octopus | Rewrite the sentence from the links. |
| F010 | data/webs/*/gironde-estuary.json: node mysids | Predator count off by one | Change to eight, or say which one is not drawn. |
| F011 | data/webs/*/sao-paulo-tide-pool-pgubp3.json: node zooplankton | Predator count contradicts itself | Use seven. |
| F012 | data/webs/*/mill-stream-chalk-web.json: node worms | Trophic level in the text contradicts the data | Say the level was set to 2 because the source records no food for it. |
| F013 | data/webs/*/llanos-stream-fish-webs.json: node fish-pieces | Trophic level in the text contradicts the data | Make the text and data agree. |
| F015 | CONTRIBUTING.md, .github/workflows/ci.yml, deploy.yml | CI does not run everything CONTRIBUTING says it does | Add the build step, and make deploy depend on CI. |
| F018 | lesser-antilles-pelagic-ecopath | One tiny share dropped without being listed | Mention it in the note. |
| F019 | terminos-seagrass-mangrove | Impossible published flow figures repeated without a warning | Say that the source figures contradict each other, or drop them from the tagline. |
| F020 | guaymas-seep-clam-bed | Four animals drawn with no food, and the note does not say so | Name these four in the licenseNote. |
| F022 | ross-sea-shelf-web | Two descriptions name foods the web does not draw | Reword the two descriptions, or say that the figure omits these foods. |
| F025 | celtic-sea-shelf | Detritus is drawn eating phytoplankton | Give bacteria their own place (e.g. with small zooplankton) or drop the link and say so. |
| F026 | southern-benguela | Eight very small links left out without saying so; anchovy/sardine sentence contradicts itself | List the omitted links; correct the one-to-one sentence. |
| F027 | southern-benguela | Trophic level of 'Other seabirds' is an arithmetic artefact | Use 4.15 (mean of printed values) or 4.23. |
| F031 | ythan-estuary | Two sentences are not true of the source | Say 22 source taxa; drop 'every'. |
| F035 | grand-caricaie-cladietum-control | Note's breakdown of left-out links does not add up | Use the corrected counts. |
| F037 | chantuto-panzacola | White shrimp is not the largest invertebrate stock eaten by fish | Say 'the largest shrimp stock' or drop the claim. |
| F039 | caete-mangrove-estuary | Note calls a correct value in the paper an anomaly | Correct the sentence; consider dropping the machine-added link birds->mammals (0.0063). |
| F045 | beaufort-sea,western-bering-sea,gulf-of-thailand,carretas-pereyra,chantuto-panzacola,huizache-caimanero | Percentages in descriptions refer to one member of a pool, not the node shown | Say 'in the source' or give the pooled share. |
| F047 | bahia-falsa-san-quintin-parasite-web,carpinteria-salt-marsh-parasite-web,gulf-of-nicoya,sao-paulo-tide-pool-cgp3 | Eaten-by counts and lists that do not match the drawn links | Regenerate the counts from the links. |
| F048 | pearl-river-estuary,san-jorge-gulf,northern-benguela | Notes say diets were rescaled when they were not; 'single most-eaten prey' claim tied | Correct the wording or the weights. |
| F050 | chesapeake-bay,prince-william-sound,rasca-forest-soil | Wrong volume, year or page numbers in citations | Correct the numbers. |
| F051 | caete-mangrove-estuary | Title of a cited paper is altered | Use the printed title. |
| F055 | rheidol-stream-web, veta-la-palma-wetland | Wikipedia links to the wrong taxon | Link Perlodidae; decide which Gambusia the source studied and use one name. |
| F056 | java-sea, north-west-shelf, lough-hyne, culbin-sands-lagoon, gironde-estuary, bandon-bay, azerbaijan-tetrapod-mosaic, rio-de-la-plata | Misspelt Latin and common names shown without a note | Correct the spelling. |
| F058 | apps/web/src/pages/AboutPage.tsx (webSources) | 10 of 250 source rows use a different name from the web itself | Generate the list from the web files. |
| F060 | ECOSYSTEMS.md ledger | 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns | Add the 8 rows, update the 6 badges, fix the two rows. |
| F061 | ECOSYSTEMS.md line 252 east-pacific-rise-vent (blocked) | The reason for 'blocked' no longer holds | Move the row back to the research queue. |
| F063 | verified/iceland.md, verified/iceland-research.md, implemented/verified/turkey.md | Research files in the wrong folder | Move the files and update the paths. |
| F065 | app: BiomePage.tsx, BiomeGrid.tsx | Cards call every node a functional group | Say 'nodes' or 'species and groups'. |
| F069 | app: badge tooltip and side panel (ProvenanceBadge.tsx) | The badge explanation is cut off | Align the tooltip to the right and let it open downwards. |
| F071 | app: world map hover card (MapLanding.tsx) | Text runs out of the card for 92 webs, and 6 cards are cut by the map edge | Wrap or shorten text and shift cards near the edges. |
| F072 | CONTRIBUTING.md, .github/PULL_REQUEST_TEMPLATE.md, docs/data-format.md | The steps for adding a web leave out two things that are needed | Add both steps, create the labels, correct the map text. |
| F073 | docs/research.md, ECOSYSTEMS.md sections 1, 6, 8, 9 | Old planning text is presented as current | Delete docs/research.md or mark it as history; correct the sections. |
| F074 | apps/web/src/components/PixiCanvas.tsx | Unused file | Delete it. |
| F075 | data/webs/wetland/white-river-peatland-soils.json | Tagline says three waves; the collapses happen in two | Say 'in two waves'. |
| F076 | about 95 webs, meta.licenseNote | Source notes shown to visitors contain build notes meant for developers | Move build notes to audits/ or researched/, keep the note to source, method, omissions and badge. |
| F077 | data/webs/estuary/pearl-river-estuary.json | Note says the diets were rescaled, but they were not | Replace 'rescaled without the diagonal' by 'unchanged, so these diets add up to less than 1'. |
| F082 | danjiangkou-reservoir,lake-qiandaohu | Removal percentages in source notes are first-step losses, not the final ones | Recompute after F001 is fixed, or drop the numbers. |
| F083 | sao-paulo-tide-pool-pgubp3 | Distance between two pins stated wrongly | Say about 14 m. |
| F084 | santa-barbara-kelp-forest | Node-kind count in the source note is wrong | Correct 19 to 21. |
| F085 | chatham-rise,east-bass-strait,hauraki-gulf,kerguelen-plateau,north-west-shelf,taputeranga-reef,celtic-sea-shelf,rocas-atoll-reef,east-scotia-ridge-vents,ivishak-spring-stream,rio-de-la-plata,azerbaijan-tetrapod-mosaic,santa-barbara-kelp-forest,bialowieza-seasonal-vertebrate-web | Empty, garbled or out-of-date passages in source notes | Fill or remove the headings, repair the sentences and drop site-wide counts from single-web notes. |
| F086 | lake-qiandaohu,rheidol-stream-web,river-cam-fish-web | Species-page counts in source notes are out of date | Remove these counts from the notes; the species pages show them live. |
| F088 | lerderderg-intermittent-stream,potreirinho-creek,mulgrave-river,lake-qiandaohu,bridge-brook-lake,pamlico-oligohaline-web,knysna-estuary-web,crystal-river-power-plant-web,tropical-epipelagic-parin-web,port-phillip-bay,caete-mangrove-estuary,tasmanian-waters,tasmanian-seamounts,gulf-of-thailand,danajon-reef | Source button opens raw data, not something a visitor can read | Link the paper as the source and offer the data file as a second link; label each for what it is. |
| F089 | huizache-caimanero,sao-paulo-tide-pool-cgp3,sao-paulo-tide-pool-pgubp3 | Prey and predator counts do not match the drawn links | Use the drawn counts, or say that the first number counts source taxa. |
| F090 | high-himalaya-aeolian,midtdalsbreen-pioneer,nepenthes-albomarginata-web,chatham-rise | Decomposers placed at level 1 here but at level 2 elsewhere | Use level 2 for decomposers with drawn food, or remove the 'throughout this atlas' claim. |
| F091 | gulf-of-california-islands,gazi-bay,mont-saint-michel-bay | Trophic levels that do not fit the web's own links, not mentioned | Add one sentence to each note, and recompute the coyote and land-bird levels. |
| F093 | herschel-island-tundra,yamal-tundra-web,nenets-tundra | The same insects are placed at different levels in three webs from one paper | Place Herschel arthropods at 2 and recompute, then drop the exception. |
| F094 | 142 research files in blocked/, implemented/, researched/ | Research files point to old file locations | Update the paths with a script when files are archived. |
| F097 | chaco-serrano-fragmentation | Two leaf-miner texts say '0 individuals' where another node gives the count | Replace the zeros with 11 and 12 after checking raw_interaction_data.csv. |
| F098 | 15 webs | 198 descriptions open by only repeating the node's name | Give each a plain sentence saying what the group is. |
| F099 | tasmanian-waters | Raw HTML code shown to readers | Replace with 'and'. |
| F100 | about 109 webs | Build notes and unfinished template text in public descriptions | Move provenance to licenseNote and delete unfinished fragments. |
| F101 | several webs | Small wrong or garbled statements in descriptions | Correct each sentence. |
| F103 | tasmanian-waters, northern-benguela, northern-south-china-sea-1970, nenets-tundra, kerguelen-plateau | Pins that fall outside the habitat they stand for | Move each to a representative point in the habitat, or say in the note that it is a box centre. |
| F106 | webs: rocas-atoll-reef | Rocas Atoll: cephalopod node said to pool squids; one printed link not in the deposit version | Say 'two octopus species'. Mention the turtle link and level differences in licenseNote. |
| F107 | webs: sumatra-rainforest-energy-web | Sumatra tagline says 'about 13 times'; the paper says about 14 | Say 'about 14 times', the published figure. |
| F113 | northern-benguela | 13 very small diet shares are left out without saying so | Say that 13 shares under 0.0005 were too small to draw. |
| F114 | tasmanian-waters | Note is wrong that every consumer group has an Import share | Say which groups have imports. |
| F115 | serengeti | Three small text faults | Correct the two names and say how the levels were computed. |
| F119 | ECOSYSTEMS.md L231 | The claim that Mangal's Caribbean reef webs are full of duplicates is wrong | Correct the numbers and re-judge the row on the real gap (the missing shark links). |
| F120 | ECOSYSTEMS.md L313 | Karnataka still has a (blocked) row although the web is built | Delete the old row or mark it as history. |
| F121 | bandon-bay | The note says croakers eat 5% crabs; the paper and the web both say 10% | Remove the claim about the misaligned online table and write 0.10 in note (7). |
| F122 | svalbard-metaweb | Seabirds node says 14 species; the table the links come from has 13 | Write 13, or say the 14 is the study's count of breeding species. |
| F124 | qassinnguit-glacier-foreland | Two claims in the descriptions contradict the paper's own numbers | Correct the three sentences. |
| F125 | freeling-springs | Water scavenger beetles are said to sit on the spring side; the table puts them on the river side | Delete the sentence. |
| F127 | chaco-serrano-fragmentation | Two leaf-miner groups are said to have '0 individuals' | Write 11 and 12. |
| F128 | golfo-dulce | The cited paper title drops a word | Add 'pilot'. |
| F130 | ledger L998,L1066,L1072 | Three ledger rows give wrong link counts | Correct the counts so nobody later draws detritus as an animal that eats. |
| F131 | atlantic-rainforest-streams | Terrestrial invertebrates 'eat' river biofilm and moss because of cockroaches only | Say in the description that the three food links are for cockroaches only. |
| F132 | pearl-river-estuary | Note says diets were rescaled, but they were not | Say the printed values were kept and the totals fall below 1. |
| F133 | hwange-plankton-metaweb | Note undercounts the links dropped by grouping | Change five to 20. |
| F137 | french-frigate-shoals | Text claims the paper does not make | Correct these five sentences. |
| F138 | eastern-bering-sea,western-bering-sea | Wrong 'largest' claims and one weight | Say 'largest of any single fish species'; set the jellyfish weight to 0.007. |
| F139 | scotch-broom-silwood | Two descriptions contradict the appendix | Change to 'only one mite attacks Bruchidius' and 'four of the five eat aphids or psyllids'. |
| F140 | culbin-sands-lagoon | Small slips against the paper's tables | Fix the two sentences and add the nemertean omission to the note. |
| F143 | high-himalaya-aeolian,gom-seep-macrobenthos,gulf-of-california-islands | Small slips against the papers | Quote exactly; use 2,391 m; move western grebe out of the nesting list. |
| F145 | jiron-dog-carrion | Two small slips about Figure 2 | Correct the ants text and add a sentence on chilopods. |
| F146 | santa-barbara-kelp-forest,bandon-bay,mont-saint-michel-bay,rio-de-la-plata,tapong-bay-lagoon-ecopath | More small name and wording slips | Correct the names; say 'after the invasive slipper limpet'; write 'all 15'. |
| F147 | packages/cascade/src/cascade.ts:154 | Dead matter is described as 'released from predation' and likely to 'increase' | Use a separate sentence for non-living nodes, for example 'less of it would be eaten'. |

## Files the owner needs to download

Each source is closed, refuses automated downloads, or shows a bot check. Nothing was worked around.

### No independent source opened yet

| Web | File or table needed |
|---|---|
| `aiguillon-cove` | Degre et al. 2006, Table 5 (sciencedirect.com, Estuar Coast Shelf Sci). Paywalled PDF needed |
| `beaufort-sea` | Suprenand et al. 2018 report, PDF at digitalcommons.usf.edu/msc_facpub/261 (the site refuses downloads, 403) |
| `chatham-rise` | Pinkerton 2013, Appendix 22 of the Chatham Rock Phosphate application (epa.govt.nz refuses) |
| `danjiangkou-reservoir` | Huang et al. 2025, Fishes 10:576, Tables 1-3 (mdpi.com refuses, 403) |
| `eastern-chukchi-sea` | noaa_9107_DS1.pdf, Table 2 and Table A1 pp. 165-172 (repository.library.noaa.gov refuses, 403) |
| `gazi-bay` | Tuda 2018 thesis 00106467-1.pdf, Table 10 p. 103 (elib.suub.uni-bremen.de answered 503) |
| `itaipu-reservoir` | Angelini et al. 2006, Table 2 p. 256 (scielo.br refuses, 403; repositorio.ufrn.br refuses, 403) |
| `lake-trichonis-ecopath` | Petriki et al. 2021, Water 13:3329, Tables 1 and A4 (mdpi.com refuses, 403) |
| `llanos-stream-fish-webs` | Peterson et al. 2017, supplement Table S3 (scielo.br refuses, 403) |
| `mae-klong-estuary` | noaa_40650_DS1.pdf, chapter p. 1, Tables 2-4 (repository.library.noaa.gov refuses downloads, 403) |
| `midtdalsbreen-pioneer` | Hagvar & Pedersen 2015, Tables 1-3 (tandfonline.com, AAAR0014-046). Companion paper opened: its midge and springtail prey agree with the web |
| `veta-la-palma-wetland` | Walton et al. 2015, Tables 1-2 (digital.csic.es handle 10261/122436 shows a bot check) |
| `west-hawaii-reefs` | jpe13105-sup-0001-AppendixS1-S5.docx, Tables S2.1-S2.2 (onlinelibrary.wiley.com). The open 2013 companion is a different 33-group model |

### Partly checked, one source still missing

| Web | What was checked, what is missing |
|---|---|
| `angola-shelf` | 116/116 links equal the open Web of Life copy FW_003 (127 cells); the paper itself (doi 10.3989/scimar.2011.75n2309) could not be opened: the journal site's certificate fails |
| `australian-brown-web` | Herbivore densities match Table S1; fauna_data.csv is on Dryad (403) and paper text is closed |
| `bahia-malaga` | Web diets return all 17 trophic levels printed in the journal supplement; main-text Table 3 itself (link.springer.com/article/10.1007/s10750-017-3300-6/tables/3) needs idp.springer.com |
| `barnegat-bay-ewe` | 92 of 102 links equal the finished model (EcoBase 728); amphipods, blue crab and clams use the report's starting diets. The report (hdl.handle.net/10929/106907) refuses downloads, 403 |
| `chaco-serrano-fragmentation` | Raw data opened (checksum matches): 82 rows, 97 species, 37/37 links and all totals right. The code-to-species names are in Table S1 (jane13998-sup-0001-Supinfo.docx, onlinelibrary.wiley.com), still to be opened |
| `east-bass-strait` | Same groups as EcoBase 406, but that is the 2009 re-balanced version (squid, zooplankton and others changed), as the note says. FRDC report 2002-028 needed |
| `freeling-springs` | Paper opened: basal links and the predator guild follow Table 2 as the note says, goby-snail links are in the text. Which taxa and isotope values belong to Freeling needs the Dryad file 10.5061/dryad.j18jt4n (login) |
| `gulf-of-california-islands` | 1996 paper opened (scan, all 28 pages): Table 1, Table 2, Appendix lists, p. 405-414 observations all match. The link diagram, Figure 2 of the 1995 paper, is only a page scan on PMC behind a bot check, not opened |
| `high-himalaya-aeolian` | Every link rebuilt from the open Mangal copy, and Swan's Himalayan Journal article opened: it supports the aeolian half (debris, fungi, springtails, flies, spider, glacier flea). The 1961 Scientific American article itself not opened |
| `ivishak-spring-stream` | 48/48 links equal Mangal network 1526; the paper itself is behind a paywall |
| `lake-malawi-rocky-shore` | 68/68 links equal Mangal network 1466; the one left out is disclosed; the paper itself is behind a paywall |
| `lerderderg-intermittent-stream` | 50/50 links equal Mangal network 1089; the paper itself is behind a paywall |
| `northern-oman-sea` | internal contradiction found (finding logged); Table 3 at jifro.ir/article-1-4312-en.pdf still needed |
| `pacific-upwelling-plankton-web` | 44/44 links equal Mangal network 1284; the paper itself is behind a paywall |
| `ross-sea-shelf-web` | 38 links = Mangal 930 (44) after pooling; Fig. 5 of Smith 2007 not opened (image host blocked) |
| `san-simon-bay` | 40 of 43 links are in the Mangal copy (net 1567); the other 3 are the ones the note says Mangal omits. Table 3 itself needs the accepted manuscript at digital.csic.es handle 10261/44477 (blocked) |
| `shortgrass-prairie` | 38 links match Olff 2009 Fig 5a; Hunt 1987 and van Altena Table A1 (biomass) not opened |

### Links rebuilt from a database copy, paper not opened (48 webs)

The links match the open Mangal database. That does not prove the database matches the paper: for `del-mar-kelp-bed-web` and `los-monegros-salt-lakes` the paper was opened later and it did not.

| Web | Paper needed |
|---|---|
| `bridge-brook-lake` | Havens, K. (1992). Scale and structure in natural food webs. Science 257(5073): 1107–1109. https://doi.org/10.1126/science.257.5073.1107 |
| `cape-ann-tidal-inlet-webs` | Dexter, R.W. (1947). The marine communities of a tidal inlet at Cape Ann, Massachusetts: a study in bio-ecology. Ecological Monographs 17(3): 261–294. https://doi.org/10.2307/1948658 |
| `cape-flattery-intertidal-web` | Paine, R.T. (1980). Food webs: linkage, interaction strength and community infrastructure. Journal of Animal Ecology 49(3): 667–685. https://doi.org/10.2307/4220 |
| `cape-sandy-beach-web` | Brown, A.C. (1964). Food relationships on the intertidal sandy beaches of the Cape Peninsula. South African Journal of Science 60(2): 35–41. https://hdl.handle.net/10520/AJA00382353_1153 |
| `chihuahuan-rabbit-carrion` | McKinnerney, M. (1978). Carrion communities in the northern Chihuahuan Desert. The Southwestern Naturalist 23(4): 563–576. https://doi.org/10.2307/3671178 |
| `crystal-river-power-plant-web` | Kemp, W.M., Smith, W.H.B., McKellar, H.N., Lehman, M.E., Homer, M., Young, D.L. & Odum, H.T. (1977). Energy cost-benefit analysis applied to power plants near Crystal River, Florida. In: Hall, C.A.S. & Day, J.W. Jr. (eds), Ecosystem Modeling in Theory and Practice: An Introduction with Case Histories. Wiley, New York, pp. 507–543. |
| `deep-creek-desert-stream` | Koslucher, D.G. & Minshall, G.W. (1973). Food habits of some benthic invertebrates in a northern cool-desert stream (Deep Creek, Curlew Valley, Idaho-Utah). Transactions of the American Microscopical Society 92(3): 441–452. https://doi.org/10.2307/3225248 |
| `duffin-creek-seasonal-webs` | Tavares-Cromar, A.F. & Williams, D.D. (1996). The Importance of Temporal Resolution in Food Web Analysis: Evidence from a Detritus-Based Stream. Ecological Monographs 66(1): 91–113. https://doi.org/10.2307/2963482 |
| `duke-forest-rotting-log-webs` | Savely, H.E. (1939). Ecological Relations of Certain Animals in Dead Pine and Oak Logs. Ecological Monographs 9(3): 321–385. https://doi.org/10.2307/1943233 |
| `elkhorn-slough-macginitie-web` | MacGinitie, G.E. (1935). Ecological aspects of a California marine estuary. American Midland Naturalist 16(5): 629–765. https://doi.org/10.2307/2420105 |
| `es-george-amphibian-pond-web` | Wilbur, H.M. (1972). Competition, predation, and the structure of the Ambystoma-Rana sylvatica community. Ecology 53(1): 3–21. https://doi.org/10.2307/1935707 |
| `gatun-lake-pre-invasion` | Zaret, T.M. & Paine, R.T. (1973). Species introduction in a tropical lake. Science 182(4111): 449–455. https://doi.org/10.1126/science.182.4111.449 |
| `huizache-caimanero` | Zetina-Rejón, M.J., Arreguín-Sánchez, F. & Chávez, E.A. (2003). Trophic structure and flows of energy in the Huizache-Caimanero lagoon complex on the Pacific coast of Mexico. Estuarine, Coastal and Shelf Science 57(5-6):803-815. https://doi.org/10.1016/S0272-7714(02)00410-9 (predator-prey dietary matrix: paper Table 3; obtained via the two agreeing machine-readable mirrors - Mangal network 86, https://mangal.io/api/v2/network/86, and Netzschleuder zetina_2003_20030101_86, https://networks.skewed.de/net/mangal - 26 nodes / 189 weighted links each, cross-checked identical). |
| `ithaca-dung-insect-web` | Valiela, I. (1974). Composition, Food Webs and Population Limitation in Dung Arthropod Communities During Invasion and Succession. The American Midland Naturalist 92(2): 370–385. https://doi.org/10.2307/2424302 |
| `kentucky-springbrook-web` | Minshall, G.W. (1967). Role of allochthonous detritus in the trophic structure of a woodland springbrook community. Ecology 48(1): 139–149. https://doi.org/10.2307/1933425 |
| `knysna-estuary-web` | Day, J.H. (1967). The biology of Knysna estuary, South Africa. In: Lauff, G.H. (ed.), Estuaries. American Association for the Advancement of Science Publication 83, Washington DC, pp. 397–407. |
| `lake-hayq` | Fetahi, T., Schagerl, M., Mengistou, S. & Libralato, S. (2011). Food web structure and trophic interactions of the tropical highland lake Hayq, Ethiopia. Ecological Modelling 222(3): 804–813. https://doi.org/10.1016/j.ecolmodel.2010.09.038 |
| `lake-ontario-offshore-web` | Stewart, T.J. & Sprules, W.G. (2011). Carbon-based balanced trophic structure and flows in the offshore Lake Ontario food web before (1987–1991) and after (2001–2005) invasion-induced ecosystem change. Ecological Modelling 222(3): 692–708. https://doi.org/10.1016/j.ecolmodel.2010.10.024 |
| `lake-qiandaohu` | Liu, Q.-G., Chen, Y., Li, J.-L. & Chen, L.-Q. (2007). The food web structure and ecosystem properties of a filter-feeding carps dominated deep reservoir ecosystem. Ecological Modelling 203(3–4): 279–289. https://doi.org/10.1016/j.ecolmodel.2006.11.028 (primary Ecopath study; closed access, abstract verified via RePEc; matrix accessed via Mangal network 1473) |
| `lake-texoma-cove-web` | Patten, B.C., Egloff, D.A. & Richardson, T.H. (1975). Total ecosystem model for a cove in Lake Texoma. In: Patten, B.C. (ed.) Systems Analysis and Simulation in Ecology, Vol. 3, pp. 205–421. Academic Press. https://doi.org/10.1016/b978-0-12-547203-6.50018-9 |
| `linesville-creek-web` | Cummins, K.W., Coffman, W.P. & Roff, P.A. (1966). Trophic relationships in a small woodland stream. SIL Proceedings, 1922–2010 16(2): 627–638. https://doi.org/10.1080/03680770.1965.11895740 |
| `long-island-ddt-estuary-web` | Woodwell, G.M. (1967). Toxic substances and ecological cycles. Scientific American 216(3): 24–31. https://doi.org/10.1038/scientificamerican0367-24 |
| `mondego-benthic` | Baeta, A., Niquil, N., Marques, J.C. & Patrício, J. (2011). Modelling the effects of eutrophication, mitigation measures and an extreme flood event on estuarine benthic food webs. Ecological Modelling 222(6): 1209–1221. https://doi.org/10.1016/j.ecolmodel.2010.12.010 |
| `mulgrave-river` | Rayner, T.S., Pusey, B.J., Pearson, R.G. & Godfrey, P.C. (2010). Food web dynamics in an Australian Wet Tropics river. Marine and Freshwater Research 61(8): 909–917. https://doi.org/10.1071/MF09202. |
| `nepenthes-albomarginata-web` | Beaver, R.A. 1985. Geographical variation in food web structure in Nepenthes pitcher plants. Ecological Entomology 10(3): 241–248. https://doi.org/10.1111/j.1365-2311.1985.tb00720.x — primary source; 20-node West Malaysian Nepenthes albomarginata web via Mangal dataset 87 / network 1449 (https://mangal.io/api/v2/network/1449). |
| `nepenthes-ampullaria-web` | Beaver, R.A. (1985). Geographical variation in food web structure in Nepenthes pitcher plants. Ecological Entomology 10(3): 241–248. https://doi.org/10.1111/j.1365-2311.1985.tb00720.x |
| `northern-california-current-webs` | Ruzicka, J.J., Brodeur, R.D., Emmett, R.L. et al. (2012). Interannual variability in the Northern California Current food web structure: changes in energy flow pathways and the role of forage fish, euphausiids, and jellyfish. Progress in Oceanography 102: 19–41. https://doi.org/10.1016/j.pocean.2012.02.002 |
| `nz-pine-harvest-stream-webs` | Thompson, R.M. & Townsend, C.R. (2004). Land‐use influences on New Zealand stream communities: Effects on species composition, functional organisation, and food‐web structure. New Zealand Journal of Marine and Freshwater Research 38(4): 595–608. https://doi.org/10.1080/00288330.2004.9517265 |
| `ovre-heimdalsvatn` | Larsson, P., Brittain, J.E., Lien, L., Lillehammer, A. & Tangen, K. (1978). The lake ecosystem of Øvre Heimdalsvatn. Holarctic Ecology 1(2–3): 304–320. https://doi.org/10.1111/j.1600-0587.1978.tb00965.x |
| `oxshott-pine-insect-web` | Richards, O.W. (1926). Studies on the ecology of English heaths: III. Animal communities of the felling and burn successions at Oxshott Heath, Surrey. Journal of Ecology 14(2): 244–281. https://doi.org/10.2307/2256021 |
| `pamlico-oligohaline-web` | Copeland, B.J., Tenore, K.R. & Horton, D.B. (1974). Oligohaline regime. In: Odum, H.T., Copeland, B.J. & McMahan, E.A. (eds) Coastal Ecological Systems of the United States, Vol. 2, pp. 315–357. The Conservation Foundation, Washington, D.C. |
| `potreirinho-creek` | Motta, R.L. & Uieda, V.S. (2005). Food web structure in a tropical stream ecosystem. Austral Ecology 30(1): 58–73. https://doi.org/10.1111/j.1442-9993.2005.01424.x |
| `rheidol-stream-web` | Jones, J.R.E. (1950). A Further Ecological Study of the River Rheidol: The Food of the Common Insects of the Main-Stream. The Journal of Animal Ecology 19(2): 159–174. https://doi.org/10.2307/1525 — primary field gut-content study (published November 1950; sampled date recorded in Mangal 1524 as 1948-02-01). |
| `river-cam-fish-web` | Hartley, P.H.T. (1948). Food and Feeding Relationships in a Community of Fresh-Water Fishes. The Journal of Animal Ecology 17(1): 1–14. https://doi.org/10.2307/1604 — primary field-observation and gut-content study (Mangal record date field 1939-01-01, i.e. sampled 1939). |
| `san-diego-sand-bottom-web` | Clarke, T.A., Flechsig, A.O. & Grigg, R.W. (1967). Ecological studies during Project Sealab II. Science 157(3795): 1381–1389. https://doi.org/10.1126/science.157.3795.1381 |
| `sapelo-salt-marsh-web` | Teal, J.M. (1962). Energy flow in the salt marsh ecosystem of Georgia. Ecology 43(4): 614–624. https://doi.org/10.2307/1933451 |
| `southern-scotia-sea-web` | Hopkins, T.L., Ainley, D.G., Torres, J.J. & Lancraft, T.M. (1993). Trophic structure in open waters of the marginal ice zone in the Scotia-Weddell confluence region during spring (1983). Polar Biology 13(6): 389–397. https://doi.org/10.1007/BF01681980 |
| `st-marks-seagrass-web` | Christian, R.R. & Luczkovich, J.J. (1999). Organizing and understanding a winter’s seagrass foodweb network through effective trophic levels. Ecological Modelling 117(1): 99–124. https://doi.org/10.1016/S0304-3800(99)00022-8 |
| `tapong-bay-lagoon-ecopath` | Lin, H.-J., Dai, X.-X., Shao, K.-T. et al. (2006). Trophic structure and functioning in a eutrophic and poorly flushed lagoon in southwestern Taiwan. Marine Environmental Research 62(1): 61–82. https://doi.org/10.1016/j.marenvres.2006.03.003 |
| `torch-bay-intertidal-web` | Paine, R.T. (1980). Food Webs: Linkage, Interaction Strength and Community Infrastructure. Journal of Animal Ecology 49(3): 666–685. https://doi.org/10.2307/4220 — primary study; 26-node / 45-link Torch Bay web via Mangal dataset 111, network 1486 (https://mangal.io/api/v2/network/1486). |
| `trelease-woods-bird-web` | Twomey, A.C. (1945). The Bird Population of an Elm-Maple Forest with Special Reference to Aspection, Territorialism, and Coactions. Ecological Monographs 15(2): 173–205. https://doi.org/10.2307/1948602 |
| `tropical-epipelagic-parin-web` | Parin, N.V. (1970). Ichthyofauna of the Epipelagic Zone. Israel Program for Scientific Translations, Jerusalem, 206 pp. (English translation of the Russian edition of 1968) |
| `upper-mississippi-dam19-web` | Carlson, C.A. (1968). Summer bottom fauna of the Mississippi River, above Dam 19, Keokuk, Iowa. Ecology 49(1): 162–169. https://doi.org/10.2307/1933577 |
| `vilas-temporary-pond-webs` | Schneider, D.W. (1997). Predation and food web structure along a habitat duration gradient. Oecologia 110(4): 567–575. https://doi.org/10.1007/s004420050197 |
| `welsh-dee-tributaries-web` | Badcock, R.M. (1949). Studies in stream life in tributaries of the Welsh Dee. Journal of Animal Ecology 18(2): 193–208. https://doi.org/10.2307/1599 |
| `western-aleutians-otter-web` | Simenstad, C.A., Estes, J.A. & Kenyon, K.W. (1978). Aleuts, Sea Otters, and Alternate Stable-State Communities. Science 200(4340): 403–411. https://doi.org/10.1126/science.200.4340.403 — primary source; 15-node / 26-link matrix via Mangal dataset 51, network 1281 (https://mangal.io/api/v2/network/1281). |
| `yellowstone-thermal-spring` | Collins, N.C., Mitchell, R. & Wiegert, R.G. (1976). Functional analysis of a thermal spring ecosystem, with an evaluation of the role of consumers. Ecology 57(6): 1221–1232. https://doi.org/10.2307/1935046 |
| `yorkshire-streams-percival-web` | Percival, E. & Whitehead, H. (1929). A quantitative study of the fauna of some types of stream-bed. Journal of Ecology 17(2): 282–314. https://doi.org/10.2307/2256044 |

## Webs labelled "human-reviewed" (120)

This claim cannot be checked from the repository. Please confirm that a person reviewed each one, or remove the words.

`aiguillon-cove`, `aleutian-islands-1963`, `angola-shelf`, `atlantic-rainforest-streams`, `australian-brown-web`, `azerbaijan-tetrapod-mosaic`, `baffin-bay`, `bahia-malaga`, `baia-da-onca`, `baltic-sea`, `bamboung`, `banc-darguin`, `bandon-bay`, `barents-sea`, `beaufort-sea`, `bialowieza-seasonal-vertebrate-web`, `bridge-brook-lake`, `broadstone-stream`, `brouage-mudflat`, `bylot-island-tundra`, `carretas-pereyra`, `celestun-lagoon`, `celtic-sea-shelf`, `chaco-serrano-fragmentation`, `chantuto-panzacola`, `chatham-rise`, `chesapeake-bay`, `coorong-south-lagoon`, `culbin-sands-lagoon`, `cypress-wetland`, `danajon-reef`, `east-bass-strait`, `east-scotia-ridge-vents`, `eastern-bering-sea`, `eastern-chukchi-sea`, `eastern-scotian-shelf-1980`, `freeling-springs`, `french-frigate-shoals`, `gazi-bay`, `gironde-estuary`, `golfo-dulce`, `gom-seep-macrobenthos`, `grand-caricaie-cladietum-control`, `guaymas-seep-clam-bed`, `gulf-of-california-islands`, `gulf-of-nicoya`, `gulf-of-thailand`, `hainich-beech-soil`, `hauraki-gulf`, `herschel-island-tundra`, `high-himalaya-aeolian`, `hudson-bay`, `huizache-caimanero`, `hwange-plankton-metaweb`, `itaipu-reservoir`, `ivishak-spring-stream`, `java-sea`, `jiron-dog-carrion`, `kerguelen-plateau`, `laramie-basin-saline-wetlands`, `lerderderg-intermittent-stream`, `little-rock-lake`, `los-monegros-salt-lakes`, `lough-hyne`, `mae-klong-estuary`, `magellanic-rabbit-steppe`, `mandinga-lagoon`, `middle-parana-floodplain`, `midtdalsbreen-pioneer`, `mont-saint-michel-bay`, `moreton-bay`, `mulgrave-river`, `namib-fog-oasis`, `nepenthes-albomarginata-web`, `newfoundland-labrador-shelf-1985`, `north-west-shelf`, `northern-benguela`, `northern-gulf-st-lawrence-1985`, `northern-oman-sea`, `northern-south-china-sea-1970`, `osa-wet-toad-carrion`, `otago-harbour-intertidal`, `pearl-river-estuary`, `port-phillip-bay`, `potreirinho-creek`, `potter-cove`, `prince-william-sound`, `qassinnguit-glacier-foreland`, `rasca-forest-soil`, `rio-de-la-plata`, `ross-sea-shelf-web`, `san-jorge-gulf`, `san-simon-bay`, `sao-paulo-tide-pool-cgp3`, `sao-paulo-tide-pool-pgubp3`, `scotch-broom-silwood`, `seine-southern-channel`, `sene-gambian-shelf`, `serengeti`, `shortgrass-prairie`, `southern-benguela`, `st-lawrence-tide-pool-pp2i3`, `tapajos-river`, `taputeranga-reef`, `tasmanian-seamounts`, `tasmanian-waters`, `terminos-seagrass-mangrove`, `torch-bay-intertidal-web`, `tuesday-lake`, `upper-peirce-reservoir`, `uvea-atoll`, `veta-la-palma-wetland`, `weddell-sea`, `west-greenland-shelf`, `west-hawaii-reefs`, `western-aleutians-otter-web`, `western-antarctic-peninsula`, `western-bering-sea`, `white-river-peatland-soils`, `ythan-estuary`

