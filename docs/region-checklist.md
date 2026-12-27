# Region checklist

Work through this for every region before it is merged. It covers the steps that `npm run validate:data` cannot check.

## Before building

- [ ] Start from the latest `main`, on a new branch for this region only.
- [ ] Every candidate being built has status `verified` in `ECOSYSTEMS.md`.

## For each web

- [ ] **One diet per consumer.** If the source gives two alternative diets (two models, seasons or scenarios), use one and say in `licenseNote` which and why. Never add them together.
- [ ] **Pooling is right.** Prey pools add the shares of their members; predator pools average their members' diets. No source prey is counted in two pools.
- [ ] **Alternate names describe the whole node**, not one member of a mixed group.
- [ ] **Species pages are right.** After `npm run build:species-index`, open each page your web joined under a different name and confirm both nodes are the same thing.
- [ ] **Names are correct.** Check common names against the family (a cybocephalid beetle is not a ladybird).
- [ ] **Every DOI opens the paper it is cited for**, with matching authors, title and year.
- [ ] **The provenance badge matches how the links were obtained.** Webs from the same paper and method get the same badge.
- [ ] **Numbers in the tagline, notes and ledger were counted from the finished file**, not typed from memory.
- [ ] **The curator label is true.** Write "human-reviewed" only if a person has reviewed this web.

## Before merging

- [ ] **Source comparison, in a fresh session.** Rebuild every link and weight from the source table without reading the builder's working, then compare with the web file. Record the result in [`audits/AUDIT-REGISTER.md`](../audits/AUDIT-REGISTER.md), including anything that could not be checked.
- [ ] `npm run validate:data`, `npm run test:pipeline`, `npm test`, `npm run lint` and `npm run build` all pass.
- [ ] No new entry in `KNOWN_EXCEPTIONS` without the owner's agreement.
- [ ] The web was opened in the app: focus view, cascade mode and info panel all work.
- [ ] Open a pull request and merge it only when CI is green. Start the next region after the merge, so the generated species files do not conflict.
