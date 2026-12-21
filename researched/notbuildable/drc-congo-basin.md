# DRC & Republic of Congo (Congo basin) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `drc-congo-basin` (REGION-CANDIDATES.md, Africa, P1)
**Verdict:** NOT BUILDABLE as swept. No Tier 1 or Tier 2 candidate. One out-of-scope marine model is logged as
appendix (access), local-retry.

**Scope:**
- **In scope:** lowland rainforest (Salonga, Ituri, Odzala, Nouabalé-Ndoki, Lac Télé), the Congo River mainstem, and
  Lake Tumba / Mai-Ndombe. Search box: lat −6 to 5, lon 12 to 31.
- **Handled elsewhere:** Lake Kivu (DRC share) is in `rwanda-burundi-kivu`; Lake Tanganyika is already rejected; Lake
  Edward is in `uganda-lakes`; Gabon (Lopé) is in `central-africa-forest`.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords congo, kinshasa, zaire, ituri, salonga, mai-ndombe, tumba, okapi) → 0.
- **Mangal** → 1 hit, network 1678 (dataset 174, Tutin et al. 1997, *Lopé Reserve, Gabon*). This is Gabon, so it is
  deferred to `central-africa-forest`.
- **EcoBase** (391-model list):
  - **509 Bongu_2005_Congo**: DRC, "coastal lagoon", 29 groups, `dissemination_allow` = false.
  - **514 Ogandagas_2005_Gabon**: 11 groups (Gabon shelf; too small).
  - Also matched: 270 Lake George, 193/309 Tanganyika, all already screened.
  - `soap-client.php?no_model=509` → "Datas for this model are not available".
- **GloBI** (`bbox=12,-6,31,5`, eats) → 1,024 records, all with `study_title` None. Pointers only; not relied on.
- **figshare, Zenodo, EuropePMC, Crossref** (queries: `Congo River food web`, `Lake Tumba food web`,
  `Ituri forest food web`, `Mai-Ndombe trophic`):
  - Zenodo 4068988: Dryad mirror of Soto et al. 2019 (isotopes);
  - Crossref 10.2174/1874839200903010014: bonobo food items, Lake Tumba (2009);
  - the rest is noise.
- **Web search** (verbatim):
  - `Congo River OR "Congo basin" OR Salonga OR Ituri "food web" trophic network fish diet matrix` →
    - Soto et al. 2019, *Ecol. Evol.*, PMC6787788 (Congo River isotopes);
    - Walsh et al. 2026 (Republic of Congo coastal-river isotopes, White Rose eprints);
    - Isumbisho et al. 2026 (Lake Mai-Ndombe plankton and *Nannothrissa* diet, ORBi).
  - `Ecopath model "Democratic Republic of Congo" OR "Republic of Congo" lake OR river OR reservoir trophic model` →
    Lake Kivu (already handled), the Mai-Ndombe paper, and the African lakes Ecopath synthesis (core.ac.uk 479076541,
    not reachable). No Congo-basin inland Ecopath model.
  - `Bongu "Modélisation des pêcheries marines" République Démocratique du Congo Ecopath` → only a CBD EBSA submission
    by M. Mongolu Bongu (fisheries indicators, GCLME series) at www.cbd.int (host not allowed). Not opened. The search
    snippet does not show an Ecopath diet table.
  - `"food web" Ituri OR Salonga OR Odzala OR "Nouabalé-Ndoki" OR "Lac Télé" predator prey network forest Congo` →
    - Tossens et al. 2026 *Oikos* (predator–prey camera-trap detections along a hunting gradient);
    - LuiKotale mangabey and bonobo predation notes;
    - leopard and golden-cat scat diets, northern Congo (*Animals* 16:190, DOI 10.3390/ani16020190);
    - an *Ecology Letters* comparison of mammal food webs across 127 African protected areas (inferred metawebs).

## Leads screened and rejected
- **Congo River mainstem, isotopes** (Soto et al. 2019, *Ecol. Evol.*; Dryad 10.5061/dryad.3n4gt77): mixing-model source
  contributions, with no consumer–resource link list. **Rejected (no web).**
- **Republic of Congo coastal river continuum, isotopes** (Walsh et al. 2026): niche widths only. **Rejected (no web).**
- **Lake Mai-Ndombe** (Isumbisho et al. 2026): plankton plus one clupeid's diet. **Rejected (partial subweb).**
- **Northern Congo leopard and golden cat diets** (*Animals* 2026), and **bonobo/mangabey predation** at LuiKotale and
  Lake Tumba: two-predator or one-consumer diet lists. **Rejected (partial subweb).**
- **Tossens et al. 2026; African protected-area mammal webs** (*Ecol. Lett.*): detection co-occurrence or trait-inferred
  metawebs, not observed links. **Rejected (inferred links; salmon rule).**

## Out-of-scope lead logged — `drc-coast-ecopath`
- **Source:** EcoBase model 509, "Bongu_2005_Congo". The EcoBase record cites Bongu M.M. (2011), *Modélisation des
  pêcheries marines de la R[DC]*.
  - DRC Atlantic coast (about 40 km), described as a coastal lagoon.
  - 29 groups; reference year 2005.
- **Data access:** **INACCESSIBLE**. EcoBase withholds the model ("Datas for this model are not available";
  `dissemination_allow` = false). The thesis was not found online. The CBD EBSA submission by the same author may or may
  not contain the model (www.cbd.int is not reachable here).
- **Tier:** **appendix (access), local-retry.** The richness (29 groups) would pass the gate if the diet table can be
  found. It is marine/estuary (already the best-covered biomes), so it should be revisited with `angola` (P2), the
  nearest coastal row.

## Retry pass (2026-12-21)
- After the owner allowed `www.cbd.int`: `GET …/ebsa-sea-01-submission-drc-06-fr.pdf` → **PDF 1,517,311 B, 68 pp., sha256
  `d4ddac0c3dd5ac8c650c78e6487fbf2a4e4173b51e65fae8a8b50e3798e66beb`**. It is Mongolu Bongu's fisheries-indicator report.
  The only Ecopath mention is a reference (Christensen & Walters 2004). **There is no group list or diet matrix.**
- `drc-coast-ecopath` stays **appendix (access)**: EcoBase withholds model 509, and the thesis is not online. The
  local-retry flag is dropped; there is nothing further to fetch.

## Local retry (resolved — kept for the record)
- https://www.cbd.int/doc/meetings/mar/ebsa-sea-01/other/ebsa-sea-01-submission-drc-06-fr.pdf
  - Check for an Ecopath group list and diet matrix.
  - If found, record the file size, sha256, table number and group count.
