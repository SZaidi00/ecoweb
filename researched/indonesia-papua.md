# Indonesia — Bird's Head & Papua — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `indonesia-papua` (P2)
**Verdict:** one **Tier 2** candidate, `raja-ampat-reef-ecopath`, with an open EcoBase model read in full. There are
no freshwater or terrestrial leads.

**Scope:** Raja Ampat, Cenderawasih Bay, Lorentz NP and Lake Sentani. Search box: lat −9.5 to 0.5, lon 129.5 to 141.1.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords papua, raja ampat, cenderawasih, lorentz, sentani, bird's head, arafura, merauke, mimika) → 0.
- **Mangal** (box): 1673 is a Mack & Wright 1996 bird–fruit network at Crater Mountain (PNG). It is mutualism only and in
  the PNG row anyway (`png-solomons`, already swept).
- **EcoBase** (box):
  - **400** Raja Ampat 1990 and **401** Raja Ampat 2005, both 98 groups, dissemination true;
  - 33/428/436 are off-row.
- **Web search** (verbatim):
  `"Lake Sentani" OR "Cenderawasih Bay" OR "Lorentz" OR "Bird's Head" OR "Ajkwa" OR "Mimika" estuary food web OR Ecopath OR "stable isotope" trophic Papua Indonesia`
  → results:
  - Aji et al. 2025 (*MEPS*; Naturalis repository): Raja Ampat marine-lake stable-isotope food webs. Isotope-only, with no link data.
  - Simanjuntak et al. (*J. Iktiologi Indonesia*): Bintuni Bay fish diversity with a "hypothetical" trophic web. Links are inferred.
  - Nothing for Sentani, Cenderawasih, Lorentz or Ajkwa/Mimika.

## Candidates

### raja-ampat-reef-ecopath — Tier 2 (score 11)
- **Source:** Pitcher T.J., Ainsworth C.H., Bailey M. (eds) 2007. Ecological and economic analyses of marine
  ecosystems in the Bird's Head Seascape, Papua, Indonesia: I. *Fisheries Centre Research Reports* 15(5), UBC.
  EcoBase **401** (2005 state) and **400** (1990 state). Dissemination is allowed. The companion paper is Ainsworth,
  Varkey & Pitcher 2008, *Ecol Model* 214:361–374 (blast-fishing EwE), DOI 10.1016/j.ecolmodel.2008.02.039.
- **Files:** the EcoBase XML was fetched this session (401 sha256 bd504df4…, 400 sha256 a73ae272…; scratchpad, not committed).
- **Matrix:** **98 groups (91 consumers), 2444 non-zero diet links**. Every consumer's diet plus `diet_imp` sums to
  1 ± 0.02. The partial sums (billfish, whale shark, manta, adult sharks) are explicit import fractions.
- **Nodes:**
  - megafauna: mysticetes, odontocetes, dugong, turtles, crocodiles, birds, whale shark, manta;
  - adult/juvenile stanzas: groupers, snappers, Napoleon wrasse, coral trout, sharks, rays;
  - reef functional fish: eroding/scraping grazers, browsers, butterflyfish, cleaner wrasse;
  - invertebrates: crown-of-thorns, giant triton, corals (hermatypic, azooxanthellate, soft), sea cucumbers, lobsters, crabs, squid, octopus;
  - plankton;
  - basal: phytoplankton, macroalgae, seagrass, mangroves, detritus, discards.
- **Aggregation:** 98 → ~22 nodes is a substantial job: merging stanzas and pooling functional fish guilds. Some
  pools are lossy (different predator sets), so they would need flow-weighted aggregation and an explicit pooling note.
  This is why cost is scored 1.
- **Story:** the world's richest reef fish fauna (Coral Triangle core). The 1990→2005 pair shows the effects of blast
  and cyanide fishing, shark finning and the live-reef fish trade. The crown-of-thorns/giant triton link is in the web.
- **Scores:** data 3 · story 3 · geography 1 (marine reef, heavily represented) · cost 1 · recognition 3 = **11**.

## Leads screened and rejected (not ledgered)
- Raja Ampat marine lakes (Aji et al. 2025): stable isotopes only, with no feeding links.
- Bintuni Bay "hypothetical trophic web": the links are inferred from food categories, so it is rejected per the
  model-inferred precedent.
- Lake Sentani (endemic rainbowfish; invasive species), Lorentz NP and Cenderawasih Bay (whale sharks at bagans): no
  food-web data found.
