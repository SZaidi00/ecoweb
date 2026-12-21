# Indonesia — Kalimantan & Sumatra (outside Jambi) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `indonesia-borneo-sumatra` (P2)
**Verdict:** NOT BUILDABLE as swept. One appendix lead, `maninjau-lake-fish-web`, is marked local-retry because its host is blocked.

**Scope:** the peat-swamp forests, Danau Sentarum, Way Kambas and the Mahakam delta. Excluded: the Jambi rainforest
(`sumatra-rainforest-energy-web`, already in A1) and the shelf seas (`java-sea` and `sabah-sarawak-coastal` are already
ledgered). Search box: lat −6 to 7, lon 95 to 119.5.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords kalimantan, borneo, sumatra, mahakam, sentarum, kapuas, peat, way kambas, malacca, java sea, riau, bangka, belitung, jakarta) → 0.
- **Mangal** (box) → all three hits are in West Malaysia, outside the row:
  - 1449/1450 are Beaver 1985 *Nepenthes* pitcher inquiline webs;
  - 1672 is a Lambert 1989 bird–fruit network.
- **EcoBase** (box) → shelf models only. 302 North Java coast is already `java-sea`; 305/304 Sabah/Sarawak are already
  ledgered; 192, 155, 414 and 169 belong to Brunei/Malaysia rows; 60, 469 and 436 are off-row. There is no inland
  Kalimantan or Sumatra model.
- **Web search 1** (verbatim):
  `Ecopath OR "food web" Kalimantan OR Sumatra "Danau Sentarum" OR "Mahakam" OR "peat swamp" OR "Kapuas" OR "Musi" OR "Lake Toba" OR "Lake Singkarak" OR reservoir trophic model functional groups diet`
  → no in-row model. Hits were Tonle Sap (Cambodia, already swept), the Pearl River, and generic EwE material.
- **Web search 2** (Indonesian, verbatim):
  `Ecopath waduk OR danau Sumatera OR Kalimantan "Koto Panjang" OR "Danau Toba" OR "Danau Singkarak" OR "Danau Kerinci" OR "Ranau" model jejaring makanan kelompok fungsional`
  → Lake Maninjau (West Sumatra) food web from fish stomach contents (Yuniarti, LIPI limnology proceedings 2010,
  pp. 135–144, on karya.brin.go.id), which also mentions Danau Takapan (Central Kalimantan). Other hits:
  - a Ternate Island reef Ecopath (forwarded to `indonesia-wallacea`);
  - a Trenggalek (Java) coastal Ecopath (Java is outside this row; no Java row is open);
  - FishBase's Ecopath index, which lists no Indonesian freshwater models.

## Candidates
### maninjau-lake-fish-web — appendix (access; host blocked; local-retry)
- Yuniarti I. 2010. Food web of Danau Maninjau based on fish stomach contents. Prosiding (LIPI Limnology), pp. 135–144.
  PDF: karya.brin.go.id/34437/1/Prosiding_2010_Ivana%20Yuniarti_135-144.pdf. The host is blocked by the session allowlist.
- Likely a fish-centred stomach-content web with prey categories. Node count, producer resolution and link form were not seen.
- Gates: citable (grey literature). Data obtainable is unknown. It is at risk on the 15-node floor and on trophic
  structure (it may lack producer and invertebrate resolution).
- Provisional score: data 1 · story 2 (caldera lake with cage-aquaculture fish kills) · geography 2 · cost 2 · recognition 1 = **8**.
  It cannot be tiered until seen.

## Leads screened and rejected (not ledgered)
- Peat swamps, Danau Sentarum, the Mahakam delta and Way Kambas: no food-web data found. Indonesian national
  repositories (Garuda, Neliti) were not searched systematically. This is a gap.
- The Mangal *Nepenthes* webs and bird–fruit network are in Peninsular Malaysia, out of row.

## Local retry
- `maninjau-lake-fish-web`: fetch the BRIN PDF above. Count the nodes and check that producers and invertebrates are
  resolved and that links are observed (stomach content).
