# Melanesia & West Polynesia (Fiji, Vanuatu, Tonga, Samoa, American Samoa, Wallis & Futuna) — Stage 1 sweep: not buildable

**Researched:** 2026-12-21 · **Part D row:** `melanesia-west-polynesia` (P3)
**Verdict:** **not buildable.**
- No Tier 1/2 candidate was found.
- No new ledger rows were added.

**Scope:** reefs, mangroves and island streams.
- `uvea-atoll` (New Caledonia; Bozec 2004; EcoBase 92) is **already built**. The Uvea lead forwarded from `wio-islands` and `maldives-lakshadweep` therefore needs no action.

**Search box:** lat −23 to −8, lon 165 to −168 (crosses the antimeridian).

## Sweep log
- **`geo.py -23 -8 165 -168 "Fiji,Vanuatu,Tonga,Samoa,Wallis,Futuna,Suva,Viti Levu"`:**
  - `geo.py` does not wrap the antimeridian, so this run worked on keywords only.
  - **Mangal:** only Kopelke 2007 sawfly webs from Wallis (Valais), Switzerland. False hits.
  - **Web of Life, GATEWAy:** nothing.
- **EcoBase index regex** (Fiji, Vanuatu, Tonga, Samoa, Wallis, Pacific Island, Solomon, New Caledonia, Ouv, Uvea): only 92 Uvea (built). Every other hit was a false match on the regex.
- **Web search** (verbatim):
  `Fiji OR Vanuatu OR Tonga OR Samoa reef OR mangrove OR stream Ecopath OR "food web" trophic model diet matrix functional groups`
  → no model for Fiji, Vanuatu, Tonga or Samoa. Hits:
  - Uvea (built);
  - the Hainan mangrove Ecopath (ledgered in `china-south-china-sea`);
  - a 2026 Beqa Lagoon (Fiji) reef-fish functional survey (*Coral Reefs*; a survey, not a web);
  - two WCPFC meeting documents (likely western/central Pacific pelagic ecosystem models; not opened). **Forwarded to `high-seas-pelagic`.**
- **Island streams and mangroves:** nothing found.
