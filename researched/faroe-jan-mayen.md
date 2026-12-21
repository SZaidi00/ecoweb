# Faroe Islands & Jan Mayen — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `faroe-jan-mayen` (P2)
**Verdict:** one **Tier 2** candidate, `faroe-shelf-ecopath`, with an open EcoBase model read in full. There are no
terrestrial, freshwater or Jan Mayen leads.

**Scope:** the Faroe shelf, seabird cliffs and Jan Mayen tundra. Svalbard is covered by the tundra-boreal sweep.
Search box: lat 61 to 72, lon −12 to −5.

## Sweep log
- **Web of Life, Mangal, GATEWAy** (box, plus keywords faroe, jan mayen, torshavn) → 0.
- **EcoBase** (box):
  - **46** Faroe Islands 1997 (Zeller & Reinert 2004; 20 groups; dissemination true);
  - 416 Faroe Islands 1961 (Christensen; 20 groups; withheld);
  - Iceland 66/68/227 and Norwegian/Barents 426 belong to other rows.
- **Web search** (verbatim):
  `"Jan Mayen" OR "Faroe Islands" terrestrial OR freshwater OR seabird "food web" trophic network lake tundra invertebrates`
  → no terrestrial or freshwater web. Hits:
  - the ICES Faroes ecosystem overview;
  - a 2025 *Front. Mar. Sci.* Faroe-shelf seabird/lower-trophic paper (correlative);
  - seabird-subsidy studies (Greenland little auk; Sci. Rep. 2020, location unconfirmed).

## Candidates

### faroe-shelf-ecopath — Tier 2 (score 10)
- **Source:** Zeller D., Reinert J. 2004. Modelling spatial closures and fishing effort restrictions in the Faroe
  Islands marine ecosystem. *Ecological Modelling* 172:403–420. EcoBase **46** (1997 model; XML sha256 faac777d…).
- **Read:** **20 groups and 126 non-zero diet links**. All diets plus imports sum to 1.
- **Nodes:**
  - mammals and birds: toothed mammals (pilot whales etc.), baleen whales, seabirds;
  - fish: cod, haddock, saithe, redfish, Greenland halibut, blue whiting, herring, mackerel, other demersal, other pelagic, other deep-water;
  - invertebrates: nekton, benthos, large/small zooplankton;
  - basal: phytoplankton, detritus.
- **Story:** the Faroese "fishing days" effort-control system and spatial closures. It has a seabird and pilot-whale top.
- **Scores:** data 3 · story 2 · geography 1 (North Atlantic shelf; Iceland, Barents and Celtic are well covered) · cost 3 · recognition 1 = **10**.
- The 1961 companion (EcoBase 416) is withheld and not ledgered.

## Not found
- Jan Mayen tundra and lakes, Faroese freshwater, seabird-cliff terrestrial webs: no data. This is a gap.
