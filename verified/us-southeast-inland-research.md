# US Southeast inland — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `us-southeast-inland` (P2)
**Verdict:** two **Tier 2** candidates:
- `chassahowitzka-spring-river-ecopath` (CC0 EwE model file read);
- `duke-forest-rotting-log-webs` (Mangal).

Three appendix leads. Coastal models are forwarded to `us-gulf-florida`.

**Scope:** Okefenokee, the Florida springs (Silver Springs, Ichetucknee), the Apalachicola River and the Coweeta streams. Search box: lat 24.5 to 36.6, lon −91 to −75.5.

## Sweep log
- **Web of Life:** FW_012, FW_012_01 and FW_012_02, the North Carolina streams (Thompson & Townsend 2003). FW_006 and FW_007 are coastal.
- **Mangal:**
  - **1494–1497**, Savely 1939, rotting oak and pine logs in Duke Forest (NC);
  - 945, Motten 1982, spring-wildflower pollination (mutualism only, so it fails the trophic gate);
  - coastal: 3259 Teal 1962 Sapelo salt marsh, 28 Copeland 1974 oligohaline, 80 Kemp 1977 Crystal River.
- **GATEWAy:** FloridaIsland E1–E9, Florida Keys mangrove-island arthropod webs. These are coastal islands, so forwarded.
- **EcoBase:** nothing inland. The Apalachicola **Bay** (768/776), Florida Bay, Tampa Bay and West Florida Shelf models are forwarded.
- **Web search** (verbatim):
  `Coweeta OR Okefenokee OR "Silver Springs" OR Ichetucknee OR "Apalachicola River" food web quantitative trophic links diet matrix stream invertebrate secondary production flow web`
  → Lauretta et al. 2019 PLOS ONE (Chassahowitzka EwE), Havens et al. 1996 Lake Okeechobee webs (USF repository),
  and Silver Springs isotope slides (isotope-only, rejected).
  - Crossref check: Hall, Wallace & Eggert 2000, *Ecology* 81:3445–3463, Coweeta flow webs.

## Candidates

### chassahowitzka-spring-river-ecopath — Tier 2 (score 11)
- **Source:** Lauretta M.V., Pine W.E., Walters C.J., Frazer T.K. 2019. Plant-mediated community structure of
  spring-fed, coastal rivers. *PLOS ONE* 14:e0219236. **CC0.** Supplement S1 is the EwE database
  `FL_Rivers_EwE_base.ewemdb` (model "Coastal River"). I downloaded it from journals.plos.org and read it with mdbtools.
- **Read:** **29 groups** (28 living + detritus) and **151 diet links**.
  - The groups include snook, red drum, largemouth bass (adult/juvenile), Florida gar, American eel, *Lepomis*, lake
    chubsucker, crayfish, grass shrimp, amphipods, vegetation and sediment invertebrates, periphyton, algae, plants and sediment diatoms.
  - Freshwater groups' diets sum to about 1.
  - Nine marine-visiting groups (snook, red drum, gray snapper, catfish, sheepshead, pinfish, mullet, saltwater small
    fishes, blue crab) sum to about 0.5. The remainder is presumably import, held outside `EcopathDietComp`; confirm at verification.
- **Story:** the loss of submersed vegetation in Florida spring-fed rivers. Removing "Plants" cascades through
  vegetation-dwelling invertebrates and grass shrimp to *Lepomis* and largemouth bass.
- **Scores:** data 3 · story 3 · geography 2 (spring-fed river, freshwater–marine mix) · cost 2 (29 → ~22) · recognition 1 = **11**.

### duke-forest-rotting-log-webs — Tier 2 (score 10)
- **Source:** Savely H.E. 1939, a study of animals in dead pine and oak logs, Duke Forest, North Carolina. Likely
  *Ecological Monographs* 9; the title, volume and pages are to be confirmed. Mangal 1494–1497.
- **Read:**
  - 1494 (oak, 1 yr): 47 nodes, 61 links;
  - 1495 (oak, >3 yr): 89 nodes, 114 links;
  - 1496 (pine, 1 yr): 90 nodes, 149 links;
  - 1497 (pine, >3 yr): 36 nodes, 47 links.
  - Link types: predation, herbivory (wood and fungus feeding), scavenging, and a few parasitism links.
- **Story:** a deadwood decomposition web. Bark beetles and wood-borers open the log; predators and scavengers follow.
  The four networks form an age × tree-species succession.
- **Scores:** data 3 · story 2 · geography 2 (terrestrial deadwood) · cost 2 · recognition 1 = **10**.

## Appendix
- **north-carolina-forest-stream-web:** Thompson & Townsend 2003, *Ecology* 84(1):145–161. Web of Life FW_012_01 (58 nodes, 126 links)
  and FW_012_02 (71 nodes, 148 links). These are alternates of `maine-forest-stream-web` (same paper).
- **coweeta-litter-exclusion-flow-webs** (access; ESA/Wiley): Hall R.O., Wallace J.B., Eggert S.L. 2000. Organic matter
  flow in stream food webs with reduced detrital resource base. *Ecology* 81:3445–3463. DOI
  10.1890/0012-9658(2000)081[3445:OMFISF]2.0.CO;2. These are quantitative flow webs from the Coweeta litter-exclusion
  experiment; the tables were not seen.
  - Provisional score: data 1 · story 3 · geography 2 · cost 2 · recognition 2 = **10**.
- **lake-okeechobee-webs** (local-retry; digitalcommons.usf.edu blocked by the allowlist): Havens K.E. et al. 1996,
  "Food web structure in a subtropical lake ecosystem", *Oikos* (volume and pages to confirm). Littoral and pelagic webs from diet data.
  - Provisional score: data 1 · story 2 · geography 2 · cost 2 · recognition 2 = **9**.

## Local retry
- `https://digitalcommons.usf.edu/geo_facpub/1710`: check for an open PDF with the Okeechobee web matrices
  (Havens et al. 1996).

## Forwarded to `us-gulf-florida`
- EcoBase Apalachicola Bay 768/776, Florida Bay 764/785, Tampa Bay 153/729, West Florida Shelf 173/727/755 and Looe Key 269.
- Mangal 80 Crystal River (Kemp 1977).
- GATEWAy FloridaIsland E1–E9 (Keys mangrove islands).

Coastal Georgia and North Carolina (Sapelo 3259, Copeland 28) go to `us-atlantic-estuaries`.

## Rejected / not found
- motten-wildflower-pollination (mutualism only).
- The Silver Springs isotope studies (isotope only).
- Odum's 1957 Silver Springs energy budget: trophic-level compartments only, no web matrix.
- Okefenokee: no web matrix found.
