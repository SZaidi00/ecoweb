# Lesser Antilles (Dominica, St Lucia, St Vincent, Grenada, Antigua, St Kitts, Barbados, Martinique, Guadeloupe, USVI) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `lesser-antilles` (P3)
**Verdict:**
- **Tier 2:** `lesser-antilles-pelagic-ecopath` (11).
- **Appendix:** `barbados-rocky-shore-web` (citability: "unpublished observations") and `grenada-generic-marine-ecopath` (not disseminated; size).
- **Rejected:** `guadeloupe-stream-isotope-web` (isotope plus literature diets).
- **Not found:** no island stream, mangrove or seagrass web was obtainable.

**Scope:** island streams, mangroves and seagrass.
- `st-martin-island` is in the ledger (inaccessible).
- `opitz-caribbean-reef` (Virgin Islands; EcoBase 324; GATEWAy "Caribbean Reef" PRVI, 247 nodes, "Opitz (1996)") is **blocked**, so it is not re-ledgered.
- `global-reef-fish-webs` (Pozas-Schacre; Web of Life FW_017_01 USVI) is blocked.

**Search box:** lat 11.8 to 18.6, lon −65 to −59.

## Sweep log
- **`geo.py 11.8 18.6 -65 -59 "Dominica,Lucia,Vincent,Grenada,Antigua,Kitts,Nevis,Barbados,Martinique,Guadeloupe,Montserrat,Virgin,Anguilla,Barbuda,Lesser Antilles"`:**
  - **Mangal:** 1516, western rocky shore, Barbados ("briand_1985", "Unpublished observations"), **22 nodes and 48 links**. Mangal 928 is a Brazilian false hit on "Santa Lucia".
  - **EcoBase:**
    - **459 Lesser Antilles pelagic** (Mohammed et al. 2008), 31 groups.
    - 460 Grenada (Mohammed 2003; 51 groups; not disseminated).
    - 324/166 Virgin Islands reef (Opitz; blocked row).
    - 24 Caribbean (29 groups; regional) and 28/29 Central Atlantic (ocean-scale).
  - **GATEWAy:** "Caribbean Reef" PRVI (Opitz 1996). The row is blocked.
  - **Web of Life:** FW_017_01 USVI (Pozas-Schacre; blocked row).
- **EcoBase 459 diet check** (proportion + import ≈ 1): no group off by more than 0.02.
- **Web search** (verbatim):
  `Dominica OR "St Lucia" OR Guadeloupe OR Martinique OR Grenada island stream OR mangrove OR seagrass food web trophic network diet OR Ecopath`
  → hits:
  - Coat et al. 2009, *Freshwater Biology*: a Guadeloupe river web from **stable isotopes plus literature diets**. Rejected under the isotope-only and literature-compiled precedents.
  - Off-row: Trinidad / Orinoco mangrove and Puerto Rico seascape isotope studies.
  - No Ecopath for any island.

## Tier 2

### lesser-antilles-pelagic-ecopath — Tier 2 (score 11)
- **Source:** Mohammed E., Vasconcellos M., Mackinson S., Fanning P., Heileman S., Carocci F. 2008. *A trophic model of the Lesser Antilles pelagic ecosystem.* In *Scientific basis for ecosystem-based management in the Lesser Antilles including interactions with marine mammals and other top predators*, FAO FI:GCP/RLA/140/JPN Technical Document. EcoBase **459** (2001).
- **Read:** **31 groups and 264 links**, diets clean.
  - Fish: flyingfish, dolphinfish, wahoo, yellowfin, skipjack, bigeye, blackfin and albacore tunas, billfishes, swordfish, pelagic sharks, coastal predators, mackerels.
  - Turtles and mammals: leatherback and other turtles, baleen whales, killer whales, deep-diving whales, shallow-diving cetaceans.
  - Also: seabirds, squids, mesopelagics, zooplankton, phytoplankton, detritus.
- **Story:** the eastern Caribbean flyingfish–dolphinfish pelagic fishery, with whales and leatherbacks.
- **Scores:** data 3 · story 3 · geography 1 · cost 3 · recognition 1 = **11**.

## Appendix
- **barbados-rocky-shore-web** (citability):
  - **Source:** Mangal 1516, "Food web structure of a western rocky shore, Barbados (Unpublished observations)", dataset `briand_1985`. No reference record or DOI.
  - **Read:** 22 nodes and 48 links: *Grapsus*, *Echinometra lucunter*, *Acanthopleura* chiton, *Fissurella*, *Acmaea*, *Tetraclita*, *Purpura*, *Nodolittorina*, *Spirobranchus*, sponges, bryozoans, coralline and green algae, reef fishes.
  - **Status:** citable only as a Briand (1985) compilation record (to confirm). Held for citability.
  - **Provisional score:** data 2 · story 1 · geo 1 · cost 3 · rec 1 = **8**.
- **grenada-generic-marine-ecopath:** EcoBase 460 (Mohammed 2003), 51 groups, not disseminated. Size and access.

## Rejected
- **guadeloupe-stream-isotope-web:** Coat et al. 2009, *Freshw. Biol.* Isotopes plus literature diets.
