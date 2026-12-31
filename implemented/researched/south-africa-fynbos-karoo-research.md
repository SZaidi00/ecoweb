# South Africa: Western & Northern Cape — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `south-africa-fynbos-karoo` (P2)
**Verdict:** one **Tier 2** candidate (`cape-sandy-beach-web`). There are no fynbos or Karoo terrestrial webs.

**Scope:** fynbos, the Succulent and Nama Karoo, the Cape lowland vleis, the West Coast (Langebaan). The Southern
Benguela is built and excluded. Search box: lat −35 to −28, lon 16.4 to 24.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords fynbos, karoo, langebaan, vlei, cape) → 0.
- **Mangal** (box) →
  - **1521 Brown 1964** Cape Peninsula intertidal sandy beaches (dataset 137);
  - **924 Day 1967** Knysna estuary (15 nodes, 26 links; forwarded to P3 `south-africa-estuaries`);
  - the rest is keyword noise (Cape Ann, Cape Flattery, Ponisio).
- **EcoBase** (box) → Southern Benguela 485/504–506 (built), Northern Benguela (built), and keyword noise (Cape Verde,
  Iceland, North Water, US South Atlantic).
- **Web search** (verbatim):
  `"Langebaan Lagoon" OR fynbos OR "Succulent Karoo" OR "Nama Karoo" OR "Cape Flats" vlei food web OR Ecopath OR "trophic network" OR "diet matrix"`
  → results:
  - no Langebaan model (Langebaan seagrass loss; a flamingo foraging thesis);
  - UCT EwE theses for SW-coast kelp forests and Algoa Bay (forwarded to P3 `south-africa-estuaries`, whose scope
    lists "South African kelp beds", and to the Eastern Cape);
  - a SANParks document;
  - out-of-region Coorong and Mexican lagoon hits.

## Candidate

### cape-sandy-beach-web — Tier 2 (score 10)
- **Source:** Brown A.C. 1964, "Food relationships on the intertidal sandy beaches of the Cape Peninsula", *S. Afr.
  J. Sci.* 60(2):35–41 (handle 10520/AJA00382353_1153). Accessed via Mangal network 1521, dataset 137, reference 136
  (`all_interactions: false` flag as recorded).
- **Size:** **23 nodes, 40 binary links** (21 predation, 19 detritivory), pulled live from the Mangal API this session.
- **Nodes:**
  - basal: bacteria, protozoa, detritus, organic macrodebris (kelp wrack);
  - meiofauna and infauna: nematodes, turbellarians, nemerteans, errant and sedentary polychaetes;
  - crustaceans: *Bathyporeia*, cumaceans, isopods, *Gastrosaccus*, *Callianassa*, *Talorchestia*;
  - molluscs: *Donax*, *Bullia* (the scavenging plough snail);
  - *Ovalipes* crab;
  - predatory fishes and elasmobranchs;
  - *Larus* gull, curlew sandpiper, sanderling.
- **Story:** a wrack-and-detritus-fuelled beach web. *Bullia* scavenges stranded jellyfish and kelp. Shorebirds and surf
  fishes are the top predators. It is the first sandy-beach web.
- **Scores:** data 2 (binary, classic) · story 2 · geography 2 (new habitat type, though marine is heavily
  represented) · cost 3 (23 raw) · recognition 1 = **10**.
- **Risk:** `all_interactions: false`. The 1964 SAJS paper (Sabinet) was not opened. Stage 2 should compare against
  the original figure.

## Leads screened and rejected (not ledgered)
- **Knysna estuary** (Mangal 924): 15 nodes. Out of row; forwarded to `south-africa-estuaries`.
- **Fynbos, Karoo, vleis, Langebaan:** no food-web matrix found.
