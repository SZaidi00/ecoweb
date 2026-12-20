# Stage-4 audit register

Every web that has had an independent Stage-4 fact and integrity audit is listed here, so later audits can skip work that is already done.

**How to use it**

1. Before auditing a web, look it up here.
2. Compare the web file's current SHA-256 (`sha256sum data/webs/<biome>/<id>.json`) with the hash recorded here.
   - **Same hash and verdict `PASS`:** the data is already certified. Only re-check what changed elsewhere, such as the app code, the species index or the About page.
   - **Different hash:** the web changed after it was audited. Re-audit at least the changed parts. Run `git diff <audited-commit> -- <file>` to see them.
   - **Verdict `FAIL`, `NEEDS FIXES` or `UNVERIFIED`:** after the fixes, re-check the listed open items. Each audit's report shows what was already reconciled and does not need repeating.
3. Add a row (or update the existing one) at the end of every audit. Link the full report.

Webs not listed here have **not** had a Stage-4 audit.

| Web id | File | Audited at commit | Web file SHA-256 at audit | Audit date (UTC) | Verdict | Checked in full | Still open / unverified | Report |
|---|---|---|---|---|---|---|---|---|
| `santa-barbara-kelp-forest` | `data/webs/marine/santa-barbara-kelp-forest.json` | `2e5ad2b` | `8ab300f9cf2c5f78b37010a770e4ce3e3d5252d0d99c604c2cdb29762bdbe4dd` | 2026-12-20 | **FAIL** (2 High; the web data itself reconciled exactly) | Source CSVs parsed (1,098 nodes / 21,956 links); all 492 species partitioned with no gaps or overlaps; 196/196 edges reproduced (0 missing, 0 extra, 0 unaccounted cells); all 25 TLs recomputed (max diff 0); 48 inversions; Crossref citations; zod check on all 88 webs; both index regenerations identical; all 25 cascade removals; chains; browser E2E | Chain-cap regression (F-01); "Sea urchins" species-index merge (F-02); tagline cascade claim; 2 non-feeding edges; WebPanel "pools several species" copy; locality disclosure; human-review evidence; mirror ↔ Dryad v9 identity and interaction-code definitions **UNVERIFIED** (Dryad 403, nature.com login redirect) | [2026-12-20-santa-barbara-kelp-forest.md](2026-12-20-santa-barbara-kelp-forest.md) |

## Fixes applied since audit (not yet independently re-audited)

| Web id | Fix date | Web file SHA-256 after fixes | Findings addressed | Still open |
|---|---|---|---|---|
| `santa-barbara-kelp-forest` | 2026-12-20 | `52fcc7da2363b396b5cc48dd9629088caa34f47a8c3d67a6d59ee56c66eaf687` | **F-01:** chain paths sampled per direct prey, every producer shown first, shortest paths first, duplicate rows removed, cycle dead ends dropped, at most 24 rows, cap disclosed in the UI; regression test added. **F-02:** removed the partial-pool aliases "Sea urchins" (Lough Hyne grazers, San Jorge echinoderms) and "Sea stars" (Lough Hyne starfish-brittlestars); species page counts distinct ecosystems. **F-03:** tagline reworded. **F-04:** 5 non-feeding association rows (codes 20 and 6) excluded, giving 194 edges; 5 pool TLs moved by 0.01; 46 inversions; licenseNote, About note and ledger updated. **F-05:** WebPanel example uses a multi-species, non-detritus functional group. **F-06:** link-locality disclosure added to the licenseNote and About note. **L-01:** detritus TL wording. | F-07 (human confirmation of the marine-saturation gate and the "human-reviewed" curator label), F-08 (mirror ↔ Dryad identity, code definitions), L-02 to L-06. A different person or session should re-audit the changes, not the one that made them. |

**Code audited alongside the webs:** `packages/cascade/src/focus.ts` and `apps/web/src/components/ChainOverlay.tsx` at `2e5ad2b`, covering the chain-path enumeration cap (see F-01).
