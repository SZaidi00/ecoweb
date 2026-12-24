# Greece, Cyprus, Malta — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `greece-cyprus-malta` (P2)
**Verdict:**
- **Tier 1:** `lake-trichonis-ecopath` (freshwater; open CC BY diet matrix read in full).
- **Tier 2:** four open EcoBase marine models: `cyprus-shelf-alien-ecopath`, `gulf-of-corinth-ecopath`,
  `pagasitikos-gulf-ecopath`, `thermaikos-gulf-ecopath`.
- Appendix: three (one local-retry).

Nothing was found for Prespa, Amvrakikos, the Evros delta, the Cyprus salt lakes or Malta.

**Scope:** the Prespa lakes, Amvrakikos Gulf, Evros delta and Cyprus salt lakes. The whole Aegean is already
ledgered (`aegean-sea-keramidas`). Search box: lat 34 to 42, lon 19 to 35.

## Sweep log
- **Web of Life, Mangal, GATEWAy** (box, plus keywords greece, aegean, ionian, crete, cyprus, malta, thermaikos, saronikos, amvrakikos, pagasitikos, prespa, messolonghi, evros, kalloni) → 0.
- **EcoBase** (box), dissemination true unless stated:
  - **746** Cyprus insular shelf (40);
  - **784** Gulf of Corinth (39);
  - **750** Pagasitikos (31);
  - **759** Thermaikos (33);
  - **495/778** North Aegean 2003/1993 (40);
  - 760 Aegean (already ledgered);
  - 474/475 Piroddi NE Ionian (withheld);
  - Black Sea and Marmara models belong to the Turkey/Black Sea rows.
- **Web search** (verbatim):
  `"food web" OR Ecopath "Prespa" OR "Amvrakikos" OR "Evros delta" OR "Larnaca Salt Lake" OR "Akrotiri" OR "Lake Pamvotis" OR "Lake Kastoria" OR Malta trophic model diet matrix Greece Cyprus`
  → results:
  - **Lake Trichonis** EwE (MDPI *Water* 2021);
  - **Lake Volvi** EwE (*Hydrobiologia* 2018);
  - the Cyprus shelf model;
  - the European EwE review;
  - nothing for the named wetlands or Malta.

## Candidates

### lake-trichonis-ecopath — Tier 1 (score 12)
- **Source:** Petriki O., Moutopoulos D.K., Tsagarakis K., Tsionki I., Papantoniou G., Mantzouni I., Barbieri R.,
  et al. 2021. Assessing the Fisheries and Ecosystem Structure of the Largest Greek Lake (Lake Trichonis). *Water*
  13(23):3329. DOI 10.3390/w13233329. **CC BY 4.0**. The article HTML was saved this session (sha256 ba168e3e…).
- **Matrix:** "Table A4. Diet composition matrix for the Lake Trichonis ecosystem, 2019" was parsed in full:
  **22 groups (19 consumers × 22 prey), 113 non-zero links**.
  - Every column sums to 1.000 including the printed "Inputs" (import) row.
  - Cormorants, pelicans and other birds import 75–85 %, and the eel imports 15 %.
- **Nodes (Table 1):**
  - birds: great cormorant, pelicans, other aquatic birds;
  - fish: piscivorous fish, omnivorous fish, European eel, big-scale sand smelt, Hellenic minnow roach, small benthic
    fish, Prussian carp, common carp, **Acheloos roach**, **Albanian barbel**, **Trichonis rudd**, Gobiidae,
    Mugilidae, introduced fish;
  - invertebrates: benthic invertebrates, zooplankton;
  - basal: phytoplankton, detritus, discards.
- **Story:** Greece's largest natural lake. It holds endemic fish (several found nowhere else) and is fished by an
  ageing artisanal fleet, with pelicans and cormorants at the top. The model is bottom-up controlled, with low-TL
  keystone species.
- **Scores:** data 3 · story 3 · geography 2 (Mediterranean freshwater lake; the freshwater biome has 4 built) · cost 3 · recognition 1 = **12**.

### cyprus-shelf-alien-ecopath — Tier 2 (score 11)
- **Source:** Michailidis N., Corrales X., Karachle P.K., Chartosia N., Katsanevakis S., Sfenthourakis S. 2019.
  Modelling the role of alien species and fisheries in an Eastern Mediterranean insular shelf ecosystem. *Ocean &
  Coastal Management*, DOI 10.1016/j.ocecoaman.2019.04.006. EcoBase **746** (XML sha256 8d7c75b9…).
- **Read:** **40 groups and 437 links**. All diets plus imports sum to 1.
- **Nodes:** alien lionfish, siganids, pufferfishes, cornetfish, barracudas, redcoat, mullids and small pelagics;
  native groups; **Mediterranean monk seal**, bottlenose dolphin, turtles, seabirds, sharks, rays, cephalopods,
  crustaceans, plankton, phytobenthos.
- **Story:** the Lessepsian invasion. Red Sea species arriving via Suez now make up a large share of the Cypriot shelf web.
- **Scores:** data 3 · story 3 · geography 1 (marine) · cost 2 (40 → ~22; the alien groups should stay distinct) · recognition 2 = **11**.

### gulf-of-corinth-ecopath — Tier 2 (score 10)
- **Source:** Raptis N., Papantoniou G., Raitsos D.E., Damalas D., Tsagarakis K. 2025. Ecopath modelling unravels the
  food web of the Gulf of Corinth, a deep Mediterranean important marine mammal area. *Deep-Sea Research* (Part I),
  DOI 10.1016/j.dsr.2025.104466. EcoBase **784** (sha256 1af92146…).
- **Read:** **39 groups and 457 links**. Sums OK.
- **Story:** a deep gulf with striped and common dolphins, bottlenose dolphins, mesopelagic fish (Mueller's pearlside), seals and turtles.
- **Scores:** data 3 · story 2 · geography 1 · cost 2 · recognition 2 = **10**.

### pagasitikos-gulf-ecopath — Tier 2 (score 9)
- **Source:** Dimarchopoulou D., Keramidas I., Tsagarakis K., Tsikliras A.C. 2019. Ecosystem models and effort
  simulations of an untrawled gulf in the Central Aegean Sea. *Front. Mar. Sci.* 6:648. DOI 10.3389/fmars.2019.00648
  (open). EcoBase **750** (sha256 05a46036…).
- **Read:** **31 groups and 299 links**. Sums OK.
- **Story:** a gulf closed to bottom trawling.
- **Scores:** data 3 · story 2 · geography 1 · cost 2 · recognition 1 = **9**.

### thermaikos-gulf-ecopath — Tier 2 (score 9)
- **Source:** Dimarchopoulou D., Tsagarakis K., Sylaios G., Tsikliras A.C. 2022. Ecosystem trophic structure and
  effort simulations of a major Greek fishing ground (Thermaikos Gulf). *Estuar. Coast. Shelf Sci.*,
  DOI 10.1016/j.ecss.2021.107667. EcoBase **759** (sha256 dad86c4f…).
- **Read:** **33 groups and 325 links**. Sums OK.
- **Story:** the trawled counterpart to Pagasitikos (same authors and group scheme), making a trawled/untrawled pair.
- **Scores:** data 3 · story 2 · geography 1 · cost 2 · recognition 1 = **9**.

## Appendix
- **lake-volvi-ecopath** (access; Springer; local-retry): Moutopoulos D.K., Stoumboudi M., Ramfos A., Tsagarakis K.,
  et al. 2018. Food web modelling on the structure and functioning of a Mediterranean lentic system. *Hydrobiologia*
  822:259–283. DOI 10.1007/s10750-018-3685-x. Group count was not seen. It is a natural companion to Trichonis (same team).
- **north-aegean-ecopath:** Tsagarakis K. et al. 2010 (2003 model) and Tsagarakis et al. 2022 (1990s). EcoBase 495/778,
  40 groups, 414/501 links, open. It overlaps the already-ledgered `aegean-sea-keramidas`, so it is recorded as an alternate.
- **ne-ionian-dolphin-ecopath:** Piroddi C. et al. 2010/2011, NE Ionian (Inner Ionian Archipelago) 1964/2007 models
  (common dolphin decline). EcoBase 474/475, withheld.

## Not found
- Prespa lakes, Amvrakikos lagoon, Evros delta, Messolonghi, Larnaca and Akrotiri salt lakes, Lake Pamvotis, Kastoria,
  and Malta: no food-web models found. This is a gap.
