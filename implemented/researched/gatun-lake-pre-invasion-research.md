**Revisit of:** researched/notbuildable/panama.md (Part B, saturation gate lapsed 2026-12-20)

# Gatun Lake before the peacock-bass invasion, Panama — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`gatun-lake-pre-invasion`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1** (`researched/notbuildable/panama.md`): appendix (freshwater saturation). Scores 2, 3, 3, 3, 3 = 14.
  "Outstanding cascade narrative … The database web is explicitly the pre-invasion network; do not add peacock bass."
- **Stage 2:** none (ledger Verified column is "—").

**Duplicate check:** no Gatun web in `data/webs/` (`grep -il gatun data/webs/*/*.json` → 0). Not built.

## Sweep log
- `GET https://mangal.io/api/v2/network/1511` → `zaret_paine_1973`, dataset 127. Description: "Food web structure of a
  tropical lake before invasive specie (Gatun Lake), Panama". Date 1969, `geom: null`, `all_interactions: false`.
  `net.json`, 329 B, sha256 `c6c654cd…c9b7`.
- `GET https://mangal.io/api/v2/reference/126` → Zaret & Paine 1973, *Science* 182(4111):449–455, DOI
  10.1126/science.182.4111.449. `ref.json`, 782 B, sha256 `0d273ea2…e134`.
- `GET https://mangal.io/api/v2/node?network_id=1511&count=1000` → **17 nodes** (`nodes.json`, 6,057 B, sha256
  `6c12f6b0…9dd`).
- `GET https://mangal.io/api/v2/interaction?network_id=1511&count=1000` → **32 links** (`int.json`, 21,793 B, sha256
  `a917b6c4…51ca`). Types: predation 30, herbivory 2. Method: "field observation and gut content" for all 32. Binary.
- The *Science* article is paywalled (AAAS) and was not opened. The Mangal links have not been compared with the paper's
  web figure. That comparison is the main Stage 2 task.

## Candidate

### Gatun Lake pre-invasion web, Panama Canal — `gatun-lake-pre-invasion`
- **Biome / Region:** freshwater (tropical reservoir lake) · Central America (Panama Canal Zone) · **Lat/Lng
  (approx):** 9.10, −79.80. Mangal has no geometry.
- **Source:** Zaret, T.M. & Paine, R.T. (1973). Species introduction in a tropical lake. *Science* 182(4111):449–455.
  DOI 10.1126/science.182.4111.449. Digitised in Mangal (dataset 127 / network 1511 / reference 126).
- **Data access:** ASSUMED. The live Mangal API returns the full node and edge lists (checksums above). The paper is
  paywalled.
- **Raw size:** 17 nodes / 32 directed links. All 17 nodes have at least one link.
  - **Basal:** nannophytoplankton, filamentous green algae, and terrestrial insects (an allochthonous input).
  - **Intermediate:** zooplankton; *Melaniris chagresi* (silverside); seven small fishes:
    - *Astyanax ruberrimus*, *Compsura gorgonae*, *Pseudocheirodon affinis*, *Roeboides guatemalensis* (each eats
      insects + zooplankton);
    - *Gambusia*, *Poecilia mexicana* (insects only);
    - *Cichlasoma maculicauda* (algae).
  - **Top:** *Gobiomorus dormitor* (sleeper; eats *Melaniris*), tarpon (eats *Gobiomorus* + *Melaniris*), black tern
    (eats *Melaniris*), herons and kingfishers (each eats the seven small fishes).
- **Aggregation plan:** → **17 nodes, usable raw** (1:1). This is inside 15–25, so no pooling is needed.
  - Optional lossless pool: the four characids with identical diets and predators (*Astyanax*, *Compsura*,
    *Pseudocheirodon*, *Roeboides*). Not recommended, because it would drop the web to 14 nodes.
  - Herons and kingfishers are already guild nodes in the source. Each needs an aggregation statement.
- **Data type:** qualitative (binary) · **Provenance:** empirical (field observation and gut content)
- **Scores:** data 2 · story 3 · geography 3 · cost 3 · recognition 3 = **14**
- **Tier:** **1**
- **Notes:**
  - **Story 3:**
    - A canonical invasion cascade.
    - *Melaniris* is the hub: it feeds tarpon, sleeper and black tern. When peacock bass (*Cichla*) arrived, *Melaniris*
      and the small fishes collapsed, which affected terns, herons and kingfishers.
    - The web shows that "before" state, so a "what if a new top predator ate *Melaniris*?" removal is natural.
    - **Do not add *Cichla*** or any post-invasion links. The measured web is pre-invasion only.
  - **Data 2:** the web is binary and small (32 links), with `all_interactions: false`. Mangal's species spellings are
    off ("Tarpon alanticus", "Gambusia nicaraguagensis"). Fix them at Stage 3 from the paper, not from memory.
  - **Geography 3:** freshwater is the thinnest biome (4 of 90 webs). This would be the first Central American
    freshwater web and the first tropical lake outside Brazil. The Central American webs already built are estuaries
    (Golfo Dulce, Nicoya, Mexican lagoons) and one Costa Rican forest web (`osa-wet-toad-carrion`).
  - **Recognition 3:** the Panama Canal plus a classic *Science* paper used in textbooks.
  - **Caveat:** at 17 nodes and 32 links it is near the floor. The vertical structure is shallow (3–4 levels).
  - **Tier change:** appendix → **Tier 1** (14). Saturation has lapsed, and the Mangal pull was re-run and inspected node
    by node. Scores are unchanged.
