# Verification — Stream & river webs (Stage 2 of 3)

**Region:** `theme-streams-rivers` (thematic cross-cut)
**Verified:** 2026-12-25 (Agent B — independent check)
**Verdict:** Tier 1: 0 checked · Tier 2: 1 checked (confirmed 0, corrected 0, **rejected 1**) · appendix: 0
**Surviving `verified` candidates:** 0 → conveyor exception applied; this verdict file and the research file are parked in `blocked/` with a `blocked` revisit row.

## Verdict table

| Candidate | Tier | Verdict | Evidence | Corrections / required revisit |
|---|---|---|---|---|
| `dorset-drought-stream-webs` | 2 (score 9) | **rejected** (matrix direction not encoded; salmon-rule / vertical-layout gate fail; unkeyed ID 18; prose-vs-deposit mismatch) | Citation exact and OA: Ma, Kratina, Ledger & O'Gorman 2025, *Commun. Biol.* 8:1641, DOI 10.1038/s42003-025-09035-2 (published 2025-11-24, CC BY 4.0; Crossref + Europe PMC PMC12644991). Edge lists obtained and parsed from PMC Open Data S3: Supplementary Data 1 = `42003_2025_9035_MOESM3_ESM.xlsx` (50,700 B; tabs `C1`–`C4`, `D1`–`D4`, columns `Consumer`, `Resource`), cross-checked byte-value identical against the eight `test_MSC1–4` / `test_MSD1–4` `.edgelist` files in Supplementary Software (`42003_2025_9035_MOESM5_ESM.zip`). Per-web nodes and link rows match Stage 1 exactly (controls 59/63/61/65 nodes, 300/323/419/422 links; drought 47/46/49/52 nodes, 277/186/238/263 links; also match SI Table 8 consumer+resource sums). Site FBA River Laboratory, Dorset (Ledger 2013 Methods: 50°40′48″N, 2°11′06″W = 50.6800, −2.1850); 3,643 dissected invertebrates at end of experiment verbatim in Ma Methods and Ledger 2013 abstract; no fish (Table 10 is invertebrates + diatoms/algae + detritus/plant fragments/fungi). **Blocker:** rows are an undirected-pair serialization (0 reciprocal pairs in any sheet; every non-self pair satisfies one global topological order `pos(A) < pos(B)` — consistent with MAGNA++ undirected edgelist export). Column labels do not give direction: col A `Consumer` holds a basal resource on 263/300 (C1), 287/323 (C2), 369/419 (C3), 366/422 (C4), 250/277 (D1) links — e.g. Amorphous detritus (ID 2) appears as `Consumer` of 29 animals in C1, Navicula diatom (ID 39) of 7 animals, while `(5,2)` also has Ancylus eating detritus. Literal transcription inverts most of the web. | Orienting by Table 10 taxon identity (animal eats basal) fixes direction only for the ~95–99% basal–animal links (C1: 293 basal–animal, 7 animal–animal; C4: 400 vs 22). Omitting direction-ambiguous animal–animal links flattens every web to 2 trophic levels (all animals eat basal directly; shortest chain length = 1 for 100% of consumers) and erases predator cascades. Keeping ≥3 trophic levels requires assigning predator→prey direction on 1–22 animal–animal links per web that the deposit does not state — curator inference, barred by no-reconstruction/salmon rules. Revisit only with authors' original directed consumer×resource matrices (Ma / Ledger) and a complete species key including ID 18. |

## Detailed notes on resolved and newly found discrepancies

1. **Agent A's 847 vs 783 caveat — resolved.**
   - Distinct pairs across all 8 sheets of Supplementary Data 1: **847** (**846** excluding one cannibalism self-loop `(52, 52)` in `C3`; zero other self-loops, zero duplicate rows within or reciprocal rows within sheets). Union of node IDs in edge lists = all **74** IDs `1–74` (74 unique IDs across the union; each individual web has 46–65).
   - The paper prose's **783 pairwise trophic interactions among 74 trophic elements** is copied from Ledger, Brown, Edwards, Milner & Woodward 2013 (*Nat. Clim. Change* 3:223–227, DOI 10.1038/nclimate1684, green OA manuscript incl. SI read at `https://eprints.whiterose.ac.uk/id/eprint/76085/3/Drought%2520alters%2520the%2520structure_TEXT-LEDGER-%2520NCLIM-12010074D_with_coversheet.pdf`), which printed **783 interactions among 84 trophic elements** and mean richness/links **61.0 ± 1.6 → 48.0 ± 1.5 taxa** and **376.3 ± 36.2 → 248.0 ± 23.1 links**.
   - Ma's deposited edge lists give per-web link means of **366.0** control (`1464/4`) and **241.0** drought (`964/4`) and node means **62.0** and **48.5** — close to but not identical with Ledger 2013's printed values (re-analysis/filtering of Ledger's webs is undocumented). Ma cites "Supplementary Table 3" for 783/74, but Table 3 in SI PDF is a species-alignment table (per-web consumer/resource counts are in Table 8, which matches the edge-list node counts). Use deposit numbers if a future directed matrix is ever built, never prose 783.

2. **Species ID 18 missing from key (Table 10).**
   - Supplementary Table 10 (MOESM1 PDF page 17, verified in both raw text and layout extraction) lists **73** names for IDs `1–17` and `19–74`, skipping **18** between `17 Diatoma vulgare` and `19 Elmis aenea`.
   - ID **18** is present in edge lists of **D1** (17 rows with col A neighbor = basal, col B = 18) and **D3** (15 rows col A = 18, 5 rows col B = 18; 20 rows total), and absent from C1–C4, D2, D4. All of ID 18's partners are basal resources (diatoms, algae, detritus, plant fragments, fungi). Its name must never be guessed; author-supplied key required to use D1/D3 complete.

3. **Direction-ambiguous animal–animal links (exact pairs observed).**
   - Counts of animal–animal rows per sheet: C1 = 7, C2 = 5, C3 = 17 (incl. `(52,52)` self-loop → 16 non-self), C4 = 22, D1–D4 = 1 each (`(35 Macropelopia sp., 37 Microtendipes sp.)` in all four).
   - Direction flips even within these rows: e.g. `(22 Erpobdella leech, 30 Heterotrissocladius midge)` has predator in col A, whereas `(13 Cricotopus, 52 Polycentropus)` and `(30 Heterotrissocladius, 35 Macropelopia)` have prey in col A and predatory caddis/tanypod in col B. Guild inference can guess many (leech/Sialis/tanypod eat midges), but is still ungrounded in a directed source matrix.

4. **Other Stage 1 claims checked and refined:**
   - **Qualitative only:** deposit contains binary presence/absence gut-content links only. Ledger 2013 computed biomass fluxes `Fij` from production estimates, but those weighted matrices are not in Ma's supplementary files (`MOESM4` is figure/plot source statistics, not a diet matrix). Any future build is `qualitative: true`, empirical only with directed matrix.
   - **Six-day story phrasing:** it is six days of **flow cessation / drying per month** in **experimental outdoor stream mesocosm channels** (12 m channels, 4 blocks × 2 channels, March 2000–February 2002, two-year treatment), not a natural river drying six days a month. Stage 1 already flagged experimental-channel and no-fish caveats; these stand. Figure labels in SI Tables 3–6 call the communities "Millstream" (same FBA River Laboratory Mill Stream setting as `mill-stream-chalk-web` — same-site overlap caveat for saturation/duplication stands).

## Sources and access notes (for revisit)

- Publisher page / Springer static ESM (`nature.com`, `static-content.springer.com`) and Internet Archive (`web.archive.org`) returned HTTP 503 ("Backend is unhealthy" / "Temporarily Offline") from this network at verification time.
- Working open route used (fast, no auth): Europe PMC fullTextXML (`https://www.ebi.ac.uk/europepmc/webservices/rest/PMC12644991/fullTextXML`) and AWS PMC Open Data S3 bucket keys `PMC12644991.1/42003_2025_9035_MOESM{1_ESM.pdf,2_ESM.pdf,3_ESM.xlsx,4_ESM.xlsx,5_ESM.zip}` under `https://pmc-oa-opendata.s3.amazonaws.com/`. Europe PMC `supplementaryFiles` endpoint timed out/streamed too slowly; avoid it.
- Ledger et al. 2013 NCC publisher SI (`nclimate1684-s1.pdf` on Springer ESM) was unreachable due to the same Springer 503; its green-OA accepted manuscript (White Rose link above) embeds SI Methods 1–4, Fig. 1–2, and Tables 1–2 (taxon lists) — no directed matrices. Directed matrices likely sit only with M.E. Ledger (original experiment) / A. Ma.

## Missed candidates (pointers only)

- None. (`mill-stream-chalk-web`, `broadstone-stream`, `hengill-stream-webs`, `nz-stream-webs` and `coweeta-litter-exclusion-flow-webs` are already ledgered and verified elsewhere; Stage 1's non-buildable notes on Layer et al. 2013, Hubbard Brook and Trinidad guppy streams were not re-researched per Stage 2 scope.)

## Ledger actions

- Row `dorset-drought-stream-webs` → Verified status `rejected (matrix direction not encoded; salmon-rule/layout gate)` pointing at `blocked/theme-streams-rivers.md`; Researched path updated to `blocked/theme-streams-rivers-research.md`.
- New row `dorset-drought-stream-webs (blocked)` added for revisit with directed matrices + complete ID 18 key.
- Research file moved `researched/theme-streams-rivers.md` → `blocked/theme-streams-rivers-research.md`.
