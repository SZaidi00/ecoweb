# Kalahari Basin (Botswana outside the Okavango, and eastern Namibia) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `kalahari-basin` (REGION-CANDIDATES.md, Africa, P1)
**Verdict:** NOT BUILDABLE. No published food web, Ecopath model or community diet matrix exists for this region in any
database or in the literature searched.

**Scope:**
- **In scope:** the Central Kalahari, the Makgadikgadi pans (Sua, Ntwetwe), the Kgalagadi Transfrontier Park and Etosha
  Pan. Search box: lat −27 to −17, lon 18 to 29.
- **Out of scope:**
  - The Okavango Delta (`okavango-delta` rows in §11: rejected / blocked).
  - The Namib (`namib-fog-oasis`, implemented via the desert sweep).
  - The Benguela shelf (`northern-benguela`, implemented).

**Overlap read first:**
- `implemented/researched/desert-research.md` l.83: "Sahara / Kalahari / Atacama — no resolved published food webs found".
- `implemented/researched/africa-research.md` l.109: "African terrestrial savanna beyond Serengeti (Kruger, Kalahari,
  Kafue) — … isotope and diet-study literature only".
- Both were shallow first passes. This sweep re-ran them at sub-region depth.

## Sweep log
- **Web of Life:** network metadata CSV (`get_network_info.php`, cached), filtered to food webs in the box or with
  location/country matching kalahari, botswana, namibia, etosha, makgadikgadi or kgalagadi → **0**.
- **Mangal:** `GET /api/v2/network?count=1000&page=0..1` (1,487 networks). Geometry inside the box, or the same keywords
  in name/description → **0**.
- **Netzschleuder GATEWAy** (`gateway_foodwebs.csv.zip`, nodes.csv lat/lon and location) → **0**.
- **EcoBase:** full model list (`soap-client_3.php`, 391 models). Box intersection plus keywords → only marine models:
  - North/Northern Benguela 115, 263, 500–503 (already implemented as `northern-benguela`);
  - Lake Kariba 284 (Zimbabwe; 10 groups; outside scope).
  - No inland Kalahari or Etosha model.
- **GloBI:** `interaction?bbox=18,-27,29,-17&interactionType=eats&limit=2000` → 968 pairwise records. None carries a
  study title; they are aggregated bird-diet-style records (for example *Laniarius bicolor* preysOn Anisoptera). These
  are pointers, not a community web.
- **figshare:** `{"search_for": …}` for "Kalahari food web", "Botswana food web trophic", "Etosha food web" and
  "Makgadikgadi Sua Pan crustacean flamingo" → 0 hits each.
- **Zenodo** (same four queries; full-text OR-matching): only taxonomic treatments, zebra-migration items and unrelated
  food-web datasets. No regional web.
- **Dryad:** not queried. Its API returns 403 to this session's automated requests; logged as a known gap.
- **EuropePMC** (same four queries): 115, 53, 27 and 0 hits. All are single-species diets (black rhino), carnivore
  behaviour, anthrax and herbivore space use (PMC10392021, Etosha), and drought reviews. No food web.
- **Crossref bibliographic** (same four queries):
  - Books and chapters only.
  - Sua Pan crustacean ecology: McCulloch, Irvine, Eckardt & Bryant, *Hydrobiologia* 596:31–46 (online 2007), DOI 10.1007/s10750-007-9055-8.
  - Sua Pan hydrochemistry; a 2024 flamingo-count study (GECCO e03011).
- **Web search** (verbatim):
  - `Kalahari food web trophic interactions network study matrix`: only a dung-beetle bait-preference study (Tshikae,
    Davis & Scholtz; repository.up.ac.za 2263/31878).
  - `Makgadikgadi OR Etosha pan food web trophic structure flamingo brine shrimp study`:
    - McCulloch 2003 TCD thesis "The ecology of Sua pan and its flamingo populations" (edepositireland 2262/88954);
    - the Sua Pan crustacean paper above;
    - an Etosha anthrax "biomass transformation web" modelling paper (Ecol. Lett. 2011, PMC3032891). That is a
      theoretical consumer–resource framework, not an empirical community web.
  - `Kalahari termite OR arthropod OR soil "food web" Botswana Namibia stable isotopes trophic links`: only
    Serengeti / Central African termitaria isotope studies. Nothing from the Kalahari.

## Leads screened and rejected
- **Sua Pan (Makgadikgadi) crustacean–flamingo system.** McCulloch et al. (*Hydrobiologia* 596) and the 2003 thesis. These document a
  crustacean community (branchiopods and copepods) and flamingo numbers against hydrochemistry. Neither gives a
  consumer–resource matrix; the system has fewer than 10 trophic compartments, so it fails the 15-node gate; and building
  one would mean inventing links. **Rejected (no web in source; too small).** A strong story (flamingo boom on an
  ephemeral pan) if a future paper resolves the web.
- **Etosha anthrax biomass-transformation web** (Ecol. Lett. 2011). A modelling framework with stylised compartments,
  not field-resolved feeding links. **Rejected (provenance: model, not empirical).**
- **Kalahari dung-beetle bait preference** (Tshikae et al.). A two-level beetle × dung-type association with no upper
  trophic levels. **Rejected (partial two-level subweb).**

## Candidates
None.

## Revisit conditions
Re-sweep only if a resolved Kalahari or Etosha community web is published (for example a Kgalagadi
carnivore–ungulate–vegetation composite with a deposited matrix), or a Makgadikgadi pan web with at least 15
compartments. The thematic sweeps `theme-saline-soda-lakes` and `theme-temporary-waters` should re-check Sua Pan.
