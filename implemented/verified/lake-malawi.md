# Lake Malawi (whole-lake) — Stage 2 verification

**Verified:** 2026-12-24 · **Research file:** `implemented/researched/lake-malawi-research.md` (moved from `implemented/verified/lake-malawi.md`)
**Stance:** research treated as wrong until proven right. Both the GATEWAy bundle and the primary Nsiku (1999) thesis PDF
were independently re-obtained in this session and cross-compared.
**Scope:** the single candidate `lake-malawi` from `implemented/verified/lake-malawi.md` (ledger row `lake-malawi`, `ECOSYSTEMS.md` l.302).
The littoral Fryer candidates (`lake-malawi-rocky-shore` etc.) belong to `implemented/verified/malawi-mozambique-interior.md` and are
outside this file's scope.

## Verdict table

| Candidate | Tier (Stage 1) | Verdict | Evidence / corrections |
|---|---|---|---|
| `lake-malawi` | 2 | **corrected** (matrix upgraded from binary GATEWAy to **weighted primary Table 3.3**; Tier 2 → **Tier 1** per Stage-1's own score rule: data 2→3 gives total **12**) | Both sources real and re-downloaded. Nsiku's weighted diet matrix (Table 3.3, thesis p. 90) fully obtained, transcribed, sum-checked and TL-validated below. Stage 1 got spatial scope wrong (model is **whole Lake Malawi**, not southern lake) and mislabelled zooplankton as basal; Nsiku's **26** functional groups become GATEWAy's **27** nodes because GATEWAy splits "Top predators" into two taxa. Full corrections and exact verified matrix below. |

## Sources obtained (not trusted from Stage 1)

### 1. Primary thesis — Nsiku (1999), weighted matrix OPENLY OBTAINED

- **Citation exact:** Nsiku, E. (Edward Nsiku) (1999). *Changes in the fisheries of Lake Malawi, 1976–1996: ecosystem-based
  analysis*. **Master of Science** thesis (title page explicitly "MASTER OF SCIENCE", Faculty of Graduate Studies, Dept of
  Resource Management and Environmental Studies; Fisheries Centre), University of British Columbia, Vancouver, **December
  1999**, **217 p.** (last numbered Arabic page 217 = PDF p. 231; front matter i–xiv; FishBase ref. 33486 also lists 217 p.
  M.Sc.). Note: Jacquet et al. 2013 (arXiv:1307.5364) miscite it as "PhD thesis" — it is M.Sc.
- **Open repository record:** UBC Open Collections item `1.0074834`, handle `https://hdl.handle.net/2429/10334` (resolves to
  `https://open.library.ubc.ca/soa/cIRcle/collections/ubctheses/831/items/1.0074834`), DOI `10.14288/1.0074834`. OpenAlex
  confirms `is_oa: true` (green OA, repository full text). UBC metadata gives `Extent: 10420349 bytes`.
- **How the PDF was obtained here (reproducible):** live `open.library.ubc.ca` serves a UBC bot-block / F5 TSPD JS challenge
  to automated fetch from this session (both item page and direct PDF URL). However, the **official UBC PDF is archived in
  the Internet Archive Wayback Machine** and downloaded cleanly at HTTP 200:
  `https://web.archive.org/web/20240918214550/https://open.library.ubc.ca/media/download/pdf/831/1.0074834/1`
  - Size: **10,420,349 bytes — matches UBC's own `Extent` metadata to the exact byte.**
  - SHA-256: `4f0cd9302296ccb46aa5346663af85094b20c7c94315d36f7baae4b6783b1866`
  - PDF has 232 physical pages; Table 3.3 is thesis p. 90 = **PDF page 104** (rotated scan; OCR layer is garbled, so matrix
    was transcribed from a 200-dpi render via digit-patch template clustering and verified by column sums + TL recursion).
- **Darwall et al. (2010)** (*Ecol. Modelling* 221:713–727, DOI `10.1016/j.ecolmodel.2009.11.001`, authors Darwall, Allison,
  Turner & Irvine): Crossref-verified real; OpenAlex `is_oa: false` (`closed`, UEA eprint 45365 repository full text false).
  **Not needed** — Nsiku's own thesis matrix supersedes the weighted-data upgrade route, so ecowin.org third-party mirror
  legitimacy never has to be relied on.

### 2. GATEWAy 1.0 via Netzschleuder — binary copy verified, with provenance caveats

- Re-downloaded `https://networks.skewed.de/net/gateway_foodwebs/files/gateway_foodwebs.csv.zip`:
  size **1,274,012 B** ✓ exact; SHA-256 = **`f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba`**.
  Prefix `f99d6239` matches Stage 1, **but Stage 1's quoted suffix `6ba84b353` is wrong** (actual ending `fbafb826ba`).
- Bundle cites Brose et al. (2019), *Nat. Ecol. Evol.* 3:919–927, DOI `10.1038/s41559-019-0899-x` — Crossref-verified exact.
- **"Lake Malawi" web (`foodweb` column):**
  - **27 nodes / 142 links** ✓ exact; `location` = `Tanzania, Lake Malawi`, `latitude` −11.61406, `longitude` 34.490113 ✓.
  - **All 142 edges** cite `Nsiku (1999)` ✓; interaction_type = **111 predacious / 18 herbivorous / 13 detritivorous** ✓ exact.
  - **Binary only** (no weight column). Edge direction: `# source` = **consumer**, ` target` = **prey** (verified:
    Phytoplankton appears only as `target`, prey to 18 consumers).
  - **4 cannibalism self-loops** present: Bombe, Mlamba, Samwamowa, Crocodylus africanus (Stage 1 did not mention them).
  - All 20 Stage-1-listed local-name fish groups match the 27-node list; non-fish nodes are Chaoborus edulis, Nkhono,
    Zooplankton, Phytoplankton, Detritus, Phalacrocorax spec, Crocodylus africanus.

## Cross-check: Nsiku thesis (26 groups) vs GATEWAy (27 nodes)

**Why 26 groups in Nsiku but 27 nodes in GATEWAy (reconstructed from Table 3.1, pp. 60–61):**
- Nsiku's model has **26 functional groups** (Abstract: "Twenty-six trophic groups are quantified"; §3.3.4.2 p. 66: "twenty-six
  functional groups... twenty of these are fish groups including one for larvae", plus Nkhungu lakefly, Nkhono molluscs,
  Top predators, Zooplankton, Phytoplankton, Detritus). **24 consumer groups + 2 basal groups** (Phytoplankton, Detritus).
- Group 21 is named **Nkhungu** (lakefly *Chaoborus edulis*); GATEWAy labels this node `Chaoborus edulis`.
- Group 23 is **Top predators** — "fish-eating birds, reptiles (monitor lizards and crocodiles) and otters". GATEWAy **splits
  this one group into two taxa**: `Phalacrocorax spec` (cormorant) and `Crocodylus africanus`, dropping otters, monitor
  lizards and non-cormorant birds from node labels. That is the sole source of 26 → 27. (Also note GATEWAy's label
  `Crocodylus africanus`; the Lake Malawi Nile crocodile is now *Crocodylus niloticus*.)
- Group 24 **Zooplankton** in Nsiku is **one combined group** ("herbivorous and carnivorous zooplankton", Table 3.1 #24),
  matching GATEWAy's single `Zooplankton` node. (Abstract separately names predatory copepod *Mesocyclops aequatorialis* in
  its headline pathway; it sits inside this combined group in Table 3.1.)

**Link-by-link comparison against Table 3.3:**
- Nsiku Table 3.3 has **136 nonzero internal consumer–prey links** at 26-group resolution (**131 excluding 5 self-loops**:
  Kampango 0.01, Bombe 0.01, Mlamba 0.01, Samwamowa 0.01, Top predators 0.10). Every diet column also has an **Import** row
  (unmodelled food items, not a model node).
- Expanding Nsiku's `Top predators` onto GATEWAy's two predator nodes, **all 142 GATEWAy links are a subset of Nsiku's
  positive-weight diet cells — 0 GATEWAy links contradict Table 3.3.**
- Only Nsiku links **missing** from GATEWAy:
  1. **Bombe eats Nkhungu** (Table 3.3 weight **0.05**) — omitted in GATEWAy. This is why Stage 1 counted Chaoborus as eaten
     by 12 consumers in GATEWAy, whereas Nsiku Table 3.3 has **13** consumers of Nkhungu.
  2. **Kampango self-loop** (0.01) — omitted in GATEWAy.
  3. Top-predator split bookkeeping: Nsiku's single `Top predators` self-loop (0.10) is kept only on `Crocodylus africanus`
     in GATEWAy, and the 8 real prey species of Top predators map onto both (`Phalacrocorax` gets 8 prey links, `Crocodylus`
     gets 8 + self-loop = 9 → 9+8 = 17 predator-prey links replacing Nsiku's 9).

## Verified weighted diet matrix — Nsiku Table 3.3 (p. 90, PDF p. 104)

Orientation verified: **prey = row, predator = column** (caption `Prey\Predator`). Values rounded to 2 decimal places in the
thesis. Every predator column below sums to **1.00–1.06** including `Import` (1.06 on Matemba is within 14-entry 2-dp rounding
tolerance of ±0.07; printed `Sum` row = 1.00 for all 24 columns). Import is listed per column and is **not a node**.

- **Nkunga** (col sum 1.00): Utaka 0.01, Chisawasawa 0.02, Mbuna 0.20, Usipa 0.05, Nkhono 0.05, Import 0.67
- **Kampango** (1.03): Kampango 0.01, Utaka 0.01, Ndunduma 0.09, Kambuzi 0.06, Chambo 0.01, Chilunguni 0.01, Mbuna 0.30, Mcheni 0.02, Usipa 0.25, Import 0.27
- **Matemba** (1.06): Utaka 0.01, Ndunduma 0.01, Kambuzi 0.01, Chisawasawa 0.01, Chambo 0.01, Chilunguni 0.01, Mbuna 0.07, Usipa 0.01, Usipa larvae 0.01, Nkhungu 0.09, Nkhono 0.05, Zooplankton 0.17, Phytoplankton 0.05, Detritus 0.01, Import 0.54
- **Utaka** (1.03): Usipa larvae 0.04, Nkhungu 0.22, Nkhono 0.02, Zooplankton 0.31, Phytoplankton 0.40, Detritus 0.02, Import 0.02
- **Ndunduma** (1.01): Usipa larvae 0.10, Nkhungu 0.45, Zooplankton 0.13, Phytoplankton 0.13, Import 0.20
- **Kambuzi** (1.02): Nkhono 0.09, Zooplankton 0.14, Phytoplankton 0.63, Detritus 0.05, Import 0.11
- **Chisawasawa** (1.01): Nkhungu 0.05, Nkhono 0.10, Zooplankton 0.18, Phytoplankton 0.62, Detritus 0.01, Import 0.05
- **Chambo** (1.01): Zooplankton 0.08, Phytoplankton 0.90, Detritus 0.01, Import 0.02
- **Chilunguni** (1.01): Zooplankton 0.01, Phytoplankton 0.86, Detritus 0.14
- **Mbuna** (1.01): Usipa larvae 0.05, Nkhungu 0.07, Nkhono 0.01, Zooplankton 0.22, Phytoplankton 0.34, Detritus 0.05, Import 0.27
- **Mcheni** (1.01): Ndunduma 0.01, Usipa 0.28, Usipa larvae 0.52, Nkhungu 0.10, Zooplankton 0.05, Phytoplankton 0.02, Detritus 0.03
- **Bombe** (1.02): Utaka 0.01, Ndunduma 0.01, Chisawasawa 0.01, Mbuna 0.30, Bombe 0.01, Mlamba 0.01, Usipa larvae 0.05, Nkhungu 0.05, Zooplankton 0.09, Import 0.48
- **Mlamba** (1.04): Utaka 0.01, Ndunduma 0.12, Kambuzi 0.01, Chisawasawa 0.01, Chambo 0.01, Chilunguni 0.01, Mbuna 0.15, Mlamba 0.01, Nkhungu 0.03, Nkhono 0.05, Zooplankton 0.02, Phytoplankton 0.13, Detritus 0.46, Import 0.02
- **Usipa** (1.01): Nkhungu 0.12, Zooplankton 0.57, Phytoplankton 0.08, Import 0.24
- **Usipa larvae** (1.01): Zooplankton 0.64, Phytoplankton 0.35, Import 0.02
- **Sanjika** (1.01): Usipa 0.20, Usipa larvae 0.39, Nkhungu 0.30, Zooplankton 0.10, Import 0.02
- **Mpasa** (1.01): Usipa 0.20, Usipa larvae 0.39, Nkhungu 0.30, Zooplankton 0.09, Import 0.03
- **Nchila** (1.02): Nkhono 0.01, Zooplankton 0.01, Phytoplankton 0.51, Detritus 0.19, Import 0.30
- **Nkholokolo** (1.01): Nkhungu 0.59, Nkhono 0.15, Zooplankton 0.12, Phytoplankton 0.03, Detritus 0.01, Import 0.11
- **Samwamowa** (1.04): Utaka 0.01, Ndunduma 0.01, Kambuzi 0.01, Chisawasawa 0.01, Mbuna 0.05, Usipa 0.05, Samwamowa 0.01, Nkhungu 0.02, Nkhono 0.01, Zooplankton 0.15, Phytoplankton 0.06, Detritus 0.15, Import 0.50
- **Nkhungu** (1.00, = lakefly *Chaoborus edulis*): Zooplankton 0.65, Phytoplankton 0.25, Import 0.10
- **Nkhono** (1.00, molluscs): Phytoplankton 0.15, Detritus 0.20, Import 0.65
- **Top predators** (1.01): Nkunga 0.01, Matemba 0.05, Ndunduma 0.10, Mbuna 0.20, Bombe 0.05, Nkholokolo 0.02, Samwamowa 0.01, Nkhono 0.18, Top predators 0.10, Import 0.29
- **Zooplankton** (1.00): Phytoplankton 0.80, Import 0.20
- **Basal (Phytoplankton, Detritus):** no diet columns — true non-consumer producers/detritus.

**Independent orientation & transcription check (TL recursion):** solving the standard Ecopath trophic-level linear system
`TL_c = Σ_p w_{p,c}(TL_p + 1)` with Phytoplankton = Detritus = Import = 1 on this transcribed matrix reproduces Nsiku's
published Table 3.6 (`1976–96` column, p. 97 / PDF p. 111) values (Utaka 2.8, Ndunduma 3.3, Kambuzi 2.2, Mcheni 3.7, Usipa 3.0,
Usipa larvae 2.7, Sanjika 3.7, Mpasa 3.7, Nkholokolo 3.4, Nkhungu 2.7, Zooplankton 2.0) with **mean absolute difference 0.093,
max 0.24** — expected residuals from published 2-dp rounded diet cells. (Nkhungu and Zooplankton match to 0.05.)

**Published TL and B (Table 3.4, thesis p. 92 = PDF p. 106, rotated upright and read directly):**
Brackets in B = Ecopath-estimated input (not independently measured); `0.00` = rounded to two decimals.

| Group | Published TL | Published B (t·km⁻²; brackets = estimated) |
|---|---|---|
| Nkunga | 3.50 | 0.00 |
| Kampango | 3.80 | (0.28) |
| Matemba | 2.50 | (0.00) |
| Utaka | 2.80 | 1.75 |
| Ndunduma | 3.30 | (2.49) |
| Kambuzi | 2.20 | 0.42 |
| Chisawasawa | 2.40 | 0.17 |
| Chambo | 2.10 | 0.48 |
| Chilunguni | 2.00 | 0.16 |
| Mbuna | 2.60 | 7.48 |
| Mcheni | 3.70 | (0.29) |
| Bombe | 3.50 | (1.11) |
| Mlamba | 2.70 | (1.16) |
| Usipa | 3.00 | (0.56) |
| Usipa larvae | 2.70 | (0.13) |
| Sanjika | 3.70 | (0.03) |
| Mpasa | 3.70 | (0.02) |
| Nchila | 2.00 | (0.01) |
| Nkholokolo | 3.40 | (0.59) |
| Samwamowa | 2.80 | (0.00) |
| Nkhungu | 2.70 | (1.75) |
| Nkhono | 2.00 | (5.00) |
| Top predators | 3.60 | (0.00) |
| Zooplankton | 2.00 | (5.38) |
| Phytoplankton | 1.00 | (7.62) |
| Detritus | 1.00 | 0.00 |

## Corrections to Stage 1 claims

1. **Spatial scope — "southern lake" is WRONG.** Stage 1 wrote "Nsiku's model covers the southern lake, so Stage 2 should
   confirm the pin; ~−14.0, 35.0 may suit better" and titled the candidate "Southern Lake Malawi pelagic–demersal web".
   Nsiku states the opposite explicitly: §3.3.3.2 (p. 64) *"In the new model, the lake as a whole is taken as the ecosystem
   unit"* and §3.3.4.1 (p. 66) *"The model area for the functional groups and the input data values are for the lake as a
   whole"* (period **1976–1996**, data mostly 1988–96). Correct title/scope: **whole Lake Malawi** ecosystem (Malawi /
   Tanzania / Mozambique). Pin: GATEWAy's −11.61, 34.49 is mid-lake and acceptable (or lake centre ≈ −11.8, 34.6); do **not**
   move pin to −14.0, 35.0 on the false southern-lake premise. Also, model is not strictly pelagic–demersal only — Mbuna
   (rocky-shore cichlids) and Nkhono are included; whole-lake ecosystem model.
2. **26 model groups vs 27 GATEWAy nodes.** Stage 1 treated GATEWAy's 27 nodes as Nsiku's direct structure without noting
   Nsiku's 26 groups and the `Top predators` → cormorant + crocodile split. Using Nsiku's native 26-group matrix directly is
   cleaner and avoids GATEWAy's unsupported assignment of all non-crocodile top-predator links to both taxa or crocodile only.
3. **Zooplankton is NOT basal.** Stage 1 said "(phytoplankton, detritus and zooplankton basal...)". Only **Phytoplankton** and
   **Detritus** are non-consumers (0 outgoing feeding links in GATEWAy; no diet columns in Table 3.3). Zooplankton is a primary
   consumer (eats Phytoplankton; in Nsiku 0.80 phytoplankton + 0.20 import).
4. **Nkhono is molluscs, not just "snails".** Table 3.1 #22: "gastropod and lamellibranch molluscs" (snails + bivalves).
5. **Merge plan needs revision on weighted data.** Stage 1 pooled Mpasa+Sanjika and Chambo+Chilunguni claiming identical
   diets. In Nsiku's weighted diets:
   - **Mpasa + Sanjika:** nearly identical diets (Usipa 0.20, Usipa larvae 0.39, Nkhungu 0.30; Zooplankton 0.09 vs 0.10; Import
     0.03 vs 0.02) and **zero predators in both** (neither row has any nonzero predator entry in Table 3.3 or GATEWAy).
     Topologically lossless merge.
   - **Chambo + Chilunguni:** same binary prey set and same 3 predators (Kampango, Matemba, Mlamba, each 0.01 on each), but
     **weighted diets differ markedly**: Chambo = Zooplankton 0.08 / Phytoplankton 0.90 / Detritus 0.01 (Import 0.02);
     Chilunguni = Zooplankton 0.01 / Phytoplankton 0.86 / Detritus 0.14 — Chilunguni is **14× more detritivorous**. Pooling is
     ecologically defensible (both tilapiine grazers) but averages away real detritus vs plankton contrast.
6. **Minor bookkeeping errors:**
   - GATEWAy zip SHA-256 suffix is `fbafb826ba`, not `6ba84b353` (size and prefix right; content independently verified).
   - Story pathway precision: Nsiku's abstract headline is lakefly (*Chaoborus edulis*) + **usipa larvae** (*Engraulicypris
     sardella* larvae) + predatory zooplankton (*Mesocyclops aequatorialis*) as the main bottom-to-top energy pathway — not
     adult "usipa" specifically. Consumers of lakefly = **12 in GATEWAy, 13 in Nsiku Table 3.3** (Bombe link dropped in
     GATEWAy); consumers of zooplankton = **19 in both**.
   - Taxon detail: Table 3.1 gives Kampango = *Bagrus meridionalis*, Bombe = *Bathyclarias* spp. (10 species), Mpasa = *Opsaridium
     microlepis*, Sanjika = *Opsaridium microcephalus* [sic; *O. microcephalum*], Nkunga = eel *Anguilla nebulosa* + spiny eels
     (*Mastacembelus*), Nkholokolo = *Synodontis njassae* + *Chiloglanis neumanni*, Nchila = *Labeo mesops* + *L. cylindricus*.
   - Data access should no longer be `ASSUMED`: obtained and cross-verified from primary Table 3.3. Provenance `empirical` is
     appropriate (single Ecopath model thesis; diets compiled by author from literature/gut studies — disclose that Nsiku
     p. 97 himself notes some P/B, Q/B and EE parameters were borrowed from related species/other ecosystems).

## Stage-3 guidance (weighted build recommended; Tier 1, score 12)

- **Use Nsiku Table 3.3 (transcribed above) as the weighted source**, not binary GATEWAy. Source citation:
  Nsiku, E. (1999), M.Sc. thesis, University of British Columbia, 217 p., open access via UBC Open Collections item 1.0074834
  (DOI `10.14288/1.0074834`; archived official PDF at the Wayback URL above — works around UBC's bot block). Check UBC terms
  of use note (non-commercial research/education); factual data transcribed with full attribution.
- **Aggregation options (all within 15–25 hard gate):**
  - **Recommended (26 → 25 nodes):** keep Nsiku's 26 functional groups with `Nkhungu` labelled lakefly (*Chaoborus edulis*)
    and `Top predators` as one apex-predator guild (fish-eating birds, crocodiles, monitor lizards, otters — disclose otter/lizard
    bundling); merge **only Mpasa + Sanjika** (near-identical weighted diets, zero predators) → **25 nodes**, 132 internal
    links including self-loops or **127 non-self links** before Import handling.
  - Optional further merge of Chambo + Chilunguni → **24 nodes**, 126 links incl self-loops / **121 non-self links** (disclose
    detritus weight averaging). If Stage 3 prefers GATEWAy's 27-node split top predators instead: merging Mpasa+Sanjika and
    Chambo+Chilunguni gives 25 nodes, 132 links incl the 4 self-loops / 128 non-self links (binary, unweighted — not recommended
    given weighted matrix is in hand).
- **Weights, Import and self-loops (disclose convention in `meta`):**
  - `Import` (0.00–0.67 of diet per consumer; e.g. Nkhono 0.65, Nkunga 0.67) is unmodelled external food and **not a node**.
    Omitting it leaves predator weights summing to `1 − Import` (same convention as existing Ecopath imports in this repo,
    e.g. omit-without-renormalizing, stating per-node omitted share). Never invent an "import" species node.
  - Omit cannibalism self-loops (5 in Nsiku matrix, or within-pool loops after merging) and state their weights in descriptions.
  - `metrics.biomass` from Table 3.4 B is optional: most values are bracketed (Ecopath-estimated) and 5 groups print zero B
    (`0.00` on Nkunga and Detritus; `(0.00)` on Matemba, Samwamowa, Top predators) from rounding/zero input; if used,
    disclose estimated status and rounded zeros per node. Published TLs from Table 3.4 are clean and usable verbatim for
    unmerged nodes (arithmetic mean of source TLs for merged pools, per repo convention).
- **Duplicate check:** `data/webs/index.json` (90 entries at check time) and `data/webs/` contain **no Malawi / Lake Malawi /
  Nyasa web** (and no Victoria or Tanganyika web implemented — only 4 freshwater webs shipped: itaipu-reservoir,
  little-rock-lake, tapajos-river, tuesday-lake). African Rift great-lake slot is genuinely open on the map (geography 3 stands).
- **Revised scores:** data **3** (weighted, documented, primary matrix obtained and verified — up from 2) · story 2 ·
  geography 3 · cost 2 (kept conservative given aggregation choices; 26 raw groups is already ≤30) · recognition 2 = **12
  (Tier 1)**. Story notes for descriptions: lakefly–usipa-larvae–zooplankton pelagic pathway (Nsiku abstract), Nkholokolo
  (squeaker catfish) eating 59% lakefly, apex predators (fish-eating birds/crocodiles/lizards/otters guild), and cichlid
  radiation context (20 fish groups, 8 cichlid functional groups per Table 3.1 groups 4–11: Utaka, Ndunduma, Kambuzi,
  Chisawasawa, Chambo, Chilunguni, Mbuna, Mcheni — guild-level, not species-level radiation).
