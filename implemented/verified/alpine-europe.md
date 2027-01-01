# Alpine Europe (Switzerland, Austria & Liechtenstein) — Stage 2 verification

**Verified:** 2026-12-21 · **Research file:** `implemented/researched/alpine-europe-research.md` (moved from `implemented/verified/alpine-europe.md`)
**Stance:** research treated as wrong until proven right. All quantitative claims re-derived from a fresh download of the source data.

## Verdict table

| Candidate | Tier | Verdict | Evidence |
|---|---|---|---|
| grand-caricaie-marsh-webs | 2 | **confirmed** (spot check, 2 minor corrections) | See below — every load-bearing claim re-verified against freshly downloaded GATEWAy bytes |

## grand-caricaie-marsh-webs — evidence

**Source data re-obtained (not trusted from Stage 1):** Netzschleuder `gateway_foodwebs` bundle re-downloaded 2026-12-21
(`gateway_foodwebs.csv.zip` → nodes.csv / edges.csv / gprops.csv; entry cites Brose et al. 2019 Nat. Ecol. Evol. 3(6):919–927
DOI 10.1038/s41559-019-0899-x, upstream GATEWAy v1.0 iDiv DOI 10.25829/idiv.283-3-756, CC BY 4.0).

**Claims that check out exactly:**

- 8 Grand Caricaie webs present; all 11,497 edges carry citation `Cattin Blandenier (2004)` ✓
- Per-web node counts 125–211 ✓ — Clmown1 211 · Clmown2 177 · ClControl1 172 · ClControl2 125 · Scmown1 154 · Scmown2 158 ·
  ScControl1 174 · ScControl2 159
- Link-type totals: **ibi 9,845 + nibi 1,652** ✓ exact match to research claim
- ScControl1 example: **174 nodes, 1,342 links** ✓ exact (ibi 1,065 + nibi 277)
- ScControl1 metabolic split 166 invertebrate / 3 ectotherm vertebrate / 5 endotherm vertebrate ✓ exact
- Design 2 × 2 × 2 ✓ — web names verbatim: "Grand Caricaie marsh dominated by Cladietum marisci, mown/not mown (1,2)" and
  "…dominated by Schoenus nigricans, mown/not mown (1,2)"
- Location "Switzerland, Lake Neuchatel", lat 46.93845–46.94191 N / lon 6.98182–6.98729 E (research: 46.94 N 6.98 E) ✓;
  ecosystem_type `terrestrial aboveground` ✓; methodology `published account internet field natural history` ✓
- No primary-producer or detritus nodes in any of the 8 webs (consumers only) ✓ — the basal-node gap is real and must be
  handled at Stage 3 from the thesis
- Binary links (no weights in bundle) ✓

**Citations all real (Crossref-resolved):**

- Cattin Blandenier M.-F. 2004, *Food web ecology: models and application to conservation*, PhD thesis, Université de
  Neuchâtel ✓ — corroborated in two independent bibliographies; **and openly downloadable** (official Grande Cariçaie site,
  grande-caricaie.ch PDF, HTTP 200, 2,606,916 B) — better access than Stage 1 recorded ("thesis text was not read" risk is
  closable at Stage 3 without library access)
- Bersier, Banašek-Richter & Cattin 2002, *Ecology* 83:2394–2407 ✓ (10.2307/3071801)
- Banašek-Richter, Cattin & Bersier 2004, *J. Theor. Biol.* 226:23–32 ✓ (10.1016/s0022-5193(03)00305-9)
- Cattin, Blandenier, Banašek-Richter & Bersier 2003, *Biol. Conserv.* 113:179–188 ✓ (10.1016/s0006-3207(02)00297-5)
- GATEWAy itself: Brose et al. 2019 DOI 10.1038/s41559-019-0899-x ✓

**Story claims ✓** — Grande Cariçaie is the largest lakeside marsh/wetland in Switzerland (~2,300–3,000 ha, south shore of
Lake Neuchâtel, cantons Vaud/Fribourg/Neuchâtel) and a Ramsar-classified site; mowing (fauchage) is its ongoing management,
matching the mown-vs-unmown experimental design.

## Corrections (minor, non-blocking)

1. **Vertebrate misattribution in the ScControl1 example.** Research lists "red fox, hobby, grasshopper warbler, sand
   lizard, slow worm" as the vertebrates. The 8 actual vertebrates: 5 endotherms = red fox (*Vulpes vulpes*), hobby
   (*Falco subbuteo*), grasshopper warbler (*Locustella naevia*), **roe deer (*Capreolus capreolus*), field vole
   (*Microtus agrestis*)**; 3 ectotherms = slow worm (*Anguis fragilis*), sand lizard (*Lacerta agilis*), **grass snake
   (*Natrix natrix*)**. All five named species do occur in the web and the 3/5/166 counts are exactly right — but sand
   lizard and slow worm are ectotherms, and roe deer, field vole and grass snake were omitted from the example.
2. **Taxonomy mix incomplete.** "(73/35/52)" species/genus/family for ScControl1 sums to 160 of 174 nodes; 14 nodes (8%;
   8–19 per web across the set) have blank `taxonomy_level`. The per-class counts are accurate; the implied "nodes are a mix
   of species, genus and family" understates the unresolved residue.
3. **Sweep-log inaccuracy (out of candidate scope).** "Lake Constance … already built" is wrong: `lake-constance-pelagic`
   is a ledgered Tier-2 Germany row at "confirmed (record only)" — **not implemented** (ECOSYSTEMS.md:564). Consequence: no
   double-work risk for this row, but Lake Constance remains unbuilt backlog, not shipped.

## Stage-3 implementation notes

- Apparent duplicate taxon names within a web (e.g. *Neoscona adianta* ×3, Lycosidae ×3, Delphacidae ×2 in ScControl1) are
  distinct **life-stage nodes** — the bundle's node unit is taxon × life stage × web (per Netzschleuder entry description).
  Aggregation must decide name-level vs name+lifestage pooling explicitly.
- Basal resources absent from GATEWAy (consumers only) → the mown/unmown vegetation and detritus base must come from the
  open thesis PDF; salmon rule applies (union of binary links, no invented weights).
- Quantitative-versions lead remains unconfirmed (risk stands): Cattin, Bersier, Banašek-Richter, Baltensperger & Gabriel
  2004, *Nature* 427:835–839 (10.1038/nature02327) is from this group but is a modelling paper — no quantitative web matrix
  verified.
- Rejected leads in the sweep log (Kopelke sawfly, Rejmánek–Starý aphid host–parasitoid surfaces; no Ecopath models for
  Lake Geneva/Zurich/Neusiedler See) were not re-chased; they are screening claims, not ledgered candidates, and are
  consistent with the databases as known.

**Missed candidates:** none found beyond Stage 1's notes.
