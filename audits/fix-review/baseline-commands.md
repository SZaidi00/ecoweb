# Baseline command results on fix/step-5-low

Commit checked: `82569eb` (fix/step-5-low), 2027-01-01. Node v22.24.0, npm 10.9.9, Python 3.13.18 (in a fresh virtual environment).

| Command | Exit code | What it reported |
|---|---|---|
| `npm ci` | 0 | installed without errors |
| `python -m pip install -r scripts/pipeline/requirements.txt` | 0 | installed without errors |
| `npm run build:index` | 0 | |
| `npm run build:species-index` | 0 | |
| `git diff --exit-code` | 0 | no differences: the generated index files rebuild exactly |
| `npm run build` | 0 | one Vite chunk-size warning only |
| `npm test` | 0 | 81 tests passed in 11 files (cascade 15, web 50, schema 16) |
| `npm run lint` | 0 | no problems |
| `npm run validate:data` | 0 | 249 webs validated, 2,040 warnings |
| `npm run test:pipeline` | 0 | 44 passed |
| `npm run preview` + `npm run test:e2e` | not run | no Chrome on this computer, and the hosts that serve Chrome for Testing are blocked by this computer's network settings (googlechromelabs.github.io answered 403 at the proxy) |

The other agent's numbers (81 unit tests, 44 pipeline tests, 249 food webs) match these runs.
