# Amazon aquatic (Brazil) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `brazil-amazon-aquatic` (P2)

**Verdict:**
- **Tier 2:** `caete-mangrove-estuary-ecopath`. This is the Amazon-coast mangrove estuary (Pará), at the edge of the row's "Amazon plume" scope.
- **Appendix:** `madeira-river-dam-ewe`, marked local-retry.
- **Not found:** no web for the várzea lakes (Catalão), the Rio Negro or the Xingu.
- **Scope:** central Amazon várzea lakes (Catalão), Rio Negro, Madeira, Xingu and the Amazon plume.
- **Already ledgered:** `tapajos-river` is built (Tier 1); `balbina-forest-islands` was rejected.
- **Search box:** lat −12 to 4, lon −74 to −44.

## Sweep log
- **Mangal, Web of Life, GATEWAy:** no Amazonian aquatic web in the box. The keyword hits were Madeira-archipelago and Spanish networks, which are out of scope.
- **EcoBase:**
  - 189 "North Brazil": Wolff, Koch & Isaac 2000, the Caeté mangrove estuary.
  - 757 Ria-Lake Tapajós: this is `tapajos-river`.
- **Web search** (verbatim):
  `Amazon floodplain lake OR várzea OR "Rio Negro" OR Xingu OR "Lago Catalão" OR "Curuai" Ecopath OR "food web model" OR "trophic network" fish diet matrix functional groups`
  - **Lima M.A.L. et al. 2020, *Ecological Indicators*:** Madeira River Ecopath models before and after damming. The PDF is on ppbio.inpa.gov.br, which is blocked by the allowlist.
  - The Tapajós EwE, which is ledgered.
  - Diet and isotope studies:
    - lago do Rei diets;
    - isotope work on 19 lower-Amazon lakes (isotope only, so rejected);
    - a Juruá seasonal-web study;
    - Jardine et al. 2025 (*Freshwater Biology*, isotopes).
  - The Colombian Amazon lake web, which is already `yahuarcaca-lake`.
- **Crossref:** a lookup for the Lima et al. 2020 DOI did not resolve. Volume, pages and DOI are to be confirmed.

## Tier 2

### caete-mangrove-estuary-ecopath — Tier 2 (score 11)
- **Source:** Wolff M., Koch V., Isaac V. 2000. A trophic flow model of the Caeté mangrove estuary (North Brazil) with
  considerations for the sustainable use of its resources. *Estuarine, Coastal and Shelf Science* 50. The title, volume and pages are from memory and the EcoBase record, which is truncated; confirm them.
- **Data:** EcoBase **189**.
- **Read:**
  - **19 groups and 74 diet links**. Diet plus import equals 1 for every consumer.
  - **Groups:** mangroves, land (mangrove) crabs, fiddler crabs, wood borers, insects, predatory crabs and snails, shrimps, fish groups by size and feeding mode, birds, mammals, zooplankton, phytoplankton/microphytobenthos and detritus.
- **Story:** Amazon-coast mangroves. The mangrove crab (*Ucides*) processes leaf litter, which fuels the estuarine fishery.
- **Scores:** data 3 · story 2 · geography 1 (estuary) · cost 3 · recognition 2 = **11**.

## Appendix
- **madeira-river-dam-ewe** (local-retry): Lima M.A.L. et al. 2020, *Ecological Indicators*. Madeira River Ecopath models before and after the Santo Antônio / Jirau dams. The study reports that almost half of the direct trophic links changed sign. Group count and diet table not seen.
  - Provisional score: data 1 · story 3 · geo 2 · cost 2 · rec 2 = **10**.

## Local retry
- `https://ppbio.inpa.gov.br/sites/default/files/Lima_M_A_L_et_al_2020_Ecological_Indicators.pdf`: check the group count and the diet matrix, which may be in an appendix.

## Not found
- Lago Catalão and the central várzea lakes, the Rio Negro and the Xingu: no web matrix. The available studies are diets or isotopes only.
