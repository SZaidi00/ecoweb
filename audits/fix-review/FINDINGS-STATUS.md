# Status of the 147 audit findings after pull requests #78 to #82

Each finding from `audits/full-verification/FINDINGS.md` (branch audit/full-verification) is marked
**verified fixed**, **not fixed**, **disputed** or **not fully checked**. "Verified fixed" is used only
where I opened the source (or the finding needed none) and saw the fix in the file. "Not fully checked"
means the file shows the change the audit asked for, but I could not reopen the source; the evidence
names the file needed.

Marked so far: 27 of 147. not fixed: 5, not fully checked: 16, verified fixed: 6

## Critical (2)

| No. | Where | Status | PR | Evidence |
|---|---|---|---|---|
| F032 | weddell-sea | **not fully checked** | #78 | Source file could not be downloaded here (networks.skewed.de blocked), so the 164 rebuilt links were not compared with GATEWAy. Checked in the file: the 4 unsupported links are gone (Adélie penguin, emperor penguin and crabeater seal to leopard seal; emperor penguin to killer whale); the 40 shelf and bottom fishes now sit in an 'Other fishes' pool eaten by emperor penguins, Weddell and leopard seals; the descriptions no longer say the source does not resolve producers, copepods or squid. New concerns: trophic levels are inflated by the pooling (krill 3.87, salps 3.84, copepods 4.26, killer whale 6.55), 'Primary producers' are drawn eating 'Other zooplankton', and the curator label says human-reviewed on a web rebuilt on 2026-12-31. Needs: gateway_foodwebs.csv.zip from networks.skewed.de (or the iDiv GATEWAy 1.0 CSV). |
| F033 | little-rock-lake | **verified fixed** | #78 | The web is withdrawn: data/webs/freshwater/little-rock-lake.json, its index entry, species occurrences and About entry are gone; ECOSYSTEMS.md says withdrawn and names the original Martinez 1991 table for any rebuild. Left over: README still says 250 webs and 53 freshwater (the count is now 249 and 52). |

## High (23)

| No. | Where | Status | PR | Evidence |
|---|---|---|---|---|
| F001 | packages/cascade/src/cascade.ts; CascadePanel "The hardest hit, X, lost N%" | **verified fixed** | #80 | Ran every single removal in all 249 webs (5,558 runs) against a separate calculation: the final 'lost N% of its food' figure the panel now uses is right in all 27,752 cases. The hardest-hit sentence and the state lists use it. Left over: the collapsed 'Wave by wave' list still shows the loss at the moment a group changed state, which is lower than the final figure in 1,503 cases (bamboung, remove phytoplankton: Bonga shad 'lost 30%' in the wave list, 70% in the summary). |
| F002 | data/webs/*/azerbaijan-tetrapod-mosaic.json: meta.sourceUrl and citations | **verified fixed** | #79 | Opened the new source link, https://doi.org/10.5061/dryad.zcrjdfndg: it resolves to the Dryad record 'Ecological network complexity scales with area' (Galiana), which lists data-empirical-nar.zip. Both broken Zenodo DOIs (5759911, 3967895) are gone from the web, the About page and the notes. |
| F016 | celestun-lagoon | **not fully checked** | #79 | The file now has both links the audit reads from Table 2 (macrocrustaceans to phytoplankton-feeding fishes 0.02, polychaetes to microcrustaceans 0.04) and the note no longer blames rounding; it names the four self-feeding cells. I could not reopen Table 2: the source is one chapter of a long Fisheries Centre report PDF that my reader cuts off before p.241. Needs: Zeller-et-al-Mexico-Brazil.pdf (Fisheries Centre Research Reports 11(6)), Table 2 on p.241. |
| F017 | west-greenland-shelf | **not fully checked** | #79 | The link adult Greenland halibut to toothed whales, 0.04, is now in the file, and the toothed-whale diet now sums to 0.770 as the note says. The source volume PDF (vliz.be 380273.pdf) is cut off by my reader long before p.117, so Table 2 was not reopened. Needs: Pedersen & Zeller 2001, Fisheries Centre Research Reports 9(4), Table 2 p.117. |
| F024 | celtic-sea-shelf | **not fully checked** | #79 | Rebuilt from Hernvann's thesis Tables 4.A2 and 4.A4. Every value the audit quoted from the paper's Table B2 and B4 now matches the file (toothed whales and seals eat cephalopods 0.563 and pouts and sandeels 0.080; baleen whales eat benthivorous demersal fish 0.169 and no longer eat pouts and sandeels; mackerel and blue whiting eat cephalopods 0.006 and 0.015; cephalopods eat benthic filter and deposit feeders 0.159; cephalopod biomass 0.32). I could not open the thesis (HAL shows a bot check) or the paper's Data Sheet 1, so the other 230-odd weights were not checked. New: detritus now sits at trophic level 1.85 (bacteria pooled in), against the rule in docs/data-format.md that detritus is level 1. Needs: Frontiers 10.3389/fmars.2020.578717 Data Sheet 1 (Tables B2, B4), or the thesis PDF tel-05144643 pp.347-350. |
| F028 | lough-hyne | **not fully checked** | #79 | In the file: Turbularia indivisa is now in 'Anemones, corals & hydroids' and Colomastix pusilla in 'Amphipods'; the false sponge-to-zooplankton link is gone, and so are two links that existed only through Turbularia (polychaetes to sea slugs, zooplankton to polychaetes); a cnidarians-to-decapods link was added for the hydroid's shrimp row. That gives 181 links rather than the audit's 182, and the other agent's reasoning for the difference is sound. Trophic levels were recomputed and the copepod count now says 17. The GATEWAy file could not be downloaded here, so the links were not recompared. Needs: gateway_foodwebs.csv.zip (networks.skewed.de) or GATEWAy 1.0. |
| F030 | tuesday-lake | **verified fixed** | #79 | Opened the cited paper (Cohen, Jonsson & Carpenter 2003, PMC149910): the abstract says 'Tuesday Lake, Michigan, United States'. The web's location now reads 'Tuesday Lake, Michigan, USA', the note says 'The lake is in Michigan, as stated by Cohen et al.', and the sentence calling the source wrong is gone. The pin (46.23, -89.53) is about 1.5 km from the dataset's 46.2167, -89.5333; it was not moved, which is close enough for a map pin. |
| F034 | azores-open-ocean-ewe | **not fixed** | #79 | Web unchanged (163 links, same weights); only the note text changed. The audit did open the finished Supplementary Table 1 (Table 1.docx, listed by the journal's supplement service for Frontiers article 217514, sha256 9519966b...e8fe1fc) and gives the differences (12 missing links, 5 extra, 25 weights). So the file exists; the other agent could not download it, and neither can I from here. Needs: Morato et al. 2016, Frontiers in Marine Science, Supplementary Table 1 (Table 1.docx). |
| F036 | chantuto-panzacola | **not fixed** | #79 | The five cells are unchanged (147 links, no weight changes) and the 'UNRESOLVED' KNOWN_EXCEPTIONS entry for snappers is still in validate.py. The audit did open the source: it read Table 4 of the thesis PDF pages 34-36 and gives all five corrected values. The fix could be made from those numbers once someone reopens the table. Needs: UNAM thesis 0796292.pdf, pages 34-36 (Hydrobiologia 827: 234-236). |
| F041 | rio-de-la-plata | **not fully checked** | #79 | All six cells now match the audit's reading of Table 2A: adult striped weakfish eats shrimps 0.171 (zooplankton and phytoplankton links gone; pelagic fishes and other benthos 0.009 each), the false flatfishes-to-codling link is gone, coastal sharks and rays to the hake group is 0.010, mussels to demersal bottom fishes 0.005 is added, zooplankton to juvenile weakfish is 0.100. The 'SOURCE CAVEAT' in the note is replaced by a correction line. Table 2A is printed as page pictures that my reader cannot read, so I did not reopen it. Needs: Damiano & Lercari 2022, Lat. Am. J. Aquat. Res. 50(3), Table 2A pp.415-416. |
| F044 | northern-oman-sea | **not fully checked** | #79 | Rebuilt: 13 links moved, 13 added and 12 weights changed, mostly by swapping the small-pelagic, medium-pelagic and mesopelagic rows and columns. I opened the PDF (jifro.ir/article-1-4312-en.pdf): the text confirms the Table 3 column order and cannibalism in bentho-pelagics, medium demersals, benthos and crustaceans, but my reader cannot lay out the matrix cells, so the links were not checked. A warning sign remains: the trophic levels recomputed from the rebuilt matrix are far from the paper's printed Table 1 (medium demersals 5.59 against 2.86, penaeid shrimps 4.94 against 3.19, crustaceans 4.89 against 2.83, sharks 5.48 against 4.34), and the paper itself says levels run from 2.86 to 4.34. A correct copy of an Ecopath matrix normally gives back the printed levels, so the matrix may still be misread. Also new: the badge stays 'empirical' although the descriptions say most diets come from other studies (Raeisi, Rastgoo, Mohamed, Guénette, Tesfamichael), which breaks the badge rule #81 adopted. Needs: the same PDF, Table 3, read by a person. |
| F052 | species page: pinfish | **verified fixed** | #80 | The Terminos node 'sparidae' is now 'Western Atlantic seabream', with Archosargus rhomboidalis in its text, and the rebuilt Pinfish page (data/species/entries/pinfish.json) lists only the St. Marks and Chassahowitzka pinfish. |
| F064 | app: Species panel, Scientific details (apps/web/src/components/SpeciesPanel.tsx | **not fully checked** | #80 | In code and data: the panel label now comes from a new meta.biomassUnit field, and exactly the 16 webs the audit named carry their units (7 g C/m², mg C/m², kg C/km², 2 kg C/ha, kg/km², mg/m², t/km² dry weight, g ash-free dry/m², thousand tonnes). Not seen in a browser (no Chrome here). Left over: respiration, import and export are still shown with no unit. |
| F066 | app: web page on a phone (apps/web/src/pages/WebPage.tsx) | **not fully checked** | #80 | WebPage.tsx now stacks the canvas (55% of the screen height, at least 320 px) above the panel below the md breakpoint (768 px). The code reads right, but I could not look at it at phone size because there is no browser here. |
| F067 | app: web page, browser Back during a removal (WebPage.tsx) | **not fully checked** | #80 | The removal state now lives in a reducer (lib/cascadeState.ts, with unit tests) and an effect resets it and clears the canvas whenever webId changes. That is the proposed fix. I could not replay the Moreton Bay / Serengeti / Back sequence without a browser. |
| F070 | app: world map (apps/web/src/components/MapLanding.tsx) | **not fixed** | #80 | Pins now keep the same screen size when zooming and have a smaller click circle, but close pins are separated by moving them at least 19 map units apart, once, at world scale, and the moved position is what the map draws at every zoom. I ran the new declutterMapPins on the 249 webs: 191 pins are drawn away from their study site, 190 of them by more than 500 km and 109 by more than 1,000 km. Examples: Lough Hyne (Ireland) is drawn at 79.7 N, Tuesday Lake at 84.9 N, Hengill (Iceland) near the Canary Islands, Zackenberg (NE Greenland) in the Sahara at 21.6 N, 3.8 E. So pins no longer open the wrong web, but most of them no longer show where the web is. This also undoes the pin corrections of F102 and F103. Script: audits/fix-review/scripts/pin_displacement.mts. |
| F104 | webs: laramie-basin-saline-wetlands | **not fully checked** | #79 | Both proposed changes are in the file: zooplankton to caddisfly larvae is 0.07, and the mayfly's 0.60 now comes from bacteria instead of detritus. The caddisfly total is now 0.94, which matches the note. Levels were recomputed (mayfly 2.0 to 2.63). I could not open Lovvorn (2023) Appendix Table A1, which is a journal supplement. Needs: Lovvorn 2023, Ecosystems 26:457-472, Electronic Supplementary Material 1 (Appendix Table A1). |
| F105 | webs: magellanic-rabbit-steppe | **not fully checked** | #79 | Both fox links (shrubs, small native carnivores) are gone, the count is 97 and the note now says 540 raw links give 97 guild links. The 'even fruit' claim is gone from the foxes' text. Supplementary Table 1S is a journal download I could not open here. Needs: Mann-Vollrath et al. 2024, Supplementary Table 1S. |
| F110 | golfo-dulce | **verified fixed** | #79 | Opened the authors' model in EcoBase (model 53, from the public GlobalPPREstimation mirror on GitHub, the copy the audit also used). Small demersals now eat portunid crabs 0.04 and no serranids; carangids eat small benthos 0.02. Every other link matches the model apart from the snappers column the audit already flagged as EcoBase's slip. New: the recomputed trophic levels are too low. Bacteria, which eat only detritus, are shown at level 1.85 instead of 2.0, and dolphins at 4.09 against the model's 4.31, because the 0.15 and 0.06 import shares were counted as level 0, although the note says imports were counted at level 1. Script: ecobase_compare.py with mappings/golfo-dulce.ecobase53.json. |
| F111 | barents-sea | **not fixed** | #79 | Unchanged. I opened EcoBase model 64 (same mirror): juvenile cod eats juvenile saithe 0.048 and no benthic piscivores, which is what the audit says. The web still has no saithe-to-cod link and gives benthic piscivores to cod 0.037. The other agent asked for CEFAS report 117, but EcoBase already settles it, and the audit gave the two corrected values (saithe to cod 0.024, benthic piscivores to cod 0.013). #82 also moved the note's sentence about three cells read as 0.015 instead of the printed (0.15) into audits/step5-build-notes.md. That sentence is a data caveat for readers, not a build note. Needs (only if you want the printed table too): CEFAS Science Series Technical Report 117, Table 4 pp.23-25. |
| F123 | qassinnguit-glacier-foreland | **not fully checked** | #79 | All seven link changes the audit listed are in the file (5 added, 2 removed, 32 to 35 links). The four descriptions are rewritten: the moth now points to the harvestman, the sarcoptiform mites are not linked to Collinsia, Oreoneta alone appears in beetle guts, and the reciprocal beetle-spider feeding is stated. Levels were recomputed. Figure 6 of the paper is an image, which I could not read here. Needs: the paper's PDF, Figure 6 (PDF page 11). |
| F126 | osa-wet-toad-carrion | **not fully checked** | #79 | The toad-to-fly-eggs link is removed, and the solid Scarabaeids-to-Formicids arrow is drawn as six links (2 scarab nodes x 3 ant nodes), with a note that the source gives groups only. Left over: the fly-eggs node still carries the role 'primary-consumer' at level 2.0 although it now eats nothing; the audit's other option was to show eggs as a stage without a feeding link and say so. Figure 1 was not reopened here (Zenodo 10740541 could not be downloaded). Needs: Cornaby 1974, Figure 1, p.54 (Zenodo 10740541). |
| F141 | del-mar-kelp-bed-web | **not fully checked** | #79 | The purple urchin to Tealia link is removed, both descriptions are fixed (urchin now 'eaten by 4 hunters'), the note now says Figure 9 has 18 boxes and 28 arrows and that 12 links and 3 nodes come only from Mangal network 94, and the badge is composite. This is the fix the audit proposed. Figure 9 is an image I could not read here. New: the visitor-facing texts now carry change history ('after the unsupported anemone link was removed', 'the former purple-urchin link ... was removed'). Needs: the NOAA PDF of the paper, Figure 9 p.683. |

## Medium (41)

| No. | Where | Status | PR | Evidence |
|---|---|---|---|---|
| F003 | data/webs/*/chaco-serrano-fragmentation.json: second citation | **pending** |  |  |
| F004 | data/webs/*/lake-qiandaohu.json: provenance | **pending** |  |  |
| F005 | data/webs/*/baltic-sea.json: provenance | **pending** |  |  |
| F006 | data/webs/*/gulf-of-thailand.json: scads, benthos, shrimps | **pending** |  |  |
| F014 | scripts/pipeline/validate.py | **pending** |  |  |
| F021 | east-scotia-ridge-vents | **pending** |  |  |
| F023 | falkland-shelf-squid-ewe | **pending** |  |  |
| F029 | lough-hyne | **pending** |  |  |
| F038 | carretas-pereyra | **pending** |  |  |
| F040 | caete-mangrove-estuary | **pending** |  |  |
| F042 | rio-de-la-plata | **pending** |  |  |
| F043 | madeira-oceanic-ewe | **pending** |  |  |
| F046 | golfo-dulce,rasca-forest-soil,french-frigate-shoals,banc-darguin,qassinnguit-gla | **pending** |  |  |
| F049 | chantuto-panzacola | **pending** |  |  |
| F053 | species pages: shrimps, amoebae, krill, large pelagics, central mudminnow, plant | **pending** |  |  |
| F054 | species pages: missed joins | **pending** |  |  |
| F057 | apps/web/src/pages/AboutPage.tsx (Datasets & references) | **pending** |  |  |
| F059 | ECOSYSTEMS.md section 1 'Current content' | **pending** |  |  |
| F062 | REGION-CANDIDATES.md | **pending** |  |  |
| F068 | app: web page opened on a species (GraphView.ts, fitView and viewBeforeFocus) | **pending** |  |  |
| F078 | scotch-broom-silwood,rio-de-la-plata,port-phillip-bay,upper-peirce-reservoir | **pending** |  |  |
| F079 | danjiangkou-reservoir,rocas-atoll-reef,tasmanian-seamounts,tasmanian-waters,chat | **pending** |  |  |
| F080 | lough-hyne | **pending** |  |  |
| F081 | st-lawrence-tide-pool-pp2i3 | **pending** |  |  |
| F087 | all 250 web pages | **pending** |  |  |
| F092 | ECOSYSTEMS.md, docs/research.md, packages/schema | **pending** |  |  |
| F095 | french-frigate-shoals | **pending** |  |  |
| F096 | several webs | **pending** |  |  |
| F102 | western-antarctic-peninsula | **pending** |  |  |
| F108 | app: map biome filter (apps/web/src/components/MapLanding.tsx) | **pending** |  |  |
| F109 | san-diego-sand-bottom-web, welsh-dee-tributaries-web | **pending** |  |  |
| F112 | barnegat-bay-ewe | **pending** |  |  |
| F116 | azerbaijan-tetrapod-mosaic | **not fully checked** | #79 | The note and the vulture text now say plainly that links come from Galiana's 50% matrix (BARMdiet_binFUNDLINKS_50.RData), that the vulture links are carcass feeding found only there, and that 26 TETRA-EU links are not drawn. The second half of the proposed fix, checking those 26 against the .RData file, was not done: the note says the Dryad download returned 401. Needs: data-empirical-nar.zip from https://doi.org/10.5061/dryad.zcrjdfndg. |
| F117 | ECOSYSTEMS.md blocked rows | **pending** |  |  |
| F118 | ECOSYSTEMS.md L700, L633 | **pending** |  |  |
| F129 | midtdalsbreen-pioneer | **pending** |  |  |
| F134 | hwange-plankton-metaweb | **pending** |  |  |
| F135 | middle-parana-floodplain | **pending** |  |  |
| F136 | middle-parana-floodplain | **pending** |  |  |
| F142 | los-monegros-salt-lakes | **pending** |  |  |
| F144 | golfo-dulce | **pending** |  |  |

## Low (81)

| No. | Where | Status | PR | Evidence |
|---|---|---|---|---|
| F007 | data/webs/*/baltic-sea.json: licenseNote | **pending** |  |  |
| F008 | data/webs/*/banc-darguin.json: licenseNote | **pending** |  |  |
| F009 | data/webs/*/banc-darguin.json: node octopus | **pending** |  |  |
| F010 | data/webs/*/gironde-estuary.json: node mysids | **pending** |  |  |
| F011 | data/webs/*/sao-paulo-tide-pool-pgubp3.json: node zooplankton | **pending** |  |  |
| F012 | data/webs/*/mill-stream-chalk-web.json: node worms | **pending** |  |  |
| F013 | data/webs/*/llanos-stream-fish-webs.json: node fish-pieces | **pending** |  |  |
| F015 | CONTRIBUTING.md, .github/workflows/ci.yml, deploy.yml | **pending** |  |  |
| F018 | lesser-antilles-pelagic-ecopath | **pending** |  |  |
| F019 | terminos-seagrass-mangrove | **pending** |  |  |
| F020 | guaymas-seep-clam-bed | **pending** |  |  |
| F022 | ross-sea-shelf-web | **pending** |  |  |
| F025 | celtic-sea-shelf | **not fixed** | #82 | The phytoplankton to detritus link (0.05) is still drawn, because bacteria are still pooled into detritus. The other agent says it needs the thesis, but the proposed fix needs no new source (give bacteria their own node or drop the link and say so), and #79 already rebuilt this web from the same thesis tables. Step 2 also raised detritus to trophic level 1.85, so the node now breaks the 'detritus is level 1' rule as well. |
| F026 | southern-benguela | **pending** |  |  |
| F027 | southern-benguela | **pending** |  |  |
| F031 | ythan-estuary | **pending** |  |  |
| F035 | grand-caricaie-cladietum-control | **pending** |  |  |
| F037 | chantuto-panzacola | **pending** |  |  |
| F039 | caete-mangrove-estuary | **pending** |  |  |
| F045 | beaufort-sea,western-bering-sea,gulf-of-thailand,carretas-pereyra,chantuto-panza | **pending** |  |  |
| F047 | bahia-falsa-san-quintin-parasite-web,carpinteria-salt-marsh-parasite-web,gulf-of | **pending** |  |  |
| F048 | pearl-river-estuary,san-jorge-gulf,northern-benguela | **pending** |  |  |
| F050 | chesapeake-bay,prince-william-sound,rasca-forest-soil | **pending** |  |  |
| F051 | caete-mangrove-estuary | **pending** |  |  |
| F055 | rheidol-stream-web, veta-la-palma-wetland | **pending** |  |  |
| F056 | java-sea, north-west-shelf, lough-hyne, culbin-sands-lagoon, gironde-estuary, ba | **pending** |  |  |
| F058 | apps/web/src/pages/AboutPage.tsx (webSources) | **pending** |  |  |
| F060 | ECOSYSTEMS.md ledger | **pending** |  |  |
| F061 | ECOSYSTEMS.md line 252 east-pacific-rise-vent (blocked) | **pending** |  |  |
| F063 | verified/iceland.md, verified/iceland-research.md, implemented/verified/turkey.m | **pending** |  |  |
| F065 | app: BiomePage.tsx, BiomeGrid.tsx | **pending** |  |  |
| F069 | app: badge tooltip and side panel (ProvenanceBadge.tsx) | **pending** |  |  |
| F071 | app: world map hover card (MapLanding.tsx) | **pending** |  |  |
| F072 | CONTRIBUTING.md, .github/PULL_REQUEST_TEMPLATE.md, docs/data-format.md | **pending** |  |  |
| F073 | docs/research.md, ECOSYSTEMS.md sections 1, 6, 8, 9 | **pending** |  |  |
| F074 | apps/web/src/components/PixiCanvas.tsx | **pending** |  |  |
| F075 | data/webs/wetland/white-river-peatland-soils.json | **pending** |  |  |
| F076 | about 95 webs, meta.licenseNote | **pending** |  |  |
| F077 | data/webs/estuary/pearl-river-estuary.json | **pending** |  |  |
| F082 | danjiangkou-reservoir,lake-qiandaohu | **pending** |  |  |
| F083 | sao-paulo-tide-pool-pgubp3 | **pending** |  |  |
| F084 | santa-barbara-kelp-forest | **pending** |  |  |
| F085 | chatham-rise,east-bass-strait,hauraki-gulf,kerguelen-plateau,north-west-shelf,ta | **pending** |  |  |
| F086 | lake-qiandaohu,rheidol-stream-web,river-cam-fish-web | **pending** |  |  |
| F088 | lerderderg-intermittent-stream,potreirinho-creek,mulgrave-river,lake-qiandaohu,b | **pending** |  |  |
| F089 | huizache-caimanero,sao-paulo-tide-pool-cgp3,sao-paulo-tide-pool-pgubp3 | **pending** |  |  |
| F090 | high-himalaya-aeolian,midtdalsbreen-pioneer,nepenthes-albomarginata-web,chatham- | **pending** |  |  |
| F091 | gulf-of-california-islands,gazi-bay,mont-saint-michel-bay | **pending** |  |  |
| F093 | herschel-island-tundra,yamal-tundra-web,nenets-tundra | **pending** |  |  |
| F094 | 142 research files in blocked/, implemented/, researched/ | **pending** |  |  |
| F097 | chaco-serrano-fragmentation | **pending** |  |  |
| F098 | 15 webs | **pending** |  |  |
| F099 | tasmanian-waters | **pending** |  |  |
| F100 | about 109 webs | **pending** |  |  |
| F101 | several webs | **pending** |  |  |
| F103 | tasmanian-waters, northern-benguela, northern-south-china-sea-1970, nenets-tundr | **pending** |  |  |
| F106 | webs: rocas-atoll-reef | **pending** |  |  |
| F107 | webs: sumatra-rainforest-energy-web | **pending** |  |  |
| F113 | northern-benguela | **pending** |  |  |
| F114 | tasmanian-waters | **pending** |  |  |
| F115 | serengeti | **pending** |  |  |
| F119 | ECOSYSTEMS.md L231 | **pending** |  |  |
| F120 | ECOSYSTEMS.md L313 | **pending** |  |  |
| F121 | bandon-bay | **pending** |  |  |
| F122 | svalbard-metaweb | **pending** |  |  |
| F124 | qassinnguit-glacier-foreland | **pending** |  |  |
| F125 | freeling-springs | **pending** |  |  |
| F127 | chaco-serrano-fragmentation | **pending** |  |  |
| F128 | golfo-dulce | **pending** |  |  |
| F130 | ledger L998,L1066,L1072 | **pending** |  |  |
| F131 | atlantic-rainforest-streams | **pending** |  |  |
| F132 | pearl-river-estuary | **pending** |  |  |
| F133 | hwange-plankton-metaweb | **pending** |  |  |
| F137 | french-frigate-shoals | **pending** |  |  |
| F138 | eastern-bering-sea,western-bering-sea | **pending** |  |  |
| F139 | scotch-broom-silwood | **pending** |  |  |
| F140 | culbin-sands-lagoon | **pending** |  |  |
| F143 | high-himalaya-aeolian,gom-seep-macrobenthos,gulf-of-california-islands | **pending** |  |  |
| F145 | jiron-dog-carrion | **pending** |  |  |
| F146 | santa-barbara-kelp-forest,bandon-bay,mont-saint-michel-bay,rio-de-la-plata,tapon | **pending** |  |  |
| F147 | packages/cascade/src/cascade.ts:154 | **pending** |  |  |

