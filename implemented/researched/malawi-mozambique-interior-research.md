# Malawi and interior Mozambique — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `malawi-mozambique-interior` (REGION-CANDIDATES.md, Africa, P1)
**Verdict:** 1 Tier 2 candidate (`lake-malawi-rocky-shore`), plus 2 appendix alternates from the same source. No
Tier 1.

**Scope:**
- **In scope:** Lake Chilwa, Lake Malombe, the Shire River, Lake Cahora Bassa and Gorongosa, plus littoral Lake Malawi
  webs that are *separate* from the whole-lake candidate. Search box: lat −22 to −9, lon 30 to 36.5.
- **Out of scope:**
  - Whole-lake Lake Malawi (`lake-malawi`, Tier 2 in the 2026-12-21 revisit; GATEWAy Nsiku 1999).
  - The Mozambique coast (`mozambique-coast`, P3). The GATEWAy "Mozambique F1P1–F2P4" marine webs near Maputo Bay
    (−25.97, 32.99; 45–58 nodes each) were seen here and are left for that sweep.

**Overlap read first:**
- `implemented/verified/lake-malawi.md`: the whole-lake Nsiku and GATEWAy web.
- `researched/notbuildable/tanzania.md` l.51: it saw the three Fryer networks (1465–1467) but found them out of its
  Tanzania scope, so they were never ledgered.

## Sweep log
- **Web of Life** (cached metadata; box, plus keywords chilwa, shire, cahora, gorongosa, malombe, mozambique, niassa)
  → 0 food webs.
- **Mangal** (1,487 networks; box and keywords) → **dataset 95 `fryer_1959`**, with networks:
  - 1465 "Crocodile Creek";
  - 1466 "rocky shore";
  - 1467 "sandy shore".
  - All are in Lake Nyasa (Malawi) at (−11.612, 34.301).
- **GATEWAy** (box and keywords) →
  - Lake Malawi (27 nodes; this is `lake-malawi`);
  - Mozambique F1P1–F2P4 (marine; left for `mozambique-coast`).
- **EcoBase** (box and keywords) →
  - Lake Malawi 81 and 236 (the whole-lake candidate, already handled);
  - Maputo Bay 248 (10 groups; coastal, out of scope).
- **GloBI:** `bbox=30,-22,36.5,-9`, eats → 1,024 untitled pairwise records (pointers only).
- **figshare, Zenodo, EuropePMC, Crossref:** covered by the web searches below and the Mangal hit; no additional deposit
  surfaced for Chilwa, Malombe or Cahora Bassa.
- **Dryad:** the Gorongosa herbivore-diet deposit (doi:10.5061/dryad.63tj806) was identified by web search. Dryad blocks
  this session (403); it was not opened.
- **Web search** (verbatim):
  - `"Lake Chilwa" OR "Lake Malombe" OR "Cahora Bassa" Ecopath OR "food web" trophic model` →
    - Darwall et al. 2010 Lake Malawi Ecopath (whole lake; already handled);
    - an FAO Lake Malombe fishery report (no trophic model);
    - Lake Chilwa livelihood studies;
    - Peel et al. 2019 (Lake Liambezi, Namibia);
    - nothing for Cahora Bassa.
  - `Gorongosa food web network DNA metabarcoding large herbivores predators trophic interactions dataset` →
    - Pansu et al. 2019 *J. Ecol.*: diets of 14 large herbivores by faecal metabarcoding (Dryad 63tj806);
    - a 25-herbivore diet-breadth follow-up;
    - a 2013–2025 movement and diet dataset (Kent repository; 27 mammal species).
    - All are herbivore × plant networks.
- **Fryer networks pulled** (`/api/v2/node` and `/interaction`, network_id 1465–1467, plus `/dataset/95` and
  `/reference/94`). Checksums (sha256):

  | File | sha256 |
  |---|---|
  | n1466 | `4566b685…5d1281b` |
  | i1466 | `d86c5b68…48d59` |
  | n1465 | `fa6e1c27…71f57` |
  | i1465 | `d0cea228…75e3` |
  | n1467 | `0ba31b71…2de32` |
  | i1467 | `88c39da6…b4440` |
  | ref94 | `e5a4a1ce…7b253` |

  - In these networks `node_from` is the consumer.
  - All links are presence/absence, method "field observation and gut content", `all_interactions: false`.

## Candidate (Tier 2)

### Lake Malawi rocky-shore (mbuna) littoral web, Nkhata Bay area — `lake-malawi-rocky-shore`
- **Biome / Region:** freshwater (rocky littoral of a Rift Valley great lake) · Africa (Malawi) · **Lat/Lng
  (approx):** −11.61, 34.30 (Mangal point)
- **Source:** Fryer, G. (1959). The trophic interrelationships and ecology of some littoral communities of Lake Nyasa
  with especial reference to the fishes, and a discussion of the evolution of a group of rock-frequenting Cichlidae.
  *Proceedings of the Zoological Society of London* 132(2):153–281. DOI 10.1111/j.1469-7998.1959.tb05521.x. Digitised
  in Mangal (dataset 95 / network 1466 / reference 94).
- **Data access:** ASSUMED. The live Mangal API returns the full node and edge lists (checksums above). The 1959
  monograph (Wiley) is paywalled and was not opened, so the Mangal links have not been compared with Fryer's figure or
  tables.
- **Raw size:** 39 nodes / 106 links. Basal: Aufwuchs (attached algal film), plankton, terrestrial insects.
  - **Grazers on Aufwuchs:**
    - mbuna: *Pseudotropheus zebra*, *P. elongatus*, *P. tropheops*, *P. minutus*, *P. auratus*, *P. fuscus*,
      *Labeotropheus fuelleborni*, *L. trewavasae*, *Cynotilapia*, *Melanochromis*;
    - invertebrates: chironomid larvae, *Afronurus* mayflies, *Eubrianax* and elmid beetle larvae, ostracods, the
      harpacticoid *Schizopera*, *Potamonautes* crabs;
    - juvenile cichlids.
  - **Insectivores and omnivores:** *Labidochromis* spp., *Haplochromis euchilus*, *H. ornatus*, *H. fenestratus*,
    *H. guentheri*, *Mastacembelus*, *Bathyclarias*, *Barilius*, *Varicorhinus*.
  - **Piscivores:** *H. polyodon* (eats *P. zebra* and juvenile cichlids), *H. pardalis*, "other predatory fishes".
  - Maximum chain length is 4 levels.
- **Aggregation plan:** → ~24 nodes.
  - **Lossless first:** taxa with identical prey and predator sets give **31 classes**. That merges the 7 Aufwuchs-only
    mbuna/*Labeotropheus*, *H. fenestratus* + *H. guentheri*, and *H. pardalis* + "other predatory fishes".
  - **Then one documented functional pool:** Aufwuchs-grazing insect larvae (chironomid, *Afronurus*, *Eubrianax*,
    elmid). They share a diet; their predator sets are pooled.
  - Keep *P. zebra* as a named flagship: it is the only mbuna with its own predator.
  - Every pool gets an aggregation statement.
- **Data type:** qualitative · **Provenance:** empirical (gut contents and field observation; Fryer 1959)
- **Scores:** data 2 · story 3 · geography 2 · cost 2 · recognition 2 = **11**
- **Tier:** **2**
- **Notes:**
  - **Story 3:** Lake Malawi's mbuna, the famous aquarium "rock cichlids", all scrape the same Aufwuchs film.
    Removing the Aufwuchs collapses nearly the whole web. Insect larvae and *Labidochromis* show the second pathway.
  - **Geography 2:** this would be the first African freshwater web built, but it is the same lake as the `lake-malawi`
    Tier 2 candidate. Build one Malawi web, not both, unless the littoral/pelagic contrast is wanted deliberately.
  - **Recognition 2:** Lake Malawi cichlids are widely known.
  - **Risks:**
    - Mangal `all_interactions: false`.
    - Binary links only.
    - 1950s taxonomy: many *Haplochromis* names have since been revised. Use Fryer's names plus current synonyms at
      Stage 3, from the paper rather than from memory.
  - **Stage 2 owes:** the link-by-link check against Fryer 1959 (Wiley; paywalled here).

## Appendix — alternates from the same source

### Lake Malawi sandy-shore littoral web — `lake-malawi-sandy-shore`
- **Source:** Fryer 1959 (as above). Mangal network 1467.
- **Raw size:** 42 nodes / 103 links. 33 lossless classes; maximum chain 4.
  - Piscivores: *Rhamphochromis*, *H. rostratus* and *H. dimidiatus* on immature fishes and *Engraulicypris*.
  - *Barbus rhoadesii* eats tilapias.
  - Basal: *Vallisneria* beds plus Aufwuchs.
- **Scores:** data 2 · story 2 · geography 2 · cost 2 · recognition 2 = **10**
- **Tier:** appendix (alternate). It is a valid Tier 2-range web, but it duplicates the rocky-shore candidate's lake
  and source. Build at most one Fryer web.

### Crocodile Creek (Lake Malawi inflow) web — `lake-malawi-crocodile-creek`
- **Source:** Fryer 1959. Mangal network 1465.
- **Raw size:** 37 nodes / 77 links. 29 lossless classes; maximum chain 5.
  - The Nile crocodile is recorded as eating only dytiscid beetles and frogs. That is a thin link set; check it against
    the paper.
- **Scores:** data 2 · story 2 · geography 2 · cost 2 · recognition 1 = **9**
- **Tier:** appendix (alternate; same reason).

## Leads screened and rejected
- **Gorongosa herbivore diet networks** (Pansu et al. 2019 and follow-ups). Herbivore × plant metabarcoding: a
  two-level subweb. The reintroduced predators (wild dog, leopard, hyena; from 2018) have no matrix. **Rejected
  (partial two-level subweb).** It could feed a labelled composite under `theme-savanna-megafauna`.
- **Lake Chilwa, Lake Malombe, Shire River, Cahora Bassa:** no web, Ecopath model or diet matrix found. **No lead.**
