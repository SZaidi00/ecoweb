# Caspian north & east (Kazakh, Turkmen, Russian Caspian) — Stage 1 sweep: not buildable

**Researched:** 2026-12-21 · **Part D row:** `caspian-north-east` (P3)
**Verdict:** **not buildable.**
- No Tier 1/2 candidate was found.
- No new ledger rows were added. Both Caspian sources found are already ledgered: `caspian-loop-analysis` and `iranian-caspian-ecopath`.

**Scope:** the Northern Caspian, the Volga delta and Kara-Bogaz-Gol. The Iranian and Azerbaijani shores are already handled.
**Search box:** lat 36 to 48, lon 46 to 56.

## Sweep log
- **`geo.py 36 48 46 56 "Caspian,Volga,Kazakh,Turkmen,Kara-Bogaz,Anzali,Gorgan"`:**
  - **Mangal:** only Hadfield 2014 flea–small-mammal parasite networks (1019 Guriev, 1050, 1058, 1062). Parasite-only, so they fail the trophic gate.
  - **EcoBase, Web of Life, GATEWAy:** nothing.
  - An earlier run of the same query with "Ural" in the keywords also pulled Kopelke 2007 sawfly–parasitoid webs from Europe. These are false keyword hits, outside the box and host–parasitoid.
- **Web search** (verbatim):
  `Northern Caspian Sea Ecopath OR "food web" model Volga delta trophic structure Mnemiopsis kilka seal diet matrix`
  → nothing for the Northern Caspian or the Volga delta. The only Caspian webs found are:
  - the 25-species southern Caspian (Iranian) Ecopath, from a PICES 2017 abstract via AGRIS. Already ledgered as `iranian-caspian-ecopath` (rejected).
  - the Marine Pollution Bulletin 2024 whole-Caspian kilka–sturgeon–seal model (University of Parma repository). This matches the already ledgered `caspian-loop-analysis` (MPB 200:116091, 11 compartments, appendix).
- **Kara-Bogaz-Gol:** a hypersaline gulf. No web was found.
