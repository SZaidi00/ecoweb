# Nigeria & Benin — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `nigeria-benin` (P2; lead in B4: "Lake Nokoué (EcoBase 511/514), Nigeria
EEZ (408)")
**Verdict:** one **Tier 2** candidate (`nokoue-lagoon-ecopath`). The Niger Delta Ecopath (23 groups) is local-retry.
Small shelf and estuary models were rejected or set to appendix.

**Scope:** the Niger Delta mangroves, Lake Nokoué, Kainji Lake, Lagos Lagoon. Search box: lat 4 to 14, lon 2.6 to
14.7.

## Sweep log
- **Web of Life, Mangal, GATEWAy** (box, plus keywords nokoue, kainji, lagos, niger delta, nigeria, benin) → 0.
- **EcoBase** (box) →
  - **511 Benin shelf** (Fiogbe 2011, 13 groups, dissemination false);
  - **517 Nigeria shelf** (Williams & Abioye 2011, GCLME report; 15 groups, dissemination false);
  - 283 Lake Chad (already ledgered as `lake-chad-ecopath`);
  - 28/29 (open ocean).
  - The B4 "514" and "408" were not in this box listing. 408 is the Beibu Gulf (China) in EcoBase, so the B4 ID was a
    mis-ID.
- **Web search** (verbatim):
  `Ecopath OR "food web" OR "trophic model" "Lagos Lagoon" OR "Kainji Lake" OR "Niger Delta" mangrove OR "Lekki" OR "Ologe" functional groups Nigeria diet matrix`
  → results:
  - a 2014 **Ekperiama (Niger Delta) Ecopath, 23 groups**, diet matrix from local stomach-content literature
    (saspublishers.com article 21239);
  - a "Preliminary Ecopath model of a tropical coastal estuarine ecosystem around bight of Benin, Nigeria" (**14
    groups**);
  - the Adebola dissertation (Nigerian coastal EwE; GMU lab page);
  - an ALR 2004 PDF (alr-journal.org/articles/alr/pdf/2004/02/alr23.pdf), which served a DataDome CAPTCHA. Not
    bypassed; recorded as inaccessible here.
  - Villanueva et al. 2006 and Keta (already handled in `gulf-of-guinea-west`).

## Candidate

### nokoue-lagoon-ecopath — Tier 2 (score 10)
- **Source:** Villanueva et al. 2006, *Ecol. Model.* 197:461–477, DOI 10.1016/j.ecolmodel.2006.03.016.
  - The same open Archimer AAM as `ebrie-lagoon-ecopath` (sha256 f1688374…).
  - **Table 4**, "Diet matrix composition (%) of groups considered in Lake Nokoué model": **31 groups**.
    - 23 fish taxa (incl. *Ethmalosa fimbriata*, *Sarotherodon melanotheron*, *Tilapia guineensis*, *Chrysichthys
      nigrodigitatus*, *Hepsetus odoe*, *Gobionellus occidentalis*);
    - shrimps, crabs, molluscs, zoobenthos, zooplankton, phytoplankton, phytobenthos, detritus.
    - Text-extractable.
- **Story:** a detritus-driven, brush-park (acadja) fished lagoon. The FCI of 34 % contrasts with 2.7 % in Ébrié.
  The two lagoons form a natural comparison pair.
- **Aggregation:** 23 fish → about 10 to 12 guilds, plus 8 invertebrate and basal groups → about 18 to 20 nodes.
- **Scores:** data 3 · story 2 · geography 2 · cost 2 · recognition 1 = **10**.

## Access-blocked leads
- **niger-delta-ekperiama-ecopath:** 23 groups with locally sourced diets. The full citation is not yet confirmed
  (2014). The host (saspublishers.com) is blocked here, and no host request was made (the user is asleep).
  **Appendix (access), local-retry, provisional 10** (data 2 · story 2 · geography 2 · cost 3 · recognition 1).
- **nigeria-shelf-ecopath-2005** (EcoBase 517): 15 groups, dissemination false, GCLME report. **Appendix (access).**

## Leads screened and rejected
- **benin-shelf-ecopath** (EcoBase 511): 13 groups. **Rejected.**
- **bight-of-benin-estuary-ecopath:** 14 groups. **Rejected (richness).**
- Kainji Lake, Lagos Lagoon: nothing found.

## Local retry
- saspublishers.com/article/21239/download (Ekperiama Ecopath; confirm 23 groups and the diet table).
- alr-journal.org/articles/alr/pdf/2004/02/alr23.pdf (CAPTCHA; identify the paper).
