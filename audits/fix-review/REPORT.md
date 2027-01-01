# Review of the audit fixes in pull requests #78 to #82

Reviewed on 2027-01-01 against branch `fix/step-5-low` (commit `82569eb`), which contains all five steps. The audit is on branch `audit/full-verification` (#77). Nothing in the project, the pull requests or their branches was changed; this folder is the only addition.

**Correction, 2027-01-01:** the first version counted F091 as not fixed. #82 did add the two missing sentences, so F091 is verified fixed and the counts below are updated.

## The short answer

The fixes are mostly good: 117 of the 147 findings are verified fixed. But every pull request needs changes before merging, and one fix in #80 causes a new problem on the map.

| Pull request | Recommendation | Main reasons |
|---|---|---|
| #78 Critical | **Request changes** | Little Rock Lake is correctly withdrawn, but README still counts 250 webs. The Weddell Sea rebuild could not be compared with its source here, and its trophic levels are inflated by the pooling (krill 3.87, killer whale 6.55). |
| #79 High, food webs | **Request changes** | F034, F036 and F111 are not fixed, and the audit already holds the source values for all three. The Northern Oman Sea rebuild does not give back the paper's printed trophic levels, and its badge breaks the new rule. |
| #80 High, app | **Request changes** | The new map declutter draws 191 of 249 pins away from their study sites, 109 of them more than 1,000 km away (Lough Hyne in the Arctic, Zackenberg in the Sahara). |
| #81 Medium | **Request changes** | Five findings are only partly fixed (F006, F054, F079, F087, F142). The new label rules leave overlapping or missing labels, and 18 ledger candidates now appear twice. |
| #82 Low | **Request changes** | None of the SHA-256 values in AUDIT-REGISTER.md matches its file (they were taken from a Windows CRLF checkout). The cleanup moved some real data caveats out of the visitor notes. F025, F100 and F103 are not fully done (F103 because of N01). |

Because the branches are stacked, #79 to #82 also carry everything above them.

## What I checked, and the results

**Commands.** I ran all ten of your commands on each of the five branches (Node 22.24.0, Python 3.13.18). All pass on every branch, and the generated index files rebuild with no differences. On fix/step-5-low: 81 unit tests, 44 pipeline tests, 249 webs validated with 2,040 warnings, lint clean. These match the other agent's numbers. Details are in `baseline-commands.md`.

**Tests.** No test was deleted or skipped, and no lint, type or validator check was switched off. One existing species-index test changed its meaning, on purpose: 'overlap' links no longer merge pages, and a new test covers the overlap case. Three KNOWN_EXCEPTIONS entries were removed because their webs were fixed; the Chantuto-Panzacola one is still there. One gap: the map test only checks that each pin can be clicked, not that it sits at its site, which is why N01 passed.

**Browser.** This computer had no Chrome, and the Chrome for Testing download site is blocked here. I used the Chromium build in the npm package `@sparticuz/chromium` (Chromium 158), run through a small wrapper script that turns on software graphics. Without that, the removal animation never starts in this headless browser, on main as well as on the fix branch. With it, `npm run test:e2e` passes, with 0 console or page errors. I also used the site myself at 1440x900, 1366x768 and 390x844: map, zoom, biome filter, keyboard (Tab to a pin, Enter; Enter on a species, Escape, Back), removing a species and restoring, the phone layout, and the About page links. Screenshots are in `screenshots/`.

**Findings.** Each of the 147 findings is marked in `FINDINGS-STATUS.md`, with evidence.

| Status | Count |
|---|---|
| Verified fixed | 117 |
| Not fixed (including partly fixed) | 12 |
| Disputed | 0 |
| Not fully checked | 18 |

"Not fully checked" means the file shows the change the audit asked for, but I could not reopen the source here. Usually the reason is that this computer cannot download data files or the source is a page image. Where a public copy existed I used it: the EcoBase models on GitHub (which settled F110, F111, F112 and F130), PubMed Central, and the journal PDFs my reader could open.

**The three sources the other agent said were missing.**

- **F034 (Azores):** the audit opened Supplementary Table 1 (`Table 1.docx`, Frontiers article 217514) and lists every difference.
- **F036 (Chantuto-Panzacola):** the audit read Table 4 of the thesis PDF and gives all five corrected values. I reached the same PDF, and the parts my reader could place agree with the audit.
- **F025 (Celtic Sea):** no new source is needed. The fix is a modelling choice (give bacteria their own node, or drop the link and say so), and #79 already rebuilt this web from the same thesis tables the agent says it could not open.

**Weddell Sea, Northern Oman Sea and the 239-file change.**

- **Weddell Sea:** the four unsupported links are gone, and the 40 fishes are back in an 'Other fishes' pool. I could not compare the 164 pooled links with GATEWAy. Pooling inflates the trophic levels (N02).
- **Northern Oman Sea:** the rebuild moved 39 links and weights. But the levels recomputed from the new matrix are far from the paper's printed ones (medium demersals 5.59 against 2.86), which suggests Table 3 may still be misread. The badge should be composite (N04).
- **The 239-file change in #82:** mostly text cleanup, and the spot checks hold. But it moved some real caveats out of visitor text (N08), and the register hashes for all changed files are CRLF hashes (N12).

## New problems

All 13 are in `NEW-PROBLEMS.md`, each with a suggested correction. The ones that matter most:

1. **N01 (High, #80):** map pins are drawn up to 6,000 km from their sites, and zooming in does not bring them back. The map caption still says 'each pin marks the study site'. This also undoes F102 and F103 on screen.
2. **N12 (Medium, all PRs):** none of the register hashes matches its LF file, so `sha256sum` never confirms them.
3. **N08 (Medium, #82):** some data caveats moved to the build notes (Barents 0.15 cells, a link not in the Nepenthes figure, Chatham Rise's report-only source, Otago's parasite link types, two Moreton Bay print discrepancies).
4. **N04 (Medium, #79):** the Northern Oman Sea badge and levels.
5. **N02 (Medium, #78):** the Weddell Sea levels, and producers drawn eating zooplankton.
6. **N13 (Medium, #81):** labels overlap at 1366 px and vanish during a removal.

## Files to download for me (checklist)

- [ ] GATEWAy 1.0 CSV: `gateway_foodwebs.csv.zip` from networks.skewed.de/net/gateway_foodwebs (or the iDiv GATEWAy 1.0 CSV). Needed for F032 Weddell Sea, F028 and F029 Lough Hyne.
- [ ] Morato et al. 2016, Frontiers in Marine Science, Supplementary Table 1 (`Table 1.docx`). Needed for F034.
- [ ] UNAM thesis `0796292.pdf`, Table 4, pages 34-36. Needed for F036.
- [ ] Hernvann et al. 2020 Data Sheet 1 (Tables B2, B4), or Hernvann 2021 thesis HAL tel-05144643 pp.347-350. Needed for F024.
- [ ] Tajzadeh-Namin et al. 2020 PDF (jifro.ir/article-1-4312-en.pdf), Table 3, read by a person. Needed for F044.
- [ ] `data-empirical-nar.zip` from Dryad 10.5061/dryad.zcrjdfndg. Needed for the 26 links of F116.
- [ ] Zeller et al. (eds) 2003, Fisheries Centre Research Reports 11(6), Table 2 p.241. Needed for F016.
- [ ] Zeller, Christensen & Pauly (eds) 2001, Fisheries Centre Research Reports 9(4), Table 2 p.117. Needed for F017.
- [ ] Damiano & Lercari 2022, Lat. Am. J. Aquat. Res. 50(3), Table 2A pp.415-416. Needed for F041.
- [ ] Lovvorn 2023, Ecosystems 26, Electronic Supplementary Material 1, Appendix Table A1. Needed for F104.
- [ ] Mann-Vollrath et al. 2024, Scientific Reports, Supplementary Table 1S. Needed for F105.
- [ ] Gravesen et al. 2024, Ecology and Evolution (doi 10.1002/ece3.70687), Figure 6. Needed for F123.
- [ ] Cornaby 1974, Biotropica, Zenodo 10740541, Figure 1. Needed for F126.
- [ ] Rosenthal, Clarke & Dayton 1974, Fishery Bulletin (NOAA PDF), Figure 9 p.683. Needed for F141.
- [ ] Büring et al. 2024, JMBA (doi 10.1017/S0025315423000887), Methods. Needed for F023.
- [ ] Saigo et al. 2015 (CONICET PDF), Figure 2. Needed for F135.
- [ ] Wolff, Hartmann & Koch 1996, Rev. Biol. Trop. 44(S3), abstract p.215. Needed for F144.
- [ ] Alcorlo, Baltanás & Montes 2001, Hydrobiologia 466 (doi 10.1023/A:1014594408119), diet matrix. Needed for F142.
- [ ] Pinkerton 2013 `EEZ000006-Appendix22-Pinkerton-Trophic-model.pdf`; Bulman et al. 2006 FRDC `2002-028-DLD.pdf`; Bulman, Butler & Condie 2002 (Tasmanian Seamounts). Needed for F079.
- [ ] Optional: CEFAS Science Series Technical Report 117, Table 4. For F111, although EcoBase already settles it.

## What I could not check (checklist)

- [ ] The links of the 18 findings marked 'not fully checked', against their sources (the files above).
- [ ] Whether external links open (DOIs, Wikipedia, iNaturalist, data links): this computer cannot reach most of those hosts. I only checked that they are well formed. Two source links still use http (cape-verde-shelf-ecopath and gulf-of-maine-1977-ecopath, both on seaaroundus.org), but that predates these pull requests.
- [ ] The site in Chrome, Safari and Firefox on real devices: I used one Chromium build with software graphics.
- [ ] All 185 paths inside the 142 research files (F094). I checked only the ledger and REGION-CANDIDATES links.

## Decisions for you

1. **The map (N01):** pins at their true sites with overlap handled per zoom, or the current spread-out layout with the caption changed. I suggest true sites.
2. **Weddell Sea levels (N02):** show source-based levels, or keep the pooled levels with a sentence saying what they mean.
3. **Whether to merge the stack now with follow-up fixes, or hold until the 'not fixed' items are done.** The 'human-reviewed' labels are untouched and still yours to confirm. Weddell Sea in particular was fully rebuilt by AI on 2026-12-31.

## Files in this folder

- `FINDINGS-STATUS.md`: every finding with its status and evidence (built from `verdicts.jsonl`)
- `NEW-PROBLEMS.md`: new problems with suggested corrections (built from `new-problems.jsonl`)
- `baseline-commands.md`: command results
- `screenshots/`: map before and after, Serengeti labels before and after, a removal at desktop and phone size
- `mappings/`: node-to-source-group mappings used with EcoBase
- `scripts/`: the checking scripts:
  - `cascade_final_loss.mts` (F001)
  - `pin_displacement.mts` (N01)
  - `register_hashes.py` (N12)
  - `validator_mutations.py` (F014)
  - `ecobase_model.py`, `ecobase_compare.py` (EcoBase checks)
  - `tl_check.py`, `webdiff.py`, `where_changed.py`, `text_repeats.py`
  - `build_status.py` (builds the two tables)
