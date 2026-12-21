# Northeast Brazil coast — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `brazil-northeast-coast` (P3)
**Verdict:**
- **Tier 1:** `rocas-atoll-reef-ewe` (12).
- **Tier 2:** `sirinhaem-estuary-ecopath` (10) and `ceara-tide-pool-webs` (10).
- **Appendix:** `santa-cruz-channel-ecopath` (diet in an Elsevier supplement; local-retry) and `east-brazil-shelf-1970s-ecopath` (not disseminated; size).
- **Addendum (off-row):** the access block on `sitios-novos-reservoir-ecopath` is resolved through EcoBase 744. Promoted to Tier 1 (see below).
- **Not found:** nothing for Abrolhos, Fernando de Noronha or Mundaú–Manguaba.

**Scope:** Abrolhos, Fernando de Noronha and the Mundaú–Manguaba lagoons.
**Search box:** lat −18.5 to −2, lon −45 to −32.

## Sweep log
- **`geo.py -18.5 -2 -45 -32 "Abrolhos,Noronha,Rocas,Pernambuco,Bahia,Ceará,Tamandaré,Itamaracá,Santa Cruz,Potiguar,Paraíba,Alagoas,Sergipe,Todos os Santos"`:**
  - **EcoBase:**
    - **758 Rocas Atoll** (2012; 28 groups; *Ecosystems*, DOI 10.1007/s10021-021-00691-z).
    - **743 Sirinhaém River estuary** (2013; 25 groups; Lira et al. 2018, *J. Mar. Syst.*, DOI 10.1016/j.jmarsys.2018.02.007).
    - **744 Sítios Novos reservoir** (2011; 31 groups; Bezerra et al., *Hydrobiologia*, DOI 10.1007/s10750-017-3432-8). Inland Ceará, so off-row.
    - 430 East Brazil shelf 1970 (Freire 2005; 41 groups; not disseminated).
    - Off-row: 290 (Mexico) and 28/29 (Central Atlantic).
  - **GATEWAy:** 16 Ceará tide-pool webs (FX A/B P1–P4 and GJ A/B P1–P4, near −3.22, −39.25), 23–49 nodes.
  - **Mangal:** 929, Catimbau oil-flower–bee network (mutualism, inland; rejected).
  - **Web of Life:** nothing.
- **EcoBase diet checks** (proportion + import ≈ 1): 758, 743 and 744 have no group off by more than 0.02.
- **Web search** (verbatim):
  `Abrolhos OR "Fernando de Noronha" OR "Mundaú" OR "Manguaba" Ecopath OR "food web" trophic model functional groups diet`
  → **nothing for Abrolhos, Noronha or Mundaú–Manguaba.** Hits:
  - the Santa Cruz Channel (Itamaracá, Pernambuco) Ecopath: Lira A.S. et al. 2022, *ECSS* 277:108040. Opened as the Archimer author manuscript (38 pp).
  - the Sirinhaém EwE (EcoBase 743).
  - a NE Brazil shelf climate-and-fishing EwE (AGRIS record only; not opened).
  - Freire, Christensen & Pauly (East Brazil LME, 41 groups).
  - Araçá Bay (São Paulo; off-row).
  - The HAL copy (`hal.umontpellier.fr`) was blocked, but the Archimer copy of the same paper was read instead, so no local retry is needed for the text.
- **Santa Cruz Channel model, from the Archimer AAM:** 32 functional groups. The diet matrix is "Supplementary Table S1" (Elsevier ESM), which is **not in the AAM**.

## Tier 1

### rocas-atoll-reef-ewe — Tier 1 (score 12)
- **Source:** *Ecosystems* (2021/22), DOI 10.1007/s10021-021-00691-z. A near-pristine reef food web under 21st-century ocean warming. The EcoBase contact is L. Capitani; the full author list and title are to confirm. EcoBase **758**.
- **Read:** **28 groups and 130 links**, diets clean.
  - Sharks: lemon shark *Negaprion brevirostris*, nurse shark *Ginglymostoma cirratum*.
  - Endemic fish: the damselfish *Stegastes rocasensis* and the Noronha wrasse *Thalassoma noronhanum*.
  - Other fish: *Lutjanus jocu*, *Cephalopholis fulva*, *Melichthys niger*, *Sparisoma*, *Acanthurus*, *Kyphosus*, *Mulloidichthys*, *Holocentrus*, *Abudefduf*, grunts, carangids.
  - Others: turtles, seabirds, spiny lobster *Panulirus*, cephalopods, the coral *Siderastrea stellata*, the alga *Digenea simplex*, turf algae, zooplankton, phytoplankton, detritus.
- **Size:** use nearly raw.
- **Story:** the only atoll in the South Atlantic and Brazil's first marine reserve, a near-pristine reef with a lemon-shark nursery.
- **Scores:** data 3 · story 3 · geography 1 · cost 3 · recognition 2 = **12**.

## Tier 2
- **sirinhaem-estuary-ecopath (10):**
  - **Source:** Lira A.S. et al. 2018, *J. Mar. Syst.*, DOI 10.1016/j.jmarsys.2018.02.007. EcoBase **743**.
  - **Read:** **25 groups and 154 links**, diets clean. Groups include snook, snapper, croaker, drum, grunts, mojarras, mullet, sardines, catfish, puffer, flatfish, blue crab, fiddler crabs, shrimp, bivalves, gastropods, polychaetes, epiphyton and microphytobenthos.
  - **Story:** a small mangrove estuary under sugar-cane pressure.
  - **Scores:** data 3 · story 2 · geo 1 · cost 3 · rec 1 = **10**.
- **ceara-tide-pool-webs (10):**
  - **Source:** Mendonça V. et al. 2018, the same tide-pool study as `sao-paulo-tide-pool-webs`. GATEWAy, 16 pools.
  - **Read:** 23–49 nodes per pool. FX series: 46, 45, 36, 27, 31, 45, 48, 49. GJ series: 31, 30, 23, 25, 40, 33, 27, 23.
  - **Scores:** data 3 · story 2 · geo 1 · cost 3 · rec 1 = **10**.

## Appendix
- **santa-cruz-channel-ecopath** (local-retry: Elsevier ESM):
  - **Source:** Lira A.S., Lucena-Frédou F., Figueiredo Lacerda C.H., Eduardo L.N., Ferreira V., Frédou T., Ménard F., Angelini R., Le Loc'h F. 2022. Effect of fishing effort on the trophic functioning of tropical estuaries in Brazil. *ECSS* 277:108040. DOI 10.1016/j.ecss.2022.108040.
  - **Read:** 32 groups. The diet matrix is in Supplementary Table S1, which was not seen.
  - **Provisional score:** data 1 · story 2 · geo 1 · cost 2 · rec 1 = **7**.
- **east-brazil-shelf-1970s-ecopath:** EcoBase 430 (Freire 2005, UBC thesis; Freire, Christensen & Pauly), 41 groups. Not disseminated; size.

## Addendum — `sitios-novos-reservoir-ecopath` (row `brazil-cerrado-caatinga`)
- The earlier sweep (`researched/notbuildable/brazil-cerrado-caatinga.md`) held this as appendix: access blocked, local-retry, **provisional 13**.
- **EcoBase 744 is disseminated** (Bezerra L.A.V. et al., *Hydrobiologia*, DOI 10.1007/s10750-017-3432-8; the EcoBase record carries drought forcing functions).
- **Read:** **31 groups and 176 links**, diets clean.
  - Fish: native and introduced, including *Arapaima gigas* in four stanzas, *Cichla* (juvenile and adult), Nile tilapia (juvenile and adult), *Astyanax*, *Leporinus piau*, *Poecilia*.
  - Birds: great egret, snowy egret, Neotropic cormorant, striated heron, crested caracara, other birds.
  - Invertebrates: shrimp, the invasive snail *Melanoides tuberculata*, insects, cladocerans, copepods, ostracods, rotifers.
  - Base: phytoplankton, detritus.
- **Result:** the access block is resolved, and the matrix is obtainable from EcoBase.
- **Ledger change:** the existing row is promoted to **Tier 1**, keeping the earlier provisional score of 13 now that data is confirmed. The 2017 *Hydrobiologia* paper itself was not re-opened.
