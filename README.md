# Food Web Explorer

An open-source, interactive web app that lets a general audience explore real-world food webs: see how species in an ecosystem are connected, trace what a species depends on (and what depends on it), and simulate what happens when a species is removed. Think "interactive documentary of ecosystems," not "network analysis tool."

![Focus view and cascade simulation in Prince William Sound](docs/hero.gif)

## Features

- **An atlas of real ecosystems** — 250 curated food webs across eight biomes (100 marine, 53 freshwater, 49 estuary, 15 forest, 11 wetland, 9 tundra, 8 grassland, 5 desert), from Antarctica to Svalbard, each built from published studies with full citations.
- **A provenance badge on every web** — *Empirical study* means the study's own fieldwork supplied every feeding link (71 webs). *Curated composite* means some links or diets came from other studies or published literature (179 webs).
- **Species Focus View** — select any species to light up its direct prey and predators while the rest of the web dims; trace dependencies down to the producers.
- **Species index** — look up any species or group and see every ecosystem it appears in.
- **Cascade Mode** — remove a species and watch a staggered ripple of effects through the web: who starves, who struggles, who is released. Clearly labeled as structural dependency, not population prediction.
- **Honest science** — nodes follow the groups the source studies measured (the "Salmon (adults)" node in Prince William Sound pools five Pacific salmon species), sometimes merged further to stay within 25 nodes, and each group says what it pools. We never invent resolution the data doesn't have. Edges with unquantified strength are drawn dashed.
- **Legible by design** — every web is capped at 25 nodes, laid out deterministically by trophic level, with depth delivered through zoom layers (Biome → Ecosystem → Species), not density.

**Featured web — Tapajós River, Brazilian Amazon** (Capitani et al. 2021, *Regional Environmental Change*): a 24-node, fully weighted web from a published Ecopath model of the lower Tapajós, where the flooded forest feeds the river's flagship fish (tambaqui, arapaima, giant catfishes) and removing the forest node replays the paper's deforestation scenario. One caveat: the paper's own trophic-level table is paywalled, so this web's trophic levels were **recomputed from the published diet matrix** after pooling rather than copied from the paper — the method is documented in the web's `meta.licenseNote`.

## Quick Start

Requires Node.js 22 LTS (see `.nvmrc`) and npm. The data pipeline additionally needs Python 3.12+ (`pip install -r scripts/pipeline/requirements.txt`).

```sh
npm install
npm run dev
```

Then open the printed local URL in your browser.

Other useful commands (from the repo root):

- `npm run build` — typecheck and build all workspaces
- `npm test` — run unit tests (Vitest)
- `npm run lint` — lint the codebase
- `npm run validate:data` — validate the ecosystem data files in `data/webs/`
- `npm run build:index` — regenerate `data/webs/index.json` from the web files
- `npm run build:species-index` — regenerate `data/species/` from the web files (CI fails if it is out of date)
- `npm run test:pipeline` — run the Python data-pipeline tests (pytest)

## Architecture

```
apps/web            React 18 + TypeScript + Vite SPA (PixiJS v8 renderer, Tailwind)
packages/schema     JSON Schema + zod types for the ecosystem-web format
packages/cascade    Pure TypeScript: graph model, focus queries, cascade simulation (no DOM/Pixi)
data/webs           One validated JSON file per ecosystem, in per-biome subfolders
                  (data/webs/<biome>/<id>.json), plus generated index.json
data/species        Generated species index: which webs each species or group appears in
scripts/pipeline    Python 3.12: convert/validate published webs into our schema
```

The model/view split is strict: the graph lives in plain TypeScript data structures in `packages/cascade`; PixiJS renders state but never owns it. All data is static JSON, loaded on demand per ecosystem — there is no backend. The build is fully static, and a workflow deploys it to GitHub Pages when Pages is enabled for the repository.

### Research trail

Every candidate that was researched is on record, including the ones that could not be built:

```
ECOSYSTEMS.md         Research method, inclusion rules and the ledger: one row per candidate, with its status
REGION-CANDIDATES.md  Backlog of regions to look at next
researched/           Research notes waiting to be verified, and sweeps that found nothing buildable
verified/             Checked candidates waiting to be built (absent when the queue is empty)
implemented/          Notes behind the webs that shipped
blocked/              Regions with no web yet because a source could not be obtained
audits/               Register and reports of independent audits
```

## Tech stack

React 18 · TypeScript · Vite · PixiJS v8 (WebGL, Canvas2D fallback) · Tailwind CSS · react-router (hash routing) · zod · Vitest · Python 3.12 (data pipeline only) · GitHub Pages

## Roadmap

- More curated ecosystems (contributions welcome)
- Methodology and data-format improvements driven by contributor feedback
- Longer term, an optional API (`apps/api`) — deliberately out of scope for the static MVP

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) — including the step-by-step workflow for contributing a new ecosystem web. The web JSON format is specified in [docs/data-format.md](docs/data-format.md).

## License

MIT (code; see [LICENSE](LICENSE)). Food-web data remains attributed to the original studies — each web's info panel and the app's About → Sources page list exactly what to cite; some redistributed datasets carry their own licenses (noted per web).
