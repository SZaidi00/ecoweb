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
| `npm run preview` + `npm run test:e2e` | 0 | all browser checks passed, 0 console or page errors (see the browser note below) |

The other agent's numbers (81 unit tests, 44 pipeline tests, 249 food webs) match these runs.

## Browser note

This computer had no Chrome, and Chrome for Testing could not be downloaded (googlechromelabs.github.io answered 403 at the proxy). I used Chromium 158 from the npm package `@sparticuz/chromium`, started through a wrapper that adds `--use-gl=angle --use-angle=swiftshader --enable-unsafe-swiftshader --ignore-gpu-blocklist --in-process-gpu --disable-background-timer-throttling --disable-renderer-backgrounding --disable-backgrounding-occluded-windows`. Without those flags the removal animation never finished in this headless browser, on the main branch build as well as the fix branch, so that was a problem with this computer, not the code. The run was `NO_PROXY=127.0.0.1 CHROME_PATH=<wrapper> npm run test:e2e --workspace @foodweb/web` against `npm run preview --workspace @foodweb/web -- --host 127.0.0.1 --port 5199`.

Note that the map pin test only checks that each pin opens its web when clicked. It does not check that the pin sits at its site (see N01).

## The same commands on each branch

All ten commands exited 0 on every branch, and `git diff --exit-code` showed no differences after the index rebuild on every branch.

| Branch | Pull request | Unit tests | Pipeline tests | Validator warnings |
|---|---|---|---|---|
| fix/step-1-critical-webs (`bb67336`) | #78 | 60 | 33 | 2,041 |
| fix/step-2-high-webs (`d7551e7`) | #79 | 60 | 33 | 2,041 |
| fix/step-3-high-app (`898dde5`) | #80 | 72 | 33 | 2,041 |
| fix/step-4-medium (`4cfc08f`) | #81 | 76 | 43 | 2,042 |
| fix/step-5-low (`82569eb`) | #82 | 81 | 44 | 2,040 |
