# Falklands / Malvinas & South Georgia — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `falklands-south-georgia` (P2)

**Verdict:**
- **Tier 1:** `south-georgia-krill-foodweb` (12).
- **Tier 2:** `falkland-shelf-squid-ewe` (11) and `southern-scotia-sea-web` (10).
- **Appendix:** `falkland-1990-ewe` and `south-georgia-orkneys-ewe`.
- **Not found:** no web for the tussock grassland.

**Scope:** Falkland shelf, the South Georgia krill–predator web, and tussock grassland.

**Search box:** lat −56 to −50, lon −62 to −34. Mangal was also checked for the Scotia Sea.

## Sweep log
- **EcoBase:**
  - 772 Falklands 2020 (Büring et al. 2024);
  - 411 Falklands 1990 (Cheung & Pitcher 2005);
  - 663 South Shetlands, which is Antarctic Peninsula and out of scope.
- **Mangal:** 1474, Hopkins et al. 1993, southern Scotia Sea.
- **Web of Life, GATEWAy:** nothing in the box.
- **Web search** (verbatim):
  `"South Georgia" krill predator food web Ecopath OR "food web model" OR "trophic network" Hill OR Murphy Scotia Sea diet matrix tussock`
  - Hill et al. 2012 (NORA eprint 16891, open author manuscript).
  - A UBC thesis with EwE of the South Orkneys and South Georgia (FAO 48.2/48.3).
  - The Essex PhD thesis (Keith 2024), an Ecopath study of whale recovery at South Georgia.
  - A Scotia Sea krill SMOM. This is a fishery operating model, not a web.
  - Nothing for tussock grassland.

## Tier 1

### south-georgia-krill-foodweb — Tier 1 (score 12)
- **Source:** Hill S.L., Keeble K., Atkinson A., Murphy E.J. 2012. A foodweb model to explore uncertainties in the South
  Georgia shelf pelagic ecosystem. *Deep-Sea Research II* 59–60:237–252. DOI 10.1016/j.dsr2.2011.09.001.
  - The citation is taken from the NORA record.
  - The open author manuscript PDF is at nora.nerc.ac.uk and was downloaded and read this session.
- **Read:** **Table 4a/4b diet matrix** is in the PDF text layer, and Table 3 gives B, P/B and Q/B.
  - **32 living groups.**
    - Mammals: toothed whales, baleen whales, Antarctic fur seals, elephant seals, leopard seals.
    - Birds: king, gentoo, macaroni and chinstrap penguins; black-browed and grey-headed albatross; predatory-scavenging birds; diverse flying seabirds.
    - Fish: mackerel icefish, other icefish, juvenile toothfish, rock cod, other shelf fish, rays, pelagic fish.
    - Invertebrates and plankton: squid, benthos, *Euphausia superba*, carnivorous, herbivorous and detritivorous zooplankton/copepods, salps.
    - Microbes and producers: heterotrophic microplankton, bacteria, primary producers.
  - **Other columns:** two off-shelf feeding groups (EIM1 krill, EIM2 other), detritus and import.
- **Story:** a krill-centred shelf.
  - Reducing krill by 80% cuts vertebrate biomass by 73% if predator diets do not switch.
  - Fish, not whales or penguins, are the main krill consumers.
- **Curation note:** off-shelf feeding is modelled as two import-fed groups. Collapse these into an import share without splitting.
- **Scores:** data 3 · story 3 · geography 1 (marine) · cost 2 (32 → ~22, import handling) · recognition 3 = **12**.

## Tier 2
- **falkland-shelf-squid-ewe (11):**
  - **Source:** Büring T., van der Grient J., Pierce G., Bustamante P., Scotti M., Jones J., Rocha F., Arkhipkin A. 2024.
    Unveiling the wasp-waist structure of the Falkland shelf ecosystem: the role of *Doryteuthis gahi* as a keystone species and its trophic influences.
    *J. Mar. Biol. Assoc. UK* 104:e2. DOI 10.1017/S0025315423000887. **CC BY 4.0.** Confirmed on Crossref.
  - **Data:** EcoBase **772**: **36 groups, 296 links**. Diet + import = 1 for all consumers.
  - **Groups include:** two *D. gahi* cohorts, *Illex*, penguins, seals and sea lions, toothed and baleen whales, toothfish, hakes, hoki, rock cod, kelp and discards.
  - **Scores:** data 3 · story 3 · geo 1 · cost 2 · rec 2.
- **southern-scotia-sea-web (10):**
  - **Source:** Hopkins T.L., Ainley D.G., Torres J.J., Lancraft T.M. 1993. Trophic structure in open waters of the marginal ice zone in the Scotia–Weddell confluence region… (title truncated in the Mangal record). *Polar Biology* 13(6):389–397. DOI 10.1007/BF01681980. Mangal 1474. The journal name is inferred from the DOI prefix and volume; confirm it.
  - **Data:** **56 nodes, 178 links**: 136 predation, 38 herbivory, 4 detritivory.
  - **Scores:** data 3 · story 2 · geo 1 · cost 2 · rec 2.

## Appendix
- **falkland-1990-ewe:** EcoBase 411 (Cheung & Pitcher 2005; 44 groups, 330 links). An alternate of the Tier 2 Falkland model.
- **south-georgia-orkneys-ewe:** a UBC thesis, open.library.ubc.ca item 1.0074873. EwE of FAO subareas 48.2/48.3. Author and diet tables not seen.

## Not found
- Falkland and South Georgia tussock grassland: no web matrix.
