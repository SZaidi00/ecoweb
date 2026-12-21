**Revisit of:** implemented/researched/australia-oceania-research.md (Part B, saturation gate lapsed 2026-12-20)

# Murray–Darling billabongs, SE Australia — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`murray-billabongs`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (biome-saturation gate)` in `implemented/researched/australia-oceania-research.md`.
  Source: Bunn & Boon 1993 *Oecologia* 96:85–94, "+ the ongoing Flow-MER Basin food-web programme … freshwater
  saturated; **isotope carbon-source study, not a resolved link matrix**." No scores.
- **Stage 2** (`implemented/verified/australia-oceania.md`) confirmed it record-only: DOI 10.1007/BF00318034 exact.
- **Note:** the original entry carried a non-saturation caveat (no link matrix). Part B listed it anyway, so it is
  re-assessed here.

**Duplicate check:** no web in `data/webs/` cites billabongs or Bunn (`grep -il "billabong\|bunn"` → 0). Not built.

## Sweep log
- EuropePMC `search?query=DOI:10.1007/BF00318034&resultType=core` → 1 hit (MED 28313757). `isOpenAccess: N`; no PMC copy.
  The abstract was read in full. It describes **stable C and N isotope analysis of three billabongs** to discriminate
  organic-carbon sources: fringing, emergent and floating vegetation, submerged vegetation, epiphytes/algae, and benthic
  detritus. It notes that the crayfish *Cherax* obtains its carbon from detritus, and that gastropods and leptocerid
  caddis on vegetation obtain mixed carbon. **No feeding-link matrix is described.**
- Mangal `dataset?q=bunn` → 0; `?q=billabong` → 0. Web of Life FW list and GATEWAy (catalogues already downloaded this
  batch) contain no Australian billabong web.
- Publisher full text (Springer, 1993 subscription article): not accessed; no bypass attempted.
- Flow-MER Basin food-web programme: not pursued. It is a new lead, not this candidate's source.

## Candidate

### Murray–Darling floodplain billabongs, SE Australia — `murray-billabongs`
- **Biome / Region:** freshwater / floodplain lakes · Australia & Oceania · **Lat/Lng (approx):** −36.1, 146.9 (Murray
  near Albury–Wodonga; approximate)
- **Source:** Bunn, S.E. & Boon, P.I. (1993). What sources of organic carbon drive food webs in billabongs? A study based
  on stable isotope analysis. *Oecologia* 96(1): 85–94. DOI 10.1007/BF00318034.
- **Data access:** INACCESSIBLE. The full text is paywalled. More importantly, the study's design (per its open abstract)
  is an isotope carbon-source analysis, which yields δ¹³C/δ¹⁵N values, not consumer→resource links. No matrix exists to obtain.
- **Raw size:** n/a · **Aggregation plan:** n/a
- **Data type:** n/a (isotope values; any links would be modelled inference) · **Provenance:** n/a
- **Scores:** not scored (hard-gate fail: no node/edge data)
- **Tier:** **rejected**, as this source. The saturation reason has lapsed, but the original record's second caveat
  (no link matrix) is a hard-gate failure in its own right.
- **Notes:** A Murray–Darling web (Murray cod, carp, decapods, billabong macrophytes) would have strong recognition in
  Australia. A buildable route would be a fresh sweep of the Flow-MER / MDBA food-web outputs or an Ecopath model of the
  basin, recorded as a new lead rather than under this id.
