# Region Candidates — pre-research backlog

**Status of everything in this file: UNRESEARCHED.** This is a list of places to *look*, compiled from what the
project has already built and swept. Nothing here is a claim that a usable food web exists. A research agent
picks a row, runs the Section 4 methodology in `ECOSYSTEMS.md`, and writes `researched/<slug>.md` (or parks it
in `researched/notbuildable/`). Then the row's status is updated here and a ledger row is added to
`ECOSYSTEMS.md` §11.

Compiled 2026-12-20 from `data/webs/index.json` (88 webs), the §11 sweep ledger, and the sweep files in
`researched/`, `verified/`, `implemented/` and `blocked/`.

---

## How to use this list

1. **Check the "Already swept" table first.** If your target overlaps a swept region, read that sweep file
   before starting. Re-sweeping is only worth it for a sub-region or biome the earlier sweep explicitly skipped.
2. **Respect the region-sizing rule** (`ECOSYSTEMS.md` §4 step 0). Rows below are already sized as
   sub-regions. If a row still looks too large once you start, split it and record the split here.
3. **Prefer under-represented biomes.** Current web counts by biome:

   | Biome | Webs | Saturation |
   |---|---|---|
   | marine | 36 | saturated: only take a marine lead with a strong owner-approved reason |
   | estuary | 24 | saturated: same |
   | terrestrial-forest | 7 | open |
   | wetland | 7 | open |
   | grassland | 5 | **priority** |
   | desert | 4 | **priority** |
   | tundra | 4 | **priority** |
   | freshwater (lakes, rivers, streams) | 3 | **top priority** |

   The owner ruled (2026-12) that more than 2 webs per biome is fine. Saturation is a ranking signal, not a
   hard block.
4. **Priority column:**
   - **P1:** fills an empty country on the map *and* an under-represented biome.
   - **P2:** fills one of the two.
   - **P3:** marine or estuary in a saturated biome, or a country that already has webs. Kept for
     completeness.
5. **"Areas of interest"** names ecosystems worth querying (Web of Life, Ecopath/EcoBase, Dryad/figshare,
   regional journals). They are search seeds, not candidates.
6. Update the **Status** column as you go:
   - `unresearched` → `in progress` → `swept: researched/<slug>.md` or `swept: notbuildable`

---

## Already swept — do not repeat (dedupe list)

| Scope | Sweep file(s) |
|---|---|
| Africa (continental first pass), Kenya, Zimbabwe | `implemented/{researched,verified}/africa*`, `kenya*`, `zimbabwe*` |
| Tanzania, Chad, Ethiopia | `researched/notbuildable/{tanzania,chad,ethiopia}.md` |
| Egypt: Red Sea, Mediterranean coast, Lower Nile | `researched/notbuildable/egypt-*`, `blocked/nile-lower-egypt*` |
| Arabian Gulf & Arabian Sea states: Bahrain, Kuwait, Qatar, Saudi Arabia, Oman | `researched/notbuildable/*` |
| Asia (continental first pass), Thailand, Malaysia, Nepal | `implemented/.../asia*`, `thailand*`, `verified/malaysia*`, `implemented/.../nepal*` |
| China: Yellow Sea & Bohai | `verified/china-yellow-sea-bohai*` |
| Japan, South Korea, Pakistan, Uzbekistan, Russia: Baikal & southern Siberia | `researched/notbuildable/*` |
| Turkey, Azerbaijan | `implemented/.../turkey*`, `azerbaijan*` |
| Europe (continental first pass) | `implemented/.../europe*` |
| France, Germany, Spain, Poland, Romania, Scotland, Norway | `implemented/...` |
| Ireland | `verified/ireland*` |
| Portugal, Netherlands, Iceland | `researched/*.md` |
| Finland, Estonia, Latvia | `researched/notbuildable/*` |
| Lithuania | `blocked/lithuania*` |
| North America coasts & iconic inland, Great Plains, Canada boreal & Shield | `verified/north-america*`, `implemented/.../north-america-great-plains*`, `verified/canada-boreal-shield*` |
| Mexico, Costa Rica, Panama | `implemented/.../mexico*`, `costa-rica*`, `researched/notbuildable/panama.md` |
| South America (continental first pass), Colombia, Argentina, Patagonia | `verified/south-america*`, `implemented/...` |
| Ecuador, central Chile, Brazilian Amazon rainforest | `researched/notbuildable/*` |
| Australia & Oceania (first pass), Greenland | `implemented/.../australia-oceania*`, `greenland*` |
| Thematic: coral reefs, deep sea, desert, tropical terrestrial, tundra-boreal, Arctic marine | `implemented/...` and `verified/...` |

**Pending sub-regions already approved in `ECOSYSTEMS.md` §9** (do these first; they are carried into the
tables below and marked ★):
- North America: Atlantic & Gulf estuaries.
- Mexico & Mesoamerica, which in practice means Central America outside Mexico, Costa Rica and Panama.

---

## Africa

| Slug | Sub-region | Areas of interest | Biome gap filled | Priority | Status |
|---|---|---|---|---|---|
| `south-africa-fynbos-karoo` | Western & Northern Cape, South Africa | Fynbos shrubland, Succulent & Nama Karoo, Cape lowland vleis | desert, grassland, shrubland | P2 | unresearched |
| `south-africa-savanna-kruger` | Kruger / Lowveld, South Africa | Kruger savanna, Hluhluwe-iMfolozi, Sabie & Olifants rivers | grassland, freshwater | P2 | unresearched |
| `south-africa-estuaries-kzn` | KwaZulu-Natal & Eastern Cape coast | St Lucia (iSimangaliso), Kariega, Swartkops, Knysna estuaries | estuary | P3 | unresearched |
| `namibia-botswana-kalahari` | Kalahari Basin | Kalahari dunes & pans, Central Kalahari, Makgadikgadi saltpans | desert | P1 | unresearched |
| `botswana-okavango` | Okavango Delta | Seasonal floodplain, channels, lagoons | wetland, freshwater | P1 | unresearched |
| `zambia-malawi-rift-lakes` | Lake Malawi / Nyasa & Zambian wetlands | Lake Malawi cichlid web, Kafue Flats, Bangweulu, Lake Kariba | freshwater | P1 | unresearched |
| `lake-tanganyika` | Lake Tanganyika basin (Burundi, DRC, Zambia; Tanzanian shore excluded as already swept) | Pelagic sardine web, littoral cichlids | freshwater | P1 | unresearched |
| `lake-victoria-uganda` | Lake Victoria & Kyoga, Uganda | Nile perch introduction web, Lake Kyoga, Lake George / Edward | freshwater | P1 | unresearched |
| `uganda-rwanda-albertine` | Albertine Rift | Bwindi / Volcanoes montane forest, Queen Elizabeth NP savanna | terrestrial-forest, grassland | P1 | unresearched |
| `drc-congo-basin` | Congo Basin, DRC & Republic of Congo | Lowland rainforest, Congo River, Lake Tumba / Mai-Ndombe | terrestrial-forest, freshwater | P1 | unresearched |
| `gabon-cameroon-forest` | Gabon & Cameroon | Lopé, Dja, coastal lagoons (Nkomi, Ogooué delta) | terrestrial-forest | P1 | unresearched |
| `ghana-ivory-coast` | Gulf of Guinea west | Volta Lake, Ébrié Lagoon, Keta Lagoon, Ghanaian shelf | freshwater, estuary | P2 | unresearched |
| `nigeria-benin` | Niger Delta & Bight of Benin | Niger Delta mangroves, Lake Nokoué, Kainji Lake | estuary, freshwater | P2 | unresearched |
| `sahel-niger-inner-delta` | Mali / Niger Sahel | Inner Niger Delta, W National Park, Sahelian ponds | wetland, grassland | P1 | unresearched |
| `guinea-bissau-sierra-leone` | Upper Guinea coast | Bijagós Archipelago, Sierra Leone River estuary | estuary | P3 | unresearched |
| `morocco-algeria-tunisia` | Maghreb | Atlas montane, Saharan oases, Merja Zerga, Lake Ichkeul, Bizerte Lagoon | desert, wetland | P2 | unresearched |
| `sahara-central` | Central Sahara (Algeria, Libya, Niger) | Tassili / Ahaggar gueltas, Aïr Mountains, Ténéré | desert, freshwater | P1 | unresearched |
| `sudan-south-sudan` | Upper Nile | Sudd wetland, Dinder NP, Lake Nubia / Nasser | wetland | P1 | unresearched |
| `horn-of-africa` | Somalia, Djibouti, Eritrea | Somali coastal upwelling, Lake Assal, Dahlak Archipelago | desert, marine | P2 | unresearched |
| `mozambique` | Mozambique coast & interior | Gorongosa, Maputo Bay, Zambezi delta, Lake Cahora Bassa | grassland, estuary | P1 | unresearched |
| `madagascar` | Madagascar | Spiny forest, eastern rainforest (Ranomafana), Lake Alaotra, Toliara reefs | terrestrial-forest, desert | P1 | unresearched |
| `wio-islands` | Western Indian Ocean islands | Mauritius, Seychelles (Aldabra), Réunion, Comoros reefs & lagoons | marine | P3 | unresearched |
| `angola` | Angola | Benguela-north coast, Okavango headwaters, Quiçama | grassland, marine | P2 | unresearched |
| `ethiopian-highlands-lakes` | *(Ethiopia swept: check `ethiopia.md` before reopening)* Rift Valley lakes | Lake Tana, Ziway, Awasa, Chamo | freshwater | P3 | unresearched |

## Middle East & Central Asia

| Slug | Sub-region | Areas of interest | Biome gap filled | Priority | Status |
|---|---|---|---|---|---|
| `iran-caspian-interior` | Iran beyond the Oman Sea | Caspian coast (Anzali Lagoon), Lake Urmia, Persian Gulf (Iranian side), Zagros oak forest | wetland, freshwater | P2 | unresearched |
| `caspian-sea` | Caspian Sea (Kazakhstan, Turkmenistan, Russia) | Northern Caspian, Volga delta, Kara-Bogaz-Gol | marine (inland), estuary | P2 | unresearched |
| `aral-sea-kazakhstan` | Kazakhstan | Aral Sea (North), Lake Balkhash, Kazakh steppe, Charyn | freshwater, grassland, desert | P1 | unresearched |
| `kyrgyzstan-tajikistan` | Tien Shan & Pamir | Issyk-Kul, alpine meadows, Pamir high desert | freshwater, tundra (alpine) | P1 | unresearched |
| `turkmenistan-karakum` | Karakum Desert | Desert, Amu Darya riparian tugai forests | desert | P1 | unresearched |
| `afghanistan` | Afghanistan | Band-e-Amir lakes, Wakhan corridor | freshwater, tundra (alpine) | P1 | unresearched |
| `levant` | Israel, Jordan, Lebanon, Syria, Palestine | Sea of Galilee (Lake Kinneret), Dead Sea springs, Hula wetland, Gulf of Aqaba / Eilat reefs, Negev | freshwater, desert | P1 | unresearched |
| `iraq-mesopotamian-marshes` | Iraq | Mesopotamian marshes, Shatt al-Arab, Tigris–Euphrates | wetland | P1 | unresearched |
| `yemen-socotra` | Yemen | Socotra archipelago, Red Sea / Gulf of Aden coast | desert, marine | P2 | unresearched |
| `uae` | United Arab Emirates | Gulf coast mangroves (Abu Dhabi), Hajar Mountains wadis | desert, estuary | P2 | unresearched |
| `georgia-armenia` | South Caucasus (outside Azerbaijan) | Lake Sevan, Colchic forests, Black Sea coast, Javakheti plateau lakes | freshwater, terrestrial-forest | P1 | unresearched |

## South Asia

| Slug | Sub-region | Areas of interest | Biome gap filled | Priority | Status |
|---|---|---|---|---|---|
| `india-western-ghats` | Western Ghats | Shola forests, Silent Valley, Periyar, Kerala backwaters (Vembanad) | terrestrial-forest, wetland | P1 | unresearched |
| `india-sundarbans-bengal` | Ganges–Brahmaputra delta (India & Bangladesh) | Sundarbans mangroves, Hooghly estuary, Bay of Bengal shelf | estuary, wetland | P2 | unresearched |
| `india-thar-gujarat` | Thar Desert & Gujarat | Thar desert, Rann of Kutch, Gulf of Kachchh, Gir forest | desert, grassland | P1 | unresearched |
| `india-chilika-east-coast` | East coast lagoons | Chilika Lake, Pulicat Lake, Kolleru Lake, Godavari delta | estuary, freshwater | P2 | unresearched |
| `india-himalaya-northeast` | Indian Himalaya & Northeast | Ladakh / Changthang cold desert, Loktak Lake, Kaziranga floodplain grassland | tundra (alpine), wetland, grassland | P1 | unresearched |
| `india-central-tiger` | Central Indian forests | Kanha, Pench, Bandhavgarh tiger–prey webs | terrestrial-forest | P1 | unresearched |
| `india-arabian-sea` | Indian west coast shelf | Kerala and Karnataka shelf Ecopath models | marine | P3 | unresearched |
| `sri-lanka` | Sri Lanka | Dry-zone tanks / reservoirs, Negombo lagoon, Sinharaja rainforest | freshwater, terrestrial-forest | P1 | unresearched |
| `bangladesh-haor` | Bangladesh inland | Haor basin wetlands, Kaptai Lake, Padma floodplain | wetland, freshwater | P1 | unresearched |
| `maldives-lakshadweep` | Atoll systems | Maldivian atolls, Lakshadweep lagoons | marine (reef) | P3 | unresearched |
| `bhutan` | Bhutan | Alpine meadows, Phobjikha valley, broadleaf forests | tundra (alpine), terrestrial-forest | P1 | unresearched |

## East & Southeast Asia

| Slug | Sub-region | Areas of interest | Biome gap filled | Priority | Status |
|---|---|---|---|---|---|
| `china-yangtze-lakes` | Middle–lower Yangtze | Lake Taihu, Poyang Lake, Dongting Lake, Yangtze estuary, Three Gorges Reservoir | freshwater, wetland | P2 | unresearched |
| `china-south-china-sea` | South China Sea (Chinese shelf) | Beibu (Tonkin) Gulf, Daya Bay, Sanya reefs, Hainan | marine | P3 | unresearched |
| `china-east-china-sea` | East China Sea & Zhoushan | Zhoushan fishing ground, Hangzhou Bay | marine | P3 | unresearched |
| `china-tibetan-plateau` | Qinghai–Tibet Plateau | Qinghai Lake, alpine meadows, Sanjiangyuan, Nam Co | tundra (alpine), freshwater, grassland | P1 | unresearched |
| `china-inner-mongolia-steppe` | Inner Mongolia | Xilingol steppe, Hulun Lake, Horqin sandy land | grassland | P2 | unresearched |
| `china-southwest-forest` | Yunnan & Sichuan | Xishuangbanna rainforest, Wolong giant panda forests, Erhai / Dianchi lakes | terrestrial-forest, freshwater | P2 | unresearched |
| `mongolia` | Mongolia | Gobi Desert, Mongolian steppe, Lake Khövsgöl, Uvs Nuur | desert, grassland, freshwater | P1 | unresearched |
| `taiwan` | Taiwan | Kuroshio coast, Tamsui estuary, Kenting reefs, Feitsui reservoir | marine, freshwater | P2 | unresearched |
| `north-korea-japan-sea` | Sea of Japan / East Sea (Russian & Korean coasts) | Peter the Great Bay, Tumen estuary | marine | P3 | unresearched |
| `vietnam` | Vietnam | Mekong delta, Tam Giang–Cau Hai lagoon, Ha Long Bay, Cat Tien forest | estuary, freshwater | P1 | unresearched |
| `cambodia-tonle-sap` | Cambodia | Tonlé Sap lake & floodplain, Mekong fisheries | freshwater, wetland | P1 | unresearched |
| `laos-mekong` | Laos | Middle Mekong, Nam Ngum reservoir, Siphandone | freshwater | P1 | unresearched |
| `myanmar` | Myanmar | Inle Lake, Ayeyarwady delta, Mergui Archipelago | freshwater, estuary | P1 | unresearched |
| `indonesia-sumatra-borneo` | Sumatra & Kalimantan | Peat-swamp forests, Danau Sentarum, Way Kambas | terrestrial-forest, wetland | P2 | unresearched |
| `indonesia-sulawesi-wallacea` | Wallacea | Lake Matano / Towuti (Malili lakes), Spermonde Archipelago, Banda Sea | freshwater, marine | P2 | unresearched |
| `indonesia-papua-raja-ampat` | Bird's Head & Papua | Raja Ampat reefs, Cenderawasih Bay, Lorentz NP | marine (reef), terrestrial-forest | P2 | unresearched |
| `philippines-lakes-luzon` | Philippines beyond Danajon | Laguna de Bay, Taal Lake, Lake Lanao, Manila Bay, Tubbataha reefs | freshwater | P2 | unresearched |
| `brunei-sabah-sarawak` | Northern Borneo (Malaysian states may overlap `malaysia.md`: check it) | Kinabatangan floodplain, Danum Valley, Brunei Bay | terrestrial-forest, wetland | P3 | unresearched |
| `singapore` | Singapore | Johor Strait, reservoirs, Bukit Timah | marine, freshwater | P3 | unresearched |
| `timor-leste` | Timor-Leste | Atauro reefs, Lake Ira Lalaro | marine, freshwater | P2 | unresearched |

## Russia & Northern Eurasia (outside Baikal / southern Siberia)

| Slug | Sub-region | Areas of interest | Biome gap filled | Priority | Status |
|---|---|---|---|---|---|
| `russia-european-north` | Kola, Karelia, White Sea | White Sea, Lake Ladoga & Onega, Kola tundra | freshwater, tundra, marine | P2 | unresearched |
| `russia-siberian-arctic` | Taymyr, Yamal, Lena delta | Lena delta, Taymyr tundra lemming web, Kara & Laptev seas | tundra | P2 | unresearched |
| `russia-far-east` | Kamchatka, Sakhalin, Okhotsk | Kamchatka salmon rivers, Kuril Lake, Sea of Okhotsk, Amur River | freshwater, marine | P2 | unresearched |
| `russia-volga-steppe` | Volga basin & Pontic–Caspian steppe | Rybinsk reservoir, Volga delta, Orenburg steppe | freshwater, grassland | P2 | unresearched |
| `ukraine-moldova-black-sea` | Northern Black Sea | Danube delta (Ukrainian side), Sea of Azov, Dnipro reservoirs, Askania-Nova steppe | grassland, estuary | P2 | unresearched |
| `belarus` | Belarus | Polesia mires (Pripyat), Naroch lakes | wetland, freshwater | P1 | unresearched |

## Europe (countries not yet individually swept)

| Slug | Sub-region | Areas of interest | Biome gap filled | Priority | Status |
|---|---|---|---|---|---|
| `uk-england-wales` | England & Wales | Lake Windermere, River Thames, Wytham Woods, Broads, Severn estuary, Skipwith Pond (§8 lead) | freshwater, terrestrial-forest | P2 | unresearched |
| `sweden` | Sweden | Lake Erken, Abisko subarctic, Bothnian Bay, Gotland alvar | freshwater, tundra | P2 | unresearched |
| `denmark` | Denmark | Limfjord, Lake Esrum, Wadden Sea (Danish), Mols Bjerge | estuary, freshwater | P2 | unresearched |
| `belgium-luxembourg` | Belgium & Luxembourg | Scheldt estuary, Ardennes streams | estuary, freshwater | P3 | unresearched |
| `switzerland-austria` | Alpine Europe | Lake Geneva, Lake Constance, Swiss National Park, Neusiedler See | freshwater, tundra (alpine) | P1 | unresearched |
| `italy` | Italy | Venice Lagoon, Lake Maggiore, Po delta, Apennine beech forests, Adriatic & Tyrrhenian seas | estuary, freshwater | P2 | unresearched |
| `greece-cyprus` | Greece & Cyprus | Prespa lakes, Amvrakikos Gulf, Aegean, Evros delta | freshwater, wetland | P2 | unresearched |
| `balkans-west` | Croatia, Slovenia, Bosnia, Montenegro, Albania, North Macedonia | Lake Ohrid, Lake Skadar, Plitvice, Neretva delta, karst caves | freshwater | P1 | unresearched |
| `bulgaria-serbia` | Bulgaria & Serbia | Danube floodplains, Rila mountains, Bulgarian Black Sea coast | freshwater, wetland | P1 | unresearched |
| `czechia-slovakia` | Czechia & Slovakia | Šumava, Bohemian fishponds (Třeboň), Tatra lakes | freshwater, terrestrial-forest | P1 | unresearched |
| `hungary` | Hungary | Lake Balaton, Hortobágy puszta, Kiskunság | freshwater, grassland | P1 | unresearched |
| `mediterranean-islands` | Corsica, Sardinia, Sicily, Malta, Balearics | Island lagoons, Posidonia meadows, maquis | marine, shrubland | P3 | unresearched |
| `faroe-svalbard` | Faroe Islands & Svalbard | Svalbard tundra (reindeer–fox–goose), Kongsfjorden, Faroe shelf | tundra, marine | P2 | unresearched |
| `azores-macaronesia` | Azores, Madeira, Canary Islands, Cape Verde | Volcanic crater lakes, Canary laurel forest, seamount ecosystems | freshwater, terrestrial-forest | P2 | unresearched |

## North America

| Slug | Sub-region | Areas of interest | Biome gap filled | Priority | Status |
|---|---|---|---|---|---|
| ★ `na-atlantic-gulf-estuaries` | US Atlantic & Gulf estuaries (approved §9) | Narragansett Bay, Delaware Bay, Pamlico Sound, Tampa Bay, Mobile Bay, Galveston Bay, Apalachicola | estuary | P3 (pre-approved) | unresearched |
| `na-great-lakes` | Laurentian Great Lakes | Lake Erie, Lake Ontario, Lake Superior, Lake Michigan Ecopath models, Bay of Quinte | freshwater | P2 | unresearched |
| `na-northeast-lakes-streams` | New York & New England inland waters | Bridge Brook Lake (§8 Tier 1 lead), Adirondack lakes, Hubbard Brook streams | freshwater | P2 | unresearched |
| `na-southeast-rivers` | Southeastern US | Okefenokee, Mississippi delta wetlands, Florida springs (Silver Springs), Ichetucknee | freshwater, wetland | P2 | unresearched |
| `na-mississippi-basin` | Mississippi & Ohio rivers | Upper Mississippi pools, Ohio River, Missouri River | freshwater | P2 | unresearched |
| `na-pacific-northwest` | Washington, Oregon, British Columbia | Columbia River, Puget Sound, Strait of Georgia, Olympic rainforest, Lake Washington | freshwater, terrestrial-forest | P2 | unresearched |
| `na-yellowstone-rockies` | Greater Yellowstone & Rockies | Yellowstone wolf–elk–aspen (§8 Tier 1 lead), Yellowstone Lake (lake trout), Glacier NP | grassland, terrestrial-forest, freshwater | P2 | unresearched |
| `na-southwest-deserts` | Sonoran, Mojave, Chihuahuan & Great Basin (US side) | Coachella Valley (lead noted in `tropical-terrestrial.md`), Death Valley pupfish springs, Great Salt Lake, Mono Lake | desert, wetland | P1 within biome | unresearched |
| `na-california-interior` | California inland | Sacramento–San Joaquin delta, Clear Lake, Eel River, Sierra Nevada lakes | freshwater, estuary | P2 | unresearched |
| `na-appalachia-forest` | Appalachian forests | Coweeta, Great Smoky Mountains salamander webs | terrestrial-forest | P2 | unresearched |
| `na-alaska-interior` | Interior & North Slope Alaska | Toolik Lake, Yukon–Kuskokwim delta, Bristol Bay salmon watersheds | tundra, freshwater | P2 | unresearched |
| `ca-prairies-pothole` | Canadian Prairies & Prairie Pothole Region | Prairie potholes (Saskatchewan / N. Dakota), Lake Winnipeg | wetland, freshwater | P2 | unresearched |
| `ca-atlantic` | Atlantic Canada | Bay of Fundy, Gulf of St. Lawrence, Newfoundland shelf, Sable Island | marine, estuary | P3 | unresearched |
| `ca-arctic-archipelago` | Canadian Arctic Archipelago (beyond Bylot & Baffin) | Lake Hazen, Ellesmere, Banks Island, Mackenzie delta | tundra, freshwater | P2 | unresearched |

## Central America & Caribbean

| Slug | Sub-region | Areas of interest | Biome gap filled | Priority | Status |
|---|---|---|---|---|---|
| ★ `mesoamerica-north` | Guatemala, Belize, Honduras, El Salvador (approved §9) | Lake Atitlán, Lake Petén Itzá, Belize Barrier Reef, Gulf of Fonseca, Maya forest (Petén) | freshwater, terrestrial-forest | P1 | unresearched |
| ★ `nicaragua` | Nicaragua (approved §9) | Lake Nicaragua & Lake Managua, Bosawás, Miskito Cays | freshwater | P1 | unresearched |
| `greater-antilles` | Cuba, Hispaniola, Jamaica, Puerto Rico | Cuban shelf & Zapata swamp, Lake Enriquillo, Luquillo forest (El Verde web), Jamaica reefs | terrestrial-forest, marine | P2 | unresearched |
| `lesser-antilles` | Lesser Antilles & St. Martin | St. Martin Island (§8 Tier 2 lead), Guadeloupe mangroves, Barbados reefs | marine | P3 | unresearched |
| `bahamas-turks-caicos` | Bahamas & Turks and Caicos | Andros blue holes, Bahamas banks seagrass | marine | P3 | unresearched |
| `abc-islands-venezuela-coast` | Venezuelan coast & ABC islands | Cariaco upwelling, Lake Maracaibo, Los Roques | marine, estuary | P2 | unresearched |

## South America

| Slug | Sub-region | Areas of interest | Biome gap filled | Priority | Status |
|---|---|---|---|---|---|
| `brazil-pantanal` | Pantanal (Brazil, Bolivia, Paraguay) | Pantanal floodplain, Paraguay River | wetland, freshwater | P2 | unresearched |
| `brazil-cerrado-caatinga` | Cerrado & Caatinga | Cerrado savanna, Caatinga dry forest, Emas NP | grassland, desert | P2 | unresearched |
| `brazil-atlantic-forest` | Mata Atlântica & southern coast | Atlantic forest, Patos Lagoon, Cananéia estuary, Guanabara Bay | terrestrial-forest, estuary | P2 | unresearched |
| `brazil-amazon-rivers` | Amazon aquatic (forest already swept; Tapajós built) | Central Amazon várzea lakes (Lago Catalão), Rio Negro, Madeira, Amazon plume | freshwater | P2 | unresearched |
| `brazil-northeast-coast` | Northeast Brazil | Abrolhos reefs, Fernando de Noronha, Mundaú lagoon | marine, estuary | P3 | unresearched |
| `venezuela-orinoco` | Orinoco basin | Llanos, Orinoco delta, Lake Valencia | grassland, freshwater | P1 | unresearched |
| `guianas` | Guyana, Suriname, French Guiana | Guiana Shield rainforest (Nouragues), Essequibo, coastal mudbanks | terrestrial-forest | P1 | unresearched |
| `peru` | Peru | Humboldt upwelling (Peruvian anchoveta Ecopath), Lake Titicaca (with Bolivia), Manu, Pacaya-Samiria | marine, freshwater | P2 | unresearched |
| `bolivia-altiplano` | Bolivian Altiplano & lowlands | Lake Titicaca, Lake Poopó, salares, Beni savannas | freshwater, desert | P1 | unresearched |
| `chile-north-atacama` | Northern Chile | Atacama Desert, Mejillones / Humboldt coast, altiplano lagoons | desert | P1 | unresearched |
| `chile-south-fjords` | Southern Chile (central swept; check `patagonia.md`) | Chiloé, Aysén fjords, Valdivian rainforest, Lake Llanquihue | terrestrial-forest, freshwater | P2 | unresearched |
| `uruguay-paraguay` | Uruguay & Paraguay interior | Uruguayan coastal lagoons (Rocha), Chaco seco, Itaipú reservoir | wetland, grassland | P2 | unresearched |
| `galapagos` | Galápagos (Ecuador swept: check whether islands were in scope) | Galápagos marine reserve, island terrestrial webs | marine, desert | P3 | unresearched |
| `falklands-south-georgia` | Falklands / Malvinas & South Georgia | Falkland shelf, South Georgia krill–predator web | marine | P3 | unresearched |

## Oceania & Pacific

| Slug | Sub-region | Areas of interest | Biome gap filled | Priority | Status |
|---|---|---|---|---|---|
| `aus-great-barrier-reef` | Queensland | Great Barrier Reef (Ecopath / Ecosim), Moreton Bay, Wet Tropics rainforest | marine (reef), terrestrial-forest | P3 / P2 | unresearched |
| `aus-murray-darling` | Murray–Darling Basin | Coorong, River Murray, Macquarie Marshes | freshwater, wetland | P1 within biome | unresearched |
| `aus-top-end` | Northern Territory & Kimberley | Kakadu floodplains, Daly River, Kimberley coast | wetland, freshwater | P2 | unresearched |
| `aus-southwest` | Southwest Western Australia | Peel-Harvey estuary, kwongan heath, Shark Bay | shrubland, estuary | P2 | unresearched |
| `aus-arid-interior` | Arid Australia (beyond Boolcoomatta & Lake Eyre springs) | Simpson Desert, Uluru-Kata Tjuta, Pilbara rangelands | desert | P2 | unresearched |
| `aus-tasmania-alps` | Tasmania & Australian Alps | Tasmanian lakes & streams, alpine bogs, Derwent estuary | freshwater, tundra (alpine) | P2 | unresearched |
| `nz-streams-lakes` | New Zealand freshwater | NZ stream webs (§8 Tier 2 lead), Lake Taupō, Rotorua lakes, braided rivers | freshwater | P2 | unresearched |
| `nz-terrestrial` | New Zealand land | Beech forest mast web, tussock grassland, sub-Antarctic islands | terrestrial-forest, grassland | P2 | unresearched |
| `png-solomons` | Papua New Guinea & Solomon Islands | Sepik / Fly rivers, Kimbe Bay, highland forests | freshwater, terrestrial-forest | P1 | unresearched |
| `fiji-vanuatu-tonga-samoa` | Melanesia & West Polynesia | Fiji reefs & mangroves, Vanuatu, Tonga, Samoa lagoons | marine | P3 | unresearched |
| `micronesia` | Palau, FSM, Marshall Islands, Kiribati, Guam | Palau jellyfish lake, Palmyra Atoll (well-studied parasite-inclusive web), Kiribati atolls | marine | P3 | unresearched |
| `french-polynesia` | French Polynesia | Takapoto atoll lagoon (§8 Tier 2 lead), Moorea LTER, Rangiroa | marine (reef) | P3 | unresearched |

## Polar & open ocean

| Slug | Sub-region | Areas of interest | Biome gap filled | Priority | Status |
|---|---|---|---|---|---|
| `antarctic-peninsula-ross` | Antarctic shelf seas beyond the Weddell Sea | Ross Sea Ecopath, Western Antarctic Peninsula (Palmer LTER), Prydz Bay | marine | P3 | unresearched |
| `antarctic-terrestrial-lakes` | Antarctic land | McMurdo Dry Valleys lakes & soils, Signy Island lakes | freshwater, tundra | P1 within biome | unresearched |
| `sub-antarctic-islands` | Sub-Antarctic islands | Marion Island, Macquarie Island, Crozet | tundra | P2 | unresearched |
| `high-seas-pelagic` | Open-ocean basins | North Pacific Subtropical Gyre, Eastern Tropical Pacific tuna web, Sargasso Sea | marine | P3 | unresearched |
| `seamounts-ridges` | Seamounts & ridges (deep sea swept: check `deep-sea.md`) | Mid-Atlantic Ridge (Azores vents), Juan de Fuca (blocked row), Condor seamount | marine (deep) | P3 | unresearched |

## Thematic cross-cuts (biome-led sweeps rather than country-led)

Use these when a biome gap matters more than geography. Each one draws candidates from many rows above.

| Slug | Theme | Why |
|---|---|---|
| `theme-freshwater-lakes` | Classic lake webs worldwide | Freshwater has only 3 webs. Strong Web of Life / Netzschleuder coverage (Bridge Brook, Skipwith, Tuesday-type lakes) |
| `theme-streams-rivers` | Stream & river webs | No stream web yet. NZ streams, Hubbard Brook, Broadstone Stream (UK), Coweeta |
| `theme-caves-groundwater` | Caves, karst & groundwater | Novel story: no light, detritus-based. Movile Cave (Romania; check `romania.md`), Postojna, Edwards Aquifer |
| `theme-montane-alpine` | Alpine & montane meadows | Tundra has 4 webs, all glacier / Arctic. Alpine grassland is a gap |
| `theme-mediterranean-shrubland` | Fynbos, chaparral, maquis, kwongan, matorral | No shrubland web. Fire-driven stories |
| `theme-mangroves` | Mangrove forests | Several estuary webs include mangroves, but none is mangrove-led |
| `theme-urban-agricultural` | Urban & farm webs | Cattle-grazing Wyoming (§8 Tier 2), rice paddies, city parks. Human-in-the-web stories |
| `theme-islands-invasives` | Islands with invasion stories | Guam brown tree snake, Macquarie rabbits, Hawaiian islands. Strong cascade hero moments |
| `theme-parasite-inclusive` | Webs with parasites resolved | Kelp forest built. Carpinteria Salt Marsh, Palmyra, Otago, Ythan parasites |

---

## Change log

| Date | Change |
|---|---|
| 2026-12-20 | Initial list compiled from repo state. All rows `unresearched`. |
