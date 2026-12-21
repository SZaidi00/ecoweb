**Revisit of:** implemented/researched/europe-research.md (Part B, saturation gate lapsed 2026-12-20)

# Loch Leven, Scotland — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`loch-leven`), REGION-CANDIDATES.md Part B1.

**Previous record:** Tier `appendix (hard-gate fail: biome saturation)` in `implemented/researched/europe-research.md`:
"Huxham, M., Raffaelli, D. & Pike, A. (1995). Parasites and food web patterns. *J. Anim. Ecol.* — Loch Leven lake web
expanded with metazoan endoparasites … Historically important (one of the first parasite-augmented webs); freshwater
cap applies." No scores. Stage 2 (`implemented/verified/europe.md`) confirmed it record-only: *J. Anim. Ecol.*
64(2):168–176 (JSTOR 5752) exact; the paper also diagrams Ythan versions 1–4. No matrix was opened.

**Duplicate check:** no web in `data/webs/` cites Loch Leven or Huxham (`grep -il "loch leven\|huxham" data/webs/*/*.json`
→ 0). The shipped `ythan-estuary` web is the sister system from the same paper lineage, not a duplicate. Not built.

## Sweep log
- Mangal API: `GET https://mangal.io/api/v2/dataset?q=huxham` → 0; `?q=leven` → 0.
- Netzschleuder catalogue `GET https://networks.skewed.de/api/nets?full=True` (146,947,909 B) searched for
  "leven" / "huxham" → only the `coastal_parasite_webs` Ythan entry (Huxham, Beaney & Raffaelli 1996). No Loch Leven network.
- GATEWAy 1.0 (Netzschleuder `gateway_foodwebs.csv.zip`, 1,274,012 B, sha256
  `f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba`): list of all lake and stream food webs checked.
  No Loch Leven web. The only Scottish lake is "Scottish Lake" (Lochnagar, NE Scotland), a different system.
- Web of Life `GET https://www.web-of-life.es/get_network_info.php` (CSV, 114,254 B): FW_001–FW_017 listed. None is
  Loch Leven.
- Web search: "Huxham Raffaelli Pike 1995 "Parasites and food web patterns" Loch Leven food web data matrix" → Napier
  University repository record (napier-repository.worktribe.com/output/453796) and citing literature only. Results
  describe Loch Leven as the "poorly documented" of the two webs. No supplementary file or deposited matrix found.
- Napier repository page: fetch failed (host outside this session's network). Whether it holds a full-text PDF is
  **not determined**.
- Publisher route: JSTOR (DOI 10.2307/5752), subscription-walled for a 1995 article. Not accessed; no bypass attempted.

## Candidate

### Loch Leven parasite-augmented lake web, Kinross, Scotland — `loch-leven`
- **Biome / Region:** freshwater (large shallow eutrophic lake) · Europe · **Lat/Lng (approx):** 56.20, −3.38
- **Source:** Huxham, M., Raffaelli, D. & Pike, A. (1995). Parasites and food-web patterns. *Journal of Animal Ecology*
  64(2): 168–176. DOI 10.2307/5752.
- **Data access:** **INACCESSIBLE** — no open machine-readable copy in Mangal, Web of Life, Netzschleuder or GATEWAy, and
  no supplementary file located. The only known route is the paper's own figures or tables behind JSTOR. The Napier
  repository record was unreachable from this session.
- **Raw size:** not determined (matrix not opened). The literature describes the free-living web as "poorly documented"
  relative to Ythan, before parasites were added.
- **Aggregation plan:** not assessable without the node list. Parasite nodes would have to be pooled or dropped, as for
  the shipped Ythan web.
- **Data type:** qualitative (expected) · **Provenance:** empirical
- **Scores:** not scored: hard gate "node/edge data actually obtainable" fails.
- **Tier:** **appendix** (hard-gate fail: access)
- **Notes:** Tier unchanged, but the reason changed from saturation to access. Even with access, the parasite and
  free-living web overlaps the shipped Ythan parasite story from the same authors. Record-only.
- **Revisit if:** the Napier repository holds an open full text with the web in a table, or the authors deposit the
  link list. Check napier-repository.worktribe.com/output/453796 from a session that can reach it.

## Local retry (for an agent on the owner's machine)
- **Why it failed here:** host outside this cloud session's network (not a paywall).
- **Try:** https://napier-repository.worktribe.com/output/453796/parasites-and-food-web-patterns. Check whether a full-text
  PDF is attached and whether the Loch Leven web is printed as a table or appendix.
- **Do not** use JSTOR (DOI 10.2307/5752) without institutional access.
- If a printed link table is found, re-run this candidate's Stage 1 scoring.
