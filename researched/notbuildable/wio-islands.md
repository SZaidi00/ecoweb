# Western Indian Ocean islands (Mauritius, Seychelles, Réunion, Mayotte, Comoros, Chagos) — Stage 1 sweep: not buildable

**Researched:** 2026-12-21 · **Part D row:** `wio-islands` (P3)
**Verdict:** **not buildable.**
- No Tier 1/2 candidate was found.
- No new ledger rows were added. `caffee-wio-reef` is already in the ledger as appendix from the coral sweep.

**Scope:** island lagoons, the Aldabra terrestrial web and the Mayotte lagoon.
**Search box:** lat −22 to −4, lon 43 to 73.

## Sweep log
- **`geo.py -22 -4 43 73 "Mauritius,Seychelles,Aldabra,Reunion,Réunion,Mayotte,Comoros,Chagos,Rodrigues,Mahé"`:**
  - **Mangal:**
    - 934 Île aux Aigrettes, plus Kaiser-Bunbury et al. 2010 (Mauritius, 24 networks) and 2014 (Mahé, 48 networks). All are pollination networks; mutualism only, so they fail the trophic gate.
    - 1453, *Nepenthes pervillei* inquiline web (Seychelles, Beaver 1985): **6 nodes**, below 15.
    - 1452 (Madagascar *Nepenthes*), already rejected.
  - **EcoBase:** nothing. A regex over the EcoBase index (391 models) for Mauriti, Seychell, Reunion, Mayotte, Comor, Chagos, Rodrigues, Aldabra, Madagascar, Mascarene, Western Indian and Saya de Malha returned **no model**.
  - **Web of Life, GATEWAy:** nothing.
- **Web search** (verbatim):
  `Ecopath OR "food web" model Mayotte lagoon OR Réunion reef OR Mauritius lagoon OR Seychelles OR Chagos trophic network diet matrix`
  → no lagoon or reef model for these islands. Hits:
  - Chkili et al. 2025: a Mayotte lagoon planktonic ENA, **OOS 2025 conference abstract only**. Not citable as a web; re-check later for a full paper.
  - An Îles Éparses / Mayotte zooplankton isotope study: isotope-only, so rejected under precedent.
  - Bozec 2004, *Aquat. Living Resour.* 17:151–162: Uvea atoll (New Caledonia) Ecopath, outside this row. **Forwarded to `melanesia-west-polynesia`.**
  - IOTC-2024-WPEB20AS-23: a tropical Indian Ocean pelagic Ecopath (tuna fleets, including Mayotte, Mauritius and Seychelles). **Forwarded to `high-seas-pelagic`.**
- **Aldabra terrestrial web:** no database hit, and the search did not surface one.

## Rejected (not ledgered)
- **Seychelles *Nepenthes pervillei* web:** Mangal 1453, 6 nodes.
- **Mauritius and Seychelles pollination networks:** mutualism only.
