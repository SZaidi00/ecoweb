# Gulf of Guinea West — Stage 2 verification

**Verified:** 2026-12-23 · **Research file:** `implemented/researched/gulf-of-guinea-west-research.md` (conveyed from `researched/`) · **Region row:** `gulf-of-guinea-west` (P2)

## Verdict table

| id | verdict | evidence | corrections |
|---|---|---|---|
| ebrie-lagoon-ecopath (Tier 2, score 10) | **confirmed** | Citation real: Villanueva M.C., Lalèyè P., Albaret J.-J., Laë R., Tito de Morais L., Moreau J. 2006, "Comparative analysis of trophic structure and interactions of two tropical lagoons", *Ecol. Model.* 197(3–4):461–477, DOI 10.1016/j.ecolmodel.2006.03.016 — resolves; title/authors/year/journal/pages all match. Open AAM re-downloaded from Archimer (`archimer.ifremer.fr/doc/00000/2009/1631.pdf`): **574,196 B, sha256 f1688374…, 52 pp — byte-exact match to Stage-1 record**. Table 3 confirmed as "Diet matrix composition (%) of functional groups considered in the Ébrié lagoon model": **42 groups** (34 fish rows 1–34 incl. *Sphyraena afra*, *Pseudotolithus* spp., *Ethmalosa fimbriata*, *Sarotherodon melanotheron*, *Tilapia guineensis*, *Chrysichthys nigrodigitatus*, *Hydrocynus forskahlii*; then Shrimps, Crabs, Mollusks, Zoobenthos, Zooplankton, Phytoplankton, Phytobenthos, Detritus) × 39 predator columns; text layer extracts cleanly with `pdftotext -layout`. Story claims confirmed in abstract: Ébrié phytoplankton-dominated vs detritus-driven Nokoué; TL 2–3 biomass concentration. | none |
| keta-lagoon-ecopath (appendix) | **confirmed (record only)** | Citation exists: Abobi S.M. et al. 2024, "Assessing the trophic structure and functioning of a large tropical lagoon. Case study: Keta Lagoon, Ghana", *West African Journal of Applied Ecology* 32(1) — open access, canonical record AJOL 272701 (UG journal site article 3152 = same article). 17-group count and diet matrix **not** checked (appendix scope). | none material; canonical AJOL id 272701 noted for Stage-1 retry |
| togo-shelf-ecopath (appendix) | **confirmed (record only)** | EcoBase record exists: "Togo shelf, Togo, Sedzro K.M. (2011)", Ecopath with Ecosim, GCLME workshop origin; dissemination false per Stage 1. Remains appendix (access). | none |
| sakumo-lagoon-ecopath · ghana-shelf-ecopath-2005 · liberia-shelf-ecopath | rejected (at Stage 1, stands) | Richness rejections (13/13/14 groups); not re-checked. | — |

## Notes

- **Nokoué forward note:** the AAM's Table 4 ("Diet matrix composition (%) of groups considered in Lake Nokoué model") exists as Stage 1 claimed; the 31-group count was **not** verified here — that belongs to the `nigeria-benin` row's verification.
- **Stage-3 caution:** Table 3 spans two AAM pages (predators 1–20, then 21–39); alignment of the text-layer columns was spot-checked on extracted layout but should be confirmed against a page render during extraction, per Stage-1 note.
- **Missed candidates:** none. (EcoBase 135/136 Sierra Leone, 44 groups open, was noted by Stage 1 as belonging to the Sierra Leone row — not this row's business.)

## Verified source location (for Stage 3)

Matrix: Villanueva et al. 2006, **Table 3** (Ébrié model diet matrix), open author manuscript at `https://archimer.ifremer.fr/doc/00000/2009/1631.pdf` (52 pp, sha256 f1688374…). Model also indexed in EcoBase (Ébrié lagoon 1980–1981, Côte d'Ivoire, Villanueva M.C.S.; "42 functional groups" corroborated in Colléter et al. EcoBase paper).
