# Belgium & Luxembourg — Stage 1 sweep: not buildable

**Researched:** 2026-12-21 · **Part D row:** `belgium-luxembourg` (P3)
**Verdict:** **not buildable** this pass.
- No Tier 1/2 candidate was confirmed.
- **Appendix:** `southern-bight-ewe` and `belgian-north-sea-ecopath-1991` (both local-retry on `www.vliz.be`; matrices not seen).

**Scope:** the Scheldt estuary (Belgian part), Ardennes streams and the Belgian coast.
- `westerschelde-food-chains` (Netherlands/Belgium) was rejected.
- The North Sea Ecopaths (1981, 1991) are ledgered from `england-wales`.

**Search box:** lat 49.4 to 51.6, lon 2.5 to 6.6.

## Sweep log
- **`geo.py 49.4 51.6 2.5 6.6 "Belgium,Belgian,Luxembourg,Scheldt,Schelde,Ardennes,Meuse,Zeebrugge,Ostend,Antwerp,Flanders,Yser"`:**
  - **Mangal, Web of Life, GATEWAy:** nothing.
  - **EcoBase:**
    - 789, Eastern English Channel and southern North Sea (France; 52 groups; a *J. Mar. Syst.* 2026 DOI). A French-coast model, outside this row, and very large.
    - North Sea 114/457/293, already covered.
- **Web search** (verbatim):
  `"Belgian part of the North Sea" OR "Scheldt estuary" OR "Zeeschelde" OR Ardennes stream food web Ecopath OR "trophic network" OR "food web" diet matrix`
  → hits:
  - a Belgian North Sea Ecopath with a 1991 baseline (pre-doctoral presentation; VLIZ);
  - a Southern Bight of the North Sea EwE technical report, 1991–2023, versions 3 and 4 (VLIZ);
  - a Hamburg dissertation Ecopath for ICES IVb/IVc, the southern North Sea as a whole;
  - a Ghent pelagic-fish selective-feeding thesis (a diet study, not a web);
  - **nothing for the Scheldt or Zeeschelde, or for Ardennes streams.**
- **Blocked:** `www.vliz.be` (proxy 403, four PDFs: imisdocs 414295, 400347, 419162, 357635). Marked local-retry. Which report is which is not known.
- **Luxembourg:** no web found.

## Appendix
- **southern-bight-ewe** (local-retry):
  - **Source:** Southern Bight of the North Sea EwE technical report, 1991–2023 (versions 3 and 4; authors and year to confirm).
  - **Status:** group count and diet table not seen.
  - **Provisional:** marine, and it overlaps the ledgered North Sea models, so geography 1. No score until seen.
- **belgian-north-sea-ecopath-1991** (local-retry):
  - **Source:** a Belgian-part-of-the-North-Sea Ecopath, 1991 baseline. Only a presentation was found; any formal publication is to be located.
  - **Status:** no score.

## Local retry
- `https://www.vliz.be/imisdocs/publications/ocrd/414295.pdf`, `.../400347.pdf`, `.../ocrd/419162.pdf`, `.../ocrd/357635.pdf`: identify the Southern Bight EwE report(s) and any Belgian Ecopath publication. Read the group list and diet matrix.
