# India west coast (Kerala, Goa, Gujarat shelves) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `india-west-coast-shelf` (P3)
**Verdict:**
- **Tier 2:** `zuari-estuary-ecopath` (10).
- **Appendix:** `ulhas-estuary-ecopath` (diet matrix in a Springer supplement; local-retry).
- **Rejected:** `goa-cage-culture-ecopath` (12 groups).
- **Not found:** no Gujarat or NE Arabian Sea shelf model.

**Scope:** the Kerala and NE Arabian Sea Ecopath models.
- `karnataka-arabian-sea` is blocked (A2).
- `kerala-shelf-ecopath` (Lenfest 2021) is already ledgered as appendix, from `india-western-ghats`.
- Zuari and Mumbai (Ulhas) were forwarded here from `india-east-coast-lagoons`.

**Search box:** lat 8 to 24, lon 66 to 77.5.

## Sweep log
- **`geo.py 8 24 66 77.5 "India,Kerala,Goa,Gujarat,Arabian,Mumbai,Zuari,Mandovi,Kutch,Cochin,Karwar"`:**
  - **EcoBase:**
    - 574 Arabian Sea (Karnataka; this is `karnataka-arabian-sea`, blocked).
    - 147 Southwest coast of India, 11 groups.
    - 229 Veli Lake, already rejected.
    - 524 Parangipettai, an east-coast shelf model outside this row.
  - **Mangal:** 101 Cochin backwater (already rejected) and 1512 Kelavarapalli reservoir (inland Tamil Nadu, outside this row).
  - **Web of Life, GATEWAy:** nothing in scope.
- **CMFRI eprints, opened (open PDFs):**
  - **15543:** Sreekanth G.B., Chakraborty S.K., Jaiswar A.K., Zacharia P.U., Mohamed K.S., Francour P. 2020. Trophic network and food web characteristics in a tropical monsoonal estuary: a comparison with other estuarine systems. *Indian J. Geo-Mar. Sci.* 49(5):774–789. PDF: eprints.cmfri.org.in/15543/1/IJMS_2020_Zacharia P U.pdf.
  - **19675:** Lal D.M., Sreekanth G.B., Shivakrishna A., Ratheesh Kumar R., Nayak B.B., Abidi Z.J. et al. 2021. Ecosystem health status and trophic modeling of an anthropogenically impacted small tropical estuary along India's west coast. *Environ. Sci. Pollut. Res.* 28:35073–35093. DOI 10.1007/s11356-021-12857-2.
- **Web search** (verbatim):
  `Ecopath model north-eastern Arabian Sea Gujarat OR Maharashtra OR Goa shelf trophic model functional groups CMFRI`
  → the Karnataka model (blocked), the SW coast 11-group model, the Kerala Lenfest report (already ledgered) and a Goa small-scale aquaculture Ecopath (*Indian J. Fish.*, CMFRI eprint 14741, 12 groups). **No Gujarat or Maharashtra shelf model.**

## Tier 2

### zuari-estuary-ecopath — Tier 2 (score 10)
- **Source:** Sreekanth et al. 2020, *IJMS* 49(5):774–789 (above). Open PDF in the CMFRI repository.
- **Read:**
  - **Table 1:** 22 groups.
    - Top predators: birds, dolphins, large pelagics (barracuda, seer), rays and skates.
    - Fish: benthopelagics, large, medium and small benthic carnivores, piscivores (halfbeaks), mackerel, clupeids and anchovies, benthic omnivores (mullets, soles, gobies).
    - Invertebrates: cephalopods, crabs, shrimps, heterotrophic benthos, sessile benthos, jellyfish, zooplankton.
    - Base: benthic producers, phytoplankton, detritus.
  - **Table 2 (diet matrix):** fully printed.
    - The numbered predator columns 2–20 follow the matrix's **row order** (SBC, JF, BD, DO, LP, …, ZP), not the Table 1 numbering.
    - With that mapping every column sums to 1.000, including import.
    - **143 living-prey links.**
- **Size:** 22 groups, usable nearly raw.
- **Story:** a monsoon-driven tropical estuary in Goa, under mining and runoff pressure, with dolphins and birds at the top.
- **Scores:** data 3 · story 2 · geography 1 (estuary) · cost 3 · recognition 1 = **10**.
- **Curation note:** record the column-mapping inference.

## Appendix
- **ulhas-estuary-ecopath** (local-retry; Springer supplement):
  - **Source:** Lal et al. 2021, *ESPR* 28:35073–35093. Ulhas River estuary (Mumbai region).
  - **Read:** 20 groups, from Table 1 (with Bombay duck, croakers and *Acetes*).
  - **Missing:** the diet matrix is in **Supplementary Table S4**, which is not in the CMFRI PDF.
  - **Provisional score:** data 1 · story 2 · geo 1 · cost 3 · rec 1 = **8**.

## Rejected
- **goa-cage-culture-ecopath:** *Indian J. Fish.* (CMFRI eprint 14741), a small-scale coastal aquaculture system in Goa, 12 groups (below 15).
- **southwest-india-coast-ecopath:** EcoBase 147, 11 groups. Not ledgered.

## Local retry
- Springer ESM for DOI 10.1007/s11356-021-12857-2, Supplementary Table S4 (the Ulhas diet matrix).
