# Italy (with San Marino, Vatican) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `italy` (P2)
**Verdict:** two **Tier 2** candidates, both open EcoBase models read in full:
- `portofino-mpa-ecopath`;
- `miramare-mpa-ecopath`.

Five appendix leads, three of them local-retry. One rejected. Nothing buildable for freshwater or forest.

**Scope:** Venice Lagoon, Lake Maggiore, the Po delta, Apennine beech forests, the Adriatic and Tyrrhenian seas,
Sicily and Sardinia. Search box: lat 36.5 to 47.1, lon 6.6 to 18.6. Corsica (Bonifacio, Calvi, E Corsica) and Swiss
Grand Caricaie are other rows.

## Sweep log
- **Web of Life** → 0.
- **Mangal:** hits were keyword false positives only ("lagoon" → Mexico).
- **GATEWAy:** only Grand Caricaie (Switzerland; already ledgered under `alpine-europe`).
- **EcoBase** (box):
  - **731** Portofino (33 groups, dissemination true);
  - **452** Miramare (19, true);
  - **232** Orbetello (12, true);
  - 72 Lagoon of Venice (16, withheld);
  - 120 Palude della Rosa (12, withheld);
  - 455 Arancio Bay (15, withheld);
  - 419/421 Coll N-C Adriatic 1975/1990 (40, withheld);
  - Corsican and Ionian (Greek) models belong to France and Greece rows.
- **Web search 1** (verbatim):
  `Ecopath Italy "Venice lagoon" OR "Sacca di Goro" OR "Strait of Sicily" OR "Lake Maggiore" OR "Lake Garda" OR "Lake Trasimeno" OR "Lesina" OR "Tyrrhenian" food web model diet matrix supplementary open access`
  → results:
  - **Strait of Sicily** EwE (Agnetta et al. 2019, PLOS ONE);
  - **NW Ionian (Salento/Calabria)** Ecopaths (Ricci et al. 2019, *Ecol. Evol.*);
  - the N Ionian Data in Brief (Ricci et al. 2021; 57 groups) and Gulf of Taranto EwE (Ricci et al. 2023; 51 groups), both on ricerca.uniba.it;
  - whole-Mediterranean models (HAL);
  - Portofino (HAL copy).
- **Web search 2** (verbatim):
  `"food web" Italy lake OR river OR forest "Lake Maggiore" OR "Lago di Garda" OR "Lake Bracciano" OR "Lake Vico" OR Apennine OR "Po River" trophic network diet matrix stable isotope published nodes links`
  → results:
  - a Po River literature-compiled food web (compared with the Danube);
  - Lake Trasimeno isotopes (*Biology* 2023);
  - Rome-river flood-disturbance isotope webs (Sporta Caputi 2020);
  - Pontine coastal lakes isotopes;
  - Bissattini et al. 2021 pond trophic structure (stomach contents + isotopes; iris.uniroma1.it);
  - a Sardinian lake isotope thesis.
- **Access:**
  - PMC now serves a reCAPTCHA page to scripted requests. It was not bypassed. The Europe PMC REST search was used for metadata.
  - PLOS supplements download from journals.plos.org.
  - iris.uniroma1.it is blocked by the host allowlist. Wiley supplements are blocked.

## Candidates

### portofino-mpa-ecopath — Tier 2 (score 11)
- **Source:** Prato G., Barrier C., Francour P., Cappanera V., Markantonatou V., Guidetti P., Mangialajo L.,
  Cattaneo-Vietti R., Gascuel D. 2016. Assessing interacting impacts of artisanal and recreational fisheries in a small
  Marine Protected Area (Portofino, NW Mediterranean Sea). *Ecosphere* 7(12):e01601. DOI 10.1002/ecs2.1601.
  **CC BY 3.0**. EcoBase **731** (XML sha256 98b61455…).
- **Read:** **33 groups and 208 non-zero diet links**. All diets plus imports sum to 1.
- **Nodes:** dusky grouper (3 size stanzas), amberjack & dentex, dolphins, small tunas, scorpionfishes, wrasses,
  *Diplodus*, salema (adult/juvenile), mullets, red mullets, gobies, sand smelts, horse mackerels, *Pagellus*,
  cephalopods, decapods, sea urchins, echinoderms, gorgonians, suspensivores, macrofauna, worms, meiofauna,
  zooplankton (2), **Posidonia**, seaweeds, phytoplankton, detritus.
- **Story:** a tiny Ligurian MPA. Protected dusky groupers recover while artisanal and recreational fishers compete
  for the same predators. It has a Posidonia meadow base and a sea urchin/sea bream barren dynamic.
- **Scores:** data 3 · story 3 · geography 1 (marine) · cost 2 (33 → ~22; merge grouper stanzas) · recognition 2 = **11**.

### miramare-mpa-ecopath — Tier 2 (score 9)
- **Source:** Libralato S., Tempesta M., Solidoro C., Spoto M. 2006. An ecosystem model applied to Miramare Natural
  Marine Reserve: limits, advantages and perspectives. *Biologia Marina Mediterranea* 13(1):386–395.
  EcoBase **452** (XML sha256 bcfbaa63…).
- **Read:** **19 groups but only 37 non-zero links**, a sparse matrix. Diets sum to 1.
- **Nodes:** *Sciaena umbra*, *Diplodus*, gilthead and sea bass, *Sarpa salpa*, *Chromis*, *Atherina*, anchovy,
  mullets, decapods, echinoderms, bivalves, polychaetes, amphipods, meso/microzooplankton, macroalgae, phytoplankton, detritus.
- **Story:** the oldest Italian MPA (Trieste, Gulf of Trieste).
- **Scores:** data 3 · story 1 · geography 1 · cost 3 · recognition 1 = **9**. Its sparse links make it a weaker web
  than Portofino. It is an alternate in practice.

## Appendix
- **strait-of-sicily-ewe:** Agnetta D. et al. 2019. Benthic-pelagic coupling mediates interactions in Mediterranean
  mixed fisheries: an ecosystem modeling approach. *PLOS ONE* 14(1):e0210659. DOI 10.1371/journal.pone.0210659. CC BY.
  - **72 groups**.
  - S3 Table ("Matrix of diet used as input", s004.docx; sha256 9cd5e5e7…) was downloaded. The matrix is an
    **embedded EMF image**, not a text table. Transcribing a 72×72 image plus heavy aggregation makes it cost 1.
  - Score: data 2 · story 2 · geography 1 · cost 1 · recognition 1 = **7**.
- **nw-ionian-ecopaths** (local-retry): Ricci P. et al. 2019. Ecosystem functioning of two marine food webs in the
  North-Western Ionian Sea. *Ecol. Evol.* 9(18):10198–10212. DOI 10.1002/ece3.5527. CC BY. Salento and Calabria models;
  the group count was not seen. The supplement is on Wiley, which is blocked.
  - Related: Ricci et al. 2021 Data in Brief (N Ionian, 57 groups) and Ricci et al. 2023 (Gulf of Taranto, 51 groups,
    odontocetes) on ricerca.uniba.it.
  - Provisional score: data 1 · story 2 · geography 1 · cost 1 · recognition 1 = **6**.
- **venice-lagoon-ecopath** (local-retry): Carrer S., Opitz S. 1999. Trophic network model of a shallow water area in
  the northern part of the Lagoon of Venice. *Ecol. Model.* 124:193–219 (pages to confirm). EcoBase 72, 16 groups,
  withheld. Elsevier.
  - Provisional score: data 1 · story 3 · geography 1 · cost 3 · recognition 2 = **10** if the matrix is obtained.
    This is the best Italian estuary story.
- **north-adriatic-ecopath:** Coll M., Santojanni A., Palomera I., Tudela S., Arneri E. 2007, *J. Mar. Syst.*
  (1990 model), and Coll et al. 2009 (1975 model). EcoBase 419/421, 40 groups, withheld. Elsevier.
- **lazio-pond-trophic-web** (local-retry): Bissattini A.M. et al. 2021. Trophic structure of a pond community
  (stomach contents plus stable isotopes). PDF on iris.uniroma1.it, which is blocked. Node and link counts unknown.
  It is the only Italian freshwater lead with direct diet data.

## Rejected
- **orbetello-lagoon-ecopath** (ledgered): Brando et al. 2004, *Ecol. Model.* 172:213–232. EcoBase 232, **12 groups**.
- Not ledgered:
  - Po River literature-compiled web: built "from literature and monitoring data", meaning link compilation onto
    species lists, per the model-inferred precedent.
  - Trasimeno, Pontine lakes and Sardinian isotope studies: isotope-only.
  - Rome rivers: isotope plus census metrics, with no pairwise matrix.
  - Palude della Rosa (12, withheld) and Arancio Bay (15, withheld).
