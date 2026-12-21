# Russia — Far East (Kamchatka, Sakhalin, Okhotsk, Amur, Chukotka) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `russia-far-east` (P2)
**Verdict:** NOT BUILDABLE as swept. One appendix lead, `okhotsk-sea-ecopath`, is marked local-retry because its host is blocked.

**Scope:** the Kamchatka salmon rivers, Kuril Lake, the Sea of Okhotsk and the Amur River. `western-bering-sea` is
already ledgered. Search box: lat 42 to 72, lon 130 to 180.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords kamchatka, okhotsk, sakhalin, chukotka, amur, kuril, magadan, anadyr, primorye, vladivostok, peter the great, commander) → 0.
- **Mangal:**
  - 1281/1282 are Simenstad 1978, western Aleutian Islands. These are Alaska (US), outside the row, and are left for
    an Alaska/Aleutian row.
  - Hadfield 2014 flea networks are host–parasite only.
- **EcoBase:**
  - 175 Western Bering Sea is already ledgered (`western-bering-sea`).
  - 252 Aleutian Islands is US, other row.
  - No Okhotsk, Kamchatka or Japan Sea (Russian side) model.
- **Web search** (verbatim):
  `"Sea of Okhotsk" OR "Kuril Lake" OR Kamchatka OR "Peter the Great Bay" OR "Amur River" OR Sakhalin Ecopath OR "food web model" functional groups diet composition`
  → results:
  - a subarctic-Pacific food-web model report on epub.sub.uni-hamburg.de ("Report25", 2015 deposit). The snippet
    says it covers **Sea of Okhotsk, Kuril Islands and Oyashio Ecopath regions with diet tables by predator**.
  - NOAA Bering Sea and Aleutian technical memoranda (other rows);
  - a Kyoto University Sea of Japan Ecopath thesis (`japan` row);
  - Iceland EwE.
  - Nothing for Kuril Lake, Kamchatka rivers or the Amur.
- **Access:** epub.sub.uni-hamburg.de is blocked by the session host allowlist.

## Candidates
### okhotsk-sea-ecopath — appendix (access; host blocked; local-retry)
- A subarctic Pacific food-web model report, probably a PICES Scientific Report (the series and number were not
  confirmed), on epub.sub.uni-hamburg.de/epub/volltexte/2015/36278/pdf/Report25.pdf. Per the search snippet, it has
  Ecopath diet tables for the Sea of Okhotsk (and Kuril/Oyashio regions).
- Group count and the completeness of the diet tables were not seen.
- Provisional score: data 1 · story 2 (walleye pollock, salmon, Steller sea lion region) · geography 1 (marine shelf;
  Bering models already ledgered) · cost 2 · recognition 1 = **7**.

## Leads screened and rejected (not ledgered)
- Kuril Lake and Kamchatka salmon rivers (sockeye-driven nutrient subsidies), the Amur River and Peter the Great Bay:
  no food-web matrix found. The Russian-language TINRO/KamchatNIRO literature was not searched. This is a gap.
- Western Aleutians (Mangal 1281/1282) are out of row and left for an Alaska/Aleutian row.

## Local retry
- `okhotsk-sea-ecopath`: fetch the Hamburg PDF above (or the same report from its publisher), and identify the series,
  number, Okhotsk group count and diet table.
