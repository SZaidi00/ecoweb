# Denmark — Stage 1 sweep: not buildable

**Researched:** 2026-12-21 · **Part D row:** `denmark` (P3)
**Verdict:** **not buildable.**
- No Tier 1/2 candidate was found.
- **Appendix:** `limfjord-cormorant-seal-ecopath` (DTU Aqua report; local-retry; whether a usable model exists is unconfirmed).

**Scope:** the Limfjord, Lake Esrum, Mols Bjerge and the Danish Wadden Sea.
- Sylt–Rømø and Flensburg webs are already ledgered (Germany sweep).
- The North Sea Ecopaths are ledgered from `england-wales`.
- The Kattegat EwE pilot is ledgered from Sweden.

**Search box:** lat 54.5 to 57.8, lon 8 to 15.2.

## Sweep log
- **`geo.py 54.5 57.8 8 15.2 "Denmark,Danish,Limfjord,Roskilde,Esrum,Kattegat,Skagerrak,Mols,Jutland,Bornholm,Ringkøbing,Odense"`:**
  - **Mangal:** only Kopelke 2007 willow-sawfly–parasitoid webs (Blåvand and Løgumkloster, Jutland). Host–parasitoid, so they fail the trophic gate.
  - **EcoBase:** only regional-sea models, all off-row or already ledgered: Baltic 188/608, North Sea 114/413/457/680/293, Faroe 46, Iceland 227, Schlei Fjord 464 (Germany, 10 groups).
  - **Web of Life, GATEWAy:** nothing in the box.
  - A first run that included "Zealand" in the keywords pulled New Zealand webs as false hits; they were discarded.
- **Web search** (verbatim):
  `Limfjord OR "Lake Esrum" OR "Danish Wadden" OR "Odense Fjord" OR "Roskilde Fjord" food web Ecopath OR "network analysis" OR "diet matrix" trophic model`
  → hits:
  - DTU Aqua report 163-06 (in Danish), on cormorant and harbour-seal impacts on Limfjord fish stocks. It used Ecopath, but per the search snippet the fish-stock data were too limited for the intended models.
  - Limfjord regime-shift trend assessments (indicators, not a web).
  - A Limfjord herring history paper.
  - An Aarhus University DCE review of candidate food-web models for the MSFD (a review, not a web).
  - A Ringkøbing Fjord CoastWeb model (Springer; a phosphorus-flux model, not a species web).
  - **Nothing for Lake Esrum, Mols Bjerge, Odense or Roskilde Fjord, or the Danish Wadden Sea.**
- **Blocked:** `www.aqua.dtu.dk` (proxy 403). Marked local-retry.

## Appendix
- **limfjord-cormorant-seal-ecopath** (local-retry, `www.aqua.dtu.dk`):
  - **Source:** DTU Aqua research report 163-06, *Skarven og den spættede sæls indvirkning på fiskebestanden i Limfjorden* (authors and year to confirm).
  - **Status:** whether it contains a balanced Ecopath model with a diet matrix is **not confirmed**. The search snippet suggests the intended models could not be built. No score.

## Local retry
- `https://www.aqua.dtu.dk/-/media/institutter/aqua/publikationer/forskningsrapporter_151_200/163_06_skarven_og_den_spaettede_saels_indvirkning_paa_fiskebestanden_i_limfjorden.pdf`: check for an Ecopath group list and diet table.
