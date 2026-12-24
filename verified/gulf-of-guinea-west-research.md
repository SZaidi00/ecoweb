# Côte d'Ivoire, Ghana, Togo, Liberia (west Gulf of Guinea) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `gulf-of-guinea-west` (P2)
**Verdict:** one **Tier 2** candidate (`ebrie-lagoon-ecopath`). `keta-lagoon-ecopath` is local-retry (the host reset
the connection). Several small shelf and lagoon Ecopaths were rejected on richness.

**Scope:** Ébrié Lagoon, Volta Lake, Keta Lagoon, the Togo shelf, Sapo / Upper Guinea forest. Search box: lat 4.3 to
10.8, lon −8.6 to 1.9. `gulf-of-guinea-shelf` (EcoBase 388/408) is already ledgered.

## Sweep log
- **Web of Life, Mangal, GATEWAy** (box, plus keywords ebrie, volta, keta, ghana, ivoire, togo, liberia, sapo) → 0.
- **EcoBase** (box) →
  - **224 Sakumo Lagoon** (Ghana, 13 groups, dissemination false);
  - **515 Ghana shelf** (13, false);
  - **513 Liberia shelf** (14, true);
  - **516 Togo shelf** (Sedzro 2011, GCLME workshop; 16 groups; dissemination false);
  - 511 Benin (13; belongs to `nigeria-benin`);
  - 135/136 Sierra Leone (44 groups, open; out of box/row; Sierra Leone row);
  - 28/29, 118 (regional or open ocean); 125 Ria Formosa (keyword noise).
  - The B4 note's IDs (Togo shelf 388, Ébrié 611) were requested directly via `soap-client.php`. Both return "Datas for
    this model are not available" (withheld), so the open AAM below is the data route.
- **Web search** (verbatim):
  `Ecopath "Ebrie lagoon" OR "Volta Lake" OR "Lake Volta" OR "Keta Lagoon" OR "Bui reservoir" OR "Weija" trophic model functional groups Ghana Côte d'Ivoire`
  → results:
  - Villanueva et al. 2006 (Ébrié and Nokoué; Archimer AAM);
  - Keta Lagoon 2024 EwE, 17 groups (*W. Afr. J. Appl. Ecol.*, journals.ug.edu.gh article 3152);
  - Mensah et al. 2019, Lake Volta Ecopath (cited only);
  - Abobi et al. 2021, Tono/Bontanga/Golinga reservoirs EwE (northern Ghana; AGRIS record);
  - UAC Benin dspace;
  - HAL hal-01483093.

## Candidate

### ebrie-lagoon-ecopath — Tier 2 (score 10)
- **Source:** Villanueva M.C., Lalèyè P., Albaret J.-J., Laë R., Tito de Morais L., Moreau J. 2006, "Comparative
  analysis of trophic structure and interactions of two tropical lagoons", *Ecol. Model.* 197(3–4):461–477, DOI
  10.1016/j.ecolmodel.2006.03.016.
  - Open author manuscript on Archimer (archimer.ifremer.fr/doc/00000/2009/1631.pdf), 574,196 B, sha256 f1688374…,
    52 pp.
- **Matrix:** **Table 3** is the "Diet matrix composition (%)" for the Ébrié model: **42 groups**.
  - 34 fish taxa (e.g. *Sphyraena afra*, *Pseudotolithus* spp., *Ethmalosa fimbriata*, *Sarotherodon melanotheron*,
    *Tilapia guineensis*, *Chrysichthys nigrodigitatus*, *Hydrocynus forskahlii*);
  - shrimps, crabs, molluscs, zoobenthos, zooplankton, phytoplankton, phytobenthos, detritus.
  - The text layer is extractable. The column alignment must be checked against a page render in Stage 2. The diets
    were compiled from site studies (Villanueva 2004 thesis).
- **Aggregation:** 34 fish → about 12 to 15 guilds (piscivores, sciaenids, clupeids, mullets, tilapiines, catfish,
  gobies/eleotrids, …) plus the 8 invertebrate and basal groups → about 20 to 23 nodes. Pooling must follow the salmon
  rule (weights combined by source biomass only if the source gives it; otherwise binary union).
- **Story:** West Africa's largest lagoon. The phytoplankton pathway dominates, in contrast to detritus-driven Nokoué.
  The bonga shad (*Ethmalosa*) is a hub prey.
- **Scores:** data 3 · story 2 · geography 2 (first West African lagoon; estuary is heavily represented) · cost 2 ·
  recognition 1 = **10**.
- **Forward:** the same paper's **Table 4** has the Lake Nokoué (Benin) model (**31 groups**). It belongs to the
  `nigeria-benin` row and is not ledgered here.

## Access-blocked lead

### keta-lagoon-ecopath — appendix (access: network), provisional score 10
- 2024 EwE, 17 functional groups, open-access journal (UG). The connection was reset by the host (`SSL_connect:
  Connection reset by peer`); it was not retried further.
- Provisional scores: data 2 · story 2 · geography 2 · cost 3 · recognition 1 = 10.

## Local retry
- journals.ug.edu.gh/index.php/wajae/article/download/3152/1579 (Keta Lagoon PDF): read the diet matrix and confirm the
  17 groups.
- Abobi et al. 2021 (Tono/Bontanga/Golinga reservoirs) and Mensah et al. 2019 (Lake Volta): find the full citations and
  group counts. Low priority.

## Leads screened and rejected
- **sakumo-lagoon-ecopath** (EcoBase 224): 13 groups. **Rejected.**
- **ghana-shelf-ecopath-2005** (EcoBase 515): 13 groups. **Rejected.**
- **liberia-shelf-ecopath** (EcoBase 513): 14 groups. **Rejected.**
- **togo-shelf-ecopath** (EcoBase 516): 16 groups, but dissemination false, and the source is a GCLME workshop report
  with access unknown. **Appendix (access).**
- Sapo / Upper Guinea forest: nothing found.
