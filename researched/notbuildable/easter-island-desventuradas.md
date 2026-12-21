# Rapa Nui, Salas y Gómez, Juan Fernández, Desventuradas — Stage 1 sweep: not buildable

**Researched:** 2026-12-21 · **Part D row:** `easter-island-desventuradas` (P3)
**Verdict:** **not buildable.**
- No Tier 1/2 candidate was found.
- **Appendix:** `juan-fernandez-ridge-atlantis` (diet matrix not published; literature-based Atlantis parameters).
- **Rejected:** `rapa-nui-isotope-web` (isotope mixing models).

**Scope:** oceanic-island reefs and the Juan Fernández endemic forest.
**Search box:** lat −34.5 to −25, lon −110 to −78.

## Sweep log
- **`geo.py -34.5 -25 -110 -78 "Rapa Nui,Isla de Pascua,Juan Fernández,Juan Fernandez,Desventuradas,Salas y Gómez,Robinson Crusoe"`:**
  - **Mangal, Web of Life, GATEWAy, EcoBase:** nothing.
  - A first run with the keyword "Easter" matched "Eastern …" models (Bering Sea, Scotian Shelf and others) as false hits; it was discarded.
- **Web search** (verbatim):
  `"Rapa Nui" OR "Easter Island" OR "Juan Fernández" OR "Desventuradas" OR "Salas y Gómez" Ecopath OR "food web" OR "trophic model" reef lobster diet`
  → hits:
  - "Tracing trophic pathways through the marine ecosystem of Rapa Nui (Easter Island)" (*Aquat. Conserv.* 2021): stable isotopes plus MixSIAR. Isotope-only, so rejected under precedent.
  - **Porobic J., Fulton E.A., Parada C., Frusher S., Ernst B., Manríquez P. 2019. The impact of fishing on a highly vulnerable ecosystem, the case of Juan Fernández Ridge ecosystem. *PLOS ONE* 14(2):e0212485. DOI 10.1371/journal.pone.0212485. CC BY.** This is an Atlantis end-to-end model.
  - a 2010 *PLOS ONE* paper (DOI 10.1371/journal.pone.0013670; authors not confirmed this session): *Jasus frontalis* lobster stock dynamics. Not a web.
- **Opened:** the Porobic et al. article page on journals.plos.org, plus supplements S1 (s002, the functional-group table) and S6 (s007, the predator–prey information sources).
  - **S1:** about 30 functional groups. They include J.F. spiny lobster *Jasus frontalis*, golden crab *Chaceon chilensis*, J.F. morwong, moray eels, yellowtail amberjack, alfonsino, orange roughy, *Octopus crusoe*, *Squalus* sharks, J.F. fur seal, small and large pelagic and benthic fish, sea urchins, coral, zooplankton, macroalgae and phytoplankton. S6 also lists dolphins, seabirds and squid.
  - **S6:** lists **only the species and references used** for the predator–prey relationships, built "based on literature reviews". **No diet or availability (pPREY) matrix is published** in the article or the supplements seen.
- **Juan Fernández endemic forest:** no terrestrial web found.

## Appendix
- **juan-fernandez-ridge-atlantis:** Porobic et al. 2019, *PLOS ONE* (above).
  - **Reason held:** the matrix is not published. Even if the Atlantis parameter files were obtained, the links are literature-compiled model parameters, close to the rejection precedents for literature-compiled and model-inferred webs.
  - **Story (if ever usable):** the lobster fishery removes lobsters, sea urchins increase, and moray eels shift diet.

## Rejected
- **rapa-nui-isotope-web:** *Aquat. Conserv.* 2021. Isotope mixing models only.
