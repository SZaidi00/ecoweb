# Findings

Nothing has been fixed. Ranked by severity. Generated from `findings.jsonl`.

## Critical (2)

### F032. The web was not built from the source: links are missing or absent from it, a whole fish community is left out, and the text misdescribes the source

- **Where:** weddell-sea
- **Evidence:** Compared with the full Jacob et al. (2011) web in GATEWAy (490 taxa, 16,041 links; weddell_check.py). (1) 4 of 45 links do not exist in the source: Adelie penguin, emperor penguin and crabeater seal -> leopard seal, and emperor penguin -> killer whale (the source's leopard seal eats fish, squid, krill and fur seal). (2) At least 27 links between the drawn groups are missing, e.g. squid -> crabeater seal, leopard seal, killer whale, Adelie penguin and seabirds; lanternfish -> 8 predators; copepods -> minke whale, squid and seabirds. (3) 40 bottom and shelf fish species (toothfish, icefish, Trematomus...), eaten in full by emperor penguins, Weddell and leopard seals, are missing and the note does not say so. (4) Descriptions say the source 'does not resolve primary producers', resolves copepods 'only as part of the mesozooplankton', 'does not separate' squid diets and lumps seabirds. It lists 64 producers, 5 copepods, 8 squids and 13 flying seabirds, each with its own links.
- **Proposed fix:** Rebuild from the open GATEWAy copy with a stated pooling, or withdraw the page until then.

### F033. The species names in the source file do not belong to its links, so almost every link in this web is attached to the wrong animal

- **Where:** little-rock-lake
- **Evidence:** Netzschleuder foodweb_little_rock, nodes.csv and edges.csv (183 nodes, 2,494 links; little_rock.py). The names are listed in a different order from the link table: (a) node 0 'Fine organic matter' is 'eaten' only by nodes 1-63, i.e. by the algae; (b) the node named Spongilla lacustris (63) is eaten by 44 taxa and eats only node 0, as detritus would be; (c) nodes named young largemouth bass, adult and young yellow perch (179-181) eat only node 63 and are eaten by exactly two taxa, one of which (154, named as a rotifer) eats nothing else: that is the pattern of the three sponges and the sponge-eating spongillafly; (d) minnows and fish eggs have the same eaters as pelagic copepods. The web's own note reports the symptoms (fish 'entered transposed', algae eating detritus) and 'fixed' them by reversing 114 records and dropping others. Result: links such as rotifers eating midges, mayflies and caddisflies, and adult bass eating freshwater sponges, green algae and cyanobacteria.
- **Proposed fix:** Withdraw the page or rebuild it from a copy where names and links agree (the original table of Martinez 1991, Ecological Monographs 61). Do not reuse the Netzschleuder/KONECT names with these links.

## High (23)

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

### F024. Diet numbers do not match the paper the web cites

- **Where:** celtic-sea-shelf
- **Evidence:** Hernvann et al. 2020 Data Sheet 1, Table B2 (1985 diet matrix) and Table B4: rebuilt with the web's own node grouping, 73 of 230 weights differ by more than 0.004 and 12 links in the paper are not drawn, 3 drawn links are not in it. Single-group examples (no pooling involved): toothed whales & seals <- cephalopods 0.285 in the web, 0.563 in Table B2 (0.124+0.439); <- pouts & sandeels 0.222 vs 0.080; baleen whales <- benthivorous demersal fish 0.108 vs 0.169, <- pouts & sandeels 0.031 vs none; mackerel <- cephalopods 0.001 vs 0.006; blue whiting <- cephalopods 0.004 vs 0.015. Pooled: cephalopods <- benthic filter/deposit feeders 0.025 vs 0.159. Biomass differs too: cephalopods 0.175 in the web, 0.32 in Table B4. The web was filled from EcoBase model 754, an evidently different version, but the note says it corresponds to the paper's Supplementary Appendix SB.
- **Proposed fix:** Rebuild the web from Table B2/B4 of the paper (or state plainly that EcoBase holds a different version, and why it is preferred).

### F028. Wrong animal: a hydroid is described as a flatworm, and an amphipod is counted as zooplankton

- **Where:** lough-hyne
- **Evidence:** Source (GATEWAy 'Lough Hyne'): Turbularia indivisa has the common label 'Oaten pipes hydroid', sessile, eats copepods. The web puts it in 'Polychaete worms' and calls it 'the source's only benthic flatworm'. Colomastix pusilla has the label 'Amphipoda'; the web's 23-member Zooplankton node only reproduces if it is in there (17 copepods exist, the text says 18). It is the only member that eats sponges, so the link sessile-filter-feeders->zooplankton exists only because of the mistake. With it in Amphipods the web has 182 links, not 183.
- **Proposed fix:** Move Turbularia to Anemones, corals & hydroids and Colomastix to Amphipods; remove the false link; recompute trophic levels and counts.

### F030. Lake placed in the wrong US state, overruling a correct source

- **Where:** tuesday-lake
- **Evidence:** Web location 'Tuesday Lake, Wisconsin, USA'; the note says cheddar's 'Tuesday Lake, Michigan' is wrong and that the literature places it in Vilas County, Wisconsin. The web's own cited paper, Cohen, Jonsson & Carpenter (2003), abstract: 'a small lake: Tuesday Lake, Michigan, United States' (PMC149910).
- **Proposed fix:** Set the location to Michigan, USA and delete the sentence that calls the source wrong. Recheck the pin (46.23, -89.53; the dataset gives 46.2167, -89.5333).

### F034. Built from the authors' draft diets although the finished diet table is open to download

- **Where:** azores-open-ocean-ewe
- **Evidence:** licenseNote: 'The finished table is a separate supplement that could not be opened'. It opens: Supplementary Table 1 (Table 1.docx, sha256 9519966b...e8fe1fc, listed by the journal's own supplement service for article 217514); the table is two pictures whose text can be read by script (scripts/azores.py). It has 406 entries, every column adds to 0.996-1.002, and it returns all 45 printed trophic levels within 0.02. Pooled the way the web pools, it gives 170 links against the web's 163: 12 links are missing (e.g. small open-water fish -> shore fish 0.057, tunas -> silver scabbardfish & others 0.100), 5 drawn links are not in it (shore fish and small open-water fish -> alfonsinos, small open-water fish -> blackspot seabream, seabirds and dolphins -> toothed whales) and 25 weights differ by more than 0.02 (e.g. slope fish -> silver scabbardfish & others 0.353 in the web, 0.147 in the table).
- **Proposed fix:** Rebuild the web from Supplementary Table 1 and rewrite the note.

### F036. Five numbers put in the wrong column: 2 links missing, 2 links invented, 1 weight wrong

- **Where:** chantuto-panzacola
- **Evidence:** Table 4 (Hydrobiologia 827:234-236, thesis PDF pages 34-36), read by position: all 32 diet columns add to 0.995-1.000. The web: (1) leaves out crocodilians eating water birds, 0.045; (2) draws snappers eating Macrobrachium 0.033, which the table gives only to the gar A. tropicus (column 19; web has it there too, so it is counted twice); (3) draws gobies & mojarras eating Litopenaeus 0.015 and gives benthic-feeding fishes only 0.089 of it, because 0.031 printed for flatfishes (column 14) was put under gerreids (13) - correct value 0.105; (4) leaves out crabs eaten by benthic-feeding fishes, 0.0075 (0.015 Callinectes under flatfishes). The licenseNote blames 'the source's own rounding' for the odd column sums (0.955, 1.030, 0.952, 1.032); the source's columns sum to 1. This is also the answer to the 'UNRESOLVED' KNOWN_EXCEPTIONS entry for snappers in scripts/pipeline/validate.py:107. (chiapas.py)
- **Proposed fix:** Fix the five cells, correct the note and delete the validator exception.

### F041. Adult striped weakfish is drawn eating plankton; the source says shrimps (17%)

- **Where:** rio-de-la-plata
- **Evidence:** Damiano & Lercari 2022 Table 2A (page pictures, journal pp. 415-416; values typed by hand and checked against the printed sums and trophic levels). Cynoscion guatucupa adult column: 0.17133 is on the Shrimps row and 0.00902 on the Pelagic fishes and Other benthic invertebrates rows; the zooplankton and phytoplankton rows are blank. Web: zooplankton 0.171, phytoplankton 0.009, no shrimps. With shrimps the diet returns the printed trophic level (2.8). The note presents the web's own slip as a 'SOURCE CAVEAT' about an odd diet for a predator. Other slips in the same table: flatfishes->Brazilian codling 0.005 does not exist (0.00500 is on the Heleobia row and is also counted there); coastal sharks & rays->hake group 0.022, source 0.00999; mussels->demersal bottom fishes 0.0046 missing (Mytilidae 0.05716 of the hard-bottom fish diet; note says 0.00014); zooplankton->juvenile weakfish 0.090, source 0.100.
- **Proposed fix:** Correct the six cells, the weakfish description and the note.

### F044. Links do not match the web's own text; some diet shares are missing or on the wrong fish

- **Where:** northern-oman-sea
- **Evidence:** Data: small-demersals' drawn diet adds to 0.820, mesopelagics' to 0.825, cephalopods' to 0.945, although the licenseNote says every column of Table 3 sums to 1.00 and lists only five groups below 1 (none of these three). Text of small-pelagics: 'Eaten by bentho-pelagics (23%), sharks (10%), cephalopods (21%) and mesopelagics (11%)'; in the data those four shares (0.23, 0.10, 0.213, 0.11) are on medium-pelagics, and small-pelagics feeds only bentho-pelagics 0.04 and medium-demersals 0.003. Text of mesopelagics: 'medium and small pelagics (17.5% and 11%)'; the 0.175 link is absent. So either two prey rows are mixed up or the text is wrong, and 0.18 + 0.175 + 0.055 of diet has vanished without a word. Source Table 3 (jifro.ir/article-1-4312-en.pdf) is blocked here, so which side is right is not yet confirmed. Printed trophic levels (rays 4.10, small demersals 2.90, medium demersals 2.86) are replaced by recalculated ones far above them (5.41, 4.50, 5.59).
- **Proposed fix:** Re-read Table 3 of Tajzadeh-Namin et al. 2020, rebuild all 13 columns, then recalculate trophic levels.

### F052. One species page joins two different fish

- **Where:** species page: pinfish
- **Evidence:** data/species/entries/pinfish.json joins st-marks and chassahowitzka 'Pinfish' (Lagodon rhomboides) with terminos-seagrass-mangrove 'sparidae', which its own text names as Archosargus rhomboidalis (the western Atlantic seabream). Different genus and species; the page shows them as one animal in 3 webs. Cause: the Terminos node's display name is 'Pinfish'.
- **Proposed fix:** Rename the Terminos node (e.g. 'Sea bream (Archosargus rhomboidalis)') and rebuild the index.

### F064. Biomass is shown in the wrong unit for 16 webs (285 nodes)

- **Where:** app: Species panel, Scientific details (apps/web/src/components/SpeciesPanel.tsx)
- **Evidence:** The panel prints the fixed label 'Biomass (t/km² wet weight)' for every web. 16 webs store another unit, as their own text says: grams of carbon per m² (aiguillon-cove, brouage-mudflat, seine-southern-channel, chatham-rise, hauraki-gulf, taputeranga-reef, white-river-peatland-soils), mg C/m² (chesapeake-bay), kg C/km² (gironde-estuary), kg C/ha (ex-arable-heathland-succession, shortgrass-prairie), kg/km² (french-frigate-shoals), mg/m² (broadstone-stream), t/km² dry (yellow-river-estuary), g ash-free dry/m² (culbin-sands-lagoon) and thousand tonnes (icelandic-waters-ecopath). Example: herring in icelandic-waters-ecopath is stored as 322.215 (thousand tonnes) and shown as 322.215 t/km²; lobsters in french-frigate-shoals are 2,311 kg/km² (= 2.3 t/km²) and shown as 2311 t/km²; menhaden in chesapeake-bay are 31.525 mg C/m² and shown as 31.525 t/km². Respiration, import and export are shown with no unit.
- **Proposed fix:** Add a unit field to the web file (or drop the unit from the label) and show that.

### F066. On a phone the food web cannot be seen or used

- **Where:** app: web page on a phone (apps/web/src/pages/WebPage.tsx)
- **Evidence:** At iPhone 13 size (390 px wide) the side panel keeps its fixed 340 px width, so the food-web canvas is 50 px wide. The hint and buttons cover the panel text. Measured on #/web/serengeti; the layout is the same for all 250 webs. Repeat: e2e_cases.cjs, case phone.
- **Proposed fix:** Stack the panel under the canvas on narrow screens.

### F067. The result of removing a species in one web is shown on another web

- **Where:** app: web page, browser Back during a removal (WebPage.tsx)
- **Evidence:** Open moreton-bay, then serengeti, remove Giraffe, press Back. The page shows Moreton Bay's web with the panel 'giraffe removed ... likely increases: trees-shrubs'. Moreton Bay has no giraffe. The removal state is not reset when the web in the address changes. Repeat: e2e_cases.cjs, case stale.
- **Proposed fix:** Reset the cascade state when webId changes.

### F070. Many map pins open the wrong web, and 25 cannot be opened with the mouse at all

- **Where:** app: world map (apps/web/src/components/MapLanding.tsx)
- **Evidence:** At 1440 px wide, clicking the centre of 131 of 250 pins hits a different pin on top (e.g. clicking 'North Sea in 1981' opens ythan-estuary; 'Gironde Estuary' opens western-channel-ecopath; both clicked in a real browser). For 25 pins no clickable spot was found on a 25x25 grid, including Celtic Sea Shelf, Broadstone Stream, Mill Stream and Apalachicola Bay. At phone width it is 154 and 58. Each pin has an invisible 15-unit click circle twice as wide as the pin, the spreading of close pins only works for webs in the same 0.1 degree cell and moves them about 5 units, and pins grow with the zoom (13.9 px at zoom 1, 69.6 px at maximum), so zooming in never separates them. Grid view and keyboard still reach every web. Repeat: e2e_pages.cjs, case pins; e2e_pinclick.cjs.
- **Proposed fix:** Keep pins the same screen size when zooming, shrink the click circle, and spread or group close pins.

### F104. Laramie wetland: caddisfly diet mixes two lake types and mayfly food points to the wrong node

- **Where:** webs: laramie-basin-saline-wetlands
- **Evidence:** data/webs/wetland/laramie-basin-saline-wetlands.json. Source: Lovvorn (2023) Ecosystems, electronic supplement 1, Appendix Table A1 (Trichoptera, Ephemeroptera, Coleoptera entries). (1) zooplankton -> caddisfly-larvae is 0.17. The oligosaline column gives Cladocera 7%; the extra 10% is Copepoda in the MESOSALINE column, a wetland type the web says it does not use. The oligosaline column adds to 100 with 7 (25+6+10+7+21+20+11); the web's column adds to 1.04, or 1.10 with the 6% self-feeding it leaves out, while licenseNote says such columns sit at 0.94-0.96. (2) detritus -> mayfly-nymphs is 0.60. The source reads '60 detritus (assumed to be amorphous detritus = bacteria and their exopolymer secretions)', the same material the web sends through the bacteria node for amphipods (0.865), chironomids (0.425) and caddisflies (0.21), and licenseNote says it is routed there 'exactly as the model routes it'. So the mayfly link belongs to bacteria; the mayfly level (2.0) and those of caddisflies, water boatmen and diving beetles are therefore also off.
- **Proposed fix:** Set zooplankton -> caddisfly-larvae to 0.07, change detritus -> mayfly-nymphs to bacteria -> mayfly-nymphs, recompute levels, correct the 0.94-0.96 sentence.

### F105. Magellanic steppe: two fox links are not in the source table

- **Where:** webs: magellanic-rabbit-steppe
- **Evidence:** data/webs/grassland/magellanic-rabbit-steppe.json has shrubs -> foxes and small-native-carnivores -> foxes. Source: Mann-Vollrath et al. (2024) Supplementary Table 1S. Lycalopex culpaeus (20) prey: 1,10,18,28,30,31,46,47,165-169,262. Lycalopex griseus (22) prey: 1,5,10,14,18,28,30,31,38,46,47,165-169,173,179,181. No plant id and none of the small-carnivore ids (16 Geoffroy's cat, 17 pampas cat, 23 Patagonian weasel, 381 river otter) is in either list; 262 is the skunk Conepatus chinga, already drawn as armadillos-skunks -> foxes. Rebuild of the whole table: 70 other non-plant links all match, none missing. The foxes description also says they take 'even fruit', which the table does not record. licenseNote says every link is kept 'exactly as documented' (99 links; 97 are supported).
- **Proposed fix:** Remove the two links, change 99 to 97, and drop 'even fruit' (or cite a source for it).

### F110. Small demersal fish are drawn eating the wrong animal, and one carangid link is missing

- **Where:** golfo-dulce
- **Evidence:** CONFIRMED on the printed Table 3 (p. 224, page image of the journal PDF, opened 2026-12-31): column 12 (demersals < 20 cm) has nothing in the serranids row and 0.04 in the portunid crabs row; column 3 (carangids) has 0.02 for benthos < 1 cm. Both columns then add to 1.00. So the note's statement that they are 1.06 and 0.98 'exactly as printed' is wrong too. Wolff et al. 1996 Table 3, checked against the authors' model in EcoBase (model 53). Small demersals: web has serranids-scorpaenids 0.10 and no crabs; EcoBase has no serranids and portunid crabs 0.04. Carangids: EcoBase has benthos <1 cm 0.02, which the web lacks. These are exactly the two columns that the note says do not add up as read from the page scan (1.06 and 0.98); with the EcoBase cells both add to 1.00. Trophic levels move with it: small demersals 4.30 in the web, 3.95 in EcoBase; serranids 4.78 against 4.66; nine other levels differ by 0.04 to 0.14. All other cells match, except snappers-grunts eating small demersals (web 0.10, EcoBase 0.011), where the web's column adds to 1.00 and EcoBase looks like the slip. Repeat: eco.py golfo-dulce 53 12=small-demersals 16=epibenthos -b -q.
- **Proposed fix:** Change serranids 0.10 to portunid crabs 0.04 for small demersals, add benthos-small 0.02 to carangids, recompute the levels, and rewrite the two descriptions and the note.

### F111. Cod: saithe share looks filed under benthic piscivores

- **Where:** barents-sea
- **Evidence:** Blanchard et al. 2002 Table 4, checked against the authors' 1995 model in EcoBase (model 64): 140 of the web's 147 links agree to 0.001 and 6 more within rounding of the printed table. The exception is cod. EcoBase: juvenile cod eats juvenile saithe 0.048, so pooled cod eats saithe 0.024 and benthic piscivores 0.013. Web: saithe-to-cod link missing, benthic piscivores 0.037 = 0.013 + 0.024. The authors' 1990 model (EcoBase 63) has the same saithe share in juvenile cod. Repeat: eco.py barents-sea 64 with the mapping in batch file.
- **Proposed fix:** Re-read the juvenile cod column of Table 4 (pp. 23-25, CEFAS report 117). If it agrees with EcoBase, add saithe-to-cod 0.024 and lower benthic-piscivores-to-cod to 0.013.

### F123. 7 of the 32 links are wrong: 5 missing, 2 invented, including the beetle and spider eating each other

- **Where:** qassinnguit-glacier-foreland
- **Evidence:** Source: Figure 6 of the paper (PDF page 11, 300 dpi image; red = eaten by Nebria, brown = Mitopus, purple = Collinsia). My reading gives 14, 22 and 37 prey, exactly the totals the text prints for the three predators. MISSING: collinsia-holmgreni > nebria-rufescens (thick red line), nebria-rufescens > collinsia-holmgreni (thick purple line), trombidiform-mites > nebria-rufescens (thin red line to the unidentified Eupodoidea; Table A6 path 25 confirms it, 7% of larvae), acleris-arcticana > mitopus-morio and pemphigus-sp > mitopus-morio (brown lines). NOT IN THE SOURCE: acleris-arcticana > nebria-rufescens (the moth has one line and it is brown) and sarcoptiform-mites > collinsia-holmgreni (no purple line reaches those three mites). Text that is wrong as a result: 'the web's only moth and an exclusive resource of Nebria rufescens', mites 'in harvestman and spider guts only', the three money spiders 'also appeared in ground-beetle guts' (only Oreoneta did) and 'B. eumenis additionally in harvestman guts' (it has only a purple line). Script: scripts/qassinnguit.py.
- **Proposed fix:** Add the 5 links, remove the 2, rewrite the four descriptions, recalculate the levels, and re-run the cascade text.

### F126. One observed feeding link is missing and one link is not in the source

- **Where:** osa-wet-toad-carrion
- **Evidence:** Cornaby 1974, Fig. 1 lower panel, p. 54 (paper opened on Zenodo 10740541): a solid arrow runs from Scarabaeids to Formicids, i.e. ants eating scarab beetles, and the caption says a solid line is one feeding observation. The web has no scarab-to-ant link and does not say so. The web draws toad-carrion -> dipteran-eggs; the figure has no arrow from the toad to 'eggs' (eggs do not feed), only eggs -> Staphylinids. The other 15 links match.
- **Proposed fix:** Add scarab -> ant links (Deltochilum and other scarabs to the ant nodes, stating the source gives groups only) and remove toad-carrion -> dipteran-eggs, or show eggs as a stage without a feeding link and say so.

### F141. Thirteen links and three groups are not in the figure the note cites

- **Where:** del-mar-kelp-bed-web
- **Evidence:** The note says the food web 'is Figure 9 on page 683', keeps 'the 21 source nodes' and says plankton and detritus are pooled 'as the source does'. Figure 9 (read at 600 dpi) has 18 boxes: no phytoplankton, no zooplankton, no detritus. Its arrows give 28 links, all in the web. The other 13 are only in the database copy: phytoplankton and detritus -> zooplankton; detritus -> both urchins; phytoplankton and detritus -> puffball sponge; detritus and zooplankton -> piddock; phytoplankton and zooplankton -> sea squirt; detritus -> hermit crab; zooplankton and purple urchin -> Tealia anemone. The last one looks like a misreading: the two lines that leave the bottom of the Tealia box line up with the arrows from Astrometis and Dermasterias to the purple urchin, passing behind it (slopes 0.88/0.84 and 0.65/0.66). The paper's text on Tealia (p. 681) says nothing about it eating urchins. The web's text says the anemone 'catches ... also purple urchins' and that the urchin is 'eaten by 5 hunters'.
- **Proposed fix:** Remove purple-sea-urchin -> tealia-anemone unless another source supports it, and fix both descriptions and the levels above it. For the other 12 links and 3 nodes, say plainly that they come from the database, not the figure, and set the badge to composite if they cannot be found in the paper.

## Medium (41)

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

### F021. Field E9 observations are presented as field E2

- **Where:** east-scotia-ridge-vents
- **Evidence:** The web is scoped to vent field E2. Marsh et al. 2012 surveyed only E9 (E2 is named once, in the Fig. 1 map caption; E9 48 times). Yet lepetodrilus-limpet says 'at E2 it occurs at extraordinary densities on the barnacle beds' (Marsh Fig. 6A, E9: 20,172-56,904 per m2); the yeti crab (>700), snail (>1,500) and anemone (>30 per m2) densities are also E9 values given without saying so; the seastar-crab and sea spider-anemone sightings were at E9 too.
- **Proposed fix:** Say in the note and in the four descriptions that these counts and sightings are from the E9 field, 440 km away.

### F023. Descriptions say 'Diet by weight', but the source used frequency of occurrence

- **Where:** falkland-shelf-squid-ewe
- **Evidence:** 22 descriptions say 'Diet by weight, from Table S2'. Buring et al. 2024, Methods: 'The diet of each functional group was taken from the literature: Frequency of occurrence values were averaged from different studies'.
- **Proposed fix:** Replace 'Diet by weight' with 'Diet shares (from how often each food was found)', and say so in the note.

### F029. Descriptions contain claims the source does not support

- **Where:** lough-hyne
- **Evidence:** Otter 'takes crabs, bottom fish': in the source it eats sea trout, 15-spined stickleback, salmon, Nephrops, lobster, purple urchin and eel. Gobies: 'eleven gobies' but 9 are listed and pooled (9+3 blennies=12). 'bass' and 'oystercatchers' are named as predators but are not in the source web. 'Occasional mass strandings of squid-hunting whales', 'invasive wireweed Sargassum-mimic' and 'Falkenstein's Lesueurigobius' have no source given.
- **Proposed fix:** Rewrite these descriptions from the source list only.

### F038. Badge says empirical, but many diets come from other studies

- **Where:** carretas-pereyra
- **Evidence:** provenance: empirical. The source's own Supplementary Table 1 (thesis p. 75) credits diets to literature for water birds (Arreguin-Sanchez 2007), crocodylians, D. latifrons, all shrimps, crabs, insects, bivalves, infauna, worms, zooplankton (Zetina-Rejon 2003, from a lagoon in the Gulf of California) and others. docs/data-format.md: 'If any link or diet came from other studies or from literature ... the web is composite'. Its sister web chantuto-panzacola, by the same authors with the same method, is composite.
- **Proposed fix:** Change provenance to composite and add a Badge line to the note.

### F040. Badge says empirical, but data were completed from other mangrove systems

- **Where:** caete-mangrove-estuary
- **Evidence:** provenance: empirical, justified in the note as 'house convention for single-study Ecopath models'. docs/data-format.md now says the opposite: any diet from literature makes a web composite, 'even when one paper published it'. Wolff (2006) p. 73: 'Additional information was taken from the literature on other mangrove systems'. The web also uses diets altered by an automatic balancing routine.
- **Proposed fix:** Change provenance to composite.

### F042. Several diet percentages in the descriptions are wrong

- **Where:** rio-de-la-plata
- **Evidence:** Recomputed from Tables 1A and 2A with the web's own weighting (rio_plata.py), and different from the web's own links too: zooplankton 'phytoplankton ~39%' -> 58%; coastal sharks & rays 'other benthic invertebrates and polychaetes ~37%, shrimps ~17%' -> 18% and 8.4% (largest food is detritus, 42%, not mentioned); demersal bottom fishes 'benthos ~40%, shrimps ~19%, detritus ~13%' -> 31%, 9.6%, 29%; polychaetes & benthos 'detritus ~53%, phytoplankton ~41%' -> 62%, 30%; bivalves 'phytoplankton ~81%, detritus ~18%' -> 76%, 22%. Adult croakers do not eat Corbicula ('chiefly Corbicula and other estuarine bivalves') and Large Gastropoda do not eat the Asian clam (description of asian-clam): both cells are blank.
- **Proposed fix:** Recompute the percentages from the links and drop the two false statements.

### F043. Seven seabream species sit in the wrong-sounding node

- **Where:** madeira-oceanic-ewe
- **Evidence:** Source group 25 'Medium benthopelagic fish' in Table S1 is only seabreams: Dentex dentex, D. gibbosus, Pagellus acarne, P. bogaraveo, P. erythrinus, Pagrus pagrus, Spondyliosoma cantharus. The web pools it into 'Rays, groupers, congers & scorpionfish' (bottom-fish), whose name and description never mention seabreams, while another node is called 'Seabreams, parrotfish & damselfish'. A reader looking for e.g. what eats red porgy is sent to the wrong node. The arithmetic of the pool is correct (136/136 links).
- **Proposed fix:** Add seabreams to the name/description of bottom-fish, or rename the reef node (its breams are Diplodus and Oblada).

### F046. Descriptions make false claims about who eats whom

- **Where:** golfo-dulce,rasca-forest-soil,french-frigate-shoals,banc-darguin,qassinnguit-glacier-foreland,gazi-bay
- **Evidence:** golfo-dulce morays-eels: 'Nothing preys on them in this model', but the web draws rays-sharks 0.03 and dolphins 0.01 eating them. rasca-forest-soil carnivores: 'Nothing eats them', but 5 groups do (omnivores 0.074, microbidetritivores 0.009, detritivores 0.004, humidetritivores 0.004, fungivores 0.003). french-frigate-shoals zooplankton: 'eaten by eleven of the thirteen consumer groups', drawn eaters: 7. banc-darguin shelf-zooplankton: 'most-eaten prey of the whole web' with 13 eaters, but shelf-benthos has 17 and banc-benthos 15. qassinnguit nebria-rufescens: 'single most-eaten prey of the web' with 1 drawn eater, chironomid-midges have 3. gazi-bay benthic-invertebrates: 'the web's most-eaten prey, taken by twelve predators', but siganus-sutor has 13.
- **Proposed fix:** Correct each sentence to the drawn links.

### F049. The cited paper's title is not its real title

- **Where:** chantuto-panzacola
- **Evidence:** meta.citations[0] and the About page: 'Trophic model of the coastal lagoon system Chantuto-Panzacola, Southern Mexican Pacific'. Crossref record of the same DOI 10.1007/s10750-018-3770-1: 'Young does not mean unstable: a trophic model for an estuarine lagoon system in the Southern Mexican Pacific'.
- **Proposed fix:** Use the real title in the web and on the About page.

### F053. Shared pages mix animals that are not equivalent

- **Where:** species pages: shrimps, amoebae, krill, large pelagics, central mudminnow, plant roots, plant & root beetles
- **Evidence:** synonyms.json links are chained, so one overlap drags in whole pages. Shrimps (24 webs): brown shrimp Crangon crangon (culbin, mondego) on a page with tropical penaeids (golfo-dulce, gulf-of-nicoya) because Gironde's 'Shrimps' contains Crangon. Amoebae (x3): includes shortgrass-prairie Flagellates, a different group in the same web, via Hainich 'Soil protists'. Krill (x10): Antarctic krill Euphausia superba (potter-cove, south-georgia, weddell-sea, 'species') with Thysanoessa (hudson-bay) and Euphausia pacifica (northern-california-current). Large pelagics (x3): Gironde's node is bottom-feeding seabreams (Diplodus, Spondyliosoma) beside tunas. Central mudminnow: Little Rock's shiner-and-mudminnow pool. Plant roots: Rasca root exudates (sugars). Plant & root beetles: Rasca pool with nematodes and moth larvae.
- **Proposed fix:** Show overlaps as 'related pages' instead of merging; keep single species apart from group pages.

### F054. The same species or group is split over several pages because names differ by a plural, '&', or a Latin name in brackets

- **Where:** species pages: missed joins
- **Evidence:** Same species on two pages (missed_joins.py): European rabbit / European rabbits; Common carp / Common carp (Cyprinus carpio); Grey wolf / Wolf (Canis lupus); Knotted wrack / Knotted wrack (Ascophyllum nodosum); Bladder wrack / Bladderwrack (Fucus vesiculosus); Peppery furrow shell (2); Mediterranean mussel (2); Flat periwinkle / Littorina obtusata; Hoplias malabaricus / Tararira; Prochilodus lineatus / Sabalo; Schizodon borellii / Boga; Pterodoras granulosus / Armado chancho; Pseudoplatystoma reticulatum / Surubi; Arapaima (2); Starry ray / Thorny ray (Raja radiata); African threadfin / Giant African threadfin; Lesser sandeel / Sandeels (Western Channel); European sardine, anchovy, hake (each + a bracket version); Greenland halibut / Greenland halibut (>40 & <=40 cm); Grey seal / Grey seals; Harp seal / Harp seals. Same group: Flatfish x9 / Flatfishes x10; Shrimp x7 / Shrimps x24; Squid x14 / Squids x5; Mullet x4 / Mullets x12; Crabs and lobsters x2 / Crabs & lobsters x3; Sea catfish x3 / Sea catfishes x5; Copepods / Copepods (Copepoda); Micro-zooplankton / Microzooplankton; Jellyfish / Jellyfishes; 199 such name families in all (some, like the three killer whale types, are rightly apart).
- **Proposed fix:** Normalise plurals, '&'/'and', hyphens and bracketed Latin names when building the index, then review the 199 families.

### F057. The databases most webs come from are not credited on the About page

- **Where:** apps/web/src/pages/AboutPage.tsx (Datasets & references)
- **Evidence:** The 'datasets we draw from' list has 5 entries: Web of Life, GloBI, foodwebviz, iNaturalist, Wikipedia. The webs' own citations name the Mangal database (used by about 55 webs), GATEWAy, EcoBase, GlobalWeb and Netzschleuder; none is on the page. Count per database by script about.py/this audit's status notes.
- **Proposed fix:** Add Mangal, GATEWAy, EcoBase, GlobalWeb and Netzschleuder with links.

### F059. The table of current webs is out of date and wrong

- **Where:** ECOSYSTEMS.md section 1 'Current content'
- **Evidence:** It lists 6 webs; the repository has 250. Serengeti and Tapajos River are shown as 'Empirical', their files say composite. Chesapeake Bay is credited to a 'NOAA CBFEM Ecopath model'; the web's source is Baird & Ulanowicz 1989.
- **Proposed fix:** Remove the table or generate it from data/webs.

### F062. The backlog list no longer matches what is built

- **Where:** REGION-CANDIDATES.md
- **Evidence:** 'Biome balance (current web counts)' adds to 90 webs (marine 34, estuary 24, wetland 8, forest 7, grassland 5, desert 4, tundra 4, freshwater 4); real counts are 250 (marine 100, freshwater 53, estuary 49, forest 15, wetland 11, tundra 9, grassland 8, desert 5), so its 'freshwater: highest priority' advice is wrong. A1 shows yellow-river-estuary, nepenthes-ampullaria, white-river, schiermonnikoog, hulshorsterzand and mondego-benthic as not built; all six are built. Part B still lists 16 built webs as waiting (e.g. bridge-brook-lake, skipwith-pond, lake-victoria, gredos-alpine-lakes). A2 lists karnataka-arabian-sea and beaufort-sea as blocked; both are built. The introduction says 'Part C: sweep new sub-regions' and 'every row in Part C: UNRESEARCHED', but Part C is now the already-swept list and new regions are Part D. 19 links to researched/<name>.md point to files that were moved (e.g. researched/italy.md, researched/angola.md).
- **Proposed fix:** Regenerate counts and statuses from the ledger; fix the part letters and paths.

### F068. After opening a species link, clearing the species can leave the web cut off

- **Where:** app: web page opened on a species (GraphView.ts, fitView and viewBeforeFocus)
- **Evidence:** Every link on a species page opens a web with ?focus=. The view saves its camera before the first fit (scale 1, position 0,0) and returns to that when the species is cleared. At 1100x700 the fit scale is 0.647 but the view returns to scale 1 at 0,0, so the lower lanes and the right side are off screen. Also seen at 1440x900 (fit 0.949); not at 1920x1080 in one run. Repeat: e2e_cases.cjs, case deep.
- **Proposed fix:** Fit the view before the first applyState call.

### F078. More webs marked empirical although their diets come from several studies

- **Where:** scotch-broom-silwood,rio-de-la-plata,port-phillip-bay,upper-peirce-reservoir
- **Evidence:** docs/data-format.md: 'If any link or diet came from other studies or from literature, as in most Ecopath models, the web is composite, even when one paper published it.' scotch-broom-silwood: its own licenseNote says the data were 'collated by Waloff (1968) from 31 published papers and six unpublished theses'. rio-de-la-plata: the paper (Latin American Journal of Aquatic Research 50(3), Methods, Mass-balance model) says 'Detailed information on the input data sources of the mass balanced model can be found in (Lercari et al. 2014, Vogler et al. 2015)', so the diets come from earlier work. port-phillip-bay: the source (Fisheries Centre workshop report, pp. 84-86, Table 1) lists a different set of published reports for nearly every group (Beattie 1996, Poore 1992, Wilson 1993, Parry 1995, Officer & Parry 1996, Briggs 1987 ...). upper-peirce-reservoir: its own licenseNote says invertebrate prey pools were chosen 'by literature'. The older findings on lake-qiandaohu, baltic-sea, carretas-pereyra and caete-mangrove-estuary are the same problem.
- **Proposed fix:** Change the four badges to composite and adjust the badge sentence in each licenseNote.

### F079. Empirical badge justified by a rule that contradicts the docs

- **Where:** danjiangkou-reservoir,rocas-atoll-reef,tasmanian-seamounts,tasmanian-waters,chatham-rise,east-bass-strait,danajon-reef
- **Evidence:** licenseNotes give 'single published Ecopath model' as the reason for the empirical badge: danjiangkou-reservoir ("'empirical' = single published Ecopath model of one reservoir (repo convention)"), rocas-atoll-reef ('single-study Ecopath model house convention'), tasmanian-seamounts ('comes from this single published model'), tasmanian-waters ('single study/model'), chatham-rise ('one balanced model study'), east-bass-strait ('single published Ecopath model from one FRDC report'), danajon-reef ('single published Ecopath model of one place'). docs/data-format.md says the opposite: one paper is not enough, the diets must come from that study's own fieldwork. The papers' diet-source tables could not be opened, so whether each badge is wrong is not settled; sitios-novos-reservoir, northern-oman-sea, prince-william-sound, gazi-bay, celestun-lagoon, mandinga-lagoon and shortgrass-prairie are Ecopath or compiled models with the empirical badge and no reason given.
- **Proposed fix:** Check where the diets came from in each paper. Unless all came from that study's own fieldwork, change to composite.

### F080. Zooplankton description claims a collapse that does not happen

- **Where:** lough-hyne
- **Evidence:** Node zooplankton: 'Removing it collapses most of the fish web.' Removing zooplankton in the drawn web (casc.py, same rule as the app) collapses 0 nodes; one node is severely stressed (basking-shark 50%); fish nodes lose 6-12% (forage-pelagic-fish 8.3%, gadoids 6.7%, demersal-fish 5.6%, gobies-blennies 12.5%).
- **Proposed fix:** Remove the sentence or state the real result.

### F081. A limpet is described as a periwinkle-type snail

- **Where:** st-lawrence-tide-pool-pp2i3
- **Evidence:** Node testudinalia-testudinalis: 'is a small marine snail (lacunid/littorinid gastropod), not a turtle'; the licenseNote repeats it. Testudinalia testudinalis is the tortoiseshell limpet, a true limpet (Patellogastropoda), as the titles of doi:10.1016/j.jembe.2011.06.037 ('tortoiseshell limpet Testudinalia testudinalis') and doi:10.1002/jmor.21063 ('Patellogastropoda, Gastropoda') show.
- **Proposed fix:** Say 'tortoiseshell limpet, a true limpet'.

### F087. Node names on the web drawing are hard to read on laptop screens

- **Where:** all 250 web pages
- **Evidence:** Measured in the browser with the whole web in view: node labels are about 8.5 px high at 1366x768 and about 7.6 px at 1280x720 (screenshots taken for each web by scripts/e2e_*.cjs). Labels become readable only after zooming in.
- **Proposed fix:** Set a minimum label size (about 11 px) and hide or shorten labels that would overlap.

### F092. The project's own files give conflicting rules for the empirical badge

- **Where:** ECOSYSTEMS.md, docs/research.md, packages/schema
- **Evidence:** docs/data-format.md:23,54, README.md:10 and the About page: empirical only if the study's own fieldwork supplied every link. ECOSYSTEMS.md:30 and docs/research.md:29: 'empirical (single published dataset)'. packages/schema/schema/ecosystem-web.schema.json: 'one published study measured this web; composite = curated from multiple sources'. packages/schema/src/types.ts:44: 'one published study'. The looser rule is what the wrong badges in F078 and F079 follow.
- **Proposed fix:** Use the data-format.md wording in all four places.

### F095. Reef fishes text describes a different fish group

- **Where:** french-frigate-shoals
- **Evidence:** data/webs/marine/french-frigate-shoals.json, node reef-fishes: says it is the community 'excluding the snappers, groupers and carangids', then names as its members opakapaka, kalekale, gindai, onaga, ehu, uku, hapuupuu, kahala and butaguchi 'dominated by the deep-slope eteline snappers'. Those are the snappers, groupers and carangids, and the same species are listed in the web's own Bottom fishes node. It also calls 23,941 kg/km2 'close to' 15,000 (it is 60% higher). Monk seal text calls the seal 'one of only two predators not eaten by anything' and in the same sentence says the tiger shark eats it; link tiger-sharks -> monk-seals 8% exists. Green turtle text gives the 90/10 diet split as a 'density'. Seabird text: 'peak population of 6 months' residence'.
- **Proposed fix:** Rewrite the four texts from the paper; move the deep-slope species list to Bottom fishes only.

### F096. Descriptions that give an animal the wrong name or group

- **Where:** several webs
- **Evidence:** Each checked against a reference database. high-himalaya-aeolian yellow-billed-chough: says Pyrrhocorax graculus is 'usually called the red-billed chough' and that a name 'must be off'; P. graculus IS the yellow-billed (alpine) chough, red-billed is P. pyrrhocorax, so the mirror is right and the caveat is wrong. uvea-atoll large-pelagic-planktivores: 'bluespine unicornfish (Naso annulatus)'; paper prints only the Latin name, N. annulatus is whitemargin, bluespine is N. unicornis. rio-de-la-plata hake-and-other-marine-fishes: 'kingklip (Percophis brasiliensis)'; it is Brazilian flathead. gazi-bay seabirds: 'great cormorant (Phalacrocorax africanus)'; it is the reed (long-tailed) cormorant. magellanic-rabbit-steppe native-rodents: 'tuco-tucos (Chelemys, Eligmodontia)'; both are mice, tuco-tucos are Ctenomys. scotch-broom-silwood predatory-bugs: 'shield bug Halysia'; Halyzia sedecimguttata is the orange ladybird, a beetle, listed as a bug. potreirinho-creek ept-larvae: two Petrophyla labels called caddisflies; Petrophila is an aquatic moth (Crambidae). qassinnguit-glacier-foreland: 'fungus gnats Rymosia lacki and Ormosia fascipennis'; Ormosia is a crane fly (Limoniidae). chaco-serrano ichneumonid-wasp: Leptomeraporus is a pteromalid genus (GBIF); the web says the family comes from the paper's Table S1, not yet opened, so the paper itself may print it that way. huizache-caimanero: Elops shown as 'Tarpons'; Elops are ladyfish/tenpounders, tarpons are Megalops. (The st-lawrence limpet is F081.)
- **Proposed fix:** Correct each name; for scotch-broom, potreirinho and chaco say what the source printed and what the animal is.

### F102. Map pin is on the wrong side of the Antarctic Peninsula

- **Where:** western-antarctic-peninsula
- **Evidence:** meta lat -64.98, lng -60.01. On that latitude the Natural Earth 1:10m coastline has land from about 63.2W to 61.0W, so 60.01W is 16 km off the EAST coast, in the Weddell Sea. The web is the western shelf. The licenseNote says the pin is the centre of a bounding box.
- **Proposed fix:** Move the pin to the western shelf, for example near the Palmer LTER grid, and say it is representative.

### F108. With a biome filter on, faded pins still catch the click and open webs you filtered out

- **Where:** app: map biome filter (apps/web/src/components/MapLanding.tsx)
- **Evidence:** MapPin sets opacity 0.15, tabIndex -1 and aria-hidden when dimmed, but keeps onClick and pointer events. At 1440 px, 81 shown pins are covered at their centre by a faded pin of another biome: marine 16 of 100, estuary 17 of 49, freshwater 24 of 53, forest 11 of 15, grassland 4 of 8, tundra 2 of 9, desert 2 of 5, wetland 5 of 11. Real click with only Estuary on: clicking the Aiguillon Cove pin opened western-channel-ecopath, a marine web. Repeat: e2e_filter_click.cjs. The filter counts, card text on all 8 biome pages and the grid (250 cards) match the web files with no fault (e2e_biomes.cjs).
- **Proposed fix:** Give faded pins pointer-events: none (or do not draw them), and draw the shown pins last.

### F109. Notes say the second copy 'gives the same links', but it has more

- **Where:** san-diego-sand-bottom-web, welsh-dee-tributaries-web
- **Evidence:** GlobalWeb WEB37.csv has 9 links marked -1 (probably uncertain) that Mangal 83 and the page lack: octopus and squid to sand bass, jack mackerel and northern anchovy to Pacific bonito, benthic crustacea to pink sea perch, small fishes and invertebrates to California halibut and Pacific angel shark, zooplankton to octopus and to northern anchovy. Five animals (Pacific bonito, sand bass, pink sea perch, California halibut, Pacific angel shark) are therefore missing without a word, and the octopus text 'the source draws no food for them' is not true of this copy. WEB213.csv (Welsh Dee) has 6 such links, all to small crustaceans (Entomostraca). The ithaca-dung and duke-forest pages do disclose the same kind of -1 links. Repeat: gw_vs_mangal.py.
- **Proposed fix:** State the -1 links in both notes, as the ithaca and duke pages do, and correct the octopus sentence.

### F112. The web uses the report's starting diets, and the note is wrong that only one group changed in the finished model

- **Where:** barnegat-bay-ewe
- **Evidence:** Note: 'A check with the report's own biomass table shows that the finished model differs a little: its small bottom animals take less bottom algae and more underwater plants. The rest fits.' The finished model in EcoBase (728) differs in three nodes. Clams and oysters: benthic algae 0.05 and phytoplankton 0.70, web 0.50 and 0.25. Amphipods: benthic algae 0.2, phytoplankton 0.5, seagrass 0.1, with no bottom invertebrates or microzooplankton; web 0.3, 0.4, none, plus two extra links. Blue crab: bottom invertebrates 0.45, clams 0.20, detritus 0.125; web 0.50, 0.175, 0.10. The other 92 links are identical.
- **Proposed fix:** Use the finished (balanced) diets from EcoBase 728, or correct the note to name all three nodes and give the values.

### F116. The web's links do not match the TETRA-EU 1.0 table it cites

- **Where:** azerbaijan-tetrapod-mosaic
- **Evidence:** Note: a drawn link exists 'iff at least one member species pair has a documented TETRA-EU link'. Checked against TetraEU_pairwise_interactions.csv (145,677 rows, GloBI copy of the Dryad file) with the 431 species listed in the node texts. 147 of the 150 guild links are in it. Three are not: wild ungulates, canids and mustelids, and gamebirds eaten by vultures (the table's only prey for the four vultures are marmots, reptiles and eggs). Leaving egg links out, 26 guild links that the table does have are missing, some large: warblers and tits eaten by rodents (102 species pairs), by lizards (76), finches by rodents (60). The web really uses a different matrix, BARMdiet_binFUNDLINKS_50.RData of Galiana et al. 2022, and the note never says that the two differ. Repeat: scripts/azerbaijan.py.
- **Proposed fix:** Say plainly that links come from Galiana's 50 percent matrix, not from TETRA-EU 1.0, and that vulture links stand for carcass feeding found only in that matrix. Check the 26 against the .RData file.

### F117. 14 blocked rows can be opened today: their stated reason is no longer true

- **Where:** ECOSYSTEMS.md blocked rows
- **Evidence:** Rows L522, L797, L848, L858, L888, L890, L899, L942, L986, L1031, L1035, L1067, L1106 say EcoBase was down and that its GitHub copy was not open. The copy (IdoCarmel1/GlobalPPrestimation, model_diet_datas.json, the one other webs were built from) opens and holds diets for models 243, 415, 266, 400/401, 731, 452, 746, 777, 311/312/658, 725/726, 135-137, 269 and 28/29 (for example 731 Portofino: 33 groups, 208 links). Row L257 says the authors' GitHub repository was not open; jcdterry/BCI_Seed_Predator opens and Data/FW.csv has 322 insect-seed records.
- **Proposed fix:** Move these rows back to the build queue with the new source location, or say why each is still not wanted. Models 452 and 289 have diet columns that do not add to 1, so check those first.

### F118. Lithuania and Anatolia are blocked because a range layer was 'never deposited', but the ledger's own Azerbaijan web was built from it

- **Where:** ECOSYSTEMS.md L700, L633
- **Evidence:** L700 and blocked/lithuania.md:52 say the Maiorano range layer (MASTER.bin10000_opthab_tresh0) is in no public archive; L633 says the same. Five days later implemented/verified/azerbaijan.md:51 records that the same layer was deposited in Galiana et al. 2022 (Zenodo 5759911) under the name _allhab_, and azerbaijan-tetrapod-mosaic was built from it. The two older rows were never updated. (Zenodo refused downloads during this audit, so the layer itself was not re-opened.)
- **Proposed fix:** Re-test both rows against the Galiana archive, or say why the all-habitat version is not acceptable there when it was for Azerbaijan.

### F129. Empirical badge although one link comes from literature and is only 'possible'

- **Where:** midtdalsbreen-pioneer
- **Evidence:** Hagvar & Ohlson 2013, Sci Rep 3:2820, Fig. 2 caption (opened, PMC3788365): 'The possible use of ancient carbon by terrestrial microbial communities is from the literature'. The web draws ancient-carbon -> fungal-hyphae and says the microflora 'receives' ancient carbon 'in the source's whole-web synthesis'. docs/data-format.md:23,54: any link from literature makes the web composite.
- **Proposed fix:** Mark the web composite and call this link possible, from literature (or remove it).

### F134. A calanoid copepod is probably filed under 'large rapacious cyclopoids'

- **Where:** hwange-plankton-metaweb
- **Evidence:** Node predatory-copepods pools Metaboeckella dilatata and calls all six species 'large predatory cyclopoid copepods'; calanoid-copepods is called 'the web's only calanoid copepod'. The genus is not in the ENA/NCBI or iNaturalist lists, but Boeckella, which it is named after, is Calanoida: Centropagidae (www.ebi.ac.uk/ena taxonomy 324866). The deposit gives no group for it.
- **Proposed fix:** Have the family checked (WoRMS or GBIF). If calanoid, move it to the calanoid node or reword both descriptions.

### F135. Six descriptions and the note misread the paper's Fig. 2 diet shares

- **Where:** middle-parana-floodplain
- **Evidence:** Fig. 2 (Saigo et al. 2015, p. 7 of the PDF), read at high zoom: yellow catfish eats predatory invertebrates 0.22, collectors 0.28, river crab 0.25, golden mussel 0.25; the web says '22% collectors, 25% river crab, 53% golden mussel' and the note '0.22/0.25/0.53'. Predatory invertebrates get 0.53 from seston; the web says 53% from river crabs. Generalist fish get 0.47 from epiphyton; the web says collectors. Predatory fish get 0.30 from generalist fish; the web says collectors (hoplias-malabaricus). Large catfish get 0.23 from predatory fish and 0.25 from yellow catfish; ageneiosus-brevifilis swaps them. limnoperna-fortunei says it supplies 53% of yellow catfish diet; it is 25%. The drawn links do not use these numbers.
- **Proposed fix:** Correct the shares in pimelodus-maculatus, macrobrachium-borellii, trichodactylus-borellianus, pterodoras-granulosus, hoplias-malabaricus, ageneiosus-brevifilis, limnoperna-fortunei and the licenseNote; mention that Fig. 2 also draws seston to predatory invertebrates.

### F136. Three fishes carry another fish's local name

- **Where:** middle-parana-floodplain
- **Evidence:** iNaturalist names (checked 2026-12-31): Megaleporinus (Leporinus) obtusidens = Boga; Schizodon borellii = Boga lisa; Cyphocharax platanus = Manyayerba; Curimbata is a name of Prochilodus lineatus. The web shows 'Boga de la laguna (Leporinus obtusidens)', 'Boga (Schizodon borellii)' and 'Curimbata (Cyphocharax platanus)'. It also says L. obtusidens is 'now often placed in Arhinolemur'; current records use Megaleporinus obtusidens. The Latin names and links are right.
- **Proposed fix:** Rename to Boga (Megaleporinus obtusidens), Boga lisa (Schizodon borellii) and Manyayerba or 'Cyphocharax platanus'; fix the genus sentence.

### F142. One link differs from the figure the note says was checked link by link

- **Where:** los-monegros-salt-lakes
- **Evidence:** Figure 4B, 1994/95 (Alcorlo 2004, p. 46): clay with bacteria -> Fabrea salina is drawn and is missing from the web. Detritus -> Hexarthra fennica is in the web and is not drawn; Hexarthra receives only clay with bacteria, algae and Fabrea there, and only clay and algae in the 1995/96 panel. Counting the figure's arrows gives 38, the number in Table 4. The web follows the database copy of the 2001 paper, but the note says the links were 'cross-checked link-by-link against Figure 4B'. The note and agabus-nebulosus also report an Agabus cannibalism arrow; that curve is the Nematoda -> Agabus arrow, cut in two by the '1994/95' label (Table 4 counts one cannibal, Hexarthra).
- **Proposed fix:** Check the 2001 paper's matrix. If it agrees with Figure 4B, swap the link and recompute the levels of Hexarthra, Branchinectella and Agabus. Delete the two sentences about Agabus cannibalism.

### F144. Fish eaten by top predators is 1,000 times too small

- **Where:** golfo-dulce
- **Evidence:** small-pelagics: 'The pelagic fish consumed annually by the top predators amount to about 1.13 t for the whole 750 km2 gulf'. The abstract (p. 215) and p. 224 give about 1133 t; the paper's own rates agree: carangids 0.65 + birds 0.64 + dolphins 0.22 = 1.51 g/m2 x 750 km2 = 1,133 t.
- **Proposed fix:** Write 'about 1,133 t'.

## Low (81)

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

### F020. Four animals drawn with no food, and the note does not say so

- **Where:** guaymas-seep-clam-bed
- **Evidence:** Provanna laevis, Nicomache venticola, Sirsoe grasslei and Ophiura sp. are described as living on microbial production (S1 Table: 'B' bacterivore) but have no food link; licenseNote mentions only the deposit-feeding molluscs as unlinked. In the app they behave like the base of the web.
- **Proposed fix:** Name these four in the licenseNote.

### F022. Two descriptions name foods the web does not draw

- **Where:** ross-sea-shelf-web
- **Evidence:** emperor-penguin says 'feeding on small fish and crystal krill' but its only link is small-fish; weddell-seal says it feeds on 'toothfish ... and silverfish' but its only link is antarctic-toothfish (small-fish not linked). Mangal 930 has only the drawn links.
- **Proposed fix:** Reword the two descriptions, or say that the figure omits these foods.

### F025. Detritus is drawn eating phytoplankton

- **Where:** celtic-sea-shelf
- **Evidence:** Bacteria are pooled into the detritus node, so the web has a link phytoplankton -> detritus 0.05 while the node is shown at trophic level 1. The note discloses it.
- **Proposed fix:** Give bacteria their own place (e.g. with small zooplankton) or drop the link and say so.

### F026. Eight very small links left out without saying so; anchovy/sardine sentence contradicts itself

- **Where:** southern-benguela
- **Evidence:** Table S4, after the web's pooling: sardine->horse mackerel 0.0005, sardine->deep-water hake 0.0005, snoek->deep-water hake 0.0005, African penguin->sharks & rays 0.0003, Cape gannet->sharks & rays 0.0003, other seabirds->sharks & rays 0.00003, linefish->marine mammals 0.0005, marine mammals->other seabirds 0.0005. The note says only 'rounded to 3 decimals'. It also says sardine is pooled (juvenile+adult) and later that sardine maps one-to-one onto a source compartment.
- **Proposed fix:** List the omitted links; correct the one-to-one sentence.

### F027. Trophic level of 'Other seabirds' is an arithmetic artefact

- **Where:** southern-benguela
- **Evidence:** Web 3.83. The two pooled source groups print 3.771 and 4.535 (mean 4.15; Table 2). The web's value comes from counting the 25% imported food as trophic level 0; scaling the diet to 1 gives 4.23.
- **Proposed fix:** Use 4.15 (mean of printed values) or 4.23.

### F031. Two sentences are not true of the source

- **Where:** ythan-estuary
- **Evidence:** 'every consumer of wrack and diatoms also grazes Enteromorpha': Crangon crangon eats diatoms but not Enteromorpha. Shrimp 'eaten by 32 source taxa': 17 eat Crangon and 15 eat Neomysis, but the union is 22 taxa (10 eat both); 32 double-counts.
- **Proposed fix:** Say 22 source taxa; drop 'every'.

### F035. Note's breakdown of left-out links does not add up

- **Where:** grand-caricaie-cladietum-control
- **Evidence:** licenseNote: '105 non-self intra-group links in hunting-spiders 60, rove-litter-beetles 21, dragonflies-caddisflies 19, micro-predators 6, predatory-biting-flies 6 and sap-sucking-insects 3' - these sum to 115, because they include the 10 cannibalism cells counted separately in the same sentence. Recount from the thesis matrix: 52, 20, 19, 5, 6, 3 = 105.
- **Proposed fix:** Use the corrected counts.

### F037. White shrimp is not the largest invertebrate stock eaten by fish

- **Where:** chantuto-panzacola
- **Evidence:** litopenaeus description: '14.4 g/m2, the largest fish-eaten invertebrate stock'. Table 3 gives bivalves 16.83 g/m2, and Table 4 has bivalves eaten by seven fish groups (e.g. pufferfish, flatfish, mojarras).
- **Proposed fix:** Say 'the largest shrimp stock' or drop the claim.

### F039. Note calls a correct value in the paper an anomaly

- **Where:** caete-mangrove-estuary
- **Evidence:** licenseNote: 'Table 2 EE=0 print is an anomaly inconsistent with birds' predation mortality'. In Wolff (2006) Table 2 no animal eats birds (row 18 is empty), so an ecotrophic efficiency of 0 is exactly right. Birds are eaten only in the EcoBase version, through the birds->mammals link that the balancing routine added and the web keeps.
- **Proposed fix:** Correct the sentence; consider dropping the machine-added link birds->mammals (0.0063).

### F045. Percentages in descriptions refer to one member of a pool, not the node shown

- **Where:** beaufort-sea,western-bering-sea,gulf-of-thailand,carretas-pereyra,chantuto-panzacola,huizache-caimanero
- **Evidence:** Examples: beaufort-sea arctic-polar-cod 'spotted seal (30%)' while the drawn link to Bearded & spotted seals is 0.18; western-bering-sea cephalopods 'toothed whales (26%)' vs drawn 0.395; chantuto piscivorous-fishes 'mullets (34%)' vs drawn 0.172. True for the source group, but the app shows the other number beside it. Script pairs.py: 2,080 of 2,139 name+percent pairs match their link.
- **Proposed fix:** Say 'in the source' or give the pooled share.

### F047. Eaten-by counts and lists that do not match the drawn links

- **Where:** bahia-falsa-san-quintin-parasite-web,carpinteria-salt-marsh-parasite-web,gulf-of-nicoya,sao-paulo-tide-pool-cgp3
- **Evidence:** bahia-falsa small-crustaceans 'eaten by 9 groups' = 11 drawn; carpinteria small-crustaceans-insects-spider '9 groups' = 11, clams-and-mussel '10 other groups' = 12; gulf-of-nicoya small-demersals text lists 'sea & shore birds (10%)' as an eater, the table and the links have predatory crabs 0.10 instead (and sea catfish 0.20 is not mentioned); cgp3 polychaetes 'six consumer taxa' and '4 consumer node(s)' in the same text.
- **Proposed fix:** Regenerate the counts from the links.

### F048. Notes say diets were rescaled when they were not; 'single most-eaten prey' claim tied

- **Where:** pearl-river-estuary,san-jorge-gulf,northern-benguela
- **Evidence:** pearl-river-estuary note: 'each node's listed diet fractions are the source's values rescaled without the diagonal', but six consumers' drawn shares add to 0.92-0.967, i.e. exactly 1 minus the omitted diagonal: not rescaled. san-jorge-gulf note: 'diets renormalized after within-pool drops', yet two consumers add to 0.936 and 0.957. northern-benguela mesozooplankton is 'the single most-eaten prey of the whole ecosystem' with 13 eaters, macrozooplankton also has 13.
- **Proposed fix:** Correct the wording or the weights.

### F050. Wrong volume, year or page numbers in citations

- **Where:** chesapeake-bay,prince-william-sound,rasca-forest-soil
- **Evidence:** foodwebviz paper cited as 2022, 'Methods in Ecology and Evolution 13: 1295-1302'; Crossref 10.1111/2041-210x.13839: volume 14, pages 57-64. rasca citation 3 (Potapov et al.) pages '1051-1077'; Crossref 10.1111/brv.12832: 1057-1117. 192 journal citations were compared (refetch_vol.py); these are the only real mismatches.
- **Proposed fix:** Correct the numbers.

### F051. Title of a cited paper is altered

- **Where:** caete-mangrove-estuary
- **Evidence:** citations[2]: 'Biomass flow structure and resource potential of two mangrove-fringed estuaries in Costa Rica and Brazil'. Title page of the PDF: 'Biomass flow structure and resource potential of two mangrove estuaries: insights from comparative modelling in Costa Rica and Brazil' (gulf-of-nicoya cites it correctly).
- **Proposed fix:** Use the printed title.

### F055. Wikipedia links to the wrong taxon

- **Where:** rheidol-stream-web, veta-la-palma-wetland
- **Evidence:** rheidol-stream-web 'Perlodes' links to wikipedia.org/wiki/Perlidae; the stonefly genus Perlodes belongs to the family Perlodidae, a different family. veta-la-palma 'Mosquitofish (Gambusia affinis)' links to Eastern_mosquitofish, which is Gambusia holbrooki.
- **Proposed fix:** Link Perlodidae; decide which Gambusia the source studied and use one name.

### F056. Misspelt Latin and common names shown without a note

- **Where:** java-sea, north-west-shelf, lough-hyne, culbin-sands-lagoon, gironde-estuary, bandon-bay, azerbaijan-tetrapod-mosaic, rio-de-la-plata
- **Evidence:** Balaenoptera edenii (edeni), Galeocerdo cuvieri (cuvier), Merlangius merlangius (merlangus), Tubificoides benedini (benedeni), Platichtys flesus (Platichthys), Macoma baltica (balthica), Alepes djeddaba (djedaba), Himautura (Himantura, marked 'as printed'), Chtoicocephalus (Chroicocephalus), 'Narrowmose smoothhound' (Narrownose). Other webs show the right spelling of the same names. 4,836 two-word names compared across all webs.
- **Proposed fix:** Correct the spelling.

### F058. 10 of 250 source rows use a different name from the web itself

- **Where:** apps/web/src/pages/AboutPage.tsx (webSources)
- **Evidence:** Examples: About 'Ross Sea Continental Shelf' / web 'Ross Sea continental shelf'; 'Sitios Novos Reservoir (EcoBase #744 static model)' / 'Sitios Novos Reservoir'; 'East Bass Strait (1994)' / 'East Bass Strait (1994 model)'; also Moreton Bay, Mulgrave River, Rocas Atoll, Sirinhaem, Upper Peirce, Eastern Scotian Shelf, Northern Gulf of St. Lawrence. All 250 webs are listed once, no duplicates; every link is either the web's source link or the same source's page.
- **Proposed fix:** Generate the list from the web files.

### F060. 8 webs have no ledger row; 6 rows show the old badge; 2 rows have broken columns

- **Where:** ECOSYSTEMS.md ledger
- **Evidence:** No row: tuesday-lake, little-rock-lake, chesapeake-bay, serengeti, shortgrass-prairie, prince-william-sound, weddell-sea, cypress-wetland (the founding webs). Lines 241, 263, 339, 501, 504, 834 still say 'empirical badge' for lake-eyre/freeling-springs, bylot-island, bridge-brook-lake, white-river, great-slave-lake, angola-shelf; the files say composite. Lines 457 and 1125 have 7 columns, so the status shows under the wrong heading. All other 941 rows: every path exists and every implemented row's web, node and edge counts match (ledger.py).
- **Proposed fix:** Add the 8 rows, update the 6 badges, fix the two rows.

### F061. The reason for 'blocked' no longer holds

- **Where:** ECOSYSTEMS.md line 252 east-pacific-rise-vent (blocked)
- **Evidence:** The row waits for Bergquist et al. 2007 'full text via ResearchGate'. The paper (MEPS 330:49-65) opens freely at https://www.int-res.com/articles/meps2007/330/m330p049.pdf (847 KB, with the 'Local food web' Fig. 5 on p. 58).
- **Proposed fix:** Move the row back to the research queue.

### F063. Research files in the wrong folder

- **Where:** verified/iceland.md, verified/iceland-research.md, implemented/verified/turkey.md
- **Evidence:** Iceland: both buildable candidates (icelandic-waters-ecopath, hengill-stream-webs) are implemented, the other 4 rows are rejected or record-only, so by the ledger's own rule both files belong in implemented/. Turkey: no web was built and the only open candidate (anatolian-tetrapod-metaweb) is blocked, so its files belong in blocked/, not implemented/. The other 372 research files are in the right folder; 42 'nothing found' sweeps have no ledger row, 38 of them are in REGION-CANDIDATES only.
- **Proposed fix:** Move the files and update the paths.

### F065. Cards call every node a functional group

- **Where:** app: BiomePage.tsx, BiomeGrid.tsx
- **Evidence:** The cards say '<n> functional groups' for all webs, but 188 of 250 webs contain single-species nodes (1,192 of 5,574 nodes), and all nodes of team-tropical-mammal-webs are species.
- **Proposed fix:** Say 'nodes' or 'species and groups'.

### F069. The badge explanation is cut off

- **Where:** app: badge tooltip and side panel (ProvenanceBadge.tsx)
- **Evidence:** The 240 px tooltip opens to the right from a badge at the right edge of the panel, so its text is cut off at the side and top (seen on icelandic-waters-ecopath). It also makes the panel scroll sideways in all 249 webs measured so far.
- **Proposed fix:** Align the tooltip to the right and let it open downwards.

### F071. Text runs out of the card for 92 webs, and 6 cards are cut by the map edge

- **Where:** app: world map hover card (MapLanding.tsx)
- **Evidence:** The card is a fixed 200 units wide. Names or places of 92 webs are wider, e.g. 'Azerbaijan Forest–Steppe Mosaic' by 30 px and the baia-da-onca place by 163 px. Cards cut by the edge: Chatham Rise, French Frigate Shoals, Hauraki Gulf, Puako Reef, Taputeranga, Uvea Atoll. Clustered pins with different places are labelled only 'representative point'.
- **Proposed fix:** Wrap or shorten text and shift cards near the edges.

### F072. The steps for adding a web leave out two things that are needed

- **Where:** CONTRIBUTING.md, .github/PULL_REQUEST_TEMPLATE.md, docs/data-format.md
- **Evidence:** The workflow lists 'npm run build:index' but never 'npm run build:species-index', although CI fails without it (ci.yml, step 'Species index is up to date'). Neither says to add the web to webSources in AboutPage.tsx, which ECOSYSTEMS.md calls part of done. CONTRIBUTING names the labels 'new-ecosystem' and 'good-first-issue'; neither exists on GitHub (only 'good first issue'), so the issue form cannot set its label. data-format.md still says lat/lng are 'for a future map view'; the map exists.
- **Proposed fix:** Add both steps, create the labels, correct the map text.

### F073. Old planning text is presented as current

- **Where:** docs/research.md, ECOSYSTEMS.md sections 1, 6, 8, 9
- **Evidence:** docs/research.md is an old copy of ECOSYSTEMS.md: it keeps the retired biome-saturation rule, says to write files to research/ (the folder is researched/) and lists 5 webs as current. Both files define 'empirical' as 'single published dataset', which contradicts docs/data-format.md. Both describe the shipped Chesapeake web as a 45-group NOAA model reduced to 22 groups; the web is Baird & Ulanowicz 1989 (36 compartments). Section 8 lists Ythan, Bridge Brook, Barents Sea, Skipwith Pond and other built webs as leads still to build. Section 9 links researched/north-america-great-plains.md and researched/north-america.md, which have moved. The Santa Barbara audit names scripts (scripts/e2e.cjs, cascade.ts, chain2.ts) that are not in the repository.
- **Proposed fix:** Delete docs/research.md or mark it as history; correct the sections.

### F074. Unused file

- **Where:** apps/web/src/components/PixiCanvas.tsx
- **Evidence:** No file imports PixiCanvas; its own comment says it is a placeholder for Phase 2.
- **Proposed fix:** Delete it.

### F075. Tagline says three waves; the collapses happen in two

- **Where:** data/webs/wetland/white-river-peatland-soils.json
- **Evidence:** Tagline: 'Losing fungi collapses 11 soil groups in three waves'. scripts/casc.py: removing fungi collapses 7 groups in wave 1 (three mite groups, springtails, fungus-feeding and omnivorous nematodes, prostigmatid mites) and 4 in wave 2 (spiders, pseudoscorpions, two predatory mite groups). No group collapses in wave 3.
- **Proposed fix:** Say 'in two waves'.

### F076. Source notes shown to visitors contain build notes meant for developers

- **Where:** about 95 webs, meta.licenseNote
- **Evidence:** scripts/notes.py plus a word search: 95 of 250 notes contain build language such as 'Stage-3', file hashes, 'HTTP 000', 'curl', commit ids, 'house convention' or 'simulateRemoval'. Examples: aiguillon-cove 'flag for human review whether both mudflats should remain in the atlas'; gulf-of-nicoya 'Biome-saturation note: estuary already exceeds the soft cap of 3 webs'; caete-mangrove-estuary 'timed out (curl HTTP 000)'; port-phillip-bay prints file hashes and byte counts. The app shows the whole note in the 'About this web' panel.
- **Proposed fix:** Move build notes to audits/ or researched/, keep the note to source, method, omissions and badge.

### F077. Note says the diets were rescaled, but they were not

- **Where:** data/webs/estuary/pearl-river-estuary.json
- **Evidence:** licenseNote: 'each node's listed diet fractions are the source's values rescaled without the diagonal'. The drawn diets of the ten groups that eat their own kind add up to 0.92-0.995 (for example microzoobenthos 0.920, shrimps 0.927, other demersal fishes 0.945), exactly 1 minus the omitted share, so nothing was rescaled. The same note also says the shares are 'taken verbatim'.
- **Proposed fix:** Replace 'rescaled without the diagonal' by 'unchanged, so these diets add up to less than 1'.

### F082. Removal percentages in source notes are first-step losses, not the final ones

- **Where:** danjiangkou-reservoir,lake-qiandaohu
- **Evidence:** danjiangkou phytoplankton removal: note says Copepoda 47.0%, Silver carp 61.0%; final losses are 52.0% and 70.0%. lake-qiandaohu: note says Erythroculter 31.8% (zooplankton removal) and Xenocypris 30% (detritus removal); final losses 35.1% and 32.0%. Collapsed sets and wave order are right. Same cause as F001.
- **Proposed fix:** Recompute after F001 is fixed, or drop the numbers.

### F083. Distance between two pins stated wrongly

- **Where:** sao-paulo-tide-pool-pgubp3
- **Evidence:** licenseNote says the GATEWAy pin matches the paper's site B 'within ~0.5 m'. The two coordinates, -23.466854,-45.060104 and -23.46694,-45.06000, are about 14 m apart.
- **Proposed fix:** Say about 14 m.

### F084. Node-kind count in the source note is wrong

- **Where:** santa-barbara-kelp-forest
- **Evidence:** Note: 'Node kinds: 19 functional-group pools; 2 life-stage ...; 2 species' = 23. The web has 21 functional-group, 2 life-stage and 2 species nodes = 25.
- **Proposed fix:** Correct 19 to 21.

### F085. Empty, garbled or out-of-date passages in source notes

- **Where:** chatham-rise,east-bass-strait,hauraki-gulf,kerguelen-plateau,north-west-shelf,taputeranga-reef,celtic-sea-shelf,rocas-atoll-reef,east-scotia-ridge-vents,ivishak-spring-stream,rio-de-la-plata,azerbaijan-tetrapod-mosaic,santa-barbara-kelp-forest,bialowieza-seasonal-vertebrate-web
- **Evidence:** Empty 'Trophic levels:' heading with no text: chatham-rise, east-bass-strait, hauraki-gulf, kerguelen-plateau, north-west-shelf, taputeranga-reef. Repeated paragraph: celtic-sea-shelf ('How diets were estimated'), rocas-atoll-reef (also 'rather than recomputedOfficial'). Broken sentences: east-scotia ('the of the three sampled sites'), ivishak-spring-stream (inversion sentence), rio-de-la-plata note 3 (five members given as '4 to 1'). Old counts: azerbaijan 'grassland rises from 4 to 5 live webs' (now 8), santa-barbara 'marine has 33 live webs' (now 100), bialowieza '5 live terrestrial-forest webs' (now 15).
- **Proposed fix:** Fill or remove the headings, repair the sentences and drop site-wide counts from single-web notes.

### F086. Species-page counts in source notes are out of date

- **Where:** lake-qiandaohu,rheidol-stream-web,river-cam-fish-web
- **Evidence:** lake-qiandaohu: Detritus page '73 webs', Phytoplankton '75 webs', Meiofauna '13 webs', Common carp '2 webs'; data/species/index.json now has 134, 131, 15 and 5. rheidol-stream-web: Detritus '76 webs total', Diatoms '5 webs total'; now 134 and 16. river-cam-fish-web: Brown trout '2 webs', European eel '3 webs'; now 9 and 6.
- **Proposed fix:** Remove these counts from the notes; the species pages show them live.

### F088. Source button opens raw data, not something a visitor can read

- **Where:** lerderderg-intermittent-stream,potreirinho-creek,mulgrave-river,lake-qiandaohu,bridge-brook-lake,pamlico-oligohaline-web,knysna-estuary-web,crystal-river-power-plant-web,tropical-epipelagic-parin-web,port-phillip-bay,caete-mangrove-estuary,tasmanian-waters,tasmanian-seamounts,gulf-of-thailand,danajon-reef
- **Evidence:** sourceUrl points to a raw JSON file or XML service: 9 webs to mangal.io/api/v2/network/..., 4 to raw.githubusercontent.com JSON files, 2 to an EcoBase soap-client.php service that did not answer. Conversely the button is labelled 'Machine-readable source' on webs whose link is an ordinary paper page.
- **Proposed fix:** Link the paper as the source and offer the data file as a second link; label each for what it is.

### F089. Prey and predator counts do not match the drawn links

- **Where:** huizache-caimanero,sao-paulo-tide-pool-cgp3,sao-paulo-tide-pool-pgubp3
- **Evidence:** huizache ariids: 'broadest diet in the web (19 prey groups)', drawn 17; centropomids: 'across 16 prey groups', drawn 15. cgp3 polychaetes: 'eaten by six consumer taxa', drawn 4 (the same text later says 4). pgubp3 zooplankton: 'eaten by eight consumers', drawn 7 (the same text later says 7).
- **Proposed fix:** Use the drawn counts, or say that the first number counts source taxa.

### F090. Decomposers placed at level 1 here but at level 2 elsewhere

- **Where:** high-himalaya-aeolian,midtdalsbreen-pioneer,nepenthes-albomarginata-web,chatham-rise
- **Evidence:** These four webs draw fungi or bacteria feeding on dead matter but place them at trophic level 1. high-himalaya fungi says this is the 'decomposer convention used throughout this atlas'. It is not: 41 fungi/bacteria nodes with recorded or implied food sit at 2.0, for example hainich-beech-soil, rasca-forest-soil, shortgrass-prairie, white-river-peatland-soils. The twin web nepenthes-ampullaria-web places the same bacteria and protozoa at 2.0.
- **Proposed fix:** Use level 2 for decomposers with drawn food, or remove the 'throughout this atlas' claim.

### F091. Trophic levels that do not fit the web's own links, not mentioned

- **Where:** gulf-of-california-islands,gazi-bay,mont-saint-michel-bay
- **Evidence:** Level computed as 1 + mean level of drawn foods versus level shown: gulf-of-california-islands coyote 2.7 vs 4.4 (its drawn foods are marine animals 2.4 and carrion 1.0), shore-birds 3.1 vs 4.0, beached-carrion shown at 1.0 although it is dead animals. gazi-bay cephalopods 3.28 vs 2.1 (40% benthic invertebrates, 22% fish and crabs). mont-saint-michel-bay carnivorous-macrobenthos 2.83 vs 2.08 (20% adult fish, 20% other animals). The last two are printed in the sources (the first of them could not be opened) and do not follow from the printed diets; northern-oman-sea flags the same kind of source problem, these do not.
- **Proposed fix:** Add one sentence to each note, and recompute the coyote and land-bird levels.

### F093. The same insects are placed at different levels in three webs from one paper

- **Where:** herschel-island-tundra,yamal-tundra-web,nenets-tundra
- **Evidence:** Arthropods have no recorded food in all three. herschel-island-tundra puts them at trophic level 1.0 beside the plants; yamal-tundra-web and nenets-tundra put them at 2 'because they are animals'. This also lowers shorebirds and passerines at Herschel to 2.0 and needs a KNOWN_EXCEPTIONS entry.
- **Proposed fix:** Place Herschel arthropods at 2 and recompute, then drop the exception.

### F094. Research files point to old file locations

- **Where:** 142 research files in blocked/, implemented/, researched/
- **Evidence:** 185 paths inside 142 research files do not exist any more, for example researched/tundra-boreal.md (6 files), researched/netherlands.md, researched/nile-lower-egypt.md. The files were moved to implemented/ or blocked/ and the cross-references inside them were not updated. ECOSYSTEMS.md:185 has the same fault (researched/north-america-great-plains.md).
- **Proposed fix:** Update the paths with a script when files are archived.

### F097. Two leaf-miner texts say '0 individuals' where another node gives the count

- **Where:** chaco-serrano-fragmentation
- **Evidence:** nepticulid-moths: 'reared exclusively from climbers (0 individuals)', but forest-climbers says nepticulids 11. leaf-mining-sawfly: 'Reared from forest herbs (0 individuals)', but forest-herbs says sawflies 12.
- **Proposed fix:** Replace the zeros with 11 and 12 after checking raw_interaction_data.csv.

### F098. 198 descriptions open by only repeating the node's name

- **Where:** 15 webs
- **Evidence:** Count of nodes whose first sentence equals displayName: northern-south-china-sea-1970 25, tasmanian-waters 25, aleutian-islands-1963 24, torch-bay-intertidal-web 24, ivishak-spring-stream 18, sirinhaem-estuary 17, western-aleutians-otter-web 15, pearl-river-estuary 12, rocas-atoll-reef 9, bylot-island-tundra 8, sitios-novos-reservoir 5, great-slave-lake 5, bandon-bay 5, western-antarctic-peninsula 5, potter-cove 1. Example: 'Birds: Birds.'
- **Proposed fix:** Give each a plain sentence saying what the group is.

### F099. Raw HTML code shown to readers

- **Where:** tasmanian-waters
- **Evidence:** '&amp;' appears four times in the web's text; no other web contains an HTML entity.
- **Proposed fix:** Replace with 'and'.

### F100. Build notes and unfinished template text in public descriptions

- **Where:** about 109 webs
- **Evidence:** A pattern scan for words such as emitted, verbatim, GBIF, curator, deposit, API and § matched 1,071 descriptions in 109 webs; I read them all. Worst: great-slave-lake Phytoplankton and Detritus 'emitted diet weights (0 weighted links, sum 0.00): .'; upper-peirce-reservoir 'Food sources (0): .'; lake-qiandaohu Detritus '(exact consumer list computed below)'; kentucky-springbrook 'full name was not checked in the paper'; maine-forest-stream-web 'Neither was opened'; mulgrave '(verified via GBIF species match API)'; bialowieza cites script and CSV file names; azerbaijan prints internal ids such as 'cats-hyena'; east-bass-strait, chatham-rise, kerguelen and taputeranga 'so none is invented here'.
- **Proposed fix:** Move provenance to licenseNote and delete unfinished fragments.

### F101. Small wrong or garbled statements in descriptions

- **Where:** several webs
- **Evidence:** gulf-of-nicoya small demersal fish: says it is eaten by 'sea & shore birds (10%)', no such link (all 113 links match the source, so the text is wrong). san-jorge-gulf sharks: 'soupfin, school shark' listed as two; one species, Galeorhinus galeus. hauraki-gulf sharks-rig: 'school shark, Mustelus lenticulatus'; the report gives M. lenticulatus as rig and Galeorhinus galeus as school shark. southern-benguela african-penguin: 'listed as Endangered'; Critically Endangered since 2024, and 'all in this ecosystem' ignores the species' other colonies (32 sites from central Namibia to the Eastern Cape). taputeranga-reef limpets: includes Ischnochiton maorianus and Plaxiphora obtecta, which the paper lists as Ischnochitonidae and Mopaliidae (chitons). angola-shelf 'Sardinella round and flat sardinellas'; northern-oman-sea 'highest ecotrophic efficiency story'; western-bering-sea copepods 'rival phytoplankton-eating zooplankton anywhere'; azerbaijan 'steppe eagle relative booted eagle', 'marmots' relatives'. veta-la-palma g-affinis: 'may be G. heteroclitus'; the look-alike in Spain is Gambusia holbrooki (paper not opened, so whose slip is unknown).
- **Proposed fix:** Correct each sentence.

### F103. Pins that fall outside the habitat they stand for

- **Where:** tasmanian-waters, northern-benguela, northern-south-china-sea-1970, nenets-tundra, kerguelen-plateau
- **Evidence:** Measured with scripts/pins.py. tasmanian-waters (sea web) 31 km inland in Tasmania. northern-benguela (sea web) 10 km inland in Namibia. northern-south-china-sea-1970 (sea web) on land in Hong Kong. nenets-tundra (land web) 44 km out in the Pechora Sea; that is the database's own coordinate. kerguelen-plateau: name and place text say Northern plateau, but -53.0, 73.5 is 1 km from Heard Island in the south.
- **Proposed fix:** Move each to a representative point in the habitat, or say in the note that it is a box centre.

### F106. Rocas Atoll: cephalopod node said to pool squids; one printed link not in the deposit version

- **Where:** webs: rocas-atoll-reef
- **Evidence:** nodes.cephalopods: 'octopuses and squids pooled by the source'. ESM Table S1 lists only Octopus insularis and Octopus vulgaris. Also, the paper's Table S2 gives lemon shark 0.01 turtles, which the web (EcoBase version) lacks; and five groups differ in level between the web and Table S3 (e.g. Noronha wrasse 2.39 vs 2.71, black triggerfish 2.26 vs 2.67). licenseNote says the two versions differ but does not say the level or link differences.
- **Proposed fix:** Say 'two octopus species'. Mention the turtle link and level differences in licenseNote.

### F107. Sumatra tagline says 'about 13 times'; the paper says about 14

- **Where:** webs: sumatra-rainforest-energy-web
- **Evidence:** Tagline: soil animals take in 'about 13 times' as much energy. That is the re-run's 292.3/22.0 = 13.3. The paper prints 295.8 and 21.6 (13.7) and calls it 'ca. 14-fold' (Peer Review File, supplement 3). licenseNote gives both pairs but the tagline does not say the figure is the re-run's.
- **Proposed fix:** Say 'about 14 times', the published figure.

### F113. 13 very small diet shares are left out without saying so

- **Where:** northern-benguela
- **Evidence:** EcoBase model 115 pooled the web's way gives 161 links; the web draws 148, all identical. The 13 missing are each 0.00025 or less (largest: monkfish to hake 0.00025, other linefish to seals 0.0001) and vanish on rounding to 3 decimals. The note says only 'rounded to 3 decimals'.
- **Proposed fix:** Say that 13 shares under 0.0005 were too small to draw.

### F114. Note is wrong that every consumer group has an Import share

- **Where:** tasmanian-waters
- **Evidence:** Note: Import is 'present in every consumer group'. In EcoBase model 703, groups 11 urchins, 12 mesograzers, 13 abalone, 14 macrozoobenthos herbivores and 34 small pelagic planktivores have Import 0.
- **Proposed fix:** Say which groups have imports.

### F115. Three small text faults

- **Where:** serengeti
- **Evidence:** (1) Frogs text includes bullfrogs, but the source puts bullfrogs (Hoplobatrachus, Pyxicephalus) in another group (32, not 20). (2) The python is named Python sebae; the source lists Python natalensis. (3) Trophic levels were computed on the 25 drawn nodes only, which the note does not say; on the full 86-node web they are lion 3.45 (web 3.0), jackals 4.05 (3.1), small carnivores 3.88 (3.1).
- **Proposed fix:** Correct the two names and say how the levels were computed.

### F119. The claim that Mangal's Caribbean reef webs are full of duplicates is wrong

- **Where:** ECOSYSTEMS.md L231
- **Evidence:** The row and implemented/verified/coral-reefs.md:146 say 3,766/3,874/4,105 rows shrink to 3,057/3,353/3,610 unique links and that guild 100 has 6 of 11 prey. Downloading complete pages by id gives 3,766/3,874/4,105 rows, all with different ids and all different pairs, and guild 100 has all 11 prey. The faulty count fits a download whose pages overlapped. Against the authors' own prey lists (GloBI copy) Mangal agrees on 3,478 of 3,646 (Cayman), 3,338 of 3,477 (Cuba) and 3,845 of 3,876 (Jamaica) comparable links. The other objection stands: guilds 262, 264 and 265 have no links in any of the three (256 none in Cayman and Jamaica). Script: scripts/roopnarine.py.
- **Proposed fix:** Correct the numbers and re-judge the row on the real gap (the missing shark links).

### F120. Karnataka still has a (blocked) row although the web is built

- **Where:** ECOSYSTEMS.md L313
- **Evidence:** Row L313 karnataka-arabian-sea (blocked) keeps the old refusal; row L312 and data/webs/marine/karnataka-arabian-sea.json show it was built on 2026-12-28.
- **Proposed fix:** Delete the old row or mark it as history.

### F121. The note says croakers eat 5% crabs; the paper and the web both say 10%

- **Where:** bandon-bay
- **Evidence:** licenseNote (3) says the PDF gives Sciaenidae's crab share as 0.05 and that the online table's 0.10 is misaligned; note (7) repeats 'Sciaenidae eats crabs at 0.05'. In Table 5 the value is 0.10: the column adds up to 1.00 only with 0.10, and the printed trophic level 3.25 is reproduced with it. The web link crabs>croakers is 0.10 and the croaker text says 10%.
- **Proposed fix:** Remove the claim about the misaligned online table and write 0.10 in note (7).

### F122. Seabirds node says 14 species; the table the links come from has 13

- **Where:** svalbard-metaweb
- **Evidence:** Table S3 lists 13 kinds under 'Other seabirds' (three guillemots, kittiwake, little auk, fulmar, Arctic tern, puffin, eider, shag, cormorant, gannet, razorbill). The 14 comes from Table S1, which counts regular breeders with every bird except the glaucous gull, a different grouping (it also counts 3 true seals where the web says four).
- **Proposed fix:** Write 13, or say the 14 is the study's count of breeding species.

### F124. Two claims in the descriptions contradict the paper's own numbers

- **Where:** qassinnguit-glacier-foreland
- **Evidence:** isotomid-springtails: 'roughly half of all three predators' guts' is followed by 'about a quarter in beetles'; the paper gives 50%, 44% and 25/18.8%. nebria-rufescens: 'the single most-eaten prey of the web' (87.5% of bare-soil harvestmen), but Oreoneta frigida was in 94% of spiders from vegetated patches. collinsia-holmgreni: '94% of screened individuals' should say those from vegetated patches only.
- **Proposed fix:** Correct the three sentences.

### F125. Water scavenger beetles are said to sit on the spring side; the table puts them on the river side

- **Where:** freeling-springs
- **Evidence:** The description says the source places the unknown Hydrophilidae 'on the spring side of the community split'. In Table 2 their NMDS1 score is -0.1632, the same sign as the river beetles (Berosus -0.56, Eretes -0.58); spring taxa score +0.44 to +0.65, and the text says rivers were associated with beetles.
- **Proposed fix:** Delete the sentence.

### F127. Two leaf-miner groups are said to have '0 individuals'

- **Where:** chaco-serrano-fragmentation
- **Evidence:** Transect rebuilt from raw_interaction_data.csv (Zenodo 8277940, checksum equal to the note's): nepticulid moths on climbers = 11 individuals, leaf-mining sawfly on herbs = 12. Their descriptions say '(0 individuals)', while the climber and herb descriptions correctly say 11 and 12.
- **Proposed fix:** Write 11 and 12.

### F128. The cited paper title drops a word

- **Where:** golfo-dulce
- **Evidence:** Citation says 'A trophic model for Golfo Dulce, a fjord-like tropical embayment, Costa Rica'. EcoBase model 53 and the project's own implemented/researched/costa-rica-research.md:45 give 'A pilot trophic model for Golfo Dulce...'.
- **Proposed fix:** Add 'pilot'.

### F130. Three ledger rows give wrong link counts

- **Where:** ledger L998,L1066,L1072
- **Evidence:** Recounted from the EcoBase files. L998 falkland (model 772): row says 296 diet cells; only 262 belong to eaters, the other 34 are where detritus comes from. L1072 mississippi-delta (779): row says 714; 645 belong to eaters, 69 are detritus rows. L1066 looe-key (269): row says '124 positive cells, not 125' and 16 consumers; the file has 125 cells and 17 consumers. For L900, L941 and L1069 the ledger itself warns against counting detritus rows.
- **Proposed fix:** Correct the counts so nobody later draws detritus as an animal that eats.

### F131. Terrestrial invertebrates 'eat' river biofilm and moss because of cockroaches only

- **Where:** atlantic-rainforest-streams
- **Evidence:** In 'Literature data from Cananeia.xlsx', For_Ecodiet, the three links into this 11-group node come only from Blattaria (leaf, moss, Biofilm). Ants, spiders, beetles, thrips and the rest have no food rows. The description says '3 literature-compiled links' without saying they are cockroach diets.
- **Proposed fix:** Say in the description that the three food links are for cockroaches only.

### F132. Note says diets were rescaled, but they were not

- **Where:** pearl-river-estuary
- **Evidence:** licenseNote: self-feeding shares left out 'so each node's listed diet fractions are the source's values rescaled without the diagonal'. All 136 weights are the printed Table 2 values, so diets sum below 1 (shrimps 0.927, microzoobenthos 0.920, other demersal fishes 0.945).
- **Proposed fix:** Say the printed values were kept and the totals fall below 1.

### F133. Note undercounts the links dropped by grouping

- **Where:** hwange-plankton-metaweb
- **Evidence:** licenseNote (3): 'five links that became within-pool after aggregation were dropped'. Rebuilt from tinw_a_1935612_sm3842.txt: 20 links between different species fall inside a group (for example Macrocyclops eaten by Cyclops, Trichotria eaten by Trichocerca), besides the 4 self-links.
- **Proposed fix:** Change five to 20.

### F137. Text claims the paper does not make

- **Where:** french-frigate-shoals
- **Evidence:** The note says the seabird prose on p. 5 swaps jacks and scombrids; p. 5 prints 0.10 jack and 0.02 nearshore scombrids, the same as Table 1. (The prose that does differ is reef sharks: 0.05 jack where Table 1 has small pelagics 5.) monk-seals: 'visual-census estimate of 630 individuals'; the paper gives 75,500 kg from a census and no count. monk-seals: 'one of only two predators not eaten by anything', then says tiger sharks eat it (0.08). turtles: 'Estimated density 0.10 benthic algae and 0.10 zooplankton' is garbled; the paper says 0.90 and 0.10 of the diet. birds: '160,000 birds producing an estimated peak population of 6 months residence'; the paper: peak 320,000, residence 6 months, mean 160,000.
- **Proposed fix:** Correct these five sentences.

### F138. Wrong 'largest' claims and one weight

- **Where:** eastern-bering-sea,western-bering-sea
- **Evidence:** eastern adult-pollock: '27 t/km2, the largest of any group'; Table 4 (p. 13) has copepods 55.00, infauna 46.50, large zooplankton 44.00. western adult-pollock: 'the single largest fish standing stock (15.0 t/km2)'; forage fish are 19.08 in the same table and in the web. eastern jellyfish <- flatfishes is 0.004; Table B4 gives halibut 0.001 + turbot 0.001 + arrowtooth 0.001 + small flatfish 0.004 = 0.007.
- **Proposed fix:** Say 'largest of any single fish species'; set the jellyfish weight to 0.007.

### F139. Two descriptions contradict the appendix

- **Where:** scotch-broom-silwood
- **Evidence:** concealed-pod-feeders: 'none of the 60 predator species attacks the two Apion/Bruchidius beetles'; row 103 (Anystis baccarum, a mite) lists prey 2 = Bruchidius ater, and the web itself draws pod feeders -> other arthropod predators. broom-birds: 'All five eat aphids/psyllids'; row 130 (Parus major) lists only 94, 18 and 19 (beetles).
- **Proposed fix:** Change to 'only one mite attacks Bruchidius' and 'four of the five eat aphids or psyllids'.

### F140. Small slips against the paper's tables

- **Where:** culbin-sands-lagoon
- **Evidence:** harpacticoids: 'most important prey by volume for five of the lagoon's fish'; Table 2 has them first for four (90, 85, 80 and 40%), and they are 10-15% elsewhere. eurydice-pulchra: '5% of brown shrimp stomach volume'; Table 2 prints 5% for all 'others' together. Table 3 lists unidentified nemerteans as 12.13% of brown shrimp prey by number (43.33% of stomachs); the web leaves them out without saying so.
- **Proposed fix:** Fix the two sentences and add the nemertean omission to the note.

### F143. Small slips against the papers

- **Where:** high-himalaya-aeolian,gom-seep-macrobenthos,gulf-of-california-islands
- **Evidence:** high-himalaya: two passages in quotation marks are reworded ('living on the bare rubble ... surviving'; the article prints 'could live on the bare rubble ... surviving'; 'is supplied by air-borne nutrients' starts the quote before the article's 'life is supplied'). gom-seep note: AC601 depth '~2,384-2,391 m'; Table 3.1 has one core, 2,391 m. gulf-of-california nesting-seabirds: western grebe is listed in the 1996 paper (p. 403) only among beached carcasses, not among the colony birds on p. 405.
- **Proposed fix:** Quote exactly; use 2,391 m; move western grebe out of the nesting list.

### F145. Two small slips about Figure 2

- **Where:** jiron-dog-carrion
- **Evidence:** ants: 'draws at two levels with dashed lines'; only the arrow to the carcass is dashed, the one to the fly larvae is solid. The paper's text (p. 163) also lists chilopods (centipedes) among the predators; they are not in the figure and the note does not say they were left out.
- **Proposed fix:** Correct the ants text and add a sentence on chilopods.

### F146. More small name and wording slips

- **Where:** santa-barbara-kelp-forest,bandon-bay,mont-saint-michel-bay,rio-de-la-plata,tapong-bay-lagoon-ecopath
- **Evidence:** santa-barbara sea-stars: 'pink sea star (P. giganteus), purple sea star (P. brevispinus)'; iNaturalist gives Giant Sea Star and Giant Pink Sea Star (the atlas's own Del Mar web also calls brevispinus the pink one). bandon-bay ponyfish: 'six ... leiognathid fishes' includes Pentaprion longimanus, the longfin silverbiddy, a mojarra (Gerreidae). mont-saint-michel carnivorous-macrobenthos: 'largest wild consumer biomass in the bay (13.6 t/km2)'; slipper limpets are 91.1 in the same web and are not farmed. rio-de-la-plata: 'Narrowmose smoothhound', twice, should be 'narrownose'. tapong detritus: '15 of the 15 animal groups eat it'.
- **Proposed fix:** Correct the names; say 'after the invasive slipper limpet'; write 'all 15'.

### F147. Dead matter is described as 'released from predation' and likely to 'increase'

- **Where:** packages/cascade/src/cascade.ts:154
- **Evidence:** Removing each node of every web in turn gives this sentence for detritus, carrion or leaf litter in 2,342 cases. A dead pool is not preyed on.
- **Proposed fix:** Use a separate sentence for non-living nodes, for example 'less of it would be eaten'.
