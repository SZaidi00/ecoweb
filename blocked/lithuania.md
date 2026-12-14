# Verification: Lithuania — Stage 2 adversarial fact-check

**Verified:** 2026-12-05 · **Verifier:** Agent B (foodweb-verify) · **Source under check:** `verified/lithuania-research.md` (moved from `researched/lithuania.md`; Stage-1 sweep dated 2026-12-05)
**Stance:** research treated as wrong until proven right. All checks run fresh against primary sources, live APIs and repository deposits; nothing taken from the research file's own claims.

## Verdict table

| Candidate id | Verdict | Evidence (checked this stage) | Corrections |
|---|---|---|---|
| `lithuanian-tetrapod-metaweb` (Tier 2) | **confirmed** | Both DOIs resolve exact (Maiorano et al. 2020, *GEB* 29(9):1452–1457; O'Connor et al. 2020, *JBI* 47(1):181–192). TETRA-EU abstract: "288 mammals, 509 regularly breeding birds, 250 reptiles and 104 amphibians" = 1,151 verbatim. O'Connor abstract: "1,136 interacting species" and "46 meaningful trophic groups" verbatim. **Matrices actually downloaded and parsed:** GloBI Zenodo review 10.5281/zenodo.15212858 `indexed-interactions.csv.gz` = **145,677 rows / 83,568 unique source–target pairs / all 145,677 `localityName: EUROPE`** (exact match to Stage-1 claims). Zenodo 4308658: `Metaweb_adults.csv` = 1,164×1,164 binary adjacency, **50,408 ones**; `Spp_Id.txt` = 1,164 ids; `SBMgroups_spp.csv` = 1,140 species in exactly **46 groups** (ids 1–46). Dryad 10.5061/dryad.jm63xsj7b = CC0, 4 files as claimed (`TetraEU_pairwise_interactions.csv` 16.1 MB etc.); direct file download returns **401** here (as Stage 1 found) — working access route is the GloBI Zenodo mirror. | none |
| `curonian-lagoon-linked-npzd-ewe` (appendix) | confirmed (record only) | Ertürk et al. 2015 resolves exact: *Computational Science and Techniques* 3(1):350–412, DOI 10.15181/csat.v3i1.1093; open article page e-journals.ku.lt/journal/csat/article/1420 live (HTTP 200). 23-group/Table-2 matrix claim not re-transcribed (appendix scope); Stage-1 ASSUMED stands. | none |
| `lithuanian-sandy-coast-ewe` (appendix) | confirmed (record only) | Razinkovas-Baziukas et al. 2017 resolves exact: *ECSS* 195:110–123; Morkūnė et al. 2024 resolves exact: *ECSS* 296:108591. Complete 40-group matrix remains unobtained, as recorded. | none |
| `curonian-lagoon-comparative-ecopath` (appendix) | confirmed (record only) | Tomczak et al. 2009 resolves exact: *Prog. Oceanogr.* 81(1–4):111–131, 11 authors. Open ICES CM 2005/M:01 PDF live (HTTP 200, application/pdf, 558 KB). EcoBase 626 `Tomczak_1990_CuronianLagoon` live: Lithuania/Russian Federation, 1,584 km², **"Number of Ecopath groups: 0"** — the registry-metadata limitation is verbatim, not an absence of the model. 12-compartment richness fail stands. | none |
| `lithuanian-coast-comparative-ecopath` (appendix) | confirmed (record only) | Same Tomczak et al. 2009 + ICES CM 2005/M:01. EcoBase 492 `Tomczak_1990_Lithuania` live: **12 Ecopath groups, 1 fleet, 7,000 km², period 1990** — verbatim. 12-group richness fail stands. | none |
| `curonian-macrophyte-isotope-subweb` (rejected) | rejected — confirmed | Morkūnė et al. 2022 resolves exact (*Water* 14(10):1565, 7 authors). Crossref abstract confirms SIAR/mixing-model design (gastropod/amphipod source fractions at two Curonian sites) — not a resolved community matrix. Rejection rationale stands. | none |
| `lake-druksiai-isotope-web` (rejected) | rejected — confirmed | Rakauskas 2014 resolves exact: *Zoology and Ecology* 24(2):160–167 (the "10." prefix is genuinely part of the published title). Isotope community-metrics study, no pairwise matrix; rationale stands. | none |
| `lithuanian-mammal-isotopes` (rejected) | rejected — confirmed | Balčiauskas et al. 2026 resolves exact: *Forest Ecosystems* 17:100533, 5 authors. Isotope/guild-reorganization study; no consumer–resource matrix; rationale stands (26 spp / 2,450 samples not re-counted — not load-bearing). | none |
| `lithuanian-soil-nematode-webs` (rejected) | rejected — confirmed | Renčo & Baležentienė 2015 resolves exact (*Biol. Invasions* 17(4):1025–1039); Čerevková et al. 2024 resolves exact (*Data in Brief* 57:111098); Mendeley DOI 10.17632/6pv5mfh7g8.1 resolves (302 → data.mendeley.com/datasets/6pv5mfh7g8/1). Abundance/feeding-type data, no trophic edges; rationale stands. | none |
| `lithuanian-leaf-miner-subweb` (rejected) | rejected — confirmed | Diškus & Dobrynina 2022 resolves exact (*Biologija* 68(2), title verbatim on live journal page; page range 91–100 not in Crossref but uncontradicted). Two-level plant–herbivore subweb; rationale stands. | none |
| `lithuanian-willow-galler-enemy-webs` (rejected) | rejected — confirmed | Kopelke et al. 2017 resolves exact (*Ecology* 98(6):1730). **All 10 Lithuanian Mangal networks re-queried live** (4772 Rociskiai, 4773 Sudargas, 4775 Jurbarkas, 4776 Kiduliai, 4778 Raudonė, 4782 Juodkrantė/Neringa, 4783 Šiluva, 4796 Nemirseta, 4797 + 4798 Palanga): every one `all_interactions:false`, willow-galler/natural-enemy subwebs in dataset 6 `kolpelke_et_al_2017`. European totals (96/52/126 nodes, 1,173 links) not re-counted — not load-bearing. Rationale stands. | none |

**Summary:** Tier 2: 1 checked → 1 confirmed. Appendix: 4 → all confirmed (record only). Rejected: 6 → all rejection rationales confirmed. **No corrections, no fabrications found.** Every DOI in the research file (13 checked via Crossref) resolves to the stated title/venue/volume/pages/authors.

## Tier 2 deep-check notes — `lithuanian-tetrapod-metaweb`

Everything Stage 1 claimed about the data checks out exactly, including the flagged problems:

1. **Access route confirmed.** Dryad API metadata and file list are public, but direct file downloads return `401 Unauthorized` in this environment — exactly as Stage 1 reported. The working, verified access route is the GloBI Zenodo review archive 10.5281/zenodo.15212858 (2025-04-13), whose `indexed-interactions.csv.gz` parses to precisely the claimed 145,677 rows / 83,568 unique pairs, all labelled `EUROPE`. Zenodo 4308658 (O'Connor companion, DOI 10.5061/dryad.bcc2fqz79) downloads freely. The matrix is obtainable; no Lithuanian subset exists in any deposit — geographic filtering via the O'Connor distribution layer is mandatory, as Stage 1 states.
2. **Count skew is real, not an Agent A error.** The four numbers genuinely disagree across deposits: 1,164 adult-matrix taxa (50,408 ones) vs 1,140 SBM-grouped species (46 groups) vs "1,136 interacting species" in the abstract vs 83,568 raw unique pairs. My parse adds detail: the 24 matrix taxa missing from the group file all have non-zero degree (they look like post-analysis taxonomic splits, e.g. *Podarcis cretensis*, *Pelophylax shqipericus*, *Vipera lotievi*), and 39 grouped species have zero adult-matrix degree (likely juvenile-stage interactors). The abstract's 1,136 is therefore neither 1,140 nor 1,101 — the version skew the research file flags for Stage 3 is confirmed and must be reconciled at curation, not silently resolved.
3. **Scope honesty confirmed.** Every interaction record is `localityName: EUROPE`; there is no observed Lithuanian community matrix anywhere in these deposits. The candidate is a potential-link metaweb with range-based filtering — correctly tiered 2 (high-curation-risk), correctly gated on a layout/basal-resource decision and on the ≤25-node aggregation test. Stage 3 must not present the output as locally observed ecology.
4. **Biome/saturation claims verified against the repo:** 28 live webs (estuary 10, marine 8, freshwater 3, grassland 3, terrestrial-forest 2, wetland 1, desert 1); no Lithuanian web live. Terrestrial-forest at 2/3 leaves room; estuary/marine/freshwater saturation calls are accurate.

## Missed candidates (pointers only)

None. The sweep's negative results are consistent with what I saw: EcoBase's only other Tomczak_1990 models are Puck Bay (Poland, already ledgered) and Gulf of Riga (Latvia, already ledgered); the 10 Mangal Lithuanian networks are all the same willow-galler dataset already rejected.

## Ledger actions

- 1 row → `verified` (Tier 2, high-curation-risk): `lithuanian-tetrapod-metaweb`.
- 4 rows → `confirmed (record only)` in Verified column (appendix candidates; tiers unchanged).
- 6 rows → `rejected — confirmed` in Verified column.
- No new `blocked` rows: nothing rejected for paywall/access reasons that a library login would fix (the one access quirk — Dryad 401 — has a working open mirror).
- Research file moved `researched/lithuania.md` → `verified/lithuania-research.md`; ledger Researched paths updated.

**Next:** run /foodweb-implement in a new chat only if the user accepts an explicitly labelled potential-link metaweb for `lithuanian-tetrapod-metaweb`; otherwise park Lithuania. If estuarine coverage ever reopens, the 23-group 2015 Curonian model is the first appendix candidate to promote.

---

## Stage-3 outcome (2026-12-14) — parked in `blocked/`

- `lithuanian-tetrapod-metaweb` → **`blocked`** (see `lithuanian-tetrapod-metaweb (blocked)` in `ECOSYSTEMS.md`). No web JSON was built.
- **Blocking gate:** the Maiorano et al. (2013) 300 m distribution layer upscaled to 10 × 10 km cells (`MASTER.bin10000_opthab_tresh0.Rdata`) required by the verified spec to select a source-defined Lithuanian species pool was never deposited in any public archive (absent from TETRA-EU, O'Connor 2020, Maiorano 2013 SI, Galiana 2021, Mestre 2025, and O'Connor 2024's Zenodo `10.5281/zenodo.10679902`, whose R code references it at an un-deposited local path). Substituting IUCN/GBIF layers is not permitted under the verified spec.
- **Additional Stage-3 findings:** count skew reconciled (O'Connor 2020 §2.2: 883 basal + intermediate + 40 top = 1,136 interacting species); 24 adult-matrix taxa lack SBM groups; 910/1,164 adult-matrix taxa (78.2%) have zero tetrapod prey (no producers/detritus/invertebrates/fish in TETRA-EU); 46-group pooling produces 100%-density links between generalist predator groups (wolf+fox g42, eagle-owl g46) and 8+ other groups each.
- **Revisit conditions:** (1) author deposit of the Maiorano-2013 10-km species-presence layer or per-ecoregion species lists (or an explicit human ruling on an alternative distribution layer); (2) human ruling accepting a clearly labelled potential-link composite and a sourced basal-resource layer; or (3) estuarine saturation reopening, in which case promote `curonian-lagoon-linked-npzd-ewe` (23 groups, open Table 2 matrix).
