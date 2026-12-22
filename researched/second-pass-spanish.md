# Second pass in Spanish — Stage 1 sweep

**Researched:** 2026-12-22 · **Branch:** `feat/check-languages` (adds to the earlier, mostly English sweeps; no earlier file is edited)
**Verdict:** **Tier 2:** `cienaga-grande-santa-marta-ecopath` (11). Two appendix rows. One blocked terrestrial lead (Pedregal scrub, Mexico City) is worth a local retry.

## Sweep log
- **Web search** (verbatim, standard mode; the engine does not honour `OR` or quotation marks strictly):
  - `"red trófica" matorral OR páramo OR bosque matriz de interacciones depredador-presa tesis especies vertebrados artrópodos`
  - `modelo trófico Ecopath laguna OR embalse OR ciénaga tesis "matriz de dietas" grupos funcionales Colombia OR Venezuela OR Nicaragua OR Cuba`
  - `"trama trófica" OR "red trófica" lago OR río OR humedal Bolivia OR Paraguay OR Chile OR Argentina contenido estomacal matriz trófica tesis Ecopath`
  - `modelo trófico manglar OR "pastos marinos" OR arrecife Ecopath tesis Cuba OR "República Dominicana" OR Honduras OR Guatemala OR "El Salvador" matriz de dieta`
  - `"red trófica" Pedregal OR Doñana OR "Sierra Nevada" OR "bosque seco" OR "bosque esclerófilo" matriz trófica vertebrados tesis conectancia eslabones especies`
  - `modelo Ecopath lago Titicaca OR "lago Poopó" OR Xolotlán OR Cocibolca OR Atitlán OR Izabal OR Yojoa "grupos funcionales" dieta peces red trófica`
  - `"matriz de dietas" OR "matriz depredador-presa" Ecopath tesis laguna OR río OR embalse OR lago agua dulce México OR Perú OR Ecuador OR Venezuela grupos funcionales aves peces`
  - `"cadena alimentaria" OR "trama alimentaria" OR "relaciones tróficas" desierto OR selva OR páramo OR pastizal vertebrados invertebrados matriz presa depredador comunidad tesis "red alimentaria"`
- Leads were compared with the ledger, then opened where the host answered.

## Tier 2
- **cienaga-grande-santa-marta-ecopath (11):**
  - **Source:** Ramírez Nieto L.V. 2020. *Incidencia de la pesca artesanal en el estado de la red trófica de la Ciénaga Grande de Santa Marta, Caribe colombiano.* Undergraduate thesis, Universidad de Bogotá Jorge Tadeo Lozano. PDF at `expeditiorepositorio.utadeo.edu.co/server/api/core/bitstreams/89c8d764-994c-490b-b6e0-637051d49b53/content`.
  - **Place:** Ciénaga Grande de Santa Marta, a mangrove lagoon on the Caribbean coast of Colombia.
  - **Read:** Tables 6 and 7 are full predator/prey matrices for 2001–2005 and 2015–2019. **26 groups, 117 links in each period**; all 23 consumer columns sum to 1.
  - **Caveats:** nodes are mostly fish families. The links barely change between periods; mainly the weights do. Birds and crocodiles are not included. The caption of Table 7 in the list of tables repeats the 2001–2005 dates, but the table itself says 2015–2019.
  - **Scores:** data 3 · story 2 (artisanal fishing across two periods) · geo 1 (estuary) · cost 3 · rec 2 = **11**. Accessibility: assumed.

## Appendix
- **jalisco-colima-shelf-ecopath:** Galván Piña V.H. 2005, doctoral thesis, CICIMAR-IPN (`repositoriodigital.ipn.mx`, 123456789/14314). Full diet matrix (Table 6), 38 groups, built largely from stomach-content studies. Appendix: size and marine saturation.
- **pedregal-muhlenbergia-arthropod-web:** Blanco Becerril M.A. 2009, UNAM thesis. Arthropods on the grass *Muhlenbergia robusta* in the Pedregal de San Ángel reserve, Mexico City. Search results describe 154 arthropod species, five trophic levels, connectance 0.11 and the scorpion *Vejovis mexicanus* as the only top predator. **Not opened.** Appendix: access and size, local-retry.

## Extra sources for rows already in the ledger
- **`laguna-alvarado`** (appendix, matrix access): Cruz Escalona V.H. 2005, doctoral thesis, CICIMAR-IPN (`repositoriodigital.ipn.mx`, 123456789/14312) prints a diet matrix in Annex 2 (pp. 125–133). It is a **joined lagoon + shelf model with more than 60 groups**, so it does not by itself give the 47-group lagoon matrix.
- **`gulf-of-salamanca`** (appendix, marine saturation): Ortiz Oyola D.S. 2017, Universidad Jorge Tadeo Lozano, prints starting and balanced matrices for a 2013 model (19 groups plus imports, Tables 4–5).
- **`celestun-lagoon`:** Abascal Monroy I.M. 2018 (CICIMAR-IPN) reprints its flow matrix. Nothing new.

## Not found
- No matrix for páramo, dry forest, sclerophyll forest, Doñana or Sierra Nevada, and no Ecopath for Titicaca, Poopó, the Nicaraguan or Guatemalan lakes, Cuba or Paraguay.

## Local retry
- **Pedregal arthropods:** `https://ru.dgb.unam.mx/jspui/bitstream/20.500.14330/TES01000639989/3/0639989_A1.pdf`; the host reset or closed every connection from this container. Look for a species × species table.
- **Lake Huayamilpas (Mexico City) Ecopath thesis:** `https://ru.dgb.unam.mx/jspui/bitstream/20.500.14330/TES01000310895/3/0310895.pdf`; same fault. The search snippet lists a prey/predator matrix; the number of groups is unknown.

## Translation notes for verification
*General rule: ECOSYSTEMS.md Section 4, step 3. Tick these off at verification; nothing here is verified yet.*

**`cienaga-grande-santa-marta-ecopath`** (source in Spanish; numbers use decimal commas)
- **Use Table 2 of the thesis as the key.** It gives a representative scientific name for the fish groups, crabs and shrimps. It gives none for molluscs, other invertebrates, zooplankton, macrophytes, phytoplankton or detritus.

| Term in source | Scientific name (from the source) | Suggested English name | Check |
|---|---|---|---|
| Lisas (Mugilidae) | *Mugil incilis* | Mullets | |
| Macabí, tarpones (Elopidae) | *Elops smithi* | Ladyfish | "Tarpones" here is not the tarpon; that is group 6 |
| Sábalos (Megalopidae) | *Megalops atlanticus* | Tarpon | "Sábalo" means other fish in other countries |
| Chivos (Ariidae) | *Cathorops mapale* | Sea catfishes | Literally "goats" |
| Mojarras (Gerreidae) | *Eugerres plumieri* | Mojarras | In some countries "mojarra" also means cichlids, a separate group here |
| Cíclidos (Cichlidae) | *Oreochromis niloticus* | Cichlids | The representative species is the introduced Nile tilapia |
| Mocholo (Erythrinidae) | *Hoplias malabaricus* | Trahira | |
| Bocachicos (Prochilodontidae) | *Prochilodus magdalenae* | Bocachico | |
| Cuatro ojos (Anostomidae) | *Leporinus muyscorum* | A headstander fish | Literally "four eyes"; not the four-eyed fish (*Anableps*) |
| Viejitas y Doradas | *Cyphocharax magdalenae* | Toothless characins | Which fish "Doradas" means is not stated; not the dorado |
| Cachamas (Serrasalmidae) | *Colossoma macropomum* | Tambaqui | Confirm whether native or farmed here |
| Ratona, mayupa (Sternopygidae) | *Sternopygus macrurus* | Knifefish | |
| Sables (Trichiuridae) | *Trichiurus lepturus* | Cutlassfish | Printed "Thrichiuridae" |
| Jaibas (Portunidae) | *Callinectes bocourti* | Swimming crabs | |

- **Possible slips in the source:** Table 2 lists *Loricaria* (a freshwater catfish) under Sciaenidae (drums). Record it as printed and note the doubt.
- English names above are suggestions; confirm them against a species database.

**`pedregal-muhlenbergia-arthropod-web`** (if retrieved): many nodes may be morphospecies or families. Keep the thesis codes, and check whether *Vejovis mexicanus* is still the accepted name.
