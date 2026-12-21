# Hungary — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `hungary` (P1)
**Verdict:** NOT BUILDABLE as swept. The 2022 Balaton Ecopath was rejected (8 nodes). The original Bíró 2002 model is
an unconfirmed appendix lead (**local-retry**, low priority).

**Scope:** Lake Balaton, the Hortobágy puszta, Kiskunság. Search box: lat 45.7 to 48.6, lon 16.1 to 22.9.

## Sweep log
- **Web of Life, Mangal, GATEWAy** (box, plus keywords balaton, hortob, kiskuns) → 0. Kopelke sawfly webs were
  filtered.
- **EcoBase** (box) → only 419/421 N-Central Adriatic (Italy row). No Balaton model is deposited.
- **Web search** (verbatim):
  - (in the `alpine-europe` sweep) `Ecopath model "Lake Geneva" OR ... diet matrix` → Patonai & Fábián 2022 (Balaton).
  - (in the `balkans-west` sweep) → Specziár et al. 2025, *Rev. Fish Biol. Fish.* (Balaton fish isotope trophic
    models).
  - `Lake Balaton Ecopath model Bíró 2002 functional groups OR Specziár 2025 trophic organisation fish Balaton diet matrix`
    → confirms that the 2022 paper reuses the Bíró (2002) diet matrix, aggregated to 8 nodes.
- **Crossref:** Patonai K. & Fábián G. 2022, "Comparison of three modelling frameworks for aquatic ecosystems: practical
  aspects and applicability", *Community Ecology* 23:439–451, DOI 10.1007/s42974-022-00117-3 (CC BY 4.0). A Crossref
  query for Bíró 2002 returned no match.

## Leads screened
- **balaton-ecopath-2022** (Patonai & Fábián 2022): 8 nodes (6 aggregate groups plus 2 main fish species). **Rejected
  (richness).** The Springer full text is behind a bot challenge; it was not needed, because the node count is stated in
  the abstract and summary.
- **balaton-ecopath-biro-2002:** the original Bíró (2002) Balaton Ecopath. Its full citation, group count and access
  are unknown. The 2022 paper aggregated 7 minor fish species into "Other Fishes", so the original may be richer (about
  15 groups is plausible). **Appendix (unconfirmed).**
- **Specziár et al. 2025:** stable-isotope mixing models of resource use for the Balaton fish community. These are
  fish-to-resource proportions, not a whole-web matrix. Not ledgered. The open PDF at real.mtak.hu is blocked here.
- **Hortobágy, Kiskunság:** nothing found.

## Local retry
- Read the Patonai & Fábián 2022 reference list (open CC BY; link.springer.com/article/10.1007/s42974-022-00117-3) to
  get the full Bíró 2002 citation. Then check that paper's group count and diet table.
- Optionally read Specziár et al. 2025 (real.mtak.hu/245231/1/Specziaretal-trophicorganisation.pdf) for any
  fish × resource diet table.
