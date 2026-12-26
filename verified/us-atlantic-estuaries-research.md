# US Atlantic estuaries (★ approved §9) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `us-atlantic-estuaries` (P3, pre-approved)
**Verdict:**
- **Tier 1:** `sapelo-salt-marsh-web` (12) and `long-island-ddt-estuary-web` (12).
- **Tier 2:**
  - `barnegat-bay-ewe` (10)
  - `gulf-of-maine-1977-ecopath` (10)
  - `cape-ann-tidal-inlet-webs` (9)
  - `pamlico-oligohaline-web` (9)
  - `chesapeake-eelgrass-bed-webs` (9)
  - `barnegat-piling-epifauna-web` (8)
- **Appendix:**
  - `gulf-of-maine-emax-ecopath` (alternate; with the Georges Bank, Southern New England and Mid-Atlantic Bight EMAX siblings)
  - `narragansett-bay-2020-ecopath` (alternate of A1 `narragansett-bay`)
  - `narragansett-kremer-nixon-web` (alternate of A1 `narragansett-bay`)
- **Rejected:** `hodgkins-cove-intertidal-web` (13 nodes) and `new-england-rocky-shore-webs` (5 and 8 nodes).

**Scope:** Delaware Bay, Pamlico–Albemarle Sound, Long Island Sound, the Hudson River estuary and the Gulf of Maine. `narragansett-bay` is in A1 and Chesapeake is built. The leads forwarded earlier (Cape Ann, Hodgkin's Cove, Menge, Woodwell, Teal, Copeland) were all screened here.
**Search box:** lat 30 to 45.5, lon −81.5 to −66.

## Sweep log
- **`geo.py 30 45.5 -81.5 -66 "Delaware,Pamlico,Long Island,Hudson,Maine,Cape Ann,Sapelo,Chesapeake,Narragansett,North Inlet,Plum Island,Massachusetts,Carolina,Barnegat,Woods Hole"`:**
  - **Mangal (coastal):**
    - 3259 Teal 1962 (Sapelo);
    - 26 Woodwell 1967 (Long Island);
    - 28 Copeland 1974 (oligohaline, Pamlico area);
    - 93 Kremer & Nixon 1978 (Narragansett);
    - 95 Peterson 1979 (Barnegat Bay pilings and jetty);
    - 1104–1108 Dexter 1947 (Cape Ann, five habitats);
    - 1463 Edwards 1982 (Hodgkin's Cove);
    - 1477/1478 Menge & Sutherland 1976 (Pemaquid, Grindstone Neck);
    - 1112–1114 Douglass et al. 2011 (Chesapeake eelgrass).
    - Inland hits (Havens Adirondack lakes, Duke Forest logs, Linesville, Duffin, Lake Ontario) were already handled in other rows.
  - **EcoBase (coastal):**
    - 728 Barnegat Bay (Vasslides et al. 2017);
    - 704 Gulf of Maine, 705 Georges Bank, 706 Southern New England and 707 Mid-Atlantic Bight (Link et al. 2006, EMAX);
    - 444 Gulf of Maine 1977–86 (Heymans 2001);
    - 507/508 Gulf of Maine (Zhang & Chen 2007, not disseminated);
    - 753 Narragansett Bay (Innes-Gold et al. 2020, 15 groups);
    - 748/749 Alosine shelf models (59 groups; size);
    - 99 Mid-Atlantic Bight (55 groups; size);
    - 34/35 Chesapeake (built).
  - **Web of Life:** only inland webs (FW_011/012), already ledgered.
  - **GATEWAy:** Adirondack lakes, already handled.
- **Mangal counts, checked:** 3259 has 20 nodes and 60 links; 26 has 24/34; 28 has 18/38; 1104 35/107; 1105 29/124; 1106 37/175; 1107 25/60; 1108 19/44; 1112 25/45; 1113 22/34; 1114 26/41; 95 15/27; 93 25/50; 1463 13/34; 1477 5/7; 1478 8/11.
- **EcoBase diet checks** (proportion + import ≈ 1): 728, 704 and 444 have no group off by more than 0.02.
- **Web search** (verbatim):
  `"Delaware Bay" OR "Pamlico Sound" OR "Long Island Sound" OR "Hudson River estuary" Ecopath model functional groups diet matrix food web`
  → no Ecopath for Delaware Bay, Pamlico Sound, Long Island Sound or the Hudson. Other hits:
  - Byron et al. 2011, a Narragansett aquaculture Ecopath (a sibling of the A1 row);
  - a diadromous-fish estuarine food-web model (*Mar. Coast. Fish.* 8, 2016; system not confirmed);
  - a Saco River estuary (Maine) food-web page (UNE; not opened).

## Tier 1

### sapelo-salt-marsh-web — Tier 1 (score 12)
- **Source:** Teal J.M. 1962. Energy flow in the salt marsh ecosystem of Georgia. *Ecology* 43(4):614–624. DOI 10.2307/1933451. Mangal **3259**.
- **Read (Mangal):** **20 nodes and 60 links** (41 predation, 19 herbivory).
  - Producers and microbes: *Spartina*, algae, bacteria.
  - Insects and spiders: *Prokelisia* planthoppers, *Orchelimum* grasshoppers, other herbivorous insects, spiders, dragonflies.
  - Crabs: *Uca* fiddler crabs, *Sesarma*, *Eurytium*.
  - Molluscs: *Modiolus* (ribbed mussel), *Littorina*.
  - Worms: oligochaetes, *Streblospio*, *Capitella*, *Manayunkia*.
  - Birds and mammals: passerines, clapper rail, raccoon.
- **Size:** use raw.
- **Story:** the founding study of salt-marsh energy flow, where *Spartina* feeds the marsh mostly through detritus. This is Odum-era ecosystem ecology on Sapelo Island.
- **Scores:** data 2 (binary) · story 3 · geography 1 (salt marsh / estuary) · cost 3 · recognition 3 = **12**.

### long-island-ddt-estuary-web — Tier 1 (score 12)
- **Source:** Woodwell G.M. 1967. Toxic substances and ecological cycles. *Scientific American* 216(3):24–31.
  DOI 10.1038/scientificamerican0367-24. Mangal **26**. The underlying DDT-residue study is Woodwell, Wurster & Isaacson 1967 (*Science*; from memory, confirm).
- **Read (Mangal):** **24 nodes and 34 links**.
  - Base: plankton, water plants, marsh plants, organic debris.
  - Invertebrates: bay shrimp, mud snail, clam, cricket, mosquito.
  - Fish: silversides, billfish, eel, blowfish, two minnows, fluke.
  - Birds: tern, osprey, green heron, merganser, cormorant, gull, kingfisher, red-winged blackbird.
- **Size:** use raw.
- **Story:** the DDT biomagnification web behind the osprey decline, the textbook Silent Spring-era case.
- **Scores:** data 2 · story 3 · geography 1 · cost 3 · recognition 3 = **12**.
- **Caveat:** a schematic web from a popular article. Fine for the game's purposes, but record it as a literature figure.

## Tier 2
- **barnegat-bay-ewe (10):**
  - **Source:** Vasslides J.M., Townsend H., Belton T., Jensen O.P. et al. (2016 or 2017; the EcoBase index truncates the year). *Estuaries and Coasts*, per the Springer DOI prefix. DOI 10.1007/s12237-016-0151-8. Title and volume to confirm. EcoBase **728** (1981; fish diets from a 1979 Manahawkin study).
  - **Read:** **27 groups and 109 links**, diets clean. Groups include striped bass, bluefish, weakfish, summer and winter flounder, menhaden, river herring, bay anchovy, mummichog, silversides, spot, croaker, blue crab, hard clams, oyster, sea nettles, ctenophores, seabirds, SAV and benthic algae.
  - **Scores:** data 3 · story 2 · geo 1 · cost 3 · rec 1 = **10**.
- **gulf-of-maine-1977-ecopath (10):**
  - **Source:** Heymans J.J. 2001. The Gulf of Maine, 1977–1986. Fisheries Centre Research Reports (volume to confirm). EcoBase **444**.
  - **Read:** **29 groups and 158 links**, diets clean. Groups include cod (adult and <35 cm), haddock, pollock, redfish, plaice, yellowtail, herring, mackerel, bluefin tuna, bluefish, skates, squid, harbor seals, cetaceans and seabirds.
  - **Story:** the pre-collapse New England groundfish shelf.
  - **Scores:** data 3 · story 2 · geo 1 · cost 3 · rec 1 = **10**.
- **cape-ann-tidal-inlet-webs (9):**
  - **Source:** Dexter R.W. 1947. The marine communities of a tidal inlet at Cape Ann, Massachusetts: a study in bio-ecology. 17(3):261–294. DOI 10.2307/1948658. The Mangal bibtex truncates the journal name; *Ecological Monographs* is expected, to confirm. Mangal **1104–1108**.
  - **Read:** five habitat webs: shallow sublittoral 35/107, rocky shore 29/124, mudflat 37/175, low marsh 25/60, high marsh 19/44. Interaction type is "unspecified".
  - **Taxa (mudflat):** *Limulus*, *Mya*, *Ensis*, *Polinices*, *Nassarius*, *Cancer*, *Asterias*, winter flounder, sculpin, kingfisher and terns. The sublittoral adds harbor seal, bluefish, herring, mackerel and squid.
  - **Scores:** data 2 · story 2 · geo 1 · cost 2 (37 → ~25) · rec 2 = **9**.
- **pamlico-oligohaline-web (9):**
  - **Source:** Copeland B.J. 1974. Oligohaline regime. Pp. 315–357 (web p. 318) in Odum H.T., McMahan E.A., Copeland B.J. (eds), Conservation Foundation with NOAA, Washington DC, section IV.C-8. The book title is truncated in Mangal; *Coastal Ecological Systems of the United States* is from memory, to confirm. Mangal **28**.
  - **Read:** **18 nodes and 38 links**: *Acartia*, *Rangia*, *Gammarus*, mullet, menhaden, small spot, croaker, blue crab, ctenophores, striped bass, *Cynoscion*, *Palaemonetes*, small flounder, harpacticoids, dinoflagellates, *Ruppia*, benthic diatoms, detritus.
  - **Scores:** data 2 · story 2 · geo 1 · cost 3 · rec 1 = **9**.
- **chesapeake-eelgrass-bed-webs (9):**
  - **Source:** Douglass J.G., Duffy J.E., Canuel E.A. 2011. Food web structure in a Chesapeake Bay eelgrass bed … (full title to confirm; the methods appear to be gut contents and stable isotopes, to confirm). *Estuaries and Coasts* 34(4):701–711. DOI 10.1007/s12237-010-9356-4. Mangal **1112–1114** (April 2005, May 2006, August 2006).
  - **Read:** 22–26 nodes and 34–45 links. Taxa include *Zostera*, macroalgae, diatoms, *Ampithoe*, *Cymadusa*, *Erichsonella*, *Idotea*, *Gammarus*, *Caprella*, *Crangon*, *Palaemonetes*, blue crab and pipefish.
  - **Relation:** distinct from the built Chesapeake Ecopath (seagrass mesograzer habitat).
  - **Scores:** data 2 · story 2 · geo 1 · cost 3 · rec 1 = **9**.
- **barnegat-piling-epifauna-web (8):**
  - **Source:** Peterson C.H. 1979. The importance of predation and competition in organizing the intertidal epifaunal commu[nities …] (the title is truncated in Mangal; full title to confirm). *Oecologia* 39(1):1–24. DOI 10.1007/bf00345993. Mangal **95**.
  - **Read:** **15 nodes and 27 links**: barnacles, ribbed mussel, *Molgula*, *Littorina*, bryozoans, *Hydroides*, *Haliplanella*, *Urosalpinx* drill, mud crab, blue crab, plankton, seaweeds, detritus.
  - **Size:** exactly at the gate.
  - **Scores:** data 2 · story 1 · geo 1 · cost 3 · rec 1 = **8**.

## Appendix
- **gulf-of-maine-emax-ecopath:** EcoBase 704 (Link et al. 2006, NEFSC CRD 06-15, EMAX), 31 groups and 286 links, diets clean.
  - An alternate of `gulf-of-maine-1977-ecopath`, with generic guild names.
  - Siblings: 705 Georges Bank, 706 Southern New England, 707 Mid-Atlantic Bight.
- **narragansett-bay-2020-ecopath:** EcoBase 753 (Innes-Gold et al. 2020, *MEPS*, DOI 10.3354/meps13505), 15 groups. An alternate of A1 `narragansett-bay`.
- **narragansett-kremer-nixon-web:** Mangal 93 (Kremer & Nixon 1978, *A Coastal Marine Ecosystem*, Springer), 25 nodes and 50 links. An alternate of A1 `narragansett-bay`.

## Rejected
- **hodgkins-cove-intertidal-web:** Mangal 1463 (Edwards 1982), 13 nodes.
- **new-england-rocky-shore-webs:** Mangal 1477/1478 (Menge & Sutherland 1976; Pemaquid Point, Grindstone Neck), 5 and 8 nodes.
