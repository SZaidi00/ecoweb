# Sudan & South Sudan — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `sudan-south-sudan` (REGION-CANDIDATES.md, Africa, P1)
**Verdict:** NOT BUILDABLE as swept. No Tier 1 or Tier 2 candidate. One Sudd fish-diet lead is appendix (access),
local-retry.

**Scope:**
- **In scope:** the Sudd wetland, Dinder NP, Jebel Aulia, Lake Nubia (the Sudanese end of Lake Nasser), and the
  Sudanese Red Sea coast (Sanganeb). Search box: lat 4 to 23, lon 22 to 39.
- **Covered elsewhere:** the Egyptian Nile was swept with Egypt. The Red Sea is covered by `red-sea-ecopath` (appendix)
  and the Egyptian and Saudi Red Sea rows.

## Sweep log
- **Web of Life, Mangal, GATEWAy** (box, plus keywords sudan, sudd, nile, nasser, nubia, dinder, sanganeb, jebel,
  khartoum, red sea) → 0.
- **EcoBase** → no Sudanese model. The only box hits are Eritrea 496 (reef, 19 groups; Eritrea is not in this row),
  Lake Awassa 76 (Ethiopia) and Turkana 233/234 (already rejected).
- **Web search** (verbatim):
  - `Sudd wetland OR "Lake Nubia" OR "Lake Nasser" OR "Jebel Aulia" OR Dinder food web OR Ecopath trophic model Sudan` →
    - the NBI Sudd monograph and a World Bank baseline (background only);
    - a 2021 *Eur. J. Ecol.* Sudd fish-community paper (journals.ku.edu);
    - a Dinder Ramsar chapter (generic food-web text);
    - a reference to Hickley & Bailey 1987 (Sudd fish food).
    - No Sudanese Ecopath model.
  - `"Lake Nasser" OR "Lake Nubia" Ecopath OR "trophic model" OR "food web" fish groups Aswan reservoir` →
    - ICLARM's *Sustainable Fish Production in Lake Nasser* (WorldFish digital archive);
    - FAO and core.ac.uk fisheries reviews;
    - EKB-hosted Egyptian diet papers.
- **Crossref:**
  - Hickley, P. & Bailey, R.G. (1987). Food and feeding relationships of fish in the Sudd swamps (River Nile, southern
    Sudan). *J. Fish Biol.* 30:147–159. DOI 10.1111/j.1095-8649.1987.tb05741.x.
  - Companions: Hickley & Bailey 1986, *Freshw. Biol.* 16:695–709 (communities); 1987, *Hydrobiologia* 144:243–250
    (seasonal floodplain); Bailey & Litterick 1993, *Hydrobiologia* 250:97–103 (water-hyacinth macroinvertebrates).
- **ICLARM Lake Nasser volume, opened:**
  - `GET https://digitalarchive.worldfishcenter.org/bitstream/handle/20.500.12348/2399/302.pdf` → **PDF 8,328,952 B,
    165 pp., sha256 `86e99c728e297475cf09cc6e339bd84625104046473af370ebbbf097c02e373f`**. Scan with OCR text.
  - Its Ecopath chapter (Pitcher, "The use of ecosystem modelling…", book p. 17) only proposes a **minimum 16-group
    structure** for Lake Nasser: fish-eating birds, crocodiles, Nile perch, tigerfish, catfish, small pelagics, tilapias,
    macrobenthos, meiobenthos, two zooplankton groups, benthic algae, macrophytes, phytoplankton, and two detritus
    pools.
  - It gives no biomass, P/B or diet matrix, and no other chapter presents a balanced model (grep for "diet
    composition", "diet matrix" and "stomach" finds only methods text).

## Leads screened and rejected
- **Lake Nasser / Nubia "Ecopath" (ICLARM 2000):** a proposed group template, not a built model. **Rejected (no
  matrix).** It is mostly Egyptian water; recorded so it is not re-chased.
- **Sudd fish communities** (*Eur. J. Ecol.* 2021; Hickley & Bailey 1986, 1987 *Hydrobiologia*): catch composition
  only. **Rejected (no links).**
- **Sudd water-hyacinth macroinvertebrates** (Bailey & Litterick 1993): faunal list. **Rejected (no links).**
- **Dinder NP; Jebel Aulia; Sanganeb reef:** no web or diet matrix found. Sanganeb is marine (saturated, and the Red Sea
  is already ledgered). **No lead.**

## Appendix lead — `sudd-fish-diets`
- **Source:** Hickley & Bailey (1987), *J. Fish Biol.* 30:147–159, DOI 10.1111/j.1095-8649.1987.tb05741.x.
- **Data access:** **INACCESSIBLE (local-retry).** Wiley paywall; not in Mangal or GATEWAy.
- **Expected content (unverified):** a fish species × food-category table for the perennial Sudd swamps. This is the
  same kind of source as the Fryer Lake Malawi webs (`lake-malawi-rocky-shore`, Tier 2).
- **Gates:** richness and trophic depth are unknown until the table is read. Food categories (detritus, macrophytes,
  invertebrates, fish) would give a basal level, and the piscivores (*Polypterus*, *Lates*, *Hydrocynus*) a top level.
- **Provisional scores (unverified):** data 1, story 3 (the largest Nile wetland), geography 3 (no African wetland web
  is built), cost 2, recognition 2 = 11.
- **Recorded tier:** **appendix (access), local-retry.** Re-score once opened.

## Local retry
- https://doi.org/10.1111/j.1095-8649.1987.tb05741.x
  - Record the table number, the fish taxa and food categories, the number of nonzero cells, and the file size and
    sha256.
  - Also note whether the 1986 *Freshwater Biology* companion paper adds invertebrate prey links.
