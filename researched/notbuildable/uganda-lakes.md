# Uganda lakes (outside Lake Victoria) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `uganda-lakes` (REGION-CANDIDATES.md, Africa, P1)
**Verdict:** NOT BUILDABLE as swept. No Tier 1 or Tier 2 candidate. One appendix (access) lead is marked
**local-retry**.

**Scope:**
- **In scope:** Lakes Kyoga, George, Edward and Albert; the Kazinga Channel; Lake Nabugabo; the western crater lakes;
  Queen Elizabeth NP. Search box: lat −1.5 to 4.3, lon 29.5 to 35.
- **Out of scope:** Lake Victoria, already Tier 1 as `lake-victoria` (revisit 2026-12-21).

## Sweep log
- **Web of Life** (cached metadata; box, plus keywords uganda, kyoga, george, edward, albert, nabugabo, kazinga, queen
  elizabeth) → 0 food webs.
- **Mangal** (box and keywords) → 0 Ugandan networks. Only false keyword matches: Hodgkin's Cove MA; E.S. George
  Reserve MI.
- **GATEWAy** → 0.
- **EcoBase** →
  - **Lake George 270** (14 groups, year 1970, dissemination false). Opened via its printed source, below.
  - Lake Victoria 86, 235 and 322 (out of scope).
- **GloBI:** `bbox=29.5,-1.5,35,4.3`, eats → 1,024 untitled pairwise records (pointers only).
- **figshare, Zenodo, EuropePMC, Crossref** (queries "Lake Edward Ecopath", "Lake Edward George ecosystem model Ecopath
  with Ecosim", "Lake Albert food web Uganda", "Lake Kyoga food web"):
  - Zenodo 7263328: HIPE biogeochemical data for Lakes Edward and George. Biogeochemistry only, no diet matrix.
  - A 2017 Queen's undergraduate element-bioaccumulation note for Lake Albert.
  - Isotope papers (Kyoga, 2010 *Afr. J. Ecol.*).
  - No deposited diet matrix.
- **Dryad:** not queried (403 for this session).
- **Web search** (verbatim):
  - `"Lake Kyoga" OR "Lake Albert" OR "Lake Edward" Ecopath model trophic functional groups diet matrix` →
    - a **2024 KU Leuven thesis building Ecopath with Ecosim models for Lakes Edward and George**
      (lirias.kuleuven.be/4147796);
    - a Lake Albert stable-isotope study (2005);
    - a Lake Kyoga/Victoria food-item study with 8 trophic groups.
  - `Uganda crater lake OR Lake Nabugabo OR Queen Elizabeth National Park food web trophic network published` →
    - Campbell et al. 2006 *Afr. J. Ecol.* (Lakes Saka and Nkuruba; δ15N; mercury);
    - Campbell et al. 2005 *Environ. Biol. Fishes* (Lake Albert; isotopes, 27 taxa);
    - a Lake Saka cichlid diet note.
- **Lake George chapter, opened.**
  - Source: ICLARM Conf. Proc. 26 scan, `cp26.pdf`, sha256
    `5b4da9358fd3b31b920f1008483d4808cb85618acb211f7af4b21666ba84b353`, downloaded earlier from the WorldFish digital
    archive.
  - The contents page (PDF p. 4) gives "A Trophic Ecosystem Model of Lake George, Uganda" (Moreau, Christensen & Pauly)
    at book pp. 124–129, which is PDF pp. 135–140.
  - Pages rendered at 45 dpi for a contact sheet. Table 1 (PDF p. 136) and Table 3 (PDF p. 138) were read at 200 dpi.

## Leads screened and rejected

### Lake George ECOPATH II model (1970s, IBP) — `lake-george-ecopath`
- **Source:** Moreau, J., Christensen, V. & Pauly, D. (1993). A trophic ecosystem model of Lake George, Uganda. In
  Christensen & Pauly (eds), *Trophic Models of Aquatic Ecosystems*, ICLARM Conf. Proc. 26:124–129. EcoBase 270.
- **Data access:** ASSUMED. **Table 3** (diet, % of stomach-content weight) is fully legible. **All 11 consumer rows
  sum to 100.**
  - 73 non-zero cells. 6 are self-loops (*Bagrus*, *Clarias*, *Protopterus*, *H. squamipinnis*, zooplankton,
    zoobenthos), leaving **67 links**.
- **Raw size:** **14 groups.**
  - Fish-eating birds; *Bagrus docmac*; *Clarias gariepinus*; *Protopterus aethiopicus*.
  - *Haplochromis squamipinnis*, *H. angustifrons*, *H. nigripinnis*.
  - *Oreochromis niloticus*, *O. leucostictus*.
  - Zooplankton, zoobenthos, phytoplankton, benthic producers, detritus.
- **Story:** strong. The birds take 76% *O. niloticus*, and blue-green phytoplankton feeds the tilapias and
  *H. nigripinnis*.
- **Gate fail: richness, 14 < 15.** Groups cannot be split without sourced diet data (salmon rule).
- **Scores (for the record):** data 3 · story 2 · geography 3 · cost 3 · recognition 1 = 12.
- **Decision:** **rejected (14 groups < 15).** This is the same rule applied to Lake Tanganyika (7), Lake Turkana (8)
  and Lake Baiyangdian (12) in the 2026-12-21 revisit.

### Lake Edward (and George) Ecopath with Ecosim models, KU Leuven 2024 thesis — `lake-edward-ewe`
- **Source:** a KU Leuven thesis, 2024 (lirias.kuleuven.be/4147796). Per its indexed abstract: "two aquatic ecosystem
  models, one for each of lakes Edward and George, using Ecopath with Ecosim".
- **Data access:** **INACCESSIBLE (local-retry).** `lirias.kuleuven.be` is not reachable from this session. Group
  count, diet matrix and embargo status are unknown. No journal version was found on Crossref.
- **Tier:** **appendix (access).**
  - If the thesis prints a diet matrix with at least 15 groups, Lake Edward (hippos, Kazinga Channel, Queen Elizabeth
    NP) would be a strong Tier 1/2 candidate.
  - A modern Lake George model could also supersede the 14-group 1993 model.

### Other leads (rejected)
- **Lake Albert food web** (Campbell et al. 2005, *Environ. Biol. Fishes*; 27 taxa). Stable isotopes only, with no
  pairwise links. **Rejected (no web in source).**
- **Crater lakes Saka and Nkuruba** (Campbell et al. 2006). δ15N trophic positions and mercury. **Rejected (no web in
  source).**
- **Lake Kyoga fish trophic groups** (8 groups from food items). **Rejected (8 groups < 15; no matrix).**

## Local retry
- KU Leuven thesis, Lakes Edward and George EwE: https://lirias.kuleuven.be/4147796
  - Download the full text if it is open, or note the embargo.
  - Record the functional groups and whether a diet-composition matrix table is printed. Give its table number, the
    group count per lake, and the file size and sha256.

## Retry pass (2026-12-21)
- `lirias.kuleuven.be/4147796` redirects to `kuleuven.limo.libis.be/discovery/search?…LIRIAS4147796…`. The owner
  allowed that host, but the page is a JavaScript discovery app (4,811 B shell, no record data).
- The Lake Edward thesis stays **local-retry**: open it in a browser.
