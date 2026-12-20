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

**Code audited alongside the webs:** `packages/cascade/src/focus.ts` and `apps/web/src/components/ChainOverlay.tsx` at `2e5ad2b`, covering the chain-path enumeration cap (see F-01).
