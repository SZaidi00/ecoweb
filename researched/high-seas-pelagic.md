# Open-ocean basins (high-seas pelagic) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `high-seas-pelagic` (P3)
**Verdict:**
- **Tier 1:** `eastern-tropical-pacific-tuna-ecopath` (12).
- **Tier 2:** `central-atlantic-oceanic-ecopath` (10), `tropical-epipelagic-parin-web` (10), `pacific-upwelling-plankton-web` (9).
- **Appendix:** `north-atlantic-oceanic-ecopath`, `central-north-pacific-pelagic-ecopath`, `western-pacific-warm-pool-ewe`, `tropical-indian-ocean-pelagic-ecopath`.
- **Not found:** no Sargasso Sea web.

**Scope:** North Pacific Subtropical Gyre, Eastern Tropical Pacific tuna web, Sargasso Sea, Southern Ocean krill (krill webs are in `antarctic-ross-peninsula` and `falklands-south-georgia`).

## Sweep log
- **`geo.py` by keyword** (`Pacific Ocean,gyre,seamount,ridge,trench,vent,seep,abyssal,hydrothermal,pelagic zone,open ocean,upwelling,tropical,Sargasso,deep sea,Azores`):
  - **Mangal:** 103 (Parin 1970), 1280 (Shushkina & Vinogradov 1979), 1284 (Vinogradov & Shushkina 1978). 918/920 Oregon–Washington are already ledgered.
  - **Web of Life, GATEWAy:** nothing on-row.
- **EcoBase index regex:** 28/29 Central Atlantic and 111/112 North Atlantic are readable, with all diets summing to 1 within 0.02. 33, 134 and 428 (central Pacific) and 42 (Eastern Tropical Pacific) are not disseminated. 181 Alaska Gyre is off-row and was not opened.
- **Web searches** (verbatim):
  - `"North Pacific Subtropical Gyre" OR "Eastern Tropical Pacific" OR "Sargasso Sea" OR "Southern Ocean" pelagic Ecopath OR "food web" diet matrix supplementary tuna`
  - `Sargasso Sea OR "Bermuda Atlantic" OR "North Pacific Subtropical Gyre" OR "Indian Ocean" pelagic ecosystem model Ecopath functional groups published diet composition table open access`

## Tier 1
- **eastern-tropical-pacific-tuna-ecopath (12):**
  - **Source:** Olson R.J., Watters G.M. 2003. A model of the pelagic ecosystem in the eastern tropical Pacific Ocean. *Inter-American Tropical Tuna Commission Bulletin* 22(3):135–248. Open PDF at www.iattc.org, read this session. EcoBase 42 is the same model but is not disseminated.
  - **Read:** **Table 3a, the full diet matrix** of the final model (ETP7), and Table 2a (B, P/B, Q/B, EE). **38 living groups** plus detritus and outside prey; 36 consumers and **315 non-zero diet entries**.
  - **Check:** 27 of the 36 predator columns sum to 1. In the other nine, a few cells are shifted between neighbouring columns in the PDF text layer; together the nine sum to 9.000. Read those cells from the page image: predators 11, 12, 22, 23 and 25–29.
  - **Groups:** spotted and mesopelagic dolphins, baleen and toothed whales, pursuit and grazing birds, sea turtles, sharks, rays, large and small yellowfin, bigeye, marlin, sailfish, swordfish, dorado and wahoo, skipjack, albacore, bluefin, *Auxis*, flyingfishes, cephalopods, crabs and plankton.
  - **Story:** the tuna–dolphin fishery behind "dolphin-safe" tuna, with yellowfin, spotted dolphins and seabirds feeding together.
  - **Scores:** data 3 · story 3 · geo 1 · cost 2 (38 → ~25; large/small pairs merge easily) · rec 3 = **12**.

## Tier 2
- **central-atlantic-oceanic-ecopath (10):**
  - **Source:** Vasconcellos M., Watson R. 2004. Mass-balance models of oceanic systems in the Atlantic. Pp. 171–214 in Palomares M.L.D., Pauly D. (eds), *West African marine ecosystems: models and fisheries impacts*. Fisheries Centre Research Reports (volume to confirm). EcoBase **28** (1950) and **29** (1990).
  - **Read:** **38 groups, 233 links**, each year. Yellowfin, bigeye, skipjack, albacore, bluefin, swordfish, billfishes, pelagic sharks, toothed, beaked and baleen whales, seabirds, squids, and epi-, meso-, bathypelagic and bathydemersal fish by size, down to benthos and bacteria.
  - **Story:** the open Atlantic before and after industrial tuna fishing, linked from surface to seafloor.
  - **Caveat:** basin-wide, so many diets are generic.
  - **Scores:** data 3 · story 2 · geo 1 · cost 2 (38 → ~25) · rec 2 = **10**.
- **tropical-epipelagic-parin-web (10):**
  - **Source:** Parin N.V. 1970. *Ichthyofauna of the Epipelagic Zone* (Israel Program for Scientific Translations), web from p. 154. Mangal **103**.
  - **Read:** **19 nodes, 52 links.** Marlin, tunas (two nodes), large and medium sharks, dolphinfish, snake mackerel, flying fishes, lanternfish, ocean sunfish, squid, mesopelagic fishes, euphausiids, copepods, coccolithophores, dinoflagellates.
  - **Caveats:** generic "tropical seas", no coordinates, no weights. "Tuna 1" and "tuna 2" need the book to identify.
  - **Scores:** data 2 · story 2 · geo 1 · cost 3 · rec 2 = **10**.
- **pacific-upwelling-plankton-web (9):**
  - **Source:** Vinogradov M.E., Shushkina E.A. 1978. Some development patterns of plankton communities in the upwelling areas of the Pacific Ocean. *Marine Biology* 48(4):357–366. DOI 10.1007/BF00391640. Mangal **1284** (dated January 1974; no coordinates).
  - **Read:** **21 nodes, 89 links**: bacteria, flagellates, ciliates, phytoplankton size classes, copepods, chaetognaths, doliolids, polychaetes, euphausiids, anchovy. The exact region needs the paper.
  - **Scores:** data 3 · story 1 · geo 1 · cost 3 · rec 1 = **9**.

## Appendix
- **north-atlantic-oceanic-ecopath (alternate of `central-atlantic-oceanic-ecopath`):** same chapter; EcoBase 111 (1950) and 112 (1997). The same 38 groups, 232 links.
- **central-north-pacific-pelagic-ecopath (diet table `local-retry`):** Choy C.A., Wabnitz C.C.C., Weijerman M., Woodworth-Jefcoats P.A., Polovina J.J. 2016. Finding the way to the top: how the composition of oceanic mid-trophic micronekton groups determines apex predator biomass in the central North Pacific. *Mar. Ecol. Prog. Ser.* 549:9–25. DOI 10.3354/meps11680. Open access; the NOAA repository PDF was read. 41 groups (Table 1): blue sharks, swordfish, marlins, tunas (adult and juvenile), mahi-mahi, lancetfish, opah, whales, nine micronekton groups. The diet matrix is only in **Table S2** of the int-res supplement. **Provisional 11** (data 3 · story 2 · geo 1 · cost 2 · rec 3) if S2 is readable. Older versions: Cox et al. 2002 (26 groups, EcoBase 33), Kitchell et al. 2002 (22 groups, EcoBase 134), Essington 2006 (16 groups, EcoBase 428).
- **western-pacific-warm-pool-ewe (`inaccessible` here):** WCPFC meeting papers, forwarded from `melanesia-west-polynesia`. The site answers with a browser check, which was not bypassed. Citation to confirm.
- **tropical-indian-ocean-pelagic-ecopath (not opened):** IOTC-2024-WPEB20AS-23, forwarded from `wio-islands`. Diet table not checked.

## Rejected (not ledgered)
- **Mangal 1280** (Shushkina & Vinogradov 1979, tropical pelagic): 14 nodes.

## Local retry
- Choy et al. 2016 supplement, Table S2 (host blocked here): www.int-res.com/articles/suppl/m549p009_supp.pdf
- Hinke et al. 2004, comparing the ETP and central North Pacific models (host blocked here): https://swfsc-publications.fisheries.noaa.gov/publications/CR/2004/2004Hinke.pdf
- WCPFC papers, by hand in a browser: https://meetings.wcpfc.int/file/1787/download and https://meetings.wcpfc.int/file/2105/download
- Not tried here: the IOTC document IOTC-2024-WPEB20AS-23.
