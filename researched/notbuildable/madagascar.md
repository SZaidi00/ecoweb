# Madagascar — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `madagascar` (REGION-CANDIDATES.md, Africa, P1)
**Verdict:** NOT BUILDABLE as swept. No new Tier 1 or Tier 2 candidate. The only whole-community Malagasy web (Tulear
reef) is already in the ledger, under `global-reef-fish-webs`.

**Scope:** the spiny forest, the eastern rainforest (Ranomafana), Lake Alaotra and the other highland and western lakes,
the Toliara reefs, and the mangroves. Search box: lat −26 to −11.5, lon 43 to 51.

## Sweep log
- **Web of Life** (box) → **FW_017_03 "Tulear bay, Madagascar"** (Pozas-Schacre et al. 2021, the global coral-reef
  food webs). This is one of the six regions of the existing ledger rows `global-reef-fish-webs` (Tier 2, implemented
  research) and `global-reef-fish-webs (blocked)`. **Not re-ledgered.**
- **Mangal** (box, plus keywords madagas, toliara, tulear, alaotra, ranomafana, ankarafantsika, mahajanga, betsiboka) →
  **network 1452** (dataset 87, Beaver 1985, *The food web structure of N. madagascariensis*; a *Nepenthes* pitcher-plant
  inquiline web).
  - Opened via `/node?network_id=1452` and `/interaction?network_id=1452`: **12 nodes, 26 links.**
  - Nodes: four *Uranotaenia* mosquitoes, a chloropid, *Theridion* spider, *Creutzeria* mite, live insects, recently
    drowned insects, older debris, bacteria and protozoa.
- **GATEWAy, EcoBase** → 0. No Malagasy Ecopath model in the 391-model list.
- **Web search** (verbatim):
  - `Madagascar "food web" OR Ecopath trophic model Toliara reef OR Alaotra OR mangrove OR "spiny forest" OR
    Ranomafana` →
    - Toliara reef-fish trophic niches (Ravelohasina et al. 2024; ORBi request-copy only);
    - fishing down the food web at Morondava (*Front. Mar. Sci.* 2022, 10.3389/fmars.2022.884083);
    - humpback and bottlenose dolphin isotope diets (NW Madagascar);
    - Belo-sur-Mer mangrove ecosystem services.
    - No Malagasy Ecopath model.
  - `Madagascar lake Alaotra OR Itasy OR Kinkony fish diet trophic structure OR Madagascar forest invertebrate food web
    network lemur predator` →
    - eight-species apogonid feeding ecology, Toliara (*Zool. Stud.* 56:10);
    - an SW Madagascar elasmobranch isotope study;
    - non-Malagasy lake analogues.
    - Nothing for Alaotra, Itasy, Kinkony or the forests.

## Leads screened and rejected
- **Nepenthes madagascariensis pitcher web** (Mangal 1452; Beaver 1985). **12 nodes, below the 15-node gate.**
  **Rejected (12 < 15).**
- **Toliara reef fish diets** (two-species and eight-apogonid studies); **SW elasmobranch isotopes**; **dolphin isotope
  diets.** Single-guild partial subwebs, all marine (saturated). **Rejected (partial subweb).**
- **Morondava fishing-down analysis:** catch mean-trophic-level series; no links. **Rejected (no web).**
- **Belo-sur-Mer mangroves:** ecosystem services only. **Rejected (no web).**
- **Alaotra and the highland lakes; spiny forest; Ranomafana:** no web, composite or diet matrix found. **No lead.**

## Note
- The Tulear reef web is in hand through the `global-reef-fish-webs` blocked row (Zenodo 5341340). If that row is
  revived, it should be scoped per region. A Tulear-only web would carry the Madagascar geography story; that is a
  decision for the blocked row, not a new candidate here.
