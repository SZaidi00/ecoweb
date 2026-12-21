**Revisit of:** implemented/researched/africa-research.md (Part B, saturation gate lapsed 2026-12-20)

# Lake Victoria (Kenyan waters / Winam Gulf), East Africa — Stage 1 revisit

**Researched:** 2026-12-21 · **Scope:** single candidate (`lake-victoria`), REGION-CANDIDATES.md Part B1.

**Previous record:**
- **Stage 1:** Tier `appendix (biome-saturation gate)` in `implemented/researched/africa-research.md`. Sources:
  Moreau, Ligtvoet & Palomares 1993/1995 Winam Gulf Ecopath (16 groups; EcoBase 235), Matsuishi et al. 2006, and
  Natugonza et al. 2019 *JGLR*. Its note: "Otherwise a top-tier candidate: the Nile perch introduction is the most
  famous human-caused food-web disruption on Earth … First in line if a freshwater slot frees up." No scores.
- **Stage 2** (`implemented/verified/africa.md`) confirmed it record-only: the Moreau et al. chapter is pp. 144–152 of
  Christensen & Pauly (eds) *Trophic Models of Aquatic Ecosystems*, ICLARM Conf. Proc. 26 (a book chapter, not a
  journal article); EcoBase 235 = "Lake Victoria 1971", 16 groups.

  No matrix was opened.

**Duplicate check:** no web in `data/webs/` is a Lake Victoria web. `grep -il victoria` hits only
`desert/australian-brown-web.json` (an Australian place name). Not built.

## Sweep log
- EcoBase model card `https://ecobase.ecopath.org/php/protect/base_model.php?…&model=235` → "Lake Victoria 1971",
  author Moreau J., Kenya, 70,000 km², period 1971–1972, 16 groups, 1 fleet.
- EcoBase web service `https://ecobase.ecopath.org/php/webser/soap-client.php?no_model=235` → **"Datas for this model
  are not available"** (94 B). The model is metadata-only in EcoBase.
- Web search: "Trophic models of aquatic ecosystems" ICLARM Conference Proceedings 26 → WorldFish Digital Archive
  record hdl 20.500.12348/2905 (item `8f825e14-2c83-41d1-b9d1-e6a5cdac8fc8`), file "Pub CP6 26.pdf".
- Downloaded `GET https://digitalarchive.worldfishcenter.org/server/api/core/bitstreams/7bbcce86-4ac9-48fa-bf43-eccad96d9f82/content`
  → `cp26.pdf`, **6,991,183 B, 402 pp., sha256 `5b4da9358fd3b31b920f1008483d4808cb85618acb211f7af4b21666ba84b353`**.
  Open download, no login. The page's "reCaptcha" strings are cookie-consent UI text only.
- The PDF is a scan with no text layer. Pages were rendered with `pdftoppm` and read visually (PDF page = book page + 11).
  - **Moreau et al. chapter = PDF pp. 155–163.**
  - **Table 2 (book p. 149) "Diet composition (%) of the groups of species in the Kenyan waters of Lake Victoria"**
    rendered at 150 dpi and fully legible: 13 consumer rows × prey columns 1–13 plus Phytoplankton, Benthic producers
    and Detritus, with a source per row. Separate 1971–72 and 1985–86 rows for groups 1–5. Rows 6–13 are shared by
    both periods ("Where no years are given, the same estimates are used for both periods").
  - Spot-check: Nile perch 1971–72 row sums to 100.0.
  - Also present: Table 1 (B, catch, EE, P/B, both periods); Table 3 (Q/B); Table 4 (biomass, gross efficiency, food
    intake); Figs 2–3 (flow diagrams, both periods).
- Not pursued: the Natugonza et al. 2016 (*Ecol. Model.* 342:161–174) 2014 whole-lake model, whose diet table is in a
  GRÓ-FTP 2015 final-project PDF at grocentre.is (host not reachable from this session). It is recorded as a Stage 2
  alternative or companion.

## Candidate

### Lake Victoria, Kenyan waters (Nyanza/Winam Gulf), East Africa — `lake-victoria`
- **Biome / Region:** freshwater (great lake) · Africa · **Lat/Lng (approx):** −0.3, 34.5 (Winam Gulf / Kenyan waters)
- **Source:** Moreau, J., Ligtvoet, W. & Palomares, M.L.D. (1993). Trophic relationship in the fish community of Lake
  Victoria, Kenya, with emphasis on the impact of Nile perch (*Lates niloticus*). pp. 144–152 in Christensen, V. &
  Pauly, D. (eds) *Trophic Models of Aquatic Ecosystems*. ICLARM Conf. Proc. 26, 390 p. Open scan: WorldFish Digital
  Archive hdl 20.500.12348/2905.
- **Data access:** ASSUMED — the weighted diet matrix (Table 2) is printed, legible and looks complete. Opened in the
  open WorldFish scan (file and checksum above). Stage 2 must transcribe it and check row sums.
- **Raw size:** 16 groups. There are 13 living consumer groups: Nile perch, catfishes, lungfish, snoutfishes &
  squeakers, predatory / planktivorous / benthivorous dwarf breams (haplochromines), dagaa (*Rastrineobola*), Nile
  tilapia, other tilapiines, zooplankton, lake prawn (*Caridina*), macrozoobenthos. The 3 basal groups are
  phytoplankton, benthic producers and detritus. ~100 non-zero diet cells per period.
- **Aggregation plan:** → 16 nodes, **usable raw** (1:1 with the source's groups; no pooling or splitting). The
  15-node floor is met.
- **Data type:** weighted (diet % per predator) · **Provenance:** empirical (single published Ecopath model; diets
  compiled from cited stomach-content studies per row)
- **Scores:** data 3 · story 3 · geography 3 · cost 3 · recognition 3 = **15**
- **Tier:** **1**
- **Notes:**
  - **Story:**
    - The source itself contrasts **1971–72 (pre-boom) and 1985–86 (Nile perch dominant)**. Nile perch diet shifts from
      haplochromines (35% predatory dwarf breams + 25% dagaa) to 66% lake prawn.
    - Removing the haplochromine groups or Nile perch gives the canonical "introduced predator eats out an adaptive
      radiation" cascade.
    - Two-period toggling would be possible, with one period as the primary web.
  - **Geography 3:** this would be the first African freshwater web.
  - **Recognition 3:** Lake Victoria and Nile perch are globally known.
  - **Tier change:** appendix → **Tier 1**. The only recorded reason (saturation) has lapsed, and the matrix is now
    located in an open scan.
  - **Stage 2 checks:**
    1. Transcribe Table 2 for the chosen period, and reconcile against the Fig. 2/3 flows and Table 4 food intake.
    2. Confirm which period to build (recommend 1985–86, the Nile-perch web, with the 1971–72 contrast in narrative).
    3. Check Natugonza 2016 as a modern alternative.
    4. The scan is a 1993 typeset table: transcribe from page images at ≥150 dpi, since there is no text layer.

## Local retry (optional companion model)
- **Try:** https://www.grocentre.is/static/gro/publication/313/document/vianny15prf.pdf (Natugonza 2015 GRÓ-FTP final
  project; diet composition table for the 2014 whole-lake model). This host was outside this session's network.
- Not needed for Tier 1: the 1993 matrix is already located.
