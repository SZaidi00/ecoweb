# Second pass in Dutch — Stage 1 sweep

**Researched:** 2026-12-22 · **Branch:** `feat/check-languages` (adds to the earlier, mostly English sweeps; no earlier file is edited)
**Verdict:** **Tier 2:** `markermeer-ecopath` (11).

## Sweep log
- **Web search** (verbatim, standard mode; the engine does not honour `OR` or quotation marks strictly):
  - `voedselweb OR voedselnet matrix prooi predator soorten Waddenzee OR IJsselmeer OR duinen OR Schelde Ecopath rapport`
- Leads were compared with the ledger, then opened where the host answered.

## Tier 2
- **markermeer-ecopath (11):**
  - **Source:** de Haan M., Schoffelen N., Teurlincx S., de Senerpont Domis L.N. 2019. *Voedselweb en productiviteit van het Markermeer.* HaskoningDHV report BG2580 for Rijkswaterstaat. `https://open.rijkswaterstaat.nl/publish/pages/183719/1_bg2580_markermeer_productiviteit_f2.pdf`.
  - **Place:** Markermeer, a large shallow lake in the Netherlands, cut off from the IJsselmeer by a dike.
  - **Read:** Table 6-1 lists every feeding flow for **two periods, the 1980s and the present: 19 nodes, 29 links** (27 of them in the 1980s). What birds eat in mussels fell from about 23 to 1.6 g/m²/year, and what plankton-eating fish eat fell from about 18 to 4.
  - **Caveats:** nodes are broad guilds (such as "fish-eating fish"), though Table 5-1 assigns named fish to them. Fish-eating birds are split into three nodes by feeding depth; merging them leaves 17. Page footers say "Vertrouwelijk" (confidential), but Rijkswaterstaat published the report itself on its open-government site.
  - **Scores:** data 2 · story 3 · geo 2 · cost 2 · rec 2 = **11**. Accessibility: assumed.

## Extra source for a row already in the ledger
- **`ijsselmeer-ecopath`** (appendix, matrix access): the 2021 follow-up report on the IJsselmeer and Markermeer (`.../10_voedselweb_ecopath_berekeningen_ijsselmeer_markermeer_bh5816_final_1.pdf`) updates input data and fish feeding classes but prints no diet matrix. The row stays in the appendix.

## Not found
- Nothing new for the Wadden Sea, dunes or Scheldt.

## Translation notes for verification
*General rule: ECOSYSTEMS.md Section 4, step 3. Tick these off at verification; nothing here is verified yet.*

**`markermeer-ecopath`** (source in Dutch)
- The source models **groups, not species**. Names below say who is inside each group; do not split a group into species, since no separate diet is given.

| Term in source | English group | Who the report puts in it |
|---|---|---|
| Visetende vis | Fish-eating fish | pike-perch (snoekbaars, 90%), perch (baars, 33%), eel (aal, 33%) |
| Benthivore vis | Bottom-feeding fish | flounder (bot, 100%), ruffe (pos, 100%), bream (brasem, 67%), roach (blankvoorn), perch and eel (33% each) |
| Planktivore vis | Plankton-eating fish | smelt (spiering, 100%), roach (67%), bream, perch and eel (33% each), pike-perch (10%) |
| Benthivore vogels | Mussel- and bottom-feeding ducks | goldeneye (brilduiker), tufted duck (kuifeend), pochard (tafeleend), scaup (topper) |
| Herbivore vogels | Plant-eating birds | mute swan (knobbelzwaan), coot (meerkoet); geese excluded |
| Visetende vogels (heel) | Birds fishing at all depths | cormorant (aalscholver), great crested grebe (fuut) |
| Visetende vogels (boven) | Birds fishing in the top 1–2 m | goosander (grote zaagbek), red-breasted merganser (middelste zaagbek), smew (nonnetje) |
| Visetende vogels (top) | Birds fishing at the surface | gulls, common tern (visdief), black tern (zwarte stern) |
| Mosselen | Freshwater mussels | zebra mussel (driehoeksmossel) in the 1980s, now mostly quagga mussel |
| Kranswieren / Fonteinkruiden | Stoneworts / Pondweeds | |
| Draadwieren / Overige waterplanten | Thread algae / Other water plants | |
| Groenalgen / Diatomeeën / Cyanobacteriën | Green algae / Diatoms / Cyanobacteria | |

- **Traps:** "boven" (upper layer) and "top" (surface) are different groups. "Mosselen" are freshwater mussels, not sea mussels. "Zaagbek" and "nonnetje" are ducks.
- The fish shares come from Table 5-1, which is an **image** (p. 31), so read them by eye again at verification.
- The report uses Dutch common names for the fish and birds; the English names above are ours. Add scientific names from a species database and mark them "added by us".
- The round goby (zwartbekgrondel) is discussed but **left out** of the model. Do not add it.
