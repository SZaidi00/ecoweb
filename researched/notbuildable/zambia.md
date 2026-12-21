# Zambia — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `zambia` (REGION-CANDIDATES.md, Africa, P1)
**Verdict:** NOT BUILDABLE. No new candidate.

**Scope:**
- **In scope:** Kafue Flats, Bangweulu swamps, Lake Mweru and the Luapula, the Luangwa valley, Liuwa Plain,
  Itezhi-Tezhi. Search box: lat −18.5 to −8, lon 22 to 34.
- **Out of scope:**
  - Lake Kariba is already ledgered as `lake-kariba-ecopath` (appendix: 10 compartments; Zimbabwe sweep).
  - Lake Tanganyika's Zambian shore is covered by `lake-tanganyika` (rejected in the 2026-12-21 revisit: 7 groups).

**Overlap read first:**
- `implemented/researched/africa-research.md`: the Kafue query found nothing; a 3-group Kariba pelagic model was
  rejected.
- `implemented/researched/zimbabwe-research.md`: Lake Kariba Ecopath, 10 compartments.

## Sweep log
- **Web of Life** (cached metadata CSV; box, plus keywords zambia, kafue, bangweulu, mweru, luangwa, kariba, zambezi)
  → 0 food webs.
- **Mangal** (1,487 networks; box and keywords) → 0.
- **GATEWAy** (Netzschleuder `gateway_foodwebs`; box and keywords) → 0.
- **EcoBase** (391-model list; box and keywords) → Lake Kariba 284 (10 groups, already ledgered), plus Lake Malawi 81 and
  236 (another country; `lake-malawi` is already Tier 2). No Zambian model.
- **GloBI:** `interaction?bbox=22,-18.5,34,-8&interactionType=eats&limit=2000` → 1,024 untitled pairwise records.
  These are pointers only, not a community web.
- **figshare** (queries "Kafue Flats food web", "Lake Mweru fish trophic", "Bangweulu swamp food web", "Zambia food web
  trophic network") → 0 hits each.
- **Zenodo** (same queries) → only unrelated food-web datasets and taxonomic treatments.
- **EuropePMC** (same queries) → 5, 7, 0 and 40 hits: cichlid radiation genomics (Lake Mweru), floating-vegetation
  invasions, fisheries governance and reviews. No web.
- **Crossref** (same queries) → books on the Kafue Flats ("The Contested Floodplain"), Kafue lechwe status, Lake Kariba
  trophic status (1974 chapter) and the Lake Malawi Ecopath. No Zambian web.
- **Dryad:** not queried. Its API returns 403 to this session; logged as a known gap.
- **Web search** (verbatim):
  - `Kafue Flats OR Bangweulu OR "Lake Mweru" food web Ecopath trophic model fish diet` → a Lake Mweru (Mifimbo)
    isotope and gut-content master's abstract (Phiri, Hokkaido Univ.). The Lake Kivu Ecopath (Villanueva et al.,
    Archimer) is relevant to `rwanda-burundi-kivu`, not here. FAO fishery overviews.
  - `Zambia lake reservoir Ecopath model "Itezhi-Tezhi" OR Kariba OR Mweru OR Bangweulu functional groups diet matrix`
    → only the FAO Lake Kariba 3-group pelagic model (already rejected). An African-lakes Ecopath synthesis (17 models,
    13 lakes and 1 reservoir; core.ac.uk 479076541; host not reachable, so the reference list was not opened).
  - `Luangwa OR Zambia savanna "food web" carnivore prey network lions wild dog trophic` → wild dog, lion and hyena
    density and diet studies (Luangwa, Liuwa Plain, Greater Kafue). These are carnivore–prey diet studies only.

## Leads screened and rejected
- **Lake Mweru (Mifimbo) fish trophic study** (Phiri, Hokkaido master's abstract). Isotopes and gut contents for a fish
  assemblage after overfishing. Only an abstract is available; there is no published consumer–resource matrix.
  **Rejected (no web in source).**
- **Liuwa Plain / Luangwa carnivore diets** (lion, spotted hyena, wild dog, cheetah → ungulate prey). A two-level
  carnivore × prey subweb with no plants or lower levels. **Rejected (partial two-level subweb).** It could feed a
  future composite savanna web under `theme-savanna-megafauna`.
- **Lake Kariba**: already ledgered (`lake-kariba-ecopath`, appendix for richness). Not re-filed.

## Candidates
None.

## Revisit conditions
- A published Kafue Flats, Bangweulu or Mweru Ecopath model, or a resolved floodplain web.
- Open the African-lakes Ecopath synthesis (core.ac.uk 479076541) from a machine that can reach it. Its reference list
  may name further lake models for this and the other East and Central African rows.
