# Seamounts, ridges & trenches — Stage 1 sweep: no new buildable candidate

**Researched:** 2026-12-21 · **Part D row:** `seamounts-trenches` (P3)
**Verdict:** **not buildable** from new sources.
- One appendix row: `clarion-clipperton-nodule-web`.
- Two seamount-related Tier 2 candidates were already ledgered by other rows: `tasmanian-seamounts-ewe` (EcoBase 407, 25 groups) and `azores-open-ocean-ewe` (EcoBase 738, 45 groups).

**Scope:** Condor seamount, Mid-Atlantic Ridge beyond the Azores, hadal trenches. The earlier deep-sea sweep already covers Menez Gwen (rejected), and the Azores vents, Axial and hadal trench megafauna (appendix, inaccessible).

## Sweep log
- **`geo.py` by keyword** (`seamount,ridge,trench,vent,seep,abyssal,hydrothermal,deep sea,Azores` among others; full list in `high-seas-pelagic`):
  - **Mangal, Web of Life, GATEWAy:** nothing on-row (only lakes matching "bridge").
- **EcoBase index regex** (seamount, ridge, trench, abyss, bathyal, deep, Condor, Azores): 407 and 738/7 (all ledgered), 522 (deep western Mediterranean, off-row). No ridge or trench model.
- **Web searches** (verbatim):
  - `seamount OR "Mid-Atlantic Ridge" OR "hadal trench" OR "Condor seamount" Ecopath OR "food web" OR "trophic model" diet matrix`
  - `seamount Ecopath model functional groups diet composition Great Meteor OR Condor OR "Southeast Atlantic" OR "Northeast Atlantic" seamount trophic model`
  - `hadal trench OR abyssal plain OR "Clarion-Clipperton" food web model linear inverse compartments feeding links supplementary`
  - → no model for Condor, Great Meteor, the Mid-Atlantic Ridge or a hadal trench. The Azores EEZ model (*Front. Mar. Sci.* 3:245) is the nearest hit.

## Appendix
- **clarion-clipperton-nodule-web (size; model-inferred flows):**
  - **Source:** *Frontiers in Marine Science* 2023, DOI 10.3389/fmars.2023.1151442 (author to confirm; open access, partly read).
  - **Read:** carbon-flow webs for two eastern Clarion-Clipperton Zone sites, 71 and 75 compartments, 303 and 336 links. Links were set in advance from feeding types in the literature and the flows were solved by a linear inverse model, so they are not observed diets.
  - **Story:** what nodule mining removes from the abyssal food web. Strong, but the web would need aggregating to a third of its size from inferred links.

## Not found
- **Condor seamount, Great Meteor, Mid-Atlantic Ridge:** no web.
- **Hadal trenches:** nothing beyond the existing `hadal-trench-megafauna` record.
