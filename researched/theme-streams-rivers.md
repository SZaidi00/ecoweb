# Stream & river webs — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `theme-streams-rivers` (thematic cross-cut)
**Verdict:**
- **Tier 2:** `dorset-drought-stream-webs` (9).
- Stream webs are otherwise well covered: about 20 are ledgered, for example `broadstone-stream`, `hengill-stream-webs`, `nz-stream-webs`, `mill-stream-chalk-web`, `cement-creek-trout-stream-web` (all Tier 2).

## Sweep log
- **Databases** (`geo.py`, keyword match, no box; plus a comparison of the whole Mangal and EcoBase indexes with the ledger): many streams, all already ledgered or rejected under country rows.
- **Web search** (verbatim, shared with `theme-lakes`): `classic lake OR stream food web matrix "Hubbard Brook" OR Coweeta OR "Trinidad" OR "Lake Tahoe" OR "Little Rock Lake" OR "Tuesday Lake" species feeding links dataset`
- Europe PMC open-access title search for stream webs.

## Tier 2
- **dorset-drought-stream-webs (9):**
  - **Source:** Ma A., Kratina P., Ledger M.E., O'Gorman E.J. 2025. Network rewiring conserves the topology of drought-impaired food webs. *Communications Biology* 8:1641. DOI 10.1038/s42003-025-09035-2. Supplementary Data 1 (edge lists), Supplementary Table 10 (species names).
  - **Place:** outdoor stream channels at the Freshwater Biological Association River Laboratory, Dorset, England.
  - **Read:** four control and four drought webs. Controls have **59, 63, 61 and 65 nodes** (300–422 links); drought webs have **47, 46, 49 and 52 nodes** (186–277 links). Every link comes from the gut contents of 3,643 invertebrates.
  - **Caveats:** I count 847 distinct links across all eight webs, against 783 in the paper; resolve this before use. These are experimental channels, not a natural stream, and there are no fish.
  - **Alternate of:** `mill-stream-chalk-web` comes from the same area and has fish (82 nodes, 10 fish). This set wins on evidence and on its before/after drought story.
  - **Story:** the river dries for six days a month; which feeding links survive? That maps directly onto a cascade simulation.
  - **Scores:** data 3 · story 2 · geo 1 · cost 2 (~60 → ~25) · rec 1 = **9**.

## Not buildable
- **20 UK streams** (Layer et al. 2013, *Oecologia* 171): diet categories only.
- **Hubbard Brook, Trinidad guppy streams:** no open community matrix found. **Coweeta:** already appendix.
