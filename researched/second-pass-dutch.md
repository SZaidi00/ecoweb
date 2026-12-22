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
