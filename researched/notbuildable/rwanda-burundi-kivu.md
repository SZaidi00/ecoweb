# Rwanda, Burundi and eastern DRC (Lake Kivu) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `rwanda-burundi-kivu` (REGION-CANDIDATES.md, Africa, P1)
**Verdict:** NOT BUILDABLE as swept. No Tier 1 or Tier 2 candidate. One appendix (access) lead is marked
**local-retry**.

**Scope:**
- **In scope:** Lake Kivu, Lake Ihema and the Akagera lakes, Lake Mugesera, Volcanoes NP, Nyungwe and Akagera NP.
  Search box: lat −4.5 to −1, lon 28.5 to 31.
- **Out of scope:** Lake Tanganyika (Burundi sector), already rejected as `lake-tanganyika` (7 groups) in the 2026-12-21
  revisit.
- **Overlap:** Part B4 listed the Lake Kivu lead (EcoBase 515).

## Sweep log
- **Web of Life, Mangal, GATEWAy** (box, plus keywords kivu, rwanda, burundi, akagera, nyungwe, volcanoes, virunga,
  ihema) → 0.
- **EcoBase** (391-model list; box and keywords) → only Lake Tanganyika 193 and 309 (7 groups; already rejected). Model
  515 is not in the public listing service, so it was not opened as a model card.
- **GloBI** (`bbox=28.5,-4.5,31,-1`): pointers only. Not relied on.
- **figshare, Zenodo, EuropePMC, Crossref:** the paper searches below resolved both lake models; no deposited matrix.
- **Dryad:** not queried (403 for this session).
- **Web search** (verbatim):
  - `"Lake Kivu" Ecopath "Modeling trophic interactions" Villanueva Isumbisho Limnothrissa diet composition groups` →
    Villanueva et al. 2008, *Ecol. Model.* 212(3):422–438 (Archimer author copy); *Limnothrissa* diet papers.
  - `Rwanda OR Burundi OR "Volcanoes National Park" OR Nyungwe OR Akagera food web trophic network study` →
    - Lake Kivu again;
    - Lake Ihema vs Lake Naivasha Ecopath (author copy at filetransfer.itc.nl);
    - a Lake Mugesera *Haplochromis* gut-content study;
    - Masese et al. 2024 "Food web dynamics" (a review chapter).
    - Nothing terrestrial for Volcanoes, Nyungwe or Akagera.
- **Network access:** the owner approved adding `archimer.ifremer.fr`, `repository.tudelft.nl` and `lirias.kuleuven.be`.
- **Lake Kivu, opened.** `GET https://archimer.ifremer.fr/doc/00000/4722/4215.pdf` → **PDF 379,964 B, 61 pp., sha256
  `ba9dbbbdf06ce6c2a7dd6bda3fd4c9bc3b1e26b94d9912592ed4c83fc4f61e7b`**. Author manuscript with a text layer.
  - Abstract: "Fourteen compartments were considered."
  - Methods, l.197: "A total of 14 groups were considered in this study".
  - Diets are in Table 3.
- **TU Delft file.** `GET https://repository.tudelft.nl/file/File_ef9b1266-…` → PDF 2,811,844 B, 41 pp. It is Masese et
  al. 2024, *Food web dynamics*, in *Afrotropical Streams and Rivers* (Elsevier; green OA): a review, with no Rwandan
  matrix. The second TU Delft link returned 404.
- **Lake Ihema, resolved on Crossref.** Mavuti, K., Moreau, J., Munyandorero, J. & Plisnier, P.-D. (1996). Analysis of
  trophic relationships in two shallow equatorial lakes – Lake Naivasha (Kenya) and Lake Ihema (Rwanda) – using a
  multispecies trophic model. *Hydrobiologia* 321. DOI 10.1007/BF00023166.
  - Springer redirects through its identity service (see the `lovinkhoeve-farming-soil` revisit).
  - The author copy is at `filetransfer.itc.nl`, which is not reachable here. Not opened.
- **Lake Edward thesis** (follow-up from `uganda-lakes`): `GET https://lirias.kuleuven.be/4147796` redirects to
  `kuleuven.limo.libis.be` (a library discovery app; host not allowed). Still local-retry.

## Leads screened and rejected

### Lake Kivu (southern basin) Ecopath model — `lake-kivu-ecopath`
- **Source:** Villanueva, M.C., Isumbisho, M., Kaningini, B., Moreau, J. & Micha, J.-C. (2008). Modeling trophic
  interactions in Lake Kivu: what roles do exotics play? *Ecological Modelling* 212(3):422–438. DOI
  10.1016/j.ecolmodel.2007.10.047.
- **Data access:** ASSUMED. Open Archimer author manuscript, checksum above. The diet matrix is Table 3.
- **Raw size:** **14 groups** (stated twice in the text).
  - *Clarias*; three haplochromine groups; *Barbus*; tilapias; the introduced *Limnothrissa miodon* (the Tanganyika
    sardine).
  - Zooplankton, benthos, phytoplankton, detritus and others.
- **Gate fail: richness, 14 < 15.** No sourced split is possible.
- **Decision:** **rejected (14 groups < 15).** A strong introduced-sardine story, but too small, matching
  `lake-george-ecopath`.

### Lake Ihema (Akagera) multispecies trophic model — `lake-ihema-ecopath`
- **Source:** Mavuti et al. (1996), *Hydrobiologia* 321, DOI 10.1007/BF00023166.
- **Retry pass (2026-12-21, after the owner allowed `filetransfer.itc.nl`):**
  - `GET https://filetransfer.itc.nl/pub/naivasha/mavuti1996.pdf` → **PDF 730,884 B, 12 pp., sha256
    `3f3ef11950091c42604c2d32cc39ff87ed215136f08772413ec06d48080b32df`** (OmniPage OCR scan).
  - Table 2 (Ihema inputs) and Table 4 (Ihema diet matrix) list **12 groups**: fish-eating birds, catfishes,
    tilapiines, *Harpagochromis*, insectivorous haplochromines, planktivorous haplochromines, other fishes,
    zooplankton, zoobenthos, phytoplankton, benthic producers, detritus.
  - Lake Naivasha (Tables 1 and 3) has 11.
- **Tier:** **rejected (12 groups < 15).** Lake Naivasha (Kenya) is also too small (11).

### Other leads (rejected)
- **Lake Mugesera *Haplochromis* gut contents** (Janssens de Bisthoven et al., *Belg. J. Zool.* 120). A single
  cichlid-guild diet study, not a community web. **Rejected (partial subweb).**
- **Volcanoes, Nyungwe, Akagera (terrestrial):** no web, composite or diet matrix found. **No lead.**

## Local retry
- Resolved in the retry pass (see above). Kept for the record:
  - author copy: https://filetransfer.itc.nl/pub/naivasha/mavuti1996.pdf
  - publisher: https://doi.org/10.1007/BF00023166
  - Record the Lake Ihema group count and diet-table number, plus the file size and sha256.
