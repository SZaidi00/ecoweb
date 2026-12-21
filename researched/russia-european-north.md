# Russia — European North (Kola, Karelia, White Sea, Pechora) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `russia-european-north` (P2)
**Verdict:** one **Tier 1** candidate, `nenets-tundra-web`, read from GATEWAy. There are no aquatic leads.

**Scope:** the White Sea, Lakes Ladoga and Onega, the Kola tundra and the Pechora delta. The Barents Sea is already built.
Search box: lat 60 to 70.5, lon 28 to 60.

## Sweep log
- **Web of Life, Mangal** (box, plus keywords white sea, ladoga, onega, kola, karelia, pechora, kandalaksha, arkhangelsk, murmansk, imandra, solovetsky) → 0.
- **GATEWAy** (box): **"Nenetsky"**, High arctic terrestrial field sites, 68.206 N 56.103 E, terrestrial aboveground,
  24 nodes. The same Legagneux et al. 2014 set contains Herschel (23), **Yamal (22)**, Zackenberg (17), Alert (16),
  Bylot (16) and Svalbard (13).
- **EcoBase** (box): Barents Sea 63/64/332/333/426 (already built as `barents-sea`) and Baltic 188/608 (other rows).
  No White Sea or lake model.
- **Web search** (verbatim):
  `"White Sea" OR "Lake Ladoga" OR "Lake Onega" OR "Kola Peninsula" OR "Pechora" Ecopath OR "food web" model functional groups diet matrix trophic`
  → no web. Hits:
  - a Ladoga/Onega pelagic energy-flow mass-balance model driven by latitude, depth, TP and colour (Zoological
    Institute RAS). This is a generic compartment model with no diet matrix.
  - White Sea-basin lake isotope and stomach-content studies (vendace in Lake Krivoe). Isotope-only.
  - Iceland, Baltic and Barents EwE models (other rows).

## Candidates

### nenets-tundra-web — Tier 1 (score 12)
- **Source:** Legagneux P., Gauthier G., Lecomte N., Schmidt N.M., Reid D., Cadieux M.-C., Berteaux D., Bêty J.,
  Krebs C.J., Ims R.A., Yoccoz N.G., Morrison R.I.G., Leroux S.J., Loreau M., Gravel D. 2014. Arctic ecosystem
  structure and functioning shaped by climate and herbivore body size. *Nature Climate Change* 4:379–383.
  DOI 10.1038/nclimate2168. The article is paywalled. The web is taken from the **GATEWAy** compilation (Brose et al.,
  CC BY; local Netzschleuder bundle `dl/gw`), where every edge cites "Legagneux et al. (2014)".
- **Read this session:** foodweb "Nenetsky" has **24 nodes and 71 links** (43 predacious, 28 herbivorous), binary with no weights.
- **Nodes:**
  - producers: mosses, lichens, grasses & sedges, forbs, shrubs;
  - herbivores: lemmings, voles (*Microtus oeconomus*), arctic hare, reindeer, ptarmigan, waterfowl;
  - arthropods, passerines, shorebirds;
  - predators: arctic fox, red fox, ermine, wolverine, brown bear, skuas, gulls, snowy owl, rough-legged buzzard, falcons.
- **Data quirk:** GATEWAy names the bear *Ursus horribilis* (a North American name). For a Nenets site this should be
  *Ursus arctos*. A builder should correct the name, not the links. "*Lepus arcticus*" is likewise a template name;
  the mountain hare (*L. timidus*) is the species there.
- **Story:** the European-Russian tundra of Nenets reindeer herders. Reindeer, wolverine and brown bear sit alongside the
  lemming–fox–owl cycle. It is part of the paper's pan-Arctic comparison showing that climate and herbivore body size
  set whether tundra webs are top-down or bottom-up controlled.
- **Scores:** data 3 (machine-readable, open compilation) · story 2 · geography 2 (tundra has 4 built webs; first
  Eurasian tundra) · cost 3 · recognition 2 = **12**.
- Overlap: structurally similar to built `bylot-island-tundra`. The comparison is the point (a pan-Arctic set).
  **Yamal (22 nodes)** from the same source is forwarded to `russia-siberian-arctic`.

## Leads screened and rejected (not ledgered)
- Ladoga/Onega pelagic energy-flow model: a generic compartment model, not a food web with feeding links.
- White Sea-basin lake isotope studies: isotope-only.
- White Sea (Kandalaksha Bay, Solovetsky) marine webs: no open model found. The Russian-language literature was not searched.
