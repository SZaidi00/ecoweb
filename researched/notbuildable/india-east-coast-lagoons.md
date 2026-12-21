# India east coast lagoons — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `india-east-coast-lagoons` (P2)
**Verdict:** NOT BUILDABLE as swept, pending a high-priority local retry. `chilika-lagoon-ecopath` (22 groups) is an
appendix (access: host unreachable), **local-retry**, provisional score 11.

**Scope:** Chilika, Pulicat, Kolleru, the Godavari delta (Coringa). Search box: lat 13 to 21, lon 79 to 87.5.

## Sweep log
- **Web of Life, Mangal, GATEWAy, EcoBase** (box, plus keywords chilika, pulicat, kolleru, godavari, krishna) → 0.
- **Web search** (verbatim):
  - `Chilika lagoon Ecopath model 22 functional groups Regional Studies in Marine Science 2020 krishi.icar.gov.in` →
    - Behera et al. 2020, "Trophic fingerprinting of Chilika, a Ramsar site and the largest lagoon of Asia using
      Ecopath", *Reg. Stud. Mar. Sci.* 37:101328: **22 functional groups**, EwE 6.5, pedigree 0.5. A KRISHI
      repository PDF exists.
    - A follow-up *Phragmites karka* invasion EwE (23 groups; *Environ. Monit. Assess.* 2023, s10661-023-11501-5).
  - `Ecopath OR "trophic model" OR "food web" "Pulicat" OR "Kolleru" OR "Godavari estuary" OR "Coringa" OR "Vembanad" OR "Muthupet" India functional groups`
    → no model for the named east-coast sites. West-coast hits are forwarded to `india-west-coast-shelf` (P3):
    - Zuari estuary, Goa (22 groups; CMFRI eprint 15543);
    - a Mumbai-area estuary (20 groups; *ESPR* 2021, CMFRI eprint 19675);
    - the SW coast CMFRI 2003 model (11 groups).
- **Download attempt:**
  krishi.icar.gov.in/jspui/bitstream/123456789/51649/2/Trophic-fingerprinting-of-Chilika--a-Ramsar-site-and_2020_Regional-Studies-i.pdf
  → proxy `connect_unreachable` (HTTP 502). The host is allowed but down or unreachable, so this is a network failure.

## Candidate (access-blocked)

### chilika-lagoon-ecopath — appendix (access: host unreachable), provisional score 11
- 22 groups. Asia's largest brackish lagoon, a Ramsar site, with Irrawaddy dolphins, a large lagoon fishery, and a
  *Phragmites* invasion scenario (the 2023 follow-up).
- Provisional scores: data 2 (matrix unseen) · story 3 · geography 1 (estuary heavily represented; first South Asian
  lagoon) · cost 3 · recognition 2 = 11. This would become Tier 2 once the diet table is read.

## Local retry (high priority)
- The KRISHI PDF above (ICAR repository; the author's accepted version is likely). Read the 22-group list and the diet
  composition table.
- The 2023 *Phragmites* paper (Springer, paywalled): only if the 2020 matrix is unavailable.

## Leads screened and rejected (not ledgered)
- Pulicat, Kolleru, Godavari and Coringa: nothing found.
