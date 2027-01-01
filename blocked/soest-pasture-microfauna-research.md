**Revisit of:** implemented/verified/netherlands.md (Part B, saturation gate lapsed 2026-12-20)

# Soest abandoned-pasture soil microfauna webs, Netherlands — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`soest-pasture-microfauna`), REGION-CANDIDATES.md Part B2.

**Previous record:**
- **Stage 1** (`implemented/verified/netherlands.md`): appendix (biome-saturation gate; grassland). Scores 2, 3, 2, 2, 1 = 10.
- It flagged two problems to resolve:
  - "The mirror labels most links 'direct observation,' whereas the original article explicitly says links were
    inferred from literature".
  - "the 62-taxon versus 96–101-node mismatch".
- **Stage 2:** none.

**Duplicate check:** no Soest web in `data/webs/` (`grep -il soest` → 0). Not built. None of the 5 built grassland webs
is a soil web.

## Sweep log
- **GATEWAy.** Netzschleuder `gateway_foodwebs.csv.zip` was downloaded earlier in this batch (local `gw.zip`, 1,274,012
  B, sha256 `f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba`). It was filtered to `foodweb` = "Dutch
  Microfauna food web Plot{A,B,C}". Edges run consumer → resource.

  | Plot | Taxa | Links | Methodology tags | Self-loops | Classes with identical link sets |
  |---|---|---|---|---|---|
  | PlotA | 96 | 845 | direct observation 819, expert 20, published account 6 | 0 | **27** |
  | PlotB | 97 | 589 | direct observation 521, expert 59, published account 9 | 1 | **26** |
  | PlotC | 101 | 902 | direct observation 867, expert 30, published account 5 | 0 | **22** |

  - All plots cite "Mulder & Elser (2009)".
  - "Classes" means groups of taxa with identical prey sets *and* identical predator sets.
- **Mulder & Elser 2009, full text.**
  - EuropePMC `GET /webservices/rest/PMC3597259/fullTextXML` returned 503 three times, then 200 (90,125 B).
  - Methods, verbatim: "All identified genera (Table 2) fell into 22 trophic guilds. Trophic links among guilds (from
    resource to consumer) were inferred from published literature (Table S2). It was assumed that every taxon in a
    resource guild was trophically linked to every taxon in a consumer guild."
  - Table 2 gives only summary statistics: 710 ± 159 potential links in abandoned grasslands. There is **no
    genus → guild list** in the article.
- **Mulder & Elser 2009, supplement.**
  - EuropePMC `GET /webservices/rest/PMC3597259/supplementaryFiles` returned 500 twice, then 200: `supp.zip`,
    790,083 B, sha256 `296ee523…1b61d`.
  - The zip contains `gcb0015-2730-SD1.pdf` (Table S1, 1 p.) and **`gcb0015-2730-SD2.pdf`** (Table S2, 291 pp., 423,781
    B, sha256 `98305be0c7331a72fc9d65a3f90fcd701b8e70db507cdcc71bfd457b8a0d9fb2`).
  - Table S2 is a text-layer PDF. "Each worksheet is one site. Each row describes one trophic link inferred from
    published feeding relationships of trophic guilds". Columns: Resource, Consumer, Mres, Mconsumer, Nres, Nconsumer
    (log values).
  - The worksheet and site names do not survive in the PDF text, so GATEWAy PlotA/B/C could not be matched to source
    sites here.
- **Provenance decision.** The source's own Methods govern. The links are **literature-inferred guild links**, despite
  GATEWAy's "direct observation" tag.
  - This explains why taxa collapse into a small number of identical-link classes.
  - The previous "62 taxa" figure comes from Conti et al. 2020 (a different taxon subset). It is not used here.

## Candidate

### Soest abandoned-pasture soil web (GATEWAy PlotC) — `soest-pasture-microfauna`
- **Biome / Region:** grassland (abandoned low-input pasture, belowground) · Europe (Soest, Utrecht, Netherlands) ·
  **Lat/Lng:** 52.150, 5.300 (GATEWAy)
- **Source:**
  - Mulder, C. & Elser, J.J. (2009). Soil acidity, ecological stoichiometry and allometric scaling in grassland food
    webs. *Global Change Biology* 15:2730–2738. DOI 10.1111/j.1365-2486.2009.01899.x. Open: PMC3597259.
  - Mirrored in GATEWAy v1.0 (Brose et al., DOI 10.25829/idiv.283-3-756).
  - Cascade application: Conti et al. 2020, *Ecol. Evol.* 10:7062–7072.
- **Data access:** ASSUMED. The GATEWAy edge list and the source's Table S2 PDF were both opened (checksums above). They
  have not been matched site by site.
- **Raw size:** PlotC has 101 taxa / 902 links. PlotA has 96 / 845 and PlotB has 97 / 589.
- **Aggregation plan:** → **22 nodes for PlotC, lossless**. Pool each class of structurally identical taxa.
  - Because the source linked whole guilds to whole guilds, these classes are the source's guilds recovered exactly. No
    link is lost or invented.
  - PlotC's 22 classes match the source's "22 trophic guilds".
  - PlotA gives 27 classes: a few guilds split by plot-specific absences. It would need a further documented merge, so
    prefer PlotC.
  - Classes seen in PlotA include:
    - plant-feeding nematodes (20 taxa);
    - bacterivorous nematodes (11);
    - collembolans (12, plus 4 symphypleonans);
    - earthworms and enchytraeids (10 + 7);
    - omnivorous/predatory nematodes;
    - predatory mites (*Parasitus*, *Uropoda*, *Alliphis*, Tydeidae and others);
    - bacteria, fungal mycelium, amoebae, flagellates.
  - Name each class from its members at Stage 3, and give each one an aggregation statement.
- **Data type:** qualitative (potential, guild-inferred links), with body-mass and abundance annotations ·
  **Provenance:** composite (local census expanded by literature-derived guild feeding)
- **Scores:** data 2 · story 2 · geography 2 · cost 2 · recognition 1 = **9**
- **Tier:** **2** (composite provenance)
- **Notes:**
  - **Data 2:** a full open edge list, but links are potential and guild-level, not observed.
  - **Story 2 (was 3):**
    - Conti et al. 2020 found omnivore removal cascades more than carnivore removal.
    - But the web has **no plant or root node**. Plant-feeding nematodes appear basal, and earthworms and enchytraeids
      have no predators. Adding roots would invent links, so the story is limited to the microbial channels.
  - **Geography 2:** this would be the first belowground/soil web among the 5 built grassland webs. It is in Europe,
    and Silwood (UK) is already built nearby.
  - **Cost 2:** needs the class computation, plus naming and justifying 22 pooled nodes.
  - **Stage 2 owes:**
    - Match GATEWAy PlotC to a Table S2 worksheet/site and confirm it is a Soest abandoned site.
    - Re-derive the 22 classes from the source PDF rather than the mirror.
  - **Tier change:** appendix → **Tier 2** (9). Saturation has lapsed. Story drops from 3 to 2, but the aggregation
    problem is resolved losslessly.
