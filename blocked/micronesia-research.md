# Micronesia (Palau, FSM, Marshall Islands, Kiribati, Nauru, Tuvalu, Guam, Northern Marianas) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `micronesia` (P3)
**Verdict:**
- **Tier 1:** `kapingamarangi-atoll-terrestrial-web` (12).
- **Rejected:** `marshall-islands-reef-fish-web` (14 nodes).
- **Not found:** nothing for Palau Jellyfish Lake, Palmyra or the Guam brown-tree-snake web.

**Scope:** Palau Jellyfish Lake, Palmyra Atoll and the Guam brown tree snake invasion web. Palmyra was mentioned once in the Colombia sweep.
**Search box:** lat −2 to 21, lon 130 to 180.

## Sweep log
- **`geo.py -2 21 130 180 "Palau,Micronesia,Marshall,Kiribati,Nauru,Tuvalu,Guam,Mariana,Palmyra,Saipan,Chuuk,Pohnpei,Yap,Majuro,Tarawa,Enewetak,Bikini"`:**
  - **Mangal:**
    - **1484**, Kapingamarangi atoll, Caroline Islands (Niering 1963).
    - **98**, Marshall Islands reefs (Hiatt & Strasburg 1960).
    - 1513 is a false hit on the keyword "Marshall" (Lake Chivero, Zimbabwe).
  - **Web of Life:** FW_017_02 Marshall Islands (Pozas-Schacre 2021; part of the **blocked** `global-reef-fish-webs`).
  - **EcoBase:** only ocean-scale or off-row models: 33 Central Pacific, 428 Central North Pacific, 436 Western Tropical Pacific, 400/401 Raja Ampat (98 groups).
  - A regex over the EcoBase index for the island names returned no model.
  - **GATEWAy:** nothing.
- **Mangal reads:**
  - 1484: 29 nodes, 49 links (27 herbivory, 18 predation, 4 unspecified).
  - 98: 14 nodes, 23 links.
- **Web search** (verbatim):
  `"Palmyra Atoll" OR "Jellyfish Lake" Palau OR Guam "brown tree snake" food web network OR Ecopath OR "trophic model" diet matrix`
  → no Ecopath, network or diet matrix for any of the three. Hits:
  - Palmyra seabird-nutrient → plankton → manta-ray pathway (*Sci. Rep.* 2:409; isotope and nutrient tracing, a partial chain);
  - a Palmyra rat-eradication seed-predation study;
  - Guam snake-removal experiments and a dissertation on the trophic consequences of bird loss (partial subwebs).

  None is a resolved web. All fall under the partial-subweb and isotope precedents and are not ledgered.

## Tier 1

### kapingamarangi-atoll-terrestrial-web — Tier 1 (score 12)
- **Source:** Niering W.A. 1963. Terrestrial ecology of Kapingamarangi Atoll, Caroline Islands. *Ecological Monographs* 33(2):131–160. DOI 10.2307/1948559. Mangal **1484**. The journal is from the DOI prefix and Mangal bibtex; the journal field was truncated in Mangal, so confirm.
- **Read (Mangal):** **29 nodes and 49 links**.
  - People and introduced animals: man, pig, fowl, rat.
  - Seabirds and land birds: terns, frigatebirds, boobies, reef heron, starlings.
  - Reptiles: skinks, geckos, sea turtles.
  - Crabs and invertebrates: coconut crabs, land crustacea, snails, annelids, insects.
  - Plants: coconut, *Pandanus*, breadfruit, *Cyrtosperma* (swamp taro), land vegetation.
  - Marine side: turtle grass, algae, phytoplankton, zooplankton, fish, invertebrates.
  - Also: fungi.
- **Size:** use raw.
- **Story:** an inhabited Pacific atoll where people, pigs, rats, coconut crabs and seabirds share a strip of coral sand. It is a rare **terrestrial** island web joining land and reef.
- **Scores:** data 2 · story 3 · geography 3 (terrestrial Pacific atoll; no such web built) · cost 3 · recognition 1 = **12**.

## Rejected
- **marshall-islands-reef-fish-web:** Mangal 98 (Hiatt R.W., Strasburg D.W. 1960, 30(1):65–127, DOI 10.2307/1942181; the journal name is truncated in Mangal, *Ecol. Monogr.* expected, to confirm), 14 guild nodes. Below 15.
