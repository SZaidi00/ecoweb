# Region Candidates — pre-research backlog

**Status of every row in Part C: UNRESEARCHED.** This is a list of places to *look*, compiled from what the
project has already built and swept. Nothing here claims that a usable food web exists.

A research agent picks a row, runs the Section 4 methodology in `ECOSYSTEMS.md`, and writes
`researched/<slug>.md` (or parks it in `researched/notbuildable/`). Then the agent updates the row's Status
here and adds a ledger row to `ECOSYSTEMS.md` §11.

Compiled 2026-12-20 from:
- `data/webs/index.json` (90 webs after merging `main` on 2026-12-20);
- all 537 rows of the `ECOSYSTEMS.md` §11 sweep ledger;
- the scope notes of every sweep file in `researched/`, `verified/`, `implemented/` and `blocked/`.

Reviewed in a second pass the same day (see the change log at the end).

---

## How to use this list

**Order of work.** Parts A and B are cheaper than any new sweep, because the candidates are already found:
1. **Part A:** finish candidates that are already researched or verified but not built.
2. **Part B:** revisit candidates that were parked only by the old biome-saturation gate.
3. **Part C:** sweep new sub-regions.

**Before sweeping a Part C row:**
- Read its **Overlap** note and the sweep files it names. A row with an overlap note is a *narrower*
  re-sweep, not a fresh start.
- **The continental first passes were shallow.** The Africa, Asia, Europe, North America, South America
  and Australia & Oceania sweeps ran when only 9–10 webs existed. They mostly searched databases plus a few
  named queries. Country-level sweeps since then (Spain, France, Mexico, Japan, Ethiopia, …) have
  repeatedly turned up material the continental pass missed. So "the continental pass found nothing for X"
  is a weak negative, and those areas stay listed.
- **Respect the region-sizing rule** (`ECOSYSTEMS.md` §4 step 0). If a row still looks too large, split it
  and record the split here.

**Biome balance** (current web counts):

| Biome | Webs | Weight |
|---|---|---|
| marine | 34 | low: needs a strong reason |
| estuary | 24 | low: needs a strong reason |
| terrestrial-forest | 7 | normal |
| wetland | 8 | normal |
| grassland | 5 | **high** |
| desert | 4 | **high** |
| tundra | 4 | **high** |
| freshwater (lakes, rivers, streams) | 4 | **highest** |

**Priority key (Part C):**
- **P1:** a country or territory with no webs and no prior country-level sweep, *and* an under-represented
  biome.
- **P2:** one of the two.
- **P3:** mainly marine or estuary, or narrows an earlier sweep.

**Status values:** `unresearched` → `in progress` → `swept: researched/<slug>.md` | `swept: notbuildable`.

---

## Part A — Already in the pipeline: finish these, do not re-sweep

### A1. Researched (Tier 1 / 2), not built, not blocked (25)

Each has a ledger row. A `verified` stage means the next step is implementation; `—` means it still needs
Stage 2 verification.

| Candidate | Region | Tier | Stage reached |
|---|---|---|---|
| `sumatra-rainforest-energy-web` | Indonesia — Sumatra lowland rainforest (Jambi) | 1 | implemented 2026-12-28 |
| `bci-seed-predators` | Panama — Barro Colorado Island | 2 | verified |
| `team-tropical-mammal-webs` | Pan-tropical — 15 forests | 2 | implemented 2026-12-28 |
| `el-yunque-understory-web` | Puerto Rico — experimental understory | 2 | verified |
| `zackenberg-arctic-web` | Greenland — NE High Arctic tundra | 1 | implemented 2026-12-27 |
| `varanger-peninsula-coat` | Norway — sub-Arctic tundra | 2 | verified |
| `barrow-ibp-tundra` | USA (Alaska) — coastal tundra | 2 | verified |
| `svalbard-metaweb` | Norway — Svalbard | 2 | implemented 2026-12-28 |
| `narragansett-bay` | USA — Rhode Island estuary | 2 | implemented 2026-12-28 |
| `sanak-intertidal` | USA — Aleutian intertidal (humans in the web) | 2 | implemented 2026-12-27 |
| `yellowstone-composite` | USA — Wyoming montane (composite) | 2 | verified |
| `yellow-river-estuary` | China — Yellow River estuary | 1 | verified |
| `nepenthes-ampullaria-web` | Malaysia — pitcher-plant phytotelm | 1 | verified |
| `gearagh-forest-floor` | Ireland — alluvial woodland floor | 2 | implemented 2026-12-27 |
| `white-river-peatland-soils` | Canada — Ontario peatland soil | 1 | verified |
| `boreal-tetrapod-metaweb` | Canada — boreal tetrapod metaweb | 2 | verified |
| `vatnajokull-nunataks` | Iceland — glacier nunataks | 2 | — |
| `schiermonnikoog-soil-succession` | Netherlands — coastal dune soil | 1 | verified (build at most one Neutel web) |
| `hulshorsterzand-soil-succession` | Netherlands — dune / heathland soil | 1 | verified (alternative to Schiermonnikoog — near-duplicate topology) |
| `ex-arable-heathland-succession` | Netherlands — restored heathland soil | 1 | implemented 2026-12-28 |
| `mondego-benthic` | Portugal — Mondego estuary | 1 | — |
| `ria-de-aveiro` | Portugal — Ria de Aveiro lagoon | 1 | — |
| `tagus-estuary` | Portugal — Tagus estuary | 1 | — |
| `ria-formosa-lagoon` | Portugal — Ria Formosa lagoon | 2 | — |
| `portuguese-intermittent-estuaries` | Portugal — intermittent estuaries | 2 | — |

Ledger ids do not always match built web ids. Sixteen Tier 1/2 candidates are already built under another id
and are left out of this table. For example, `persian-gulf` became `northern-oman-sea`, `te-tapuwae-reef`
became `taputeranga-reef`, `pantanal-oxbow-lakes` became `baia-da-onca`, and `german-forest-soil-webs` became `hainich-beech-soil`. The ledger's
Implemented column names the built file.

### A2. Blocked candidates (30)

Each has a `(blocked)` ledger row and a revisit condition in its sweep file. Unblocking one is usually a
single access step: an author deposit, a request to a data owner, or an owner decision. Do not re-sweep these
regions for the same webs.

`la-parguera`, `banco-chinchorro`, `global-reef-fish-webs`, `opitz-caribbean-reef`, `moorea-metabarcoding`,
`roopnarine-greater-antilles`, `coachella-valley`, `east-pacific-rise-vent` (re-scoped to Juan de Fuca),
`el-verde-rainforest`, `bear-island-bjornoya`, `kluane-boreal-forest`, `silwood-grassland`,
`southern-plateau-nz`, `okavango-delta`, `karnataka-arabian-sea`, `east-china-sea`, `beaufort-sea`,
`northeast-greenland-epibenthic`, `eden-estuary`, `lake-burullus`, `rias-baixas`, `terminos-lagoon`,
`tampamachoco-lagoon`, `malpelo-terrestrial`, `messel-shale-food-webs`, `anatolian-tetrapod-metaweb`,
`movile-cave-chemosynthetic`, `lithuanian-tetrapod-metaweb`, `wekerom-scots-pine-soil`,
`sao-tome-shelf-ecopath`.

---

## Part B — Revisit: parked only by the biome-saturation gate (84)

The hard gate in `ECOSYSTEMS.md` §5 was "aim for ≤3 webs per biome **until all biomes have ≥2**." Every
biome now has at least 3 webs, so the condition that justified the gate no longer holds. The owner also ruled
on 2026-12-20 that more than 2 webs per biome is acceptable.

The 84 candidates below were filed `appendix` with **saturation as their only recorded reason**. Each one
needs a fresh Section 5 score. It does **not** need a new sweep. Candidates whose ledger row cites saturation
*plus* another reason (inaccessible matrix, low richness, no edge list, …) are excluded; they stay parked
for that other reason.

### B1. Freshwater (highest priority: 4 webs)

| Candidate | Region |
|---|---|
| `bridge-brook-lake` | USA — Adirondack lake (classic; §8 Tier 1 lead) |
| `skipwith-pond` | England — classic pond |
| `broadstone-stream` | England — acid stream |
| `loch-leven` | Scotland — lake |
| `nz-stream-webs` | New Zealand — South Island streams |
| `burdekin-dry-tropics-rivers` | Australia — Queensland dry-tropics rivers |
| `magela-creek` | Australia — NT wet-dry tropics |
| `murray-billabongs` | Australia — SE billabongs |
| `lake-victoria` | East Africa — Nile perch |
| `lake-malawi` | East Africa — cichlid radiation |
| `lake-tanganyika` | East Africa — pilot model |
| `lake-turkana` | Kenya — desert lake |
| `lake-baiyangdian` | China — shallow lake, 5 periods |
| `greenland-deglaciation-ponds` | Greenland — glacier-retreat ponds |
| `hengill-stream-webs` | Iceland — geothermal streams |
| `atlantic-rainforest-streams` | Brazil — Atlantic Forest streams |
| `gredos-alpine-lakes` | Spain — high-mountain lakes |
| `great-slave-lake` | Canada — NWT |
| `ovre-heimdalsvatn` | Norway — subalpine lake |
| `gatun-lake-pre-invasion` | Panama — Gatun Lake |
| `rio-guabal-energy-web` | Panama — montane stream |
| `yahuarcaca-lake` | Colombia — Amazon várzea lake |
| `lake-constance-pelagic` | Germany — Lake Constance |
| `lake-chad-ecopath` | Chad — historical Lake Chad |
| `lake-vortsjarv-ecopath` | Estonia — Lake Võrtsjärv |
| `lake-hayq-ecopath` | Ethiopia — highland lake |

### B2. Grassland and soil (high priority)

| Candidate | Region |
|---|---|
| `lovinkhoeve-farming-soil` | Netherlands — agricultural grassland soil |
| `soest-pasture-microfauna` | Netherlands — abandoned grassland soil |

### B3. Marine and estuary (low priority; recorded so they are not re-swept)

`golfo-nuevo-green-crab`, `beagle-channel`, `north-water-polynya`, `icelandic-waters-ecopath`, `laizhou-bay`,
`haizhou-bay`, `gulf-of-thailand-1973`, `kyoto-coastal-regime-shift`, `suo-nada`, `osaka-bay-anchovy`,
`sanriku-demersal`, `suruga-bay`, `uljin-marine-ranch`, `east-sea-minke-whales`,
`west-peninsular-malaysia-coast`, `sabah-sarawak-coastal`, `east-scotland-shelf`, `west-scotland-shelf`,
`moray-firth`, `isla-del-coco-shallow`, `costa-rica-dome`, `central-chile-upwelling`, `tongoy-bay-scallops`,
`san-vicente-bay-meabr`, `nyali-mombasa-reef`, `gulf-of-cadiz`, `cantabrian-sea-shelf`,
`balearic-islands-shelf`, `ebro-delta-shelf`, `santa-pola-fish-farm`, `portuguese-continental-shelf`,
`portuguese-tide-pools`, `aland-coastal-regime-webs`, `porsangerfjorden-red-king-crab`,
`malangen-deep-kelp-subsidy`, `bahia-de-la-ascension`, `taboguilla-intertidal`, `gulf-of-salamanca`,
`la-guajira-upwelling`, `bay-of-biscay-shelf`, `port-cros-mpa`, `sylt-romo-bight-energy-flow`,
`german-bight-metaweb`, `sylt-outer-reef-ecopath`, `ecuador-small-pelagics`, `floreana-rocky-reef`,
`bolivar-channel`, `darwin-wolf-islands`, `great-lagoon-szczecin`, `sea-of-marmara`, `lamas-region`,
`curonian-lagoon-linked-npzd-ewe`, `gulf-of-riga-metaweb`, `gulf-of-riga-temporal-web`, `chwaka-bay`,
`zanzibar-archipelago`.

### B4. Leads named in sweep files but never given a ledger row

Each was mentioned during an earlier sweep and set aside as out of scope or not followed up. Fold each one
into the matching Part C row's sweep.

| Lead | Where it was mentioned | Goes with Part C row |
|---|---|---|
| Lake Kivu (EcoBase 515) | `africa-research.md` | `rwanda-burundi-kivu` |
| Lake Nokoué (EcoBase 511/514), Nigeria EEZ (408) | `africa-research.md` | `nigeria-benin` |
| Togo shelf (EcoBase 388), Ébrié Lagoon (611) | `africa-research.md` | `gulf-of-guinea-west` |
| Eritrea Red Sea coast (EcoBase 186) | `asia-research.md` | `horn-of-africa` |
| Kaptai Lake Ecopath (open 15-group diet matrix, 2026) | `pakistan.md` (rejected as out of scope) | `bangladesh-inland` |
| SW Viet Nam coast (EcoBase 318) | `asia-research.md` | `vietnam` |
| Lingayen Gulf (EcoBase 340/376) | `asia-research.md` | `philippines-beyond-danajon` |
| Yangtze estuary 2014, Beibu Gulf 1960/1998 Ecopath models | `asia-research.md` (index only) | `china-yangtze`, `china-south-china-sea` |
| Florida Bay network (Ulanowicz et al. 1998–99, seasonal) | `north-america-research.md` | `us-gulf-florida` |
| Duffin Creek & Lake Ontario networks (Mangal datasets 158/163) | `canada-boreal-shield-research.md` (rejected as out of scope) | `na-great-lakes` |
| Cambrian food webs (Dunne et al. 2008, Chengjiang & Burgess Shale) | `desert-research.md` (as the source for Coachella) | `theme-paleo` |
| Altai and Yenisei leads | `russia-baikal-southern-siberia.md` | `russia-siberian-arctic` |
| Laguna de Rocha Ecopath model (Milessi 2003, in EcoBase) | `argentina-research.md` (set aside because it is in Uruguay) | `uruguay` |

### B5. Revisit progress

Stage 1 revisits of B1–B2 (one file per candidate, saturation gate lapsed 2026-12-20). `local-retry` in the Accessibility
column marks a source blocked only by this cloud session's network or a bot challenge; the file's "Local retry"
section gives the URLs for an agent on the owner's machine. Paywalls and "no matrix in source" are not marked.

| Candidate | New tier | Accessibility | File | Date |
|---|---|---|---|---|
| `bridge-brook-lake` | 2 | verified (Mangal 1222); implemented 2026-12-27 | `implemented/researched/bridge-brook-lake-research.md` (Stage 2: `implemented/verified/bridge-brook-lake.md`) | 2026-12-21 |
| `skipwith-pond` | 2 (story-risk) | verified (GlobalWeb WEB351, checked against GATEWAy); implemented 2026-12-27 | `implemented/researched/skipwith-pond-research.md` (Stage 2: `implemented/verified/skipwith-pond.md`) | 2026-12-21 |
| `broadstone-stream` | 2 | assumed | `researched/broadstone-stream.md` | 2026-12-21 |
| `loch-leven` | appendix (access) | inaccessible — **local-retry** (network) | `researched/notbuildable/loch-leven.md` | 2026-12-21 |
| `nz-stream-webs` | 2 | verified (corrected; GATEWAy, Dempsters Stream 111/966); implemented 2026-12-27 | `implemented/researched/nz-stream-webs-research.md` (Stage 2: `implemented/verified/nz-stream-webs.md`) | 2026-12-21 |
| `burdekin-dry-tropics-rivers` | appendix (access) | inaccessible — **local-retry** (bot challenge) | `researched/notbuildable/burdekin-dry-tropics-rivers.md` | 2026-12-21 |
| `magela-creek` | rejected (no matrix in source) | inaccessible (no matrix in source) | `researched/notbuildable/magela-creek.md` | 2026-12-21 |
| `murray-billabongs` | rejected (no matrix in source) | inaccessible (no matrix in source) | `researched/notbuildable/murray-billabongs.md` | 2026-12-21 |
| `lake-victoria` | 1 | verified (Moreau et al. 1993 Table 2 transcribed); implemented 2026-12-27 | `implemented/researched/lake-victoria-research.md` (Stage 2: `implemented/verified/lake-victoria.md`) | 2026-12-21 |
| `lake-malawi` | 2 | verified (GATEWAy copy used; weighted thesis table still out of reach here); implemented 2026-12-27 | `implemented/researched/lake-malawi-research.md` (Stage 2: `implemented/verified/lake-malawi.md`) | 2026-12-21 |
| `lake-tanganyika` | rejected (7 groups < 15) | assumed | `researched/notbuildable/lake-tanganyika.md` | 2026-12-21 |
| `lake-turkana` | rejected (8 groups < 15) | assumed | `researched/notbuildable/lake-turkana.md` | 2026-12-21 |
| `lake-baiyangdian` | rejected (12 groups < 15) | assumed | `researched/notbuildable/lake-baiyangdian.md` | 2026-12-21 |
| `greenland-deglaciation-ponds` | appendix (access) | inaccessible — **local-retry** (Dryad bot gate) | `researched/notbuildable/greenland-deglaciation-ponds.md` | 2026-12-21 |
| `hengill-stream-webs` | 2 | verified (GATEWAy IS8 April 2009 37/216); implemented 2026-12-27 | `implemented/researched/hengill-stream-webs-research.md` (Stage 2: `implemented/verified/hengill-stream-webs.md`) | 2026-12-21 |
| `atlantic-rainforest-streams` | 2 (composite, high-curation-risk) | assumed (input data only) — local-retry for published matrix | `researched/atlantic-rainforest-streams.md` | 2026-12-21 |
| `gredos-alpine-lakes` | 2 | verified (corrected; S3 Dataset, Laguna Grande 96/534); implemented 2026-12-27 | `implemented/researched/gredos-alpine-lakes-research.md` (Stage 2: `implemented/verified/gredos-alpine-lakes.md`) | 2026-12-21 |
| `great-slave-lake` | 1 | assumed | `researched/great-slave-lake.md` | 2026-12-21 |
| `ovre-heimdalsvatn` | 2 | verified (corrected; GlobalWeb `WEB126.csv`, 27 groups / 48 links); implemented 2026-12-27 | `implemented/researched/ovre-heimdalsvatn-research.md` (Stage 2: `implemented/verified/ovre-heimdalsvatn.md`) | 2026-12-21 |
| `gatun-lake-pre-invasion` | 1 | verified (Mangal 1511 matrix, matches GlobalWeb web 117; paper Fig. 3 not viewed); implemented 2026-12-27 | `implemented/researched/gatun-lake-pre-invasion-research.md` (Stage 2: `implemented/verified/gatun-lake-pre-invasion.md`) | 2026-12-21 |
| `rio-guabal-energy-web` | appendix (access) | inaccessible — **local-retry** (Wiley SI) | `researched/notbuildable/rio-guabal-energy-web.md` | 2026-12-21 |
| `yahuarcaca-lake` | appendix (access) | inaccessible — **local-retry** (RECIA host bot challenge) | `researched/notbuildable/yahuarcaca-lake.md` | 2026-12-21 |
| `lake-constance-pelagic` | 2 | verified (corrected; FRED 1135 matrix, guild labels from Boit & Gaedke 2014); implemented 2026-12-27 | `implemented/researched/lake-constance-pelagic-research.md` (Stage 2: `implemented/verified/lake-constance-pelagic.md`) | 2026-12-21 |
| `lake-chad-ecopath` | 1 | verified (Palomares et al. 1993 Table 2 transcribed); implemented 2026-12-27 | `implemented/researched/lake-chad-ecopath-research.md` (Stage 2: `implemented/verified/lake-chad-ecopath.md`) | 2026-12-21 |
| `lake-vortsjarv-ecopath` | 1 | verified (Table S1 open figshare docx); implemented 2026-12-27 | `implemented/researched/lake-vortsjarv-research.md` (Stage 2: `implemented/verified/lake-vortsjarv.md`) | 2026-12-21 |
| `lake-hayq-ecopath` | 1 | verified (Mangal 1464 matrix reconciled with the open PHAIDRA thesis Table 5); implemented 2026-12-27 | `implemented/researched/lake-hayq-ecopath-research.md` (Stage 2: `implemented/verified/lake-hayq-ecopath.md`) | 2026-12-21 |
| `lovinkhoeve-farming-soil` | appendix (access) | inaccessible — **local-retry** (Springer identity redirect) | `researched/notbuildable/lovinkhoeve-farming-soil.md` | 2026-12-21 |
| `soest-pasture-microfauna` | 2 | assumed | `researched/soest-pasture-microfauna.md` | 2026-12-21 |

---

## Part C — Already swept (dedupe list)

| Scope | Sweep file(s) |
|---|---|
| Africa (continental first pass, shallow), Kenya, Zimbabwe | `implemented/{researched,verified}/africa*`, `kenya*`, `zimbabwe*` |
| Tanzania, Chad, Ethiopia (country-wide, including the Rift Valley lakes) | `researched/notbuildable/{tanzania,chad,ethiopia}.md` |
| Egypt: Red Sea, Mediterranean coast, Lower Nile | `researched/notbuildable/egypt-*`, `blocked/nile-lower-egypt*` |
| Bahrain, Kuwait, Qatar, Saudi Arabia, Oman | `researched/notbuildable/*` |
| Asia (continental first pass, shallow), Thailand, Malaysia (including Sabah & Sarawak), Nepal | `implemented/.../asia*`, `thailand*`, `verified/malaysia*`, `implemented/.../nepal*` |
| China: Yellow Sea & Bohai | `implemented/verified/china-yellow-sea-bohai*` |
| Japan, South Korea, Pakistan, Uzbekistan, Russia (Baikal & southern Siberia only) | `researched/notbuildable/*` |
| Turkey, Azerbaijan | `implemented/.../turkey*`, `azerbaijan*` |
| Europe (continental first pass, shallow) | `implemented/.../europe*` |
| France (metropolitan, including Corsica), Germany, Spain (mainland + Balearics), Poland, Romania, Scotland, Norway | `implemented/...` |
| Ireland (including Northern Ireland) | `implemented/.../ireland*` |
| Portugal (mainland only), Iceland | `researched/*.md` |
| Netherlands | `verified/netherlands*` (plus `soest-pasture-microfauna` and `notbuildable/lovinkhoeve-farming-soil` still in `researched/` pending Stage 2) |
| Finland, Estonia, Latvia | `researched/notbuildable/*` |
| Lithuania | `blocked/lithuania*` |
| North America coasts & iconic inland (continental pass), Great Plains interior (including the Saskatchewan & Manitoba prairies), Canada boreal & Shield | `verified/north-america*`, `implemented/.../north-america-great-plains*`, `verified/canada-boreal-shield*` |
| Mexico, Costa Rica, Panama | `implemented/.../mexico*`, `costa-rica*`, `researched/notbuildable/panama.md` |
| South America (continental first pass), Colombia, Argentina | `implemented/{researched,verified}/south-america*`, `implemented/...` |
| Patagonia: Argentina and Chile south of 40°S, including the fjords | `implemented/.../patagonia*` |
| Central Chile, 30–40°S | `researched/notbuildable/chile-central.md` |
| Ecuador (including the Galápagos), Brazilian Amazon rainforest | `researched/notbuildable/*` |
| Australia & New Zealand (continental pass: temperate, freshwater, marine, sub-Antarctic, Macquarie Island), Greenland | `implemented/.../australia-oceania*`, `greenland*` |
| Thematic: coral reefs (global), deep sea, desert (global), tropical terrestrial, tundra-boreal (including Svalbard), Arctic marine | `implemented/...`, `verified/...` |

**Explicitly left for separate sweeps by earlier files** (these are carried into Part D):
- Macaronesia: the Azores and Madeira (`portugal.md`) and the Canary Islands (`spain-research.md`).
- Overseas France (`france-research.md`).
- Northern Chile north of 30°S (`chile-central.md`).
- European Russia, the Russian Arctic seas & tundra, Kamchatka, the Sea of Okhotsk and the rest of the
  Russian Far East (`russia-baikal-southern-siberia.md`).
- Bangladesh (`pakistan.md`).
- North America's Atlantic & Gulf estuaries, and Central America outside Mexico, Costa Rica and Panama
  (`ECOSYSTEMS.md` §9, approved 2026-11; marked ★).

---

## Part D — New sub-regions to sweep

Columns: slug · sub-region · areas of interest (search seeds) · biome gap · overlap with earlier work ·
priority · status.

### Africa

| Slug | Sub-region | Areas of interest | Biome gap | Overlap | Priority | Status |
|---|---|---|---|---|---|---|
| `south-africa-fynbos-karoo` | Western & Northern Cape | Fynbos, Succulent & Nama Karoo, Cape lowland vleis, West Coast (Langebaan) | desert, shrubland | Southern Benguela is built (marine) | P2 | implemented: 1 web shipped (cape-sandy-beach-web → `data/webs/marine/cape-sandy-beach-web.json` [21 nodes, 35 qualitative edges]); archived at `implemented/researched/south-africa-fynbos-karoo-research.md` & `implemented/verified/south-africa-fynbos-karoo.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `south-africa-savanna-lowveld` | Kruger / Lowveld / KwaZulu-Natal interior | Kruger, Hluhluwe-iMfolozi, Sabie & Olifants rivers, Pongola floodplain | grassland, freshwater | Continental pass ran one Kruger query and found nothing | P2 | swept: notbuildable (researched/notbuildable/south-africa-savanna-lowveld.md, 2026-12-21; kruger-large-mammal-predation appendix, local-retry) |
| `south-africa-estuaries` | KwaZulu-Natal & Eastern Cape coast | St Lucia (iSimangaliso), Kariega, Swartkops, Knysna, Kowie, South African kelp beds | estuary | — | P3 | implemented: 2 webs shipped (kzn-bight-thukela-ecopath → `data/webs/marine/kzn-bight-thukela-ecopath.json` [25 nodes, 141 weighted edges]; knysna-estuary-web → `data/webs/estuary/knysna-estuary-web.json` [15 nodes, 26 qualitative edges]); 4 appendix; archived at `implemented/researched/south-africa-estuaries-research.md` & `implemented/verified/south-africa-estuaries.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `kalahari-basin` | Botswana (outside Okavango) & eastern Namibia | Central Kalahari, Makgadikgadi pans, Kgalagadi, Etosha pan | desert | Desert sweep: no Kalahari web found; Okavango is a blocked candidate | P1 | swept: notbuildable (researched/notbuildable/kalahari-basin.md, 2026-12-21) |
| `zambia` | Zambia | Kafue Flats, Bangweulu swamps, Lake Mweru, Luangwa valley | wetland, freshwater | Kafue queried once in the continental pass; Lake Kariba is in the ledger | P1 | swept: notbuildable (researched/notbuildable/zambia.md, 2026-12-21) |
| `malawi-mozambique-interior` | Malawi & interior Mozambique | Lake Chilwa, Shire River, Lake Cahora Bassa, Gorongosa | freshwater, grassland | Lake Malawi is in Part B | P1 | implemented: 1 web shipped (lake-malawi-rocky-shore → `data/webs/freshwater/lake-malawi-rocky-shore.json` [25 nodes, 68 qualitative edges]); 2 appendix; archived at `implemented/researched/malawi-mozambique-interior-research.md` & `implemented/verified/malawi-mozambique-interior.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `mozambique-coast` | Mozambique coast | Maputo Bay, Inhambane, Zambezi delta, Bazaruto | estuary, marine | — | P3 | implemented: 1 web shipped (maputo-tide-pool-webs → `data/webs/marine/maputo-tide-pool-webs.json` [25 nodes, 43 qualitative edges]); 1 rejected (maputo-bay-ecopath); archived at `implemented/researched/mozambique-coast-research.md` & `implemented/verified/mozambique-coast.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `uganda-lakes` | Uganda (outside Lake Victoria) | Lakes Kyoga, George, Edward, Albert; Queen Elizabeth NP | freshwater, grassland | Lake Victoria is in Part B | P1 | swept: notbuildable (researched/notbuildable/uganda-lakes.md, 2026-12-21; 1 local-retry lead) |
| `rwanda-burundi-kivu` | Rwanda, Burundi, eastern DRC | Lake Kivu (EcoBase 515), Volcanoes NP, Nyungwe, Akagera | freshwater, terrestrial-forest | Lead in Part B4 | P1 | swept: notbuildable (researched/notbuildable/rwanda-burundi-kivu.md, 2026-12-21; 1 local-retry lead) |
| `drc-congo-basin` | DRC & Republic of Congo | Lowland rainforest (Salonga, Ituri), Congo River, Lake Tumba / Mai-Ndombe | terrestrial-forest, freshwater | Continental pass: Congo River has isotope studies only | P1 | swept: notbuildable (researched/notbuildable/drc-congo-basin.md, 2026-12-21; 1 local-retry lead, marine) |
| `central-africa-forest` | Gabon, Cameroon, Equatorial Guinea (Bioko), Central African Republic (Dzanga-Sangha), São Tomé & Príncipe | Lopé, Dja, Bioko montane forest, Ogooué delta, Nkomi lagoon | terrestrial-forest | — | P1 | blocked: `blocked/central-africa-forest.md` + `blocked/central-africa-forest-research.md` (swept 2026-12-21, verified 2026-12-24: sole Tier 2 `cameroon-mangrove-ecopath` rejected on non-balancing Ecopath parameters + unattributed verbatim Caeté copying from uncited Wolff et al. 2000; appendix `sao-tome-shelf-ecopath` inaccessible — corrected to Castro 2010 workshop report pp.126–132, EcoBase 510 dissemination false — `sao-tome-shelf-ecopath` in A2) |
| `gulf-of-guinea-west` | Côte d'Ivoire, Ghana, Togo, Liberia | Ébrié Lagoon, Volta Lake, Keta Lagoon, Togo shelf, Sapo / Upper Guinea forest | freshwater, estuary | `gulf-of-guinea-shelf` is in the ledger (appendix, access unclear); leads in B4 | P2 | implemented: 1 web shipped (ebrie-lagoon-ecopath → `data/webs/estuary/ebrie-lagoon-ecopath.json` [25 nodes, 194 weighted edges]); 2 appendix, 3 rejected; archived at `implemented/researched/gulf-of-guinea-west-research.md` & `implemented/verified/gulf-of-guinea-west.md` (swept 2026-12-21, verified 2026-12-23, implemented 2026-12-27) |
| `nigeria-benin` | Nigeria & Benin | Niger Delta mangroves, Lake Nokoué, Kainji Lake, Lagos Lagoon | estuary, freshwater | Leads in B4 | P2 | implemented: 1 web shipped (nokoue-lagoon-ecopath → `data/webs/estuary/nokoue-lagoon-ecopath.json` [25 nodes, 181 weighted edges]); 2 appendix, 2 rejected; archived at `implemented/researched/nigeria-benin-research.md` & `implemented/verified/nigeria-benin.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `sahel-west` | Mali, Niger, Burkina Faso | Inner Niger Delta, W–Arly–Pendjari parks, Lake Bam, Sahelian temporary ponds | wetland, grassland | — | P1 | swept: notbuildable (researched/notbuildable/sahel-west.md, 2026-12-21; 1 local-retry lead) |
| `upper-guinea-coast` | Guinea, Guinea-Bissau, Sierra Leone | Bijagós Archipelago, Sierra Leone River estuary, Fouta Djallon | estuary, freshwater | Senegambian shelf and Bamboung are built nearby | P3 | swept: researched/upper-guinea-coast.md (2026-12-21; 2 Tier 2, marine shelf only); blocked 2026-12-28: guinea-shelf-ewe (source cannot be opened or has no feeding table); no web shipped, files parked at `blocked/upper-guinea-coast-research.md` & `blocked/upper-guinea-coast.md` |
| `maghreb` | Morocco, Western Sahara, Algeria, Tunisia | Atlas montane, Saharan oases, Merja Zerga, Dakhla Bay, Lake Ichkeul, Bizerte Lagoon | desert, wetland | — | P2 | implemented: 1 web shipped (gulf-of-gabes-ecopath → `data/webs/marine/gulf-of-gabes-ecopath.json` [25 nodes, 157 weighted edges]); archived at `implemented/researched/maghreb-research.md` & `implemented/verified/maghreb.md` (implemented 2026-12-28) |
| `sahara-central` | Algeria, Libya, Niger (Sahara) | Tassili / Ahaggar gueltas, Aïr Mountains, Fezzan oases | desert, freshwater | Desert sweep: no Saharan web found (a weak negative) | P1 | swept: notbuildable (researched/notbuildable/sahara-central.md, 2026-12-21; no leads) |
| `sudan-south-sudan` | Sudan & South Sudan | Sudd wetland, Dinder NP, Lake Nubia / Nasser (Sudanese side), Red Sea coast (Sanganeb) | wetland | Egypt sweeps covered the Egyptian Nile | P1 | swept: notbuildable (researched/notbuildable/sudan-south-sudan.md, 2026-12-21; 1 local-retry lead) |
| `horn-of-africa` | Somalia, Djibouti, Eritrea | Somali upwelling, Lake Assal, Dahlak Archipelago, Eritrean Red Sea coast (EcoBase 186) | desert, marine | Lead in B4 | P2 | implemented: 1 web shipped (eritrea-reef-ecopath → `data/webs/marine/eritrea-reef-ecopath.json` [19 nodes, 138 weighted edges]); archived at `implemented/researched/horn-of-africa-research.md` & `implemented/verified/horn-of-africa.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `southern-africa-highlands` | Lesotho & Eswatini | Lesotho highlands afroalpine wetlands, Katse / Mohale reservoirs, Eswatini lowveld | tundra (alpine), freshwater | — | P1 | swept: notbuildable (researched/notbuildable/southern-africa-highlands.md, 2026-12-21; no leads) |
| `angola` | Angola | Northern Benguela coast (the built web runs south of here), Kwanza River, Quiçama, Okavango headwaters | grassland, freshwater | — | P2 | swept: researched/angola.md (2026-12-21; Tier 2 angola-shelf-ecopath) |
| `madagascar` | Madagascar | Spiny forest, eastern rainforest (Ranomafana), Lake Alaotra, Toliara reefs, mangroves | terrestrial-forest, desert | — | P1 | swept: notbuildable (researched/notbuildable/madagascar.md, 2026-12-21; Tulear reef already in global-reef-fish-webs) |
| `wio-islands` | Mauritius, Seychelles (Aldabra), Réunion, Mayotte, Comoros, Chagos | Lagoons, Aldabra terrestrial web, Mayotte lagoon | marine | `caffee-wio-reef` is in the ledger (coral sweep) | P3 | swept: notbuildable (researched/notbuildable/wio-islands.md, 2026-12-21; Uvea → melanesia-west-polynesia, IOTC pelagic → high-seas-pelagic) |
| `south-atlantic-islands` | St Helena, Ascension, Tristan da Cunha & Gough, Bouvet | Gough Island house-mouse–seabird invasion web, Ascension seabird–crab web, Tristan rock lobster | tundra, marine | — | P2 | swept: notbuildable (researched/notbuildable/south-atlantic-islands.md, 2026-12-21; no leads) |

### Middle East, Caucasus & Central Asia

| Slug | Sub-region | Areas of interest | Biome gap | Overlap | Priority | Status |
|---|---|---|---|---|---|---|
| `iran-inland` | Iran (outside the Oman Sea & Persian Gulf) | Anzali Lagoon, Lake Urmia, Zagros oak forest, Hamoun wetlands, Dasht-e Kavir | wetland, desert, freshwater | `northern-oman-sea` is built (from the `persian-gulf` candidate); Iranian Caspian was rejected (conference-only) | P2 | swept: notbuildable (researched/notbuildable/iran-inland.md, 2026-12-21; no inland leads) |
| `caspian-north-east` | Kazakh, Turkmen & Russian Caspian | Northern Caspian, Volga delta, Kara-Bogaz-Gol | marine (inland), estuary | Iranian and Azerbaijani shores already handled | P3 | swept: notbuildable (researched/notbuildable/caspian-north-east.md, 2026-12-21) |
| `kazakhstan` | Kazakhstan | North Aral Sea, Lake Balkhash, Kazakh steppe, Tengiz–Korgalzhyn lakes, Charyn | freshwater, grassland, desert | `southern-aral-sea` is in the ledger (Uzbekistan) | P1 | swept: notbuildable (researched/notbuildable/kazakhstan.md, 2026-12-21; no leads) |
| `kyrgyzstan-tajikistan` | Tien Shan & Pamir | Issyk-Kul, Son-Kul, alpine meadows, Pamir high desert | freshwater, tundra (alpine) | — | P1 | swept: notbuildable (researched/notbuildable/kyrgyzstan-tajikistan.md, 2026-12-21; no leads) |
| `turkmenistan` | Turkmenistan | Karakum Desert, Amu Darya tugai forests, Repetek reserve | desert | — | P1 | swept: notbuildable (researched/notbuildable/turkmenistan.md, 2026-12-21; no leads) |
| `afghanistan` | Afghanistan | Band-e-Amir lakes, Wakhan corridor, Sistan wetlands | freshwater, tundra (alpine) | — | P1 | swept: notbuildable (researched/notbuildable/afghanistan.md, 2026-12-21; no leads) |
| `levant` | Israel, Jordan, Lebanon, Syria, Palestine | Lake Kinneret (Sea of Galilee), Hula wetland, Dead Sea springs, Negev, Azraq oasis | freshwater, desert | `aqaba-reef-carbon-lim` rejected (Jordan); desert sweep: no Negev web | P1 | swept: notbuildable (researched/notbuildable/levant.md, 2026-12-21; 1 local-retry lead — Kinneret, provisional 12) |
| `iraq-mesopotamia` | Iraq | Mesopotamian marshes, Shatt al-Arab, Tigris–Euphrates | wetland | — | P1 | swept: notbuildable (researched/notbuildable/iraq-mesopotamia.md, 2026-12-21; 1 local-retry lead after retry pass) |
| `yemen-socotra` | Yemen | Socotra, Red Sea & Gulf of Aden coast | desert, marine | Saudi Red Sea already handled | P2 | swept: notbuildable (researched/notbuildable/yemen-socotra.md, 2026-12-21; no leads) |
| `uae` | United Arab Emirates | Abu Dhabi mangroves & sabkha, Hajar Mountains wadis | desert, estuary | Neighbouring Gulf states swept | P2 | swept: notbuildable (researched/notbuildable/uae.md, 2026-12-21; no leads) |
| `south-caucasus-west` | Georgia & Armenia | Lake Sevan, Colchic forests, Georgian Black Sea coast, Javakheti lakes | freshwater, terrestrial-forest | Azerbaijan swept | P1 | swept: notbuildable (researched/notbuildable/south-caucasus-west.md, 2026-12-21; no leads) |

### South Asia

| Slug | Sub-region | Areas of interest | Biome gap | Overlap | Priority | Status |
|---|---|---|---|---|---|---|
| `india-western-ghats` | Western Ghats & Kerala | Shola forests, Silent Valley, Periyar, Vembanad backwaters | terrestrial-forest, wetland | — | P1 | swept: notbuildable (researched/notbuildable/india-western-ghats.md, 2026-12-21; 1 local-retry lead after retry pass) |
| `india-west-coast-shelf` | Kerala, Goa & Gujarat shelves | Kerala & NE Arabian Sea Ecopath models | marine | `karnataka-arabian-sea` (A2) was blocked until 2026-12-28 | P3 | implemented: 2 webs shipped (zuari-estuary-ecopath → `data/webs/estuary/zuari-estuary-ecopath.json` [22 nodes, 148 weighted edges]; karnataka-arabian-sea → `data/webs/marine/karnataka-arabian-sea.json` [24 nodes, 165 weighted edges], from the Asia research files); 1 appendix, 1 rejected; archived at `implemented/researched/india-west-coast-shelf-research.md` & `implemented/verified/india-west-coast-shelf.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `india-thar-gujarat` | Thar & Gujarat | Thar Desert, Rann of Kutch, Gulf of Kachchh, Gir forest | desert, grassland | Pakistan sweep's Thar queries covered only the Pakistani side | P1 | swept: notbuildable (researched/notbuildable/india-thar-gujarat.md, 2026-12-21; no leads) |
| `india-east-coast-lagoons` | East coast | Chilika, Pulicat, Kolleru, Godavari delta | estuary, freshwater | — | P2 | swept: notbuildable (researched/notbuildable/india-east-coast-lagoons.md, 2026-12-21; chilika-lagoon-ecopath appendix access, local-retry HIGH) |
| `ganges-brahmaputra-delta` | Sundarbans (India & Bangladesh) | Sundarbans mangroves, Hooghly estuary, Bay of Bengal shelf | estuary, wetland | — | P2 | swept: notbuildable (researched/notbuildable/ganges-brahmaputra-delta.md, 2026-12-21; 3 Ecopaths appendix access, local-retry) |
| `india-central-forests` | Central India | Kanha, Pench, Bandhavgarh, Satpura tiger–prey webs | terrestrial-forest | — | P1 | swept: notbuildable (researched/notbuildable/india-central-forests.md, 2026-12-21; no leads) |
| `india-himalaya-northeast` | Indian Himalaya & Northeast | Ladakh / Changthang cold desert, Loktak Lake, Kaziranga floodplain | tundra (alpine), wetland, grassland | Nepal has a built high-Himalaya web | P1 | swept: notbuildable (researched/notbuildable/india-himalaya-northeast.md, 2026-12-21; no leads; Chilika forwarded to india-east-coast-lagoons) |
| `bangladesh-inland` | Bangladesh | Kaptai Lake (B4 lead), haor basin, Padma floodplain | freshwater, wetland | Explicitly deferred by `pakistan.md` | P1 | swept: notbuildable (researched/notbuildable/bangladesh-inland.md, 2026-12-21; Kaptai 13 groups; 1 local-retry lead) |
| `sri-lanka` | Sri Lanka | Dry-zone tanks / reservoirs, Negombo lagoon, Sinharaja, Horton Plains | freshwater, terrestrial-forest | `sri-lanka-coast` is in the ledger (appendix, access unclear) | P1 | implemented: 1 web shipped (minneriya-reservoir-fish-web → `data/webs/freshwater/minneriya-reservoir-fish-web.json` [25 nodes, 89 weighted edges]); 2 appendix, 1 rejected; archived at `implemented/researched/sri-lanka-research.md` & `implemented/verified/sri-lanka.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `bhutan` | Bhutan | Alpine meadows, Phobjikha valley, broadleaf forests | tundra (alpine), terrestrial-forest | — | P1 | swept: notbuildable (researched/notbuildable/bhutan.md, 2026-12-21; no leads) |
| `maldives-lakshadweep` | Atolls | Maldivian atolls, Lakshadweep lagoons | marine (reef) | Coral sweep had no rows here | P3 | swept: notbuildable (researched/notbuildable/maldives-lakshadweep.md, 2026-12-21) |

### East & Southeast Asia

| Slug | Sub-region | Areas of interest | Biome gap | Overlap | Priority | Status |
|---|---|---|---|---|---|---|
| `china-yangtze` | Middle–lower Yangtze | Taihu, Poyang, Dongting, Chaohu, Three Gorges Reservoir, Yangtze estuary (2014 Ecopath) | freshwater, wetland | Lead in B4; `lake-baiyangdian` (N China) is in Part B | P2 | implemented: 2 webs shipped (danjiangkou-reservoir-ecopath → `data/webs/freshwater/danjiangkou-reservoir.json` [22 nodes, 114 weighted edges]; qiandao-lake-ecopath → `data/webs/freshwater/lake-qiandaohu.json` [16 nodes, 48 weighted edges]; 1 appendix confirmed record-only, 1 rejected confirmed); archived at `implemented/researched/china-yangtze-research.md` & `implemented/verified/china-yangtze.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `china-south-china-sea` | South China shelf | Beibu Gulf (Ecopath 1960/1998), Daya Bay, Hainan, Hong Kong waters, Macau | marine | `pearl-river-estuary` is built; `xisha-islands` rejected (coral sweep) | P3 | implemented: 1 Tier 2 web shipped (northern-south-china-sea-ecopath → `data/webs/marine/northern-south-china-sea-1970.json`), 1 Tier 2 rejected/blocked (Dongzhaigang incomplete Table 2), 2 appendix confirmed record-only; archived at `implemented/researched/china-south-china-sea-research.md` & `implemented/verified/china-south-china-sea.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `china-tibetan-plateau` | Qinghai–Tibet Plateau | Qinghai Lake, Nam Co, Sanjiangyuan, alpine meadows | tundra (alpine), freshwater, grassland | Continental pass: one query, nothing found (weak negative) | P1 | swept: notbuildable (researched/notbuildable/china-tibetan-plateau.md, 2026-12-21; 1 low-priority local-retry) |
| `china-north-steppe-desert` | Inner Mongolia, Gansu & Xinjiang | Xilingol steppe, Hulun Lake, Horqin sandy land, Taklamakan / Tarim tugai, Bosten Lake | grassland, desert | — | P1 | swept: notbuildable (researched/notbuildable/china-north-steppe-desert.md, 2026-12-21; no leads) |
| `china-southwest` | Yunnan & Sichuan | Xishuangbanna rainforest, Wolong, Erhai, Dianchi, Fuxian Lake | terrestrial-forest, freshwater | — | P2 | swept: notbuildable (dianchi-lake-ecopath appendix, local-retry; no other leads) |
| `china-northeast` | Heilongjiang & Jilin | Amur / Heilong River, Zhalong wetland, Changbai Mountain forest, Xingkai Lake | wetland, terrestrial-forest | — | P2 | swept: notbuildable (tanghe-reservoir-ecopath appendix, diet matrix unpublished) |
| `mongolia` | Mongolia | Gobi Desert, steppe, Lake Khövsgöl, Uvs Nuur | desert, grassland, freshwater | Continental pass: one query, nothing found (weak negative) | P1 | swept: notbuildable (researched/notbuildable/mongolia.md, 2026-12-21; khovsgol-fish-isotopes rejected) |
| `taiwan` | Taiwan | Kuroshio coast, Tamsui estuary, Kenting reefs, Feitsui reservoir, montane streams | marine, freshwater | — | P2 | implemented: 2 webs shipped (xinhuwei-estuary-dolphin-ecopath → `data/webs/estuary/xinhuwei-estuary-dolphin-ecopath.json` [19 nodes, 78 weighted edges]; tapong-bay-lagoon-ecopath → `data/webs/estuary/tapong-bay-lagoon-ecopath.json` [18 nodes, 84 weighted edges]); archived at `implemented/researched/taiwan-research.md` & `implemented/verified/taiwan.md` (implemented 2026-12-28); blocked 2026-12-28: kuosheng-bay-ecopath (source cannot be opened or has no feeding table) |
| `korean-peninsula-north` | North Korea | Tumen estuary, Mount Paektu, Yalu River | freshwater, terrestrial-forest | South Korea swept | P2 | swept: notbuildable (no leads) |
| `vietnam` | Vietnam | Mekong delta, SW coast (EcoBase 415, not 318), Tam Giang–Cau Hai lagoon, Ha Long Bay, Cat Tien | estuary, freshwater | Lead in B4 | P1 | verified: 1 Tier 2 verified-corrected (sw-vietnam-shelf-ecopath, EcoBase 415, score 8), mekong-delta-coastal-ecopath rejection confirmed (14 groups); see blocked/vietnam.md (research: blocked/vietnam-research.md, swept 2026-12-21, verified 2026-12-24); blocked 2026-12-28: sw-vietnam-shelf-ecopath (source cannot be opened or has no feeding table); no web shipped, files parked at `blocked/vietnam-research.md` & `blocked/vietnam.md` |
| `cambodia` | Cambodia | Tonlé Sap lake & floodplain, Mekong fisheries, Cardamoms | freshwater, wetland | — | P1 | swept: notbuildable (researched/notbuildable/cambodia.md, 2026-12-21; tonle-sap-ecopath appendix access, local-retry) |
| `laos` | Laos | Middle Mekong, Nam Ngum reservoir, Siphandone | freshwater | — | P1 | swept: notbuildable (researched/notbuildable/laos.md, 2026-12-21; nam-ngum-reservoir-ecopath appendix access, local-retry) |
| `myanmar` | Myanmar | Inle Lake, Indawgyi, Ayeyarwady delta, Mergui Archipelago | freshwater, estuary | — | P1 | swept: notbuildable (researched/notbuildable/myanmar.md, 2026-12-21; no leads) |
| `indonesia-borneo-sumatra` | Kalimantan & Sumatra (outside Jambi rainforest) | Peat-swamp forests, Danau Sentarum, Way Kambas, Mahakam delta | wetland, terrestrial-forest | `sumatra-rainforest-energy-web` is in A1 | P2 | swept: notbuildable (maninjau-lake-fish-web appendix, local-retry) |
| `indonesia-wallacea` | Sulawesi, Moluccas, Lesser Sundas | Malili lakes (Matano, Towuti), Spermonde, Banda Sea, Komodo | freshwater, marine | — | P2 | swept: notbuildable (bitung + ternate reef Ecopaths appendix, local-retry; bali-strait rejected) |
| `indonesia-papua` | Bird's Head & Papua | Raja Ampat, Cenderawasih Bay, Lorentz NP, Lake Sentani | marine (reef), terrestrial-forest | — | P2 | swept: blocked/indonesia-papua-research.md (2026-12-21; verified 2026-12-24: blocked/indonesia-papua.md — Tier 2 raja-ampat-reef-ecopath verified (corrected), matrix fully obtained & verified from EcoBase 400/401 official data); blocked 2026-12-28: raja-ampat-reef-ecopath (source cannot be opened or has no feeding table); no web shipped, files parked at `blocked/indonesia-papua-research.md` & `blocked/indonesia-papua.md` |
| `philippines-beyond-danajon` | Philippines | Laguna de Bay, Taal Lake, Lake Lanao, Lingayen Gulf (B4 lead), Manila Bay, Tubbataha | freshwater, marine | `danajon-reef` is built | P2 | implemented: 4 webs shipped (leyte-gulf-reef-ecopath → `data/webs/marine/leyte-gulf-reef-ecopath.json` [18 nodes, 96 weighted edges]; laguna-de-bay-fishpen-ecopath → `data/webs/freshwater/laguna-de-bay-fishpen-ecopath.json` [16 nodes, 52 weighted edges]; visayan-sea-ewe → `data/webs/marine/visayan-sea-ewe.json` [25 nodes, 190 weighted edges]; bolinao-reef-flat-ecopath → `data/webs/marine/bolinao-reef-flat-ecopath.json` [25 nodes, 98 weighted edges]); archived at `implemented/researched/philippines-beyond-danajon-research.md` & `implemented/verified/philippines-beyond-danajon.md` (implemented 2026-12-28) |
| `brunei-singapore` | Brunei & Singapore | Brunei Bay, Temburong forest, Johor Strait, Singapore reservoirs | terrestrial-forest, marine | Malaysia sweep covered the neighbouring states | P3 | swept: researched/brunei-singapore.md (2026-12-21; 1 Tier 2) |
| `timor-leste` | Timor-Leste | Atauro reefs, Lake Ira Lalaro | marine, freshwater | — | P2 | swept: notbuildable (no leads) |

### Russia & Eastern Europe (outside Baikal & southern Siberia)

| Slug | Sub-region | Areas of interest | Biome gap | Overlap | Priority | Status |
|---|---|---|---|---|---|---|
| `russia-european-north` | Kola, Karelia, White Sea | White Sea, Lakes Ladoga & Onega, Kola tundra, Pechora delta | freshwater, tundra, marine | Explicitly deferred by the Russia sweep; Barents Sea is built | P2 | implemented: 1 web shipped (nenets-tundra-web → `data/webs/tundra/nenets-tundra.json` [24 nodes, 71 qualitative edges]); archived at `implemented/researched/russia-european-north-research.md` & `implemented/verified/russia-european-north.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `russia-siberian-arctic` | Yamal, Taymyr, Lena delta, Yenisei | Taymyr lemming web, Lena delta, Kara & Laptev seas, Yenisei & Altai leads (B4) | tundra | Explicitly deferred by the Russia sweep | P2 | implemented: 1 web shipped (yamal-tundra-web → `data/webs/tundra/yamal-tundra-web.json` [22 nodes, 64 qualitative edges]); archived at `implemented/researched/russia-siberian-arctic-research.md` & `implemented/verified/russia-siberian-arctic.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `russia-far-east` | Kamchatka, Sakhalin, Okhotsk, Amur, Chukotka | Kamchatka salmon rivers, Kuril Lake, Sea of Okhotsk, Amur River | freshwater, marine | Explicitly deferred; `western-bering-sea` is built | P2 | swept: notbuildable (okhotsk-sea-ecopath appendix, local-retry) |
| `russia-volga-steppe` | Volga basin & Pontic–Caspian steppe (Russia) | Rybinsk reservoir, Volga delta, Orenburg steppe, Kalmykia | freshwater, grassland | — | P2 | swept: notbuildable (no leads) |
| `ukraine-moldova` | Ukraine & Moldova | Sea of Azov, Dnipro reservoirs, Askania-Nova steppe, Dniester | grassland, estuary | Romania sweep covered the Lower Danube | P2 | swept: notbuildable (no leads) |
| `belarus` | Belarus | Polesia mires (Pripyat), Naroch lakes | wetland, freshwater | — | P1 | swept: notbuildable (researched/notbuildable/belarus.md, 2026-12-21; no leads) |

### Europe (countries not yet swept individually)

| Slug | Sub-region | Areas of interest | Biome gap | Overlap | Priority | Status |
|---|---|---|---|---|---|---|
| `england-wales` | England & Wales | Lake Windermere, River Thames, Wytham Woods, Severn estuary, Norfolk Broads, Welsh uplands | freshwater, terrestrial-forest | Skipwith, Broadstone and the Silwood webs are already in the ledger (Part B / A2) | P2 | implemented: 8 webs shipped (oxshott-pine-insect-web → `data/webs/terrestrial-forest/oxshott-pine-insect-web.json` [23 nodes, 48 qualitative edges]; welsh-dee-tributaries-web → `data/webs/freshwater/welsh-dee-tributaries-web.json` [25 nodes, 93 qualitative edges]; yorkshire-streams-percival-web → `data/webs/freshwater/yorkshire-streams-percival-web.json` [25 nodes, 71 qualitative edges]; hardknott-gill-acid-stream-web → `data/webs/freshwater/hardknott-gill-acid-stream-web.json` [25 nodes, 112 qualitative edges]; mill-stream-chalk-web → `data/webs/freshwater/mill-stream-chalk-web.json` [25 nodes, 193 qualitative edges]; plymouth-rockpool-webs → `data/webs/marine/plymouth-rockpool-webs.json` [19 nodes, 83 qualitative edges]; north-sea-1981-ecopath → `data/webs/marine/north-sea-1981-ecopath.json` [25 nodes, 103 weighted edges]; western-channel-ecopath → `data/webs/marine/western-channel-ecopath.json` [25 nodes, 168 weighted edges]); archived at `implemented/researched/england-wales-research.md` & `implemented/verified/england-wales.md` (implemented 2026-12-28) |
| `sweden` | Sweden | Lake Erken, Abisko subarctic, Gotland alvar, Swedish west coast | freshwater, tundra | Finland sweep queried the Bothnian Bay | P2 | swept: notbuildable (kattegat-ewe-pilot appendix local-retry; benthic networks rejected) |
| `denmark` | Denmark | Limfjord, Lake Esrum, Mols Bjerge, Danish Wadden Sea | estuary, freshwater | Sylt–Rømø and Flensburg webs are in the ledger | P3 | swept: notbuildable (researched/notbuildable/denmark.md, 2026-12-21; Limfjord DTU report local-retry) |
| `belgium-luxembourg` | Belgium & Luxembourg | Scheldt estuary (Belgian part), Ardennes streams, Belgian coast | estuary, freshwater | `westerschelde-food-chains` rejected (Netherlands/Belgium) | P3 | swept: notbuildable (researched/notbuildable/belgium-luxembourg.md, 2026-12-21; VLIZ local-retry) |
| `alpine-europe` | Switzerland, Austria, Liechtenstein | Lake Geneva, Lake Zurich, Swiss National Park, Neusiedler See, Hohe Tauern | freshwater, tundra (alpine) | Lake Constance is in Part B (Germany) | P1 | swept: researched/alpine-europe.md (2026-12-21; Tier 2 grand-caricaie-marsh-webs) |
| `italy` | Italy, San Marino, Vatican | Venice Lagoon, Lake Maggiore, Po delta, Apennine beech forests, Adriatic & Tyrrhenian seas, Sicily, Sardinia | estuary, freshwater | — | P2 | swept: researched/italy.md (Tier 2 portofino-mpa, miramare-mpa; 5 appendix incl. 3 local-retry; orbetello rejected); blocked 2026-12-28: portofino-mpa-ecopath, miramare-mpa-ecopath (source cannot be opened or has no feeding table); no web shipped, files parked at `blocked/italy-research.md` & `blocked/italy.md` |
| `greece-cyprus-malta` | Greece, Cyprus, Malta | Prespa lakes, Amvrakikos Gulf, Evros delta, Cyprus salt lakes | freshwater, wetland | Aegean (`aegean-sea-keramidas`) is in the ledger | P2 | implemented: 4 webs shipped (lake-trichonis-ecopath → `data/webs/freshwater/lake-trichonis-ecopath.json` [22 nodes, 109 weighted edges]; pagasitikos-gulf-ecopath → `data/webs/marine/pagasitikos-gulf-ecopath.json` [25 nodes, 168 weighted edges]; thermaikos-gulf-ecopath → `data/webs/marine/thermaikos-gulf-ecopath.json` [25 nodes, 169 weighted edges]; gulf-of-corinth-ecopath → `data/webs/marine/gulf-of-corinth-ecopath.json` [25 nodes, 183 weighted edges]); archived at `implemented/researched/greece-cyprus-malta-research.md` & `implemented/verified/greece-cyprus-malta.md` (implemented 2026-12-28); blocked 2026-12-28: cyprus-shelf-alien-ecopath (source cannot be opened or has no feeding table) |
| `balkans-west` | Slovenia, Croatia, Bosnia, Montenegro, Albania, North Macedonia, Kosovo | Lake Ohrid, Lake Skadar, Plitvice, Neretva delta, Dinaric karst caves | freshwater | — | P1 | swept: notbuildable (researched/notbuildable/balkans-west.md, 2026-12-21; no leads) |
| `bulgaria-serbia` | Bulgaria & Serbia | Danube floodplains (non-Romanian bank), Rila & Pirin lakes, Bulgarian Black Sea coast | freshwater, wetland | — | P1 | swept: notbuildable (researched/notbuildable/bulgaria-serbia.md, 2026-12-21; no new leads) |
| `czechia-slovakia` | Czechia & Slovakia | Šumava, Třeboň fishponds, Tatra lakes | freshwater, terrestrial-forest | — | P1 | swept: notbuildable (researched/notbuildable/czechia-slovakia.md, 2026-12-21; no leads) |
| `hungary` | Hungary | Lake Balaton, Hortobágy puszta, Kiskunság | freshwater, grassland | — | P1 | swept: notbuildable (researched/notbuildable/hungary.md, 2026-12-21; balaton-ecopath-2022 rejected; Bíró 2002 local-retry) |
| `pyrenees-andorra` | Pyrenees (French & Spanish sides) & Andorra | High-mountain lakes, alpine meadows | tundra (alpine), freshwater | Spain & France sweeps may have touched it; check `gredos-alpine-lakes` | P3 | swept: notbuildable (researched/notbuildable/pyrenees-andorra.md, 2026-12-21) |
| `faroe-jan-mayen` | Faroe Islands & Jan Mayen | Faroe shelf, seabird cliffs, Jan Mayen tundra | tundra, marine | Svalbard is covered by tundra-boreal | P2 | implemented: 1 web shipped (faroe-shelf-ecopath → `data/webs/marine/faroe-shelf-ecopath.json` [20 nodes, 119 weighted edges]); archived at `implemented/researched/faroe-jan-mayen-research.md` & `implemented/verified/faroe-jan-mayen.md` (implemented 2026-12-27) |
| `macaronesia` | Azores, Madeira, Canary Islands, Cape Verde | Crater lakes, Canary laurel forest, Teide high mountain, Cape Verde islands, seamounts | freshwater, terrestrial-forest, desert | Explicitly deferred by the Portugal & Spain sweeps; Azorean vents are in the deep-sea sweep | P2 | implemented: 4 webs shipped (madeira-tidepool-webs → `data/webs/marine/madeira-tidepool-webs.json` [22 nodes, 88 qualitative edges]; cape-verde-shelf-ecopath → `data/webs/marine/cape-verde-shelf-ecopath.json` [25 nodes, 160 weighted edges]; madeira-oceanic-ewe → `data/webs/marine/madeira-oceanic-ewe.json` [25 nodes, 136 weighted edges]; azores-open-ocean-ewe → `data/webs/marine/azores-open-ocean-ewe.json` [25 nodes, 163 weighted edges]); archived at `implemented/researched/macaronesia-research.md` & `implemented/verified/macaronesia.md` (implemented 2026-12-28) |

### North America

| Slug | Sub-region | Areas of interest | Biome gap | Overlap | Priority | Status |
|---|---|---|---|---|---|---|
| ★ `us-atlantic-estuaries` | US Atlantic estuaries (approved §9) | Delaware Bay, Pamlico–Albemarle Sound, Long Island Sound, Hudson River estuary, Gulf of Maine | estuary | `narragansett-bay` is in A1; Chesapeake is built | P3 (pre-approved) | implemented: 6 webs shipped (sapelo-salt-marsh-web → `data/webs/estuary/sapelo-salt-marsh-web.json` [20 nodes, 60 qualitative edges]; long-island-ddt-estuary-web → `data/webs/estuary/long-island-ddt-estuary-web.json` [24 nodes, 34 qualitative edges]; cape-ann-tidal-inlet-webs → `data/webs/estuary/cape-ann-tidal-inlet-webs.json` [25 nodes, 88 qualitative edges]; pamlico-oligohaline-web → `data/webs/estuary/pamlico-oligohaline-web.json` [18 nodes, 38 qualitative edges]; barnegat-bay-ewe → `data/webs/estuary/barnegat-bay-ewe.json` [25 nodes, 102 weighted edges]; gulf-of-maine-1977-ecopath → `data/webs/marine/gulf-of-maine-1977-ecopath.json` [25 nodes, 142 weighted edges]); archived at `implemented/researched/us-atlantic-estuaries-research.md` & `implemented/verified/us-atlantic-estuaries.md` (implemented 2026-12-28) |
| ★ `us-gulf-florida` | US Gulf coast & Florida (approved §9) | Florida Bay network (B4 lead), Crystal River, St Marks seagrass, Tampa Bay, Mobile Bay, Galveston Bay, Apalachicola, Mississippi delta | estuary, wetland | `weeks-bay` is in the ledger (provenance); cypress-wetland is built | P3 (pre-approved) | implemented: 5 webs shipped (crystal-river-power-plant-web → `data/webs/estuary/crystal-river-power-plant-web.json` [15 nodes, 31 qualitative edges]; st-marks-seagrass-web → `data/webs/estuary/st-marks-seagrass-web.json` [25 nodes, 121 weighted edges]; florida-keys-mangrove-island-webs → `data/webs/wetland/florida-keys-mangrove-island-webs.json` [25 nodes, 91 qualitative edges]; apalachicola-bay-ewe → `data/webs/estuary/apalachicola-bay-ewe.json` [24 nodes, 197 weighted edges]; florida-bay-ewe → `data/webs/estuary/florida-bay-ewe.json` [25 nodes, 148 weighted edges]); archived at `implemented/researched/us-gulf-florida-research.md` & `implemented/verified/us-gulf-florida.md` (implemented 2026-12-28); blocked 2026-12-28: looe-key-reef-ecopath (source cannot be opened or has no feeding table) |
| `na-great-lakes` | Laurentian Great Lakes | Lakes Erie, Ontario, Michigan, Superior & Huron Ecopath models; Bay of Quinte; Duffin Creek (B4) | freshwater | Rejected by scope in the Canada sweep, not on merit | P2 | implemented: 2 webs shipped (lake-ontario-offshore-web → `data/webs/freshwater/lake-ontario-offshore-web.json` [22 nodes, 74 qualitative edges]; duffin-creek-seasonal-webs → `data/webs/freshwater/duffin-creek-seasonal-webs.json` [25 nodes, 100 qualitative edges]); 2 appendix, 1 rejected; archived at `implemented/researched/na-great-lakes-research.md` & `implemented/verified/na-great-lakes.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `us-northeast-inland` | New York & New England inland | Adirondack lakes, Hubbard Brook, Lake Champlain, Mirror Lake | freshwater | `bridge-brook-lake` is in Part B | P2 | implemented: 2 webs shipped (maine-forest-stream-web → `data/webs/freshwater/maine-forest-stream-web.json` [25 nodes, 100 qualitative edges]; ithaca-dung-insect-web → `data/webs/grassland/ithaca-dung-insect-web.json` [23 nodes, 49 qualitative edges]); 2 appendix; archived at `implemented/researched/us-northeast-inland-research.md` & `implemented/verified/us-northeast-inland.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `us-southeast-inland` | Southeastern US inland | Okefenokee, Florida springs (Silver Springs, Ichetucknee), Apalachicola River, Coweeta streams | freshwater, wetland | — | P2 | implemented: 2 webs shipped (chassahowitzka-spring-river-ecopath → `data/webs/freshwater/chassahowitzka-spring-river-ecopath.json` [25 nodes, 132 weighted edges]; duke-forest-rotting-log-webs → `data/webs/terrestrial-forest/duke-forest-rotting-log-webs.json` [24 nodes, 27 qualitative edges]); 3 appendix; archived at `implemented/researched/us-southeast-inland-research.md` & `implemented/verified/us-southeast-inland.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `us-mississippi-basin` | Mississippi, Ohio & Missouri rivers | Upper Mississippi pools, Ohio River, Missouri River, Illinois River | freshwater | — | P2 | implemented: 6 webs shipped (upper-mississippi-dam19-web → `data/webs/freshwater/upper-mississippi-dam19-web.json` [21 nodes, 62 qualitative edges]; kentucky-springbrook-web → `data/webs/freshwater/kentucky-springbrook-web.json` [24 nodes, 94 qualitative edges]; es-george-amphibian-pond-web → `data/webs/freshwater/es-george-amphibian-pond-web.json` [24 nodes, 107 qualitative edges]; lake-texoma-cove-web → `data/webs/freshwater/lake-texoma-cove-web.json` [20 nodes, 80 qualitative edges]; linesville-creek-web → `data/webs/freshwater/linesville-creek-web.json` [19 nodes, 28 qualitative edges]; vilas-temporary-pond-webs → `data/webs/freshwater/vilas-temporary-pond-webs.json` [25 nodes, 145 qualitative edges]); archived at `implemented/researched/us-mississippi-basin-research.md` & `implemented/verified/us-mississippi-basin.md` (implemented 2026-12-28) |
| `us-pacific-northwest` | Washington, Oregon & British Columbia | Columbia River, Strait of Georgia, Olympic rainforest, Lake Washington, Fraser River | freshwater, terrestrial-forest | `puget-sound` is in the ledger (appendix, geography) | P2 | implemented: 4 webs shipped (cape-flattery-intertidal-web → `data/webs/marine/cape-flattery-intertidal-web.json` [25 nodes, 39 qualitative edges]; northern-california-current-webs → `data/webs/marine/northern-california-current-webs.json` [25 nodes, 228 weighted edges]; oregon-washington-upwelling-pelagic-web → `data/webs/marine/oregon-washington-upwelling-pelagic-web.json` [25 nodes, 88 weighted edges]; strait-of-georgia-orca-salmon-ecopath → `data/webs/marine/strait-of-georgia-orca-salmon-ecopath.json` [25 nodes, 142 weighted edges]); archived at `implemented/researched/us-pacific-northwest-research.md` & `implemented/verified/us-pacific-northwest.md` (implemented 2026-12-28); blocked 2026-12-28: burrard-inlet-ecohistory-ewe (source cannot be opened or has no feeding table) |
| `us-rockies` | Rockies outside Yellowstone | Yellowstone Lake (lake trout), Glacier NP, Colorado alpine tundra (Niwot Ridge), Flathead Lake | freshwater, tundra (alpine) | `yellowstone-composite` is in A1 | P2 | implemented: 2 webs shipped (yellowstone-thermal-spring-web → `data/webs/freshwater/yellowstone-thermal-spring.json` [15 nodes, 43 qualitative edges]; deep-creek-desert-stream-web → `data/webs/freshwater/deep-creek-desert-stream.json` [18 nodes, 53 qualitative edges]); 1 rejected (cement-creek-trout-stream-web), 1 appendix (flathead-lake-mysis-web); archived at `implemented/researched/us-rockies-research.md` & `implemented/verified/us-rockies.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `us-southwest-deserts` | Sonoran, Mojave, Chihuahuan & Great Basin (US side) | Jornada, Sevilleta, Death Valley pupfish springs, Great Salt Lake, Mono Lake, Cuatro Ciénegas (MX) springs | desert, wetland | `coachella-valley` is blocked (A2); desert sweep found none at Jornada / Sonoran (weak negative) | P2 | implemented: 1 web shipped (chihuahuan-rabbit-carrion-webs → `data/webs/desert/chihuahuan-rabbit-carrion.json` [21 nodes, 40 qualitative edges]); 1 appendix (chihuahuan-dung-arthropod-web), 1 rejected (atriplex-gall-parasitoid-webs); archived at `implemented/researched/us-southwest-deserts-research.md` & `implemented/verified/us-southwest-deserts.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `us-california-inland` | California inland | Sacramento–San Joaquin delta, Clear Lake, Eel River, Sierra Nevada lakes, Lake Tahoe, Carpinteria Salt Marsh | freshwater, estuary | — | P2 | implemented: 5 webs shipped (del-mar-kelp-bed-web → `data/webs/marine/del-mar-kelp-bed-web.json` [21 nodes, 41 qualitative edges]; elkhorn-slough-macginitie-web → `data/webs/estuary/elkhorn-slough-macginitie-web.json` [25 nodes, 46 qualitative edges]; san-diego-sand-bottom-web → `data/webs/marine/san-diego-sand-bottom-web.json` [24 nodes, 42 qualitative edges]; monterey-rocky-intertidal-webs → `data/webs/marine/monterey-rocky-intertidal-webs.json` [25 nodes, 60 qualitative edges]; carpinteria-salt-marsh-parasite-web → `data/webs/estuary/carpinteria-salt-marsh-parasite-web.json` [25 nodes, 152 qualitative edges]); archived at `implemented/researched/us-california-inland-research.md` & `implemented/verified/us-california-inland.md` (implemented 2026-12-28) |
| `us-appalachia-midwest-forest` | Appalachian & Midwest forests | Great Smoky Mountains, Cedar Creek (Minnesota), Konza Prairie | terrestrial-forest, grassland | Konza was rejected by the Great Plains sweep (no matrix) | P2 | implemented: 1 web shipped (trelease-woods-bird-web → `data/webs/terrestrial-forest/trelease-woods-bird-web.json` [25 nodes, 54 qualitative edges]); archived at `implemented/researched/us-appalachia-midwest-forest-research.md` & `implemented/verified/us-appalachia-midwest-forest.md` (swept 2026-12-21, verified 2026-12-25, implemented 2026-12-27) |
| `alaska-interior` | Interior & North Slope Alaska | Toolik Lake, Yukon–Kuskokwim delta, Bristol Bay salmon watersheds, Arctic NWR | tundra, freshwater | `barrow-ibp-tundra` is in A1 | P2 | swept: researched/alaska-interior.md (Tier 1 prince-william-sound-prespill-ecopath; 4 Tier 2 incl. ivishak streams; no Toolik/YK/Bristol matrix) |
| `canada-manitoba-lakes` | Manitoba great lakes | Lake Winnipeg, Lake Manitoba, Lake Winnipegosis | freshwater | Great Plains sweep covered the prairie wetlands | P2 | swept: researched/notbuildable/canada-manitoba-lakes.md (no leads; diet theses/isotopes only) |
| `canada-atlantic` | Atlantic Canada | Bay of Fundy, Gulf of St. Lawrence, Newfoundland & Labrador shelf, Scotian Shelf, Sable Island | marine, estuary | — | P3 | swept: researched/canada-atlantic.md (2026-12-21; 4 Tier 2) |
| `canada-arctic-archipelago` | Canadian Arctic Archipelago | Lake Hazen, Banks & Victoria islands, Mackenzie delta, Lancaster Sound | tundra, freshwater | Bylot is built; `north-water-polynya` & Krebs 17-site are in the ledger | P2 | swept: researched/canada-arctic-archipelago.md (Tier 1 west-baffin-bay-ewe; Tier 2 herschel-island-tundra-web; 1 appendix) |
| `bermuda` | Bermuda | Harrington Sound, Bermuda reef platform | marine | — | P3 | swept: notbuildable (researched/notbuildable/bermuda.md, 2026-12-21) |
| `hawaii-terrestrial-freshwater` | Hawaiian Islands (land & streams) | Hawaiian stream webs (ʻoʻopu gobies), montane forest invasion webs, Hakalau | freshwater, terrestrial-forest | Two marine Hawaiʻi webs are built | P2 | swept: researched/notbuildable/hawaii-terrestrial-freshwater.md (no Tier 1/2; hawaii-goby-stream-web appendix, local-retry) |

### Central America & Caribbean

| Slug | Sub-region | Areas of interest | Biome gap | Overlap | Priority | Status |
|---|---|---|---|---|---|---|
| ★ `mesoamerica-north` | Guatemala, Belize, Honduras, El Salvador (approved §9) | Lake Atitlán, Lake Petén Itzá, Belize Barrier Reef, Gulf of Fonseca, Maya forest | freshwater, terrestrial-forest | — | P1 | swept: notbuildable (researched/notbuildable/mesoamerica-north.md, 2026-12-21; calabash-caye + cayos-cochinos reef Ecopath appendix access, local-retry) |
| ★ `nicaragua` | Nicaragua (approved §9) | Lakes Nicaragua & Managua, crater lakes (Apoyo — cichlid radiation), Bosawás, Miskito Cays | freshwater | — | P1 | swept: notbuildable (researched/notbuildable/nicaragua.md, 2026-12-21; no leads) |
| `greater-antilles-land` | Cuba, Hispaniola, Jamaica, Cayman Islands (non-reef) | Zapata swamp, Lake Enriquillo, Cuban shelf, Jamaican rivers, Hispaniolan cloud forest | wetland, terrestrial-forest | Caribbean reef webs are blocked (A2) | P2 | swept: researched/notbuildable/greater-antilles-land.md (no Tier 1/2; 2 Jamaican appendix leads, one local-retry) |
| `trinidad-tobago` | Trinidad & Tobago | Northern Range guppy streams, Caroni Swamp, Buccoo Reef | freshwater, wetland | — | P1 | swept: notbuildable (researched/notbuildable/trinidad-tobago.md, 2026-12-21; gulf-of-paria-ecopath appendix access, local-retry) |
| `lesser-antilles` | Dominica, St Lucia, St Vincent, Grenada, Antigua, St Kitts, Barbados, Martinique, Guadeloupe, US Virgin Islands | Island streams, mangroves, seagrass | freshwater, marine | `st-martin-island` is in the ledger (inaccessible); Opitz is blocked | P3 | implemented: 1 web shipped (lesser-antilles-pelagic-ecopath → `data/webs/marine/lesser-antilles-pelagic-ecopath.json` [25 nodes, 171 weighted edges]); 2 appendix, 1 rejected; archived at `implemented/researched/lesser-antilles-research.md` & `implemented/verified/lesser-antilles.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `bahamas-turks-caicos` | Bahamas & Turks and Caicos | Andros blue holes, Bahamas banks seagrass | marine | — | P3 | swept: notbuildable (researched/notbuildable/bahamas-turks-caicos.md, 2026-12-21) |
| `venezuela-coast-abc` | Venezuelan coast & ABC islands | Cariaco upwelling, Lake Maracaibo, Los Roques, Bonaire | marine, estuary | — | P2 | swept: researched/notbuildable/venezuela-coast-abc.md (no Tier 1/2; los-roques lead local-retry; shelf & Paria already ledgered) |

### South America

| Slug | Sub-region | Areas of interest | Biome gap | Overlap | Priority | Status |
|---|---|---|---|---|---|---|
| `pantanal-chaco-paraguay-bolivia` | Pantanal & Chaco outside Brazil | Bolivian & Paraguayan Pantanal, Chaco seco | wetland, grassland | Brazilian Pantanal (`baia-da-onca`) and Itaipú (`itaipu-reservoir`) are built | P2 | swept: researched/notbuildable/pantanal-chaco-paraguay-bolivia.md (no leads outside Brazil) |
| `brazil-cerrado-caatinga` | Cerrado & Caatinga | Cerrado savanna, Caatinga dry forest, Emas NP, São Francisco River | grassland, desert | — | P1 | swept: notbuildable (researched/notbuildable/brazil-cerrado-caatinga.md, 2026-12-21; sitios-novos-reservoir-ecopath appendix access, local-retry HIGH); addendum 2026-12-21: sitios-novos-reservoir-ecopath promoted to Tier 1 via EcoBase 744, see researched/brazil-northeast-coast.md |
| `brazil-atlantic-coast` | Mata Atlântica & southern coast | Patos Lagoon, Cananéia, Guanabara Bay, Atlantic forest terrestrial | terrestrial-forest, estuary | `atlantic-rainforest-streams` is in Part B | P2 | swept: researched/brazil-atlantic-coast.md (Tier 2 potreirinho stream, sao-paulo tide pools; SE Bight EwE local-retry; Patos withheld) |
| `brazil-amazon-aquatic` | Amazon aquatic (forest swept; Tapajós built) | Central Amazon várzea lakes (Catalão), Rio Negro, Madeira, Xingu, Amazon plume | freshwater | `balbina-forest-islands` rejected; Paraná `itaipu-reservoir` is built | P2 | swept: researched/brazil-amazon-aquatic.md (Tier 2 caete-mangrove-estuary-ecopath; madeira-river-dam-ewe local-retry; no várzea/Negro/Xingu web) |
| `brazil-northeast-coast` | Northeast Brazil | Abrolhos, Fernando de Noronha, Mundaú–Manguaba lagoons | marine, estuary | — | P3 | swept: researched/brazil-northeast-coast.md (2026-12-21; Tier 1 rocas-atoll-reef-ewe; 2 Tier 2; addendum sitios-novos promoted) |
| `venezuela-orinoco` | Orinoco basin | Venezuelan Llanos, Orinoco delta, Lake Valencia, Guri reservoir | grassland, freshwater | Colombia sweep covered the Colombian Llanos | P1 | implemented: 2 webs shipped (ne-venezuela-shelf-ecopath → `data/webs/marine/ne-venezuela-shelf-ecopath.json` [16 nodes, 61 weighted edges]; llanos-stream-fish-webs → `data/webs/freshwater/llanos-stream-fish-webs.json` [25 nodes, 158 weighted edges]); archived at `implemented/researched/venezuela-orinoco-research.md` & `implemented/verified/venezuela-orinoco.md` (implemented 2026-12-28) |
| `guianas` | Guyana, Suriname, French Guiana | Guiana Shield rainforest (Nouragues), Essequibo, Kaieteur, coastal mudbanks | terrestrial-forest | — | P1 | swept: notbuildable (researched/notbuildable/guianas.md, 2026-12-21; isotope studies only) |
| `peru` | Peru | Humboldt upwelling (anchoveta Ecopath), Manu, Pacaya-Samiria, Andean páramo / puna | marine, freshwater, grassland | — | P2 | implemented: 3 webs shipped (northern-humboldt-enso-ewe → `data/webs/marine/northern-humboldt-enso-ewe.json` [25 nodes, 110 weighted edges]; independencia-bay-enso-ewe → `data/webs/marine/independencia-bay-enso-ewe.json` [20 nodes, 73 weighted edges]; sechura-bay-enso-ewe → `data/webs/marine/sechura-bay-enso-ewe.json` [21 nodes, 75 weighted edges]); archived at `implemented/researched/peru-research.md` & `implemented/verified/peru.md` (implemented 2026-12-28); blocked 2026-12-28: peru-upwelling-guano-ecopath (source cannot be opened or has no feeding table) |
| `titicaca-altiplano` | Lake Titicaca & Altiplano (Peru & Bolivia) | Lake Titicaca, Lake Poopó, salares, puna wetlands (bofedales) | freshwater, desert | — | P1 | swept: notbuildable (researched/notbuildable/titicaca-altiplano.md, 2026-12-21; titicaca-fish-isotopes rejected) |
| `bolivia-lowlands` | Bolivian lowlands | Beni savannas, Noel Kempff Mercado | grassland, wetland | — | P1 | swept: notbuildable (researched/notbuildable/bolivia-lowlands.md, 2026-12-21; isotope studies only) |
| `chile-north` | Chile north of 30°S | Atacama Desert, Humboldt coast (Mejillones), altiplano lagoons, fog oases (lomas) | desert | Explicitly deferred by `chile-central.md`; desert sweep found no Atacama web (weak negative) | P1 | swept: notbuildable (researched/notbuildable/chile-north.md, 2026-12-21; 2 Ecopaths rejected on richness; Ortiz benthic models local-retry) |
| `uruguay` | Uruguay | Laguna de Rocha (B4 lead), other Rocha coastal lagoons, Laguna Merín, Río Negro reservoirs | wetland, freshwater | `rio-de-la-plata` is built; Laguna de Rocha lead in B4 | P2 | implemented: 1 web shipped (barra-del-chuy-sandy-beach-ecopath → `data/webs/marine/barra-del-chuy-sandy-beach-ecopath.json` [20 nodes, 59 weighted edges]); archived at `implemented/researched/uruguay-research.md` & `implemented/verified/uruguay.md` (implemented 2026-12-28) |
| `falklands-south-georgia` | Falklands / Malvinas & South Georgia | Falkland shelf, South Georgia krill–predator web, tussock grassland | marine, grassland | — | P2 | implemented: 3 webs shipped (south-georgia-krill-foodweb → `data/webs/marine/south-georgia-krill-foodweb.json` [25 nodes, 121 weighted edges]; southern-scotia-sea-web → `data/webs/marine/southern-scotia-sea-web.json` [24 nodes, 109 qualitative edges]; falkland-shelf-squid-ewe → `data/webs/marine/falkland-shelf-squid-ewe.json` [25 nodes, 157 weighted edges]); archived at `implemented/researched/falklands-south-georgia-research.md` & `implemented/verified/falklands-south-georgia.md` (implemented 2026-12-28) |
| `easter-island-desventuradas` | Rapa Nui, Salas y Gómez, Juan Fernández, Desventuradas | Oceanic-island reefs, Juan Fernández endemic forest | marine, terrestrial-forest | — | P3 | swept: notbuildable (researched/notbuildable/easter-island-desventuradas.md, 2026-12-21) |

### Oceania & Pacific

| Slug | Sub-region | Areas of interest | Biome gap | Overlap | Priority | Status |
|---|---|---|---|---|---|---|
| `aus-queensland` | Queensland (non-reef) | Wet Tropics rainforest, Moreton Bay, Gulf of Carpentaria (Ecopath), Fraser Island lakes | terrestrial-forest, estuary | GBR reefs were in the coral sweep (`gbr-gribble-models`); Burdekin is in Part B | P2 | implemented: 2 webs shipped (moreton-bay-megafauna-ewe → `data/webs/marine/moreton-bay.json`; mulgrave-wet-tropics-river-web → `data/webs/freshwater/mulgrave-river.json`; 2 appendix confirmed record-only); archived at `implemented/researched/aus-queensland-research.md` & `implemented/verified/aus-queensland.md` |
| `aus-murray-darling` | Murray–Darling Basin | Coorong, River Murray, Macquarie Marshes, Lake Alexandrina | freshwater, wetland | `murray-billabongs` is in Part B | P2 | swept: researched/aus-murray-darling.md (Tier 2 coorong-ewe provisional/local-retry, lerderderg streams, port-phillip-bay; no Murray channel web) |
| `aus-top-end-kimberley` | Northern Territory & Kimberley | Kakadu floodplains, Daly River, Fitzroy River, Kimberley coast | wetland, freshwater | `magela-creek` is in Part B | P2 | swept: researched/notbuildable/aus-top-end-kimberley.md (no Tier 1/2; isotope/diet studies only; Darwin Harbour EcoBase withheld) |
| `aus-southwest` | SW Western Australia | Peel-Harvey estuary, kwongan heath, Swan River, jarrah forest, Shark Bay | shrubland, estuary | Continental pass: one Shark Bay query, nothing found | P2 | swept: researched/notbuildable/aus-southwest.md (no Tier 1/2; WA EwE models 59–80 groups appendix on size) |
| `aus-arid-interior` | Arid Australia (outside Boolcoomatta & Lake Eyre springs) | Simpson Desert, Uluru-Kata Tjuta, Pilbara rangelands, Great Victoria Desert | desert | Two desert webs built here (`australian-brown-web`, and `freeling-springs` from the Lake Eyre springs candidate) | P2 | swept: researched/notbuildable/aus-arid-interior.md (no Tier 1/2; dingo network lead local-retry) |
| `aus-tasmania-alps` | Tasmania & Australian Alps | Tasmanian lakes, Derwent estuary, Tasmanian kelp, alpine bogs | freshwater, tundra (alpine) | — | P2 | swept: researched/aus-tasmania-alps.md (Tier 2 tasmanian-seamounts-ewe, tasmanian-waters-ewe; no lake/alpine matrix) |
| `nz-inland-terrestrial` | New Zealand lakes, rivers & land | Lake Taupō, Rotorua lakes, braided rivers, beech-forest mast web, tussock grassland | freshwater, terrestrial-forest, grassland | `nz-stream-webs` is in Part B; 6 NZ marine & estuary webs are built | P2 | implemented: 1 web shipped (nz-pine-harvest-stream-webs → `data/webs/freshwater/nz-pine-harvest-stream-webs.json` [23 nodes, 64 qualitative edges]); archived at `implemented/researched/nz-inland-terrestrial-research.md` & `implemented/verified/nz-inland-terrestrial.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `png-solomons` | Papua New Guinea & Solomon Islands | Sepik & Fly rivers, Lake Murray, Kimbe Bay, highland forests | freshwater, terrestrial-forest | PNG reefs were in the coral sweep | P1 | swept: notbuildable (researched/notbuildable/png-solomons.md, 2026-12-21; manus-reef-fish-network rejected) |
| `melanesia-west-polynesia` | Fiji, Vanuatu, Tonga, Samoa, American Samoa, Wallis & Futuna | Reefs, mangroves, island streams | marine, freshwater | `uvea-atoll` (New Caledonia) is built | P3 | swept: notbuildable (researched/notbuildable/melanesia-west-polynesia.md, 2026-12-21; WCPFC pelagic leads → high-seas-pelagic) |
| `micronesia` | Palau, FSM, Marshall Islands, Kiribati, Nauru, Tuvalu, Guam, Northern Marianas | Palau Jellyfish Lake, Palmyra Atoll, Guam brown tree snake invasion web | marine | Palmyra mentioned once (Colombia sweep) | P3 | blocked: `blocked/micronesia.md` + `blocked/micronesia-research.md` (swept 2026-12-21, verified 2026-12-24: both candidates rejected — Mangal 1484 matrix corruption and 14-node Mangal 98 fragment; `micronesia-primary-fulltext` blocked pending library full text) |
| `polynesia-east` | Cook Islands, Niue, Tokelau, Pitcairn (Henderson Island), French Polynesia outside Moorea & Takapoto | Henderson Island rat invasion web, Marquesas, Rangiroa | marine, terrestrial-forest | Moorea & Takapoto are in the ledger (coral sweep) | P3 | swept: notbuildable (researched/notbuildable/polynesia-east.md, 2026-12-21) |

### Polar, sub-Antarctic & open ocean

| Slug | Sub-region | Areas of interest | Biome gap | Overlap | Priority | Status |
|---|---|---|---|---|---|---|
| `antarctic-ross-peninsula` | Antarctic shelf seas beyond the Weddell Sea | Ross Sea Ecopath, Western Antarctic Peninsula (Palmer LTER), Prydz Bay, Scotia Sea | marine | Weddell Sea & East Scotia vents are built | P3 | swept: 2 Tier 1, 1 Tier 2 (researched/antarctic-ross-peninsula.md, 2026-12-21) |
| `antarctic-land-lakes` | Antarctic land | McMurdo Dry Valleys lakes & soils, Signy Island lakes, Antarctic moss banks | freshwater, tundra | — | P2 | swept: researched/notbuildable/antarctic-land-lakes.md (no candidates; soil/lake webs <15 taxa; marine models forwarded to antarctic-ross-peninsula) |
| `sub-antarctic-islands` | Marion / Prince Edward, Crozet, South Georgia land, Auckland & Campbell islands | Marion Island mouse invasion web, Crozet seabirds | tundra | Kerguelen is built; Macquarie was covered by the Australia & Oceania sweep | P2 | swept: researched/notbuildable/sub-antarctic-islands.md (no Tier 1/2; Marion ego-network appendix) |
| `high-seas-pelagic` | Open-ocean basins | North Pacific Subtropical Gyre, Eastern Tropical Pacific tuna web, Sargasso Sea, Southern Ocean krill | marine | — | P3 | implemented: 3 webs shipped (tropical-epipelagic-parin-web → `data/webs/marine/tropical-epipelagic-parin-web.json` [19 nodes, 52 qualitative edges]; eastern-tropical-pacific-tuna-ecopath → `data/webs/marine/eastern-tropical-pacific-tuna-ecopath.json` [25 nodes, 170 weighted edges]; pacific-upwelling-plankton-web → `data/webs/marine/pacific-upwelling-plankton-web.json` [16 nodes, 44 qualitative edges]); archived at `implemented/researched/high-seas-pelagic-research.md` & `implemented/verified/high-seas-pelagic.md` (implemented 2026-12-28) |
| `seamounts-trenches` | Seamounts, ridges & trenches | Condor seamount, Mid-Atlantic Ridge beyond the Azores, hadal trenches | marine (deep) | Deep-sea sweep: Menez Gwen rejected; Axial & hadal inaccessible | P3 | swept: notbuildable (researched/notbuildable/seamounts-trenches.md, 2026-12-21) |

### Thematic cross-cuts (habitat-led sweeps)

Use these when a habitat gap matters more than geography. Each draws candidates from many rows above. Check
the coral-reef, deep-sea, desert, tropical-terrestrial, tundra-boreal and Arctic-marine sweeps first: they
were thematic too.

| Slug | Theme | Why | Status |
|---|---|---|---|
| `theme-lakes` | Classic lake webs worldwide | Freshwater has only 4 webs. Strong Web of Life / Netzschleuder coverage. Do Part B1 first | implemented: 1 web shipped (peri-lake-coastal-web → `data/webs/freshwater/peri-lake-coastal-web.json` [25 nodes, 143 qualitative edges]); archived at `implemented/researched/theme-lakes-research.md` & `implemented/verified/theme-lakes.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `theme-streams-rivers` | Stream & river webs | No stream web is built. NZ streams, Broadstone and Hengill are in Part B; also Hubbard Brook, Coweeta, Trinidad guppy streams | swept: blocked/theme-streams-rivers-research.md (Tier 2 dorset-drought-stream-webs rejected at Stage 2 — undirected-serialized edgelists; blocked pending authors' directed matrices) |
| `theme-caves-groundwater` | Caves, karst & groundwater | Novel no-light story. Movile Cave is blocked (A2); also Postojna, Edwards Aquifer, Dinaric karst | swept: researched/notbuildable/theme-caves-groundwater.md (no candidate; 1 appendix; Movile already ledgered) |
| `theme-alpine` | Alpine & montane meadows | The 4 tundra webs are glacier or Arctic. Alpine grassland and páramo are a gap | swept: researched/notbuildable/theme-alpine.md (no candidate; 1 appendix; high-himalaya and midtdalsbreen already ledgered) |
| `theme-mediterranean-shrubland` | Fynbos, chaparral, maquis, kwongan, matorral | No shrubland web. Fire-driven stories | swept: researched/notbuildable/theme-mediterranean-shrubland.md (no candidate) |
| `theme-mangroves-seagrass` | Mangrove- or seagrass-led webs | Many estuary webs include them, but none is led by them | swept: researched/theme-mangroves-seagrass.md (Tier 1 everglades-mangrove-detritus-web; 1 appendix) |
| `theme-salt-marsh-peatland` | Salt marshes, bogs & peatlands | `white-river-peatland-soils` is in A1; no salt-marsh-led web is built | swept: researched/notbuildable/theme-salt-marsh-peatland.md (no new candidate; sapelo, white-river and others already ledgered) |
| `theme-saline-soda-lakes` | Hypersaline & soda lakes | Great Salt Lake, Mono Lake, Lake Natron, Lake Urmia. Flamingo and brine-shrimp stories | swept: researched/notbuildable/theme-saline-soda-lakes.md (no new candidate) |
| `theme-temporary-waters` | Temporary ponds & ephemeral rivers | Sahelian ponds, vernal pools, dryland rivers | swept: researched/notbuildable/theme-temporary-waters.md (no new row; see dorset-drought-stream-webs; 2 local-retry leads) |
| `theme-kelp-forests` | Kelp forests outside California | Southern African, Tasmanian, Chilean and Norwegian kelp. The Santa Barbara web is the template | swept: researched/notbuildable/theme-kelp-forests.md (1 appendix cape-kelp-forest-ewe, local-retry, strong lead) |
| `theme-sea-ice` | Sea-ice associated webs | Beaufort is blocked; Hudson Bay is built. Ice-algae stories | swept: researched/notbuildable/theme-sea-ice.md (no candidate; 1 appendix) |
| `theme-savanna-megafauna` | Large-mammal savanna webs | Serengeti is built; Kruger, Hwange herbivores (rejected) and Gorongosa (restoration story) | swept: researched/notbuildable/theme-savanna-megafauna.md (no candidate) |
| `theme-urban-agricultural` | Urban & farm webs | Cattle grazing in Wyoming (§8 Tier 2), rice paddies, city parks, the Lovinkhoeve soil web (Part B) | swept: researched/notbuildable/theme-urban-agricultural.md (1 appendix philippine-irrigated-rice-webs, local-retry) |
| `theme-islands-invasives` | Islands with invasion stories | Guam snakes, Gough & Marion mice, Henderson rats, Macquarie rabbits. Strong cascade hero moments | swept: researched/notbuildable/theme-islands-invasives.md (no candidate) |
| `theme-parasite-inclusive` | Webs with parasites resolved | Kelp forest and Otago are built; also Carpinteria Salt Marsh, Palmyra, Sylt and Flensburg (ledger) | implemented: 1 web shipped (bahia-falsa-san-quintin-parasite-web → `data/webs/estuary/bahia-falsa-san-quintin-parasite-web.json` [25 nodes, 140 qualitative edges]); 1 appendix (estero-punta-banda-parasite-web); archived at `implemented/researched/theme-parasite-inclusive-research.md` & `implemented/verified/theme-parasite-inclusive.md` (swept 2026-12-21, verified 2026-12-24, implemented 2026-12-27) |
| `theme-phytotelmata` | Pitcher plants, bromeliads & tree holes | Nepenthes is built (one more in A1); bromeliad webs are mentioned in 5 sweep files | swept: researched/notbuildable/theme-phytotelmata.md (no candidate; 1 appendix; both Nepenthes webs already ledgered) |
| `theme-paleo` | Fossil food webs | Messel is blocked (A2); Cambrian Chengjiang & Burgess Shale (Dunne et al. 2008) are in B4. A "deep time" exhibit | implemented: 2 webs shipped (burgess-shale-web → `data/webs/marine/burgess-shale-web.json` [25 nodes, 72 qualitative edges]; chengjiang-shale-web → `data/webs/marine/chengjiang-shale-web.json` [25 nodes, 65 qualitative edges]); archived at `implemented/researched/theme-paleo-research.md` & `implemented/verified/theme-paleo.md` (implemented 2026-12-28) |

---

## Coverage check

The second pass checked every sovereign state and most inhabited territories (about 230 names) against the
built webs, the sweep files and Parts A–D. Each is now covered somewhere, except the following, which were
judged not worth a sweep of their own:
- **Monaco:** covered by the Port-Cros / Ligurian records.
- **Bouvet Island:** no terrestrial food web is plausible; folded into `south-atlantic-islands`.

---

## Change log

| Date | Change |
|---|---|
| 2026-12-20 | Initial list compiled from repo state (137 sub-regions + 9 themes). |
| 2026-12-20 | **Second-pass review.** Cross-checked all 537 ledger rows, every sweep file's scope note and a full country list. The rest of this entry lists what changed. |

**Added:**
- Part A: 26 researched-not-built candidates (16 more turned out to be built under another id and were
  excluded) and 28 blocked candidates.
- Part B: 84 candidates parked only by the saturation gate, plus 13 unfollowed leads named in sweep files
  (Lake Kivu, Kaptai Lake, Lingayen Gulf, the Togo shelf, Florida Bay, Laguna de Rocha, Duffin Creek & Lake Ontario,
  Cambrian webs, …).
- Rows for countries and territories missing from the first draft:
  - **Africa:** Burkina Faso, CAR, Equatorial Guinea, São Tomé, Liberia, Lesotho, Eswatini, Western Sahara,
    Mayotte.
  - **South Atlantic:** St Helena, Ascension, Tristan da Cunha, Gough.
  - **Caribbean & Atlantic:** Trinidad & Tobago, the small Lesser Antilles states, Martinique, Bermuda.
  - **Europe:** Kosovo, Andorra, Liechtenstein, San Marino, Malta, Jan Mayen.
  - **Asia:** Hong Kong, Macau, North Korea.
  - **Pacific & South America:** Cook Islands, Niue, Tokelau, Tuvalu, Nauru, Wallis & Futuna,
    American Samoa, Pitcairn, Rapa Nui.
  - **North America:** Hawaiian land & streams.
- 8 new themes: salt marsh & peatland, saline & soda lakes, temporary waters, kelp, sea ice, savanna
  megafauna, phytotelmata, paleo.

**Removed or narrowed, because already swept:**
- **Removed:** Ethiopian lakes (the Ethiopia sweep was country-wide), Galápagos (Ecuador sweep),
  southern Chile fjords (Patagonia sweep), Okavango (ledger, blocked), Lake Tanganyika (Part B),
  Sabah & Sarawak (Malaysia sweep).
- **Narrowed:**
  - **Lakes & wetlands:** Lake Victoria to the other Ugandan lakes; Malawi and Zambia away from the ledgered
    lakes; Canadian prairies to the Manitoba great lakes (the Great Plains sweep covered the wetlands).
  - **Islands:** Svalbard to the Faroe Islands & Jan Mayen; French Polynesia to outside Moorea and Takapoto;
    sub-Antarctic islands to exclude Macquarie and Kerguelen.
  - **North America:** Yellowstone to the rest of the Rockies; the Atlantic & Gulf estuaries split into two
    rows.

**Corrected:**
- Coachella Valley is a blocked desert-sweep candidate, not a lead from the tropical-terrestrial file.
- England & Wales no longer lists Skipwith Pond as a new area; it is a Part B candidate.
- An overlap note was added wherever an earlier sweep touched a row.
