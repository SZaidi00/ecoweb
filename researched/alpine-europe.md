# Switzerland, Austria & Liechtenstein (alpine Europe) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `alpine-europe` (P1)
**Verdict:** one **Tier 2** candidate (`grand-caricaie-marsh-webs`). There are no lake Ecopath models for this row.

**Scope:** Lake Geneva, Lake Zurich, the Swiss National Park, Neusiedler See, the Hohe Tauern. Lake Constance is
excluded: it is built under Germany. Search box: lat 45.8 to 48.3, lon 5.9 to 17.2.

## Sweep log
- **Web of Life** (box) → 0.
- **Mangal** (box) →
  - ~150 Kopelke 2007 willow-gall sawfly–parasitoid webs (dataset 6; host–parasitoid surface, already rejected as
    `lithuanian-willow-galler-enemy-webs`);
  - Rejmánek & Starý 1979 aphid–parasitoid systems (dataset 113, ×4; host–parasitoid only, rejected);
  - Lake Constance (Gaedke & Straile 1994, dataset 96; Boit et al. 2012, dataset 164), which is already built and out
    of row.
- **GATEWAy** (box) → **8 Grand Caricaie marsh webs** (Lake Neuchâtel south shore, Switzerland, 46.94 N 6.98 E;
  terrestrial aboveground; 125 to 211 nodes each). The citation field is "Cattin Blandenier (2004)". The methodology
  field is "published account internet field natural history". Link types are `ibi`/`nibi` (9,845 and 1,652 edges
  across the 8 webs).
- **EcoBase** (box) → only 419/421 N-Central Adriatic (Italy, Slovenia, Croatia; marine; dissemination false; belongs
  to the Italy/Balkans rows).
- **Web search** (verbatim):
  `Ecopath model "Lake Geneva" OR "Lake Zurich" OR "Neusiedler See" OR "Lake Lucerne" OR "Lake Maggiore" food web trophic functional groups diet matrix`
  → no model for the named lakes. Out-of-row hits:
  - Lake Garda EwE, 22 groups (Ca' Foscari thesis; belongs to the Italy row);
  - Lake Annecy Ecopath, 14 groups (KMAE 2009; France, which would be rejected on richness anyway);
  - Lake Balaton, Bíró 2002 and an 8-node 2022 update (forwarded to `hungary`).
- **Crossref** (`query.author=Cattin Bersier`) → related papers:
  - Bersier, Banašek-Richter & Cattin 2002, *Ecology* 83:2394–2407 (quantitative descriptors);
  - Banašek-Richter, Cattin & Bersier 2004, *J. Theor. Biol.* 226:23–32;
  - Cattin et al. 2003, *Biol. Conserv.* 113:179–188 (mowing and spiders at Grand Caricaie).
  - The 2004 food-web source itself is a Neuchâtel PhD thesis (M.-F. Cattin Blandenier 2004) and has no DOI.

## Candidate

### grand-caricaie-marsh-webs — Tier 2 (score 8)
- **Source:** GATEWAy v1.0 (Brose et al. 2019), as packaged in the Netzschleuder `gateway_foodwebs` bundle already
  downloaded this session (`dl/gw`, edges.csv 14.4 MB). Citation: Cattin Blandenier M.-F. 2004, PhD thesis, Univ.
  Neuchâtel.
- **Design:** 8 webs. There are 2 vegetation types (Cladietum marisci and Schoenus nigricans), each mown or unmown,
  with 2 replicates each.
  - Example: ScControl1 has 174 nodes (166 invertebrates, 3 ectotherm and 5 endotherm vertebrates: red fox, hobby,
    grasshopper warbler, sand lizard, slow worm) and 1,342 links.
  - The webs are binary. The nodes are a mix of species, genus and family (73/35/52).
  - Plants and detritus do not appear as nodes in GATEWAy (consumers only), so the basal groups would need to be added
    from the source.
- **Aggregation:** functional grouping to 15–25 nodes is plausible (spiders by family or hunting guild, carabids,
  staphylinids, odonates, Orthoptera, Auchenorrhyncha, Diptera, isopods, molluscs, parasitoid wasps, ants, lizards,
  insectivorous birds, falcon, fox). This is aggregation, not lossless pooling, so it must follow the salmon rule:
  unions of binary links, no invented weights.
- **Story:** a mowing-management experiment (mown vs. unmown wet meadow). The largest Swiss lakeshore wetland is a
  Ramsar site.
- **Scores:** data 2 · story 2 · geography 2 (first Central European wetland) · cost 1 · recognition 1 = **8**.
- **Risks:** heavy aggregation. Basal nodes are absent from GATEWAy. The thesis text was not read.
  Banašek-Richter et al. later published *quantitative* versions of webs from this group; whether they are these webs
  is unconfirmed.

## Leads screened and rejected (not ledgered)
- Kopelke sawfly and Rejmánek–Starý aphid–parasitoid webs: host–parasitoid surfaces only.
- Geneva, Zurich, Neusiedler See, Swiss National Park, Hohe Tauern: no food-web matrix or model found.
