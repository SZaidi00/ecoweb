**Revisit of:** implemented/verified/netherlands.md (Part B, saturation gate lapsed 2026-12-20)

# Lovinkhoeve integrated vs conventional farming soil webs, Marknesse — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`lovinkhoeve-farming-soil`), REGION-CANDIDATES.md Part B2.

**Previous record:**
- **Stage 1** (`implemented/verified/netherlands.md`): appendix (biome-saturation gate; grassland). Scores 3, 2, 2, 3, 1 = 11.
- Access was "ASSUMED (strong) — original feeding preferences/parameters plus open 2016 Appendix Table 1 and flow
  methods; original matrix not independently transcribed."
- Raw size: "two treatment webs; 12–19 groups across the 15-web comparison".
- **Stage 2:** none.

**Duplicate check:** no Lovinkhoeve or Marknesse web in `data/webs/` (`grep -il "lovinkhoeve\|marknesse"` → 0). Not
built.

## Sweep log
- **Crossref, van Altena et al. 2016.** `GET https://api.crossref.org/works/10.1007/s12080-015-0291-7` → "Food web
  stability and weighted connectance: the complexity-stability debate revisited", *Theoretical Ecology*. Licence
  **CC BY 4.0**. Full-text links are only on `link.springer.com`.
- **Crossref, de Ruiter et al. 1993.** `GET https://api.crossref.org/works/10.1007/BF00011055` → *Plant and Soil*
  157:263–273. Springer TDM licence only, so the article is paywalled.
- **EuropePMC.**
  - `query=DOI:10.1007/s12080-015-0291-7` → no record. The article is not in PMC.
  - `query=Lovinkhoeve food web` → three unrelated or older hits; none carries the web.
- **GATEWAy** (Netzschleuder `gateway_foodwebs`, local copy from earlier this batch): `grep -i "lovinkhoeve|marknesse"`
  → 0 nodes and 0 edges. Not in GATEWAy.
- **Mangal:** `GET /api/v2/network?count=1000`, filtered for ruiter, lovink, marknesse, soil, soest and mulder → none.
- **Springer.**
  - The owner approved adding `link.springer.com` to the environment.
  - `GET https://link.springer.com/content/pdf/10.1007/s12080-015-0291-7.pdf` and the `/article/` page both return
    **HTTP 303 to `idp.springer.com/authorize?response_type=cookie&client_id=springerlink…`**. That is Springer's
    identity/cookie authorisation hop.
  - It was not followed further: this session should not chase an identity-provider flow. No PDF was obtained.
  - The article is CC BY, so this is a network or identity block, not a paywall. Tagged **local-retry**.
- **Crossref bibliographic search** (`Lovinkhoeve soil food web de Ruiter`): only book chapters and paywalled
  Elsevier/Cambridge items. No open deposit.

## Candidate

### Lovinkhoeve soil food webs (integrated and conventional farming), Marknesse — `lovinkhoeve-farming-soil`
- **Biome / Region:** grassland (agricultural soil; arable experimental farm) · Europe (Flevoland, Netherlands) ·
  **Lat/Lng (approx):** 52.72, 5.87
- **Source:**
  - de Ruiter, P.C., van Veen, J.A., Moore, J.C., Brussaard, L. & Hunt, H.W. (1993). Calculation of nitrogen
    mineralization in soil food webs. *Plant and Soil* 157:263–273. DOI 10.1007/BF00011055.
  - Open comparison: van Altena, C., Hemerik, L. & de Ruiter, P.C. (2016). *Theoretical Ecology* 9(1):49–58. DOI
    10.1007/s12080-015-0291-7 (CC BY 4.0).
- **Data access:** **INACCESSIBLE (local-retry)**. The open 2016 article cannot be reached through Springer's identity
  redirect, and the 1993 original is paywalled. No matrix or biomass table was opened in this revisit.
- **Raw size:** not re-counted. The previous sweep gives 2 treatment webs within a 12–19-group comparison set.
- **Aggregation plan:** deferred. Pick one treatment (integrated *or* conventional) with at least 15 groups, using the
  source's own functional groups 1:1. Never union the two treatments.
- **Data type:** weighted (biomass flows from the de Ruiter/Hunt model) · **Provenance:** empirical biomass + model
  flows
- **Hard gates:** citable: pass · **data obtainable: fail here (local-retry)** · aggregation: plausible ·
  vertical structure: pass (classic bacterial/fungal channels up to predatory mites and nematodes)
- **Scores:** data 1 · story 2 · geography 2 · cost 3 · recognition 1 = **9**
- **Tier:** **appendix (access)**
- **Notes:**
  - **Tier change:** the previous appendix (saturation) is now **appendix (access)**. The saturation gate has lapsed
    (grassland has 5 built webs), but the matrix could not be opened.
  - If a local agent obtains the 2016 Appendix Table 1 *and* it gives per-link feeding preferences, not just biomasses,
    data returns to 3 and the candidate scores 11 → Tier 2.
  - If only biomasses are given, the links still need the 1993 paper (paywalled), and it stays appendix.

## Local retry
- van Altena et al. 2016 (CC BY 4.0), PDF and ESM:
  - https://link.springer.com/article/10.1007/s12080-015-0291-7
  - https://link.springer.com/content/pdf/10.1007/s12080-015-0291-7.pdf
  - Open the Appendix / Electronic Supplementary Material. Check whether it lists the Lovinkhoeve integrated and
    conventional webs' **feeding links or preferences**, or only group biomasses. Record group and link counts,
    file sizes and sha256.
- de Ruiter et al. 1993 (paywalled; only via legitimate institutional access): https://doi.org/10.1007/BF00011055
