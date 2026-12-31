# Full verification: progress

Audited commit: `2affd5690c8ec0a603178833f57537d1cc3318ea` (main). Branch: `audit/full-verification`. Regenerate with `python3 audits/full-verification/scripts/progress.py`.

- **PASS / NEEDS FIXES / FAIL**: fully checked.
- **UNVERIFIED**: the source could not be opened; the note names the file needed.
- **PARTIAL**: some checks done, not all. Not finished.
- **DEFERRED**: waiting for the owner to approve site access. Still to be done, not skipped.

| Section | Items | PASS | NEEDS FIXES | FAIL | UNVERIFIED | PARTIAL | DEFERRED | not started |
|---|---|---|---|---|---|---|---|---|
| A. Web: source links and weights rebuilt | 250 | 92 | 9 | 8 | 0 | 67 | 1 | 73 |
| A. Web: citations and DOIs | 250 | 153 | 6 | 1 | 0 | 90 | 0 | 0 |
| A. Web: nodes, text, place and badge | 250 | 0 | 0 | 0 | 0 | 0 | 0 | 250 |
| B1. Species pages joining more than one web | 605 | 597 | 7 | 1 | 0 | 0 | 0 | 0 |
| B2. About page sources | 250 | 0 | 0 | 0 | 0 | 0 | 0 | 250 |
| B4-B6. Documents | 388 | 5 | 8 | 0 | 0 | 0 | 0 | 375 |
| B8. Code and config files | 96 | 37 | 13 | 0 | 0 | 0 | 0 | 46 |
| B3, B7, B9. Commands and rules | 11 | 8 | 1 | 0 | 0 | 0 | 0 | 2 |
| B10. App views | 257 | 254 | 2 | 1 | 0 | 0 | 0 | 0 |
| [B1. Species pages for a single web](PROGRESS-species.md) | 3130 | 0 | 0 | 0 | 0 | 0 | 0 | 3130 |
| [B4. Ledger rows](PROGRESS-ledger.md) | 941 | 235 | 9 | 0 | 0 | 697 | 0 | 0 |
| **Total** | 6428 | 1381 | 55 | 11 | 0 | 854 | 1 | 4126 |

See [FINDINGS.md](FINDINGS.md) for every finding.

## A. Web: source links and weights rebuilt (250)

| Item | File or detail | Status | Note |
|---|---|---|---|
| australian-brown-web | data/webs/desert/australian-brown-web.json | not started |  |
| chihuahuan-rabbit-carrion | data/webs/desert/chihuahuan-rabbit-carrion.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| freeling-springs | data/webs/desert/freeling-springs.json | not started |  |
| gulf-of-california-islands | data/webs/desert/gulf-of-california-islands.json | DEFERRED | The 1995 article is only a page scan on PMC and the 1996 article's open copy is at ib.berkeley.edu, which this session cannot reach |
| namib-fog-oasis | data/webs/desert/namib-fog-oasis.json | not started |  |
| aiguillon-cove | data/webs/estuary/aiguillon-cove.json | not started |  |
| apalachicola-bay-ewe | data/webs/estuary/apalachicola-bay-ewe.json | PASS | 197/197 links equal the pooled supplement table (supp2.py) |
| bahia-falsa-san-quintin-parasite-web | data/webs/estuary/bahia-falsa-san-quintin-parasite-web.json | not started |  |
| bahia-malaga | data/webs/estuary/bahia-malaga.json | PARTIAL | Web diets return all 17 trophic levels printed in the journal supplement; main-text Table 3 itself (link.springer.com/article/10.1007/s10750-017-3300-6/tables/3) needs idp.springer.com |
| bamboung | data/webs/estuary/bamboung.json | PASS | 205 links rebuilt from Annexe 5; only the 2 disclosed trace links undrawn |
| bandon-bay | data/webs/estuary/bandon-bay.json | not started |  |
| barnegat-bay-ewe | data/webs/estuary/barnegat-bay-ewe.json | not started |  |
| brouage-mudflat | data/webs/estuary/brouage-mudflat.json | PASS | all shares recomputed from Table 6 flows; 0 differences |
| caete-mangrove-estuary | data/webs/estuary/caete-mangrove-estuary.json | PARTIAL | 70 of 71 links equal Wolff 2006 Table 2; the 71st (birds->mammals 0.0063) comes only from EcoBase #189 (disclosed), still to open |
| cape-ann-tidal-inlet-webs | data/webs/estuary/cape-ann-tidal-inlet-webs.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| carpinteria-salt-marsh-parasite-web | data/webs/estuary/carpinteria-salt-marsh-parasite-web.json | not started |  |
| carretas-pereyra | data/webs/estuary/carretas-pereyra.json | PASS | 134/134 links equal Supplementary Table 2 (chiapas.py); badge is a separate finding |
| celestun-lagoon | data/webs/estuary/celestun-lagoon.json | FAIL | 2 printed links missing and the note explains the gap wrongly (Table 2 p.241) |
| chantuto-panzacola | data/webs/estuary/chantuto-panzacola.json | FAIL | 2 links missing, 2 not in the source, 1 weight wrong; note blames the source for the web's own column slips (chiapas.py) |
| chesapeake-bay | data/webs/estuary/chesapeake-bay.json | not started |  |
| coorong-south-lagoon | data/webs/estuary/coorong-south-lagoon.json | PASS | 151 links rebuilt from Appendix C at 6 decimals; 0 differences; TLs and biomass match Table 4 |
| crystal-river-power-plant-web | data/webs/estuary/crystal-river-power-plant-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| ebrie-lagoon-ecopath | data/webs/estuary/ebrie-lagoon-ecopath.json | PASS | 194/194 links equal Tables 1 and 3 of the open manuscript (lagoons.py) |
| elkhorn-slough-macginitie-web | data/webs/estuary/elkhorn-slough-macginitie-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| florida-bay-ewe | data/webs/estuary/florida-bay-ewe.json | PASS | 148/148 links equal Table 6.3 scaled to 100%; 271 non-zero entries; trophic levels return Table 6.9 (florida_bay.py) |
| gazi-bay | data/webs/estuary/gazi-bay.json | not started |  |
| gironde-estuary | data/webs/estuary/gironde-estuary.json | PASS | 67 links rebuilt from Table 3; 0 differences |
| golfo-dulce | data/webs/estuary/golfo-dulce.json | not started |  |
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
| port-phillip-bay | data/webs/estuary/port-phillip-bay.json | not started |  |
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
| broadstone-stream | data/webs/freshwater/broadstone-stream.json | PARTIAL | GATEWAy holds a different version (107 links); the web uses cheddar pHWebs, still to open |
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
| maine-forest-stream-web | data/webs/freshwater/maine-forest-stream-web.json | not started |  |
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
| sitios-novos-reservoir | data/webs/freshwater/sitios-novos-reservoir.json | not started |  |
| skipwith-pond | data/webs/freshwater/skipwith-pond.json | PARTIAL | 145 of 158 links match GATEWAy; the other 13 (11 moss-mite links + 2) are disclosed and need the GlobalWeb web 351 copy |
| tapajos-river | data/webs/freshwater/tapajos-river.json | PASS | 154/154 links equal the pooled supplement table (supp2.py) |
| tuesday-lake | data/webs/freshwater/tuesday-lake.json | NEEDS FIXES | 50/50 links match GATEWAy Tuesday Lake 1984; location wrong; trophic levels follow no stated method |
| upper-mississippi-dam19-web | data/webs/freshwater/upper-mississippi-dam19-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| upper-peirce-reservoir | data/webs/freshwater/upper-peirce-reservoir.json | not started |  |
| vilas-temporary-pond-webs | data/webs/freshwater/vilas-temporary-pond-webs.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| welsh-dee-tributaries-web | data/webs/freshwater/welsh-dee-tributaries-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| yellowstone-thermal-spring | data/webs/freshwater/yellowstone-thermal-spring.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| yorkshire-streams-percival-web | data/webs/freshwater/yorkshire-streams-percival-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| azerbaijan-tetrapod-mosaic | data/webs/grassland/azerbaijan-tetrapod-mosaic.json | not started |  |
| ex-arable-heathland-succession | data/webs/grassland/ex-arable-heathland-succession.json | PASS | 53 links in Fig.1 p.254 all match; 21 biomasses match Table 1 |
| ithaca-dung-insect-web | data/webs/grassland/ithaca-dung-insect-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| magellanic-rabbit-steppe | data/webs/grassland/magellanic-rabbit-steppe.json | not started |  |
| schiermonnikoog-soil-succession | data/webs/grassland/schiermonnikoog-soil-succession.json | PASS | 36 links equal Added Table 2 for the groups present in the authors' dataset file (soil.py) |
| scotch-broom-silwood | data/webs/grassland/scotch-broom-silwood.json | not started |  |
| serengeti | data/webs/grassland/serengeti.json | not started |  |
| shortgrass-prairie | data/webs/grassland/shortgrass-prairie.json | PARTIAL | 38 links match Olff 2009 Fig 5a; Hunt 1987 and van Altena Table A1 (biomass) not opened |
| aleutian-islands-1963 | data/webs/marine/aleutian-islands-1963.json | not started |  |
| angola-shelf | data/webs/marine/angola-shelf.json | PARTIAL | 116/116 links equal the open Web of Life copy FW_003 (127 cells); the paper itself (scientiamarina.revistas.csic.es) still to be opened |
| azores-open-ocean-ewe | data/webs/marine/azores-open-ocean-ewe.json | NEEDS FIXES | Draft diets in Data Sheet 1 are transcribed correctly, but the finished table (Supp. Table 1) is open and differs: 12 links missing, 5 extra, 25 weights off (azores.py) |
| baffin-bay | data/webs/marine/baffin-bay.json | not started |  |
| baltic-sea | data/webs/marine/baltic-sea.json | NEEDS FIXES | 48 links rebuilt from Table S2: weights match; 2 undisclosed tiny omissions. |
| banc-darguin | data/webs/marine/banc-darguin.json | NEEDS FIXES | 188 links rebuilt from Table S2: weights match within 0.0026; 10 undisclosed tiny omissions. |
| barents-sea | data/webs/marine/barents-sea.json | not started |  |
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
| danajon-reef | data/webs/marine/danajon-reef.json | not started |  |
| del-mar-kelp-bed-web | data/webs/marine/del-mar-kelp-bed-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| east-bass-strait | data/webs/marine/east-bass-strait.json | not started |  |
| east-scotia-ridge-vents | data/webs/marine/east-scotia-ridge-vents.json | NEEDS FIXES | 12 links supported by Reid 2013/Marsh 2012; isotope figures match Table 3; densities and sightings belong to field E9, not E2 |
| eastern-bering-sea | data/webs/marine/eastern-bering-sea.json | not started |  |
| eastern-chukchi-sea | data/webs/marine/eastern-chukchi-sea.json | not started |  |
| eastern-scotian-shelf-1980 | data/webs/marine/eastern-scotian-shelf-1980.json | PARTIAL | Report opened (Table 59 is an image); the web uses EcoBase #40; needs that file for a full comparison |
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
| gulf-of-thailand | data/webs/marine/gulf-of-thailand.json | not started |  |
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
| moreton-bay | data/webs/marine/moreton-bay.json | PASS | 51 links rebuilt from S2 Table E; 0 differences |
| ne-venezuela-shelf-ecopath | data/webs/marine/ne-venezuela-shelf-ecopath.json | PASS | 61 links match Table 4 p.292 page image cell by cell |
| newfoundland-labrador-shelf-1985 | data/webs/marine/newfoundland-labrador-shelf-1985.json | not started |  |
| north-sea-1981-ecopath | data/webs/marine/north-sea-1981-ecopath.json | PASS | 103 links rebuilt from Table 2 and Appendix 1; 0 differences |
| north-west-shelf | data/webs/marine/north-west-shelf.json | PASS | 182 links rebuilt from Table 4.5.1; 0 differences; TLs and biomass match Table 7.2.1 |
| northern-benguela | data/webs/marine/northern-benguela.json | not started |  |
| northern-california-current-webs | data/webs/marine/northern-california-current-webs.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| northern-gulf-st-lawrence-1985 | data/webs/marine/northern-gulf-st-lawrence-1985.json | PARTIAL | Report tables opened: the drawn diets are close to but not equal to the report's estimates (e.g. large cod: capelin+sand lance 60.8% vs 56.5%). The web uses EcoBase #116; needs that file |
| northern-humboldt-enso-ewe | data/webs/marine/northern-humboldt-enso-ewe.json | PASS | 110/110 links equal pooled La Nina rows of Table 3 (humboldt_msm.py) |
| northern-oman-sea | data/webs/marine/northern-oman-sea.json | PARTIAL | internal contradiction found (finding logged); Table 3 at jifro.ir/article-1-4312-en.pdf still needed |
| northern-south-china-sea-1970 | data/webs/marine/northern-south-china-sea-1970.json | not started |  |
| oregon-washington-upwelling-pelagic-web | data/webs/marine/oregon-washington-upwelling-pelagic-web.json | PASS | 88 links and weights compared with Table 5 on the page image (p. 111): 0 differences. |
| pacific-upwelling-plankton-web | data/webs/marine/pacific-upwelling-plankton-web.json | PARTIAL | 44/44 links equal Mangal network 1284; the paper itself is behind a paywall |
| pagasitikos-gulf-ecopath | data/webs/marine/pagasitikos-gulf-ecopath.json | PASS | 168 links/weights rebuilt from Table A3; the one-row repair of 2 columns confirmed (gives printed TLs 2.31, 4.46) |
| plymouth-rockpool-webs | data/webs/marine/plymouth-rockpool-webs.json | PASS | Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py) |
| portuguese-continental-shelf | data/webs/marine/portuguese-continental-shelf.json | PASS | 175/175 links equal Table S2 pooled by B×Q/B (portugal.py); TLs match Table 3 |
| portuguese-tide-pools | data/webs/marine/portuguese-tide-pools.json | PASS | Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py) |
| potter-cove | data/webs/marine/potter-cove.json | not started |  |
| prince-william-sound | data/webs/marine/prince-william-sound.json | not started |  |
| rocas-atoll-reef | data/webs/marine/rocas-atoll-reef.json | not started |  |
| ross-sea-shelf-web | data/webs/marine/ross-sea-shelf-web.json | PARTIAL | 38 links = Mangal 930 (44) after pooling; Fig. 5 of Smith 2007 not opened (image host blocked) |
| san-diego-sand-bottom-web | data/webs/marine/san-diego-sand-bottom-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| san-jorge-gulf | data/webs/marine/san-jorge-gulf.json | not started |  |
| sanak-intertidal | data/webs/marine/sanak-intertidal.json | PASS | 238/238 pooled links and all 25 TLs reproduced from the Netzschleuder copy, 235 groups/1804 links (sanak.py) |
| santa-barbara-kelp-forest | data/webs/marine/santa-barbara-kelp-forest.json | not started |  |
| sao-paulo-tide-pool-cgp3 | data/webs/marine/sao-paulo-tide-pool-cgp3.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| sao-paulo-tide-pool-pgubp3 | data/webs/marine/sao-paulo-tide-pool-pgubp3.json | NEEDS FIXES | Every link matches GATEWAy PGUBP3; one Low text finding |
| sechura-bay-enso-ewe | data/webs/marine/sechura-bay-enso-ewe.json | PASS | 75/75 links equal Table 4 (1996) of the free AWI copy (taylor.py) |
| sene-gambian-shelf | data/webs/marine/sene-gambian-shelf.json | not started |  |
| south-georgia-krill-foodweb | data/webs/marine/south-georgia-krill-foodweb.json | PASS | 121/121 links equal pooled Tables 4a-4b, base model (south_georgia.py); 2 traces of 0.00002 left out, disclosed |
| southern-benguela | data/webs/marine/southern-benguela.json | NEEDS FIXES | 161 weights match Table S4; 8 tiny links dropped without saying so; seabird TL too low |
| southern-scotia-sea-web | data/webs/marine/southern-scotia-sea-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| st-lawrence-tide-pool-pp2i3 | data/webs/marine/st-lawrence-tide-pool-pp2i3.json | PASS | Every node and link matches the open GATEWAy copy one-to-one (gateway_1to1.py) |
| strait-of-georgia-orca-salmon-ecopath | data/webs/marine/strait-of-georgia-orca-salmon-ecopath.json | PASS | 142 links rebuilt from Table 2; 0 differences |
| taputeranga-reef | data/webs/marine/taputeranga-reef.json | PASS | 72 links + 5 self-loops match Table 2 page image cell by cell |
| tasmanian-seamounts | data/webs/marine/tasmanian-seamounts.json | not started |  |
| tasmanian-waters | data/webs/marine/tasmanian-waters.json | not started |  |
| thermaikos-gulf-ecopath | data/webs/marine/thermaikos-gulf-ecopath.json | PASS | 169/169 links equal Table A3 pooled by B×Q/B; the 22 undrawn grey-cell links in the note confirmed from the page image (greek.py, grey.py) |
| torch-bay-intertidal-web | data/webs/marine/torch-bay-intertidal-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| tropical-epipelagic-parin-web | data/webs/marine/tropical-epipelagic-parin-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| uvea-atoll | data/webs/marine/uvea-atoll.json | PASS | 93 links rebuilt from Appendix B p.162; 0 differences |
| visayan-sea-ewe | data/webs/marine/visayan-sea-ewe.json | PASS | 190 links/weights rebuilt exactly from Table S2 + Table 3 |
| weddell-sea | data/webs/marine/weddell-sea.json | FAIL | Compared with the full source web in GATEWAy; see the Critical finding |
| west-greenland-shelf | data/webs/marine/west-greenland-shelf.json | FAIL | 1 printed link missing (Table 2 p.117) |
| west-hawaii-reefs | data/webs/marine/west-hawaii-reefs.json | not started |  |
| western-aleutians-otter-web | data/webs/marine/western-aleutians-otter-web.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| western-antarctic-peninsula | data/webs/marine/western-antarctic-peninsula.json | not started |  |
| western-bering-sea | data/webs/marine/western-bering-sea.json | not started |  |
| western-channel-ecopath | data/webs/marine/western-channel-ecopath.json | not started |  |
| bialowieza-seasonal-vertebrate-web | data/webs/terrestrial-forest/bialowieza-seasonal-vertebrate-web.json | not started |  |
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
| rasca-forest-soil | data/webs/terrestrial-forest/rasca-forest-soil.json | not started |  |
| sumatra-rainforest-energy-web | data/webs/terrestrial-forest/sumatra-rainforest-energy-web.json | not started |  |
| team-tropical-mammal-webs | data/webs/terrestrial-forest/team-tropical-mammal-webs.json | not started |  |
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
| cypress-wetland | data/webs/wetland/cypress-wetland.json | not started |  |
| florida-keys-mangrove-island-webs | data/webs/wetland/florida-keys-mangrove-island-webs.json | PASS | All pooled links and trophic levels reproduced from the open GATEWAy copy (gateway_pooled.py, gateway_tl_merged.py); 0 missing, 0 extra |
| grand-caricaie-cladietum-control | data/webs/wetland/grand-caricaie-cladietum-control.json | PASS | Thesis Appendix 3.4 matrix rebuilt: 166 species, 2,082 links pool to exactly the 110 drawn links; all trophic levels recompute (caricaie.py) |
| hwange-plankton-metaweb | data/webs/wetland/hwange-plankton-metaweb.json | not started |  |
| laramie-basin-saline-wetlands | data/webs/wetland/laramie-basin-saline-wetlands.json | not started |  |
| los-monegros-salt-lakes | data/webs/wetland/los-monegros-salt-lakes.json | PARTIAL | Every link rebuilt from the open Mangal copy: 0 unexplained differences. The paper itself not opened. |
| middle-parana-floodplain | data/webs/wetland/middle-parana-floodplain.json | not started |  |
| veta-la-palma-wetland | data/webs/wetland/veta-la-palma-wetland.json | not started |  |
| white-river-peatland-soils | data/webs/wetland/white-river-peatland-soils.json | PASS | 36/36 links equal Table S4 Sphagnum fen control (dl_misc.py) |

## A. Web: citations and DOIs (250)

| Item | File or detail | Status | Note |
|---|---|---|---|
| australian-brown-web | data/webs/desert/australian-brown-web.json | PARTIAL | 4 DOI citation(s) match; 10 citation(s) without DOI not opened yet |
| chihuahuan-rabbit-carrion | data/webs/desert/chihuahuan-rabbit-carrion.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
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
| cape-ann-tidal-inlet-webs | data/webs/estuary/cape-ann-tidal-inlet-webs.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| carpinteria-salt-marsh-parasite-web | data/webs/estuary/carpinteria-salt-marsh-parasite-web.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| carretas-pereyra | data/webs/estuary/carretas-pereyra.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| celestun-lagoon | data/webs/estuary/celestun-lagoon.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| chantuto-panzacola | data/webs/estuary/chantuto-panzacola.json | NEEDS FIXES | paper title is not the real title |
| chesapeake-bay | data/webs/estuary/chesapeake-bay.json | NEEDS FIXES | foodwebviz year/volume/pages wrong |
| coorong-south-lagoon | data/webs/estuary/coorong-south-lagoon.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| crystal-river-power-plant-web | data/webs/estuary/crystal-river-power-plant-web.json | PARTIAL | 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| ebrie-lagoon-ecopath | data/webs/estuary/ebrie-lagoon-ecopath.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| elkhorn-slough-macginitie-web | data/webs/estuary/elkhorn-slough-macginitie-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| florida-bay-ewe | data/webs/estuary/florida-bay-ewe.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| gazi-bay | data/webs/estuary/gazi-bay.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| gironde-estuary | data/webs/estuary/gironde-estuary.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| golfo-dulce | data/webs/estuary/golfo-dulce.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| gulf-of-nicoya | data/webs/estuary/gulf-of-nicoya.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| huizache-caimanero | data/webs/estuary/huizache-caimanero.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| knysna-estuary-web | data/webs/estuary/knysna-estuary-web.json | PARTIAL | 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| long-island-ddt-estuary-web | data/webs/estuary/long-island-ddt-estuary-web.json | PARTIAL | 2 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| mae-klong-estuary | data/webs/estuary/mae-klong-estuary.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| mandinga-lagoon | data/webs/estuary/mandinga-lagoon.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| mondego-benthic | data/webs/estuary/mondego-benthic.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| mont-saint-michel-bay | data/webs/estuary/mont-saint-michel-bay.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| narragansett-bay | data/webs/estuary/narragansett-bay.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| nokoue-lagoon-ecopath | data/webs/estuary/nokoue-lagoon-ecopath.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| otago-harbour-intertidal | data/webs/estuary/otago-harbour-intertidal.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| pamlico-oligohaline-web | data/webs/estuary/pamlico-oligohaline-web.json | PARTIAL | 0 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| pearl-river-estuary | data/webs/estuary/pearl-river-estuary.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| port-phillip-bay | data/webs/estuary/port-phillip-bay.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| rio-de-la-plata | data/webs/estuary/rio-de-la-plata.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| san-simon-bay | data/webs/estuary/san-simon-bay.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sapelo-salt-marsh-web | data/webs/estuary/sapelo-salt-marsh-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| seine-southern-channel | data/webs/estuary/seine-southern-channel.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| sirinhaem-estuary | data/webs/estuary/sirinhaem-estuary.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| st-marks-seagrass-web | data/webs/estuary/st-marks-seagrass-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| tapong-bay-lagoon-ecopath | data/webs/estuary/tapong-bay-lagoon-ecopath.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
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
| deep-creek-desert-stream | data/webs/freshwater/deep-creek-desert-stream.json | PARTIAL | 1 DOI citation(s) match; 3 citation(s) without DOI not opened yet |
| duffin-creek-seasonal-webs | data/webs/freshwater/duffin-creek-seasonal-webs.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| es-george-amphibian-pond-web | data/webs/freshwater/es-george-amphibian-pond-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| gatun-lake-pre-invasion | data/webs/freshwater/gatun-lake-pre-invasion.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| great-slave-lake | data/webs/freshwater/great-slave-lake.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| gredos-alpine-lakes | data/webs/freshwater/gredos-alpine-lakes.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| hardknott-gill-acid-stream-web | data/webs/freshwater/hardknott-gill-acid-stream-web.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| hengill-stream-webs | data/webs/freshwater/hengill-stream-webs.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| itaipu-reservoir | data/webs/freshwater/itaipu-reservoir.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| ivishak-spring-stream | data/webs/freshwater/ivishak-spring-stream.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| kentucky-springbrook-web | data/webs/freshwater/kentucky-springbrook-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| laguna-de-bay-fishpen-ecopath | data/webs/freshwater/laguna-de-bay-fishpen-ecopath.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| lake-chad | data/webs/freshwater/lake-chad.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| lake-constance-pelagic | data/webs/freshwater/lake-constance-pelagic.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| lake-hayq | data/webs/freshwater/lake-hayq.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| lake-malawi-rocky-shore | data/webs/freshwater/lake-malawi-rocky-shore.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| lake-malawi | data/webs/freshwater/lake-malawi.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| lake-ontario-offshore-web | data/webs/freshwater/lake-ontario-offshore-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| lake-qiandaohu | data/webs/freshwater/lake-qiandaohu.json | PARTIAL | 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| lake-texoma-cove-web | data/webs/freshwater/lake-texoma-cove-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| lake-trichonis-ecopath | data/webs/freshwater/lake-trichonis-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| lake-victoria | data/webs/freshwater/lake-victoria.json | PASS | 0 DOI citation(s) match the record; source without DOI opened |
| lake-vortsjarv | data/webs/freshwater/lake-vortsjarv.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| lerderderg-intermittent-stream | data/webs/freshwater/lerderderg-intermittent-stream.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| linesville-creek-web | data/webs/freshwater/linesville-creek-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| little-rock-lake | data/webs/freshwater/little-rock-lake.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| llanos-stream-fish-webs | data/webs/freshwater/llanos-stream-fish-webs.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| maine-forest-stream-web | data/webs/freshwater/maine-forest-stream-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| mill-stream-chalk-web | data/webs/freshwater/mill-stream-chalk-web.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| minneriya-reservoir-fish-web | data/webs/freshwater/minneriya-reservoir-fish-web.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| mulgrave-river | data/webs/freshwater/mulgrave-river.json | PARTIAL | 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| nz-pine-harvest-stream-webs | data/webs/freshwater/nz-pine-harvest-stream-webs.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| nz-stream-webs | data/webs/freshwater/nz-stream-webs.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| ovre-heimdalsvatn | data/webs/freshwater/ovre-heimdalsvatn.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| peri-lake-coastal-web | data/webs/freshwater/peri-lake-coastal-web.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| potreirinho-creek | data/webs/freshwater/potreirinho-creek.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| rheidol-stream-web | data/webs/freshwater/rheidol-stream-web.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| river-cam-fish-web | data/webs/freshwater/river-cam-fish-web.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sitios-novos-reservoir | data/webs/freshwater/sitios-novos-reservoir.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| skipwith-pond | data/webs/freshwater/skipwith-pond.json | PARTIAL | 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| tapajos-river | data/webs/freshwater/tapajos-river.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| tuesday-lake | data/webs/freshwater/tuesday-lake.json | PASS | 2 DOI citation(s) match the record; source without DOI opened |
| upper-mississippi-dam19-web | data/webs/freshwater/upper-mississippi-dam19-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| upper-peirce-reservoir | data/webs/freshwater/upper-peirce-reservoir.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| vilas-temporary-pond-webs | data/webs/freshwater/vilas-temporary-pond-webs.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| welsh-dee-tributaries-web | data/webs/freshwater/welsh-dee-tributaries-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| yellowstone-thermal-spring | data/webs/freshwater/yellowstone-thermal-spring.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| yorkshire-streams-percival-web | data/webs/freshwater/yorkshire-streams-percival-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| azerbaijan-tetrapod-mosaic | data/webs/grassland/azerbaijan-tetrapod-mosaic.json | FAIL | 2 dataset DOIs, incl. the source link, do not exist |
| ex-arable-heathland-succession | data/webs/grassland/ex-arable-heathland-succession.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| ithaca-dung-insect-web | data/webs/grassland/ithaca-dung-insect-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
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
| cape-flattery-intertidal-web | data/webs/marine/cape-flattery-intertidal-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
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
| northern-california-current-webs | data/webs/marine/northern-california-current-webs.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| northern-gulf-st-lawrence-1985 | data/webs/marine/northern-gulf-st-lawrence-1985.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| northern-humboldt-enso-ewe | data/webs/marine/northern-humboldt-enso-ewe.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| northern-oman-sea | data/webs/marine/northern-oman-sea.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| northern-south-china-sea-1970 | data/webs/marine/northern-south-china-sea-1970.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| oregon-washington-upwelling-pelagic-web | data/webs/marine/oregon-washington-upwelling-pelagic-web.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| pacific-upwelling-plankton-web | data/webs/marine/pacific-upwelling-plankton-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| pagasitikos-gulf-ecopath | data/webs/marine/pagasitikos-gulf-ecopath.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| plymouth-rockpool-webs | data/webs/marine/plymouth-rockpool-webs.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| portuguese-continental-shelf | data/webs/marine/portuguese-continental-shelf.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| portuguese-tide-pools | data/webs/marine/portuguese-tide-pools.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| potter-cove | data/webs/marine/potter-cove.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| prince-william-sound | data/webs/marine/prince-william-sound.json | NEEDS FIXES | foodwebviz year/volume/pages wrong |
| rocas-atoll-reef | data/webs/marine/rocas-atoll-reef.json | PARTIAL | 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| ross-sea-shelf-web | data/webs/marine/ross-sea-shelf-web.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| san-diego-sand-bottom-web | data/webs/marine/san-diego-sand-bottom-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| san-jorge-gulf | data/webs/marine/san-jorge-gulf.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sanak-intertidal | data/webs/marine/sanak-intertidal.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| santa-barbara-kelp-forest | data/webs/marine/santa-barbara-kelp-forest.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sao-paulo-tide-pool-cgp3 | data/webs/marine/sao-paulo-tide-pool-cgp3.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sao-paulo-tide-pool-pgubp3 | data/webs/marine/sao-paulo-tide-pool-pgubp3.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sechura-bay-enso-ewe | data/webs/marine/sechura-bay-enso-ewe.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| sene-gambian-shelf | data/webs/marine/sene-gambian-shelf.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| south-georgia-krill-foodweb | data/webs/marine/south-georgia-krill-foodweb.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| southern-benguela | data/webs/marine/southern-benguela.json | PASS | 2 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| southern-scotia-sea-web | data/webs/marine/southern-scotia-sea-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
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
| duke-forest-rotting-log-webs | data/webs/terrestrial-forest/duke-forest-rotting-log-webs.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| gearagh-forest-floor | data/webs/terrestrial-forest/gearagh-forest-floor.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| hainich-beech-soil | data/webs/terrestrial-forest/hainich-beech-soil.json | PASS | 4 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| hulshorsterzand-soil-succession | data/webs/terrestrial-forest/hulshorsterzand-soil-succession.json | PASS | 1 DOI citation(s) match the record; source without DOI opened |
| jiron-dog-carrion | data/webs/terrestrial-forest/jiron-dog-carrion.json | PARTIAL | 0 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| nepenthes-albomarginata-web | data/webs/terrestrial-forest/nepenthes-albomarginata-web.json | PARTIAL | 2 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| nepenthes-ampullaria-web | data/webs/terrestrial-forest/nepenthes-ampullaria-web.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| osa-wet-toad-carrion | data/webs/terrestrial-forest/osa-wet-toad-carrion.json | PARTIAL | 1 DOI citation(s) match; 1 citation(s) without DOI not opened yet |
| oxshott-pine-insect-web | data/webs/terrestrial-forest/oxshott-pine-insect-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
| rasca-forest-soil | data/webs/terrestrial-forest/rasca-forest-soil.json | NEEDS FIXES | Potapov pages wrong |
| sumatra-rainforest-energy-web | data/webs/terrestrial-forest/sumatra-rainforest-energy-web.json | PASS | 3 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| team-tropical-mammal-webs | data/webs/terrestrial-forest/team-tropical-mammal-webs.json | PASS | 1 citation(s) match the Crossref/DOI record (title, author, year, volume, page) |
| trelease-woods-bird-web | data/webs/terrestrial-forest/trelease-woods-bird-web.json | PARTIAL | 1 DOI citation(s) match; 2 citation(s) without DOI not opened yet |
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
| australian-brown-web | data/webs/desert/australian-brown-web.json | not started |  |
| chihuahuan-rabbit-carrion | data/webs/desert/chihuahuan-rabbit-carrion.json | not started |  |
| freeling-springs | data/webs/desert/freeling-springs.json | not started |  |
| gulf-of-california-islands | data/webs/desert/gulf-of-california-islands.json | not started |  |
| namib-fog-oasis | data/webs/desert/namib-fog-oasis.json | not started |  |
| aiguillon-cove | data/webs/estuary/aiguillon-cove.json | not started |  |
| apalachicola-bay-ewe | data/webs/estuary/apalachicola-bay-ewe.json | not started |  |
| bahia-falsa-san-quintin-parasite-web | data/webs/estuary/bahia-falsa-san-quintin-parasite-web.json | not started |  |
| bahia-malaga | data/webs/estuary/bahia-malaga.json | not started |  |
| bamboung | data/webs/estuary/bamboung.json | not started |  |
| bandon-bay | data/webs/estuary/bandon-bay.json | not started |  |
| barnegat-bay-ewe | data/webs/estuary/barnegat-bay-ewe.json | not started |  |
| brouage-mudflat | data/webs/estuary/brouage-mudflat.json | not started |  |
| caete-mangrove-estuary | data/webs/estuary/caete-mangrove-estuary.json | not started |  |
| cape-ann-tidal-inlet-webs | data/webs/estuary/cape-ann-tidal-inlet-webs.json | not started |  |
| carpinteria-salt-marsh-parasite-web | data/webs/estuary/carpinteria-salt-marsh-parasite-web.json | not started |  |
| carretas-pereyra | data/webs/estuary/carretas-pereyra.json | not started |  |
| celestun-lagoon | data/webs/estuary/celestun-lagoon.json | not started |  |
| chantuto-panzacola | data/webs/estuary/chantuto-panzacola.json | not started |  |
| chesapeake-bay | data/webs/estuary/chesapeake-bay.json | not started |  |
| coorong-south-lagoon | data/webs/estuary/coorong-south-lagoon.json | not started |  |
| crystal-river-power-plant-web | data/webs/estuary/crystal-river-power-plant-web.json | not started |  |
| ebrie-lagoon-ecopath | data/webs/estuary/ebrie-lagoon-ecopath.json | not started |  |
| elkhorn-slough-macginitie-web | data/webs/estuary/elkhorn-slough-macginitie-web.json | not started |  |
| florida-bay-ewe | data/webs/estuary/florida-bay-ewe.json | not started |  |
| gazi-bay | data/webs/estuary/gazi-bay.json | not started |  |
| gironde-estuary | data/webs/estuary/gironde-estuary.json | not started |  |
| golfo-dulce | data/webs/estuary/golfo-dulce.json | not started |  |
| gulf-of-nicoya | data/webs/estuary/gulf-of-nicoya.json | not started |  |
| huizache-caimanero | data/webs/estuary/huizache-caimanero.json | not started |  |
| knysna-estuary-web | data/webs/estuary/knysna-estuary-web.json | not started |  |
| long-island-ddt-estuary-web | data/webs/estuary/long-island-ddt-estuary-web.json | not started |  |
| mae-klong-estuary | data/webs/estuary/mae-klong-estuary.json | not started |  |
| mandinga-lagoon | data/webs/estuary/mandinga-lagoon.json | not started |  |
| mondego-benthic | data/webs/estuary/mondego-benthic.json | not started |  |
| mont-saint-michel-bay | data/webs/estuary/mont-saint-michel-bay.json | not started |  |
| narragansett-bay | data/webs/estuary/narragansett-bay.json | not started |  |
| nokoue-lagoon-ecopath | data/webs/estuary/nokoue-lagoon-ecopath.json | not started |  |
| otago-harbour-intertidal | data/webs/estuary/otago-harbour-intertidal.json | not started |  |
| pamlico-oligohaline-web | data/webs/estuary/pamlico-oligohaline-web.json | not started |  |
| pearl-river-estuary | data/webs/estuary/pearl-river-estuary.json | not started |  |
| port-phillip-bay | data/webs/estuary/port-phillip-bay.json | not started |  |
| rio-de-la-plata | data/webs/estuary/rio-de-la-plata.json | not started |  |
| san-simon-bay | data/webs/estuary/san-simon-bay.json | not started |  |
| sapelo-salt-marsh-web | data/webs/estuary/sapelo-salt-marsh-web.json | not started |  |
| seine-southern-channel | data/webs/estuary/seine-southern-channel.json | not started |  |
| sirinhaem-estuary | data/webs/estuary/sirinhaem-estuary.json | not started |  |
| st-marks-seagrass-web | data/webs/estuary/st-marks-seagrass-web.json | not started |  |
| tapong-bay-lagoon-ecopath | data/webs/estuary/tapong-bay-lagoon-ecopath.json | not started |  |
| terminos-seagrass-mangrove | data/webs/estuary/terminos-seagrass-mangrove.json | not started |  |
| xinhuwei-estuary-dolphin-ecopath | data/webs/estuary/xinhuwei-estuary-dolphin-ecopath.json | not started |  |
| yellow-river-estuary | data/webs/estuary/yellow-river-estuary.json | not started |  |
| ythan-estuary | data/webs/estuary/ythan-estuary.json | not started |  |
| zuari-estuary-ecopath | data/webs/estuary/zuari-estuary-ecopath.json | not started |  |
| atlantic-rainforest-streams | data/webs/freshwater/atlantic-rainforest-streams.json | not started |  |
| bridge-brook-lake | data/webs/freshwater/bridge-brook-lake.json | not started |  |
| broadstone-stream | data/webs/freshwater/broadstone-stream.json | not started |  |
| chassahowitzka-spring-river-ecopath | data/webs/freshwater/chassahowitzka-spring-river-ecopath.json | not started |  |
| danjiangkou-reservoir | data/webs/freshwater/danjiangkou-reservoir.json | not started |  |
| deep-creek-desert-stream | data/webs/freshwater/deep-creek-desert-stream.json | not started |  |
| duffin-creek-seasonal-webs | data/webs/freshwater/duffin-creek-seasonal-webs.json | not started |  |
| es-george-amphibian-pond-web | data/webs/freshwater/es-george-amphibian-pond-web.json | not started |  |
| gatun-lake-pre-invasion | data/webs/freshwater/gatun-lake-pre-invasion.json | not started |  |
| great-slave-lake | data/webs/freshwater/great-slave-lake.json | not started |  |
| gredos-alpine-lakes | data/webs/freshwater/gredos-alpine-lakes.json | not started |  |
| hardknott-gill-acid-stream-web | data/webs/freshwater/hardknott-gill-acid-stream-web.json | not started |  |
| hengill-stream-webs | data/webs/freshwater/hengill-stream-webs.json | not started |  |
| itaipu-reservoir | data/webs/freshwater/itaipu-reservoir.json | not started |  |
| ivishak-spring-stream | data/webs/freshwater/ivishak-spring-stream.json | not started |  |
| kentucky-springbrook-web | data/webs/freshwater/kentucky-springbrook-web.json | not started |  |
| laguna-de-bay-fishpen-ecopath | data/webs/freshwater/laguna-de-bay-fishpen-ecopath.json | not started |  |
| lake-chad | data/webs/freshwater/lake-chad.json | not started |  |
| lake-constance-pelagic | data/webs/freshwater/lake-constance-pelagic.json | not started |  |
| lake-hayq | data/webs/freshwater/lake-hayq.json | not started |  |
| lake-malawi-rocky-shore | data/webs/freshwater/lake-malawi-rocky-shore.json | not started |  |
| lake-malawi | data/webs/freshwater/lake-malawi.json | not started |  |
| lake-ontario-offshore-web | data/webs/freshwater/lake-ontario-offshore-web.json | not started |  |
| lake-qiandaohu | data/webs/freshwater/lake-qiandaohu.json | not started |  |
| lake-texoma-cove-web | data/webs/freshwater/lake-texoma-cove-web.json | not started |  |
| lake-trichonis-ecopath | data/webs/freshwater/lake-trichonis-ecopath.json | not started |  |
| lake-victoria | data/webs/freshwater/lake-victoria.json | not started |  |
| lake-vortsjarv | data/webs/freshwater/lake-vortsjarv.json | not started |  |
| lerderderg-intermittent-stream | data/webs/freshwater/lerderderg-intermittent-stream.json | not started |  |
| linesville-creek-web | data/webs/freshwater/linesville-creek-web.json | not started |  |
| little-rock-lake | data/webs/freshwater/little-rock-lake.json | not started |  |
| llanos-stream-fish-webs | data/webs/freshwater/llanos-stream-fish-webs.json | not started |  |
| maine-forest-stream-web | data/webs/freshwater/maine-forest-stream-web.json | not started |  |
| mill-stream-chalk-web | data/webs/freshwater/mill-stream-chalk-web.json | not started |  |
| minneriya-reservoir-fish-web | data/webs/freshwater/minneriya-reservoir-fish-web.json | not started |  |
| mulgrave-river | data/webs/freshwater/mulgrave-river.json | not started |  |
| nz-pine-harvest-stream-webs | data/webs/freshwater/nz-pine-harvest-stream-webs.json | not started |  |
| nz-stream-webs | data/webs/freshwater/nz-stream-webs.json | not started |  |
| ovre-heimdalsvatn | data/webs/freshwater/ovre-heimdalsvatn.json | not started |  |
| peri-lake-coastal-web | data/webs/freshwater/peri-lake-coastal-web.json | not started |  |
| potreirinho-creek | data/webs/freshwater/potreirinho-creek.json | not started |  |
| rheidol-stream-web | data/webs/freshwater/rheidol-stream-web.json | not started |  |
| river-cam-fish-web | data/webs/freshwater/river-cam-fish-web.json | not started |  |
| sitios-novos-reservoir | data/webs/freshwater/sitios-novos-reservoir.json | not started |  |
| skipwith-pond | data/webs/freshwater/skipwith-pond.json | not started |  |
| tapajos-river | data/webs/freshwater/tapajos-river.json | not started |  |
| tuesday-lake | data/webs/freshwater/tuesday-lake.json | not started |  |
| upper-mississippi-dam19-web | data/webs/freshwater/upper-mississippi-dam19-web.json | not started |  |
| upper-peirce-reservoir | data/webs/freshwater/upper-peirce-reservoir.json | not started |  |
| vilas-temporary-pond-webs | data/webs/freshwater/vilas-temporary-pond-webs.json | not started |  |
| welsh-dee-tributaries-web | data/webs/freshwater/welsh-dee-tributaries-web.json | not started |  |
| yellowstone-thermal-spring | data/webs/freshwater/yellowstone-thermal-spring.json | not started |  |
| yorkshire-streams-percival-web | data/webs/freshwater/yorkshire-streams-percival-web.json | not started |  |
| azerbaijan-tetrapod-mosaic | data/webs/grassland/azerbaijan-tetrapod-mosaic.json | not started |  |
| ex-arable-heathland-succession | data/webs/grassland/ex-arable-heathland-succession.json | not started |  |
| ithaca-dung-insect-web | data/webs/grassland/ithaca-dung-insect-web.json | not started |  |
| magellanic-rabbit-steppe | data/webs/grassland/magellanic-rabbit-steppe.json | not started |  |
| schiermonnikoog-soil-succession | data/webs/grassland/schiermonnikoog-soil-succession.json | not started |  |
| scotch-broom-silwood | data/webs/grassland/scotch-broom-silwood.json | not started |  |
| serengeti | data/webs/grassland/serengeti.json | not started |  |
| shortgrass-prairie | data/webs/grassland/shortgrass-prairie.json | not started |  |
| aleutian-islands-1963 | data/webs/marine/aleutian-islands-1963.json | not started |  |
| angola-shelf | data/webs/marine/angola-shelf.json | not started |  |
| azores-open-ocean-ewe | data/webs/marine/azores-open-ocean-ewe.json | not started |  |
| baffin-bay | data/webs/marine/baffin-bay.json | not started |  |
| baltic-sea | data/webs/marine/baltic-sea.json | not started |  |
| banc-darguin | data/webs/marine/banc-darguin.json | not started |  |
| barents-sea | data/webs/marine/barents-sea.json | not started |  |
| barra-del-chuy-sandy-beach-ecopath | data/webs/marine/barra-del-chuy-sandy-beach-ecopath.json | not started |  |
| beaufort-sea | data/webs/marine/beaufort-sea.json | not started |  |
| bolinao-reef-flat-ecopath | data/webs/marine/bolinao-reef-flat-ecopath.json | not started |  |
| burgess-shale-web | data/webs/marine/burgess-shale-web.json | not started |  |
| cape-flattery-intertidal-web | data/webs/marine/cape-flattery-intertidal-web.json | not started |  |
| cape-sandy-beach-web | data/webs/marine/cape-sandy-beach-web.json | not started |  |
| cape-verde-shelf-ecopath | data/webs/marine/cape-verde-shelf-ecopath.json | not started |  |
| ceara-tide-pool-gjbp1 | data/webs/marine/ceara-tide-pool-gjbp1.json | not started |  |
| celtic-sea-shelf | data/webs/marine/celtic-sea-shelf.json | not started |  |
| chatham-rise | data/webs/marine/chatham-rise.json | not started |  |
| chengjiang-shale-web | data/webs/marine/chengjiang-shale-web.json | not started |  |
| danajon-reef | data/webs/marine/danajon-reef.json | not started |  |
| del-mar-kelp-bed-web | data/webs/marine/del-mar-kelp-bed-web.json | not started |  |
| east-bass-strait | data/webs/marine/east-bass-strait.json | not started |  |
| east-scotia-ridge-vents | data/webs/marine/east-scotia-ridge-vents.json | not started |  |
| eastern-bering-sea | data/webs/marine/eastern-bering-sea.json | not started |  |
| eastern-chukchi-sea | data/webs/marine/eastern-chukchi-sea.json | not started |  |
| eastern-scotian-shelf-1980 | data/webs/marine/eastern-scotian-shelf-1980.json | not started |  |
| eastern-tropical-pacific-tuna-ecopath | data/webs/marine/eastern-tropical-pacific-tuna-ecopath.json | not started |  |
| eritrea-reef-ecopath | data/webs/marine/eritrea-reef-ecopath.json | not started |  |
| falkland-shelf-squid-ewe | data/webs/marine/falkland-shelf-squid-ewe.json | not started |  |
| faroe-shelf-ecopath | data/webs/marine/faroe-shelf-ecopath.json | not started |  |
| french-frigate-shoals | data/webs/marine/french-frigate-shoals.json | not started |  |
| gom-seep-macrobenthos | data/webs/marine/gom-seep-macrobenthos.json | not started |  |
| guaymas-seep-clam-bed | data/webs/marine/guaymas-seep-clam-bed.json | not started |  |
| gulf-of-corinth-ecopath | data/webs/marine/gulf-of-corinth-ecopath.json | not started |  |
| gulf-of-gabes-ecopath | data/webs/marine/gulf-of-gabes-ecopath.json | not started |  |
| gulf-of-maine-1977-ecopath | data/webs/marine/gulf-of-maine-1977-ecopath.json | not started |  |
| gulf-of-thailand | data/webs/marine/gulf-of-thailand.json | not started |  |
| hauraki-gulf | data/webs/marine/hauraki-gulf.json | not started |  |
| hudson-bay | data/webs/marine/hudson-bay.json | not started |  |
| icelandic-waters-ecopath | data/webs/marine/icelandic-waters-ecopath.json | not started |  |
| independencia-bay-enso-ewe | data/webs/marine/independencia-bay-enso-ewe.json | not started |  |
| java-sea | data/webs/marine/java-sea.json | not started |  |
| karnataka-arabian-sea | data/webs/marine/karnataka-arabian-sea.json | not started |  |
| kerguelen-plateau | data/webs/marine/kerguelen-plateau.json | not started |  |
| kzn-bight-thukela-ecopath | data/webs/marine/kzn-bight-thukela-ecopath.json | not started |  |
| lesser-antilles-pelagic-ecopath | data/webs/marine/lesser-antilles-pelagic-ecopath.json | not started |  |
| leyte-gulf-reef-ecopath | data/webs/marine/leyte-gulf-reef-ecopath.json | not started |  |
| lough-hyne | data/webs/marine/lough-hyne.json | not started |  |
| madeira-oceanic-ewe | data/webs/marine/madeira-oceanic-ewe.json | not started |  |
| madeira-tidepool-webs | data/webs/marine/madeira-tidepool-webs.json | not started |  |
| maputo-tide-pool-webs | data/webs/marine/maputo-tide-pool-webs.json | not started |  |
| monterey-rocky-intertidal-webs | data/webs/marine/monterey-rocky-intertidal-webs.json | not started |  |
| moreton-bay | data/webs/marine/moreton-bay.json | not started |  |
| ne-venezuela-shelf-ecopath | data/webs/marine/ne-venezuela-shelf-ecopath.json | not started |  |
| newfoundland-labrador-shelf-1985 | data/webs/marine/newfoundland-labrador-shelf-1985.json | not started |  |
| north-sea-1981-ecopath | data/webs/marine/north-sea-1981-ecopath.json | not started |  |
| north-west-shelf | data/webs/marine/north-west-shelf.json | not started |  |
| northern-benguela | data/webs/marine/northern-benguela.json | not started |  |
| northern-california-current-webs | data/webs/marine/northern-california-current-webs.json | not started |  |
| northern-gulf-st-lawrence-1985 | data/webs/marine/northern-gulf-st-lawrence-1985.json | not started |  |
| northern-humboldt-enso-ewe | data/webs/marine/northern-humboldt-enso-ewe.json | not started |  |
| northern-oman-sea | data/webs/marine/northern-oman-sea.json | not started |  |
| northern-south-china-sea-1970 | data/webs/marine/northern-south-china-sea-1970.json | not started |  |
| oregon-washington-upwelling-pelagic-web | data/webs/marine/oregon-washington-upwelling-pelagic-web.json | not started |  |
| pacific-upwelling-plankton-web | data/webs/marine/pacific-upwelling-plankton-web.json | not started |  |
| pagasitikos-gulf-ecopath | data/webs/marine/pagasitikos-gulf-ecopath.json | not started |  |
| plymouth-rockpool-webs | data/webs/marine/plymouth-rockpool-webs.json | not started |  |
| portuguese-continental-shelf | data/webs/marine/portuguese-continental-shelf.json | not started |  |
| portuguese-tide-pools | data/webs/marine/portuguese-tide-pools.json | not started |  |
| potter-cove | data/webs/marine/potter-cove.json | not started |  |
| prince-william-sound | data/webs/marine/prince-william-sound.json | not started |  |
| rocas-atoll-reef | data/webs/marine/rocas-atoll-reef.json | not started |  |
| ross-sea-shelf-web | data/webs/marine/ross-sea-shelf-web.json | not started |  |
| san-diego-sand-bottom-web | data/webs/marine/san-diego-sand-bottom-web.json | not started |  |
| san-jorge-gulf | data/webs/marine/san-jorge-gulf.json | not started |  |
| sanak-intertidal | data/webs/marine/sanak-intertidal.json | not started |  |
| santa-barbara-kelp-forest | data/webs/marine/santa-barbara-kelp-forest.json | not started |  |
| sao-paulo-tide-pool-cgp3 | data/webs/marine/sao-paulo-tide-pool-cgp3.json | not started |  |
| sao-paulo-tide-pool-pgubp3 | data/webs/marine/sao-paulo-tide-pool-pgubp3.json | not started |  |
| sechura-bay-enso-ewe | data/webs/marine/sechura-bay-enso-ewe.json | not started |  |
| sene-gambian-shelf | data/webs/marine/sene-gambian-shelf.json | not started |  |
| south-georgia-krill-foodweb | data/webs/marine/south-georgia-krill-foodweb.json | not started |  |
| southern-benguela | data/webs/marine/southern-benguela.json | not started |  |
| southern-scotia-sea-web | data/webs/marine/southern-scotia-sea-web.json | not started |  |
| st-lawrence-tide-pool-pp2i3 | data/webs/marine/st-lawrence-tide-pool-pp2i3.json | not started |  |
| strait-of-georgia-orca-salmon-ecopath | data/webs/marine/strait-of-georgia-orca-salmon-ecopath.json | not started |  |
| taputeranga-reef | data/webs/marine/taputeranga-reef.json | not started |  |
| tasmanian-seamounts | data/webs/marine/tasmanian-seamounts.json | not started |  |
| tasmanian-waters | data/webs/marine/tasmanian-waters.json | not started |  |
| thermaikos-gulf-ecopath | data/webs/marine/thermaikos-gulf-ecopath.json | not started |  |
| torch-bay-intertidal-web | data/webs/marine/torch-bay-intertidal-web.json | not started |  |
| tropical-epipelagic-parin-web | data/webs/marine/tropical-epipelagic-parin-web.json | not started |  |
| uvea-atoll | data/webs/marine/uvea-atoll.json | not started |  |
| visayan-sea-ewe | data/webs/marine/visayan-sea-ewe.json | not started |  |
| weddell-sea | data/webs/marine/weddell-sea.json | not started |  |
| west-greenland-shelf | data/webs/marine/west-greenland-shelf.json | not started |  |
| west-hawaii-reefs | data/webs/marine/west-hawaii-reefs.json | not started |  |
| western-aleutians-otter-web | data/webs/marine/western-aleutians-otter-web.json | not started |  |
| western-antarctic-peninsula | data/webs/marine/western-antarctic-peninsula.json | not started |  |
| western-bering-sea | data/webs/marine/western-bering-sea.json | not started |  |
| western-channel-ecopath | data/webs/marine/western-channel-ecopath.json | not started |  |
| bialowieza-seasonal-vertebrate-web | data/webs/terrestrial-forest/bialowieza-seasonal-vertebrate-web.json | not started |  |
| chaco-serrano-fragmentation | data/webs/terrestrial-forest/chaco-serrano-fragmentation.json | not started |  |
| duke-forest-rotting-log-webs | data/webs/terrestrial-forest/duke-forest-rotting-log-webs.json | not started |  |
| gearagh-forest-floor | data/webs/terrestrial-forest/gearagh-forest-floor.json | not started |  |
| hainich-beech-soil | data/webs/terrestrial-forest/hainich-beech-soil.json | not started |  |
| hulshorsterzand-soil-succession | data/webs/terrestrial-forest/hulshorsterzand-soil-succession.json | not started |  |
| jiron-dog-carrion | data/webs/terrestrial-forest/jiron-dog-carrion.json | not started |  |
| nepenthes-albomarginata-web | data/webs/terrestrial-forest/nepenthes-albomarginata-web.json | not started |  |
| nepenthes-ampullaria-web | data/webs/terrestrial-forest/nepenthes-ampullaria-web.json | not started |  |
| osa-wet-toad-carrion | data/webs/terrestrial-forest/osa-wet-toad-carrion.json | not started |  |
| oxshott-pine-insect-web | data/webs/terrestrial-forest/oxshott-pine-insect-web.json | not started |  |
| rasca-forest-soil | data/webs/terrestrial-forest/rasca-forest-soil.json | not started |  |
| sumatra-rainforest-energy-web | data/webs/terrestrial-forest/sumatra-rainforest-energy-web.json | not started |  |
| team-tropical-mammal-webs | data/webs/terrestrial-forest/team-tropical-mammal-webs.json | not started |  |
| trelease-woods-bird-web | data/webs/terrestrial-forest/trelease-woods-bird-web.json | not started |  |
| bylot-island-tundra | data/webs/tundra/bylot-island-tundra.json | not started |  |
| herschel-island-tundra | data/webs/tundra/herschel-island-tundra.json | not started |  |
| high-himalaya-aeolian | data/webs/tundra/high-himalaya-aeolian.json | not started |  |
| midtdalsbreen-pioneer | data/webs/tundra/midtdalsbreen-pioneer.json | not started |  |
| nenets-tundra | data/webs/tundra/nenets-tundra.json | not started |  |
| qassinnguit-glacier-foreland | data/webs/tundra/qassinnguit-glacier-foreland.json | not started |  |
| svalbard-metaweb | data/webs/tundra/svalbard-metaweb.json | not started |  |
| yamal-tundra-web | data/webs/tundra/yamal-tundra-web.json | not started |  |
| zackenberg-arctic-web | data/webs/tundra/zackenberg-arctic-web.json | not started |  |
| baia-da-onca | data/webs/wetland/baia-da-onca.json | not started |  |
| culbin-sands-lagoon | data/webs/wetland/culbin-sands-lagoon.json | not started |  |
| cypress-wetland | data/webs/wetland/cypress-wetland.json | not started |  |
| florida-keys-mangrove-island-webs | data/webs/wetland/florida-keys-mangrove-island-webs.json | not started |  |
| grand-caricaie-cladietum-control | data/webs/wetland/grand-caricaie-cladietum-control.json | not started |  |
| hwange-plankton-metaweb | data/webs/wetland/hwange-plankton-metaweb.json | not started |  |
| laramie-basin-saline-wetlands | data/webs/wetland/laramie-basin-saline-wetlands.json | not started |  |
| los-monegros-salt-lakes | data/webs/wetland/los-monegros-salt-lakes.json | not started |  |
| middle-parana-floodplain | data/webs/wetland/middle-parana-floodplain.json | not started |  |
| veta-la-palma-wetland | data/webs/wetland/veta-la-palma-wetland.json | not started |  |
| white-river-peatland-soils | data/webs/wetland/white-river-peatland-soils.json | not started |  |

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
| Prince William Sound |  | not started |  |
| Chesapeake Bay |  | not started |  |
| Tuesday Lake |  | not started |  |
| Little Rock Lake |  | not started |  |
| Shortgrass Prairie |  | not started |  |
| Serengeti |  | not started |  |
| Cypress Wetland |  | not started |  |
| Weddell Sea |  | not started |  |
| Tapajós River |  | not started |  |
| Southern Benguela |  | not started |  |
| Northern Benguela |  | not started |  |
| Banc d'Arguin & Mauritanian Shelf |  | not started |  |
| Sene-Gambian Shelf |  | not started |  |
| Magellanic/Fuegian Steppe |  | not started |  |
| Bamboung Bolong |  | not started |  |
| Namib Fog-Plant Oases |  | not started |  |
| Gazi Bay |  | not started |  |
| San José Dog Carrion |  | not started |  |
| Celestún Lagoon |  | not started |  |
| Términos Lagoon Seagrass & Mangrove |  | not started |  |
| Chantuto-Panzacola Lagoons |  | not started |  |
| Carretas-Pereyra Lagoons |  | not started |  |
| Huizache-Caimanero Lagoons |  | not started |  |
| Mandinga Lagoon |  | not started |  |
| Osa Toad Carrion |  | not started |  |
| Barents Sea |  | not started |  |
| Uvea Atoll |  | not started |  |
| French Frigate Shoals |  | not started |  |
| Mont Saint Michel Bay |  | not started |  |
| West Greenland Shelf |  | not started |  |
| Hudson Bay |  | not started |  |
| Baffin Bay |  | not started |  |
| Eastern Chukchi Sea |  | not started |  |
| Eastern Bering Sea |  | not started |  |
| Western Bering Sea |  | not started |  |
| Beaufort Sea |  | not started |  |
| Midtdalsbreen Glacier Foreland |  | not started |  |
| Freeling Springs |  | not started |  |
| Gulf of California Desert Islands |  | not started |  |
| Boolcoomatta Brown Web |  | not started |  |
| Gironde Estuary |  | not started |  |
| Veta la Palma Wetland |  | not started |  |
| Bahía Málaga |  | not started |  |
| High Himalaya (Everest–Makalu) |  | not started |  |
| Brouage Mudflat |  | not started |  |
| Qassinnguit Glacier Foreland |  | not started |  |
| Râşca Beech Forest Soil |  | not started |  |
| Hwange Savanna Waterholes |  | not started |  |
| Seine Estuary (Southern Channel) |  | not started |  |
| Gulf of Nicoya |  | not started |  |
| Golfo Dulce |  | not started |  |
| Aiguillon Cove |  | not started |  |
| Pearl River Estuary |  | not started |  |
| Culbin Sands Lagoon |  | not started |  |
| Ythan Estuary |  | not started |  |
| Lough Hyne |  | not started |  |
| Java Sea (North Coast of Central Java) |  | not started |  |
| Celtic Sea Shelf |  | not started |  |
| Northern Oman Sea |  | not started |  |
| Gulf of Thailand (1980) |  | not started |  |
| East Scotia Ridge Vents |  | not started |  |
| Guaymas Basin Seep Clam Bed |  | not started |  |
| Baltic Sea (Baltic Proper) |  | not started |  |
| Gulf of Mexico Cold-Seep Macrobenthos |  | not started |  |
| Scotch Broom Scrub (Silwood Park) |  | not started |  |
| San Jorge Gulf |  | not started |  |
| Hainich Beech Forest Soil |  | not started |  |
| Río de la Plata |  | not started |  |
| San Simón Bay |  | not started |  |
| La Muerte Salt Lake |  | not started |  |
| Chaco Serrano Forest Interior |  | not started |  |
| Middle Paraná Floodplain |  | not started |  |
| Bylot Island Tundra |  | not started |  |
| Azerbaijan Forest–Steppe Mosaic |  | not started |  |
| Nepenthes albomarginata Pitcher Web |  | not started |  |
| Laramie Basin Saline Wetlands |  | not started |  |
| Bandon Bay (2016) |  | not started |  |
| Hauraki Gulf (baseline model) |  | not started |  |
| Otago Harbour Intertidal Mudflats |  | not started |  |
| Kerguelen Plateau |  | not started |  |
| Taputeranga Marine Reserve (pre-reserve 2008) |  | not started |  |
| East Bass Strait (1994) |  | not started |  |
| North West Shelf (late 1980s) |  | not started |  |
| Chatham Rise |  | not started |  |
| Mae Klong Estuary (2005–2006) |  | not started |  |
| Puakō Reef (West Hawaiʻi) |  | not started |  |
| Danajon Bank Reef |  | not started |  |
| Białowieża Summer Vertebrate Predator–Prey Web |  | not started |  |
| Santa Barbara Channel Kelp Forest |  | not started |  |
| Baía da Onça Oxbow Lake |  | not started |  |
| Itaipu Reservoir |  | not started |  |
| Ivishak Spring Stream |  | not started |  |
| Western Aleutians Sea Otter–Urchin Web |  | not started |  |
| Aleutian Islands (1963) |  | not started |  |
| Torch Bay Rocky Intertidal |  | not started |  |
| Grande Cariçaie Marsh (Unmown Cladietum) |  | not started |  |
| Angolan Shelf (1986) |  | not started |  |
| Ross Sea Continental Shelf |  | not started |  |
| Western Antarctic Peninsula (late 1990s baseline) |  | not started |  |
| Potter Cove |  | not started |  |
| Cananéia Atlantic Forest Streams |  | not started |  |
| Coorong South Lagoon |  | not started |  |
| Port Phillip Bay |  | not started |  |
| Lerderderg River (Site A, May 1985) |  | not started |  |
| Moreton Bay (1990 baseline) |  | not started |  |
| Mulgrave River (Wet Tropics) |  | not started |  |
| Tasmanian Seamounts Marine Reserve |  | not started |  |
| Tasmanian Waters |  | not started |  |
| Caeté Mangrove Estuary |  | not started |  |
| Potreirinho Creek |  | not started |  |
| São Paulo Tide Pool CGP3 |  | not started |  |
| Ubatuba Tide Pool PGUBP3 |  | not started |  |
| Rocas Atoll Reef (2012 baseline) |  | not started |  |
| Sirinhaém River Estuary (2013) |  | not started |  |
| Sítios Novos Reservoir (EcoBase #744 static model) |  | not started |  |
| Ceará Tide Pool GJBP1 (Guajirú) |  | not started |  |
| Bridge Brook Lake |  | not started |  |
| Broadstone Stream |  | not started |  |
| Upper Peirce Reservoir (Singapore) |  | not started |  |
| Herschel Island Tundra |  | not started |  |
| Eastern Scotian Shelf 1980–1985 |  | not started |  |
| Newfoundland–Labrador Shelf 2J3KL (1985–1987) |  | not started |  |
| Northern Gulf of St. Lawrence 1985–1987 |  | not started |  |
| St. Lawrence Tide Pool PP2I3 (Pointe-au-Père) |  | not started |  |
| White River Sphagnum Fen Soil |  | not started |  |
| Northern South China Sea Continental Shelf (1970s) |  | not started |  |
| Danjiangkou Reservoir |  | not started |  |
| Lake Qiandaohu |  | not started |  |
| River Cam Fish Community |  | not started |  |
| Yellow River Estuary |  | not started |  |
| Great Slave Lake |  | not started |  |
| River Rheidol Main Stream |  | not started |  |
| Barra del Chuy Sandy Beach |  | not started |  |
| Gulf of Gabès |  | not started |  |
| Sumatra Lowland Rainforest |  | not started |  |
| Volcán Barva Forest Mammals |  | not started |  |
| Lake Malawi |  | not started |  |
| Icelandic Waters |  | not started |  |
| Northern Humboldt Current |  | not started |  |
| Independencia Bay |  | not started |  |
| Sechura Bay |  | not started |  |
| Faroe Islands Shelf |  | not started |  |
| Zackenberg Valley |  | not started |  |
| Svalbard Tundra & Sea |  | not started |  |
| Lake Trichonis |  | not started |  |
| Pagasitikos Gulf |  | not started |  |
| Thermaikos Gulf |  | not started |  |
| Gulf of Corinth |  | not started |  |
| Gearagh Forest Floor |  | not started |  |
| South Georgia Shelf |  | not started |  |
| Southern Scotia Sea |  | not started |  |
| Falkland Shelf |  | not started |  |
| Sanak Island Shore |  | not started |  |
| Narragansett Bay |  | not started |  |
| Northeastern Venezuela Shelf |  | not started |  |
| Llanos Streams |  | not started |  |
| Leyte Gulf Reefs |  | not started |  |
| Laguna de Bay in the Fish Pen Years, 1980 |  | not started |  |
| Visayan Sea |  | not started |  |
| Bolinao Reef Flat |  | not started |  |
| Porto da Cruz Tide Pool |  | not started |  |
| Cape Verde Shelf |  | not started |  |
| Madeira Open Ocean |  | not started |  |
| Azores Open Ocean (1997) |  | not started |  |
| Mondego Eelgrass Meadow |  | not started |  |
| Lourinhã Coast Tide Pool |  | not started |  |
| Portuguese Continental Shelf |  | not started |  |
| Xin-Huwei River Estuary |  | not started |  |
| Tapong Bay Lagoon |  | not started |  |
| Lake Malawi Rocky Shore |  | not started |  |
| Oxshott Heath Pines |  | not started |  |
| Welsh Dee Tributaries |  | not started |  |
| Yorkshire River Beds, 1929 |  | not started |  |
| Hardknott Gill |  | not started |  |
| Mill Stream |  | not started |  |
| Mount Batten Rock Pool |  | not started |  |
| North Sea in 1981 |  | not started |  |
| Western English Channel (1994) |  | not started |  |
| Tropical Open Ocean |  | not started |  |
| Eastern Tropical Pacific Tuna Grounds |  | not started |  |
| Pacific Upwelling Plankton |  | not started |  |
| Skipwith Pond |  | not started |  |
| Crystal River Bay |  | not started |  |
| St. Marks Seagrass Meadow, Winter |  | not started |  |
| Florida Keys Mangrove Island E2 |  | not started |  |
| Apalachicola Bay |  | not started |  |
| Florida Bay |  | not started |  |
| Sapelo Island Salt Marsh |  | not started |  |
| Long Island Estuary, 1967 |  | not started |  |
| Cape Ann Mudflat |  | not started |  |
| Pamlico River Estuary |  | not started |  |
| Barnegat Bay (1981) |  | not started |  |
| Gulf of Maine (1977–1986) |  | not started |  |
| Cape Flattery Rocky Shore |  | not started |  |
| Northern California Current, 2003 |  | not started |  |
| Oregon & Washington Coast in the 1983 El Niño |  | not started |  |
| Strait of Georgia (1950) |  | not started |  |
| Upper Mississippi, Dam 19 |  | not started |  |
| Kentucky Spring Brook |  | not started |  |
| Michigan Salamander Ponds |  | not started |  |
| Lake Texoma Cove |  | not started |  |
| Linesville Creek |  | not started |  |
| Vilas County Temporary Ponds |  | not started |  |
| Peri Lake in January |  | not started |  |
| Minneriya Reservoir |  | not started |  |
| Thukela Mouth, KwaZulu-Natal Bight |  | not started |  |
| Knysna Estuary |  | not started |  |
| Lake Ontario Offshore (2001–2005) |  | not started |  |
| Duffin Creek Riffle |  | not started |  |
| Chassahowitzka Spring River |  | not started |  |
| Duke Forest Rotting Pine Log |  | not started |  |
| Martins Stream, Maine |  | not started |  |
| Ithaca Cow Pat, Day One |  | not started |  |
| Laguna Grande de Gredos |  | not started |  |
| Eritrean Red Sea Reefs |  | not started |  |
| Lesser Antilles Open Ocean |  | not started |  |
| Zuari Estuary |  | not started |  |
| Arabian Sea off Karnataka |  | not started |  |
| Ébrié Lagoon |  | not started |  |
| Lake Nokoué |  | not started |  |
| Venlaw Stream After Logging |  | not started |  |
| Inhaca Island Tide Pool |  | not started |  |
| Trelease Woods Summer Birds |  | not started |  |
| Cape Peninsula Sandy Beaches |  | not started |  |
| Del Mar Kelp Bed |  | not started |  |
| Elkhorn Slough |  | not started |  |
| Sealab II Sand Bottom |  | not started |  |
| Monterey Bay Barnacle & Seaweed Belt |  | not started |  |
| Carpinteria Salt Marsh |  | not started |  |
| Burgess Shale |  | not started |  |
| Chengjiang Fossil Seabed |  | not started |  |
| Schiermonnikoog Dune Soil |  | not started |  |
| Dutch Heathland Soil |  | not started |  |
| Hulshorsterzand Pine Forest Soil |  | not started |  |
| Nepenthes ampullaria Pitcher Web |  | not started |  |
| Bahía Falsa, San Quintín |  | not started |  |
| Dempsters Stream |  | not started |  |
| Yamal Tundra |  | not started |  |
| Hengill Warm Stream |  | not started |  |
| Chihuahuan Rabbit Carrion |  | not started |  |
| Lake Constance (open water) |  | not started |  |
| Øvre Heimdalsvatn |  | not started |  |
| Yellowstone Thermal Spring |  | not started |  |
| Deep Creek (Curlew Valley) |  | not started |  |
| Nenets Tundra |  | not started |  |
| Gatun Lake (before peacock bass) |  | not started |  |
| Lake Võrtsjärv |  | not started |  |
| Lake Hayq |  | not started |  |
| Lake Chad (1970–1972) |  | not started |  |
| Lake Victoria (Kenyan waters) |  | not started |  |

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
| audits/2026-12-20-santa-barbara-kelp-forest.md |  | not started |  |
| audits/AUDIT-REGISTER.md |  | not started |  |
| blocked/central-africa-forest-research.md |  | not started |  |
| blocked/central-africa-forest.md |  | not started |  |
| blocked/indonesia-papua-research.md |  | not started |  |
| blocked/indonesia-papua.md |  | not started |  |
| blocked/italy-research.md |  | not started |  |
| blocked/italy.md |  | not started |  |
| blocked/lithuania-research.md |  | not started |  |
| blocked/lithuania.md |  | not started |  |
| blocked/micronesia-research.md |  | not started |  |
| blocked/micronesia.md |  | not started |  |
| blocked/nile-lower-egypt-research.md |  | not started |  |
| blocked/nile-lower-egypt.md |  | not started |  |
| blocked/soest-pasture-microfauna-research.md |  | not started |  |
| blocked/soest-pasture-microfauna.md |  | not started |  |
| blocked/theme-mangroves-seagrass-research.md |  | not started |  |
| blocked/theme-mangroves-seagrass.md |  | not started |  |
| blocked/theme-streams-rivers-research.md |  | not started |  |
| blocked/theme-streams-rivers.md |  | not started |  |
| blocked/upper-guinea-coast-research.md |  | not started |  |
| blocked/upper-guinea-coast.md |  | not started |  |
| blocked/vietnam-research.md |  | not started |  |
| blocked/vietnam.md |  | not started |  |
| docs/data-format.md |  | NEEDS FIXES | Map text |
| docs/region-checklist.md |  | PASS | Read |
| docs/research.md |  | NEEDS FIXES | Outdated copy |
| implemented/researched/africa-research.md |  | not started |  |
| implemented/researched/alaska-interior-research.md |  | not started |  |
| implemented/researched/alpine-europe-research.md |  | not started |  |
| implemented/researched/angola-research.md |  | not started |  |
| implemented/researched/antarctic-ross-peninsula-research.md |  | not started |  |
| implemented/researched/arctic-marine-research.md |  | not started |  |
| implemented/researched/argentina-research.md |  | not started |  |
| implemented/researched/asia-research.md |  | not started |  |
| implemented/researched/atlantic-rainforest-streams-research.md |  | not started |  |
| implemented/researched/aus-murray-darling-research.md |  | not started |  |
| implemented/researched/aus-queensland-research.md |  | not started |  |
| implemented/researched/aus-tasmania-alps-research.md |  | not started |  |
| implemented/researched/australia-oceania-research.md |  | not started |  |
| implemented/researched/azerbaijan-research.md |  | not started |  |
| implemented/researched/brazil-amazon-aquatic-research.md |  | not started |  |
| implemented/researched/brazil-atlantic-coast-research.md |  | not started |  |
| implemented/researched/brazil-northeast-coast-research.md |  | not started |  |
| implemented/researched/bridge-brook-lake-research.md |  | not started |  |
| implemented/researched/broadstone-stream-research.md |  | not started |  |
| implemented/researched/brunei-singapore-research.md |  | not started |  |
| implemented/researched/canada-arctic-archipelago-research.md |  | not started |  |
| implemented/researched/canada-atlantic-research.md |  | not started |  |
| implemented/researched/canada-boreal-shield-research.md |  | not started |  |
| implemented/researched/china-south-china-sea-research.md |  | not started |  |
| implemented/researched/china-yangtze-research.md |  | not started |  |
| implemented/researched/china-yellow-sea-bohai-research.md |  | not started |  |
| implemented/researched/colombia-research.md |  | not started |  |
| implemented/researched/coral-reefs-research.md |  | not started |  |
| implemented/researched/costa-rica-research.md |  | not started |  |
| implemented/researched/deep-sea-research.md |  | not started |  |
| implemented/researched/desert-research.md |  | not started |  |
| implemented/researched/england-wales-research.md |  | not started |  |
| implemented/researched/europe-research.md |  | not started |  |
| implemented/researched/falklands-south-georgia-research.md |  | not started |  |
| implemented/researched/faroe-jan-mayen-research.md |  | not started |  |
| implemented/researched/france-research.md |  | not started |  |
| implemented/researched/gatun-lake-pre-invasion-research.md |  | not started |  |
| implemented/researched/germany-research.md |  | not started |  |
| implemented/researched/great-slave-lake-research.md |  | not started |  |
| implemented/researched/gredos-alpine-lakes-research.md |  | not started |  |
| implemented/researched/greece-cyprus-malta-research.md |  | not started |  |
| implemented/researched/greenland.md |  | not started |  |
| implemented/researched/gulf-of-guinea-west-research.md |  | not started |  |
| implemented/researched/hengill-stream-webs-research.md |  | not started |  |
| implemented/researched/high-seas-pelagic-research.md |  | not started |  |
| implemented/researched/horn-of-africa-research.md |  | not started |  |
| implemented/researched/india-west-coast-shelf-research.md |  | not started |  |
| implemented/researched/ireland-research.md |  | not started |  |
| implemented/researched/kenya-research.md |  | not started |  |
| implemented/researched/lake-chad-ecopath-research.md |  | not started |  |
| implemented/researched/lake-constance-pelagic-research.md |  | not started |  |
| implemented/researched/lake-hayq-ecopath-research.md |  | not started |  |
| implemented/researched/lake-malawi-research.md |  | not started |  |
| implemented/researched/lake-victoria-research.md |  | not started |  |
| implemented/researched/lake-vortsjarv-research.md |  | not started |  |
| implemented/researched/lesser-antilles-research.md |  | not started |  |
| implemented/researched/macaronesia-research.md |  | not started |  |
| implemented/researched/maghreb-research.md |  | not started |  |
| implemented/researched/malawi-mozambique-interior-research.md |  | not started |  |
| implemented/researched/malaysia-research.md |  | not started |  |
| implemented/researched/mexico-research.md |  | not started |  |
| implemented/researched/mozambique-coast-research.md |  | not started |  |
| implemented/researched/na-great-lakes-research.md |  | not started |  |
| implemented/researched/nepal-research.md |  | not started |  |
| implemented/researched/netherlands-research.md |  | not started |  |
| implemented/researched/nigeria-benin-research.md |  | not started |  |
| implemented/researched/north-america-great-plains-research.md |  | not started |  |
| implemented/researched/north-america-research.md |  | not started |  |
| implemented/researched/norway.md |  | not started |  |
| implemented/researched/nz-inland-terrestrial-research.md |  | not started |  |
| implemented/researched/nz-stream-webs-research.md |  | not started |  |
| implemented/researched/ovre-heimdalsvatn-research.md |  | not started |  |
| implemented/researched/patagonia.md |  | not started |  |
| implemented/researched/peru-research.md |  | not started |  |
| implemented/researched/philippines-beyond-danajon-research.md |  | not started |  |
| implemented/researched/poland.md |  | not started |  |
| implemented/researched/portugal-research.md |  | not started |  |
| implemented/researched/romania-research.md |  | not started |  |
| implemented/researched/russia-european-north-research.md |  | not started |  |
| implemented/researched/russia-siberian-arctic-research.md |  | not started |  |
| implemented/researched/scotland-research.md |  | not started |  |
| implemented/researched/skipwith-pond-research.md |  | not started |  |
| implemented/researched/south-africa-estuaries-research.md |  | not started |  |
| implemented/researched/south-africa-fynbos-karoo-research.md |  | not started |  |
| implemented/researched/south-america-research.md |  | not started |  |
| implemented/researched/spain-research.md |  | not started |  |
| implemented/researched/sri-lanka-research.md |  | not started |  |
| implemented/researched/taiwan-research.md |  | not started |  |
| implemented/researched/thailand-research.md |  | not started |  |
| implemented/researched/theme-lakes-research.md |  | not started |  |
| implemented/researched/theme-paleo-research.md |  | not started |  |
| implemented/researched/theme-parasite-inclusive-research.md |  | not started |  |
| implemented/researched/tropical-terrestrial-research.md |  | not started |  |
| implemented/researched/tundra-boreal-research.md |  | not started |  |
| implemented/researched/turkey-research.md |  | not started |  |
| implemented/researched/uruguay-research.md |  | not started |  |
| implemented/researched/us-appalachia-midwest-forest-research.md |  | not started |  |
| implemented/researched/us-atlantic-estuaries-research.md |  | not started |  |
| implemented/researched/us-california-inland-research.md |  | not started |  |
| implemented/researched/us-gulf-florida-research.md |  | not started |  |
| implemented/researched/us-mississippi-basin-research.md |  | not started |  |
| implemented/researched/us-northeast-inland-research.md |  | not started |  |
| implemented/researched/us-pacific-northwest-research.md |  | not started |  |
| implemented/researched/us-rockies-research.md |  | not started |  |
| implemented/researched/us-southeast-inland-research.md |  | not started |  |
| implemented/researched/us-southwest-deserts-research.md |  | not started |  |
| implemented/researched/venezuela-orinoco-research.md |  | not started |  |
| implemented/researched/zimbabwe-research.md |  | not started |  |
| implemented/verified/africa.md |  | not started |  |
| implemented/verified/alaska-interior.md |  | not started |  |
| implemented/verified/alpine-europe.md |  | not started |  |
| implemented/verified/angola.md |  | not started |  |
| implemented/verified/antarctic-ross-peninsula.md |  | not started |  |
| implemented/verified/arctic-marine.md |  | not started |  |
| implemented/verified/argentina.md |  | not started |  |
| implemented/verified/asia.md |  | not started |  |
| implemented/verified/atlantic-rainforest-streams.md |  | not started |  |
| implemented/verified/aus-murray-darling.md |  | not started |  |
| implemented/verified/aus-queensland.md |  | not started |  |
| implemented/verified/aus-tasmania-alps.md |  | not started |  |
| implemented/verified/australia-oceania.md |  | not started |  |
| implemented/verified/azerbaijan.md |  | not started |  |
| implemented/verified/brazil-amazon-aquatic.md |  | not started |  |
| implemented/verified/brazil-atlantic-coast.md |  | not started |  |
| implemented/verified/brazil-northeast-coast.md |  | not started |  |
| implemented/verified/bridge-brook-lake.md |  | not started |  |
| implemented/verified/broadstone-stream.md |  | not started |  |
| implemented/verified/brunei-singapore.md |  | not started |  |
| implemented/verified/canada-arctic-archipelago.md |  | not started |  |
| implemented/verified/canada-atlantic.md |  | not started |  |
| implemented/verified/canada-boreal-shield.md |  | not started |  |
| implemented/verified/china-south-china-sea.md |  | not started |  |
| implemented/verified/china-yangtze.md |  | not started |  |
| implemented/verified/china-yellow-sea-bohai.md |  | not started |  |
| implemented/verified/colombia.md |  | not started |  |
| implemented/verified/coral-reefs.md |  | not started |  |
| implemented/verified/costa-rica.md |  | not started |  |
| implemented/verified/deep-sea.md |  | not started |  |
| implemented/verified/desert.md |  | not started |  |
| implemented/verified/england-wales.md |  | not started |  |
| implemented/verified/europe.md |  | not started |  |
| implemented/verified/falklands-south-georgia.md |  | not started |  |
| implemented/verified/faroe-jan-mayen.md |  | not started |  |
| implemented/verified/france.md |  | not started |  |
| implemented/verified/gatun-lake-pre-invasion.md |  | not started |  |
| implemented/verified/germany.md |  | not started |  |
| implemented/verified/great-slave-lake.md |  | not started |  |
| implemented/verified/gredos-alpine-lakes.md |  | not started |  |
| implemented/verified/greece-cyprus-malta.md |  | not started |  |
| implemented/verified/greenland.md |  | not started |  |
| implemented/verified/gulf-of-guinea-west.md |  | not started |  |
| implemented/verified/hengill-stream-webs.md |  | not started |  |
| implemented/verified/high-seas-pelagic.md |  | not started |  |
| implemented/verified/horn-of-africa.md |  | not started |  |
| implemented/verified/india-west-coast-shelf.md |  | not started |  |
| implemented/verified/ireland.md |  | not started |  |
| implemented/verified/kenya.md |  | not started |  |
| implemented/verified/lake-chad-ecopath.md |  | not started |  |
| implemented/verified/lake-constance-pelagic.md |  | not started |  |
| implemented/verified/lake-hayq-ecopath.md |  | not started |  |
| implemented/verified/lake-malawi.md |  | not started |  |
| implemented/verified/lake-victoria.md |  | not started |  |
| implemented/verified/lake-vortsjarv.md |  | not started |  |
| implemented/verified/lesser-antilles.md |  | not started |  |
| implemented/verified/macaronesia.md |  | not started |  |
| implemented/verified/maghreb.md |  | not started |  |
| implemented/verified/malawi-mozambique-interior.md |  | not started |  |
| implemented/verified/malaysia.md |  | not started |  |
| implemented/verified/mexico.md |  | not started |  |
| implemented/verified/mozambique-coast.md |  | not started |  |
| implemented/verified/na-great-lakes.md |  | not started |  |
| implemented/verified/nepal.md |  | not started |  |
| implemented/verified/netherlands.md |  | not started |  |
| implemented/verified/nigeria-benin.md |  | not started |  |
| implemented/verified/north-america-great-plains.md |  | not started |  |
| implemented/verified/north-america.md |  | not started |  |
| implemented/verified/norway.md |  | not started |  |
| implemented/verified/nz-inland-terrestrial.md |  | not started |  |
| implemented/verified/nz-stream-webs.md |  | not started |  |
| implemented/verified/ovre-heimdalsvatn.md |  | not started |  |
| implemented/verified/patagonia.md |  | not started |  |
| implemented/verified/peru.md |  | not started |  |
| implemented/verified/philippines-beyond-danajon.md |  | not started |  |
| implemented/verified/poland.md |  | not started |  |
| implemented/verified/portugal.md |  | not started |  |
| implemented/verified/romania.md |  | not started |  |
| implemented/verified/russia-european-north.md |  | not started |  |
| implemented/verified/russia-siberian-arctic.md |  | not started |  |
| implemented/verified/scotland.md |  | not started |  |
| implemented/verified/skipwith-pond.md |  | not started |  |
| implemented/verified/south-africa-estuaries.md |  | not started |  |
| implemented/verified/south-africa-fynbos-karoo.md |  | not started |  |
| implemented/verified/south-america.md |  | not started |  |
| implemented/verified/spain.md |  | not started |  |
| implemented/verified/sri-lanka.md |  | not started |  |
| implemented/verified/taiwan.md |  | not started |  |
| implemented/verified/thailand.md |  | not started |  |
| implemented/verified/theme-lakes.md |  | not started |  |
| implemented/verified/theme-paleo.md |  | not started |  |
| implemented/verified/theme-parasite-inclusive.md |  | not started |  |
| implemented/verified/tropical-terrestrial.md |  | not started |  |
| implemented/verified/tundra-boreal.md |  | not started |  |
| implemented/verified/turkey.md |  | not started |  |
| implemented/verified/uruguay.md |  | not started |  |
| implemented/verified/us-appalachia-midwest-forest.md |  | not started |  |
| implemented/verified/us-atlantic-estuaries.md |  | not started |  |
| implemented/verified/us-california-inland.md |  | not started |  |
| implemented/verified/us-gulf-florida.md |  | not started |  |
| implemented/verified/us-mississippi-basin.md |  | not started |  |
| implemented/verified/us-northeast-inland.md |  | not started |  |
| implemented/verified/us-pacific-northwest.md |  | not started |  |
| implemented/verified/us-rockies.md |  | not started |  |
| implemented/verified/us-southeast-inland.md |  | not started |  |
| implemented/verified/us-southwest-deserts.md |  | not started |  |
| implemented/verified/venezuela-orinoco.md |  | not started |  |
| implemented/verified/zimbabwe.md |  | not started |  |
| researched/notbuildable/afghanistan.md |  | not started |  |
| researched/notbuildable/antarctic-land-lakes.md |  | not started |  |
| researched/notbuildable/aus-arid-interior.md |  | not started |  |
| researched/notbuildable/aus-southwest.md |  | not started |  |
| researched/notbuildable/aus-top-end-kimberley.md |  | not started |  |
| researched/notbuildable/bahamas-turks-caicos.md |  | not started |  |
| researched/notbuildable/bahrain.md |  | not started |  |
| researched/notbuildable/balkans-west.md |  | not started |  |
| researched/notbuildable/bangladesh-inland.md |  | not started |  |
| researched/notbuildable/belarus.md |  | not started |  |
| researched/notbuildable/belgium-luxembourg.md |  | not started |  |
| researched/notbuildable/bermuda.md |  | not started |  |
| researched/notbuildable/bhutan.md |  | not started |  |
| researched/notbuildable/bolivia-lowlands.md |  | not started |  |
| researched/notbuildable/brazil-amazon-rainforest.md |  | not started |  |
| researched/notbuildable/brazil-cerrado-caatinga.md |  | not started |  |
| researched/notbuildable/bulgaria-serbia.md |  | not started |  |
| researched/notbuildable/burdekin-dry-tropics-rivers.md |  | not started |  |
| researched/notbuildable/cambodia.md |  | not started |  |
| researched/notbuildable/canada-manitoba-lakes.md |  | not started |  |
| researched/notbuildable/caspian-north-east.md |  | not started |  |
| researched/notbuildable/chad.md |  | not started |  |
| researched/notbuildable/chile-central.md |  | not started |  |
| researched/notbuildable/chile-north.md |  | not started |  |
| researched/notbuildable/china-north-steppe-desert.md |  | not started |  |
| researched/notbuildable/china-northeast.md |  | not started |  |
| researched/notbuildable/china-southwest.md |  | not started |  |
| researched/notbuildable/china-tibetan-plateau.md |  | not started |  |
| researched/notbuildable/czechia-slovakia.md |  | not started |  |
| researched/notbuildable/denmark.md |  | not started |  |
| researched/notbuildable/drc-congo-basin.md |  | not started |  |
| researched/notbuildable/easter-island-desventuradas.md |  | not started |  |
| researched/notbuildable/ecuador.md |  | not started |  |
| researched/notbuildable/egypt-mediterranean.md |  | not started |  |
| researched/notbuildable/egypt-red-sea.md |  | not started |  |
| researched/notbuildable/estonia.md |  | not started |  |
| researched/notbuildable/ethiopia.md |  | not started |  |
| researched/notbuildable/finland.md |  | not started |  |
| researched/notbuildable/ganges-brahmaputra-delta.md |  | not started |  |
| researched/notbuildable/greater-antilles-land.md |  | not started |  |
| researched/notbuildable/greenland-deglaciation-ponds.md |  | not started |  |
| researched/notbuildable/guianas.md |  | not started |  |
| researched/notbuildable/hawaii-terrestrial-freshwater.md |  | not started |  |
| researched/notbuildable/hungary.md |  | not started |  |
| researched/notbuildable/india-central-forests.md |  | not started |  |
| researched/notbuildable/india-east-coast-lagoons.md |  | not started |  |
| researched/notbuildable/india-himalaya-northeast.md |  | not started |  |
| researched/notbuildable/india-thar-gujarat.md |  | not started |  |
| researched/notbuildable/india-western-ghats.md |  | not started |  |
| researched/notbuildable/indonesia-borneo-sumatra.md |  | not started |  |
| researched/notbuildable/indonesia-wallacea.md |  | not started |  |
| researched/notbuildable/iran-inland.md |  | not started |  |
| researched/notbuildable/iraq-mesopotamia.md |  | not started |  |
| researched/notbuildable/japan.md |  | not started |  |
| researched/notbuildable/kalahari-basin.md |  | not started |  |
| researched/notbuildable/kazakhstan.md |  | not started |  |
| researched/notbuildable/korean-peninsula-north.md |  | not started |  |
| researched/notbuildable/kuwait.md |  | not started |  |
| researched/notbuildable/kyrgyzstan-tajikistan.md |  | not started |  |
| researched/notbuildable/lake-baiyangdian.md |  | not started |  |
| researched/notbuildable/lake-tanganyika.md |  | not started |  |
| researched/notbuildable/lake-turkana.md |  | not started |  |
| researched/notbuildable/laos.md |  | not started |  |
| researched/notbuildable/latvia.md |  | not started |  |
| researched/notbuildable/levant.md |  | not started |  |
| researched/notbuildable/loch-leven.md |  | not started |  |
| researched/notbuildable/lovinkhoeve-farming-soil.md |  | not started |  |
| researched/notbuildable/madagascar.md |  | not started |  |
| researched/notbuildable/magela-creek.md |  | not started |  |
| researched/notbuildable/maldives-lakshadweep.md |  | not started |  |
| researched/notbuildable/melanesia-west-polynesia.md |  | not started |  |
| researched/notbuildable/mesoamerica-north.md |  | not started |  |
| researched/notbuildable/mongolia.md |  | not started |  |
| researched/notbuildable/murray-billabongs.md |  | not started |  |
| researched/notbuildable/myanmar.md |  | not started |  |
| researched/notbuildable/nicaragua.md |  | not started |  |
| researched/notbuildable/oman.md |  | not started |  |
| researched/notbuildable/pakistan.md |  | not started |  |
| researched/notbuildable/panama.md |  | not started |  |
| researched/notbuildable/pantanal-chaco-paraguay-bolivia.md |  | not started |  |
| researched/notbuildable/png-solomons.md |  | not started |  |
| researched/notbuildable/polynesia-east.md |  | not started |  |
| researched/notbuildable/pyrenees-andorra.md |  | not started |  |
| researched/notbuildable/qatar.md |  | not started |  |
| researched/notbuildable/rio-guabal-energy-web.md |  | not started |  |
| researched/notbuildable/russia-baikal-southern-siberia.md |  | not started |  |
| researched/notbuildable/russia-far-east.md |  | not started |  |
| researched/notbuildable/russia-volga-steppe.md |  | not started |  |
| researched/notbuildable/rwanda-burundi-kivu.md |  | not started |  |
| researched/notbuildable/sahara-central.md |  | not started |  |
| researched/notbuildable/sahel-west.md |  | not started |  |
| researched/notbuildable/saudi-arabia.md |  | not started |  |
| researched/notbuildable/seamounts-trenches.md |  | not started |  |
| researched/notbuildable/second-pass-chinese.md |  | not started |  |
| researched/notbuildable/second-pass-french.md |  | not started |  |
| researched/notbuildable/second-pass-japanese.md |  | not started |  |
| researched/notbuildable/second-pass-other-languages.md |  | not started |  |
| researched/notbuildable/second-pass-portuguese.md |  | not started |  |
| researched/notbuildable/south-africa-savanna-lowveld.md |  | not started |  |
| researched/notbuildable/south-atlantic-islands.md |  | not started |  |
| researched/notbuildable/south-caucasus-west.md |  | not started |  |
| researched/notbuildable/south-korea.md |  | not started |  |
| researched/notbuildable/southern-africa-highlands.md |  | not started |  |
| researched/notbuildable/sub-antarctic-islands.md |  | not started |  |
| researched/notbuildable/sudan-south-sudan.md |  | not started |  |
| researched/notbuildable/sweden.md |  | not started |  |
| researched/notbuildable/tanzania.md |  | not started |  |
| researched/notbuildable/theme-alpine.md |  | not started |  |
| researched/notbuildable/theme-caves-groundwater.md |  | not started |  |
| researched/notbuildable/theme-islands-invasives.md |  | not started |  |
| researched/notbuildable/theme-kelp-forests.md |  | not started |  |
| researched/notbuildable/theme-mediterranean-shrubland.md |  | not started |  |
| researched/notbuildable/theme-phytotelmata.md |  | not started |  |
| researched/notbuildable/theme-saline-soda-lakes.md |  | not started |  |
| researched/notbuildable/theme-salt-marsh-peatland.md |  | not started |  |
| researched/notbuildable/theme-savanna-megafauna.md |  | not started |  |
| researched/notbuildable/theme-sea-ice.md |  | not started |  |
| researched/notbuildable/theme-temporary-waters.md |  | not started |  |
| researched/notbuildable/theme-urban-agricultural.md |  | not started |  |
| researched/notbuildable/timor-leste.md |  | not started |  |
| researched/notbuildable/titicaca-altiplano.md |  | not started |  |
| researched/notbuildable/trinidad-tobago.md |  | not started |  |
| researched/notbuildable/turkmenistan.md |  | not started |  |
| researched/notbuildable/uae.md |  | not started |  |
| researched/notbuildable/uganda-lakes.md |  | not started |  |
| researched/notbuildable/ukraine-moldova.md |  | not started |  |
| researched/notbuildable/uzbekistan.md |  | not started |  |
| researched/notbuildable/venezuela-coast-abc.md |  | not started |  |
| researched/notbuildable/wio-islands.md |  | not started |  |
| researched/notbuildable/yahuarcaca-lake.md |  | not started |  |
| researched/notbuildable/yemen-socotra.md |  | not started |  |
| researched/notbuildable/zambia.md |  | not started |  |
| researched/second-pass-dutch.md |  | not started |  |
| researched/second-pass-italian.md |  | not started |  |
| researched/second-pass-spanish.md |  | not started |  |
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
| apps/web/index.html |  | not started |  |
| apps/web/mockup/index.html |  | not started |  |
| apps/web/package.json |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/postcss.config.js |  | not started |  |
| apps/web/public/favicon.svg |  | not started |  |
| apps/web/public/robots.txt |  | not started |  |
| apps/web/src/App.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/assets/land-110m.json |  | not started |  |
| apps/web/src/components/AppHeader.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/BiomeGrid.tsx |  | NEEDS FIXES | "functional groups" |
| apps/web/src/components/Breadcrumbs.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/CascadePanel.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/CascadeStateIcon.tsx |  | not started |  |
| apps/web/src/components/ChainOverlay.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/GraphCanvas.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/LegendBar.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/MapLanding.tsx |  | NEEDS FIXES | Overlapping pins; card overflow |
| apps/web/src/components/PixiCanvas.tsx |  | NEEDS FIXES | Unused |
| apps/web/src/components/ProvenanceBadge.tsx |  | NEEDS FIXES | Tooltip cut off |
| apps/web/src/components/SimilarWebsTag.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/components/SpeciesPanel.tsx |  | NEEDS FIXES | Wrong biomass unit |
| apps/web/src/components/WebPanel.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/graph/GraphView.ts |  | NEEDS FIXES | Camera not fitted after deep link |
| apps/web/src/graph/geometry.ts |  | not started |  |
| apps/web/src/index.css |  | not started |  |
| apps/web/src/lib/biomes.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/lib/speciesData.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/lib/synthWeb.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/lib/webData.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/lib/webIndex.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/main.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/pages/AboutPage.tsx |  | NEEDS FIXES | Databases not credited; 10 names differ |
| apps/web/src/pages/BiomePage.tsx |  | NEEDS FIXES | "functional groups" |
| apps/web/src/pages/DebugPerfPage.tsx |  | not started |  |
| apps/web/src/pages/DebugWebsPage.tsx |  | not started |  |
| apps/web/src/pages/ExplorePage.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/pages/SpeciesEntryPage.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/pages/SpeciesIndexPage.tsx |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/pages/WebPage.tsx |  | NEEDS FIXES | Phone layout; removal state kept on Back |
| apps/web/src/theme/tokens.ts |  | PASS | Read; behaviour checked in the browser or by script |
| apps/web/src/vite-env.d.ts |  | not started |  |
| apps/web/tailwind.config.js |  | not started |  |
| apps/web/tsconfig.json |  | not started |  |
| apps/web/vite.config.ts |  | not started |  |
| data/species/index.json |  | PASS | Read; behaviour checked in the browser or by script |
| data/species/synonyms.json |  | NEEDS FIXES | Joins that are not equivalent |
| data/webs/index.json |  | PASS | Read; behaviour checked in the browser or by script |
| eslint.config.js |  | not started |  |
| package.json |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/package.json |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/src/cascade.test.ts |  | not started |  |
| packages/cascade/src/cascade.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/src/focus.test.ts |  | not started |  |
| packages/cascade/src/focus.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/src/graph-model.test.ts |  | not started |  |
| packages/cascade/src/graph-model.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/src/index.test.ts |  | not started |  |
| packages/cascade/src/index.ts |  | not started |  |
| packages/cascade/src/layout.test.ts |  | not started |  |
| packages/cascade/src/layout.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/cascade/tsconfig.json |  | not started |  |
| packages/schema/package.json |  | PASS | Read; behaviour checked in the browser or by script |
| packages/schema/schema/ecosystem-web.schema.json |  | not started |  |
| packages/schema/src/index.ts |  | not started |  |
| packages/schema/src/species-index.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/schema/src/types.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/schema/src/validator.ts |  | PASS | Read; behaviour checked in the browser or by script |
| packages/schema/test/fixtures/invalid-edge-both.web.json |  | not started |  |
| packages/schema/test/fixtures/invalid-edge-neither.web.json |  | not started |  |
| packages/schema/test/fixtures/invalid-extra-property.web.json |  | not started |  |
| packages/schema/test/fixtures/invalid-no-citation.web.json |  | not started |  |
| packages/schema/test/fixtures/invalid-node-count-26.web.json |  | not started |  |
| packages/schema/test/fixtures/invalid-similar-to-bad-id.web.json |  | not started |  |
| packages/schema/test/fixtures/invalid-similar-to-empty.web.json |  | not started |  |
| packages/schema/test/fixtures/invalid-weight-too-large.web.json |  | not started |  |
| packages/schema/test/fixtures/valid-minimal.web.json |  | not started |  |
| packages/schema/test/fixtures/valid-similar-to.web.json |  | not started |  |
| packages/schema/test/roundtrip.test.ts |  | not started |  |
| packages/schema/tsconfig.json |  | not started |  |
| scripts/pipeline/build_index.py |  | PASS | Read; behaviour checked in the browser or by script |
| scripts/pipeline/build_species_index.py |  | PASS | Read; behaviour checked in the browser or by script |
| scripts/pipeline/convert_template.py |  | PASS | Read; behaviour checked in the browser or by script |
| scripts/pipeline/requirements.txt |  | not started |  |
| scripts/pipeline/tests/fixtures/invalid-26-nodes.web.json |  | not started |  |
| scripts/pipeline/tests/fixtures/invalid-dangling-edge.web.json |  | not started |  |
| scripts/pipeline/tests/fixtures/invalid-missing-aggregation.web.json |  | not started |  |
| scripts/pipeline/tests/fixtures/invalid-missing-citation.web.json |  | not started |  |
| scripts/pipeline/tests/fixtures/valid.web.json |  | not started |  |
| scripts/pipeline/tests/fixtures/warnings-only.web.json |  | not started |  |
| scripts/pipeline/tests/test_build_species_index.py |  | not started |  |
| scripts/pipeline/tests/test_validate.py |  | not started |  |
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
| every KNOWN_EXCEPTIONS entry |  | not started |  |
| every validator warning (2037) |  | not started |  |
| cascade engine vs independent implementation |  | NEEDS FIXES | End states match in 5,574 of 5,574 removals; loss figures stale in 1,167 cases. |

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

