# Indonesia — Wallacea (Sulawesi, Moluccas, Lesser Sundas) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `indonesia-wallacea` (P2)
**Verdict:** NOT BUILDABLE as swept. There are two reef Ecopath leads, both on hosts blocked here or paywalled. Both
are marked local-retry. Nothing was found for the Malili lakes.

**Scope:** the Malili lakes (Matano, Towuti), Spermonde, the Banda Sea and Komodo. Search box: lat −11 to 4, lon 118 to 131.5.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords sulawesi, matano, towuti, malili, spermonde, banda, komodo, ternate, ambon, moluccas, maluku, flores, lombok, bali, tomini, makassar, wakatobi, bunaken) → 0.
- **Mangal** (box):
  - 1070/1071 are Ricciardi 2010 anemonefish–anemone mutualism networks (Manado). They are not food webs.
  - 935 (Azores Flores, a keyword false positive) is off-target.
- **EcoBase** (box):
  - **329** Bali Strait (Buchary et al. 2002; 14 groups; withheld);
  - **400/401** Raja Ampat (98 groups), forwarded to `indonesia-papua`;
  - 33/428/469/436 are off-row.
- **Web search** (verbatim):
  `Ecopath OR "food web" Sulawesi OR Maluku "Spermonde" OR "Lake Matano" OR "Lake Towuti" OR "Ternate" OR "Wakatobi" OR "Tomini" OR "Banda Sea" coral reef trophic model functional groups diet matrix`
  → results:
  - **Ternate Island reef Ecopath** (*Depik*, 30 groups);
  - **Bitung, North Sulawesi Ecopath vs stable isotopes** (*ECSS* 2020, 19 groups);
  - the Raja Ampat Fisheries Centre report (forwarded to `indonesia-papua`);
  - nothing for Spermonde, Matano, Towuti, Wakatobi, Tomini or Banda.
- **Access:** jurnal.usk.ac.id (Depik) and digitalcommons.usf.edu (the USF repository record for the Bitung paper) are
  both blocked by the session host allowlist. The publisher copy of Bitung is Elsevier, which is inaccessible here.

## Candidates
### bitung-reef-ecopath — appendix (access; local-retry)
- Du J., Makatipu P.C., Tao L.S.R., Pauly D., Cheung W.W.L., Peristiwady T., Liao J., Chen B. 2020. Comparing trophic
  levels estimated from a tropical marine food web using an ecosystem model and stable isotopes. *Estuarine, Coastal
  and Shelf Science* 233:106518. DOI 10.1016/j.ecss.2019.106518.
- 19 functional groups (search snippet), with TL from 2.00 (sea cucumber) to 3.84 (coral trout). The diet matrix was not seen.
- Provisional score: data 1 · story 2 (Ecopath TLs checked against isotopes; Lembeh/Bitung reef fishery) · geography 1 (marine reef) · cost 2 · recognition 2 = **8**.
  It cannot be tiered until the matrix is seen.

### ternate-reef-ecopath — appendix (access; local-retry)
- Rumagia F., Ahmad M., Kadir A. Exploring the trophic interactions in the coral reef ecosystem at the coastal area
  of Ternate Island using Ecopath model. *Depik* (Universitas Syiah Kuala). DOI 10.13170/depik.0.0.46903 (in press;
  Crossref has no volume yet). The journal is open access, but its host is blocked here.
- 30 groups (29 living plus detritus), per the search snippet. Whether the diet matrix is published is unknown.
- Provisional score: data 1 · story 1 · geography 1 · cost 2 · recognition 1 = **6**, which is appendix even if the matrix is published.

## Leads screened and rejected
- **bali-strait-ecopath** (ledgered as rejected): EcoBase 329, Buchary et al. 2002, has only **14 groups**, below the floor.
- Mangal anemonefish networks are mutualism only, with no trophic structure.
- Malili lakes (Matano, Towuti; endemic species flocks), Spermonde, Komodo: no food-web model found. Isotope work on
  Matano's endemic flocks may exist but was not searched separately. This is a gap.

## Local retry
- `bitung-reef-ecopath`: try digitalcommons.usf.edu/msc_facpub/1837 (it may host the AAM) or the Elsevier
  supplement. Check for a published 19-group diet matrix.
- `ternate-reef-ecopath`: https://jurnal.usk.ac.id/depik/article/download/46903/25072. Check for a diet-composition table.
