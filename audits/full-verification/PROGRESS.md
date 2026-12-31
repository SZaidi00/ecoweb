# Full verification: progress

Audited commit: `2affd5690c8ec0a603178833f57537d1cc3318ea` (main). Branch: `audit/full-verification`. Regenerate with `python3 audits/full-verification/scripts/progress.py`.

- **PASS / NEEDS FIXES / FAIL**: fully checked.
- **UNVERIFIED**: the source could not be opened; the note names the file needed.
- **PARTIAL**: some checks done, not all. Not finished.
- **DEFERRED**: waiting for the owner to approve site access. Still to be done, not skipped.

| Section | Items | PASS | NEEDS FIXES | FAIL | UNVERIFIED | PARTIAL | DEFERRED | not started |
|---|---|---|---|---|---|---|---|---|
| A. Web: source links and weights rebuilt | 250 | 121 | 11 | 10 | 2 | 71 | 1 | 34 |
| A. Web: citations and DOIs | 250 | 188 | 6 | 1 | 0 | 55 | 0 | 0 |
| A. Web: nodes, text, place and badge | 250 | 68 | 122 | 0 | 0 | 60 | 0 | 0 |
| B1. Species pages joining more than one web | 605 | 597 | 7 | 1 | 0 | 0 | 0 | 0 |
| B2. About page sources | 250 | 149 | 16 | 1 | 0 | 84 | 0 | 0 |
| B4-B6. Documents | 388 | 200 | 188 | 0 | 0 | 0 | 0 | 0 |
| B8. Code and config files | 96 | 82 | 14 | 0 | 0 | 0 | 0 | 0 |
| B3, B7, B9. Commands and rules | 11 | 9 | 2 | 0 | 0 | 0 | 0 | 0 |
| B10. App views | 257 | 254 | 2 | 1 | 0 | 0 | 0 | 0 |
| [B1. Species pages for a single web](PROGRESS-species.md) | 3130 | 2827 | 28 | 0 | 0 | 275 | 0 | 0 |
| [B4. Ledger rows](PROGRESS-ledger.md) | 941 | 243 | 27 | 0 | 0 | 671 | 0 | 0 |
| **Total** | 6428 | 4738 | 423 | 14 | 2 | 1216 | 1 | 34 |

See [FINDINGS.md](FINDINGS.md) for every finding.

## A. Web: source links and weights rebuilt (250)

| Item | File or detail | Status | Note |
|---|---|---|---|
| australian-brown-web | data/webs/desert/australian-brown-web.json | PARTIAL | Herbivore densities match Table S1; fauna_data.csv is on Dryad (403) and paper text is closed |
| chihuahuan-rabbit-carrion | data/webs/desert/chihuahuan-rabbit-carrion.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| freeling-springs | data/webs/desert/freeling-springs.json | not started |  |
| gulf-of-california-islands | data/webs/desert/gulf-of-california-islands.json | DEFERRED | The 1995 article is only a page scan on PMC and the 1996 article's open copy is at ib.berkeley.edu, which this session cannot reach |
| namib-fog-oasis | data/webs/desert/namib-fog-oasis.json | PARTIAL | Taxa match supplement Appendix 1; diet Tables 2-4 are on nature.com (blocked) |
| aiguillon-cove | data/webs/estuary/aiguillon-cove.json | not started |  |
| apalachicola-bay-ewe | data/webs/estuary/apalachicola-bay-ewe.json | PASS | 197/197 links equal the pooled supplement table (supp2.py) |
| bahia-falsa-san-quintin-parasite-web | data/webs/estuary/bahia-falsa-san-quintin-parasite-web.json | not started |  |
| bahia-malaga | data/webs/estuary/bahia-malaga.json | PARTIAL | Web diets return all 17 trophic levels printed in the journal supplement; main-text Table 3 itself (link.springer.com/article/10.1007/s10750-017-3300-6/tables/3) needs idp.springer.com |
| bamboung | data/webs/estuary/bamboung.json | PASS | 205 links rebuilt from Annexe 5; only the 2 disclosed trace links undrawn |
| bandon-bay | data/webs/estuary/bandon-bay.json | not started |  |
| barnegat-bay-ewe | data/webs/estuary/barnegat-bay-ewe.json | PARTIAL | 92 of 102 links equal the finished model (EcoBase 728); amphipods, blue crab and clams use the report's starting diets. The report (hdl.handle.net/10929/106907) still to be opened |
| brouage-mudflat | data/webs/estuary/brouage-mudflat.json | PASS | all shares recomputed from Table 6 flows; 0 differences |
| caete-mangrove-estuary | data/webs/estuary/caete-mangrove-estuary.json | PASS | 71 of 71 links, biomasses and levels equal EcoBase model 189 |
| cape-ann-tidal-inlet-webs | data/webs/estuary/cape-ann-tidal-inlet-webs.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| carpinteria-salt-marsh-parasite-web | data/webs/estuary/carpinteria-salt-marsh-parasite-web.json | not started |  |
| carretas-pereyra | data/webs/estuary/carretas-pereyra.json | PASS | 134/134 links equal Supplementary Table 2 (chiapas.py); badge is a separate finding |
| celestun-lagoon | data/webs/estuary/celestun-lagoon.json | FAIL | 2 printed links missing and the note explains the gap wrongly (Table 2 p.241) |
| chantuto-panzacola | data/webs/estuary/chantuto-panzacola.json | FAIL | 2 links missing, 2 not in the source, 1 weight wrong; note blames the source for the web's own column slips (chiapas.py) |
| chesapeake-bay | data/webs/estuary/chesapeake-bay.json | PASS | 47 of 47 links rebuilt from the SCOR flow file, 0 differences; levels and biomass match |
| coorong-south-lagoon | data/webs/estuary/coorong-south-lagoon.json | PASS | 151 links rebuilt from Appendix C at 6 decimals; 0 differences; TLs and biomass match Table 4 |
| crystal-river-power-plant-web | data/webs/estuary/crystal-river-power-plant-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| ebrie-lagoon-ecopath | data/webs/estuary/ebrie-lagoon-ecopath.json | PASS | 194/194 links equal Tables 1 and 3 of the open manuscript (lagoons.py) |
| elkhorn-slough-macginitie-web | data/webs/estuary/elkhorn-slough-macginitie-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| florida-bay-ewe | data/webs/estuary/florida-bay-ewe.json | PASS | 148/148 links equal Table 6.3 scaled to 100%; 271 non-zero entries; trophic levels return Table 6.9 (florida_bay.py) |
| gazi-bay | data/webs/estuary/gazi-bay.json | not started |  |
| gironde-estuary | data/webs/estuary/gironde-estuary.json | PASS | 67 links rebuilt from Table 3; 0 differences |
| golfo-dulce | data/webs/estuary/golfo-dulce.json | NEEDS FIXES | 107 of 110 links agree with EcoBase model 53; 1 link probably wrong and 2 missing. The paper's Table 3 page (revistas.ucr.ac.cr) still has to be opened |
| gulf-of-nicoya | data/webs/estuary/gulf-of-nicoya.json | PASS | 113/113 links equal Wolff 2006 Table 1 (118 cells, every column adds to 1.00) (caete.py) |
| huizache-caimanero | data/webs/estuary/huizache-caimanero.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| knysna-estuary-web | data/webs/estuary/knysna-estuary-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| long-island-ddt-estuary-web | data/webs/estuary/long-island-ddt-estuary-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| mae-klong-estuary | data/webs/estuary/mae-klong-estuary.json | not started |  |
| mandinga-lagoon | data/webs/estuary/mandinga-lagoon.json | PASS | 71 links + TLs + biomass match Table 2 p.196 and Table 1 page image; badge see findings |
| mondego-benthic | data/webs/estuary/mondego-benthic.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| mont-saint-michel-bay | data/webs/estuary/mont-saint-michel-bay.json | PASS | 59/59 links equal Table 3 (humboldt_msm.py) |
| narragansett-bay | data/webs/estuary/narragansett-bay.json | PASS | 2018 block of Table 2 compared cell by cell by eye; 0 differences |
| nokoue-lagoon-ecopath | data/webs/estuary/nokoue-lagoon-ecopath.json | PASS | 181/181 links equal Tables 2 and 4 of the open manuscript (lagoons.py) |
| otago-harbour-intertidal | data/webs/estuary/otago-harbour-intertidal.json | not started |  |
| pamlico-oligohaline-web | data/webs/estuary/pamlico-oligohaline-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| pearl-river-estuary | data/webs/estuary/pearl-river-estuary.json | not started |  |
| port-phillip-bay | data/webs/estuary/port-phillip-bay.json | PASS | 164 of 164 links rebuilt from EcoBase model 431 with 0 differences; biomasses and official levels match |
| rio-de-la-plata | data/webs/estuary/rio-de-la-plata.json | FAIL | Table 2A read from the page picture: shrimps->adult weakfish 0.171 drawn as zooplankton; 3 links not in source, 2 missing, 2 more wrong weights (rio_plata.py) |
| san-simon-bay | data/webs/estuary/san-simon-bay.json | PARTIAL | 40 of 43 links are in the Mangal copy (net 1567); the other 3 are the ones the note says Mangal omits. Table 3 itself needs the accepted manuscript at digital.csic.es handle 10261/44477 (blocked) |
| sapelo-salt-marsh-web | data/webs/estuary/sapelo-salt-marsh-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| seine-southern-channel | data/webs/estuary/seine-southern-channel.json | PASS | 64/64 links equal Table 2; trophic levels and biomasses equal the Fosse Sud columns (laytxt.py) |
| sirinhaem-estuary | data/webs/estuary/sirinhaem-estuary.json | PASS | 149/149 printed Table 5 cells match; the web's 5 further links are EcoBase traces <=0.0005, disclosed (wide.py) |
| st-marks-seagrass-web | data/webs/estuary/st-marks-seagrass-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| tapong-bay-lagoon-ecopath | data/webs/estuary/tapong-bay-lagoon-ecopath.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| terminos-seagrass-mangrove | data/webs/estuary/terminos-seagrass-mangrove.json | PASS | 70 links rebuilt from Table 2 p.249; 0 differences; TLs match Table 1 |
| xinhuwei-estuary-dolphin-ecopath | data/webs/estuary/xinhuwei-estuary-dolphin-ecopath.json | PASS | 78 links and weights rebuilt from Table S4: 0 differences. |
| yellow-river-estuary | data/webs/estuary/yellow-river-estuary.json | PASS | 90 links rebuilt from Table 2 p.151; 0 differences |
| ythan-estuary | data/webs/estuary/ythan-estuary.json | NEEDS FIXES | 127/127 links and trophic levels match GATEWAy's copy; the web read cheddar. Low text findings |
| zuari-estuary-ecopath | data/webs/estuary/zuari-estuary-ecopath.json | PASS | 148/148 weights and all trophic levels equal Tables 2 and 4 (zuari.py) |
| atlantic-rainforest-streams | data/webs/freshwater/atlantic-rainforest-streams.json | not started |  |
| bridge-brook-lake | data/webs/freshwater/bridge-brook-lake.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| broadstone-stream | data/webs/freshwater/broadstone-stream.json | PASS | 86 of 86 links rebuilt from cheddar pHWebs Broadstone (178 rows, 6 self-links); file SHA-256 equals the one in the note; both poolings are lossless |
| chassahowitzka-spring-river-ecopath | data/webs/freshwater/chassahowitzka-spring-river-ecopath.json | PASS | 132 links and weights rebuilt from Table 4: 0 differences. |
| danjiangkou-reservoir | data/webs/freshwater/danjiangkou-reservoir.json | not started |  |
| deep-creek-desert-stream | data/webs/freshwater/deep-creek-desert-stream.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| duffin-creek-seasonal-webs | data/webs/freshwater/duffin-creek-seasonal-webs.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| es-george-amphibian-pond-web | data/webs/freshwater/es-george-amphibian-pond-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| gatun-lake-pre-invasion | data/webs/freshwater/gatun-lake-pre-invasion.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| great-slave-lake | data/webs/freshwater/great-slave-lake.json | PASS | 77/77 weights and all trophic levels equal Tables 2-3 (great_slave.py) |
| gredos-alpine-lakes | data/webs/freshwater/gredos-alpine-lakes.json | PASS | 108 links rebuilt from S3 (534 links) + corrected S1 names; self 3, within 2; TLs and counts match |
| hardknott-gill-acid-stream-web | data/webs/freshwater/hardknott-gill-acid-stream-web.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| hengill-stream-webs | data/webs/freshwater/hengill-stream-webs.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| itaipu-reservoir | data/webs/freshwater/itaipu-reservoir.json | not started |  |
| ivishak-spring-stream | data/webs/freshwater/ivishak-spring-stream.json | PARTIAL | 48/48 links equal Mangal network 1526; the paper itself is behind a paywall |
| kentucky-springbrook-web | data/webs/freshwater/kentucky-springbrook-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| laguna-de-bay-fishpen-ecopath | data/webs/freshwater/laguna-de-bay-fishpen-ecopath.json | PASS | 52 links checked against Table 3 p.79 and Fig. 4 p.82; column-shift correction confirmed from flows |
| lake-chad | data/webs/freshwater/lake-chad.json | PASS | 68/68 links equal my own reading of Table 2 (iclarm.py) |
| lake-constance-pelagic | data/webs/freshwater/lake-constance-pelagic.json | PASS | 107/107 links equal the FRED 1135 table (constance.py) |
| lake-hayq | data/webs/freshwater/lake-hayq.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| lake-malawi-rocky-shore | data/webs/freshwater/lake-malawi-rocky-shore.json | PARTIAL | 68/68 links equal Mangal network 1466; the one left out is disclosed; the paper itself is behind a paywall |
| lake-malawi | data/webs/freshwater/lake-malawi.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| lake-ontario-offshore-web | data/webs/freshwater/lake-ontario-offshore-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| lake-qiandaohu | data/webs/freshwater/lake-qiandaohu.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| lake-texoma-cove-web | data/webs/freshwater/lake-texoma-cove-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| lake-trichonis-ecopath | data/webs/freshwater/lake-trichonis-ecopath.json | not started |  |
| lake-victoria | data/webs/freshwater/lake-victoria.json | PASS | 96/96 links equal my own reading of Table 2, 1985-86 rows (iclarm.py) |
| lake-vortsjarv | data/webs/freshwater/lake-vortsjarv.json | not started |  |
| lerderderg-intermittent-stream | data/webs/freshwater/lerderderg-intermittent-stream.json | PARTIAL | 50/50 links equal Mangal network 1089; the paper itself is behind a paywall |
| linesville-creek-web | data/webs/freshwater/linesville-creek-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| little-rock-lake | data/webs/freshwater/little-rock-lake.json | FAIL | Names and links in the source file are misaligned; see the Critical finding |
| llanos-stream-fish-webs | data/webs/freshwater/llanos-stream-fish-webs.json | not started |  |
| maine-forest-stream-web | data/webs/freshwater/maine-forest-stream-web.json | PASS | 100 of 100 pooled links, all pool counts and levels rebuilt from GlobalWeb web 215; Web of Life copy has the same 343 links |
| mill-stream-chalk-web | data/webs/freshwater/mill-stream-chalk-web.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| minneriya-reservoir-fish-web | data/webs/freshwater/minneriya-reservoir-fish-web.json | PASS | 89 weights rebuilt from Table 3 (28 species); 0 differences; TLs, counts, Ti note all reproduce |
| mulgrave-river | data/webs/freshwater/mulgrave-river.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| nz-pine-harvest-stream-webs | data/webs/freshwater/nz-pine-harvest-stream-webs.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| nz-stream-webs | data/webs/freshwater/nz-stream-webs.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| ovre-heimdalsvatn | data/webs/freshwater/ovre-heimdalsvatn.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| peri-lake-coastal-web | data/webs/freshwater/peri-lake-coastal-web.json | not started |  |
| potreirinho-creek | data/webs/freshwater/potreirinho-creek.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| rheidol-stream-web | data/webs/freshwater/rheidol-stream-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| river-cam-fish-web | data/webs/freshwater/river-cam-fish-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| sitios-novos-reservoir | data/webs/freshwater/sitios-novos-reservoir.json | PASS | 122 of 122 links rebuilt from EcoBase model 744 with 0 differences; biomasses and official levels match |
| skipwith-pond | data/webs/freshwater/skipwith-pond.json | PASS | 158 of 158 pooled links and the 195/185 evidence split rebuilt from GlobalWeb web 351 |
| tapajos-river | data/webs/freshwater/tapajos-river.json | PASS | 154/154 links equal the pooled supplement table (supp2.py) |
| tuesday-lake | data/webs/freshwater/tuesday-lake.json | NEEDS FIXES | 50/50 links match GATEWAy Tuesday Lake 1984; location wrong; trophic levels follow no stated method |
| upper-mississippi-dam19-web | data/webs/freshwater/upper-mississippi-dam19-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| upper-peirce-reservoir | data/webs/freshwater/upper-peirce-reservoir.json | not started |  |
| vilas-temporary-pond-webs | data/webs/freshwater/vilas-temporary-pond-webs.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| welsh-dee-tributaries-web | data/webs/freshwater/welsh-dee-tributaries-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| yellowstone-thermal-spring | data/webs/freshwater/yellowstone-thermal-spring.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| yorkshire-streams-percival-web | data/webs/freshwater/yorkshire-streams-percival-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| azerbaijan-tetrapod-mosaic | data/webs/grassland/azerbaijan-tetrapod-mosaic.json | PARTIAL | 431 species confirmed; 147 of 150 guild links are in TETRA-EU 1.0. The matrix actually used (Zenodo 5759911, data-empirical-nar.zip) still has to be opened; Zenodo is refusing this server |
| ex-arable-heathland-succession | data/webs/grassland/ex-arable-heathland-succession.json | PASS | 53 links in Fig.1 p.254 all match; 21 biomasses match Table 1 |
| ithaca-dung-insect-web | data/webs/grassland/ithaca-dung-insect-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| magellanic-rabbit-steppe | data/webs/grassland/magellanic-rabbit-steppe.json | FAIL | Table 1S rebuilt: 70 non-plant links match, 2 fox links not in source |
| schiermonnikoog-soil-succession | data/webs/grassland/schiermonnikoog-soil-succession.json | PASS | 36 links equal Added Table 2 for the groups present in the authors' dataset file (soil.py) |
| scotch-broom-silwood | data/webs/grassland/scotch-broom-silwood.json | not started |  |
| serengeti | data/webs/grassland/serengeti.json | PASS | Transcription has 86 nodes and 547 links as published; 65 of 65 drawn links match, 0 missing or extra |
| shortgrass-prairie | data/webs/grassland/shortgrass-prairie.json | PARTIAL | 38 links match Olff 2009 Fig 5a; Hunt 1987 and van Altena Table A1 (biomass) not opened |
| aleutian-islands-1963 | data/webs/marine/aleutian-islands-1963.json | PASS | 179 of 179 links rebuilt from EcoBase model 252 with 0 differences; biomasses and official levels match |
| angola-shelf | data/webs/marine/angola-shelf.json | PARTIAL | 116/116 links equal the open Web of Life copy FW_003 (127 cells); the paper itself (scientiamarina.revistas.csic.es) still to be opened |
| azores-open-ocean-ewe | data/webs/marine/azores-open-ocean-ewe.json | NEEDS FIXES | Draft diets in Data Sheet 1 are transcribed correctly, but the finished table (Supp. Table 1) is open and differs: 12 links missing, 5 extra, 25 weights off (azores.py) |
| baffin-bay | data/webs/marine/baffin-bay.json | PASS | 127 of 127 links agree with the authors' model (EcoBase 763) within printed rounding; 4 shares of 0.005 or less print as 0 in the report |
| baltic-sea | data/webs/marine/baltic-sea.json | NEEDS FIXES | 48 links rebuilt from Table S2: weights match; 2 undisclosed tiny omissions. |
| banc-darguin | data/webs/marine/banc-darguin.json | NEEDS FIXES | 188 links rebuilt from Table S2: weights match within 0.0026; 10 undisclosed tiny omissions. |
| barents-sea | data/webs/marine/barents-sea.json | NEEDS FIXES | 146 of 147 links agree with the authors' 1995 model (EcoBase 64); cod is probably missing saithe. Table 4 of CEFAS report 117 still to be opened |
| barra-del-chuy-sandy-beach-ecopath | data/webs/marine/barra-del-chuy-sandy-beach-ecopath.json | PASS | 59/59 links equal Table S4, balanced model (dl_misc.py) |
| beaufort-sea | data/webs/marine/beaufort-sea.json | not started |  |
| bolinao-reef-flat-ecopath | data/webs/marine/bolinao-reef-flat-ecopath.json | PASS | 98/98 links equal my own tracing of Fig. 2; inflows add to the printed totals (detritus line moved to moray eels is disclosed) |
| burgess-shale-web | data/webs/marine/burgess-shale-web.json | PASS | 72 links rebuilt from Table S7 (771 links); self 5, within 12; TLs match |
| cape-flattery-intertidal-web | data/webs/marine/cape-flattery-intertidal-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| cape-sandy-beach-web | data/webs/marine/cape-sandy-beach-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| cape-verde-shelf-ecopath | data/webs/marine/cape-verde-shelf-ecopath.json | PASS | 160 links rebuilt from Table 4; 0 differences |
| ceara-tide-pool-gjbp1 | data/webs/marine/ceara-tide-pool-gjbp1.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| celtic-sea-shelf | data/webs/marine/celtic-sea-shelf.json | FAIL | 73 of 230 weights and 15 links differ from paper Table B2; built from another version (EcoBase 754, blocked here) |
| chatham-rise | data/webs/marine/chatham-rise.json | not started |  |
| chengjiang-shale-web | data/webs/marine/chengjiang-shale-web.json | PASS | 65 links rebuilt from Table S6 (559 links); self 20, within 60; TLs reproduce with the disclosed Table S8 fix |
| danajon-reef | data/webs/marine/danajon-reef.json | PASS | 208 of 208 links rebuilt from EcoBase model 711 with 0 differences; biomasses and official levels match |
| del-mar-kelp-bed-web | data/webs/marine/del-mar-kelp-bed-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| east-bass-strait | data/webs/marine/east-bass-strait.json | PARTIAL | Same groups as EcoBase 406, but that is the 2009 re-balanced version (squid, zooplankton and others changed), as the note says. FRDC report 2002-028 needed |
| east-scotia-ridge-vents | data/webs/marine/east-scotia-ridge-vents.json | NEEDS FIXES | 12 links supported by Reid 2013/Marsh 2012; isotope figures match Table 3; densities and sightings belong to field E9, not E2 |
| eastern-bering-sea | data/webs/marine/eastern-bering-sea.json | UNVERIFIED | EcoBase 183 is a coarser 25-group version, so no cell check. NOAA TM NMFS-AFSC-130 Table B4 needed |
| eastern-chukchi-sea | data/webs/marine/eastern-chukchi-sea.json | not started |  |
| eastern-scotian-shelf-1980 | data/webs/marine/eastern-scotian-shelf-1980.json | PASS | 245 of 245 links rebuilt from EcoBase model 40 with 0 differences; biomasses and official levels match |
| eastern-tropical-pacific-tuna-ecopath | data/webs/marine/eastern-tropical-pacific-tuna-ecopath.json | PASS | 170 links rebuilt from Table 3a; the 5 misplaced printed cells confirmed on the page and disclosed; 0 differences |
| eritrea-reef-ecopath | data/webs/marine/eritrea-reef-ecopath.json | PASS | 138/138 links equal Table 2 (laytxt.py); all columns add to 1.00 |
| falkland-shelf-squid-ewe | data/webs/marine/falkland-shelf-squid-ewe.json | NEEDS FIXES | 157 links and weights rebuilt exactly from Table S2 csv + Table 4; 1 disclosed tiny omission; 'Diet by weight' wording wrong |
| faroe-shelf-ecopath | data/webs/marine/faroe-shelf-ecopath.json | PASS | 119/119 links equal Table 2 (laytxt.py) |
| french-frigate-shoals | data/webs/marine/french-frigate-shoals.json | not started |  |
| gom-seep-macrobenthos | data/webs/marine/gom-seep-macrobenthos.json | not started |  |
| guaymas-seep-clam-bed | data/webs/marine/guaymas-seep-clam-bed.json | PASS | 18 links match Table 4 and p. text for S_VesA; every isotope figure matches S1 Table |
| gulf-of-corinth-ecopath | data/webs/marine/gulf-of-corinth-ecopath.json | PASS | 183/183 links equal Table S2 pooled (greek.py) |
| gulf-of-gabes-ecopath | data/webs/marine/gulf-of-gabes-ecopath.json | PASS | 157/157 links equal the pooled supplement table (supp2.py) |
| gulf-of-maine-1977-ecopath | data/webs/marine/gulf-of-maine-1977-ecopath.json | PASS | 142 links rebuilt from Tables 2-41 and text diets; weighted pools recomputed |
| gulf-of-thailand | data/webs/marine/gulf-of-thailand.json | PASS | 112 of 112 links rebuilt from EcoBase model 412 with 0 differences; biomasses and official levels match |
| hauraki-gulf | data/webs/marine/hauraki-gulf.json | PASS | 119 weighted + 13 trace links rebuilt from Table A10; 0 differences |
| hudson-bay | data/webs/marine/hudson-bay.json | PASS | 182/182 links equal the percentages printed in supplement S.1 (hudson.py) |
| icelandic-waters-ecopath | data/webs/marine/icelandic-waters-ecopath.json | PASS | 204 links rebuilt from Tables 30-32; 0 differences; 10 rounded-away shares disclosed |
| independencia-bay-enso-ewe | data/webs/marine/independencia-bay-enso-ewe.json | PASS | 73/73 links equal Table 4 (1996) of the free AWI copy (taylor.py) |
| java-sea | data/webs/marine/java-sea.json | PASS | 174 links rebuilt from Table 3 p.306; 0 differences; misprint handling and trace cells disclosed |
| karnataka-arabian-sea | data/webs/marine/karnataka-arabian-sea.json | PASS | Typed from the scanned Table 3; the disclosed column repair makes every column sum to 1 and returns every printed trophic level (karnataka.py) |
| kerguelen-plateau | data/webs/marine/kerguelen-plateau.json | PASS | 134 links/weights rebuilt exactly from Data Sheet 1 Tables A1/A2 |
| kzn-bight-thukela-ecopath | data/webs/marine/kzn-bight-thukela-ecopath.json | PASS | 141 links and weights rebuilt from S3 Table: 0 differences. |
| lesser-antilles-pelagic-ecopath | data/webs/marine/lesser-antilles-pelagic-ecopath.json | PASS | 171 links rebuilt from Table 3; 0 weight differences; one 0.004% share dropped without saying so |
| leyte-gulf-reef-ecopath | data/webs/marine/leyte-gulf-reef-ecopath.json | PASS | 96/96 links equal Table 2 (laytxt.py) |
| lough-hyne | data/webs/marine/lough-hyne.json | FAIL | All 183 links reproduced only if an amphipod is counted as zooplankton; see findings |
| madeira-oceanic-ewe | data/webs/marine/madeira-oceanic-ewe.json | PASS | 136/136 links equal the pooled supplement table (supp2.py) |
| madeira-tidepool-webs | data/webs/marine/madeira-tidepool-webs.json | PASS | Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py) |
| maputo-tide-pool-webs | data/webs/marine/maputo-tide-pool-webs.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| monterey-rocky-intertidal-webs | data/webs/marine/monterey-rocky-intertidal-webs.json | PASS | 52 links rebuilt from Mangal 1514 + 8 disclosed additions, checked against Fig. 70 and pp. 70, 72, 126, 132-134 |
| moreton-bay | data/webs/marine/moreton-bay.json | PASS | 51 of 51 links rebuilt from EcoBase model 730 with 0 differences; biomasses and official levels match |
| ne-venezuela-shelf-ecopath | data/webs/marine/ne-venezuela-shelf-ecopath.json | PASS | 61 links match Table 4 p.292 page image cell by cell |
| newfoundland-labrador-shelf-1985 | data/webs/marine/newfoundland-labrador-shelf-1985.json | PASS | 189 of 189 links rebuilt from EcoBase model 655 with 0 differences; biomasses and official levels match |
| north-sea-1981-ecopath | data/webs/marine/north-sea-1981-ecopath.json | PASS | 103 links rebuilt from Table 2 and Appendix 1; 0 differences |
| north-west-shelf | data/webs/marine/north-west-shelf.json | PASS | 182 links rebuilt from Table 4.5.1; 0 differences; TLs and biomass match Table 7.2.1 |
| northern-benguela | data/webs/marine/northern-benguela.json | PASS | 148 of 148 links equal EcoBase model 115; 13 shares of 0.00025 or less not drawn |
| northern-california-current-webs | data/webs/marine/northern-california-current-webs.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| northern-gulf-st-lawrence-1985 | data/webs/marine/northern-gulf-st-lawrence-1985.json | PASS | 177 of 177 links rebuilt from EcoBase model 116 with 0 differences; biomasses and official levels match |
| northern-humboldt-enso-ewe | data/webs/marine/northern-humboldt-enso-ewe.json | PASS | 110/110 links equal pooled La Nina rows of Table 3 (humboldt_msm.py) |
| northern-oman-sea | data/webs/marine/northern-oman-sea.json | PARTIAL | internal contradiction found (finding logged); Table 3 at jifro.ir/article-1-4312-en.pdf still needed |
| northern-south-china-sea-1970 | data/webs/marine/northern-south-china-sea-1970.json | PASS | 225 of 225 links rebuilt from EcoBase model 410 with 0 differences; biomasses and official levels match |
| oregon-washington-upwelling-pelagic-web | data/webs/marine/oregon-washington-upwelling-pelagic-web.json | PASS | 88 links and weights compared with Table 5 on the page image (p. 111): 0 differences. |
| pacific-upwelling-plankton-web | data/webs/marine/pacific-upwelling-plankton-web.json | PARTIAL | 44/44 links equal Mangal network 1284; the paper itself is behind a paywall |
| pagasitikos-gulf-ecopath | data/webs/marine/pagasitikos-gulf-ecopath.json | PASS | 168 links/weights rebuilt from Table A3; the one-row repair of 2 columns confirmed (gives printed TLs 2.31, 4.46) |
| plymouth-rockpool-webs | data/webs/marine/plymouth-rockpool-webs.json | PASS | Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py) |
| portuguese-continental-shelf | data/webs/marine/portuguese-continental-shelf.json | PASS | 175/175 links equal Table S2 pooled by B×Q/B (portugal.py); TLs match Table 3 |
| portuguese-tide-pools | data/webs/marine/portuguese-tide-pools.json | PASS | Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py) |
| potter-cove | data/webs/marine/potter-cove.json | PARTIAL | All 64 links are in the authors' later 648-link list (GitHub lsaravia/multiweb), so none is invented. Whether any link of the 2018 file is missing needs Appendix_A.xlsx (figshare 4498715) |
| prince-william-sound | data/webs/marine/prince-william-sound.json | PASS | 58 of 58 links rebuilt from the SCOR file, 0 differences; levels are the report's own (not recomputed exactly because self-feeding is left out) |
| rocas-atoll-reef | data/webs/marine/rocas-atoll-reef.json | PASS | 111 of 111 links rebuilt from EcoBase model 758 with 0 differences; biomasses and official levels match |
| ross-sea-shelf-web | data/webs/marine/ross-sea-shelf-web.json | PARTIAL | 38 links = Mangal 930 (44) after pooling; Fig. 5 of Smith 2007 not opened (image host blocked) |
| san-diego-sand-bottom-web | data/webs/marine/san-diego-sand-bottom-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| san-jorge-gulf | data/webs/marine/san-jorge-gulf.json | PASS | 165 taxa to 22 groups: 139 of 139 pooled links and shares match; the 3 omitted ones are below 0.0005 as stated |
| sanak-intertidal | data/webs/marine/sanak-intertidal.json | PASS | 238/238 pooled links and all 25 TLs reproduced from the Netzschleuder copy, 235 groups/1804 links (sanak.py) |
| santa-barbara-kelp-forest | data/webs/marine/santa-barbara-kelp-forest.json | PASS | All 1,098 nodes and 21,956 links parsed; 194 of 194 pooled links, all pool counts, levels and the 1,585 local rows reproduce |
| sao-paulo-tide-pool-cgp3 | data/webs/marine/sao-paulo-tide-pool-cgp3.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| sao-paulo-tide-pool-pgubp3 | data/webs/marine/sao-paulo-tide-pool-pgubp3.json | NEEDS FIXES | Every link matches GATEWAy PGUBP3; one Low text finding |
| sechura-bay-enso-ewe | data/webs/marine/sechura-bay-enso-ewe.json | PASS | 75/75 links equal Table 4 (1996) of the free AWI copy (taylor.py) |
| sene-gambian-shelf | data/webs/marine/sene-gambian-shelf.json | PASS | All 58 links are in the authors' model (EcoBase 133); 54 weights equal. In the other 4, EcoBase moves 0.025 to 0.10 to discards; the paper's printed levels (3.8, 3.4, 3.3, 3.3) fit the web's values |
| south-georgia-krill-foodweb | data/webs/marine/south-georgia-krill-foodweb.json | PASS | 121/121 links equal pooled Tables 4a-4b, base model (south_georgia.py); 2 traces of 0.00002 left out, disclosed |
| southern-benguela | data/webs/marine/southern-benguela.json | NEEDS FIXES | 161 weights match Table S4; 8 tiny links dropped without saying so; seabird TL too low |
| southern-scotia-sea-web | data/webs/marine/southern-scotia-sea-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| st-lawrence-tide-pool-pp2i3 | data/webs/marine/st-lawrence-tide-pool-pp2i3.json | PASS | Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py) |
| strait-of-georgia-orca-salmon-ecopath | data/webs/marine/strait-of-georgia-orca-salmon-ecopath.json | PASS | 142 links rebuilt from Table 2; 0 differences |
| taputeranga-reef | data/webs/marine/taputeranga-reef.json | PASS | 72 links + 5 self-loops match Table 2 page image cell by cell |
| tasmanian-seamounts | data/webs/marine/tasmanian-seamounts.json | PASS | 110 of 110 links rebuilt from EcoBase model 407 with 0 differences; biomasses and official levels match |
| tasmanian-waters | data/webs/marine/tasmanian-waters.json | PASS | 144 of 144 links rebuilt from EcoBase model 703 with 0 differences; biomasses and official levels match |
| thermaikos-gulf-ecopath | data/webs/marine/thermaikos-gulf-ecopath.json | PASS | 169/169 links equal Table A3 pooled by B×Q/B; the 22 undrawn grey-cell links in the note confirmed from the page image (greek.py, grey.py) |
| torch-bay-intertidal-web | data/webs/marine/torch-bay-intertidal-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| tropical-epipelagic-parin-web | data/webs/marine/tropical-epipelagic-parin-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| uvea-atoll | data/webs/marine/uvea-atoll.json | PASS | 93 links rebuilt from Appendix B p.162; 0 differences |
| visayan-sea-ewe | data/webs/marine/visayan-sea-ewe.json | PASS | 190 links/weights rebuilt exactly from Table S2 + Table 3 |
| weddell-sea | data/webs/marine/weddell-sea.json | FAIL | Compared with the full source web in GATEWAy; see the Critical finding |
| west-greenland-shelf | data/webs/marine/west-greenland-shelf.json | FAIL | 1 printed link missing (Table 2 p.117) |
| west-hawaii-reefs | data/webs/marine/west-hawaii-reefs.json | not started |  |
| western-aleutians-otter-web | data/webs/marine/western-aleutians-otter-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| western-antarctic-peninsula | data/webs/marine/western-antarctic-peninsula.json | PASS | 114 of 114 links rebuilt from EcoBase model 756 with 0 differences; biomasses and official levels match |
| western-bering-sea | data/webs/marine/western-bering-sea.json | PARTIAL | All 156 links are in the authors' model (EcoBase 175), most weights equal; forage fish and squid diets differ from EcoBase but the printed level (3.4) fits the web. NOAA report table B5 still to be opened |
| western-channel-ecopath | data/webs/marine/western-channel-ecopath.json | PASS | 168 of 168 links agree with the author's model (EcoBase 403) within 0.003; the 5 tiny omitted links are listed in the note; levels match. Thesis scan not needed for the numbers |
| bialowieza-seasonal-vertebrate-web | data/webs/terrestrial-forest/bialowieza-seasonal-vertebrate-web.json | PASS | 69 of 69 links and weights rebuilt from the authors' archive on GitHub (tag v1.1; same archive as Zenodo 3720260): 441 summer links, 21 predators, 115 prey. Levels are curator baselines, as the note says |
| chaco-serrano-fragmentation | data/webs/terrestrial-forest/chaco-serrano-fragmentation.json | not started |  |
| duke-forest-rotting-log-webs | data/webs/terrestrial-forest/duke-forest-rotting-log-webs.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| gearagh-forest-floor | data/webs/terrestrial-forest/gearagh-forest-floor.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| hainich-beech-soil | data/webs/terrestrial-forest/hainich-beech-soil.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| hulshorsterzand-soil-succession | data/webs/terrestrial-forest/hulshorsterzand-soil-succession.json | PASS | 34 links equal Added Table 2 for the groups present in the authors' dataset file (soil.py) |
| jiron-dog-carrion | data/webs/terrestrial-forest/jiron-dog-carrion.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| nepenthes-albomarginata-web | data/webs/terrestrial-forest/nepenthes-albomarginata-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| nepenthes-ampullaria-web | data/webs/terrestrial-forest/nepenthes-ampullaria-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| osa-wet-toad-carrion | data/webs/terrestrial-forest/osa-wet-toad-carrion.json | not started |  |
| oxshott-pine-insect-web | data/webs/terrestrial-forest/oxshott-pine-insect-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| rasca-forest-soil | data/webs/terrestrial-forest/rasca-forest-soil.json | PARTIAL | Guild-to-group pooling matches Supplementary Table 5 (3/3/2/6/11/7 guilds) and every food type drawn is allowed there; plot ROM13 weights need figshare 31700881 |
| sumatra-rainforest-energy-web | data/webs/terrestrial-forest/sumatra-rainforest-energy-web.json | PARTIAL | Compared at the paper's own block level (Source Data): standing weights of birds, canopy and soil arthropods equal; earthworm 4.491 = paper's 5.133 x 7/8 (one site without worms); soil diets agree within 0.03; earthworm diet equal. Per-node links need figshare 24648438 |
| team-tropical-mammal-webs | data/webs/terrestrial-forest/team-tropical-mammal-webs.json | PASS | Rebuilt from supplement sheet VB: 42 of 42 links, 0 missing, 0 extra; all levels match |
| trelease-woods-bird-web | data/webs/terrestrial-forest/trelease-woods-bird-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| bylot-island-tundra | data/webs/tundra/bylot-island-tundra.json | not started |  |
| herschel-island-tundra | data/webs/tundra/herschel-island-tundra.json | PASS | Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py) |
| high-himalaya-aeolian | data/webs/tundra/high-himalaya-aeolian.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| midtdalsbreen-pioneer | data/webs/tundra/midtdalsbreen-pioneer.json | not started |  |
| nenets-tundra | data/webs/tundra/nenets-tundra.json | PASS | Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py) |
| qassinnguit-glacier-foreland | data/webs/tundra/qassinnguit-glacier-foreland.json | not started |  |
| svalbard-metaweb | data/webs/tundra/svalbard-metaweb.json | not started |  |
| yamal-tundra-web | data/webs/tundra/yamal-tundra-web.json | PASS | Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py) |
| zackenberg-arctic-web | data/webs/tundra/zackenberg-arctic-web.json | not started |  |
| baia-da-onca | data/webs/wetland/baia-da-onca.json | PASS | 123/123 links equal pooled Annex A Table A1 (210 cells, dl_misc.py) |
| culbin-sands-lagoon | data/webs/wetland/culbin-sands-lagoon.json | not started |  |
| cypress-wetland | data/webs/wetland/cypress-wetland.json | PASS | 94 of 94 links rebuilt from the wet-season flow file; the 38 others fall under the stated 0.005 cut-off |
| florida-keys-mangrove-island-webs | data/webs/wetland/florida-keys-mangrove-island-webs.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| grand-caricaie-cladietum-control | data/webs/wetland/grand-caricaie-cladietum-control.json | PASS | Thesis Appendix 3.4 matrix rebuilt: 166 species, 2,082 links pool to exactly the 110 drawn links; all trophic levels recompute (caricaie.py) |
| hwange-plankton-metaweb | data/webs/wetland/hwange-plankton-metaweb.json | not started |  |
| laramie-basin-saline-wetlands | data/webs/wetland/laramie-basin-saline-wetlands.json | FAIL | Appendix Table A1: all other diet shares match; caddisfly 0.17 should be 0.07, mayfly 0.60 should be bacteria |
| los-monegros-salt-lakes | data/webs/wetland/los-monegros-salt-lakes.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| middle-parana-floodplain | data/webs/wetland/middle-parana-floodplain.json | UNVERIFIED | Paper PDF on ri.conicet.gov.ar needed (Table 1) |
| veta-la-palma-wetland | data/webs/wetland/veta-la-palma-wetland.json | not started |  |
| white-river-peatland-soils | data/webs/wetland/white-river-peatland-soils.json | PASS | 36/36 links equal Table S4 Sphagnum fen control (dl_misc.py) |

## A. Web: citations and DOIs (250)

| Item | File or detail | Status | Note |
|---|---|---|---|
| australian-brown-web | data/webs/desert/australian-brown-web.json | PARTIAL | 4 DOI citation(s) match; 10 citation(s) without DOI not opened yet |
| chihuahuan-rabbit-carrion | data/webs/desert/chihuahuan-rabbit-carrion.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| freeling-springs | data/webs/desert/freeling-springs.json | PARTIAL | 3 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| gulf-of-california-islands | data/webs/desert/gulf-of-california-islands.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| namib-fog-oasis | data/webs/desert/namib-fog-oasis.json | PARTIAL | 2 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| aiguillon-cove | data/webs/estuary/aiguillon-cove.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| apalachicola-bay-ewe | data/webs/estuary/apalachicola-bay-ewe.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| bahia-falsa-san-quintin-parasite-web | data/webs/estuary/bahia-falsa-san-quintin-parasite-web.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| bahia-malaga | data/webs/estuary/bahia-malaga.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| bamboung | data/webs/estuary/bamboung.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| bandon-bay | data/webs/estuary/bandon-bay.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| barnegat-bay-ewe | data/webs/estuary/barnegat-bay-ewe.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| brouage-mudflat | data/webs/estuary/brouage-mudflat.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| caete-mangrove-estuary | data/webs/estuary/caete-mangrove-estuary.json | NEEDS FIXES | one cited title altered |
| cape-ann-tidal-inlet-webs | data/webs/estuary/cape-ann-tidal-inlet-webs.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| carpinteria-salt-marsh-parasite-web | data/webs/estuary/carpinteria-salt-marsh-parasite-web.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| carretas-pereyra | data/webs/estuary/carretas-pereyra.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| celestun-lagoon | data/webs/estuary/celestun-lagoon.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| chantuto-panzacola | data/webs/estuary/chantuto-panzacola.json | NEEDS FIXES | paper title is not the real title |
| chesapeake-bay | data/webs/estuary/chesapeake-bay.json | NEEDS FIXES | foodwebviz year/volume/pages wrong |
| coorong-south-lagoon | data/webs/estuary/coorong-south-lagoon.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| crystal-river-power-plant-web | data/webs/estuary/crystal-river-power-plant-web.json | PARTIAL | 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| ebrie-lagoon-ecopath | data/webs/estuary/ebrie-lagoon-ecopath.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| elkhorn-slough-macginitie-web | data/webs/estuary/elkhorn-slough-macginitie-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| florida-bay-ewe | data/webs/estuary/florida-bay-ewe.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| gazi-bay | data/webs/estuary/gazi-bay.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| gironde-estuary | data/webs/estuary/gironde-estuary.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| golfo-dulce | data/webs/estuary/golfo-dulce.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| gulf-of-nicoya | data/webs/estuary/gulf-of-nicoya.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| huizache-caimanero | data/webs/estuary/huizache-caimanero.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| knysna-estuary-web | data/webs/estuary/knysna-estuary-web.json | PARTIAL | 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| long-island-ddt-estuary-web | data/webs/estuary/long-island-ddt-estuary-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| mae-klong-estuary | data/webs/estuary/mae-klong-estuary.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| mandinga-lagoon | data/webs/estuary/mandinga-lagoon.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| mondego-benthic | data/webs/estuary/mondego-benthic.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| mont-saint-michel-bay | data/webs/estuary/mont-saint-michel-bay.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| narragansett-bay | data/webs/estuary/narragansett-bay.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| nokoue-lagoon-ecopath | data/webs/estuary/nokoue-lagoon-ecopath.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| otago-harbour-intertidal | data/webs/estuary/otago-harbour-intertidal.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| pamlico-oligohaline-web | data/webs/estuary/pamlico-oligohaline-web.json | PARTIAL | 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| pearl-river-estuary | data/webs/estuary/pearl-river-estuary.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| port-phillip-bay | data/webs/estuary/port-phillip-bay.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| rio-de-la-plata | data/webs/estuary/rio-de-la-plata.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| san-simon-bay | data/webs/estuary/san-simon-bay.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sapelo-salt-marsh-web | data/webs/estuary/sapelo-salt-marsh-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| seine-southern-channel | data/webs/estuary/seine-southern-channel.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| sirinhaem-estuary | data/webs/estuary/sirinhaem-estuary.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| st-marks-seagrass-web | data/webs/estuary/st-marks-seagrass-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| tapong-bay-lagoon-ecopath | data/webs/estuary/tapong-bay-lagoon-ecopath.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| terminos-seagrass-mangrove | data/webs/estuary/terminos-seagrass-mangrove.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| xinhuwei-estuary-dolphin-ecopath | data/webs/estuary/xinhuwei-estuary-dolphin-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| yellow-river-estuary | data/webs/estuary/yellow-river-estuary.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| ythan-estuary | data/webs/estuary/ythan-estuary.json | PASS | 5 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| zuari-estuary-ecopath | data/webs/estuary/zuari-estuary-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| atlantic-rainforest-streams | data/webs/freshwater/atlantic-rainforest-streams.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| bridge-brook-lake | data/webs/freshwater/bridge-brook-lake.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| broadstone-stream | data/webs/freshwater/broadstone-stream.json | PASS | 6 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| chassahowitzka-spring-river-ecopath | data/webs/freshwater/chassahowitzka-spring-river-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| danjiangkou-reservoir | data/webs/freshwater/danjiangkou-reservoir.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| deep-creek-desert-stream | data/webs/freshwater/deep-creek-desert-stream.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| duffin-creek-seasonal-webs | data/webs/freshwater/duffin-creek-seasonal-webs.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| es-george-amphibian-pond-web | data/webs/freshwater/es-george-amphibian-pond-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| gatun-lake-pre-invasion | data/webs/freshwater/gatun-lake-pre-invasion.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| great-slave-lake | data/webs/freshwater/great-slave-lake.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| gredos-alpine-lakes | data/webs/freshwater/gredos-alpine-lakes.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| hardknott-gill-acid-stream-web | data/webs/freshwater/hardknott-gill-acid-stream-web.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| hengill-stream-webs | data/webs/freshwater/hengill-stream-webs.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| itaipu-reservoir | data/webs/freshwater/itaipu-reservoir.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| ivishak-spring-stream | data/webs/freshwater/ivishak-spring-stream.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| kentucky-springbrook-web | data/webs/freshwater/kentucky-springbrook-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| laguna-de-bay-fishpen-ecopath | data/webs/freshwater/laguna-de-bay-fishpen-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| lake-chad | data/webs/freshwater/lake-chad.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| lake-constance-pelagic | data/webs/freshwater/lake-constance-pelagic.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| lake-hayq | data/webs/freshwater/lake-hayq.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| lake-malawi-rocky-shore | data/webs/freshwater/lake-malawi-rocky-shore.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| lake-malawi | data/webs/freshwater/lake-malawi.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| lake-ontario-offshore-web | data/webs/freshwater/lake-ontario-offshore-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| lake-qiandaohu | data/webs/freshwater/lake-qiandaohu.json | PARTIAL | 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| lake-texoma-cove-web | data/webs/freshwater/lake-texoma-cove-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| lake-trichonis-ecopath | data/webs/freshwater/lake-trichonis-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| lake-victoria | data/webs/freshwater/lake-victoria.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| lake-vortsjarv | data/webs/freshwater/lake-vortsjarv.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| lerderderg-intermittent-stream | data/webs/freshwater/lerderderg-intermittent-stream.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| linesville-creek-web | data/webs/freshwater/linesville-creek-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| little-rock-lake | data/webs/freshwater/little-rock-lake.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| llanos-stream-fish-webs | data/webs/freshwater/llanos-stream-fish-webs.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| maine-forest-stream-web | data/webs/freshwater/maine-forest-stream-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| mill-stream-chalk-web | data/webs/freshwater/mill-stream-chalk-web.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| minneriya-reservoir-fish-web | data/webs/freshwater/minneriya-reservoir-fish-web.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| mulgrave-river | data/webs/freshwater/mulgrave-river.json | PARTIAL | 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| nz-pine-harvest-stream-webs | data/webs/freshwater/nz-pine-harvest-stream-webs.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| nz-stream-webs | data/webs/freshwater/nz-stream-webs.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| ovre-heimdalsvatn | data/webs/freshwater/ovre-heimdalsvatn.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| peri-lake-coastal-web | data/webs/freshwater/peri-lake-coastal-web.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| potreirinho-creek | data/webs/freshwater/potreirinho-creek.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| rheidol-stream-web | data/webs/freshwater/rheidol-stream-web.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| river-cam-fish-web | data/webs/freshwater/river-cam-fish-web.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sitios-novos-reservoir | data/webs/freshwater/sitios-novos-reservoir.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| skipwith-pond | data/webs/freshwater/skipwith-pond.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| tapajos-river | data/webs/freshwater/tapajos-river.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| tuesday-lake | data/webs/freshwater/tuesday-lake.json | PASS | 2 DOI citation(s) match the record; source without DOI opened |
| upper-mississippi-dam19-web | data/webs/freshwater/upper-mississippi-dam19-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| upper-peirce-reservoir | data/webs/freshwater/upper-peirce-reservoir.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| vilas-temporary-pond-webs | data/webs/freshwater/vilas-temporary-pond-webs.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| welsh-dee-tributaries-web | data/webs/freshwater/welsh-dee-tributaries-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| yellowstone-thermal-spring | data/webs/freshwater/yellowstone-thermal-spring.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| yorkshire-streams-percival-web | data/webs/freshwater/yorkshire-streams-percival-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| azerbaijan-tetrapod-mosaic | data/webs/grassland/azerbaijan-tetrapod-mosaic.json | FAIL | 2 dataset DOIs, incl. the source link, do not exist |
| ex-arable-heathland-succession | data/webs/grassland/ex-arable-heathland-succession.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| ithaca-dung-insect-web | data/webs/grassland/ithaca-dung-insect-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| magellanic-rabbit-steppe | data/webs/grassland/magellanic-rabbit-steppe.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| schiermonnikoog-soil-succession | data/webs/grassland/schiermonnikoog-soil-succession.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| scotch-broom-silwood | data/webs/grassland/scotch-broom-silwood.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| serengeti | data/webs/grassland/serengeti.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| shortgrass-prairie | data/webs/grassland/shortgrass-prairie.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| aleutian-islands-1963 | data/webs/marine/aleutian-islands-1963.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| angola-shelf | data/webs/marine/angola-shelf.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| azores-open-ocean-ewe | data/webs/marine/azores-open-ocean-ewe.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| baffin-bay | data/webs/marine/baffin-bay.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| baltic-sea | data/webs/marine/baltic-sea.json | PASS | 6 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| banc-darguin | data/webs/marine/banc-darguin.json | PASS | 2 DOI citation(s) match the record; source without DOI opened |
| barents-sea | data/webs/marine/barents-sea.json | PARTIAL | 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| barra-del-chuy-sandy-beach-ecopath | data/webs/marine/barra-del-chuy-sandy-beach-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| beaufort-sea | data/webs/marine/beaufort-sea.json | PARTIAL | 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| bolinao-reef-flat-ecopath | data/webs/marine/bolinao-reef-flat-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| burgess-shale-web | data/webs/marine/burgess-shale-web.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| cape-flattery-intertidal-web | data/webs/marine/cape-flattery-intertidal-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| cape-sandy-beach-web | data/webs/marine/cape-sandy-beach-web.json | PARTIAL | 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| cape-verde-shelf-ecopath | data/webs/marine/cape-verde-shelf-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| ceara-tide-pool-gjbp1 | data/webs/marine/ceara-tide-pool-gjbp1.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| celtic-sea-shelf | data/webs/marine/celtic-sea-shelf.json | PASS | 3 DOI citation(s) match the record; source without DOI opened |
| chatham-rise | data/webs/marine/chatham-rise.json | PARTIAL | 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| chengjiang-shale-web | data/webs/marine/chengjiang-shale-web.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| danajon-reef | data/webs/marine/danajon-reef.json | PARTIAL | 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| del-mar-kelp-bed-web | data/webs/marine/del-mar-kelp-bed-web.json | PARTIAL | 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| east-bass-strait | data/webs/marine/east-bass-strait.json | PARTIAL | 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| east-scotia-ridge-vents | data/webs/marine/east-scotia-ridge-vents.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| eastern-bering-sea | data/webs/marine/eastern-bering-sea.json | PARTIAL | 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| eastern-chukchi-sea | data/webs/marine/eastern-chukchi-sea.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| eastern-scotian-shelf-1980 | data/webs/marine/eastern-scotian-shelf-1980.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| eastern-tropical-pacific-tuna-ecopath | data/webs/marine/eastern-tropical-pacific-tuna-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| eritrea-reef-ecopath | data/webs/marine/eritrea-reef-ecopath.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| falkland-shelf-squid-ewe | data/webs/marine/falkland-shelf-squid-ewe.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| faroe-shelf-ecopath | data/webs/marine/faroe-shelf-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| french-frigate-shoals | data/webs/marine/french-frigate-shoals.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| gom-seep-macrobenthos | data/webs/marine/gom-seep-macrobenthos.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| guaymas-seep-clam-bed | data/webs/marine/guaymas-seep-clam-bed.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| gulf-of-corinth-ecopath | data/webs/marine/gulf-of-corinth-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| gulf-of-gabes-ecopath | data/webs/marine/gulf-of-gabes-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| gulf-of-maine-1977-ecopath | data/webs/marine/gulf-of-maine-1977-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| gulf-of-thailand | data/webs/marine/gulf-of-thailand.json | PARTIAL | 1 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| hauraki-gulf | data/webs/marine/hauraki-gulf.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| hudson-bay | data/webs/marine/hudson-bay.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| icelandic-waters-ecopath | data/webs/marine/icelandic-waters-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| independencia-bay-enso-ewe | data/webs/marine/independencia-bay-enso-ewe.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| java-sea | data/webs/marine/java-sea.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| karnataka-arabian-sea | data/webs/marine/karnataka-arabian-sea.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| kerguelen-plateau | data/webs/marine/kerguelen-plateau.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| kzn-bight-thukela-ecopath | data/webs/marine/kzn-bight-thukela-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| lesser-antilles-pelagic-ecopath | data/webs/marine/lesser-antilles-pelagic-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| leyte-gulf-reef-ecopath | data/webs/marine/leyte-gulf-reef-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| lough-hyne | data/webs/marine/lough-hyne.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| madeira-oceanic-ewe | data/webs/marine/madeira-oceanic-ewe.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| madeira-tidepool-webs | data/webs/marine/madeira-tidepool-webs.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| maputo-tide-pool-webs | data/webs/marine/maputo-tide-pool-webs.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| monterey-rocky-intertidal-webs | data/webs/marine/monterey-rocky-intertidal-webs.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| moreton-bay | data/webs/marine/moreton-bay.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| ne-venezuela-shelf-ecopath | data/webs/marine/ne-venezuela-shelf-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| newfoundland-labrador-shelf-1985 | data/webs/marine/newfoundland-labrador-shelf-1985.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| north-sea-1981-ecopath | data/webs/marine/north-sea-1981-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| north-west-shelf | data/webs/marine/north-west-shelf.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| northern-benguela | data/webs/marine/northern-benguela.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| northern-california-current-webs | data/webs/marine/northern-california-current-webs.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| northern-gulf-st-lawrence-1985 | data/webs/marine/northern-gulf-st-lawrence-1985.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| northern-humboldt-enso-ewe | data/webs/marine/northern-humboldt-enso-ewe.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| northern-oman-sea | data/webs/marine/northern-oman-sea.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| northern-south-china-sea-1970 | data/webs/marine/northern-south-china-sea-1970.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| oregon-washington-upwelling-pelagic-web | data/webs/marine/oregon-washington-upwelling-pelagic-web.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| pacific-upwelling-plankton-web | data/webs/marine/pacific-upwelling-plankton-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| pagasitikos-gulf-ecopath | data/webs/marine/pagasitikos-gulf-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| plymouth-rockpool-webs | data/webs/marine/plymouth-rockpool-webs.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| portuguese-continental-shelf | data/webs/marine/portuguese-continental-shelf.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| portuguese-tide-pools | data/webs/marine/portuguese-tide-pools.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| potter-cove | data/webs/marine/potter-cove.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| prince-william-sound | data/webs/marine/prince-william-sound.json | NEEDS FIXES | foodwebviz year/volume/pages wrong |
| rocas-atoll-reef | data/webs/marine/rocas-atoll-reef.json | PARTIAL | 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| ross-sea-shelf-web | data/webs/marine/ross-sea-shelf-web.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| san-diego-sand-bottom-web | data/webs/marine/san-diego-sand-bottom-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| san-jorge-gulf | data/webs/marine/san-jorge-gulf.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sanak-intertidal | data/webs/marine/sanak-intertidal.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| santa-barbara-kelp-forest | data/webs/marine/santa-barbara-kelp-forest.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sao-paulo-tide-pool-cgp3 | data/webs/marine/sao-paulo-tide-pool-cgp3.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sao-paulo-tide-pool-pgubp3 | data/webs/marine/sao-paulo-tide-pool-pgubp3.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sechura-bay-enso-ewe | data/webs/marine/sechura-bay-enso-ewe.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sene-gambian-shelf | data/webs/marine/sene-gambian-shelf.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| south-georgia-krill-foodweb | data/webs/marine/south-georgia-krill-foodweb.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| southern-benguela | data/webs/marine/southern-benguela.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| southern-scotia-sea-web | data/webs/marine/southern-scotia-sea-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| st-lawrence-tide-pool-pp2i3 | data/webs/marine/st-lawrence-tide-pool-pp2i3.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| strait-of-georgia-orca-salmon-ecopath | data/webs/marine/strait-of-georgia-orca-salmon-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| taputeranga-reef | data/webs/marine/taputeranga-reef.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| tasmanian-seamounts | data/webs/marine/tasmanian-seamounts.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| tasmanian-waters | data/webs/marine/tasmanian-waters.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| thermaikos-gulf-ecopath | data/webs/marine/thermaikos-gulf-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| torch-bay-intertidal-web | data/webs/marine/torch-bay-intertidal-web.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| tropical-epipelagic-parin-web | data/webs/marine/tropical-epipelagic-parin-web.json | PARTIAL | 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| uvea-atoll | data/webs/marine/uvea-atoll.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| visayan-sea-ewe | data/webs/marine/visayan-sea-ewe.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| weddell-sea | data/webs/marine/weddell-sea.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| west-greenland-shelf | data/webs/marine/west-greenland-shelf.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| west-hawaii-reefs | data/webs/marine/west-hawaii-reefs.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| western-aleutians-otter-web | data/webs/marine/western-aleutians-otter-web.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| western-antarctic-peninsula | data/webs/marine/western-antarctic-peninsula.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| western-bering-sea | data/webs/marine/western-bering-sea.json | PARTIAL | 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| western-channel-ecopath | data/webs/marine/western-channel-ecopath.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| bialowieza-seasonal-vertebrate-web | data/webs/terrestrial-forest/bialowieza-seasonal-vertebrate-web.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| chaco-serrano-fragmentation | data/webs/terrestrial-forest/chaco-serrano-fragmentation.json | NEEDS FIXES | zenodo.8277940 does not exist |
| duke-forest-rotting-log-webs | data/webs/terrestrial-forest/duke-forest-rotting-log-webs.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| gearagh-forest-floor | data/webs/terrestrial-forest/gearagh-forest-floor.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| hainich-beech-soil | data/webs/terrestrial-forest/hainich-beech-soil.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| hulshorsterzand-soil-succession | data/webs/terrestrial-forest/hulshorsterzand-soil-succession.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| jiron-dog-carrion | data/webs/terrestrial-forest/jiron-dog-carrion.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| nepenthes-albomarginata-web | data/webs/terrestrial-forest/nepenthes-albomarginata-web.json | PARTIAL | 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| nepenthes-ampullaria-web | data/webs/terrestrial-forest/nepenthes-ampullaria-web.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| osa-wet-toad-carrion | data/webs/terrestrial-forest/osa-wet-toad-carrion.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| oxshott-pine-insect-web | data/webs/terrestrial-forest/oxshott-pine-insect-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| rasca-forest-soil | data/webs/terrestrial-forest/rasca-forest-soil.json | NEEDS FIXES | Potapov pages wrong |
| sumatra-rainforest-energy-web | data/webs/terrestrial-forest/sumatra-rainforest-energy-web.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| team-tropical-mammal-webs | data/webs/terrestrial-forest/team-tropical-mammal-webs.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| trelease-woods-bird-web | data/webs/terrestrial-forest/trelease-woods-bird-web.json | PASS | Paper details, place and period match; the data copies it cites (Mangal, GlobalWeb or Web of Life) open and hold this web |
| bylot-island-tundra | data/webs/tundra/bylot-island-tundra.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| herschel-island-tundra | data/webs/tundra/herschel-island-tundra.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| high-himalaya-aeolian | data/webs/tundra/high-himalaya-aeolian.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| midtdalsbreen-pioneer | data/webs/tundra/midtdalsbreen-pioneer.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| nenets-tundra | data/webs/tundra/nenets-tundra.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| qassinnguit-glacier-foreland | data/webs/tundra/qassinnguit-glacier-foreland.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| svalbard-metaweb | data/webs/tundra/svalbard-metaweb.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| yamal-tundra-web | data/webs/tundra/yamal-tundra-web.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| zackenberg-arctic-web | data/webs/tundra/zackenberg-arctic-web.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| baia-da-onca | data/webs/wetland/baia-da-onca.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| culbin-sands-lagoon | data/webs/wetland/culbin-sands-lagoon.json | PARTIAL | 3 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| cypress-wetland | data/webs/wetland/cypress-wetland.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| florida-keys-mangrove-island-webs | data/webs/wetland/florida-keys-mangrove-island-webs.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| grand-caricaie-cladietum-control | data/webs/wetland/grand-caricaie-cladietum-control.json | PASS | 2 DOI citation(s) match the record; source without DOI opened |
| hwange-plankton-metaweb | data/webs/wetland/hwange-plankton-metaweb.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| laramie-basin-saline-wetlands | data/webs/wetland/laramie-basin-saline-wetlands.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| los-monegros-salt-lakes | data/webs/wetland/los-monegros-salt-lakes.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| middle-parana-floodplain | data/webs/wetland/middle-parana-floodplain.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| veta-la-palma-wetland | data/webs/wetland/veta-la-palma-wetland.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| white-river-peatland-soils | data/webs/wetland/white-river-peatland-soils.json | PASS | 2 DOI citation(s) match the record; source without DOI opened |

## A. Web: nodes, text, place and badge (250)

| Item | File or detail | Status | Note |
|---|---|---|---|
| australian-brown-web | data/webs/desert/australian-brown-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| chihuahuan-rabbit-carrion | data/webs/desert/chihuahuan-rabbit-carrion.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| freeling-springs | data/webs/desert/freeling-springs.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| gulf-of-california-islands | data/webs/desert/gulf-of-california-islands.json | NEEDS FIXES | See F091 |
| namib-fog-oasis | data/webs/desert/namib-fog-oasis.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| aiguillon-cove | data/webs/estuary/aiguillon-cove.json | NEEDS FIXES | See F064, F076 |
| apalachicola-bay-ewe | data/webs/estuary/apalachicola-bay-ewe.json | PASS | All text read and recomputed from the web; source table opened. |
| bahia-falsa-san-quintin-parasite-web | data/webs/estuary/bahia-falsa-san-quintin-parasite-web.json | NEEDS FIXES | See F047 |
| bahia-malaga | data/webs/estuary/bahia-malaga.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| bamboung | data/webs/estuary/bamboung.json | PASS | All text read and recomputed from the web; source table opened. |
| bandon-bay | data/webs/estuary/bandon-bay.json | NEEDS FIXES | See F056, F098 |
| barnegat-bay-ewe | data/webs/estuary/barnegat-bay-ewe.json | NEEDS FIXES | See F112 |
| brouage-mudflat | data/webs/estuary/brouage-mudflat.json | NEEDS FIXES | See F064 |
| caete-mangrove-estuary | data/webs/estuary/caete-mangrove-estuary.json | NEEDS FIXES | See F039, F040, F076, F078, F088 |
| cape-ann-tidal-inlet-webs | data/webs/estuary/cape-ann-tidal-inlet-webs.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| carpinteria-salt-marsh-parasite-web | data/webs/estuary/carpinteria-salt-marsh-parasite-web.json | NEEDS FIXES | See F047 |
| carretas-pereyra | data/webs/estuary/carretas-pereyra.json | NEEDS FIXES | See F038, F045, F078 |
| celestun-lagoon | data/webs/estuary/celestun-lagoon.json | NEEDS FIXES | See F079 |
| chantuto-panzacola | data/webs/estuary/chantuto-panzacola.json | NEEDS FIXES | See F037, F038, F045 |
| chesapeake-bay | data/webs/estuary/chesapeake-bay.json | NEEDS FIXES | See F064 |
| coorong-south-lagoon | data/webs/estuary/coorong-south-lagoon.json | PASS | All text read and recomputed from the web; source table opened. |
| crystal-river-power-plant-web | data/webs/estuary/crystal-river-power-plant-web.json | NEEDS FIXES | See F088 |
| ebrie-lagoon-ecopath | data/webs/estuary/ebrie-lagoon-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| elkhorn-slough-macginitie-web | data/webs/estuary/elkhorn-slough-macginitie-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| florida-bay-ewe | data/webs/estuary/florida-bay-ewe.json | PASS | All text read and recomputed from the web; source table opened. |
| gazi-bay | data/webs/estuary/gazi-bay.json | NEEDS FIXES | See F046, F079, F091, F096 |
| gironde-estuary | data/webs/estuary/gironde-estuary.json | NEEDS FIXES | See F010, F056, F064 |
| golfo-dulce | data/webs/estuary/golfo-dulce.json | NEEDS FIXES | See F046, F110 |
| gulf-of-nicoya | data/webs/estuary/gulf-of-nicoya.json | NEEDS FIXES | See F047, F076, F101 |
| huizache-caimanero | data/webs/estuary/huizache-caimanero.json | NEEDS FIXES | See F045, F089, F096 |
| knysna-estuary-web | data/webs/estuary/knysna-estuary-web.json | NEEDS FIXES | See F088 |
| long-island-ddt-estuary-web | data/webs/estuary/long-island-ddt-estuary-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| mae-klong-estuary | data/webs/estuary/mae-klong-estuary.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| mandinga-lagoon | data/webs/estuary/mandinga-lagoon.json | NEEDS FIXES | See F079 |
| mondego-benthic | data/webs/estuary/mondego-benthic.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| mont-saint-michel-bay | data/webs/estuary/mont-saint-michel-bay.json | NEEDS FIXES | See F091 |
| narragansett-bay | data/webs/estuary/narragansett-bay.json | PASS | All text read and recomputed from the web; source table opened. |
| nokoue-lagoon-ecopath | data/webs/estuary/nokoue-lagoon-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| otago-harbour-intertidal | data/webs/estuary/otago-harbour-intertidal.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| pamlico-oligohaline-web | data/webs/estuary/pamlico-oligohaline-web.json | NEEDS FIXES | See F088 |
| pearl-river-estuary | data/webs/estuary/pearl-river-estuary.json | NEEDS FIXES | See F048, F077, F098 |
| port-phillip-bay | data/webs/estuary/port-phillip-bay.json | NEEDS FIXES | See F076, F078, F088 |
| rio-de-la-plata | data/webs/estuary/rio-de-la-plata.json | NEEDS FIXES | See F042, F056, F078, F085, F096 |
| san-simon-bay | data/webs/estuary/san-simon-bay.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| sapelo-salt-marsh-web | data/webs/estuary/sapelo-salt-marsh-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| seine-southern-channel | data/webs/estuary/seine-southern-channel.json | NEEDS FIXES | See F064 |
| sirinhaem-estuary | data/webs/estuary/sirinhaem-estuary.json | NEEDS FIXES | See F098 |
| st-marks-seagrass-web | data/webs/estuary/st-marks-seagrass-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| tapong-bay-lagoon-ecopath | data/webs/estuary/tapong-bay-lagoon-ecopath.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| terminos-seagrass-mangrove | data/webs/estuary/terminos-seagrass-mangrove.json | NEEDS FIXES | See F019 |
| xinhuwei-estuary-dolphin-ecopath | data/webs/estuary/xinhuwei-estuary-dolphin-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| yellow-river-estuary | data/webs/estuary/yellow-river-estuary.json | NEEDS FIXES | See F064 |
| ythan-estuary | data/webs/estuary/ythan-estuary.json | NEEDS FIXES | See F031 |
| zuari-estuary-ecopath | data/webs/estuary/zuari-estuary-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| atlantic-rainforest-streams | data/webs/freshwater/atlantic-rainforest-streams.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| bridge-brook-lake | data/webs/freshwater/bridge-brook-lake.json | NEEDS FIXES | See F088 |
| broadstone-stream | data/webs/freshwater/broadstone-stream.json | NEEDS FIXES | See F064 |
| chassahowitzka-spring-river-ecopath | data/webs/freshwater/chassahowitzka-spring-river-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| danjiangkou-reservoir | data/webs/freshwater/danjiangkou-reservoir.json | NEEDS FIXES | See F079, F082 |
| deep-creek-desert-stream | data/webs/freshwater/deep-creek-desert-stream.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| duffin-creek-seasonal-webs | data/webs/freshwater/duffin-creek-seasonal-webs.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| es-george-amphibian-pond-web | data/webs/freshwater/es-george-amphibian-pond-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| gatun-lake-pre-invasion | data/webs/freshwater/gatun-lake-pre-invasion.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| great-slave-lake | data/webs/freshwater/great-slave-lake.json | NEEDS FIXES | See F098, F100 |
| gredos-alpine-lakes | data/webs/freshwater/gredos-alpine-lakes.json | PASS | All text read and recomputed from the web; source table opened. |
| hardknott-gill-acid-stream-web | data/webs/freshwater/hardknott-gill-acid-stream-web.json | PASS | All text read and recomputed from the web; source table opened. |
| hengill-stream-webs | data/webs/freshwater/hengill-stream-webs.json | PASS | All text read and recomputed from the web; source table opened. |
| itaipu-reservoir | data/webs/freshwater/itaipu-reservoir.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| ivishak-spring-stream | data/webs/freshwater/ivishak-spring-stream.json | NEEDS FIXES | See F085, F098 |
| kentucky-springbrook-web | data/webs/freshwater/kentucky-springbrook-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| laguna-de-bay-fishpen-ecopath | data/webs/freshwater/laguna-de-bay-fishpen-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| lake-chad | data/webs/freshwater/lake-chad.json | PASS | All text read and recomputed from the web; source table opened. |
| lake-constance-pelagic | data/webs/freshwater/lake-constance-pelagic.json | PASS | All text read and recomputed from the web; source table opened. |
| lake-hayq | data/webs/freshwater/lake-hayq.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| lake-malawi-rocky-shore | data/webs/freshwater/lake-malawi-rocky-shore.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| lake-malawi | data/webs/freshwater/lake-malawi.json | PASS | All text read and recomputed from the web; source table opened. |
| lake-ontario-offshore-web | data/webs/freshwater/lake-ontario-offshore-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| lake-qiandaohu | data/webs/freshwater/lake-qiandaohu.json | NEEDS FIXES | See F004, F078, F082, F086, F088, F100 |
| lake-texoma-cove-web | data/webs/freshwater/lake-texoma-cove-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| lake-trichonis-ecopath | data/webs/freshwater/lake-trichonis-ecopath.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| lake-victoria | data/webs/freshwater/lake-victoria.json | PASS | All text read and recomputed from the web; source table opened. |
| lake-vortsjarv | data/webs/freshwater/lake-vortsjarv.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| lerderderg-intermittent-stream | data/webs/freshwater/lerderderg-intermittent-stream.json | NEEDS FIXES | See F088 |
| linesville-creek-web | data/webs/freshwater/linesville-creek-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| little-rock-lake | data/webs/freshwater/little-rock-lake.json | NEEDS FIXES | See F033 |
| llanos-stream-fish-webs | data/webs/freshwater/llanos-stream-fish-webs.json | NEEDS FIXES | See F013 |
| maine-forest-stream-web | data/webs/freshwater/maine-forest-stream-web.json | NEEDS FIXES | See F100 |
| mill-stream-chalk-web | data/webs/freshwater/mill-stream-chalk-web.json | NEEDS FIXES | See F012 |
| minneriya-reservoir-fish-web | data/webs/freshwater/minneriya-reservoir-fish-web.json | PASS | All text read and recomputed from the web; source table opened. |
| mulgrave-river | data/webs/freshwater/mulgrave-river.json | NEEDS FIXES | See F088 |
| nz-pine-harvest-stream-webs | data/webs/freshwater/nz-pine-harvest-stream-webs.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| nz-stream-webs | data/webs/freshwater/nz-stream-webs.json | PASS | All text read and recomputed from the web; source table opened. |
| ovre-heimdalsvatn | data/webs/freshwater/ovre-heimdalsvatn.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| peri-lake-coastal-web | data/webs/freshwater/peri-lake-coastal-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| potreirinho-creek | data/webs/freshwater/potreirinho-creek.json | NEEDS FIXES | See F088, F096 |
| rheidol-stream-web | data/webs/freshwater/rheidol-stream-web.json | NEEDS FIXES | See F055, F086 |
| river-cam-fish-web | data/webs/freshwater/river-cam-fish-web.json | NEEDS FIXES | See F086 |
| sitios-novos-reservoir | data/webs/freshwater/sitios-novos-reservoir.json | NEEDS FIXES | See F079, F098 |
| skipwith-pond | data/webs/freshwater/skipwith-pond.json | PASS | All text read and recomputed from the web; source table opened. |
| tapajos-river | data/webs/freshwater/tapajos-river.json | PASS | All text read and recomputed from the web; source table opened. |
| tuesday-lake | data/webs/freshwater/tuesday-lake.json | NEEDS FIXES | See F030 |
| upper-mississippi-dam19-web | data/webs/freshwater/upper-mississippi-dam19-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| upper-peirce-reservoir | data/webs/freshwater/upper-peirce-reservoir.json | NEEDS FIXES | See F078, F100 |
| vilas-temporary-pond-webs | data/webs/freshwater/vilas-temporary-pond-webs.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| welsh-dee-tributaries-web | data/webs/freshwater/welsh-dee-tributaries-web.json | NEEDS FIXES | See F109 |
| yellowstone-thermal-spring | data/webs/freshwater/yellowstone-thermal-spring.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| yorkshire-streams-percival-web | data/webs/freshwater/yorkshire-streams-percival-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| azerbaijan-tetrapod-mosaic | data/webs/grassland/azerbaijan-tetrapod-mosaic.json | NEEDS FIXES | See F056, F085, F116, F118 |
| ex-arable-heathland-succession | data/webs/grassland/ex-arable-heathland-succession.json | NEEDS FIXES | See F064 |
| ithaca-dung-insect-web | data/webs/grassland/ithaca-dung-insect-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| magellanic-rabbit-steppe | data/webs/grassland/magellanic-rabbit-steppe.json | NEEDS FIXES | See F096, F105 |
| schiermonnikoog-soil-succession | data/webs/grassland/schiermonnikoog-soil-succession.json | PASS | All text read and recomputed from the web; source table opened. |
| scotch-broom-silwood | data/webs/grassland/scotch-broom-silwood.json | NEEDS FIXES | See F078, F096 |
| serengeti | data/webs/grassland/serengeti.json | NEEDS FIXES | See F115 |
| shortgrass-prairie | data/webs/grassland/shortgrass-prairie.json | NEEDS FIXES | See F064, F079, F090 |
| aleutian-islands-1963 | data/webs/marine/aleutian-islands-1963.json | NEEDS FIXES | See F098 |
| angola-shelf | data/webs/marine/angola-shelf.json | NEEDS FIXES | See F101 |
| azores-open-ocean-ewe | data/webs/marine/azores-open-ocean-ewe.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| baffin-bay | data/webs/marine/baffin-bay.json | PASS | All text read and recomputed from the web; source table opened. |
| baltic-sea | data/webs/marine/baltic-sea.json | NEEDS FIXES | See F005, F078 |
| banc-darguin | data/webs/marine/banc-darguin.json | NEEDS FIXES | See F009, F046 |
| barents-sea | data/webs/marine/barents-sea.json | NEEDS FIXES | See F111 |
| barra-del-chuy-sandy-beach-ecopath | data/webs/marine/barra-del-chuy-sandy-beach-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| beaufort-sea | data/webs/marine/beaufort-sea.json | NEEDS FIXES | See F045 |
| bolinao-reef-flat-ecopath | data/webs/marine/bolinao-reef-flat-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| burgess-shale-web | data/webs/marine/burgess-shale-web.json | PASS | All text read and recomputed from the web; source table opened. |
| cape-flattery-intertidal-web | data/webs/marine/cape-flattery-intertidal-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| cape-sandy-beach-web | data/webs/marine/cape-sandy-beach-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| cape-verde-shelf-ecopath | data/webs/marine/cape-verde-shelf-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| ceara-tide-pool-gjbp1 | data/webs/marine/ceara-tide-pool-gjbp1.json | PASS | All text read and recomputed from the web; source table opened. |
| celtic-sea-shelf | data/webs/marine/celtic-sea-shelf.json | NEEDS FIXES | See F025, F085 |
| chatham-rise | data/webs/marine/chatham-rise.json | NEEDS FIXES | See F064, F079, F085, F090, F100 |
| chengjiang-shale-web | data/webs/marine/chengjiang-shale-web.json | PASS | All text read and recomputed from the web; source table opened. |
| danajon-reef | data/webs/marine/danajon-reef.json | NEEDS FIXES | See F079, F088 |
| del-mar-kelp-bed-web | data/webs/marine/del-mar-kelp-bed-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| east-bass-strait | data/webs/marine/east-bass-strait.json | NEEDS FIXES | See F079, F085, F100 |
| east-scotia-ridge-vents | data/webs/marine/east-scotia-ridge-vents.json | NEEDS FIXES | See F021, F085 |
| eastern-bering-sea | data/webs/marine/eastern-bering-sea.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| eastern-chukchi-sea | data/webs/marine/eastern-chukchi-sea.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| eastern-scotian-shelf-1980 | data/webs/marine/eastern-scotian-shelf-1980.json | PASS | All text read and recomputed from the web; source table opened. |
| eastern-tropical-pacific-tuna-ecopath | data/webs/marine/eastern-tropical-pacific-tuna-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| eritrea-reef-ecopath | data/webs/marine/eritrea-reef-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| falkland-shelf-squid-ewe | data/webs/marine/falkland-shelf-squid-ewe.json | NEEDS FIXES | See F023 |
| faroe-shelf-ecopath | data/webs/marine/faroe-shelf-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| french-frigate-shoals | data/webs/marine/french-frigate-shoals.json | NEEDS FIXES | See F046, F064, F095 |
| gom-seep-macrobenthos | data/webs/marine/gom-seep-macrobenthos.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| guaymas-seep-clam-bed | data/webs/marine/guaymas-seep-clam-bed.json | NEEDS FIXES | See F020 |
| gulf-of-corinth-ecopath | data/webs/marine/gulf-of-corinth-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| gulf-of-gabes-ecopath | data/webs/marine/gulf-of-gabes-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| gulf-of-maine-1977-ecopath | data/webs/marine/gulf-of-maine-1977-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| gulf-of-thailand | data/webs/marine/gulf-of-thailand.json | NEEDS FIXES | See F006, F045, F088 |
| hauraki-gulf | data/webs/marine/hauraki-gulf.json | NEEDS FIXES | See F064, F085, F101 |
| hudson-bay | data/webs/marine/hudson-bay.json | PASS | All text read and recomputed from the web; source table opened. |
| icelandic-waters-ecopath | data/webs/marine/icelandic-waters-ecopath.json | NEEDS FIXES | See F064 |
| independencia-bay-enso-ewe | data/webs/marine/independencia-bay-enso-ewe.json | PASS | All text read and recomputed from the web; source table opened. |
| java-sea | data/webs/marine/java-sea.json | NEEDS FIXES | See F056 |
| karnataka-arabian-sea | data/webs/marine/karnataka-arabian-sea.json | NEEDS FIXES | See F120 |
| kerguelen-plateau | data/webs/marine/kerguelen-plateau.json | NEEDS FIXES | See F085, F103 |
| kzn-bight-thukela-ecopath | data/webs/marine/kzn-bight-thukela-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| lesser-antilles-pelagic-ecopath | data/webs/marine/lesser-antilles-pelagic-ecopath.json | NEEDS FIXES | See F018 |
| leyte-gulf-reef-ecopath | data/webs/marine/leyte-gulf-reef-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| lough-hyne | data/webs/marine/lough-hyne.json | NEEDS FIXES | See F028, F029, F056, F080 |
| madeira-oceanic-ewe | data/webs/marine/madeira-oceanic-ewe.json | NEEDS FIXES | See F043 |
| madeira-tidepool-webs | data/webs/marine/madeira-tidepool-webs.json | PASS | All text read and recomputed from the web; source table opened. |
| maputo-tide-pool-webs | data/webs/marine/maputo-tide-pool-webs.json | PASS | All text read and recomputed from the web; source table opened. |
| monterey-rocky-intertidal-webs | data/webs/marine/monterey-rocky-intertidal-webs.json | PASS | All text read and recomputed from the web; source table opened. |
| moreton-bay | data/webs/marine/moreton-bay.json | PASS | All text read and recomputed from the web; source table opened. |
| ne-venezuela-shelf-ecopath | data/webs/marine/ne-venezuela-shelf-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| newfoundland-labrador-shelf-1985 | data/webs/marine/newfoundland-labrador-shelf-1985.json | PASS | All text read and recomputed from the web; source table opened. |
| north-sea-1981-ecopath | data/webs/marine/north-sea-1981-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| north-west-shelf | data/webs/marine/north-west-shelf.json | NEEDS FIXES | See F056, F085 |
| northern-benguela | data/webs/marine/northern-benguela.json | NEEDS FIXES | See F048, F103, F113 |
| northern-california-current-webs | data/webs/marine/northern-california-current-webs.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| northern-gulf-st-lawrence-1985 | data/webs/marine/northern-gulf-st-lawrence-1985.json | PASS | All text read and recomputed from the web; source table opened. |
| northern-humboldt-enso-ewe | data/webs/marine/northern-humboldt-enso-ewe.json | PASS | All text read and recomputed from the web; source table opened. |
| northern-oman-sea | data/webs/marine/northern-oman-sea.json | NEEDS FIXES | See F079, F091, F101 |
| northern-south-china-sea-1970 | data/webs/marine/northern-south-china-sea-1970.json | NEEDS FIXES | See F098, F103 |
| oregon-washington-upwelling-pelagic-web | data/webs/marine/oregon-washington-upwelling-pelagic-web.json | PASS | All text read and recomputed from the web; source table opened. |
| pacific-upwelling-plankton-web | data/webs/marine/pacific-upwelling-plankton-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| pagasitikos-gulf-ecopath | data/webs/marine/pagasitikos-gulf-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| plymouth-rockpool-webs | data/webs/marine/plymouth-rockpool-webs.json | PASS | All text read and recomputed from the web; source table opened. |
| portuguese-continental-shelf | data/webs/marine/portuguese-continental-shelf.json | PASS | All text read and recomputed from the web; source table opened. |
| portuguese-tide-pools | data/webs/marine/portuguese-tide-pools.json | PASS | All text read and recomputed from the web; source table opened. |
| potter-cove | data/webs/marine/potter-cove.json | NEEDS FIXES | See F098 |
| prince-william-sound | data/webs/marine/prince-william-sound.json | NEEDS FIXES | See F079 |
| rocas-atoll-reef | data/webs/marine/rocas-atoll-reef.json | NEEDS FIXES | See F079, F085, F098, F106 |
| ross-sea-shelf-web | data/webs/marine/ross-sea-shelf-web.json | NEEDS FIXES | See F022 |
| san-diego-sand-bottom-web | data/webs/marine/san-diego-sand-bottom-web.json | NEEDS FIXES | See F109 |
| san-jorge-gulf | data/webs/marine/san-jorge-gulf.json | NEEDS FIXES | See F048, F101 |
| sanak-intertidal | data/webs/marine/sanak-intertidal.json | PASS | All text read and recomputed from the web; source table opened. |
| santa-barbara-kelp-forest | data/webs/marine/santa-barbara-kelp-forest.json | NEEDS FIXES | See F084, F085 |
| sao-paulo-tide-pool-cgp3 | data/webs/marine/sao-paulo-tide-pool-cgp3.json | NEEDS FIXES | See F047, F089 |
| sao-paulo-tide-pool-pgubp3 | data/webs/marine/sao-paulo-tide-pool-pgubp3.json | NEEDS FIXES | See F011, F083, F089 |
| sechura-bay-enso-ewe | data/webs/marine/sechura-bay-enso-ewe.json | PASS | All text read and recomputed from the web; source table opened. |
| sene-gambian-shelf | data/webs/marine/sene-gambian-shelf.json | PASS | All text read and recomputed from the web; source table opened. |
| south-georgia-krill-foodweb | data/webs/marine/south-georgia-krill-foodweb.json | PASS | All text read and recomputed from the web; source table opened. |
| southern-benguela | data/webs/marine/southern-benguela.json | NEEDS FIXES | See F026, F027, F101 |
| southern-scotia-sea-web | data/webs/marine/southern-scotia-sea-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| st-lawrence-tide-pool-pp2i3 | data/webs/marine/st-lawrence-tide-pool-pp2i3.json | NEEDS FIXES | See F081 |
| strait-of-georgia-orca-salmon-ecopath | data/webs/marine/strait-of-georgia-orca-salmon-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| taputeranga-reef | data/webs/marine/taputeranga-reef.json | NEEDS FIXES | See F064, F085, F101 |
| tasmanian-seamounts | data/webs/marine/tasmanian-seamounts.json | NEEDS FIXES | See F079, F088 |
| tasmanian-waters | data/webs/marine/tasmanian-waters.json | NEEDS FIXES | See F079, F088, F098, F099, F103, F114 |
| thermaikos-gulf-ecopath | data/webs/marine/thermaikos-gulf-ecopath.json | PASS | All text read and recomputed from the web; source table opened. |
| torch-bay-intertidal-web | data/webs/marine/torch-bay-intertidal-web.json | NEEDS FIXES | See F098 |
| tropical-epipelagic-parin-web | data/webs/marine/tropical-epipelagic-parin-web.json | NEEDS FIXES | See F088 |
| uvea-atoll | data/webs/marine/uvea-atoll.json | NEEDS FIXES | See F096 |
| visayan-sea-ewe | data/webs/marine/visayan-sea-ewe.json | PASS | All text read and recomputed from the web; source table opened. |
| weddell-sea | data/webs/marine/weddell-sea.json | NEEDS FIXES | See F032 |
| west-greenland-shelf | data/webs/marine/west-greenland-shelf.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| west-hawaii-reefs | data/webs/marine/west-hawaii-reefs.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| western-aleutians-otter-web | data/webs/marine/western-aleutians-otter-web.json | NEEDS FIXES | See F098 |
| western-antarctic-peninsula | data/webs/marine/western-antarctic-peninsula.json | NEEDS FIXES | See F098, F102 |
| western-bering-sea | data/webs/marine/western-bering-sea.json | NEEDS FIXES | See F045, F101 |
| western-channel-ecopath | data/webs/marine/western-channel-ecopath.json | NEEDS FIXES | See F108 |
| bialowieza-seasonal-vertebrate-web | data/webs/terrestrial-forest/bialowieza-seasonal-vertebrate-web.json | NEEDS FIXES | See F085 |
| chaco-serrano-fragmentation | data/webs/terrestrial-forest/chaco-serrano-fragmentation.json | NEEDS FIXES | See F097 |
| duke-forest-rotting-log-webs | data/webs/terrestrial-forest/duke-forest-rotting-log-webs.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| gearagh-forest-floor | data/webs/terrestrial-forest/gearagh-forest-floor.json | PASS | All text read and recomputed from the web; source table opened. |
| hainich-beech-soil | data/webs/terrestrial-forest/hainich-beech-soil.json | NEEDS FIXES | See F090 |
| hulshorsterzand-soil-succession | data/webs/terrestrial-forest/hulshorsterzand-soil-succession.json | PASS | All text read and recomputed from the web; source table opened. |
| jiron-dog-carrion | data/webs/terrestrial-forest/jiron-dog-carrion.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| nepenthes-albomarginata-web | data/webs/terrestrial-forest/nepenthes-albomarginata-web.json | NEEDS FIXES | See F090 |
| nepenthes-ampullaria-web | data/webs/terrestrial-forest/nepenthes-ampullaria-web.json | NEEDS FIXES | See F090 |
| osa-wet-toad-carrion | data/webs/terrestrial-forest/osa-wet-toad-carrion.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| oxshott-pine-insect-web | data/webs/terrestrial-forest/oxshott-pine-insect-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| rasca-forest-soil | data/webs/terrestrial-forest/rasca-forest-soil.json | NEEDS FIXES | See F046, F090 |
| sumatra-rainforest-energy-web | data/webs/terrestrial-forest/sumatra-rainforest-energy-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| team-tropical-mammal-webs | data/webs/terrestrial-forest/team-tropical-mammal-webs.json | PASS | All text read and recomputed from the web; source table opened. |
| trelease-woods-bird-web | data/webs/terrestrial-forest/trelease-woods-bird-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| bylot-island-tundra | data/webs/tundra/bylot-island-tundra.json | NEEDS FIXES | See F098 |
| herschel-island-tundra | data/webs/tundra/herschel-island-tundra.json | NEEDS FIXES | See F093 |
| high-himalaya-aeolian | data/webs/tundra/high-himalaya-aeolian.json | NEEDS FIXES | See F090, F096 |
| midtdalsbreen-pioneer | data/webs/tundra/midtdalsbreen-pioneer.json | NEEDS FIXES | See F090 |
| nenets-tundra | data/webs/tundra/nenets-tundra.json | NEEDS FIXES | See F093, F103 |
| qassinnguit-glacier-foreland | data/webs/tundra/qassinnguit-glacier-foreland.json | NEEDS FIXES | See F046, F096 |
| svalbard-metaweb | data/webs/tundra/svalbard-metaweb.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| yamal-tundra-web | data/webs/tundra/yamal-tundra-web.json | NEEDS FIXES | See F093 |
| zackenberg-arctic-web | data/webs/tundra/zackenberg-arctic-web.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| baia-da-onca | data/webs/wetland/baia-da-onca.json | PASS | All text read and recomputed from the web; source table opened. |
| culbin-sands-lagoon | data/webs/wetland/culbin-sands-lagoon.json | NEEDS FIXES | See F056, F064 |
| cypress-wetland | data/webs/wetland/cypress-wetland.json | PASS | All text read and recomputed from the web; source table opened. |
| florida-keys-mangrove-island-webs | data/webs/wetland/florida-keys-mangrove-island-webs.json | PASS | All text read and recomputed from the web; source table opened. |
| grand-caricaie-cladietum-control | data/webs/wetland/grand-caricaie-cladietum-control.json | NEEDS FIXES | See F035 |
| hwange-plankton-metaweb | data/webs/wetland/hwange-plankton-metaweb.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| laramie-basin-saline-wetlands | data/webs/wetland/laramie-basin-saline-wetlands.json | NEEDS FIXES | See F104 |
| los-monegros-salt-lakes | data/webs/wetland/los-monegros-salt-lakes.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| middle-parana-floodplain | data/webs/wetland/middle-parana-floodplain.json | PARTIAL | All text read; numbers about this web recomputed. Claims quoted from the paper not proven, paper not opened in full. |
| veta-la-palma-wetland | data/webs/wetland/veta-la-palma-wetland.json | NEEDS FIXES | See F055 |
| white-river-peatland-soils | data/webs/wetland/white-river-peatland-soils.json | NEEDS FIXES | See F064, F075, F090 |

## B1. Species pages joining more than one web (605)

| Item | File or detail | Status | Note |
|---|---|---|---|
| 3-spined-stickleback | 2 webs | PASS | every joined node read: same animal or equivalent group |
| acmaea-mitra | 2 webs | PASS | every joined node read: same animal or equivalent group |
| adelie-penguin | 3 webs | PASS | every joined node read: same animal or equivalent group |
| adult-chinook-salmon | 2 webs | PASS | every joined node read: same animal or equivalent group |
| adult-coho-salmon | 2 webs | PASS | every joined node read: same animal or equivalent group |
| adult-pollock | 2 webs | PASS | every joined node read: same animal or equivalent group |
| alderfly-larva | 2 webs | PASS | every joined node read: same animal or equivalent group |
| algae | 2 webs | PASS | every joined node read: same animal or equivalent group |
| american-plaice-flounders | 2 webs | PASS | every joined node read: same animal or equivalent group |
| amoebae | 2 webs | NEEDS FIXES | includes flagellates |
| amorphous-detritus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| amphibians | 2 webs | PASS | every joined node read: same animal or equivalent group |
| amphipods | 10 webs | PASS | every joined node read: same animal or equivalent group |
| amphipods-isopods | 3 webs | PASS | every joined node read: same animal or equivalent group |
| anchovies | 4 webs | PASS | every joined node read: same animal or equivalent group |
| anchovies-planktivores | 2 webs | PASS | every joined node read: same animal or equivalent group |
| anemones | 2 webs | PASS | every joined node read: same animal or equivalent group |
| anglerfish | 4 webs | PASS | every joined node read: same animal or equivalent group |
| anoetidae-sp-1 | 2 webs | PASS | every joined node read: same animal or equivalent group |
| anoetidae-sp-2 | 2 webs | PASS | every joined node read: same animal or equivalent group |
| antarctic-fur-seal | 3 webs | PASS | every joined node read: same animal or equivalent group |
| antarctic-minke-whale | 2 webs | PASS | every joined node read: same animal or equivalent group |
| ants | 4 webs | PASS | every joined node read: same animal or equivalent group |
| aquatic-fungi | 2 webs | PASS | every joined node read: same animal or equivalent group |
| aquatic-invertebrates | 2 webs | PASS | every joined node read: same animal or equivalent group |
| aquatic-macrophytes | 5 webs | PASS | every joined node read: same animal or equivalent group |
| arctic-char | 2 webs | PASS | every joined node read: same animal or equivalent group |
| arctic-cod | 7 webs | PASS | every joined node read: same animal or equivalent group |
| arctic-fox | 5 webs | PASS | every joined node read: same animal or equivalent group |
| argentine-hake | 2 webs | PASS | every joined node read: same animal or equivalent group |
| ariid-catfishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| armoured-oribatid-mites | 2 webs | PASS | every joined node read: same animal or equivalent group |
| arrow-worms | 2 webs | PASS | every joined node read: same animal or equivalent group |
| arthropods | 4 webs | PASS | every joined node read: same animal or equivalent group |
| atlantic-cod | 7 webs | PASS | every joined node read: same animal or equivalent group |
| atlantic-menhaden | 2 webs | PASS | every joined node read: same animal or equivalent group |
| attached-algae | 2 webs | PASS | every joined node read: same animal or equivalent group |
| bacteria | 28 webs | PASS | every joined node read: same animal or equivalent group |
| bacteria-eating-nematodes | 6 webs | PASS | every joined node read: same animal or equivalent group |
| baetis | 2 webs | PASS | every joined node read: same animal or equivalent group |
| baetis-mayflies | 4 webs | PASS | every joined node read: same animal or equivalent group |
| baetis-tricaudatus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| baleen-whales | 13 webs | PASS | every joined node read: same animal or equivalent group |
| barnacles | 3 webs | PASS | every joined node read: same animal or equivalent group |
| basking-shark | 2 webs | PASS | every joined node read: same animal or equivalent group |
| bathygobius-soporator | 2 webs | PASS | every joined node read: same animal or equivalent group |
| bay-mussel | 4 webs | PASS | every joined node read: same animal or equivalent group |
| bearded-seal | 2 webs | PASS | every joined node read: same animal or equivalent group |
| beluga | 3 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-algae | 4 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-amphipods | 3 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-arthropods | 2 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-crustaceans | 2 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-deposit-feeders | 2 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-detritus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-diatoms | 5 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-filter-feeders | 2 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-invertebrate-predators | 2 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-invertebrates | 12 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-predators | 2 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-producers | 6 webs | PASS | every joined node read: same animal or equivalent group |
| benthic-worms-infauna | 2 webs | PASS | every joined node read: same animal or equivalent group |
| benthopelagic-fishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| benthos | 6 webs | PASS | every joined node read: same animal or equivalent group |
| bighead-carp | 2 webs | PASS | every joined node read: same animal or equivalent group |
| birds | 10 webs | PASS | every joined node read: same animal or equivalent group |
| biting-midges-ceratopogonidae | 2 webs | PASS | every joined node read: same animal or equivalent group |
| bivalves | 13 webs | PASS | every joined node read: same animal or equivalent group |
| blackfly-larvae | 3 webs | PASS | every joined node read: same animal or equivalent group |
| blue-crab | 4 webs | PASS | every joined node read: same animal or equivalent group |
| blue-crabs | 3 webs | PASS | every joined node read: same animal or equivalent group |
| blue-whiting | 3 webs | PASS | every joined node read: same animal or equivalent group |
| blue-whiting-poor-cod | 2 webs | PASS | every joined node read: same animal or equivalent group |
| bluefish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| bonga-shad | 3 webs | PASS | every joined node read: same animal or equivalent group |
| bottlenose-dolphin | 3 webs | PASS | every joined node read: same animal or equivalent group |
| bottom-estuarine-fish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| bottom-fishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| bottom-invertebrates | 3 webs | PASS | every joined node read: same animal or equivalent group |
| bottom-feeding-fish | 4 webs | PASS | every joined node read: same animal or equivalent group |
| bottom-living-algae | 3 webs | PASS | every joined node read: same animal or equivalent group |
| bottom-living-algae-plants | 2 webs | PASS | every joined node read: same animal or equivalent group |
| bowhead-whale | 4 webs | PASS | every joined node read: same animal or equivalent group |
| braconid-wasps | 2 webs | PASS | every joined node read: same animal or equivalent group |
| breams-gurnards-other-bottom-fish | 3 webs | PASS | every joined node read: same animal or equivalent group |
| bristle-worms | 12 webs | PASS | every joined node read: same animal or equivalent group |
| bristle-worms-polychaetes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| brittle-stars | 4 webs | PASS | every joined node read: same animal or equivalent group |
| brook-trout | 2 webs | PASS | every joined node read: same animal or equivalent group |
| brown-bear | 2 webs | PASS | every joined node read: same animal or equivalent group |
| brown-trout | 9 webs | PASS | every joined node read: same animal or equivalent group |
| bryozoans | 2 webs | PASS | every joined node read: same animal or equivalent group |
| bullseye-puffer | 2 webs | PASS | every joined node read: same animal or equivalent group |
| cabezon | 2 webs | PASS | every joined node read: same animal or equivalent group |
| caddisfly-larvae | 4 webs | PASS | every joined node read: same animal or equivalent group |
| calanoid-copepods | 3 webs | PASS | every joined node read: same animal or equivalent group |
| california-killifish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| capelin | 3 webs | PASS | every joined node read: same animal or equivalent group |
| capelin-sand-lance | 2 webs | PASS | every joined node read: same animal or equivalent group |
| carangids | 3 webs | PASS | every joined node read: same animal or equivalent group |
| carcasses | 2 webs | PASS | every joined node read: same animal or equivalent group |
| carnivorous-polychaetes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| carnivorous-zooplankton | 3 webs | PASS | every joined node read: same animal or equivalent group |
| case-building-caddisflies | 2 webs | PASS | every joined node read: same animal or equivalent group |
| catfish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| catfishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| centipedes | 3 webs | PASS | every joined node read: same animal or equivalent group |
| central-mudminnow | 2 webs | NEEDS FIXES | merged with a shiner pool |
| cephalopods | 29 webs | PASS | every joined node read: same animal or equivalent group |
| cerebratulus-ribbon-worm | 2 webs | PASS | every joined node read: same animal or equivalent group |
| cetaceans | 3 webs | PASS | every joined node read: same animal or equivalent group |
| chironomid-larvae | 16 webs | PASS | every joined node read: same animal or equivalent group |
| chironomid-midges | 7 webs | PASS | every joined node read: same animal or equivalent group |
| chironomid-midges-unresolved | 2 webs | PASS | every joined node read: same animal or equivalent group |
| chitons | 2 webs | PASS | every joined node read: same animal or equivalent group |
| chub-mackerel | 3 webs | PASS | every joined node read: same animal or equivalent group |
| ciliates | 3 webs | PASS | every joined node read: same animal or equivalent group |
| cladocera | 2 webs | PASS | every joined node read: same animal or equivalent group |
| clams | 2 webs | PASS | every joined node read: same animal or equivalent group |
| clams-other-bivalves | 2 webs | PASS | every joined node read: same animal or equivalent group |
| collembola | 2 webs | PASS | every joined node read: same animal or equivalent group |
| comb-jellies | 5 webs | PASS | every joined node read: same animal or equivalent group |
| common-carp | 5 webs | PASS | every joined node read: same animal or equivalent group |
| common-periwinkle | 2 webs | PASS | every joined node read: same animal or equivalent group |
| common-snook | 2 webs | PASS | every joined node read: same animal or equivalent group |
| copepod-nauplii | 3 webs | PASS | every joined node read: same animal or equivalent group |
| copepoda | 2 webs | PASS | every joined node read: same animal or equivalent group |
| copepods | 18 webs | PASS | every joined node read: same animal or equivalent group |
| copepods-copepoda | 3 webs | PASS | every joined node read: same animal or equivalent group |
| corals | 4 webs | PASS | every joined node read: same animal or equivalent group |
| crabeater-seal | 3 webs | PASS | every joined node read: same animal or equivalent group |
| crabs | 13 webs | PASS | every joined node read: same animal or equivalent group |
| crabs-lobsters | 3 webs | PASS | every joined node read: same animal or equivalent group |
| crabs-shrimps | 2 webs | PASS | every joined node read: same animal or equivalent group |
| crabs-and-lobsters | 2 webs | PASS | every joined node read: same animal or equivalent group |
| crabs-shrimps-lobsters | 3 webs | PASS | every joined node read: same animal or equivalent group |
| crabs-shrimps-norway-lobster | 2 webs | PASS | every joined node read: same animal or equivalent group |
| crane-flies | 2 webs | PASS | every joined node read: same animal or equivalent group |
| crayfish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| creek-chub | 2 webs | PASS | every joined node read: same animal or equivalent group |
| croakers | 5 webs | PASS | every joined node read: same animal or equivalent group |
| crustaceans | 3 webs | PASS | every joined node read: same animal or equivalent group |
| cryptophytes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| cyanobacteria-blue-green-algae | 7 webs | PASS | every joined node read: same animal or equivalent group |
| cyclopoid-copepods | 5 webs | PASS | every joined node read: same animal or equivalent group |
| dasyhelea-nepenthicola | 2 webs | PASS | every joined node read: same animal or equivalent group |
| dead-organic-matter | 2 webs | PASS | every joined node read: same animal or equivalent group |
| dead-plants-animals | 2 webs | PASS | every joined node read: same animal or equivalent group |
| decomposer-saprotrophic-fungi | 3 webs | PASS | every joined node read: same animal or equivalent group |
| deepwater-fishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| deleatidium-mayflies | 2 webs | PASS | every joined node read: same animal or equivalent group |
| demersal-fish | 6 webs | PASS | every joined node read: same animal or equivalent group |
| deposit-feeders | 2 webs | PASS | every joined node read: same animal or equivalent group |
| dermasterias-leather-star | 2 webs | PASS | every joined node read: same animal or equivalent group |
| detritus | 134 webs | PASS | every joined node read: same animal or equivalent group |
| detritus-fishing-discards | 3 webs | PASS | every joined node read: same animal or equivalent group |
| detritus-eating-arthropods | 2 webs | PASS | every joined node read: same animal or equivalent group |
| diatoms | 16 webs | PASS | every joined node read: same animal or equivalent group |
| dinoflagellates | 4 webs | PASS | every joined node read: same animal or equivalent group |
| dinoflagellates-silicoflagellates | 2 webs | PASS | every joined node read: same animal or equivalent group |
| dissolved-organic-matter | 4 webs | PASS | every joined node read: same animal or equivalent group |
| diving-beetles | 2 webs | PASS | every joined node read: same animal or equivalent group |
| dog-snapper | 2 webs | PASS | every joined node read: same animal or equivalent group |
| dolphinfish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| dolphins | 10 webs | PASS | every joined node read: same animal or equivalent group |
| dragonflies-damselflies | 2 webs | PASS | every joined node read: same animal or equivalent group |
| dragonfly-damselfly-larvae | 2 webs | PASS | every joined node read: same animal or equivalent group |
| dragonfly-damselfly-nymphs | 2 webs | PASS | every joined node read: same animal or equivalent group |
| drifting-algae-bacteria | 2 webs | PASS | every joined node read: same animal or equivalent group |
| drums-croakers | 3 webs | PASS | every joined node read: same animal or equivalent group |
| earthworms | 5 webs | PASS | every joined node read: same animal or equivalent group |
| echinoderms | 6 webs | PASS | every joined node read: same animal or equivalent group |
| echinoderms-molluscs | 2 webs | PASS | every joined node read: same animal or equivalent group |
| eleotrid-sleepers | 2 webs | PASS | every joined node read: same animal or equivalent group |
| eleotris-sleepers | 2 webs | PASS | every joined node read: same animal or equivalent group |
| emperor-penguin | 3 webs | PASS | every joined node read: same animal or equivalent group |
| epibenthos | 3 webs | PASS | every joined node read: same animal or equivalent group |
| epiphyton | 3 webs | PASS | every joined node read: same animal or equivalent group |
| eriphia-gonagra | 2 webs | PASS | every joined node read: same animal or equivalent group |
| eurasian-otter | 3 webs | PASS | every joined node read: same animal or equivalent group |
| european-anchovy | 2 webs | PASS | every joined node read: same animal or equivalent group |
| european-eel | 6 webs | PASS | every joined node read: same animal or equivalent group |
| european-hake | 4 webs | PASS | every joined node read: same animal or equivalent group |
| european-sardine | 2 webs | PASS | every joined node read: same animal or equivalent group |
| european-sprat | 2 webs | PASS | every joined node read: same animal or equivalent group |
| falcons | 3 webs | PASS | every joined node read: same animal or equivalent group |
| fiddler-crabs | 4 webs | PASS | every joined node read: same animal or equivalent group |
| filamentous-algae | 6 webs | PASS | every joined node read: same animal or equivalent group |
| filamentous-green-algae | 2 webs | PASS | every joined node read: same animal or equivalent group |
| fine-detritus | 3 webs | PASS | every joined node read: same animal or equivalent group |
| fish-larvae | 3 webs | PASS | every joined node read: same animal or equivalent group |
| fish-eating-fish | 3 webs | PASS | every joined node read: same animal or equivalent group |
| fish-eating-waterbirds | 2 webs | PASS | every joined node read: same animal or equivalent group |
| fishery-discards | 3 webs | PASS | every joined node read: same animal or equivalent group |
| fishing-discards | 2 webs | PASS | every joined node read: same animal or equivalent group |
| flatfish | 9 webs | PASS | every joined node read: same animal or equivalent group |
| flatfishes | 10 webs | PASS | every joined node read: same animal or equivalent group |
| flatworms-turbellaria | 2 webs | PASS | every joined node read: same animal or equivalent group |
| flies | 2 webs | PASS | every joined node read: same animal or equivalent group |
| flounder | 3 webs | PASS | every joined node read: same animal or equivalent group |
| flukes-parasites | 2 webs | PASS | every joined node read: same animal or equivalent group |
| fly-larvae | 2 webs | PASS | every joined node read: same animal or equivalent group |
| flyingfishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| forage-fish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| forbs | 4 webs | PASS | every joined node read: same animal or equivalent group |
| freshwater-shrimps | 2 webs | PASS | every joined node read: same animal or equivalent group |
| freshwater-worms | 6 webs | PASS | every joined node read: same animal or equivalent group |
| fungal-feeding-nematodes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| fungi | 7 webs | PASS | every joined node read: same animal or equivalent group |
| fungus-eating-nematodes | 3 webs | PASS | every joined node read: same animal or equivalent group |
| gammarid-amphipods | 2 webs | PASS | every joined node read: same animal or equivalent group |
| gammarus-pulex | 3 webs | PASS | every joined node read: same animal or equivalent group |
| garfish-grey-mullets-round-sardinella | 2 webs | PASS | every joined node read: same animal or equivalent group |
| gastropods | 7 webs | PASS | every joined node read: same animal or equivalent group |
| gelatinous-zooplankton | 3 webs | PASS | every joined node read: same animal or equivalent group |
| geophagus-brasiliensis | 2 webs | PASS | every joined node read: same animal or equivalent group |
| giant-kelp | 2 webs | PASS | every joined node read: same animal or equivalent group |
| glaucous-gull | 2 webs | PASS | every joined node read: same animal or equivalent group |
| gobies | 7 webs | PASS | every joined node read: same animal or equivalent group |
| gobies-mojarras | 2 webs | PASS | every joined node read: same animal or equivalent group |
| grasshoppers-crickets | 2 webs | PASS | every joined node read: same animal or equivalent group |
| gray-snapper | 2 webs | PASS | every joined node read: same animal or equivalent group |
| gray-whale | 2 webs | PASS | every joined node read: same animal or equivalent group |
| grazing-caddisflies | 2 webs | PASS | every joined node read: same animal or equivalent group |
| grazing-zooplankton | 2 webs | PASS | every joined node read: same animal or equivalent group |
| green-red-algae | 2 webs | PASS | every joined node read: same animal or equivalent group |
| green-algae | 2 webs | PASS | every joined node read: same animal or equivalent group |
| green-heron | 2 webs | PASS | every joined node read: same animal or equivalent group |
| green-sea-turtle | 2 webs | PASS | every joined node read: same animal or equivalent group |
| greenland-halibut | 3 webs | PASS | every joined node read: same animal or equivalent group |
| greenland-halibut-40-40-cm | 2 webs | PASS | every joined node read: same animal or equivalent group |
| greenland-shark | 2 webs | PASS | every joined node read: same animal or equivalent group |
| grey-seal | 2 webs | PASS | every joined node read: same animal or equivalent group |
| grey-seals | 2 webs | PASS | every joined node read: same animal or equivalent group |
| ground-beetles | 3 webs | PASS | every joined node read: same animal or equivalent group |
| groupers | 3 webs | PASS | every joined node read: same animal or equivalent group |
| grunts | 3 webs | PASS | every joined node read: same animal or equivalent group |
| guanay-cormorants-boobies-pelicans | 2 webs | PASS | every joined node read: same animal or equivalent group |
| haddock | 5 webs | PASS | every joined node read: same animal or equivalent group |
| harbor-seal | 2 webs | PASS | every joined node read: same animal or equivalent group |
| harp-seals | 2 webs | PASS | every joined node read: same animal or equivalent group |
| harpacticoid-copepods | 3 webs | PASS | every joined node read: same animal or equivalent group |
| harvestmen | 2 webs | PASS | every joined node read: same animal or equivalent group |
| hermit-crabs | 2 webs | PASS | every joined node read: same animal or equivalent group |
| herring | 7 webs | PASS | every joined node read: same animal or equivalent group |
| heterotrophic-benthos | 2 webs | PASS | every joined node read: same animal or equivalent group |
| hister-beetles | 2 webs | PASS | every joined node read: same animal or equivalent group |
| hooded-seals | 2 webs | PASS | every joined node read: same animal or equivalent group |
| hoplias-malabaricus | 4 webs | PASS | every joined node read: same animal or equivalent group |
| horse-mackerel | 2 webs | PASS | every joined node read: same animal or equivalent group |
| horse-mackerels | 2 webs | PASS | every joined node read: same animal or equivalent group |
| hunting-caddisflies | 3 webs | PASS | every joined node read: same animal or equivalent group |
| hunting-midge-larvae | 4 webs | PASS | every joined node read: same animal or equivalent group |
| hunting-stoneflies | 2 webs | PASS | every joined node read: same animal or equivalent group |
| hunting-zooplankton | 3 webs | PASS | every joined node read: same animal or equivalent group |
| hydra | 2 webs | PASS | every joined node read: same animal or equivalent group |
| hydropsyche-caddisflies | 3 webs | PASS | every joined node read: same animal or equivalent group |
| hyperiid-amphipods | 3 webs | PASS | every joined node read: same animal or equivalent group |
| hypophthalmus-edentatus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| ice-algae | 5 webs | PASS | every joined node read: same animal or equivalent group |
| indian-mackerels | 2 webs | PASS | every joined node read: same animal or equivalent group |
| insects | 9 webs | PASS | every joined node read: same animal or equivalent group |
| jacks | 6 webs | PASS | every joined node read: same animal or equivalent group |
| jellyfish | 13 webs | PASS | every joined node read: same animal or equivalent group |
| jellyfishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| juvenile-pollock | 2 webs | PASS | every joined node read: same animal or equivalent group |
| killer-whale | 6 webs | PASS | every joined node read: same animal or equivalent group |
| krill | 10 webs | NEEDS FIXES | Antarctic krill merged with other krill species |
| lamp-shells | 2 webs | PASS | every joined node read: same animal or equivalent group |
| land-invertebrates | 3 webs | PASS | every joined node read: same animal or equivalent group |
| large-crustacea | 2 webs | PASS | every joined node read: same animal or equivalent group |
| large-crustaceans | 2 webs | PASS | every joined node read: same animal or equivalent group |
| large-hunting-snails | 2 webs | PASS | every joined node read: same animal or equivalent group |
| large-open-water-fishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| large-pelagic-fish | 3 webs | PASS | every joined node read: same animal or equivalent group |
| large-pelagics | 3 webs | NEEDS FIXES | Gironde seabreams with tunas |
| large-phytoplankton | 5 webs | PASS | every joined node read: same animal or equivalent group |
| large-sharks | 2 webs | PASS | every joined node read: same animal or equivalent group |
| large-zooplankton | 16 webs | PASS | every joined node read: same animal or equivalent group |
| laver-spire-shell | 2 webs | PASS | every joined node read: same animal or equivalent group |
| leaf-litter | 2 webs | PASS | every joined node read: same animal or equivalent group |
| leaf-litter-detritus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| leeches | 5 webs | PASS | every joined node read: same animal or equivalent group |
| lemmings | 3 webs | PASS | every joined node read: same animal or equivalent group |
| leopard-seal | 4 webs | PASS | every joined node read: same animal or equivalent group |
| lesser-sandeel | 2 webs | PASS | every joined node read: same animal or equivalent group |
| lichens | 3 webs | PASS | every joined node read: same animal or equivalent group |
| limpets | 3 webs | PASS | every joined node read: same animal or equivalent group |
| lizardfish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| lizardfishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| loggerhead-turtle | 4 webs | PASS | every joined node read: same animal or equivalent group |
| loricariid-catfishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mackerel | 5 webs | PASS | every joined node read: same animal or equivalent group |
| mackerel-icefish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mackerels-horse-mackerels | 3 webs | PASS | every joined node read: same animal or equivalent group |
| macroalgae | 8 webs | PASS | every joined node read: same animal or equivalent group |
| macroalgae-seagrass | 2 webs | PASS | every joined node read: same animal or equivalent group |
| macrobenthos | 10 webs | PASS | every joined node read: same animal or equivalent group |
| macrophytes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mangroves | 3 webs | PASS | every joined node read: same animal or equivalent group |
| mantis-shrimps | 2 webs | PASS | every joined node read: same animal or equivalent group |
| marine-mammals | 9 webs | PASS | every joined node read: same animal or equivalent group |
| marine-silverside | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mayflies | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mayfly-nymphs | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mediterranean-monk-seal | 2 webs | PASS | every joined node read: same animal or equivalent group |
| medium-zooplankton | 2 webs | PASS | every joined node read: same animal or equivalent group |
| meiofauna | 15 webs | PASS | every joined node read: same animal or equivalent group |
| menhaden | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mesopelagic-fishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mesopelagics | 2 webs | PASS | every joined node read: same animal or equivalent group |
| micro-mesozooplankton | 2 webs | PASS | every joined node read: same animal or equivalent group |
| micro-zooplankton | 2 webs | PASS | every joined node read: same animal or equivalent group |
| microcrustaceans | 2 webs | PASS | every joined node read: same animal or equivalent group |
| microphytobenthos | 10 webs | PASS | every joined node read: same animal or equivalent group |
| micropogonias-furnieri | 2 webs | PASS | every joined node read: same animal or equivalent group |
| microzooplankton | 10 webs | PASS | every joined node read: same animal or equivalent group |
| midge-larvae | 2 webs | PASS | every joined node read: same animal or equivalent group |
| milkfish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| millipedes | 3 webs | PASS | every joined node read: same animal or equivalent group |
| millipedes-woodlice | 2 webs | PASS | every joined node read: same animal or equivalent group |
| minnow | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mites | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mitopus-morio | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mojarras | 3 webs | PASS | every joined node read: same animal or equivalent group |
| molluscs | 6 webs | PASS | every joined node read: same animal or equivalent group |
| montagu-s-blenny | 2 webs | PASS | every joined node read: same animal or equivalent group |
| morays-eels | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mosquitoes | 3 webs | PASS | every joined node read: same animal or equivalent group |
| moss-mites | 5 webs | PASS | every joined node read: same animal or equivalent group |
| mosses | 5 webs | PASS | every joined node read: same animal or equivalent group |
| mountain-hare | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mud-algae | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mud-eating-worms | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mullet | 4 webs | PASS | every joined node read: same animal or equivalent group |
| mullets | 12 webs | PASS | every joined node read: same animal or equivalent group |
| mycorrhizal-fungi | 3 webs | PASS | every joined node read: same animal or equivalent group |
| myctophids | 2 webs | PASS | every joined node read: same animal or equivalent group |
| mysids | 4 webs | PASS | every joined node read: same animal or equivalent group |
| narwhal | 2 webs | PASS | every joined node read: same animal or equivalent group |
| needlefishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| nematode-eating-mites | 3 webs | PASS | every joined node read: same animal or equivalent group |
| nematode-feeding-mites | 2 webs | PASS | every joined node read: same animal or equivalent group |
| nematodes | 5 webs | PASS | every joined node read: same animal or equivalent group |
| nematodes-nematoda | 2 webs | PASS | every joined node read: same animal or equivalent group |
| net-spinning-caddisflies | 4 webs | PASS | every joined node read: same animal or equivalent group |
| new-zealand-mud-snail | 2 webs | PASS | every joined node read: same animal or equivalent group |
| nile-crocodile | 2 webs | PASS | every joined node read: same animal or equivalent group |
| nile-perch | 2 webs | PASS | every joined node read: same animal or equivalent group |
| nile-tilapia | 3 webs | PASS | every joined node read: same animal or equivalent group |
| octopus-squid | 2 webs | PASS | every joined node read: same animal or equivalent group |
| octopus-octopus-mimus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| octopus-cuttlefish-squid | 4 webs | PASS | every joined node read: same animal or equivalent group |
| older-organic-debris | 2 webs | PASS | every joined node read: same animal or equivalent group |
| oligochaete-worms | 6 webs | PASS | every joined node read: same animal or equivalent group |
| omalogyra-atomus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| omnivore-fishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| omnivorous-fishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| omnivorous-nematodes | 3 webs | PASS | every joined node read: same animal or equivalent group |
| orange-roughy | 2 webs | PASS | every joined node read: same animal or equivalent group |
| ostracods | 5 webs | PASS | every joined node read: same animal or equivalent group |
| other-birds | 2 webs | PASS | every joined node read: same animal or equivalent group |
| other-bottom-animals | 2 webs | PASS | every joined node read: same animal or equivalent group |
| other-bottom-fishes | 4 webs | PASS | every joined node read: same animal or equivalent group |
| other-bottom-invertebrates | 3 webs | PASS | every joined node read: same animal or equivalent group |
| other-demersal-fishes | 4 webs | PASS | every joined node read: same animal or equivalent group |
| other-filter-feeders | 2 webs | PASS | every joined node read: same animal or equivalent group |
| other-fish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| other-fishes | 4 webs | PASS | every joined node read: same animal or equivalent group |
| other-fungus-eating-mites | 3 webs | PASS | every joined node read: same animal or equivalent group |
| other-mayflies | 2 webs | PASS | every joined node read: same animal or equivalent group |
| other-omnivores | 2 webs | PASS | every joined node read: same animal or equivalent group |
| other-parasites | 2 webs | PASS | every joined node read: same animal or equivalent group |
| other-pelagic-fish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| other-pelagic-fishes | 3 webs | PASS | every joined node read: same animal or equivalent group |
| other-seabirds | 2 webs | PASS | every joined node read: same animal or equivalent group |
| other-segmented-worms | 3 webs | PASS | every joined node read: same animal or equivalent group |
| other-shrimps | 2 webs | PASS | every joined node read: same animal or equivalent group |
| owls | 2 webs | PASS | every joined node read: same animal or equivalent group |
| pacific-cod | 3 webs | PASS | every joined node read: same animal or equivalent group |
| pacific-hake | 2 webs | PASS | every joined node read: same animal or equivalent group |
| pacific-herring | 4 webs | PASS | every joined node read: same animal or equivalent group |
| pacific-jack-mackerel | 2 webs | PASS | every joined node read: same animal or equivalent group |
| pacific-salmon | 2 webs | PASS | every joined node read: same animal or equivalent group |
| pacific-sardine | 2 webs | PASS | every joined node read: same animal or equivalent group |
| pacific-walrus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| pagurus-sp | 2 webs | PASS | every joined node read: same animal or equivalent group |
| parrotfish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| passerines | 5 webs | PASS | every joined node read: same animal or equivalent group |
| pelagic-fish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| pelagic-planktivorous-fish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| pelagic-sharks | 2 webs | PASS | every joined node read: same animal or equivalent group |
| penaeid-shrimps | 2 webs | PASS | every joined node read: same animal or equivalent group |
| people | 3 webs | PASS | every joined node read: same animal or equivalent group |
| periphyton | 6 webs | PASS | every joined node read: same animal or equivalent group |
| perla-stonefly | 2 webs | PASS | every joined node read: same animal or equivalent group |
| peruvian-scallop-argopecten-purpuratus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| phantom-midge-larvae | 2 webs | PASS | every joined node read: same animal or equivalent group |
| phytoplankton | 131 webs | PASS | every joined node read: same animal or equivalent group |
| picarels-bogue | 4 webs | PASS | every joined node read: same animal or equivalent group |
| pike | 3 webs | PASS | every joined node read: same animal or equivalent group |
| pinfish | 3 webs | FAIL | joins two different fish |
| piscivorous-fish | 5 webs | PASS | every joined node read: same animal or equivalent group |
| piscivorous-fishes | 3 webs | PASS | every joined node read: same animal or equivalent group |
| piscivorous-small-pelagics | 2 webs | PASS | every joined node read: same animal or equivalent group |
| planktivorous-fish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| planktivorous-small-pelagics | 2 webs | PASS | every joined node read: same animal or equivalent group |
| plankton | 5 webs | PASS | every joined node read: same animal or equivalent group |
| plankton-eating-fish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| plankton-eating-fishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| plant-root-beetles | 2 webs | NEEDS FIXES | includes nematodes and moth larvae |
| plant-fragments | 3 webs | PASS | every joined node read: same animal or equivalent group |
| plant-roots | 6 webs | NEEDS FIXES | includes root exudates |
| plant-eating-zooplankton | 2 webs | PASS | every joined node read: same animal or equivalent group |
| polar-bear | 5 webs | PASS | every joined node read: same animal or equivalent group |
| polychaetes | 8 webs | PASS | every joined node read: same animal or equivalent group |
| polychaetes-other-benthic-invertebrates | 2 webs | PASS | every joined node read: same animal or equivalent group |
| polychaetes-polychaeta | 2 webs | PASS | every joined node read: same animal or equivalent group |
| pond-detritus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| ponyfishes | 3 webs | PASS | every joined node read: same animal or equivalent group |
| prawns-shrimps | 3 webs | PASS | every joined node read: same animal or equivalent group |
| predatory-crabs | 2 webs | PASS | every joined node read: same animal or equivalent group |
| predatory-mites | 7 webs | PASS | every joined node read: same animal or equivalent group |
| predatory-nematodes | 5 webs | PASS | every joined node read: same animal or equivalent group |
| predatory-springtails | 3 webs | PASS | every joined node read: same animal or equivalent group |
| priapulid-worms | 3 webs | PASS | every joined node read: same animal or equivalent group |
| primary-producers | 3 webs | PASS | every joined node read: same animal or equivalent group |
| protists | 2 webs | PASS | every joined node read: same animal or equivalent group |
| protozoa | 5 webs | PASS | every joined node read: same animal or equivalent group |
| ptarmigans | 3 webs | PASS | every joined node read: same animal or equivalent group |
| pufferfish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| puma | 2 webs | PASS | every joined node read: same animal or equivalent group |
| purple-top-shell | 2 webs | PASS | every joined node read: same animal or equivalent group |
| raccoon | 3 webs | PASS | every joined node read: same animal or equivalent group |
| ragworm | 3 webs | PASS | every joined node read: same animal or equivalent group |
| rays | 10 webs | PASS | every joined node read: same animal or equivalent group |
| rays-sharks | 2 webs | PASS | every joined node read: same animal or equivalent group |
| rays-skates | 2 webs | PASS | every joined node read: same animal or equivalent group |
| recently-drowned-insects | 2 webs | PASS | every joined node read: same animal or equivalent group |
| red-drum | 4 webs | PASS | every joined node read: same animal or equivalent group |
| red-fox | 5 webs | PASS | every joined node read: same animal or equivalent group |
| red-mullets | 3 webs | PASS | every joined node read: same animal or equivalent group |
| redfish | 6 webs | PASS | every joined node read: same animal or equivalent group |
| reef-sharks | 2 webs | PASS | every joined node read: same animal or equivalent group |
| reindeer | 3 webs | PASS | every joined node read: same animal or equivalent group |
| rhamdia-quelen | 2 webs | PASS | every joined node read: same animal or equivalent group |
| ribbon-worms | 2 webs | PASS | every joined node read: same animal or equivalent group |
| ribbon-worms-nemertea | 2 webs | PASS | every joined node read: same animal or equivalent group |
| riffle-beetles | 2 webs | PASS | every joined node read: same animal or equivalent group |
| ringed-seal | 3 webs | PASS | every joined node read: same animal or equivalent group |
| river-limpet | 2 webs | PASS | every joined node read: same animal or equivalent group |
| river-prawns | 2 webs | PASS | every joined node read: same animal or equivalent group |
| roach | 2 webs | PASS | every joined node read: same animal or equivalent group |
| rock-crabs-swimming-crabs | 2 webs | PASS | every joined node read: same animal or equivalent group |
| root-vole | 3 webs | PASS | every joined node read: same animal or equivalent group |
| root-eating-nematodes | 3 webs | PASS | every joined node read: same animal or equivalent group |
| root-feeding-nematodes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| rotifers | 3 webs | PASS | every joined node read: same animal or equivalent group |
| rough-legged-hawk | 4 webs | PASS | every joined node read: same animal or equivalent group |
| rove-beetles | 2 webs | PASS | every joined node read: same animal or equivalent group |
| sablefish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| saithe | 4 webs | PASS | every joined node read: same animal or equivalent group |
| salps | 5 webs | PASS | every joined node read: same animal or equivalent group |
| sanderling | 2 webs | PASS | every joined node read: same animal or equivalent group |
| sardine | 2 webs | PASS | every joined node read: same animal or equivalent group |
| sardinellas | 2 webs | PASS | every joined node read: same animal or equivalent group |
| sardines | 2 webs | PASS | every joined node read: same animal or equivalent group |
| scads | 2 webs | PASS | every joined node read: same animal or equivalent group |
| scartella-cristata | 2 webs | PASS | every joined node read: same animal or equivalent group |
| scavengers | 2 webs | PASS | every joined node read: same animal or equivalent group |
| schizodon-borellii | 2 webs | PASS | every joined node read: same animal or equivalent group |
| sea-catfish | 3 webs | PASS | every joined node read: same animal or equivalent group |
| sea-catfishes | 5 webs | PASS | every joined node read: same animal or equivalent group |
| sea-cucumbers | 3 webs | PASS | every joined node read: same animal or equivalent group |
| sea-lettuce | 2 webs | PASS | every joined node read: same animal or equivalent group |
| sea-lions-fur-seals | 3 webs | PASS | every joined node read: same animal or equivalent group |
| sea-lions-seals | 2 webs | PASS | every joined node read: same animal or equivalent group |
| sea-otter | 5 webs | PASS | every joined node read: same animal or equivalent group |
| sea-stars | 3 webs | PASS | every joined node read: same animal or equivalent group |
| sea-turtles | 6 webs | PASS | every joined node read: same animal or equivalent group |
| sea-urchins | 10 webs | PASS | every joined node read: same animal or equivalent group |
| sea-urchins-clams-other-bottom-animals | 2 webs | PASS | every joined node read: same animal or equivalent group |
| sea-urchins-sea-stars-relatives | 2 webs | PASS | every joined node read: same animal or equivalent group |
| seabed-animals | 3 webs | PASS | every joined node read: same animal or equivalent group |
| seabirds | 37 webs | PASS | every joined node read: same animal or equivalent group |
| seabirds-penguins | 2 webs | PASS | every joined node read: same animal or equivalent group |
| seabreams | 2 webs | PASS | every joined node read: same animal or equivalent group |
| seagrass | 6 webs | PASS | every joined node read: same animal or equivalent group |
| seals | 3 webs | PASS | every joined node read: same animal or equivalent group |
| seals-sea-lions | 2 webs | PASS | every joined node read: same animal or equivalent group |
| seaweeds | 7 webs | PASS | every joined node read: same animal or equivalent group |
| sedges-and-grasses | 4 webs | PASS | every joined node read: same animal or equivalent group |
| sediment-detritus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| shanny | 2 webs | PASS | every joined node read: same animal or equivalent group |
| sharks | 13 webs | PASS | every joined node read: same animal or equivalent group |
| sharks-rays | 12 webs | PASS | every joined node read: same animal or equivalent group |
| sharks-skates-rays | 4 webs | PASS | every joined node read: same animal or equivalent group |
| sheepshead | 2 webs | PASS | every joined node read: same animal or equivalent group |
| shell-less-molluscs | 2 webs | PASS | every joined node read: same animal or equivalent group |
| shore-crab | 5 webs | PASS | every joined node read: same animal or equivalent group |
| shorebirds | 8 webs | PASS | every joined node read: same animal or equivalent group |
| shrimp | 7 webs | PASS | every joined node read: same animal or equivalent group |
| shrimps | 24 webs | NEEDS FIXES | brown shrimp merged with penaeids |
| shrimps-crabs-other-crustaceans | 2 webs | PASS | every joined node read: same animal or equivalent group |
| silver-carp | 2 webs | PASS | every joined node read: same animal or equivalent group |
| simulium-vittatum | 2 webs | PASS | every joined node read: same animal or equivalent group |
| siphonoperla-stonefly | 2 webs | PASS | every joined node read: same animal or equivalent group |
| skates | 3 webs | PASS | every joined node read: same animal or equivalent group |
| skates-sculpins | 2 webs | PASS | every joined node read: same animal or equivalent group |
| skuas | 3 webs | PASS | every joined node read: same animal or equivalent group |
| slugs-snails | 2 webs | PASS | every joined node read: same animal or equivalent group |
| small-benthos | 2 webs | PASS | every joined node read: same animal or equivalent group |
| small-bottom-crustaceans | 2 webs | PASS | every joined node read: same animal or equivalent group |
| small-bottom-fish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| small-bottom-invertebrates | 3 webs | PASS | every joined node read: same animal or equivalent group |
| small-cladocerans | 2 webs | PASS | every joined node read: same animal or equivalent group |
| small-crustaceans | 4 webs | PASS | every joined node read: same animal or equivalent group |
| small-demersal-fish | 5 webs | PASS | every joined node read: same animal or equivalent group |
| small-fish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| small-hunting-snails | 2 webs | PASS | every joined node read: same animal or equivalent group |
| small-mammals | 2 webs | PASS | every joined node read: same animal or equivalent group |
| small-omnivorous-fishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| small-pelagic-fish | 7 webs | PASS | every joined node read: same animal or equivalent group |
| small-pelagic-fishes | 2 webs | PASS | every joined node read: same animal or equivalent group |
| small-pelagics | 3 webs | PASS | every joined node read: same animal or equivalent group |
| small-phytoplankton | 4 webs | PASS | every joined node read: same animal or equivalent group |
| small-rotifers | 2 webs | PASS | every joined node read: same animal or equivalent group |
| small-zooplankton | 18 webs | PASS | every joined node read: same animal or equivalent group |
| snails | 5 webs | PASS | every joined node read: same animal or equivalent group |
| snails-bivalves | 2 webs | PASS | every joined node read: same animal or equivalent group |
| snapper | 2 webs | PASS | every joined node read: same animal or equivalent group |
| snappers | 5 webs | PASS | every joined node read: same animal or equivalent group |
| snappers-groupers | 3 webs | PASS | every joined node read: same animal or equivalent group |
| snappers-grunts | 2 webs | PASS | every joined node read: same animal or equivalent group |
| snoek | 2 webs | PASS | every joined node read: same animal or equivalent group |
| snooks | 4 webs | PASS | every joined node read: same animal or equivalent group |
| snow-bunting | 2 webs | PASS | every joined node read: same animal or equivalent group |
| snowy-owl | 3 webs | PASS | every joined node read: same animal or equivalent group |
| soil-amoebae | 3 webs | PASS | every joined node read: same animal or equivalent group |
| soil-flagellates | 3 webs | PASS | every joined node read: same animal or equivalent group |
| soil-organic-matter | 2 webs | PASS | every joined node read: same animal or equivalent group |
| sole-plaice | 2 webs | PASS | every joined node read: same animal or equivalent group |
| southern-elephant-seal | 2 webs | PASS | every joined node read: same animal or equivalent group |
| southern-k-ura | 2 webs | PASS | every joined node read: same animal or equivalent group |
| spanish-mackerels | 3 webs | PASS | every joined node read: same animal or equivalent group |
| sperm-whale | 3 webs | PASS | every joined node read: same animal or equivalent group |
| sphaeromatid-isopods | 2 webs | PASS | every joined node read: same animal or equivalent group |
| spiders | 5 webs | PASS | every joined node read: same animal or equivalent group |
| spiny-dogfish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| sponges | 5 webs | PASS | every joined node read: same animal or equivalent group |
| spot-atlantic-croaker | 2 webs | PASS | every joined node read: same animal or equivalent group |
| springtails | 4 webs | PASS | every joined node read: same animal or equivalent group |
| springtails-symphylans | 3 webs | PASS | every joined node read: same animal or equivalent group |
| squid | 14 webs | PASS | every joined node read: same animal or equivalent group |
| squid-cuttlefish-octopus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| squids | 5 webs | PASS | every joined node read: same animal or equivalent group |
| steller-sea-lion | 2 webs | PASS | every joined node read: same animal or equivalent group |
| stingrays | 2 webs | PASS | every joined node read: same animal or equivalent group |
| stoat | 4 webs | PASS | every joined node read: same animal or equivalent group |
| stream-detritus | 3 webs | PASS | every joined node read: same animal or equivalent group |
| striped-bass | 3 webs | PASS | every joined node read: same animal or equivalent group |
| striped-shore-crab | 2 webs | PASS | every joined node read: same animal or equivalent group |
| striped-snakehead | 3 webs | PASS | every joined node read: same animal or equivalent group |
| suprabenthos | 2 webs | PASS | every joined node read: same animal or equivalent group |
| tank-goby | 2 webs | PASS | every joined node read: same animal or equivalent group |
| tanypodinae-midges | 3 webs | PASS | every joined node read: same animal or equivalent group |
| terns | 3 webs | PASS | every joined node read: same animal or equivalent group |
| terrestrial-insects | 5 webs | PASS | every joined node read: same animal or equivalent group |
| terrestrial-invertebrates | 3 webs | PASS | every joined node read: same animal or equivalent group |
| threadfins | 2 webs | PASS | every joined node read: same animal or equivalent group |
| tilapias | 5 webs | PASS | every joined node read: same animal or equivalent group |
| toothed-whales | 4 webs | PASS | every joined node read: same animal or equivalent group |
| toothed-whales-dolphins | 5 webs | PASS | every joined node read: same animal or equivalent group |
| tripteroides-bambusa | 2 webs | PASS | every joined node read: same animal or equivalent group |
| tripteroides-tenax | 2 webs | PASS | every joined node read: same animal or equivalent group |
| tunas | 2 webs | PASS | every joined node read: same animal or equivalent group |
| tunas-swordfish-bonito-amberjack | 2 webs | PASS | every joined node read: same animal or equivalent group |
| tundra-gulls | 2 webs | PASS | every joined node read: same animal or equivalent group |
| tundra-shrubs | 4 webs | PASS | every joined node read: same animal or equivalent group |
| turtles | 2 webs | PASS | every joined node read: same animal or equivalent group |
| wading-birds | 2 webs | PASS | every joined node read: same animal or equivalent group |
| walrus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| walrus-bearded-seals | 2 webs | PASS | every joined node read: same animal or equivalent group |
| water-birds | 2 webs | PASS | every joined node read: same animal or equivalent group |
| water-boatmen | 5 webs | PASS | every joined node read: same animal or equivalent group |
| water-fleas | 3 webs | PASS | every joined node read: same animal or equivalent group |
| water-mites | 2 webs | PASS | every joined node read: same animal or equivalent group |
| water-plants | 6 webs | PASS | every joined node read: same animal or equivalent group |
| water-column-detritus | 2 webs | PASS | every joined node read: same animal or equivalent group |
| waterbirds | 2 webs | PASS | every joined node read: same animal or equivalent group |
| waterfowl | 3 webs | PASS | every joined node read: same animal or equivalent group |
| web-building-spiders | 2 webs | PASS | every joined node read: same animal or equivalent group |
| weddell-seal | 2 webs | PASS | every joined node read: same animal or equivalent group |
| west-african-ladyfish | 2 webs | PASS | every joined node read: same animal or equivalent group |
| whales-dolphins | 3 webs | PASS | every joined node read: same animal or equivalent group |
| whirligig-beetles | 2 webs | PASS | every joined node read: same animal or equivalent group |
| white-blue-shrimp | 3 webs | PASS | every joined node read: same animal or equivalent group |
| wild-bivalves | 2 webs | PASS | every joined node read: same animal or equivalent group |
| winter-flounder | 2 webs | PASS | every joined node read: same animal or equivalent group |
| wolverine | 3 webs | PASS | every joined node read: same animal or equivalent group |
| young-chinook-salmon | 2 webs | PASS | every joined node read: same animal or equivalent group |
| young-coho-salmon | 2 webs | PASS | every joined node read: same animal or equivalent group |
| zoobenthos | 3 webs | PASS | every joined node read: same animal or equivalent group |
| zooplankton | 84 webs | PASS | every joined node read: same animal or equivalent group |
| zooplankton-large-small | 4 webs | PASS | every joined node read: same animal or equivalent group |

## B2. About page sources (250)

| Item | File or detail | Status | Note |
|---|---|---|---|
| Prince William Sound |  | NEEDS FIXES | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: foodwebviz year/volume/pages wrong |
| Chesapeake Bay |  | NEEDS FIXES | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: foodwebviz year/volume/pages wrong |
| Tuesday Lake |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Little Rock Lake |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Shortgrass Prairie |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Serengeti |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Cypress Wetland |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Weddell Sea |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Tapajós River |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Southern Benguela |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Northern Benguela |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Banc d'Arguin & Mauritanian Shelf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Sene-Gambian Shelf |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Magellanic/Fuegian Steppe |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Bamboung Bolong |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Namib Fog-Plant Oases |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 2 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Gazi Bay |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| San José Dog Carrion |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Celestún Lagoon |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Términos Lagoon Seagrass & Mangrove |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Chantuto-Panzacola Lagoons |  | NEEDS FIXES | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: paper title is not the real title |
| Carretas-Pereyra Lagoons |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Huizache-Caimanero Lagoons |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Mandinga Lagoon |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Osa Toad Carrion |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Barents Sea |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Uvea Atoll |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| French Frigate Shoals |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Mont Saint Michel Bay |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| West Greenland Shelf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Hudson Bay |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Baffin Bay |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Eastern Chukchi Sea |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Eastern Bering Sea |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Western Bering Sea |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Beaufort Sea |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Midtdalsbreen Glacier Foreland |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Freeling Springs |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 3 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Gulf of California Desert Islands |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Boolcoomatta Brown Web |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 4 DOI citation(s) match; 10 citation(s) without DOI not opened yet |
| Gironde Estuary |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Veta la Palma Wetland |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  Link differs from the web source link. |
| Bahía Málaga |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| High Himalaya (Everest–Makalu) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Brouage Mudflat |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Qassinnguit Glacier Foreland |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Râşca Beech Forest Soil |  | NEEDS FIXES | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: Potapov pages wrong |
| Hwange Savanna Waterholes |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Seine Estuary (Southern Channel) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Gulf of Nicoya |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Golfo Dulce |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Aiguillon Cove |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Pearl River Estuary |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Culbin Sands Lagoon |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 3 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Ythan Estuary |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Lough Hyne |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Java Sea (North Coast of Central Java) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Celtic Sea Shelf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Northern Oman Sea |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Gulf of Thailand (1980) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| East Scotia Ridge Vents |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Guaymas Basin Seep Clam Bed |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Baltic Sea (Baltic Proper) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Gulf of Mexico Cold-Seep Macrobenthos |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Scotch Broom Scrub (Silwood Park) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| San Jorge Gulf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Hainich Beech Forest Soil |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Río de la Plata |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| San Simón Bay |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| La Muerte Salt Lake |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Chaco Serrano Forest Interior |  | NEEDS FIXES | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: zenodo.8277940 does not exist |
| Middle Paraná Floodplain |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Bylot Island Tundra |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Azerbaijan Forest–Steppe Mosaic |  | FAIL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 2 dataset DOIs, incl. the source link, do not exist |
| Nepenthes albomarginata Pitcher Web |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Laramie Basin Saline Wetlands |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Bandon Bay (2016) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Hauraki Gulf (baseline model) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Otago Harbour Intertidal Mudflats |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Kerguelen Plateau |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Taputeranga Marine Reserve (pre-reserve 2008) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| East Bass Strait (1994) |  | NEEDS FIXES | Listed under another name than the web itself (F058) |
| North West Shelf (late 1980s) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Chatham Rise |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Mae Klong Estuary (2005–2006) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Puakō Reef (West Hawaiʻi) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Danajon Bank Reef |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Białowieża Summer Vertebrate Predator–Prey Web |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Santa Barbara Channel Kelp Forest |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Baía da Onça Oxbow Lake |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Itaipu Reservoir |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Ivishak Spring Stream |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Western Aleutians Sea Otter–Urchin Web |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Aleutian Islands (1963) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Torch Bay Rocky Intertidal |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Grande Cariçaie Marsh (Unmown Cladietum) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Angolan Shelf (1986) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Ross Sea Continental Shelf |  | NEEDS FIXES | Listed under another name than the web itself (F058) |
| Western Antarctic Peninsula (late 1990s baseline) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Potter Cove |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Cananéia Atlantic Forest Streams |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Coorong South Lagoon |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Port Phillip Bay |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet Link differs from the web source link. |
| Lerderderg River (Site A, May 1985) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Moreton Bay (1990 baseline) |  | NEEDS FIXES | Listed under another name than the web itself (F058) |
| Mulgrave River (Wet Tropics) |  | NEEDS FIXES | Listed under another name than the web itself (F058) |
| Tasmanian Seamounts Marine Reserve |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet Link differs from the web source link. |
| Tasmanian Waters |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet Link differs from the web source link. |
| Caeté Mangrove Estuary |  | NEEDS FIXES | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: one cited title altered Link differs from the web source link. |
| Potreirinho Creek |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| São Paulo Tide Pool CGP3 |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Ubatuba Tide Pool PGUBP3 |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Rocas Atoll Reef (2012 baseline) |  | NEEDS FIXES | Listed under another name than the web itself (F058) |
| Sirinhaém River Estuary (2013) |  | NEEDS FIXES | Listed under another name than the web itself (F058) |
| Sítios Novos Reservoir (EcoBase #744 static model) |  | NEEDS FIXES | Listed under another name than the web itself (F058) |
| Ceará Tide Pool GJBP1 (Guajirú) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Bridge Brook Lake |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Broadstone Stream |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Upper Peirce Reservoir (Singapore) |  | NEEDS FIXES | Listed under another name than the web itself (F058) |
| Herschel Island Tundra |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Eastern Scotian Shelf 1980–1985 |  | NEEDS FIXES | Listed under another name than the web itself (F058) |
| Newfoundland–Labrador Shelf 2J3KL (1985–1987) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Northern Gulf of St. Lawrence 1985–1987 |  | NEEDS FIXES | Listed under another name than the web itself (F058) |
| St. Lawrence Tide Pool PP2I3 (Pointe-au-Père) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| White River Sphagnum Fen Soil |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Northern South China Sea Continental Shelf (1970s) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Danjiangkou Reservoir |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Lake Qiandaohu |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| River Cam Fish Community |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Yellow River Estuary |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Great Slave Lake |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| River Rheidol Main Stream |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Barra del Chuy Sandy Beach |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Gulf of Gabès |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Sumatra Lowland Rainforest |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Volcán Barva Forest Mammals |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Lake Malawi |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Icelandic Waters |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Northern Humboldt Current |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Independencia Bay |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Sechura Bay |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Faroe Islands Shelf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Zackenberg Valley |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Svalbard Tundra & Sea |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Lake Trichonis |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Pagasitikos Gulf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Thermaikos Gulf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Gulf of Corinth |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Gearagh Forest Floor |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| South Georgia Shelf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Southern Scotia Sea |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Falkland Shelf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Sanak Island Shore |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Narragansett Bay |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Northeastern Venezuela Shelf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Llanos Streams |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Leyte Gulf Reefs |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Laguna de Bay in the Fish Pen Years, 1980 |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Visayan Sea |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Bolinao Reef Flat |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Porto da Cruz Tide Pool |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Cape Verde Shelf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Madeira Open Ocean |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Azores Open Ocean (1997) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Mondego Eelgrass Meadow |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Lourinhã Coast Tide Pool |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Portuguese Continental Shelf |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Xin-Huwei River Estuary |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Tapong Bay Lagoon |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Lake Malawi Rocky Shore |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Oxshott Heath Pines |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Welsh Dee Tributaries |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Yorkshire River Beds, 1929 |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Hardknott Gill |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Mill Stream |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Mount Batten Rock Pool |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| North Sea in 1981 |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Western English Channel (1994) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Tropical Open Ocean |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| Eastern Tropical Pacific Tuna Grounds |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Pacific Upwelling Plankton |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Skipwith Pond |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Crystal River Bay |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| St. Marks Seagrass Meadow, Winter |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Florida Keys Mangrove Island E2 |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Apalachicola Bay |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Florida Bay |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Sapelo Island Salt Marsh |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Long Island Estuary, 1967 |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 2 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Cape Ann Mudflat |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Pamlico River Estuary |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| Barnegat Bay (1981) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Gulf of Maine (1977–1986) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Cape Flattery Rocky Shore |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Northern California Current, 2003 |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Oregon & Washington Coast in the 1983 El Niño |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Strait of Georgia (1950) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Upper Mississippi, Dam 19 |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Kentucky Spring Brook |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Michigan Salamander Ponds |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Lake Texoma Cove |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Linesville Creek |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Vilas County Temporary Ponds |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Peri Lake in January |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Minneriya Reservoir |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Thukela Mouth, KwaZulu-Natal Bight |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Knysna Estuary |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| Lake Ontario Offshore (2001–2005) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Duffin Creek Riffle |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Chassahowitzka Spring River |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Duke Forest Rotting Pine Log |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Martins Stream, Maine |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Ithaca Cow Pat, Day One |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Laguna Grande de Gredos |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Eritrean Red Sea Reefs |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Lesser Antilles Open Ocean |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Zuari Estuary |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Arabian Sea off Karnataka |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Ébrié Lagoon |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Lake Nokoué |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Venlaw Stream After Logging |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Inhaca Island Tide Pool |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Trelease Woods Summer Birds |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Cape Peninsula Sandy Beaches |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| Del Mar Kelp Bed |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| Elkhorn Slough |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Sealab II Sand Bottom |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Monterey Bay Barnacle & Seaweed Belt |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Carpinteria Salt Marsh |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Burgess Shale |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Chengjiang Fossil Seabed |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Schiermonnikoog Dune Soil |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Dutch Heathland Soil |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Hulshorsterzand Pine Forest Soil |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Nepenthes ampullaria Pitcher Web |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| Bahía Falsa, San Quintín |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Dempsters Stream |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Yamal Tundra |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Hengill Warm Stream |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Chihuahuan Rabbit Carrion |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Lake Constance (open water) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Øvre Heimdalsvatn |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Yellowstone Thermal Spring |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Deep Creek (Curlew Valley) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| Nenets Tundra |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Gatun Lake (before peacock bass) |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Lake Võrtsjärv |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Lake Hayq |  | PARTIAL | One row; link is one of the web sources; authors and years agree with the web citations. Citation status: 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| Lake Chad (1970–1972) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |
| Lake Victoria (Kenyan waters) |  | PASS | One row; link is one of the web sources; authors and years agree with the web citations.  |

## B4-B6. Documents (388)

| Item | File or detail | Status | Note |
|---|---|---|---|
| .github/PULL_REQUEST_TEMPLATE.md |  | NEEDS FIXES | Missing step |
| CITATION.cff |  | PASS | Read |
| CONTRIBUTING.md |  | NEEDS FIXES | Missing steps, labels |
| ECOSYSTEMS.md |  | NEEDS FIXES | See findings |
| LICENSE |  | PASS | Read |
| README.md |  | PASS | Counts, commands and links checked |
| REGION-CANDIDATES.md |  | NEEDS FIXES | See finding |
| audits/2026-12-20-santa-barbara-kelp-forest.md |  | PASS | Read; earlier audit record, used only for comparison |
| audits/AUDIT-REGISTER.md |  | PASS | Read; earlier audit record, used only for comparison |
| blocked/central-africa-forest-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| blocked/central-africa-forest.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| blocked/indonesia-papua-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| blocked/indonesia-papua.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| blocked/italy-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| blocked/italy.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| blocked/lithuania-research.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| blocked/lithuania.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| blocked/micronesia-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| blocked/micronesia.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| blocked/nile-lower-egypt-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| blocked/nile-lower-egypt.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| blocked/soest-pasture-microfauna-research.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| blocked/soest-pasture-microfauna.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| blocked/theme-mangroves-seagrass-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| blocked/theme-mangroves-seagrass.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| blocked/theme-streams-rivers-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| blocked/theme-streams-rivers.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| blocked/upper-guinea-coast-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| blocked/upper-guinea-coast.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| blocked/vietnam-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| blocked/vietnam.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| docs/data-format.md |  | NEEDS FIXES | Map text |
| docs/region-checklist.md |  | PASS | Read |
| docs/research.md |  | NEEDS FIXES | Outdated copy |
| implemented/researched/africa-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/alaska-interior-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/alpine-europe-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/angola-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/antarctic-ross-peninsula-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/arctic-marine-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/argentina-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/asia-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/atlantic-rainforest-streams-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/aus-murray-darling-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/aus-queensland-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/aus-tasmania-alps-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/australia-oceania-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/azerbaijan-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/brazil-amazon-aquatic-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/brazil-atlantic-coast-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/brazil-northeast-coast-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/bridge-brook-lake-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/broadstone-stream-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/brunei-singapore-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/canada-arctic-archipelago-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/canada-atlantic-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/canada-boreal-shield-research.md |  | NEEDS FIXES | Right folder and status; 3 old file path(s) inside no longer exist |
| implemented/researched/china-south-china-sea-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/china-yangtze-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/china-yellow-sea-bohai-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/colombia-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/coral-reefs-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/costa-rica-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/deep-sea-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/desert-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/england-wales-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/europe-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/falklands-south-georgia-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/faroe-jan-mayen-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/france-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/gatun-lake-pre-invasion-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/germany-research.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/great-slave-lake-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/gredos-alpine-lakes-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/greece-cyprus-malta-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/greenland.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/gulf-of-guinea-west-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/hengill-stream-webs-research.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/high-seas-pelagic-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/horn-of-africa-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/india-west-coast-shelf-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/ireland-research.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/kenya-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/lake-chad-ecopath-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/lake-constance-pelagic-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/lake-hayq-ecopath-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/lake-malawi-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/lake-victoria-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/lake-vortsjarv-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/lesser-antilles-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/macaronesia-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/maghreb-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/malawi-mozambique-interior-research.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/malaysia-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/mexico-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/mozambique-coast-research.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/na-great-lakes-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/nepal-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/netherlands-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/nigeria-benin-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/north-america-great-plains-research.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/north-america-research.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/norway.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/researched/nz-inland-terrestrial-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/nz-stream-webs-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/ovre-heimdalsvatn-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/patagonia.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/peru-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/philippines-beyond-danajon-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/poland.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/portugal-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/romania-research.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/russia-european-north-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/russia-siberian-arctic-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/scotland-research.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/researched/skipwith-pond-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/south-africa-estuaries-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/south-africa-fynbos-karoo-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/south-america-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/spain-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/sri-lanka-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/taiwan-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/thailand-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/theme-lakes-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/theme-paleo-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/theme-parasite-inclusive-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/tropical-terrestrial-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/tundra-boreal-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/turkey-research.md |  | NEEDS FIXES | Wrong folder: its open candidate is blocked, nothing was built (F063) |
| implemented/researched/uruguay-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/us-appalachia-midwest-forest-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/us-atlantic-estuaries-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/us-california-inland-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/us-gulf-florida-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/us-mississippi-basin-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/us-northeast-inland-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/us-pacific-northwest-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/us-rockies-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/us-southeast-inland-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/us-southwest-deserts-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/venezuela-orinoco-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/researched/zimbabwe-research.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/verified/africa.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/alaska-interior.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/alpine-europe.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/angola.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/antarctic-ross-peninsula.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/arctic-marine.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/argentina.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/asia.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/atlantic-rainforest-streams.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/aus-murray-darling.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/aus-queensland.md |  | NEEDS FIXES | Right folder and status; 3 old file path(s) inside no longer exist |
| implemented/verified/aus-tasmania-alps.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/australia-oceania.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/azerbaijan.md |  | NEEDS FIXES | Right folder and status; 3 old file path(s) inside no longer exist |
| implemented/verified/brazil-amazon-aquatic.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/brazil-atlantic-coast.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/brazil-northeast-coast.md |  | NEEDS FIXES | Right folder and status; 3 old file path(s) inside no longer exist |
| implemented/verified/bridge-brook-lake.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/broadstone-stream.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/brunei-singapore.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/canada-arctic-archipelago.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/canada-atlantic.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/canada-boreal-shield.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/verified/china-south-china-sea.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/china-yangtze.md |  | NEEDS FIXES | Right folder and status; 3 old file path(s) inside no longer exist |
| implemented/verified/china-yellow-sea-bohai.md |  | NEEDS FIXES | Right folder and status; 3 old file path(s) inside no longer exist |
| implemented/verified/colombia.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/coral-reefs.md |  | NEEDS FIXES | Right folder and status; 3 old file path(s) inside no longer exist |
| implemented/verified/costa-rica.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/deep-sea.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/desert.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/england-wales.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/europe.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/falklands-south-georgia.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/faroe-jan-mayen.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/france.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/gatun-lake-pre-invasion.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/germany.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/great-slave-lake.md |  | NEEDS FIXES | Right folder and status; 3 old file path(s) inside no longer exist |
| implemented/verified/gredos-alpine-lakes.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/greece-cyprus-malta.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/greenland.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/gulf-of-guinea-west.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/verified/hengill-stream-webs.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/high-seas-pelagic.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/horn-of-africa.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/india-west-coast-shelf.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/ireland.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/kenya.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/lake-chad-ecopath.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/lake-constance-pelagic.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/lake-hayq-ecopath.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/lake-malawi.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/lake-victoria.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/lake-vortsjarv.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/lesser-antilles.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/macaronesia.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/maghreb.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/malawi-mozambique-interior.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/malaysia.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/mexico.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/mozambique-coast.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/na-great-lakes.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/nepal.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/netherlands.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/nigeria-benin.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| implemented/verified/north-america-great-plains.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/north-america.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/norway.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/nz-inland-terrestrial.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/nz-stream-webs.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/ovre-heimdalsvatn.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/patagonia.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/peru.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/philippines-beyond-danajon.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/poland.md |  | NEEDS FIXES | Right folder and status; 3 old file path(s) inside no longer exist |
| implemented/verified/portugal.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/romania.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/russia-european-north.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/russia-siberian-arctic.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/scotland.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/skipwith-pond.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/south-africa-estuaries.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/south-africa-fynbos-karoo.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/south-america.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/spain.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/sri-lanka.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/taiwan.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/thailand.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/theme-lakes.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/theme-paleo.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/theme-parasite-inclusive.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/tropical-terrestrial.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/tundra-boreal.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/turkey.md |  | NEEDS FIXES | Wrong folder: its open candidate is blocked, nothing was built (F063) |
| implemented/verified/uruguay.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/us-appalachia-midwest-forest.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/us-atlantic-estuaries.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/us-california-inland.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/us-gulf-florida.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/us-mississippi-basin.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/us-northeast-inland.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| implemented/verified/us-pacific-northwest.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/us-rockies.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/us-southeast-inland.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/us-southwest-deserts.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/venezuela-orinoco.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| implemented/verified/zimbabwe.md |  | NEEDS FIXES | Right folder and status; 2 old file path(s) inside no longer exist |
| researched/notbuildable/afghanistan.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/antarctic-land-lakes.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/aus-arid-interior.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/aus-southwest.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/aus-top-end-kimberley.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/bahamas-turks-caicos.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/bahrain.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/balkans-west.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/bangladesh-inland.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/belarus.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/belgium-luxembourg.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/bermuda.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/bhutan.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/bolivia-lowlands.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/brazil-amazon-rainforest.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| researched/notbuildable/brazil-cerrado-caatinga.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/bulgaria-serbia.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/burdekin-dry-tropics-rivers.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/cambodia.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/canada-manitoba-lakes.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/caspian-north-east.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/chad.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/chile-central.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/chile-north.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/china-north-steppe-desert.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/china-northeast.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/china-southwest.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/china-tibetan-plateau.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/czechia-slovakia.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/denmark.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/drc-congo-basin.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/easter-island-desventuradas.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/ecuador.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/egypt-mediterranean.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| researched/notbuildable/egypt-red-sea.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| researched/notbuildable/estonia.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/ethiopia.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/finland.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| researched/notbuildable/ganges-brahmaputra-delta.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/greater-antilles-land.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/greenland-deglaciation-ponds.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/guianas.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/hawaii-terrestrial-freshwater.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/hungary.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/india-central-forests.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/india-east-coast-lagoons.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/india-himalaya-northeast.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/india-thar-gujarat.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/india-western-ghats.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/indonesia-borneo-sumatra.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/indonesia-wallacea.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/iran-inland.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/iraq-mesopotamia.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/japan.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/kalahari-basin.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/kazakhstan.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/korean-peninsula-north.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/kuwait.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/kyrgyzstan-tajikistan.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/lake-baiyangdian.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/lake-tanganyika.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/lake-turkana.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/laos.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/latvia.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/levant.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/loch-leven.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/lovinkhoeve-farming-soil.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| researched/notbuildable/madagascar.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/magela-creek.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/maldives-lakshadweep.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/melanesia-west-polynesia.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/mesoamerica-north.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/mongolia.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/murray-billabongs.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/myanmar.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/nicaragua.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/oman.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/pakistan.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/panama.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| researched/notbuildable/pantanal-chaco-paraguay-bolivia.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/png-solomons.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/polynesia-east.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/pyrenees-andorra.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/qatar.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/rio-guabal-energy-web.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/russia-baikal-southern-siberia.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/russia-far-east.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/russia-volga-steppe.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/rwanda-burundi-kivu.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/sahara-central.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/sahel-west.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/saudi-arabia.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/seamounts-trenches.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/second-pass-chinese.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/second-pass-french.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/second-pass-japanese.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/second-pass-other-languages.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/second-pass-portuguese.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/south-africa-savanna-lowveld.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/south-atlantic-islands.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/south-caucasus-west.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/south-korea.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/southern-africa-highlands.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/sub-antarctic-islands.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/sudan-south-sudan.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/sweden.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/tanzania.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/theme-alpine.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/theme-caves-groundwater.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/theme-islands-invasives.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/theme-kelp-forests.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/theme-mediterranean-shrubland.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/theme-phytotelmata.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/theme-saline-soda-lakes.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/theme-salt-marsh-peatland.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| researched/notbuildable/theme-savanna-megafauna.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| researched/notbuildable/theme-sea-ice.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/theme-temporary-waters.md |  | NEEDS FIXES | Right folder and status; 1 old file path(s) inside no longer exist |
| researched/notbuildable/theme-urban-agricultural.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/timor-leste.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/titicaca-altiplano.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/trinidad-tobago.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/turkmenistan.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/uae.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/uganda-lakes.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/ukraine-moldova.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/uzbekistan.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/venezuela-coast-abc.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/wio-islands.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/yahuarcaca-lake.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/notbuildable/yemen-socotra.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/notbuildable/zambia.md |  | NEEDS FIXES | Right folder; not in the ledger (F063) |
| researched/second-pass-dutch.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/second-pass-italian.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| researched/second-pass-spanish.md |  | PASS | Right folder, ledger row and status agree, paths inside exist |
| scripts/pipeline/README.md |  | PASS | Read; commands run |
| verified/iceland-research.md |  | NEEDS FIXES | Should be archived |
| verified/iceland.md |  | NEEDS FIXES | Should be archived |

## B8. Code and config files (96)

| Item | File or detail | Status | Note |
|---|---|---|---|
| .github/ISSUE_TEMPLATE/bug_report.yml |  | PASS | Read; behaviour checked in the browser or by script |
| .github/ISSUE_TEMPLATE/ecosystem_submission.yml |  | PASS | Read; behaviour checked in the browser or by script |
| .github/workflows/ci.yml |  | NEEDS FIXES | No build step |
| .github/workflows/deploy.yml |  | NEEDS FIXES | Does not wait for CI |
| apps/web/index.html |  | PASS | Read in full; no fault found |
| apps/web/mockup/index.html |  | PASS | Old design mockup, not part of the build |
| apps/web/package.json |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/postcss.config.js |  | PASS | Read in full; no fault found |
| apps/web/public/favicon.svg |  | PASS | Read in full; no fault found |
| apps/web/public/robots.txt |  | PASS | Read in full; no fault found |
| apps/web/src/App.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/assets/land-110m.json |  | PASS | Natural Earth land outline, drawn correctly in the browser |
| apps/web/src/components/AppHeader.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/BiomeGrid.tsx |  | NEEDS FIXES | "functional groups" |
| apps/web/src/components/Breadcrumbs.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/CascadePanel.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/CascadeStateIcon.tsx |  | PASS | Read in full; no fault found |
| apps/web/src/components/ChainOverlay.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/GraphCanvas.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/LegendBar.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/MapLanding.tsx |  | NEEDS FIXES | See F070 and F107 |
| apps/web/src/components/PixiCanvas.tsx |  | NEEDS FIXES | Unused |
| apps/web/src/components/ProvenanceBadge.tsx |  | NEEDS FIXES | Tooltip cut off |
| apps/web/src/components/SimilarWebsTag.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/SpeciesPanel.tsx |  | NEEDS FIXES | Wrong biomass unit |
| apps/web/src/components/WebPanel.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/graph/GraphView.ts |  | NEEDS FIXES | Camera not fitted after deep link |
| apps/web/src/graph/geometry.ts |  | PASS | Read in full; no fault found |
| apps/web/src/index.css |  | PASS | Read in full; no fault found |
| apps/web/src/lib/biomes.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/lib/speciesData.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/lib/synthWeb.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/lib/webData.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/lib/webIndex.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/main.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/pages/AboutPage.tsx |  | NEEDS FIXES | Databases not credited; 10 names differ |
| apps/web/src/pages/BiomePage.tsx |  | NEEDS FIXES | "functional groups" |
| apps/web/src/pages/DebugPerfPage.tsx |  | PASS | Read in full; no fault found |
| apps/web/src/pages/DebugWebsPage.tsx |  | PASS | Read in full; no fault found |
| apps/web/src/pages/ExplorePage.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/pages/SpeciesEntryPage.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/pages/SpeciesIndexPage.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/pages/WebPage.tsx |  | NEEDS FIXES | Phone layout; removal state kept on Back |
| apps/web/src/theme/tokens.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/vite-env.d.ts |  | PASS | Read in full; no fault found |
| apps/web/tailwind.config.js |  | PASS | Read in full; no fault found |
| apps/web/tsconfig.json |  | PASS | Read in full; no fault found |
| apps/web/vite.config.ts |  | PASS | Read in full; no fault found |
| data/species/index.json |  | PASS | Read; behaviour checked in the browser or by script |
| data/species/synonyms.json |  | NEEDS FIXES | Joins that are not equivalent |
| data/webs/index.json |  | PASS | Read; behaviour checked in the browser or by script |
| eslint.config.js |  | PASS | Read in full; lint runs clean |
| package.json |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/package.json |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/src/cascade.test.ts |  | PASS | Read in full; no fault found |
| packages/cascade/src/cascade.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/src/focus.test.ts |  | PASS | Read in full; no fault found |
| packages/cascade/src/focus.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/src/graph-model.test.ts |  | PASS | Read in full; no fault found |
| packages/cascade/src/graph-model.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/src/index.test.ts |  | PASS | Read in full; no fault found |
| packages/cascade/src/index.ts |  | PASS | Read in full; no fault found |
| packages/cascade/src/layout.test.ts |  | PASS | Read in full; no fault found |
| packages/cascade/src/layout.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/tsconfig.json |  | PASS | Read in full; no fault found |
| packages/schema/package.json |  | PASS | Read; behaviour checked in the browser or by script |
| packages/schema/schema/ecosystem-web.schema.json |  | NEEDS FIXES | Defines the badge more loosely than the docs; validates correctly in both validators |
| packages/schema/src/index.ts |  | PASS | Read in full; no fault found |
| packages/schema/src/species-index.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/schema/src/types.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/schema/src/validator.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/schema/test/fixtures/invalid-edge-both.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| packages/schema/test/fixtures/invalid-edge-neither.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| packages/schema/test/fixtures/invalid-extra-property.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| packages/schema/test/fixtures/invalid-no-citation.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| packages/schema/test/fixtures/invalid-node-count-26.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| packages/schema/test/fixtures/invalid-similar-to-bad-id.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| packages/schema/test/fixtures/invalid-similar-to-empty.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| packages/schema/test/fixtures/invalid-weight-too-large.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| packages/schema/test/fixtures/valid-minimal.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| packages/schema/test/fixtures/valid-similar-to.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| packages/schema/test/roundtrip.test.ts |  | PASS | Read in full; no fault found |
| packages/schema/tsconfig.json |  | PASS | Read in full; no fault found |
| scripts/pipeline/build_index.py |  | PASS | Read; behaviour checked in the browser or by script |
| scripts/pipeline/build_species_index.py |  | PASS | Read; behaviour checked in the browser or by script |
| scripts/pipeline/convert_template.py |  | PASS | Read; behaviour checked in the browser or by script |
| scripts/pipeline/requirements.txt |  | PASS | Read in full; no fault found |
| scripts/pipeline/tests/fixtures/invalid-26-nodes.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| scripts/pipeline/tests/fixtures/invalid-dangling-edge.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| scripts/pipeline/tests/fixtures/invalid-missing-aggregation.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| scripts/pipeline/tests/fixtures/invalid-missing-citation.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| scripts/pipeline/tests/fixtures/valid.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| scripts/pipeline/tests/fixtures/warnings-only.web.json |  | PASS | Fixture gives the expected verdict when the tests run |
| scripts/pipeline/tests/test_build_species_index.py |  | PASS | Read in full; no fault found |
| scripts/pipeline/tests/test_validate.py |  | PASS | Read in full; no fault found |
| scripts/pipeline/validate.py |  | NEEDS FIXES | Gaps, see finding on validator |

## B3, B7, B9. Commands and rules (11)

| Item | File or detail | Status | Note |
|---|---|---|---|
| npm ci |  | PASS | Exit code 0. |
| npm run build |  | PASS | Exit code 0. |
| npm test |  | PASS | Exit code 0. |
| npm run lint |  | PASS | Exit code 0. |
| npm run validate:data |  | PASS | Exit code 0. |
| npm run test:pipeline |  | PASS | Exit code 0. |
| build:index regeneration |  | PASS | Byte-identical output. |
| build:species-index regeneration |  | PASS | Byte-identical output. |
| every KNOWN_EXCEPTIONS entry |  | NEEDS FIXES | chantuto snappers: the web's own column slip, not the source (F036). laramie caddisfly: shares in the web do add to 1.04 (+0.06 cannibalism = 1.10); Appendix A1 not opened. bridge-brook eggs, otago bacteria: reasons true. chatham bacteria: true but unlike other webs. herschel arthropods: avoidable, sister webs use level 2. |
| every validator warning (2037) |  | NEEDS FIXES | All 2,030 trophic-level inversions listed and compared with drawn diets; 76 large ones (share >= 0.08, gap >= 0.15) read one by one: source structure, printed levels or parasite links. 122 of 175 webs with inversions do not mention them, although CONTRIBUTING asks for a reason. 7 other warnings: see findings. |
| cascade engine vs independent implementation |  | PASS | All 5,574 single removals in 250 webs match casc.py (collapse sets, waves, final losses); one display fault, F001 |

## B10. App views (257)

| Item | File or detail | Status | Note |
|---|---|---|---|
| web page: australian-brown-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: chihuahuan-rabbit-carrion |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: freeling-springs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gulf-of-california-islands |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: namib-fog-oasis |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: aiguillon-cove |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: apalachicola-bay-ewe |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: bahia-falsa-san-quintin-parasite-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: bahia-malaga |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: bamboung |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: bandon-bay |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: barnegat-bay-ewe |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: brouage-mudflat |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: caete-mangrove-estuary |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: cape-ann-tidal-inlet-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: carpinteria-salt-marsh-parasite-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: carretas-pereyra |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: celestun-lagoon |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: chantuto-panzacola |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: chesapeake-bay |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: coorong-south-lagoon |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: crystal-river-power-plant-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: ebrie-lagoon-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: elkhorn-slough-macginitie-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: florida-bay-ewe |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gazi-bay |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gironde-estuary |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: golfo-dulce |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gulf-of-nicoya |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: huizache-caimanero |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: knysna-estuary-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: long-island-ddt-estuary-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: mae-klong-estuary |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: mandinga-lagoon |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: mondego-benthic |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: mont-saint-michel-bay |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: narragansett-bay |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: nokoue-lagoon-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: otago-harbour-intertidal |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: pamlico-oligohaline-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: pearl-river-estuary |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: port-phillip-bay |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: rio-de-la-plata |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: san-simon-bay |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: sapelo-salt-marsh-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: seine-southern-channel |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: sirinhaem-estuary |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: st-marks-seagrass-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: tapong-bay-lagoon-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: terminos-seagrass-mangrove |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: xinhuwei-estuary-dolphin-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: yellow-river-estuary |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: ythan-estuary |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: zuari-estuary-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: atlantic-rainforest-streams |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: bridge-brook-lake |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: broadstone-stream |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: chassahowitzka-spring-river-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: danjiangkou-reservoir |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: deep-creek-desert-stream |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: duffin-creek-seasonal-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: es-george-amphibian-pond-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gatun-lake-pre-invasion |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: great-slave-lake |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gredos-alpine-lakes |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: hardknott-gill-acid-stream-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: hengill-stream-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: itaipu-reservoir |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: ivishak-spring-stream |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: kentucky-springbrook-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: laguna-de-bay-fishpen-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lake-chad |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lake-constance-pelagic |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lake-hayq |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lake-malawi-rocky-shore |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lake-malawi |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lake-ontario-offshore-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lake-qiandaohu |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lake-texoma-cove-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lake-trichonis-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lake-victoria |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lake-vortsjarv |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lerderderg-intermittent-stream |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: linesville-creek-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: little-rock-lake |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: llanos-stream-fish-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: maine-forest-stream-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: mill-stream-chalk-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: minneriya-reservoir-fish-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: mulgrave-river |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: nz-pine-harvest-stream-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: nz-stream-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: ovre-heimdalsvatn |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: peri-lake-coastal-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: potreirinho-creek |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: rheidol-stream-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: river-cam-fish-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: sitios-novos-reservoir |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: skipwith-pond |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: tapajos-river |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: tuesday-lake |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: upper-mississippi-dam19-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: upper-peirce-reservoir |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: vilas-temporary-pond-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: welsh-dee-tributaries-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: yellowstone-thermal-spring |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: yorkshire-streams-percival-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: azerbaijan-tetrapod-mosaic |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: ex-arable-heathland-succession |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: ithaca-dung-insect-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: magellanic-rabbit-steppe |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: schiermonnikoog-soil-succession |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: scotch-broom-silwood |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: serengeti |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: shortgrass-prairie |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: aleutian-islands-1963 |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: angola-shelf |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: azores-open-ocean-ewe |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: baffin-bay |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: baltic-sea |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: banc-darguin |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: barents-sea |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: barra-del-chuy-sandy-beach-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: beaufort-sea |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: bolinao-reef-flat-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: burgess-shale-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: cape-flattery-intertidal-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: cape-sandy-beach-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: cape-verde-shelf-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: ceara-tide-pool-gjbp1 |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: celtic-sea-shelf |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: chatham-rise |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: chengjiang-shale-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: danajon-reef |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: del-mar-kelp-bed-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: east-bass-strait |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: east-scotia-ridge-vents |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: eastern-bering-sea |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: eastern-chukchi-sea |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: eastern-scotian-shelf-1980 |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: eastern-tropical-pacific-tuna-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: eritrea-reef-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: falkland-shelf-squid-ewe |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: faroe-shelf-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: french-frigate-shoals |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gom-seep-macrobenthos |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: guaymas-seep-clam-bed |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gulf-of-corinth-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gulf-of-gabes-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gulf-of-maine-1977-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gulf-of-thailand |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: hauraki-gulf |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: hudson-bay |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: icelandic-waters-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: independencia-bay-enso-ewe |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: java-sea |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: karnataka-arabian-sea |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: kerguelen-plateau |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: kzn-bight-thukela-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lesser-antilles-pelagic-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: leyte-gulf-reef-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: lough-hyne |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: madeira-oceanic-ewe |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: madeira-tidepool-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: maputo-tide-pool-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: monterey-rocky-intertidal-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: moreton-bay |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: ne-venezuela-shelf-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: newfoundland-labrador-shelf-1985 |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: north-sea-1981-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: north-west-shelf |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: northern-benguela |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: northern-california-current-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: northern-gulf-st-lawrence-1985 |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: northern-humboldt-enso-ewe |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: northern-oman-sea |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: northern-south-china-sea-1970 |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: oregon-washington-upwelling-pelagic-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: pacific-upwelling-plankton-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: pagasitikos-gulf-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: plymouth-rockpool-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: portuguese-continental-shelf |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: portuguese-tide-pools |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: potter-cove |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: prince-william-sound |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: rocas-atoll-reef |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: ross-sea-shelf-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: san-diego-sand-bottom-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: san-jorge-gulf |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: sanak-intertidal |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: santa-barbara-kelp-forest |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: sao-paulo-tide-pool-cgp3 |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: sao-paulo-tide-pool-pgubp3 |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: sechura-bay-enso-ewe |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: sene-gambian-shelf |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: south-georgia-krill-foodweb |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: southern-benguela |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: southern-scotia-sea-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: st-lawrence-tide-pool-pp2i3 |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: strait-of-georgia-orca-salmon-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: taputeranga-reef |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: tasmanian-seamounts |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: tasmanian-waters |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: thermaikos-gulf-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: torch-bay-intertidal-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: tropical-epipelagic-parin-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: uvea-atoll |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: visayan-sea-ewe |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: weddell-sea |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: west-greenland-shelf |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: west-hawaii-reefs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: western-aleutians-otter-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: western-antarctic-peninsula |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: western-bering-sea |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: western-channel-ecopath |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: bialowieza-seasonal-vertebrate-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: chaco-serrano-fragmentation |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: duke-forest-rotting-log-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: gearagh-forest-floor |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: hainich-beech-soil |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: hulshorsterzand-soil-succession |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: jiron-dog-carrion |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: nepenthes-albomarginata-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: nepenthes-ampullaria-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: osa-wet-toad-carrion |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: oxshott-pine-insect-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: rasca-forest-soil |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: sumatra-rainforest-energy-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: team-tropical-mammal-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: trelease-woods-bird-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: bylot-island-tundra |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: herschel-island-tundra |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: high-himalaya-aeolian |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: midtdalsbreen-pioneer |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: nenets-tundra |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: qassinnguit-glacier-foreland |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: svalbard-metaweb |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: yamal-tundra-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: zackenberg-arctic-web |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: baia-da-onca |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: culbin-sands-lagoon |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: cypress-wetland |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: florida-keys-mangrove-island-webs |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: grand-caricaie-cladietum-control |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: hwange-plankton-metaweb |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: laramie-basin-saline-wetlands |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: los-monegros-salt-lakes |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: middle-parana-floodplain |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: veta-la-palma-wetland |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| web page: white-river-peatland-soils |  | PASS | Panel text, badge, legend, labels, links, focus and chain on every node, removal of every node; no errors. Known general faults: phone size, tooltip |
| landing map |  | NEEDS FIXES | 131 pin centres covered, 25 pins not clickable; card text overflow |
| biome cards and grid |  | NEEDS FIXES | Says "functional groups" for every node |
| phone-sized screen |  | FAIL | Food web only 50 px wide; other pages fit |
| keyboard use |  | PASS | Pins, every node, Enter, Escape, removal |
| species index page |  | PASS | 3,735 entries listed |
| species entry pages (all) |  | PASS | All 3,735 opened; name, text, links and counts match |
| About page |  | PASS | Opens; 250 sources |

