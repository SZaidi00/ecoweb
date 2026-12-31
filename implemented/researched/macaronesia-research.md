# Macaronesia (Azores, Madeira, Canary Islands, Cape Verde) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `macaronesia` (P2)
**Verdict:** four **Tier 2** candidates, all read from open EcoBase and GATEWAy:
- `madeira-oceanic-ewe`;
- `azores-open-ocean-ewe`;
- `cape-verde-shelf-ecopath`;
- `madeira-tidepool-webs`.

Two appendix leads, one of them local-retry. The terrestrial and freshwater systems that are this row's focus (laurel
forest, Teide, crater lakes) yielded only pollination networks.

**Scope:** crater lakes, Canary laurel forest, Teide high mountain, the Cape Verde islands and seamounts. The Azorean
vents are already in the deep-sea sweep. Search box: lat 14.5 to 40, lon −32 to −13.

## Sweep log
- **Web of Life** → 0.
- **Mangal:** 935 (Azores Flores), 955 (Garajonay, La Gomera) and 1598 (Teide sub-alpine desert) are all
  plant–pollinator networks. These are mutualism only and rejected (not ledgered).
- **GATEWAy:** Madeira tide pools PC1P1–4, PC2P1–5 and RMP1–5 (Mendonça et al. 2018), 14 webs of 12–31 nodes. This is
  the lead forwarded from the gulf-of-guinea/Mozambique notes.
- **EcoBase** (box), dissemination true unless stated:
  - **783** Madeira archipelago (51);
  - **738** Azores (45; Morato et al. 2016);
  - **7** Azores 1997 (44; Guénette & Morato 2001);
  - **486** Cape Verde (31);
  - 23 Cape Verde 81–85 (25, withheld);
  - 95 Maspalomas (7, withheld);
  - Mauritania, Morocco, Senegambia and NW Africa belong to other rows.
- **Web search** (verbatim):
  `"food web" Azores lake OR "Canary Islands" laurel forest OR Tenerife OR "Cape Verde" terrestrial invertebrates lizards trophic network published matrix`
  → results:
  - **Montaña Clara** (Canaries) multilayer food web: López-Darias et al. 2024, *Biodivers. Conserv.* 33:2775–2789, CC BY;
  - an Azorean forest arthropod network project (a proposal, no data);
  - Madeiran wall lizard diet (single consumer);
  - Canary rodenticide-exposure studies.

## Candidates

### madeira-oceanic-ewe — Tier 2 (score 10)
- **Source:** Romero J., Alonso H., Freitas C., Granadeiro J.P. 2024. Food web of the oceanic region of the
  archipelago of Madeira: the role of marine megafauna in the subtropical northeast Atlantic ecosystem. *Marine
  Environmental Research* 195:106382. DOI 10.1016/j.marenvres.2024.106382. EcoBase **783** (XML sha256 e5bfd9e2…).
- **Read:** **51 groups and 426 links**. All diets plus imports sum to 1.
- **Nodes:**
  - mammals: **Mediterranean monk seal**, sperm whale, toothed and baleen whales, dolphins;
  - seabirds: shearwaters, small petrels, coastal birds;
  - fish: black scabbardfish, tunas (bigeye, skipjack), sharks, myctophids, reef fish;
  - others: cephalopods, jellyfish, turtles, macroalgae, plankton.
- **Story:** megafauna in an oceanic island system. It covers monk seal recovery at the Desertas and the deep-water
  black scabbardfish longline fishery.
- **Scores:** data 3 · story 3 · geography 1 (marine) · cost 1 (51 → ~22) · recognition 2 = **10**.

### azores-open-ocean-ewe — Tier 2 (score 9)
- **Source:** Morato T., Lemey E., Menezes G., Pham C.K., Brito J., Soszynski A., Pitcher T.J., Heymans J.J. 2016.
  Food-web and ecosystem structure of the open-ocean and deep-sea environments of the Azores, NE Atlantic.
  *Front. Mar. Sci.* 3:245. DOI 10.3389/fmars.2016.00245 (open). EcoBase **738** (sha256 08684289…).
- **Read:** **45 groups and 406 links**. Sums OK.
- **Story:** seamount and deep-sea fisheries (alfonsinos *Beryx*, blackspot seabream *Pagellus bogaraveo*,
  *Helicolenus*), with toothed whales and turtles.
- **Scores:** data 3 · story 2 · geography 1 · cost 1 · recognition 2 = **9**.
- The 1997 Guénette & Morato model (EcoBase 7, 44 groups, 341 links) is an alternate, recorded in the appendix below.

### cape-verde-shelf-ecopath — Tier 2 (score 9)
- **Source:** Stobberup K.A., Ramos V.D.M., Coelho M.L. 2004. Ecopath model of the Cape Verde coastal ecosystem.
  pp. 39–56 in Palomares M.L.D. & Pauly D. (eds), *West African marine ecosystems: models and fisheries impacts*.
  Fisheries Centre Research Reports 12(7). EcoBase **486** (sha256 bcd9f70a…).
- **Read:** **31 groups and 220 links**. Sums OK.
- **Nodes:** turtles, mammals, seabirds, billfish, large and small tuna, flyingfish, jacks, sparids, moray eels, reef
  feeders, demersal sharks, rays, crustaceans, echinoderms, benthic autotrophs, heterotrophic bacteria, phytoplankton, detritus.
- **Scores:** data 3 · story 2 · geography 1 · cost 2 · recognition 1 = **9**.

### madeira-tidepool-webs — Tier 2 (score 9)
- **Source:** Mendonça et al. (2018), as compiled in GATEWAy (CC BY; local bundle). It is the same study series as
  `plymouth-rockpool-webs` (England). The primary reference is to be confirmed at verification.
- **Read:** 14 webs, 1204 links in total. The largest are:
  - **PC2P2**: 31 nodes, 176 links;
  - RMP1: 28 nodes, 127 links;
  - PC1P3: 25 nodes, 120 links.
  - PC2P5 (12 nodes) is below the floor.
- **Scores:** data 3 · story 1 · geography 1 · cost 3 · recognition 1 = **9**. A natural subtropical vs temperate
  comparison with Plymouth.

## Appendix
- **azores-1997-ecopath:** Guénette S., Morato T. 2001. The Azores Archipelago, 1997. pp. 241–270 in *Fisheries
  Impacts on North Atlantic Ecosystems*, FCRR 9(4). EcoBase 7, 44 groups, 341 links, open. An alternate to Morato et al. 2016.
- **montana-clara-island-web** (local-retry): López-Darias M., López-González C., Padilla D.P., Martín-Carbajal C.,
  Piquet J.M. 2024. Invasive black rats menacing endangered lizards. *Biodiversity and Conservation* 33:2775–2789.
  DOI 10.1007/s10531-024-02882-1. CC BY.
  - Per the search snippet, it gives a multilayer food web for a small oceanic Canary islet: invasive black rats,
    endangered lizards, invertebrates and seabirds.
  - The supplement is on Springer, which is bot-challenged here. Node count and link types were not seen. It is the
    only terrestrial Macaronesian food-web lead.

## Rejected (not ledgered)
- Mangal pollination networks (Flores, Garajonay, Teide): mutualism only.
- Madeiran wall lizard diet (Azores): single consumer.
- Azorean forest arthropod network project: a proposal with no data.
