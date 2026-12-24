**Revisit of:** implemented/researched/africa-research.md (Part B, saturation gate lapsed 2026-12-20)

# Lake Malawi / Nyasa (southern lake), East Africa — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`lake-malawi`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (biome-saturation gate)` in `implemented/researched/africa-research.md`. Source: Darwall,
  W.R. et al. 2010 trophic model of Lake Malawi (25 groups). Note: "The cichlid radiation story (hundreds of endemic
  species in one lake) is unique; would need a deliberately coarse guild aggregation." No scores.
- **Stage 2** (`implemented/verified/africa.md`) confirmed and strengthened it: Darwall, Allison, Turner & Irvine 2010
  *Ecol. Modelling* 221:713–727, DOI 10.1016/j.ecolmodel.2009.11.001, 25 groups (Table 1), "open PDF confirmed
  downloadable (ecowin.org mirror)". The "summarised in Gownaris et al. 2018" claim was unsupported.

  No matrix was opened.

**Duplicate check:** no Lake Malawi web in `data/webs/` (`grep -il malawi` → 0). Not built.

## Sweep log
- **Darwall et al. 2010 (weighted, 25 groups): not reachable through legitimate open routes from this session.**
  - Web search "Darwall Allison Turner Irvine 2010 "Lake of flies, or lake of fish" trophic model Lake Malawi pdf diet
    matrix" → UEA eprint 45365 (full text not available from repository), Bangor portal record, RePEc (ScienceDirect,
    subscription), and the WorldFish Digital Archive record hdl 20.500.12348/1316.
  - WorldFish item `d6637f6f-026d-440d-baf6-4e0eb138dbf7` via DSpace REST → **0 bundles** (no file);
    `cg.identifier.status` = "Limited access".
  - The "ecowin.org mirror" cited by Stage 2 is a third-party copy, neither the publisher nor an author or institution
    repository. It was not used (legitimacy unclear; host outside this session's network).
- **GATEWAy 1.0** (Netzschleuder `gateway_foodwebs.csv.zip`, 1,274,012 B, sha256 `f99d6239…6ba84b353`, downloaded
  earlier in this batch) → food web **"Lake Malawi"**, location "Tanzania, Lake Malawi", −11.614, 34.490:
  **27 nodes / 142 links**. All links cite **Nsiku (1999)**: 111 predacious, 18 herbivorous, 13 detritivorous.
- Web search on Nsiku 1999 → UBC M.Sc. thesis, Nsiku, E. (1999) *Changes in the fisheries of Lake Malawi, 1976–1996:
  ecosystem-based analysis*, 217 p. (UBC cIRcle hdl 2429/10334). It is an Ecopath model with "twenty-six trophic
  groups" quantified. The thesis PDF was not opened (UBC open-collections host outside this session's network). Its
  printed diet matrix would give weights for the same structure.

## Candidate

### Southern Lake Malawi pelagic–demersal web, Malawi / Tanzania / Mozambique — `lake-malawi`
- **Biome / Region:** freshwater (African Rift great lake) · Africa · **Lat/Lng (approx):** −11.6, 34.5 (GATEWAy record).
  Nsiku's model covers the southern lake, so Stage 2 should confirm the pin; ~−14.0, 35.0 may suit better.
- **Source:**
  - Nsiku, E. (1999). *Changes in the fisheries of Lake Malawi, 1976–1996: ecosystem-based analysis*. M.Sc. thesis,
    University of British Columbia, 217 p.
  - Machine-readable copy: GATEWAy 1.0 (Brose et al. 2019, iDiv).
  - Weighted alternative: Darwall et al. 2010 *Ecol. Modelling* 221:713–727 (limited access).
- **Data access:** ASSUMED — node and link list obtained from GATEWAy (file and checksum above). It looks complete
  (phytoplankton, detritus and zooplankton basal; every consumer linked).
- **Raw size:** 27 nodes / 142 links. The nodes:
  - local-name fish groups: Chambo (*Oreochromis*), Utaka, Mbuna, Chisawasawa, Kambuzi, Ndunduma, Nkholokolo,
    Chilunguni, Nchila, Samwamowa, Mcheni (*Rhamphochromis*), Kampango (*Bagrus*), Mlamba (*Clarias*), Bombe,
    Matemba, Nkunga, Usipa (*Engraulicypris*) and Usipa larvae, Mpasa and Sanjika (*Opsaridium*);
  - Nkhono (snails), lakefly *Chaoborus edulis*, zooplankton, phytoplankton, detritus;
  - cormorant (*Phalacrocorax*) and crocodile.
- **Aggregation plan:** → 25 nodes. Pool Mpasa + Sanjika (*Opsaridium* lake salmon; identical diets) and Chambo +
  Chilunguni (identical diets). Each pooled node is the union of incoming links. Everything else stays raw.
- **Data type:** qualitative (GATEWAy). Weighted if the Nsiku thesis or Darwall diet matrix is opened at Stage 2.
- **Provenance:** empirical (single Ecopath-model thesis, compiled into GATEWAy).
- **Scores:** data 2 · story 2 · geography 3 · cost 2 · recognition 2 = **11**
- **Tier:** **2**
- **Notes:**
  - **Story:**
    - The lakefly (*Chaoborus*) → usipa → predator energy pathway is Nsiku's own headline. *Chaoborus* and zooplankton
      are eaten by 12 and 19 consumers.
    - Cormorant and crocodile sit on top, and the cichlid guilds carry the radiation story.
    - But the source pools cichlids into fishery groups, so there is no species-level radiation, and the links are
      unweighted.
  - **Geography 3:** this would be the first African Rift-lake web; Lake Victoria (now Tier 1) is a different lake system.
  - **Upgrade to Tier 1 (data 3 → 12)** if Stage 2 can open the Nsiku thesis (UBC open collections) or a legitimate
    Darwall 2010 copy and use its weighted diet matrix.
  - **Tier change:** appendix → Tier 2. Saturation has lapsed and an open matrix is located. The previously recorded
    Darwall "open PDF" route did not hold up as a legitimate open copy.

## Local retry (optional upgrade to weighted data)
- **Why:** the weighted matrices were not reachable from this session. The candidate is already Tier 2 on the open
  GATEWAy copy.
- **Try:**
  1. The Nsiku 1999 UBC thesis (cIRcle hdl 2429/10334 / open.library.ubc.ca): diet composition table.
  2. Darwall et al. 2010 via ScienceDirect, only with institutional access.
- A weighted 25–26-group matrix would raise data to 3 (total 12 → Tier 1).
