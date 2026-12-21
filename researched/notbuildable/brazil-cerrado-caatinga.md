# Brazil: Cerrado & Caatinga — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `brazil-cerrado-caatinga` (P1)
**Verdict:** NOT BUILDABLE as swept, pending a high-priority access check. `sitios-novos-reservoir-ecopath` (a Caatinga
semiarid reservoir) is an appendix (access), **local-retry**, provisional score 13, and would be Tier 1 if ≥15 groups
are confirmed. Web of Life FW_002 was rejected (richness).

**Scope:** the Cerrado savanna, the Caatinga dry forest, Emas NP, the São Francisco River. Search box: lat −24 to −2.5,
lon −50 to −35. This box overlaps coastal rows.

## Sweep log
- **Web of Life** (box) → **FW_002** "Cerrado River, Brazil".
  - Source: Angelini R., Aloisio G.R., Carvalho A.R. 2011, "Mixed food web control and stability in a Cerrado river
    (Brazil)", *Pan-Am. J. Aquat. Sci.* 5(3):421–431.
  - The network was downloaded via `get_networks.php?network_name=FW_002`: 38 weighted links and **14 nodes including
    "Import"**, so 13 real nodes (7 fish species plus detritus ×2, macrophytes, phytoplankton, zooplankton, terrestrial
    invertebrates).
  - The coordinates (−24.05, −49.35) put it in Paraná state, at the edge of the Cerrado.
  - **Rejected (richness).**
- **Mangal** (box) →
  - Motta & Uieda 2005, Potreirinho Creek stream web (SP, Atlantic-forest/Cerrado transition; dataset 145; see below);
  - bromeliad pollination (dataset 59) and Catimbau oil-flower bees (dataset 60): mutualistic, rejected.
- **GATEWAy** (box) → Brazilian tide-pool webs (SP and CE coasts; Mendonça et al. 2018 lineage; marine, 12 to 49
  nodes). They belong to `brazil-atlantic-coast` and `brazil-northeast-coast` and are **forwarded**, not ledgered here.
- **EcoBase** (box) → nothing inland.
- **Web search** (verbatim):
  - `Ecopath OR "food web" "São Francisco River" OR "Três Marias" OR "Sobradinho" OR Caatinga OR Cerrado reservoir OR stream trophic model functional groups diet`
    → results:
    - Sítios Novos (Ceará) Ecopath (Bezerra et al.);
    - a UFRN repository item "Trophic models in Neotropical reservoirs: testing hypotheses on the relationship between
      aging and maturity" (a multi-reservoir NE Brazil set);
    - a lower São Francisco *Metynnis* diet study (single species);
    - Santa Cruz Channel estuary Ecopath (Sergipe; another row);
    - a Paraná 30-reservoir standardized Ecopath set (Lima et al. 2020, *Ecol. Indic.*; Paraná, out of row).
  - `Bezerra Angelini Vitule Coll 2018 "Sítios Novos" reservoir Ecopath "functional groups" OR "compartments" drought invasive`
    → UFC article and dissertation PDFs; UFRN record "Assessing fishing impacts in a tropical reservoir through an
    ecosystem modeling approach" (a different NE reservoir; not identified).
- **Crossref:** Bezerra L.A.V., Angelini R., Vitule J.R.S., Coll M., Sánchez-Botero J.I., "Food web changes associated
  with drought and invasive species in a tropical semiarid reservoir", *Hydrobiologia* 817:475–489 (online 2017-11-10),
  DOI 10.1007/s10750-017-3432-8. Licence: Springer TDM, so it is paywalled.

## Candidate (access-blocked)

### sitios-novos-reservoir-ecopath — appendix (access), provisional score 13
- A Caatinga (semiarid) reservoir, 16.48 km². There are three EwE models (dry, wet, annual) built from local sampling
  of birds, insects, fishes and gut contents, and landings.
- Key groups: non-native fishes, birds, insects. Story: drought makes the web detritus-based, and nutrient cycling runs
  through invaders.
- The group count is unconfirmed. Local multi-taxon sampling suggests ≥15.
- Provisional scores: data 3 · story 3 · geography 3 (first semiarid South American freshwater web) · cost 3 ·
  recognition 1 = 13.

## Local retry (high priority)
- **repositorio.ufc.br/bitstream/riufc/63317/1/2017_art_lavbezerra.pdf** (the open article PDF) and
  **repositorio.ufc.br/ri/bitstream/riufc/19390/1/2015_dis_lavbezerra.pdf** (Bezerra 2015 MSc dissertation). The
  host is blocked here, and no host request was made (the user is asleep). Read the functional-group table and the
  diet matrix. Also check the supplement for the dry and wet models.
- **repositorio.ufrn.br** items d3440cab-… (same article), 35191e09-… ("Assessing fishing impacts in a tropical
  reservoir…") and 9ae5075b-… ("Trophic models in Neotropical reservoirs…"). These may hold further NE Brazil
  (Caatinga) reservoir models.

## Leads screened and rejected
- **cerrado-river-fw002** (Angelini et al. 2011): 13 real nodes. **Rejected (richness).**
- **Potreirinho Creek** (Motta & Uieda 2005, Mangal 1530): a São Paulo stream, ecotone. Not in the Cerrado/Caatinga
  core and not ledgered here. It belongs to the `brazil-atlantic-coast` sweep.
- Emas NP, Cerrado terrestrial, Três Marias, Sobradinho: nothing found.
