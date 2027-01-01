**Revisit of:** implemented/researched/iceland-research.md (Part B, saturation gate lapsed 2026-12-20; original file now `implemented/researched/iceland-research.md`)
**Stage 2 status:** verified (corrected) on 2026-12-24 in `implemented/verified/iceland.md` (GATEWAy IS8 April 2009 route recommended; Essex zip opened — no trout node in its webs). No need to re-run Stage 2 for this candidate.

# Hengill geothermal stream webs, SW Iceland — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`hengill-stream-webs`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (biome-saturation gate)` in `implemented/researched/iceland-research.md`. Sources: O'Gorman et al. 2019 *Nat.
  Clim. Change* 9:611–616 and O'Gorman et al. 2023 *Nat. Ecol. Evol.* 7:1983–1992, with data/code at Essex ERDR-00000186
  ("Hengill Fish Exclusion Experiment.zip"). Data access was "ASSUMED (strong)"; the zip was not extracted.
  - Raw size: "14 stream webs … per-web node/link counts not yet extracted".
  - Provenance: composite (cross-stream and literature links in the 2023 webs).
  - Scores: data 3 · story 3 · geography 3 · cost 2 · recognition 1 = **12**.
  - Caution: "Do not mix the 14-stream baseline, the six-stream fish-exclusion experiment and the 2026
    core-reorganisation analysis into a synthetic web."
- No Stage 2 row (Verified `—`).

**Duplicate check:** no Hengill or Icelandic stream web in `data/webs/` (`grep -il hengill` → 0). Not built.

## Sweep log
- GATEWAy 1.0 (Netzschleuder `gateway_foodwebs.csv.zip`, 1,274,012 B, sha256
  `f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba`, downloaded earlier in this batch) holds **four
  Hengill webs**. Every link is coded `published account`, citation **"O'Gorman et al. (2012)"**.

  | Web | Coordinates | Nodes | Links |
  |---|---|---|---|
  | IS7 Aug 2008 | 64.0565, −21.3077 | 59 | 621 |
  | IS7 Apr 2009 | 64.0565, −21.3077 | 30 | 169 |
  | IS8 Aug 2008 | 64.0566, −21.3077 | 43 | 260 |
  | IS8 Apr 2009 | 64.0566, −21.3077 | 37 | 216 |

  - **IS8 is the trout stream:** it is the only web with an ectotherm vertebrate, *Salmo trutta*. IS7 has none.
  - **IS8 April 2009 in detail:**
    - Basal: 21 diatom taxa + macrophytes; CPOM, FPOM, terrestrial detritus; bacteria; fungi.
    - Invertebrates (9): *Radix balthica*, *Cricotopus* sp. A, *Eukiefferiella claripennis*, *E. minor*,
      *Micropsectra atrofasciata*, *Diamesa zernyi*, *Simulium vittatum*, Oligochaeta, and the predatory muscid
      *Limnophora riparia*.
    - Brown trout eats 10 prey: 8 invertebrates + *Limnophora* + terrestrial detritus (i.e. terrestrial inputs).
    - The 8 grazers each eat 24–26 resources, which are nearly the whole diatom set.
- Essex ERDR-00000186 (2023 fish-exclusion data) was not opened: researchdata.essex.ac.uk is outside this session's
  network. It is an optional upgrade, not needed for the GATEWAy route.
- Crossref bibliographic queries for the O'Gorman et al. 2012 source did not resolve it. The full citation (expected
  *Advances in Ecological Research* vol. 47, 2012) needs Stage 2 confirmation.

## Candidate

### Hengill stream IS8 (geothermally warmed stream with brown trout), SW Iceland — `hengill-stream-webs`
- **Biome / Region:** freshwater (geothermal sub-Arctic stream) · Europe / Iceland · **Lat/Lng (approx):** 64.057, −21.308
- **Source:** O'Gorman, E.J. et al. (2012), as cited by GATEWAy 1.0 (Brose et al. 2019) for the Hengill IS7/IS8 webs;
  full bibliographic details to be confirmed at Stage 2. Programme context: O'Gorman et al. 2019 *Nat. Clim. Change*
  9:611–616; O'Gorman et al. 2023 *Nat. Ecol. Evol.* 7:1983–1992.
- **Data access:** ASSUMED — node and link lists with taxon names obtained (GATEWAy, file and checksum above). The web
  looks complete (multiple basal resources; every consumer linked).
- **Raw size:** IS8 April 2009: 37 nodes / 216 links. IS8 August 2008 (43 / 260) is the alternative season.
- **Aggregation plan:** → ~17 nodes. Pool the 21 diatom taxa into one "benthic diatoms" node. The source's grazers each
  eat nearly the full diatom set, so this is close to lossless. Keep macrophytes, the three detritus pools, bacteria and
  fungi separate. Keep all 9 invertebrates and brown trout as species. **Use one stream and one season only** (no
  pooling across webs).
- **Data type:** qualitative · **Provenance:** empirical (single programme; GATEWAy codes links as published account,
  and the gut-content basis is to be confirmed at Stage 2)
- **Scores:** data 2 · story 2 · geography 3 · cost 3 · recognition 1 = **11**
- **Tier:** **2**
- **Notes:**
  - **Story:**
    - Brown trout is top predator in a geothermally warmed stream where a muscid fly larva is the only invertebrate
      predator.
    - The warming narrative ("warm stream, simpler web, with trout") needs the cold IS7 web as narrative contrast.
      That is fine as text, but not as a merged web.
    - Cascade potential: removing *Radix* or the chironomid grazers starves trout and *Limnophora*. Diatom removal is
      the trivial collapse.
  - **Geography 3:** this would be the first Icelandic freshwater web, and geothermal streams are unique.
  - **Cost 3:** one natural, near-lossless pool.
  - **Data and story both fell 3 → 2** versus the earlier score of 12. That score assumed the weighted, richer 2023
    Essex dataset. The open GATEWAy copy is unweighted and smaller.
  - **Tier change:** appendix → Tier 2. Saturation has lapsed and an open matrix is located.

## Local retry (optional upgrade)
- **Try:** https://researchdata.essex.ac.uk/186/ ("Hengill Fish Exclusion Experiment.zip", O'Gorman et al. 2023). Check
  for per-stream weighted links or diet proportions, and the composite share (58% stream-specific / 35% other-stream / 7%
  literature). This host was outside this session's network.
