# Philippines (beyond Danajon) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `philippines-beyond-danajon` (P2; B4 lead: Lingayen Gulf, EcoBase 340/376)
**Verdict:** four **Tier 2** candidates:
- `laguna-de-bay-fishpen-ecopath` (freshwater; read from the CP 26 scan);
- `bolinao-reef-flat-ecopath` (EcoBase, read in full);
- `leyte-gulf-reef-ecopath` (open PDF, text table);
- `visayan-sea-ewe` (CC BY, provisional; supplement host blocked, local-retry).

Three appendix leads, one of which is marked local-retry. The B4 Lingayen Gulf lead is withheld in EcoBase.

**Scope:** Laguna de Bay, Taal Lake, Lake Lanao, Lingayen Gulf, Manila Bay and Tubbataha. `danajon-reef` (EcoBase 711)
is already built. Search box: lat 4.5 to 21, lon 116 to 127.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords philippin, laguna, taal, lanao, lingayen, manila, tubbataha, visayan, bolinao, san miguel, ragay, calauag, sorsogon, palawan, mindanao, samar, leyte, panay, negros) → 0.
- **Mangal:** hits were keyword false positives only ("laguna" → Laguna Alvarado, Mexico; Los Monegros, Spain).
- **EcoBase** (box):
  - **682** Bolinao Coral Reef (26 groups, dissemination true);
  - 711 Danajon (already built);
  - **437** Lingayen Gulf 1990 (Guarin), plus **340/376** (B4), all withheld;
  - **255/256/73/258/74/260** Laguna de Bay 1820–1990 (Delos Reyes 1995), all withheld;
  - **129** San Miguel Bay (Bundy & Pauly 2001), withheld;
  - **130** San Pedro Bay (Campos 2003; 16 groups), withheld;
  - 410/469/305/436/241 are other rows.
- **ICLARM CP 26** (local scan, sha256 5b4da935…; PDF page = book page + 11). The table of contents (book pp. iii–iv) lists:
  - **Delos Reyes, "Fishpen culture and its impact on the ecosystem of Laguna de Bay, Philippines", pp. 74–84**;
  - Aliño et al., Bolinao reef flat, pp. 252–267, which is the source of EcoBase 682.
- **Web search** (verbatim):
  `Ecopath OR "food web" Philippines "Taal Lake" OR "Lake Lanao" OR "Manila Bay" OR "Tubbataha" OR "Lingayen Gulf" OR "Sorsogon Bay" OR "Ragay Gulf" trophic model functional groups diet composition`
  → results:
  - **Leyte Gulf reef** EwE (Archimer PDF);
  - **Visayan Sea** EwE (*Front. Mar. Sci.* 2023);
  - **Maqueda Channel seagrass** Ecopaths (*Appl. Environ. Res.* 2019);
  - the San Pedro Bay summary;
  - a DLSU dissertation record;
  - nothing for Taal, Lanao, Manila Bay or Tubbataha.
- **Access:**
  - Frontiers supplement redirects to public-pages-files-2025.frontiersin.org, which is blocked by the host allowlist.
  - ph01.tci-thaijo.org (AER) is blocked.
  - Archimer and the EcoBase SOAP client work.

## Candidates

### laguna-de-bay-fishpen-ecopath — Tier 2 (score 10)
- **Source:** Delos Reyes M.R. 1993. Fishpen culture and its impact on the ecosystem of Laguna de Bay, Philippines.
  pp. 74–84 in Christensen V. & Pauly D. (eds) *Trophic Models of Aquatic Ecosystems*. ICLARM Conf. Proc. 26.
- **Read this session:** Table 3 (book p. 79 = PDF p. 90), rendered at 200 dpi. Diet composition (%) for **1968
  (pre-fishpen) and 1980 (fishpen era)**. Table 2 (p. 77) gives B, P/B, Q/B and EE.
- **Groups (17):** 1 grunter (*Terapon plumbeus*), 2 goby (*Glossogobius*), 3 catfish (*Arius manilensis*), 4 carp,
  5 mudfish (*Channa striata*), 6 tilapia, **7 milkfish (1980 only; pen-cultured)**, 8 shrimps, 9 snails, 10 midges,
  11 annelids, 12 microcrustaceans, 13 aquatic plants, 14 zooplankton, 15 phytoplankton, 16 juvenile fish, 17 detritus.
- **Checks:**
  - Most rows sum to 100 (e.g. grunter 1968: 0.1+0.2+0.4+30+40+29.3).
  - **Defect:** the zooplankton row prints only "5.0" (col 12) and "9.50" (col 14), summing to 14.5. This is probably a
    typesetting error. It must not be "fixed" by guessing. A builder should keep these as presence links or flag the row.
  - Aquatic plants (13) has no consumer in the table, so it is an isolated node. The connected web is 15 nodes (1968)
    or 16 (1980), just at the floor.
- **Story:** Manila's "dying lake". Milkfish pens covered up to ~290 km² in the mid-1980s. The two periods show how
  filter-feeding pen fish and tilapia shift the web toward phytoplankton grazing while capture fisheries collapse.
- **Scores:** data 2 (scan transcription; one defective row) · story 3 · geography 2 (tropical lake; freshwater under-represented) · cost 2 · recognition 1 = **10**.
- Later versions (Delos Reyes 1995, EcoBase 255–260, 1820–1990 series) are withheld. They are not ledgered separately.

### bolinao-reef-flat-ecopath — Tier 2 (score 10)
- **Source:** Aliño P.M., McManus L.T., McManus J.W., Nañola C.L. Jr, Fortes M.D., Trono G.C. Jr, Jacinto G.S. 1993.
  Initial parameter estimations of a coral reef flat ecosystem in Bolinao, Pangasinan, northwestern Philippines.
  ICLARM Conf. Proc. 26:252–267. EcoBase **682** (dissemination true; XML sha256 7c1fe42a…).
- **Matrix:** **26 groups, 108 non-zero links**. All consumer diets plus imports sum to 1.000.
- **Nodes:**
  - fish: groupers, moray, other piscivores, wrasse, cardinalfishes, damselfishes, gobies, parrotfish, *Siganus fuscescens*, *S. spinus*, other herbivorous/planktivorous/omnivorous fish;
  - other consumers: squid, coral consumers, sea urchins, sea cucumber, molluscs, crustaceans, other invertebrates, zooplankton;
  - basal: coral producers, seaweeds, seagrass, phytoplankton, detritus.
- **Story:** a classic reef-flat rabbitfish (*Siganus*) fishery at Lingayen Gulf's mouth. Same CP 26 volume as other
  built models.
- **Scores:** data 3 · story 2 · geography 1 (reef; Philippines already has Danajon) · cost 3 · recognition 1 = **10**.

### leyte-gulf-reef-ecopath — Tier 2 (score 9)
- **Source:** Tan B.C., Anticamara J.A., Villanueva M.C. 2018. Modeling of degraded reefs in Leyte Gulf, Philippines
  in the face of climate change and human-induced disturbances. *Climate, Disaster and Development Journal* 3(1):1–12.
  DOI 10.18783/cddj.v003.i01.a01. Open PDF via Archimer (doc 50180; sha256 4b06c411…). The licence is not stated in Crossref.
- **Matrix:** Table 2 is a text-layer diet matrix of **18 groups** (7 fish: piscivore, carnivore, herbivore, corallivore,
  planktivore, benthos feeder, detritivore; plus cephalopods, crustaceans, molluscs, sea cucumber, urchin, benthos,
  coral, zooplankton, phytoplankton, macrophytes, detritus).
  - It has 12 predator columns and a printed SUM row of 1 for each. Column 1 was hand-checked (sum 1.000).
  - Benthos, coral and zooplankton have no diet column, so they are treated as basal or non-feeding. A builder must
    re-read column alignment from the PDF rather than this text dump.
- **Story:** reefs degraded by fishing and Super-Typhoon Haiyan (Yolanda, 2013). The paper includes a half-coral-cover scenario.
- **Scores:** data 3 · story 2 · geography 1 · cost 2 · recognition 1 = **9**.

### visayan-sea-ewe — Tier 2, provisional (score 8; local-retry for supplement)
- **Source:** Bacalso R.T.M., Romagnoni G., Wolff M. 2023. Identifying drivers of change during the recent two decades
  in the Visayan Sea using a trophic modeling approach. *Frontiers in Marine Science* 10:1099400.
  DOI 10.3389/fmars.2023.1099400. **CC BY 4.0**.
- **Size:** **33 groups** (30 consumers, 2 producers, detritus). Stanzas for Spanish mackerel, sardines, mackerels and scads.
- **Matrix:** "The complete diet composition matrix is provided in the Supplementary Material (Table S2)", in
  `DataSheet_1.docx`. The download redirects to a blocked Frontiers file host and was **not seen**.
- **Story:** one of the country's most productive fishing grounds. The paper tests fishing against environmental
  drivers, with sardine closed seasons and a shift to lower-TL fish.
- **Scores:** data 2 · story 2 · geography 1 · cost 2 · recognition 1 = **8**. Same lead author as `danajon-reef`.

### maqueda-seagrass-ecopath — appendix (access; host blocked; local-retry)
- Clores M.A., Cuesta M.A. 2019. Trophic Models of Seagrass Ecosystems in Maqueda Channel, Caramoan Peninsula,
  Philippines. *Applied Environmental Research* 41(3):14–31. DOI 10.35762/aer.2019.41.3.2.
- 23–24 groups per search snippet. Diet table availability is unknown.
- Provisional score: data 1 · story 2 · geography 1 · cost 2 · recognition 1 = **7**.

### lingayen-gulf-ecopath — appendix (access; EcoBase withheld)
- Guarin F.Y. 1991. A model of the trophic structure of the soft-bottom community in Lingayen Gulf (thesis).
  EcoBase 437 (17 groups) and 340/376 (the B4 lead), all withheld. No open diet table was found. This closes the B4 lead.

### san-miguel-bay-ecopath — appendix (access; EcoBase withheld)
- Bundy A., Pauly D. 2001. Selective harvesting by small-scale fisheries: ecosystem analysis of San Miguel Bay,
  Philippines. *Fisheries Research* 53:263–281. EcoBase 129, withheld. San Pedro Bay (Campos 2003; EcoBase 130;
  16 groups) is likewise withheld. It is not ledgered separately.

## Leads screened and not found
- Taal Lake (endemic *Sardinella tawilis*, tilapia cage culture), Lake Lanao (endemic cyprinid flock), Manila Bay,
  Tubbataha: no food-web model found in the open databases or the search.

## Local retry
- `visayan-sea-ewe`: download DataSheet_1.docx (Table S2) from the article's Supplementary Material.
- `maqueda-seagrass-ecopath`: https://ph01.tci-thaijo.org/index.php/aer/article/download/193448/151885/938852
