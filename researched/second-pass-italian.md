# Second pass in Italian — Stage 1 sweep

**Researched:** 2026-12-22 · **Branch:** `feat/check-languages` (adds to the earlier, mostly English sweeps; no earlier file is edited)
**Verdict:** **Tier 1:** `lake-garda-ecopath` (13).

## Sweep log
- **Web search** (verbatim, standard mode; the engine does not honour `OR` or quotation marks strictly):
  - `"rete trofica" matrice preda-predatore lago OR laguna OR grotta OR macchia mediterranea tesi specie Ecopath`
- Leads were compared with the ledger, then opened where the host answered.

## Tier 1
- **lake-garda-ecopath (13):**
  - **Source:** Carlucci L. 2019/2020. *A food web model of Lake Garda as a management tool within the context of climate changes.* Master's thesis, Università Ca' Foscari Venezia. `https://unitesi.unive.it/handle/20.500.14247/13725` (open PDF; the thesis text is in English).
  - **Place:** Lake Garda, northern Italy, the largest of the deep lakes south of the Alps.
  - **Read:** Table 3 is a full diet matrix. **22 groups, 98 links**; all 18 consumer columns sum to 1.
  - **Nodes:** mostly real species, such as pike, perch, rudd, bleak, whitefish, agone and the endemic carpione (*Salmo carpio*), then gammarids, *Asellus*, midge larvae, water fleas, copepods, rotifers, cyanobacteria, algae and detritus.
  - **Caveats:** pike, perch, rudd and bleak are split into adult and juvenile, which may need merging (22 → 18). Diets come from published stomach-content work, partly from other lakes (one source is Lake Balaton). No birds.
  - **Scores:** data 3 · story 2 (a warming lake and a fish found nowhere else) · geo 2 · cost 3 · rec 3 = **13**. Accessibility: assumed.
  - The Italy and Alpine sweeps had seen this thesis only as a search hit and left it unscored.

## Extra source for a row already in the ledger
- **`venice-lagoon-ecopath`** (appendix, access): Luchetta A., master's thesis, Università di Padova (waterbirds in Venice Lagoon, 2000–2019), describes a different, larger model of about 41 groups. Table 13 shows only **part** of the diet matrix (predators 14–39), as a small image. The row stays in the appendix.

## Not buildable
- **Strait of Sicily** (Forastiere M., Università di Padova): 72 groups, marine, focused on sharks and rays.
- **Orbetello:** already rejected (12 groups). **Comacchio** before and after eutrophication: a search hit only; no article or matrix located.
- Nothing for caves or macchia.

## Translation notes for verification
*General rule: ECOSYSTEMS.md Section 4, step 3. Tick these off at verification; nothing here is verified yet.*

**`lake-garda-ecopath`** (thesis text and table in English)
- Little to translate: nodes already carry scientific names. Local names used in Italian sources: *carpione* = *Salmo carpio*, *agone* = *Alosa agone*. "Carpione" is a trout relative, not a carp.
- The bleak is printed both as *Alburnus arborella* and *Alburnus alborella*. Record both and confirm the accepted name.
- "Carn. Cladocera" = predatory water fleas (*Bythotrephes*, *Leptodora*); "Herb. Cladocera" = grazing water fleas (*Daphnia* and others). Keep them separate.
- Confirm the English names for *Coregonus lavaretus* (whitefish) and *Echinogammarus stammeri* (a freshwater shrimp).
