**Revisit of:** implemented/researched/australia-oceania-research.md (Part B, saturation gate lapsed 2026-12-20)

# Burdekin River dry-tropics rivers, Queensland — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`burdekin-dry-tropics-rivers`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (biome-saturation gate)` in `implemented/researched/australia-oceania-research.md`:
  "Davis, A.M., Pusey, B.J., Pearson, R.G. et al. (2014) … *Freshwater Science* 33 (open at UChicago Press) — 12 sites,
  gut-content + SIAR mixing models, food webs constructed per site. … freshwater saturated; **also isotope-inferred diets
  rather than observed link matrix**." No scores.
- **Stage 2** (`implemented/verified/australia-oceania.md`) confirmed it record-only and corrected the authors:
  Blanchette, M.L., Davis, A.M., Jardine, T.D. & Pearson, R.G. 2014, *Freshwater Science* 33(1):142–158,
  DOI 10.1086/674632. Pusey is not an author. Open full text at UChicago Press.
- **Note:** the original entry carried a second reason besides saturation: isotope-inferred diets. Part B listed it
  anyway, so it is re-assessed here.

**Duplicate check:** no web in `data/webs/` cites Burdekin or Blanchette (`grep -il burdekin data/webs/*/*.json` → 0). Not built.

## Sweep log
- `GET https://www.journals.uchicago.edu/doi/full/10.1086/674632` (after the host was added to this session's network
  allowlist) → **HTTP 403, Cloudflare bot-challenge page** (5,092 B). Not bypassed; no other user-agent tricks or mirrors tried.
- EuropePMC `search?query=DOI:10.1086/674632&resultType=core` → **0 hits**. The journal is not deposited in PMC.
- Mangal / Web of Life / GATEWAy (catalogues already downloaded for this revisit batch): no Burdekin or dry-tropics
  Australian river web.
- Not checked: the JCU institutional repository (researchonline.jcu.edu.au), which may hold an accepted manuscript. The
  host is outside this session's network.

## Candidate

### Burdekin River dry-tropics river food webs, Queensland, Australia — `burdekin-dry-tropics-rivers`
- **Biome / Region:** freshwater (seasonal dry-tropics river and waterholes) · Australia & Oceania · **Lat/Lng (approx):** −19.6, 146.9
  (Burdekin catchment, approximate; site-level pins in the paper)
- **Source:** Blanchette, M.L., Davis, A.M., Jardine, T.D. & Pearson, R.G. (2014). Omnivory and opportunism characterize
  food webs in a large dry-tropics river system. *Freshwater Science* 33(1): 142–158. DOI 10.1086/674632.
- **Data access:** **INACCESSIBLE (from this session)**. The publisher full text is described as open, but automated
  access returns a Cloudflare challenge. No PMC/EuropePMC copy and no deposited dataset were found. The node list and
  diet data were not seen.
- **Raw size:** not determined. Per the earlier record: 12 sites; diets from gut contents and SIAR isotope mixing models.
- **Aggregation plan:** not assessable without the tables.
- **Data type:** expected mixed. Gut-content diet shares could give weights, but SIAR outputs are modelled source
  proportions, which the salmon rule does not allow as observed weights without disclosure.
- **Provenance:** empirical (if gut-content tables are used); `modeled` concerns for isotope-derived links.
- **Scores:** not scored: hard gate "node/edge data actually obtainable" fails in this session.
- **Tier:** **appendix** (access)
- **Notes:**
  - Tier unchanged; the reason changed from saturation to access, with isotope-inference as a standing data-type caveat.
  - Geography would score 3 (first tropical Australian freshwater web).
  - **Revisit if:** a session with ordinary browser access to UChicago Press (or the JCU repository copy) can read the
    paper's diet tables. If those tables are gut-content volumetric proportions per site, re-score. A single waterhole
    web with ~15–25 fish and invertebrate guilds is plausible.

## Local retry (for an agent on the owner's machine)
- **Why it failed here:** Cloudflare bot challenge on an article described as open access. An ordinary browser session
  should pass legitimately.
- **Try:**
  1. https://www.journals.uchicago.edu/doi/full/10.1086/674632 (or `/doi/reader/10.1086/674632`): look for the gut-content
     diet tables and any supplementary file.
  2. James Cook University repository (researchonline.jcu.edu.au), searching for "Omnivory and opportunism characterize
     food webs".
- Record whether diets are gut-content volumetric % per site (buildable, weighted) or SIAR model output only (not a
  link matrix).
