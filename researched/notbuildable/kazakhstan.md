# Kazakhstan — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `kazakhstan` (REGION-CANDIDATES.md, Central Asia, P1)
**Verdict:** NOT BUILDABLE as swept. No candidate and no access-blocked lead.

**Scope:**
- **In scope:** the North (Small) Aral Sea, Lake Balkhash and Alakol, the Kazakh steppe, the Tengiz–Korgalzhyn lakes,
  and the Charyn canyon. Search box: lat 40.5 to 55.5, lon 46.5 to 87.5.
- **Covered elsewhere:** the Southern Aral is in the ledger as `southern-aral-sea` (appendix, from the Uzbekistan
  sweep). The Caspian is covered by `caspian-loop-analysis` (appendix) and the Iranian and Azerbaijani rows.

## Sweep log
- **Web of Life, GATEWAy, EcoBase** (box, plus keywords kazakh, balkhash, tengiz, korgalzhyn, charyn, alakol, irtysh)
  → 0. No Central Asian Ecopath model in the 391-model list.
- **Mangal** → 17 networks from dataset 72 (Hadfield et al. 2014, *flea distribution and abundance on small mammals*;
  sites include East Balkhash, Akmolinsk, Pavlodar, Kustanai, Guriev and Trans-Ili Alatau). These are flea–host
  parasitism networks (bipartite). A first run with broader keywords ("ural", "caspian") pulled in unrelated sawfly webs
  (dataset 6, Kopelke 2007, Europe), which were discarded.
- **Web search** (verbatim):
  - `Ecopath model "North Aral Sea" OR "Small Aral" OR "Lake Balkhash" OR Kazakhstan lake trophic model food web` → no
    Kazakh model; only Aral background and non-Kazakh Ecopath models.
  - `Kazakhstan steppe OR "Tengiz" OR "Korgalzhyn" OR "Lake Balkhash" "food web" OR "trophic structure" OR "diet"
    community stable isotopes invertebrates fish birds` → only archaeological bone-collagen and plant-isotope
    pastoralism studies.
  - `"North Aral" OR "Small Aral Sea" fish diet zooplankton "food web" restoration Kokaral flounder pikeperch` →
    - ZIN RAS faunal surveys (*Modern state of the Small (Northern) Aral Sea fauna*, 2016; *Changes in the Aral Sea
      ichthyofauna*, 2012);
    - Plotnikov et al. 2021, *Zool. Stud.* 60:25 (crustacean fauna and restoration scenarios);
    - press coverage of the Kokaral dam restoration.

## Leads screened and rejected
- **North (Small) Aral Sea** (ZIN RAS surveys; *Zool. Stud.* 2021): species inventories and narrative food-chain
  statements (introduced planktivores collapsed the zooplankton). No pairwise matrix. **Rejected (no resolved matrix).**
  A strong story, but no data.
- **Flea–small-mammal networks** (Mangal dataset 72): host–parasite bipartite networks. **Rejected (not a food web).**
- **Kazakh steppe archaeological isotopes:** human and livestock palaeodiet. **Rejected (not an ecological web).**
- **Lake Balkhash fish diets** (Satbek, Mazhibayeva, Barakov, Assylbekova, Isbekov & Aubakirova 2026. Diet composition
  and trophic niches of the fish community in Lake Balkhash. *Diversity* 18(4):201. DOI 10.3390/d18040201; CC BY).
  - Found during the `kyrgyzstan-tajikistan` sweep; read after the owner approved adding `www.mdpi.com`.
  - `GET https://www.mdpi.com/1424-2818/18/4/201/htm` → HTML 929,425 B.
  - Supplement `…/d18040201/s1` → zip, sha256 `c5ffceb81ac4cc7122a8f8e958a8916ef45d931e6eebca02a11cb2976a84bb3e`. It
    holds a 2-page PDF of zooplankton microphotographs only.
  - Diet composition is given **only as bar-chart figures** (Fig. 5 benthivores, Fig. 6 predators, west and east
    basins). The tables are niche indices (Bray–Curtis, Levins, Pianka; Tables 8–11) and plankton and benthos occurrence
    lists (Tables 5–7).
  - No tabulated predator × prey matrix, and fish consumers only. **Rejected (diets in figures only; partial fish
    subweb).** Values are not read off the charts (never reconstruct from figures).
- **Alakol, Tengiz–Korgalzhyn, Charyn:** no web, Ecopath model or diet matrix found. **No lead.**
