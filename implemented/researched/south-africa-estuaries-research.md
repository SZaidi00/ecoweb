# South Africa — estuaries & KwaZulu-Natal / Eastern Cape coast — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `south-africa-estuaries` (P3)
**Verdict:**
- **Tier 2:** `kzn-bight-thukela-ecopath` (10) and `knysna-estuary-web` (9).
- **Appendix (access; local-retry):** `swartkops-kromme-estuary-networks`, `kromme-estuary-energy-flow`, `umdloti-umlalazi-snapshot-networks`.

**Scope:** St Lucia (iSimangaliso), Kariega, Swartkops, Knysna, Kowie and the South African kelp beds. `southern-benguela` and `northern-benguela` are already built. `cape-sandy-beach-web` is already ledgered under `south-africa-fynbos-karoo`. Knysna was a lead forwarded to this row.
**Search box:** lat −35 to −26, lon 17 to 33.

## Sweep log
- **`geo.py -35 -26 17 33 "Knysna,Swartkops,Kariega,St Lucia,Kowie,Durban,kelp,Agulhas,Natal,Cape,Benguela,South Africa,Algoa,False Bay"`:**
  - **Mangal:**
    - 924, Knysna estuary (Day 1967).
    - 931, coastal dune-forest frugivory (Frost 1980). Rejected: frugivory only.
    - 1521, Cape sandy beach. Already ledgered.
  - **EcoBase:** only Benguela models, which are already built, and Maputo Bay 248 (10 groups, which belongs to `mozambique-coast`).
    - A regex over the EcoBase index for Swartkops, Kromme, Sundays, Kariega, Knysna, Lucia, Mhlathuze, Durban, KwaZulu, Natal, Agulhas, Algoa, Eastern Cape, Kowie, Bot River and Palmiet returned **nothing**.
  - **Web of Life, GATEWAy:** nothing.
- **Web search** (verbatim):
  `South African estuary food web network analysis Swartkops Kromme Sundays Mngazi Ecopath trophic model`
  → Gerber, MacKay & Scharler 2024 (uMdloti and uMlalazi snapshot networks); a Rhodes repository thesis on Eastern Cape estuary food webs (isotope, not opened); Heymans & Baird 1995 (Kromme) in a reference list; nothing for Mngazi.
- **Crossref:** confirmed
  - Baird & Ulanowicz 1993, *MEPS* 99:221–237, DOI 10.3354/meps099221;
  - Heymans & Baird 1995, *ECSS* 41:39–59, DOI 10.1006/ecss.1995.0052;
  - Heymans & McLachlan 1996, *ECSS* 43:485–505, DOI 10.1006/ecss.1996.0083 (a beach/surf-zone network, not opened);
  - Gerber, MacKay & Scharler 2024, *Environ. Dev.* 52:101090, DOI 10.1016/j.envdev.2024.101090 (CC BY 4.0);
  - Scharler & Ayers 2019, *PLOS ONE* 14:e0210295, DOI 10.1371/journal.pone.0210295 (CC BY 4.0).
- **Blocked hosts** (proxy 403): `www.int-res.com` (the MEPS PDF) and `pure.iiasa.ac.at` (the Gerber et al. 2024 PDF). Both are marked local-retry; see below.
- **Kelp beds:** nothing in any database; no web search was spent on them this pass.

## Tier 2

### kzn-bight-thukela-ecopath — Tier 2 (score 10)
- **Source:** Scharler U.M., Ayers M.J. 2019. Stoichiometric multitrophic networks reveal significance of land-sea
  interaction to ecosystem function in a subtropical nutrient-poor bight, South Africa. *PLOS ONE* 14:e0210295.
  DOI 10.1371/journal.pone.0210295. CC BY 4.0.
- **Read:**
  - **S2 Table** gives 32 groups: 29 living plus suspended POM, sediment POM and DOM.
    - Producers: diatoms, flagellates.
    - Microbes and zooplankton: bacteria, heterotrophic microplankton, small, medium and large copepods, other large zooplankton.
    - Benthos: small macrobenthos, large suspension feeders, echinoderms, molluscs, prawn and shrimp, large crustaceans.
    - Cephalopods: cuttlefish, other cephalopods.
    - Fish: flatfish, gurnard, lizardfish, other benthic carnivorous fish, red tjor-tjor, pinky, other benthopelagic fish, small pelagics, large pelagics.
    - Elasmobranchs: skates and rays, small benthic sharks, large sharks.
    - Cetaceans.
  - **S3 Table** is the full diet matrix: prey 1–32 plus import, against predators 3–29. It has **197 living-prey links**.
    - Column sums are 1.000 ± 0.002 for every predator except large sharks (col 28).
    - Col 28 gives two values per cell (presumably two sub-systems or seasons; to confirm). Its sums are 0.977 and 0.993, and its import cell is printed "00246". Resolve both at curation.
  - The paper builds Durban Eddy, Thukela Mouth and Richards Bay sub-system networks (C, N, P) from the 2010 ACEP II cruises.
- **Aggregation:** 29 → about 20–22 by merging copepod size classes and some fish groups. Easy.
- **Story:** the Thukela River feeds a nutrient-poor subtropical bight. Large sharks and cetaceans sit at the top, and the study came out of the African Coelacanth Ecosystem Programme.
- **Scores:** data 3 · story 2 · geography 1 (marine shelf) · cost 2 (resolve the col-28 dual values) · recognition 2 = **10**.

### knysna-estuary-web — Tier 2 (score 9)
- **Source:** Day J.H. 1967. The biology of Knysna estuary, South Africa. Pp. 397–407 (web from p. 406) in Lauff G.H. (ed.)
  *Estuaries*. AAAS Publication 83, Washington DC. Mangal network 924 (dataset 57, ref 36).
- **Read (Mangal API):** **15 nodes and 26 links** (predation and herbivory). Nodes: *Hyporhamphus* (printed "Hyporhampus"), *Mugil*,
  *Upogebia*, *Solen*, *Arenicola*, *Hymenosoma*, *Johnius*, *Lithognathus*, *Rhabdosargus*, "Hypacanthus"
  (likely *Lichia*/*Hypacanthus amia*; to confirm), "Lamya" (spelled as in Mangal; identity to confirm), detritus,
  zooplankton, phytoplankton, attached plants.
- **Size:** 15 nodes is exactly at the gate, so use it raw with no aggregation. It is binary.
- **Story:** a classic warm-temperate estuarine web built on eelgrass, prawn beds and mullet. It is the forwarded Knysna lead.
- **Scores:** data 2 · story 1 · geography 1 (estuary) · cost 3 · recognition 2 (classic Cohen-collection web) = **9**.

## Appendix
- **swartkops-kromme-estuary-networks** (local-retry, `www.int-res.com`):
  - **Source:** Baird D., Ulanowicz R.E. 1993. Comparative study on the trophic structure, cycling and ecosystem properties of four tidal estuaries. *MEPS* 99:221–237. Covers the Swartkops and Kromme with Ythan and Chesapeake.
  - **Status:** older MEPS PDFs are normally free (assumed, not checked here). The compartment count and the flow table were not seen.
  - **Provisional score:** data 1 · story 2 · geo 1 · cost 2 · rec 2 = **8**. Held in the appendix until the source is seen.
- **kromme-estuary-energy-flow** (access; Elsevier):
  - **Source:** Heymans J.J., Baird D. 1995. Energy flow in the Kromme estuarine ecosystem, St Francis Bay, South Africa. *ECSS* 41:39–59.
  - **Status:** not seen.
- **umdloti-umlalazi-snapshot-networks** (local-retry, `pure.iiasa.ac.at`):
  - **Source:** Gerber G., MacKay F., Scharler U.M. 2024. Ecological networks reveal important taxa for ecosystem function in two subtropical South African estuaries. *Environ. Dev.* 52:101090. CC BY 4.0.
  - **Status:** seasonal snapshot ENA networks for a temporarily closed estuary and a permanently open one. Group counts and diet tables were not seen.
  - **Provisional score:** data 2 · story 2 · geo 1 · cost 2 · rec 1 = **8**.

- **algoa-bay-ecopath** (addendum from the `mozambique-coast` sweep; local-retry, `open.uct.ac.za`):
  - **Lead:** a University of Cape Town thesis that builds mass-balanced Ecopath models of Algoa Bay (Eastern Cape).
  - **Not confirmed:** author, year, group count and diet table. The web search snippet only said the thesis built Algoa Bay Ecopath models.
  - **Score:** none yet. Held in the appendix (access).

## Rejected
- **Mangal 931**, dune-forest fruit–frugivore network (Frost 1980). Frugivory only, so it fails the trophic-structure gate.

## Local retry
- `https://open.uct.ac.za/bitstreams/dac73235-f2d9-48ad-8fbd-d22989f759b3/download` and `https://open.uct.ac.za/bitstreams/dc713503-b56e-483e-a93e-23df6bd6efe6/download`: UCT theses from the mozambique-coast search. One is the Algoa Bay Ecopath thesis and one the Sofala Bank shrimp thesis; which is which is not known. Read the Algoa Bay group list and diet matrix.
- `https://www.int-res.com/articles/meps/99/m099p221.pdf`: Baird & Ulanowicz 1993. Read the Swartkops and Kromme compartment lists and the flow/diet tables.
- `https://pure.iiasa.ac.at/20088/1/1-s2.0-S2211464524001283-main.pdf`: Gerber et al. 2024. Check the group counts and whether the diet matrices are in the supplement.
