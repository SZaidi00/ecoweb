# Operational notes moved out of visitor-facing text

These implementation and access-log fragments were moved from web notes and descriptions during the low-severity cleanup. They are operational history, not additional evidence for the food-web links.

## australian-brown-web

Trophic levels are curator-assigned functional tiers (detritus 1.0; herbivores, granivores and termites 2.0; termite predators 2.4-2.6; goanna, legless lizard and curl snake 3.4; dingo 4.2).

## aiguillon-cove

Stage-3 curation note: the Stage-1/2 region files recommended picking either Brouage or Aiguillon rather than both; Brouage had already shipped, and Aiguillon was curated when the user requested the remaining verified France candidate - flag for human review whether both mudflats should remain in the atlas.

## bahia-malaga

Per the Stage-2 spec, main-text Tables 1-3 are authoritative: the ESM's Appendix Table 2 prints a 17-row variant with mangrove litterfall folded into Detritus, which is not used here.

## bandon-bay

(3) Matrix transcription and checks: Table 5 (p. 120, printed rotated 90°) was transcribed programmatically from exact PDF character coordinates and visually cross-checked against a page render.

## caete-mangrove-estuary

Access route & Stage-3 gates: at Stage 3 on 2026-12-27 the official EcoBase host (ecobase.ecopath.org, soap-client.php?no_model=189) timed out (curl HTTP 000), so the official EcoBase model record was obtained from the house-verified pinned public GitHub mirror idocarmel1/GlobalPPREstimation at commit 7b2989fa2afce05130a198f67901d94c48cf7eec: model JSON 35,340 bytes, sha256 4d7889231f10bbe2fc0ffea73f18bc5cb1370d18c2f7ebe260f7e4708b32a464; diet proportions verified identical to common_reference_data/ecobase/source_data/model_diet_datas.json['189'] (sha256 0291588b98c858fcab00a3e2e8acfb3f015ce0685514e40fc6238831fc849b3b) and balanced TLs from model_datas.json['189'] (sha256 4842104a0e82b19cbda7f6e0999d82a3859037eada51eef30c8a7dd2cce67f7d).

## caete-mangrove-estuary

Reconciliation of the 74-link count (Stage-2 open gate): EcoBase #189 has 74 positive diet cells = 3 cannibalism self-loops (Zooplankton 0.10, Small benthos 0.10, Predatory crabs 0.01) + 71 off-diagonal links.

## caete-mangrove-estuary/zooplankton

Source diet: 70% phytoplankton/microphytobenthos, 20% detritus, and 10% zooplankton cannibalism (self-loop omitted per house convention, so emitted prey weights sum to 0.90 without renormalization).

## caete-mangrove-estuary/small-benthos

Source diet: 60% detritus, 25% phytoplankton/microphytobenthos, 5% zooplankton, and 10% small-benthos cannibalism (self-loop omitted per house convention; emitted prey weights sum to 0.90 without renormalization).

## caete-mangrove-estuary/predatory-snails

Source diet in the model is 50% small benthos and 50% wood borers (emitted weights sum to 1.00).

## caete-mangrove-estuary/predatory-crabs

Source diet: 49% fiddler crabs, 30% small benthos, 10% detritus, 3% shrimps, 1% predatory snails, 1% small pelagic fish <7 cm, 5% benthic feeder fish <10 cm, and 1% cannibalism (self-loop omitted per house convention; emitted weights sum to 0.99 without renormalization).

## coorong-south-lagoon

Scope and model identity: ships the South Lagoon Ecopath model from Goyder TR 22/11 (one of the two models in verified candidate coorong-ewe; Stage-3 verified note explicitly left choice between South Lagoon and North Coorong to curation, and South Lagoon carries the Ruppia/hypersaline restoration story).

## coorong-south-lagoon

Extracted by exact ruled cell-boundary x-intervals and row y-anchors with pdfplumber character positions (not whitespace-splitting, which merges touching decimals such as 0.0207820.0179820.028042 and truncates scientific notation such as 1.19E-05) and cross-checked visually against 130-dpi renders of both pages and Appendix C column header labels.

## ebrie-lagoon-ecopath

Source & rights: the paper is behind a paywall, but the authors’ accepted manuscript is open in Ifremer’s Archimer archive (https://archimer.ifremer.fr/doc/00000/2009/1631.pdf, PDF of 574,196 bytes).

## gironde-estuary

Edge weights are the diet fractions printed in Table 3 of the open published PDF, transcribed cell-by-cell from the PDF text layer by x-coordinate and verified against the printed column totals (every consumer column sums to 1.00; the Macrobenthos, Shrimps and Sturgeon columns print cell values that sum to 1.01-1.02 through the source's own rounding).

## golfo-dulce

Edge weights are the printed diet fractions of Table 3, transcribed from 300-dpi page images with a coordinate-calibrated column grid (the scan's OCR layer alone is too noisy), and verified three ways: (1) all 19 printed consumer columns sum to exactly 1.000 before self-links and Import are omitted; (2) total consumption computed from the matrix reproduces the Table 2 ecotrophic-efficiency balances of phytoplankton (272.7 vs 272.6 g/m2/yr), zooplankton (47.2 vs 47.2) and bacteria (62.1 vs 60.9); (3) the printed catch column sums to 0.219 t/km2/yr = the 164 t/yr over 750 km2 reported in the text.

## gulf-of-nicoya

The printed DOI 10.15517/rbt.v46i6.29645 does not resolve (HTTP 404; never deposited in Crossref), so citations use the live UCR journal archive URLs.

## gulf-of-nicoya

Biome-saturation note: estuary already exceeds the soft cap of 3 webs; this build follows the explicit Stage-2 recommendation in verified/costa-rica.md to ship Gulf of Nicoya first as Costa Rica's highest-scoring Tier 1 candidate while holding back Golfo Dulce.

## mae-klong-estuary

Open 400-page proceedings PDF (noaa_40650_DS1.pdf) via NOAA Institutional Repository (https://repository.library.noaa.gov/view/noaa/40650), SHA256 dd4c297412c894e4da408b16a05f9b6d0972abaf321f02baa5053132dc075984; plain curl receives an Akamai 403, while a browser session loads the PDF (HTTP 200).

## nokoue-lagoon-ecopath

Source & rights: the paper is behind a paywall, but the authors’ accepted manuscript is open in Ifremer’s Archimer archive (https://archimer.ifremer.fr/doc/00000/2009/1631.pdf, PDF of 574,196 bytes).

## otago-harbour-intertidal

Files used: Otago_Data_Nodes.csv (MD5 98208c90338b3f6261f5fc4a494f6c11) and Otago_Data_Links.csv (MD5 0a0953d5d643e68d3086d82165468cf1) — byte-identical (matching MD5) to the independent GloBI GitHub mirror globalbioticinteractions/mouritsen2011 (main branch).

## otago-harbour-intertidal

NON-LETHAL PARASITISM / CASTRATION / SYMBIONT LINK DISCLOSURE (flag for human review): of the 10 source link types, 9 are retained — including Macroparasitism, Parasitic Castration (14 source rows), Trophically Transmitted Parasitism, Trophic Transmission, Concomitant Predation on Symbionts and parasite intraguild links — alongside Predation links.

## otago-harbour-intertidal

Trophic-level and layout basis: two-stage trophic-position estimate on qualitative links — stage 1 iterates prey-averaged TL over predation-only resource links among the 20 free-living pools (Predation and Predation on free-living non-feeding stages links between free-living pools; basal pools phytoplankton, epipellic-flora, macroalgae-seagrass and bacteria fixed at 1.0; converged in 29 iterations to max diff 6.20e-13); stage 2 assigns each of the 5 parasite/symbiont pools 1 + mean TL of its linked resource/host pools (solved jointly for inter-parasite links in 4 iterations, final diff 0.00e+00).

## port-phillip-bay

Stage 2 verified live registry card facts: model "Port Phillip Bay", author Fulton E.A., 34 Ecopath groups, 8 fleets, modelled period 1994–1995, 1,930 km2, bay/fjord, reference to Pitcher & Cochrane pp. 83–93.

## port-phillip-bay

At Stage 3 on 2026-12-26 both official EcoBase hosts (sirs.agrocampus-ouest.fr and ecobase.ecopath.org, both resolving to 194.167.76.139) timed out on TCP connect to ports 443 and 80 across repeated curl (IPv4 and default) and HTTP-fetch attempts, and the Internet Archive had zero captures of soap-client.php?no_model=431.

## port-phillip-bay

The open publisher book PDF (FCRR 10(2), fetched HTTP 200 from seaaroundus.org) was read in full: it prints Table 1 basic parameters, Table 2 fishery settings and Figure 1 schematic whose caption explicitly states "Actual flows, such as that due to consumption, are omitted here for clarity", and no diet matrix.

## port-phillip-bay

The complete machine-readable EcoBase 431 model was therefore obtained from the pinned public GitHub mirror idocarmel1/GlobalPPREstimation at commit 7b2989fa2afce05130a198f67901d94c48cf7eec — the same mirror family and commit used in prior Stage-3 house builds when official EcoBase timed out.

## port-phillip-bay

Model JSON sha256 = 822b3f05d7fdb3d11f8d8f19667968eda44b7248f1e283a609d9d8a5a85d98d5 (96,675 B).

## port-phillip-bay

Mirror provenance and cross-checks performed at Stage 3: (1) model_metadatas.json["431"] matches every Stage-2 live registry fact verbatim: model_number 431, model_name "Port Phillip Bay", country Australia, area 1930, ecosystem_type bay/fjord, currency_units WetWeight, num_group 34, model_year 1994, author Fulton E.A., reference "Fulton E.A.,Smith T.(2002).

## port-phillip-bay

Matrix accounting and Stage-2 "299 links" resolution: 34 groups = 29 consumers (pp=0; groups 2–12 and 16–33) + 4 producers (pp=1; groups 1 Phytoplankton, 13 Microphytobenthos, 14 Seagrass, 15 Macroalgae) + 1 detritus (pp=2; group 34 Detritus).

## port-phillip-bay

Exactly 299 positive-proportion cells exist across the matrix: 15 diagonal self-loops + 284 off-diagonal positive links (closing Stage-2 unverified "299 links": 299 positive diet cells including cannibalism self-loops).

## port-phillip-bay

FCRR chapter text mentions seven fishing fleets while Stage-2 live EcoBase card listed 8 — fleets are external to the 34 ecological groups and not included as nodes here, discrepancy noted only for completeness.

## san-simon-bay

Stage-3 reconciliation with the machine-readable Mangal mirror (dataset 155 / network 1567, 26 nodes / 70 links, which stores consumer in node_from and resource in node_to): Table 3 contains 46 most-plausible (●) links and 33 less-plausible (○) links; Mangal carries 43 of the 46 ● links (omitting Gammarus -> Sepia >120 mm, large POM >200 µm -> Sepia <67 mm, and Palaemon -> Sepia 67–120 mm), 26 of the 33 ○ links, and one additional potential-only link (Palaemon -> Gobius niger, a grey cell in Table 3).

## sirinhaem-estuary

Matrix source: EcoBase #743 verbatim proportion floats (dissemination_allow=true), cross-checked against printed Table 5 of the open Archimer AAM (PDF p. 30 / footer p. 29, sha256 8ff578924afcdf312daa0255814d794d66a1a25a8fae658a8f6d2cba0b8fad7a) — see cross-check counts in Stage-3 build notes: 21 consumer columns [2, 5..24], 149 positive printed cells all present in EcoBase and matching within max 0.0007112 (≈0.00071); 5 additional EcoBase cells ≤0.0005 are print-rounding traces.

## sirinhaem-estuary

Per-model mirror file models/743_743_Sirinhaém_River_(2013).json sha256 493d85988fe94eb7f57d0593ceca4a01db2bb8dad934c3e236e2fd8188d1fcb7 verified; balanced outputs model_datas.json sha256 4842104a0e82b19cbda7f6e0999d82a3859037eada51eef30c8a7dd2cce67f7d.

## sirinhaem-estuary

Official EcoBase host timed out on 2026-12-27 (verified Stage-2 documented outage); mirror is byte-identical official SOAP-derived export.

## sirinhaem-estuary

macrobenthos guilds Uca spp., Callinectes spp., Farfantepenaeus spp., Mugil spp., and fish guilds — page render resolved row 19 = Aspistor luniscutis + A. quadriscutis, row 20 Drum = Bairdiella ronchus + Menticirrhus americanus, row 21 Grunt = Conodon nobilis + Pomadasys crocro (clarifying Stage-2 row-wrap caution).

## sirinhaem-estuary

Stage-3 independent coordinate re-parse of AAM Table 5 (black text non_stroking_color == (0.0,) filtering watermarks, 21 predator header columns [2, 5..24] and 25 prey row tops): 149 printed positive cells parsed; all 149 match EcoBase 743 within max abs diff 0.0007112 (~0.00071 as rounded in Stage 2; 0 cells in print missing from EcoBase), and the 5 EcoBase-only trace cells all have proportion ≤ 0.000500 (round to blank/0 at 2 decimals).

## sirinhaem-estuary

Sum of rounded printed cells per column ranges 0.957–1.001 (excluding omitted print-zero trace cells and the Import row; adding Import + traces gives verified Stage-2 column totals = 1 for all 21 consumers; EcoBase unrounded proportions are used here verbatim without renormalization).

## sirinhaem-estuary

Production simulateRemoval cascade sanity: removing Detritus collapses 4 consumers across waves 1–2 (7 severe stresses); removing Phytoplankton collapses 2 consumers across waves 1–2; removing Fiddler crabs collapses 1 predator in wave 1 and releases 8 prey; removing Snook releases 19 prey nodes in wave 1 (Jacks removal releases 17), consistent with their top-predator release role rather than bottom-up bottleneck role.

## sirinhaem-estuary/phytoplankton

Emitted in-web diet weights: none (sum 0.000).

## sirinhaem-estuary/zooplankton

Emitted in-web diet weights: Phytoplankton 80.0%, Detritus 10.0% (sum 0.900).

## sirinhaem-estuary/epiphyton

Emitted in-web diet weights: none (sum 0.000).

## sirinhaem-estuary/microphytobenthos

Emitted in-web diet weights: none (sum 0.000).

## sirinhaem-estuary/fiddler-crabs

Emitted in-web diet weights: Detritus 84.4%, Epiphyton 15.0%, Zooplankton 0.3%, Microphytobenthos 0.3% (sum 1.000).

## sirinhaem-estuary/polychaetes

Emitted in-web diet weights: Detritus 39.1%, Microphytobenthos 32.6%, Zooplankton 15.2%, Phytoplankton 10.9%, Anomalocardia brasilliana 1.1%, Neritina virginia 1.1% (sum 1.000).

## sirinhaem-estuary/anomalocardia-brasilliana

Emitted in-web diet weights: Phytoplankton 60.0%, Detritus 20.0%, Microphytobenthos 20.0% (sum 1.000).

## sirinhaem-estuary/neritina-virginia

Emitted in-web diet weights: Microphytobenthos 59.4%, Detritus 37.0%, Epiphyton 3.7% (sum 1.000).

## sirinhaem-estuary/blue-crabs

Emitted in-web diet weights: Microphytobenthos 26.7%, Anomalocardia brasilliana 20.0%, Detritus 20.0%, Polychaetes 15.0%, Neritina virginia 10.5%, Epiphyton 3.7%, Flatfish 2.0%, Zooplankton 1.6%, Shrimp 0.5% (sum 1.000).

## sirinhaem-estuary/shrimp

Emitted in-web diet weights: Detritus 41.0%, Zooplankton 20.1%, Microphytobenthos 15.0%, Phytoplankton 14.4%, Neritina virginia 4.5%, Anomalocardia brasilliana 2.7%, Fiddler crabs 1.8%, Polychaetes 0.5% (sum 1.000).

## sirinhaem-estuary/sardines

Emitted in-web diet weights: Phytoplankton 50.0%, Zooplankton 50.0% (sum 1.000).

## sirinhaem-estuary/mullet

Emitted in-web diet weights: Epiphyton 46.2%, Microphytobenthos 23.1%, Phytoplankton 15.4%, Detritus 13.8%, Zooplankton 1.5% (sum 1.000).

## sirinhaem-estuary/flatfish

Emitted in-web diet weights: Shrimp 41.7%, Polychaetes 26.0%, Microphytobenthos 15.2%, Neritina virginia 6.0%, Detritus 4.8%, Fiddler crabs 4.0%, Blue crabs 1.7%, Zooplankton 0.6% (sum 1.000).

## sirinhaem-estuary/puffer

Emitted in-web diet weights: Detritus 32.6%, Neritina virginia 22.8%, Blue crabs 19.2%, Anomalocardia brasilliana 18.1%, Fiddler crabs 5.0%, Zooplankton 2.3% (sum 1.000).

## sirinhaem-estuary/eucinostomus-mojarras

Emitted in-web diet weights: Polychaetes 46.0%, Zooplankton 22.7%, Detritus 12.2%, Blue crabs 8.4%, Epiphyton 4.2%, Microphytobenthos 4.2%, Neritina virginia 2.2%, Fiddler crabs 0.0% (sum 1.000).

## sirinhaem-estuary/diapterus-mojarras

Emitted in-web diet weights: Zooplankton 41.3%, Detritus 20.9%, Polychaetes 20.0%, Epiphyton 5.9%, Microphytobenthos 5.9%, Shrimp 5.9%, Neritina virginia 0.1% (sum 1.000).

## sirinhaem-estuary/snapper

Emitted in-web diet weights: Fiddler crabs 42.3%, Shrimp 36.0%, Blue crabs 17.6%, Detritus 1.7%, Diapterus mojarras 0.9%, Sardines 0.7%, Drum 0.5%, Neritina virginia 0.2%, Other catfish (Aspistor spp.) 0.0%, Sciades herzbergii 0.0% (sum 1.000).

## sirinhaem-estuary/pemecou-catfish

Emitted in-web diet weights: Fiddler crabs 81.7%, Detritus 17.7%, Blue crabs 0.3%, Neritina virginia 0.2%, Sardines 0.1%, Shrimp 0.1% (sum 1.000).

## sirinhaem-estuary/other-catfish

Emitted in-web diet weights: Fiddler crabs 65.1%, Detritus 18.4%, Shrimp 5.0%, Sphoeroides testudineus 4.9%, Blue crabs 4.2%, Neritina virginia 2.3%, Anomalocardia brasilliana 0.0% (sum 1.000).

## sirinhaem-estuary/drum

Emitted in-web diet weights: Fiddler crabs 40.4%, Shrimp 40.0%, Zooplankton 6.3%, Flatfish 5.6%, Blue crabs 5.1%, Detritus 1.8%, Polychaetes 0.7%, Neritina virginia 0.1% (sum 1.000).

## sirinhaem-estuary/grunt

Emitted in-web diet weights: Shrimp 88.4%, Detritus 4.0%, Sardines 3.0%, Anomalocardia brasilliana 1.0%, Fiddler crabs 1.0%, Neritina virginia 1.0%, Flatfish 0.9%, Eucinostomus mojarras 0.3%, Sphoeroides testudineus 0.3%, Drum 0.1% (sum 1.000).

## sirinhaem-estuary/micropogonias-furnieri

Emitted in-web diet weights: Detritus 81.3%, Shrimp 7.8%, Anomalocardia brasilliana 5.2%, Neritina virginia 5.0%, Zooplankton 0.7% (sum 1.000).

## sirinhaem-estuary/snook

Emitted in-web diet weights: Fiddler crabs 25.0%, Blue crabs 15.7%, Shrimp 10.0%, Detritus 8.9%, Zooplankton 5.7%, Flatfish 5.5%, Diapterus mojarras 4.9%, Other catfish (Aspistor spp.) 4.5%, Sciades herzbergii 4.3%, Sardines 3.1%, Neritina virginia 2.8%, Mullet 2.5%, Sphoeroides testudineus 1.7%, Anomalocardia brasilliana 1.5%, Drum 0.6%, Micropogonias furnieri 0.5%, Grunt 0.4%, Eucinostomus mojarras 0.2%, Jacks 0.1% (sum 0.979).

## sirinhaem-estuary/jack

Emitted in-web diet weights: Shrimp 39.2%, Fiddler crabs 16.4%, Zooplankton 8.6%, Flatfish 7.2%, Sphoeroides testudineus 6.5%, Detritus 4.5%, Blue crabs 3.3%, Grunt 2.2%, Anomalocardia brasilliana 2.0%, Diapterus mojarras 2.0%, Drum 1.5%, Micropogonias furnieri 1.0%, Neritina virginia 0.6%, Sardines 0.4%, Eucinostomus mojarras 0.1%, Lutjanus jocu 0.1%, Mullet 0.0% (sum 0.957).

## sirinhaem-estuary/detritus

Emitted in-web diet weights: none (sum 0.000).

## ythan-estuary

Raw size reconciliation: the cheddar object holds 92 taxa and 417 trophic-link rows — matching the 92-taxon as-published web; Stage-2 network-literature counts of 421 published links vs 395 in the 83-taxon 'conservative' version differ slightly from the 417 rows (414 after removing 3 cannibalism self-loops) in this redistribution, which also carries taxonomy and body-size attributes from Emmerson & Raffaelli (2004).

## zuari-estuary-ecopath

Source & rights: open copy in the repository of India’s Central Marine Fisheries Research Institute (https://eprints.cmfri.org.in/15543/), PDF of 1,149,337 bytes.

## atlantic-rainforest-streams

Literature-only taxon notes: Hoplias_malabaricus is kept as a species node but all its diet links are literature-only (flagged in its description); Synbranchus marmoratus is omitted as a node because its sole deposit link is Chironomidae (1 literature link, also flagged at Stage 2) and Sl (unresolved abbreviation) is omitted; both omissions plus Mc are disclosed here rather than silently dropped.

## bridge-brook-lake

Endpoints: https://mangal.io/api/v2/network/1222 ; nodes https://mangal.io/api/v2/node?network_id=1222&count=1000 (30,484 bytes, sha256 1e4235bb6618a32b2009bd11bcac88b1099a0528042449032ac86aeb06a1bb78 — byte-identical to Stage-1/Stage-2 downloads) ; interactions https://mangal.io/api/v2/interaction?network_id=1222&count=1000 (362,773 bytes; Mangal's JSON array order is non-deterministic across sessions, so integrity is asserted on canonical content, not file hash: 553 unique interaction IDs, 553 unique (node_from, node_to) pairs, type split exactly 335 predation / 216 herbivory / 2 detritivore).

## bridge-brook-lake

Cascade sanity (production simulateRemoval from @foodweb/cascade on this exact JSON, qualitative edges sharing diet equally): removing Cryptomonads & nanoflagellates collapses 2 nodes — Copepod nauplii and Microphagous rotifers, which each have it as their sole pooled prey — in the wave-1 starvation round (2 waves total when subsequent release/stress effects are counted), and ending with 4 severe and 7 stressed final loss states across those 2 waves (calanoid copepods escalate from stressed at 10% loss in wave 1 to severe at 30% in wave 2).

## broadstone-stream

Machine-readable matrix read programmatically with Python rdata 1.1.0 from pHWebs$Broadstone in data/pHWebs.RData (CRAN package cheddar v0.1-640; https://github.com/cran/cheddar/blob/master/data/pHWebs.RData; 13,953 bytes, SHA-256 cd1ed36a190c3477c57a1b82375b78d2d73f9c549bac49d6e62aaf6fe674164c; BSD_2_clause license, Copyright 2014–2016 Lawrence Hudson, Dan Reuman and Rob Emerson).

## broadstone-stream

Both Stage-2 binary starvation checks and the atlas qualitative cascade model give 0 secondary extinctions when removing Cordulegaster or brown trout alone; removing benthic-diatoms collapses Pisidium sp.

## danjiangkou-reservoir

Matrix obtained directly by re-downloading the live publisher HTML on 2026-12-27 (https://www.mdpi.com/2410-3888/10/11/576, HTTP 200, 701,431 bytes, sha256 945b7fd4c34e53093084dcb06ca5953f95eefab147e82ad50727b1c87d5cd397) and parsing Table 2 ('Matrix of diet composition for the DJKR ecosystem model') by row NO. and column header numbers, cross-checked against Table 1 (group compositions) and Table 3 (TL/B/PB/QB/EE).

## danjiangkou-reservoir

Following Stage-2 verification, columns 6 and 7 were proportionally divided by 1.045 and rounded to 6 decimals: col 6 emits Shrimp 0.076555, Zoobenthos 0.059330, Submerged plant 0.047847, Detritus 0.816268; col 7 emits Shrimp 0.014354, Zoobenthos 0.083254, Submerged plant 0.047847, Detritus 0.854545 — both sum to 1.000000.

## danjiangkou-reservoir

Species-index joins were checked on the generated data/species/index.json: 6 nodes join pre-existing pages under their exact display name — 'Small pelagic fish' (6 other occurrence(s)), 'Small demersal fish' (4 other occurrence(s)), 'Zoobenthos' (1 other occurrence(s)), 'Microzooplankton' (5 other occurrence(s)), 'Phytoplankton' (73 other occurrence(s)), 'Detritus' (71 other occurrence(s)).

## danjiangkou-reservoir

The study box extends slightly outside Stage-1's numeric sweep box (lat up to 33.087 N vs stated 32.5; lon from 110.653 E vs stated 111) — placement in the Yangtze basin via the Hanjiang tributary is correct and disclosed.

## danjiangkou-reservoir

Production cascade sanity (repository TypeScript simulateRemoval run on this finished 22-node/114-edge file, default thresholds <30% stressed, 30–70% severe, >70% collapsed; weights normalized internally by simulator): removing Icefish -> 0 collapsed, 0 severe, 4 stressed, 5 released in 1 wave, explaining why top-down icefish removal is weak in dependency terms: the paper itself reports 'low predation efficiency on N. taihuensis by piscivorous fish' and icefish is only 1.0–9.1% of piscivore diets (Mandarin fish 9.1%, Culter 6.2%, Bagrid catfishes [source 'Catfish'] 1.0%, Small carnivorous fish 1.0%).

## danjiangkou-reservoir

The paper runs NO Ecosim removal scenario; simulateRemoval is structural dependency, not population dynamics, and these cascade findings are our run of the shipped graph.

## danjiangkou-reservoir/mandarin-fish

Model diet emitted weights sum to 1.000000 across 12 prey sources (largest: Small demersal fish 26.50%, Small pelagic fish 21.20%, Oriental river prawn 21.00%, Icefish 9.10%).

## danjiangkou-reservoir/culter

Model diet emitted weights sum to 1.000000 across 11 prey sources (largest: Small pelagic fish 45.80%, Small demersal fish 22.30%, Crucian carp 9.30%, Icefish 6.20%).

## danjiangkou-reservoir/bagrid-catfishes

Model diet emitted weights sum to 1.000000 across 11 prey sources (largest: Zoobenthos 26.60%, Small demersal fish 25.70%, Oriental river prawn 20.90%, Small pelagic fish 18.10%).

## danjiangkou-reservoir/small-carnivorous-fish

Model diet emitted weights sum to 1.000000 across 8 prey sources (largest: Zoobenthos 28.00%, Oriental river prawn 19.00%, Small demersal fish 18.00%, Cladocera 13.00%).

## danjiangkou-reservoir/icefish

Model diet emitted weights sum to 1.000000 across 5 prey sources (largest: Copepoda 47.00%, Cladocera 41.00%, Microzooplankton 8.00%, Phytoplankton 2.00%).

## danjiangkou-reservoir/common-carp

Model diet emitted weights sum to 1.000000 across 4 prey sources (largest: Detritus 81.63%, Oriental river prawn 7.66%, Zoobenthos 5.93%, Submerged plant 4.78%).

## danjiangkou-reservoir/crucian-carp

Model diet emitted weights sum to 1.000000 across 4 prey sources (largest: Detritus 85.45%, Zoobenthos 8.33%, Submerged plant 4.78%, Oriental river prawn 1.44%).

## danjiangkou-reservoir/small-pelagic-fish

Model diet emitted weights sum to 1.000000 across 8 prey sources (largest: Copepoda 28.00%, Cladocera 25.00%, Detritus 16.20%, Microzooplankton 12.00%).

## danjiangkou-reservoir/small-demersal-fish

Model diet emitted weights sum to 1.000000 across 6 prey sources (largest: Detritus 31.00%, Phytoplankton 24.50%, Copepoda 14.50%, Cladocera 14.00%).

## danjiangkou-reservoir/silver-carp

Model diet emitted weights sum to 1.000000 across 5 prey sources (largest: Phytoplankton 61.00%, Detritus 12.00%, Microzooplankton 11.00%, Cladocera 9.00%).

## danjiangkou-reservoir/bighead-carp

Model diet emitted weights sum to 1.000000 across 5 prey sources (largest: Cladocera 32.70%, Copepoda 27.30%, Phytoplankton 17.00%, Detritus 14.00%).

## danjiangkou-reservoir/bream

Model diet emitted weights sum to 1.000000 across 6 prey sources (largest: Submerged plant 63.50%, Phytoplankton 16.00%, Detritus 14.50%, Copepoda 3.00%).

## danjiangkou-reservoir/xenocypridines

Model diet emitted weights sum to 1.000000 across 3 prey sources (largest: Detritus 72.00%, Phytoplankton 16.00%, Submerged plant 12.00%).

## danjiangkou-reservoir/grass-carp

Model diet emitted weights sum to 1.000000 across 4 prey sources (largest: Submerged plant 72.00%, Detritus 18.00%, Phytoplankton 5.00%, Zoobenthos 5.00%).

## danjiangkou-reservoir/oriental-river-prawn

Model diet emitted weights sum to 1.000000 across 7 prey sources (largest: Detritus 43.00%, Zoobenthos 22.00%, Submerged plant 16.00%, Phytoplankton 10.00%).

## danjiangkou-reservoir/zoobenthos

Model diet emitted weights sum to 1.000000 across 6 prey sources (largest: Detritus 64.50%, Phytoplankton 12.00%, Submerged plant 12.00%, Cladocera 5.00%).

## danjiangkou-reservoir/microzooplankton

Model diet emitted weights sum to 1.000000 across 2 prey sources (largest: Detritus 57.50%, Phytoplankton 42.50%).

## danjiangkou-reservoir/cladocera

Model diet emitted weights sum to 1.000000 across 3 prey sources (largest: Phytoplankton 71.00%, Detritus 27.00%, Microzooplankton 2.00%).

## danjiangkou-reservoir/copepoda

Model diet emitted weights sum to 1.000000 across 4 prey sources (largest: Phytoplankton 47.00%, Detritus 36.00%, Microzooplankton 12.00%, Cladocera 5.00%).

## duffin-creek-seasonal-webs

The links come from web 280 of the open GlobalWeb database (https://github.com/globalbioticinteractions/globalwebdb).

## great-slave-lake

Report states no DOI (ISBN 978-0-660-03206-4); verified PDF is 1,161,111 bytes with sha256 c48139703c5f22d29e7bde4867bdd9362e033ed033d24ce6512c972e2025bd01.

## great-slave-lake

All 357 body cells (21 rows × 17 cols) were extracted and cross-checked between pdftotext -bbox cell coordinates and pdftotext -layout output (0 discrepancies), and Table 2 TL and biomass B cross-checked from printed p. 24 (PDF p. 32).

## great-slave-lake

Import row handling (Stage-3 decision required by verified spec): external Import (row 20) is omitted without renormalization, matching house Ecopath convention (e.g. sitios-novos-reservoir), rather than modelled as an extra node outside the source's 19 groups.

## great-slave-lake

Individual printed column sums over rows 1–20 including Import are 0.99 (cols 6 Ciscoes and 8 Lake whitefish), 1.00 (13 cols), 1.01 (col 7 Sculpins) and 1.02 (col 4 Walleye) — Stage 2 bbox-verified rounding, not misalignment.

## great-slave-lake

Provenance & caveats: one published agency Ecopath model (EwE 6.2, snapshot approximately 1985–1995 built from data mostly from the 1980s–1990s, §4), though Table 3 diets were compiled by the authors from multiple published lake diet studies (Table 1: Rawson 1951, Vander Zanden & Rasmussen 1996, Little et al. 1998, Stewart et al. 2007a/b, Moore 1977, Kitchell et al. 2000, etc.) and adjusted slightly to mass-balance (§4.3), and the report is explicitly labelled 'Preliminary Results' (no later peer-reviewed version of this matrix was found by Stage 2).

## great-slave-lake

Provenance of schema fields: curator label is AI-assisted curation (no human review claimed).

## great-slave-lake/lake-trout

Verbatim Table 3 column 1 emitted diet weights (9 weighted links, sum 0.99): Ciscoes 0.50, Sculpins 0.10, Lake whitefish 0.09, Arctic grayling 0.01, Round whitefish 0.01, Other fish 0.20, Mysis relicta 0.03, Amphipods 0.04, Other benthos 0.01.

## great-slave-lake/northern-pike

Verbatim Table 3 column 2 emitted diet weights (11 weighted links, sum 0.97): Walleye 0.01, Burbot 0.01, Ciscoes 0.05, Lake whitefish 0.12, Arctic grayling 0.01, Round whitefish 0.01, Suckers 0.10, Chub 0.01, Other fish 0.55, Amphipods 0.05, Other benthos 0.05.

## great-slave-lake/inconnu

Verbatim Table 3 column 3 emitted diet weights (6 weighted links, sum 1.00): Ciscoes 0.30, Sculpins 0.05, Lake whitefish 0.23, Suckers 0.10, Other fish 0.30, Other benthos 0.02.

## great-slave-lake/walleye

Verbatim Table 3 column 4 emitted diet weights (8 weighted links, sum 0.97): Northern pike 0.05, Burbot 0.03, Ciscoes 0.05, Lake whitefish 0.05, Suckers 0.10, Other fish 0.49, Amphipods 0.10, Other benthos 0.10.

## great-slave-lake/burbot

Verbatim Table 3 column 5 emitted diet weights (8 weighted links, sum 1.00): Ciscoes 0.10, Sculpins 0.23, Lake whitefish 0.11, Suckers 0.11, Other fish 0.10, Mysis relicta 0.23, Amphipods 0.06, Other benthos 0.06.

## great-slave-lake/ciscoes

Verbatim Table 3 column 6 emitted diet weights (4 weighted links, sum 0.99): Mysis relicta 0.28, Zooplankton 0.60, Amphipods 0.01, Other benthos 0.10.

## great-slave-lake/sculpins

Verbatim Table 3 column 7 emitted diet weights (4 weighted links, sum 1.01): Mysis relicta 0.17, Zooplankton 0.07, Amphipods 0.44, Other benthos 0.33.

## great-slave-lake/lake-whitefish

Verbatim Table 3 column 8 emitted diet weights (3 weighted links, sum 0.99): Mysis relicta 0.01, Amphipods 0.37, Other benthos 0.61.

## great-slave-lake/arctic-grayling

Verbatim Table 3 column 9 emitted diet weights (2 weighted links, sum 0.63): Amphipods 0.42, Other benthos 0.21.

## great-slave-lake/round-whitefish

Verbatim Table 3 column 10 emitted diet weights (2 weighted links, sum 1.00): Amphipods 0.02, Other benthos 0.98.

## great-slave-lake/suckers

Verbatim Table 3 column 11 emitted diet weights (5 weighted links, sum 1.00): Zooplankton 0.05, Amphipods 0.48, Other benthos 0.45, Phytoplankton 0.01, Detritus 0.01.

## great-slave-lake/chub

Verbatim Table 3 column 12 emitted diet weights (2 weighted links, sum 0.80): Other benthos 0.70, Phytoplankton 0.10.

## great-slave-lake/other-fish

Verbatim Table 3 column 13 emitted diet weights (5 weighted links, sum 1.00): Mysis relicta 0.07, Zooplankton 0.39, Amphipods 0.20, Other benthos 0.30, Phytoplankton 0.04.

## great-slave-lake/mysis-relicta

Verbatim Table 3 column 14 emitted diet weights (3 weighted links, sum 1.00): Zooplankton 0.50, Phytoplankton 0.30, Detritus 0.20.

## great-slave-lake/zooplankton

Grazes primarily on primary production (0.90 emitted); its 0.10 self-loop reflects modelled omnivory/cannibalism inside the mixed zooplankton pool and is omitted.

## great-slave-lake/zooplankton

Verbatim Table 3 column 15 emitted diet weights (1 weighted links, sum 0.90): Phytoplankton 0.90.

## great-slave-lake/amphipods

Verbatim Table 3 column 16 emitted diet weights (2 weighted links, sum 1.00): Phytoplankton 0.10, Detritus 0.90.

## great-slave-lake/other-benthos

Verbatim Table 3 column 17 emitted diet weights (2 weighted links, sum 1.00): Phytoplankton 0.20, Detritus 0.80.

## great-slave-lake/phytoplankton

Verbatim Table 3 column 18 emitted diet weights (0 weighted links, sum 0.00): .

## great-slave-lake/detritus

Verbatim Table 3 column 19 emitted diet weights (0 weighted links, sum 0.00): .

## hardknott-gill-acid-stream-web

The links come from the open GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "Hardknott Gill", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## hengill-stream-webs

Source & rights: the links come from the open GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "Iceland stream IS8 April 2009", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## itaipu-reservoir

Scope: candidate ledger id is upper-parana-floodplain, but per Stage-2 verification the confirmed open matrix is Table 2 of Angelini, Agostinho & Gomes (2006), which models ITAIPU RESERVOIR (not the 2005 Upper Paraná floodplain model of Angelini & Agostinho 2005, Ecological Modelling 181:109–121, which was not used).

## itaipu-reservoir

Matrix extraction and verification: Table 2 (PDF p. 256) is vector text; tokens were extracted with pdfplumber exact coordinates (x1 right edge matched to header columns 4–31; row numbers from explicit left labels 1–32) and cross-checked visually on a 200-dpi render of the PDF page and against SciELO's table image.

## ivishak-spring-stream

Paper is closed access (OpenAlex oa_status closed at curation); matrix and counts obtained live from Mangal v2 API and cross-checked for node/link totals (45 / 193) and taxon names.

## kentucky-springbrook-web/b-herodes

It is most likely a second Baetis mayfly, but the full name was not checked in the paper.

## lake-chad

File used: PDF of 6,991,183 bytes, sha256 5b4da9358fd3b31b920f1008483d4808cb85618acb211f7af4b21666ba84b353.

## lake-ontario-offshore-web

The links come from web 279 of the open GlobalWeb database (https://github.com/globalbioticinteractions/globalwebdb).

## lake-qiandaohu

Fetched https://mangal.io/api/v2/node?network_id=1473&count=1000 (5476 bytes, sha256 e8a1f5536703c47ed69b16ac28b926fd92a4451752cb8d12982a249a5c656bea; 16 nodes; identical sha256 to pull without count param) and https://mangal.io/api/v2/interaction?network_id=1473&count=1000 (50 interactions, all network_id=1473, attr_id=26 'diet composition' [unitless proportions of consumer diet], method='field observation, laboratory analysis and model'; identical 50 interaction ids and values to pull without count param).

## lake-qiandaohu

Network metadata snapshot sha256 34ee5149b964489b924f14f8ac5611ceeba7adba57edd2ccb89964003b4c1e2e; dataset metadata sha256 8ee48ca791719653f8a206f81d106c0b8aa2a0123d759da7c3c8719c29f13436; reference metadata sha256 2ed7fc4a24e33d9ad21351aed2647178615a309fd840907038c7660240ce6113.

## lake-qiandaohu

Both Liu et al. (2007) and Mangal (network 1473 / dataset 101, plus database paper Poisot et al. 2016 Ecography 39:384-390, DOI 10.1111/ecog.00976 — DOI opened via doi.org with 302 to Wiley journal URL (Wiley landing returned 403 bot-challenge to automated curl; Crossref metadata matched all 10 authors, title, Ecography 39(4):384-390 and 2016 print year)) are cited.

## lake-qiandaohu

Matrix verification status: the Elsevier PDF was NOT obtained (closed), so the matrix and group compositions were NOT cross-checked page-by-page against print tables; Stage 2 verified the Mangal matrix live via API, its consumer sums and citation/abstract.

## lake-qiandaohu

Label & species-index hygiene: Mangal typo 'Phyoplankton' corrected to 'Phytoplankton'.

## lake-qiandaohu

Cascade sanity (production TypeScript simulateRemoval run on the finished 16-node / 48-edge JSON graph, default thresholds; structural diet dependency, NOT an Ecosim population-dynamic simulation — the paper's abstract reports ecosystem-property/TE/MTI-style structural properties, not a simulated node-removal experiment): removing Detritus -> 2 collapsed (Meiobenthos (100%); Common carp (75%)) and 6 severe (Xenocypris (32.0%); Sinibrama (50%); Caridean shrimp (45%); Zooplankton (30.6%); Mollusk (40%); Other fish (35%)) over 3 waves; removing Zooplankton -> 2 collapsed (Pseudolaubuca (80%); Bighead carp (95%)) and 1 severe (Erythroculter (35.1%)) over 3 waves; removing Phytoplankton -> 1 collapsed (Silver carp (75%)) and 1 severe (Zooplankton (69.4%)) over 2 waves.

## lake-qiandaohu/erythroculter

Emitted diet (100% across 8 prey): Bighead carp 31.81%, Sinibrama 25.6%, Caridean shrimp 16.34%.

## lake-qiandaohu/pseudolaubuca

Emitted diet (100% across 5 prey): Zooplankton 56%, Bighead carp 24%, Silver carp 10%.

## lake-qiandaohu/bighead-carp

Emitted diet (100% across 3 prey): Zooplankton 95%, Phytoplankton 3%, Detritus 2%.

## lake-qiandaohu/silver-carp

Emitted diet (100% across 3 prey): Phytoplankton 75%, Detritus 15%, Zooplankton 10%.

## lake-qiandaohu/common-carp

Emitted diet (100% across 3 prey): Meiobenthos 75%, Mollusk 20%, Caridean shrimp 5%.

## lake-qiandaohu/xenocypris

Emitted diet (100% across 3 prey): Benthic producer 68%, Detritus 30%, Meiobenthos 2%.

## lake-qiandaohu/sinibrama

Emitted diet (100% across 3 prey): Benthic producer 50%, Meiobenthos 35%, Detritus 15%.

## lake-qiandaohu/other-fish

Emitted diet (100% across 3 prey): Meiobenthos 35%, Benthic producer 35%, Mollusk 30%.

## lake-qiandaohu/caridean-shrimp

Emitted diet (100% across 3 prey): Benthic producer 55%, Meiobenthos 25%, Detritus 20%.

## lake-qiandaohu/zooplankton

Emitted diet (100% across 2 prey): Phytoplankton 69.39%, Detritus 30.61%.

## lake-qiandaohu/detritus

Consumed by detritivorous compartments including Zooplankton, Meiobenthos and Mollusk (exact consumer list computed below); paper abstract highlights a detritus–TL II flow loop/short cut.

## lake-qiandaohu/mollusk

Emitted diet (100% across 3 prey): Benthic producer 45%, Detritus 40%, Phytoplankton 15%.

## lake-qiandaohu/meiobenthos

Emitted diet (100% across 1 prey): Detritus 100%.

## lake-qiandaohu/yellowcheek-carp

Emitted diet (100% across 8 prey): Erythroculter 37%, Sinibrama 22%, Bighead carp 16%.

## lake-victoria

File used: PDF of 6,991,183 bytes, sha256 5b4da9358fd3b31b920f1008483d4808cb85618acb211f7af4b21666ba84b353.

## lake-vortsjarv

Source & rights: diet matrix from the paper's open supplement on figshare (https://doi.org/10.6084/m9.figshare.19089959, CC BY 4.0), file tinw_a_2031813_sm5047.docx (16,265 bytes, sha256 bd439ee036f85230963e8717d0c71efe59c6d7d4fd8d5f4ccd45043f1ea11b57).

## lerderderg-intermittent-stream

Verified Stage-3 notes explicitly permit picking a single site x date web and name 1089/1090 (21 nodes, 50 links) as needing no pooling.

## lerderderg-intermittent-stream

We ship Mangal network 1089 ONLY — Lerderderg River Site A sampled 1985-05-01 (date field 1985-05-01T00:00:00.000Z; description verbatim "Food web of the Lerderderg River site A"), coordinates lat -37.615317, lng 144.281862 taken verbatim from Mangal network geom GeoJSON coordinates [144.281862, -37.615317] (Bacchus Marsh area, Victoria — just outside the Murray–Darling basin proper, as Stage 1 scope note stated).

## lerderderg-intermittent-stream

p. closs, year 1994, title Spatial and Temporal Variation in the Structure of an Intermittent-Stream Food Web, journal Ecological Monographs, volume 64, number 1, pages 1–21 — matching Stage-2 verified citation.

## lerderderg-intermittent-stream

Paper abstract (retrieved via OpenAlex for DOI 10.2307/2937053) read verbatim for seasonal framing: sites A/B/C lie ~1.5 km apart along the river and differ in width and length of the summer low-streamflow period; three webs per site were compiled for four times of year in the paper (Mangal holds three dates per site A/B and two for C — do not claim four in deposit); the abstract states "The number of species increased dramatically as the period of constant streamflow lengthened" and "The proportion of predators in the community increased slightly by the end of the year, suggesting that recolonization of the community by predators lags behind that of detritivores", with detritivores dominating species and individuals.

## lerderderg-intermittent-stream

CRITICAL honesty correction to looser Stage-1 phrasing: this single 1985-05-01 snapshot is NOT itself a contracted summer pool web; the contraction/recolonization trajectory belongs to the multi-date paper (Mangal Site A nodes go 21 in May to 27 in Sep to 32 in Dec, consistent with increasing richness as flow persists).

## lerderderg-intermittent-stream

Cascade sanity (production simulateRemoval): removing Chironomus sp.

## lerderderg-intermittent-stream

Removing Amorphous detritus or Dead cellular plant material stresses several detritivores (50% diet share for two-link detritivores -> severe stress) but causes 0 secondary collapses — modest cascade behaviour consistent with Stage-1/2 story assessment, reported honestly.

## maine-forest-stream-web

The links come from web 215 (Martins stream, Maine) of the open GlobalWeb database (https://github.com/globalbioticinteractions/globalwebdb).

## maine-forest-stream-web/small-worms

Neither was opened: the source gives both the diet of a crane fly, Antocha saxicola.

## mill-stream-chalk-web

The links come from the open GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "Mill Stream", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## mulgrave-river

Rayner et al. 2010 full-text PDF is paywalled on ConnectSci (abstract-only at https://connectsci.au/mf/article/61/8/909/59051/Food-web-dynamics-in-an-Australian-Wet-Tropics) and ResearchOnline@JCU item 16804 PDF is explicitly 'Restricted to Repository staff only' (401 on file URL, checked 2026-12-26); curation therefore relies strictly on the verified Mangal 1488 matrix (the Stage-2 verified location), its interaction metadata and the paper's open abstract — no links or groups were taken from memory or secondary summaries.

## mulgrave-river

Cascade sanity (production @foodweb/cascade simulateRemoval on the 24-node web): removing Fish prey (unresolved) collapses Giant trevally (sole recorded prey = 100% food lost) and severely stresses 1 other consumer (7 stressed); removing Other aquatic insects causes 1 severe + 9 stressed; removing Prawns/shrimps/crabs or Terrestrial invertebrates causes 1 severe + 7–8 stressed; removing Detritus stresses 9 consumers.

## mulgrave-river

This modest, shallow cascade profile matches the source's strictly bipartite diet-only design and Stage-1's story score of 2 (Tier 2, score 11).

## mulgrave-river/giant-trevally

Single species Caranx ignobilis (giant trevally; Mangal label "Caranx ignobilis", family Carangidae verified via GBIF), kept at the source's species resolution.

## mulgrave-river/archerfish

Single species Toxotes chatareus (archerfish; Mangal label "Toxotes chatareus", family Toxotidae verified via GBIF), kept at the source's species resolution.

## nz-stream-webs

The links come from the open GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "Dempsters Stream", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## potreirinho-creek

Full 310-row interaction-type tally = 167 predation, 75 herbivory, 68 detritivore — this CONFIRMS Stage-1's original 167/75/68 split and corrects the Stage-2 spot-check note (160/72/78), which mis-tallied paginated responses; all links are binary (value=1, attribute 'presence/absence') so the split difference changes no edge weights (all edges qualitative).

## potreirinho-creek

Motta & Uieda abstract (checked via OpenAlex record) describes three subwebs (planktonic, epiphytic, benthic) plus fish species forming a highly omnivorous, detritus-based conglomerate web connected mainly by fish foraging — our guild grouping and species-level fish nodes follow that framing; source full text was closed-access (OpenAlex is_oa=false), matrix used is the verified Mangal deposit.

## potreirinho-creek

Structural cascade sanity (app simulateRemoval logic, qualitative edges equal-share diet): removing Imparfinis mirini collapses 1 consumer (Hoplias malabaricus) in wave 1 (loses 100% of documented diet) and releases prey nodes; removing Organic matter (detritus) severely stresses 6 detritivore/grazer groups in wave 1 (30–70% loss) without collapsing them — consistent with the study's high-omnivory buffering finding.

## rheidol-stream-web

SOURCE, MATRIX AUTHORITY & RETRIEVAL (all fetched 2026-12-27): Machine-readable matrix from the open Mangal API v2 per the verified Stage-2 spec (verified/england-wales.md, row rheidol-stream-web): network 1524 (name 'jones_1950'), dataset 140 ('jones_1950', ref_id 139), reference 139 (DOI 10.2307/1525, jstor https://www.jstor.org/stable/1525, data_url https://globalwebdb.com/), network public=true, all_interactions=false, description 'Food web structure of the River Rheidol, Wales, Great Britain', date field '1948-02-01T00:00:00.000Z' (Mangal's sampling/record date field; publication Nov 1950), geom Point [-3.89142305482, 52.38843631855] (longitude, latitude), rounded pin lat 52.3884 lng -3.8914.

## rheidol-stream-web

Following the verified Stage-2 recipe (no limit parameter), the exact HTTP union of just TWO GET responses — GET /interaction?network_id=1524&offset=0 (Content-Range 'items 0-99/131', 100 items, sha256 7fd6612b2921c119d7fc3888f4fb4e250516ebca3bec260dd7e32c261a42d7db) and GET /interaction?network_id=1524&offset=25 (Content-Range 'items 25-124/131', 100 items, sha256 10015db8c16e54e21db2ed892caeed72d3565b3da51f8fd43d43702240613b81) — deduplicated by interaction.id yields exactly 131 unique interaction IDs (contiguous IDs 101354–101484, 101484-101354+1 = 131) matching the server total 131, and exactly 131 unique (node_from, node_to) pairs (0 duplicate pairs, 0 missing).

## rheidol-stream-web

SHA-256 of exact HTTP response bytes (network, nodes, dataset, reference): clean-network-1524.json 62b40bb5df940509054b95399b6cdfc1f0f8f32b8fa6efc7955ca02c48d405b3; clean-nodes-1524-0.json cfefd483f3f6739e21267205e350d6351973e325711ac365ceaac3f5276ea4be; clean-dataset-140.json ab29f112ac15d5d6754c571468c47fe8eb5766df9b566692b87e71fd2d06ee6f; clean-reference-139.json c6cffe79d700bbfbfbc86aca152aba6b772e1353333879ecc2178ed6c8b50674.

## rheidol-stream-web

PRIMARY PAPER ACCESS & STORY BOUNDARIES: DOI https://doi.org/10.2307/1525 opened via curl HTTP 200 redirecting to https://www.jstor.org/stable/1525?origin=crossref (JSTOR returned a 3,038-byte bot-challenge HTML page to curl, not article full text; paper is closed access, OpenAlex is_oa=false).

## rheidol-stream-web

Citation cross-checked against Crossref and OpenAlex: author J. R. Erichsen Jones, title 'A Further Ecological Study of the River Rheidol: The Food of the Common Insects of the Main-Stream', The Journal of Animal Ecology 19(2), published November 1950; start page 159 in Crossref/Mangal/OpenAlex and page range 159–174 corroborated across multiple independent bibliographies (e.g. Cohen, Briand & Newman 1990 Community Food Webs references, CEH freshwater algae bibliography).

## rheidol-stream-web

Abstract text obtained from OpenAlex's indexed abstract_inverted_index (not from the closed print body): the study examined gut contents of about 1,300 specimens including 25 species in a swift, shallow, stony river with soft, acid water; abstract names Perlodes mortoni, Isoperla grammatica and Polycentropus flavomaculatus as chief predatory species, Baetis, Rhithrogena, Leuctra and chironomid larvae as chief prey insects, and Deronectes elegans as feeding mainly on Baetis and chironomid larvae.

## rheidol-stream-web

Metal-mine pollution framing is deliberately NOT claimed as this web's demonstrated finding (flagged open in Stage 2: 1950 print text unread and Rheidol metal-pollution studies were separate Jones papers).

## rheidol-stream-web

Mangal platform DOI 10.1111/ecog.00976 Crossref-checked (Poisot et al., Ecography 39(4):384–390, print issue 2016; Crossref online-first date 2015-07-02); DOI https://doi.org/10.1111/ecog.00976 resolved HTTP 302 to matching https://nsojournals.onlinelibrary.wiley.com/doi/10.1111/ecog.00976 then HTTP 403 Cloudflare bot wall to curl (metadata verified via Crossref).DIRECTION, WEIGHTS & LINK CHECKSUM: Mangal interaction node_from = consumer, node_to = resource/prey (verified: Perlodes → Baetis, Baetis → Diatoms, Isoperla → Polycentropus), mapped to predator = node(node_from) and prey = node(node_to).

## rheidol-stream-web

Computed with production simulateRemoval from packages/cascade/src/cascade.ts on this exact finished 25-node / 131-qualitative-edge graph for all 25 single-node removals: secondary collapses occur in 0 of 25 removals (every removal yields 0 collapsed nodes; max waves = 1, max severe = 2, max stressed = 10), reflecting strong dietary redundancy (each consumer has 3–17 prey links; primary consumers 3–8).

## rheidol-stream-web

Curator string is AI-assisted curation only; human review is NOT claimed (human-reviewed omitted).

## river-cam-fish-web

SHA-256 of exact HTTP response bytes: network-1520.json c29031f1fbc0a17a43fc17548c6fecc7b8137a635fe4e1926ed69e7efe03eb3e; nodes-1520.json fab1b099c48409c0c4237350768e1ed503e774464c183b5008167256be95383f; interactions-1520.json 4e5cf59a2fa621543f396c1b6b7927c0d912fd8266b852ff0d48e0ae8f02a153; dataset-136.json 44aa202d9562176b698214fe2f4b02af61735eca9b0a2b349108c636f658f4c4; reference-135.json 2bf6f1e67a48fc980e51343d0c53e584db25e76a8ed1220de2a23dc912b8c1ae.

## river-cam-fish-web

Matrix authority: per verified Stage-2 spec (verified/england-wales.md), Mangal 1520 is the confirmed matrix location.

## river-cam-fish-web

Hartley (1948) full text sits on JSTOR (https://www.jstor.org/stable/1604); its print tables were NOT re-transcribed at Stage 3 (DOI resolved HTTP 200 to the matching JSTOR stable URL and Crossref metadata matched author P. H. T. Hartley, title 'Food and Feeding Relationships in a Community of Fresh-Water Fishes', J. Anim.

## river-cam-fish-web

Curator string is AI-assisted curation only; human review is not claimed.

## river-cam-fish-web

CASCADE SANITY (computed with production simulateRemoval from packages/cascade on this exact 22-node / 48-qualitative-edge graph): (1) Removing Simulium larvae (black fly) — sole recorded food of Brown trout and Dace — produces 1 wave with 2 collapsed, 3 severe, 0 stressed and 4 released: wave 1 = Brown trout collapsed (100% food lost), Dace collapsed (100% food lost), Gudgeon severe (33% food lost), Loach severe (33% food lost), Minnow severe (50% food lost), Coscinodiscus released, Other diatoms released, Plant fragments released, Synedra released.

## sitios-novos-reservoir

Per-model mirror file models/744_744_Sítios_Novos_reservoir_(2011).json sha256 883b9706ba365f804605922598623268911d6377df9869b0a12d4a0e577b6917 and model_datas.json sha256 4842104a0e82b19cbda7f6e0999d82a3859037eada51eef30c8a7dd2cce67f7d verified byte-identical to Stage-2 verification.

## sitios-novos-reservoir

Live EcoBase host timed out on 2026-12-27 (15 s timeout, HTTP 000), continuing documented outage.

## sitios-novos-reservoir

Open paper PDF sha256 f222fd16460d92c835212280e536304b5cd71c53416fa84abd6eaba76c16a4d1 verified and used ONLY for site/story/species naming/native-endemic footnotes — its dry (30 groups), wet (31 groups) and main-text annual (34 groups vs ESM 28 groups) parameter tables differ from EcoBase 744 and were not mixed in.

## sitios-novos-reservoir

Group-definition disclosure (important human-review note): EcoBase 744 has the ESM-annual 28-group guild structure (1 Phytoplankton, Outros Invertebrados, plus separate shrimp/Insecta/Ostracoda and all 4 small-fish guilds Poecilia, Astyanax, L.piau, P.brevis) WITH Arapaima gigas expanded from 1 group into 4 stanzas (11–14), giving 31 groups in a reordered seq with its own mass-balanced parameters.

## sitios-novos-reservoir

Production simulateRemoval cascade sanity: removing Detritus collapses 10 nodes across waves 1–2 (13 severe stresses) — structural echo of the study's detritus-based drought food web; removing Insects (Insecta) collapses 2 fish consumers in wave 1 (Astyanax bimaculatus and Poecilia rely on it for 80% and 60% of in-web diet); removing Peacock bass (Cichla spp.) releases 15 prey nodes in wave 1.

## sitios-novos-reservoir/great-egret

Emitted in-web diet weights: Nile tilapia (Oreochromis niloticus) 25.5%, Peacock bass (Cichla spp.) 15.0%, Astyanax aff.

## sitios-novos-reservoir/striated-heron

Emitted in-web diet weights: Peacock bass (Cichla spp.) 30.0%, Atherinidae silversides 20.0%, Leporinus piau 10.0%, Nile tilapia (Oreochromis niloticus) 10.0%, Poecilia (livebearers) 10.0%, Prochilodus brevis 7.0%, Astyanax aff.

## sitios-novos-reservoir/crested-caracara

Emitted in-web diet weights: Other invertebrates (Outros Invertebrados) 30.0%, Detritus 20.0%, Melanoides tuberculata 20.0%, Insects (Insecta) 10.0% (sum 0.800).

## sitios-novos-reservoir/snowy-egret

Emitted in-web diet weights: Atherinidae silversides 25.0%, Nile tilapia (Oreochromis niloticus) 20.0%, Peacock bass (Cichla spp.) 15.0%, Astyanax aff.

## sitios-novos-reservoir/neotropic-cormorant

Emitted in-web diet weights: Nile tilapia (Oreochromis niloticus) 30.0%, Atherinidae silversides 20.0%, Astyanax aff.

## sitios-novos-reservoir/other-birds

Carries 30% external diet Import (in-web emitted diet sum 0.70).

## sitios-novos-reservoir/other-birds

Emitted in-web diet weights: Detritus 30.0%, Melanoides tuberculata 15.0%, Other invertebrates (Outros Invertebrados) 15.0%, Insects (Insecta) 10.0% (sum 0.700).

## sitios-novos-reservoir/pescada

Emitted in-web diet weights: Shrimp (Camarão) 60.0%, Insects (Insecta) 20.0%, Detritus 10.0%, Ostracods (Ostracoda) 10.0% (sum 1.000).

## sitios-novos-reservoir/prochilodus-brevis

Emitted in-web diet weights: Detritus 50.0%, Phytoplankton 20.0%, Ostracods (Ostracoda) 5.0% (sum 0.750).

## sitios-novos-reservoir/leporinus-piau

Emitted in-web diet weights: Detritus 20.0%, Insects (Insecta) 20.0%, Melanoides tuberculata 20.0%, Phytoplankton 20.0%, Other invertebrates (Outros Invertebrados) 10.0% (sum 0.900).

## sitios-novos-reservoir/astyanax-bimaculatus

bimaculatus (EcoBase label "A.bimaculatus", group_seq 10; paper Table 1 Astyanax aff.

## sitios-novos-reservoir/astyanax-bimaculatus

Emitted in-web diet weights: Insects (Insecta) 80.0%, Detritus 10.0% (sum 0.900).

## sitios-novos-reservoir/arapaima-gigas

Emitted in-web diet weights: Pescada (Plagioscion) 18.7%, Shrimp (Camarão) 14.4%, Nile tilapia (Oreochromis niloticus) 13.1%, Atherinidae silversides 10.6%, Other invertebrates (Outros Invertebrados) 10.0%, Astyanax aff.

## sitios-novos-reservoir/poecilia

Emitted in-web diet weights: Insects (Insecta) 60.0%, Detritus 20.0% (sum 0.800).

## sitios-novos-reservoir/peacock-bass-cichla

Emitted in-web diet weights: Insects (Insecta) 18.5%, Nile tilapia (Oreochromis niloticus) 12.9%, Other invertebrates (Outros Invertebrados) 11.5%, Shrimp (Camarão) 10.0%, Atherinidae silversides 7.1%, Astyanax aff.

## sitios-novos-reservoir/nile-tilapia

Emitted in-web diet weights: Detritus 25.0%, Melanoides tuberculata 19.8%, Phytoplankton 19.3%, Ostracods (Ostracoda) 10.6%, Insects (Insecta) 6.1%, Other invertebrates (Outros Invertebrados) 4.7%, Shrimp (Camarão) 2.4%, Rotifers (Rotifera) 0.7% (sum 0.886).

## sitios-novos-reservoir/atherinidae-silversides

Emitted in-web diet weights: Insects (Insecta) 21.0%, Ostracods (Ostracoda) 14.0%, Other invertebrates (Outros Invertebrados) 13.4%, Detritus 9.3%, Poecilia (livebearers) 8.4%, Phytoplankton 7.7%, Copepods (Copepoda) 6.4%, Melanoides tuberculata 4.7%, Cladocerans (Cladocera) 4.0%, Shrimp (Camarão) 3.7%, Rotifers (Rotifera) 0.2% (sum 0.928).

## sitios-novos-reservoir/other-invertebrates

Emitted in-web diet weights: Detritus 50.0%, Phytoplankton 20.0% (sum 0.700).

## sitios-novos-reservoir/melanoides-tuberculata

Emitted in-web diet weights: Detritus 90.0%, Phytoplankton 10.0% (sum 1.000).

## sitios-novos-reservoir/shrimp

Emitted in-web diet weights: Detritus 50.0%, Phytoplankton 20.0% (sum 0.700).

## sitios-novos-reservoir/insects

Very large external terrestrial subsidy: Import = 45% of diet, and in-web emitted weights are only 50% detritus after also omitting the 5% cannibalism self-loop (emitted sum 0.50).

## sitios-novos-reservoir/insects

Emitted in-web diet weights: Detritus 50.0% (sum 0.500).

## sitios-novos-reservoir/ostracods

Emitted in-web diet weights: Detritus 50.0%, Phytoplankton 50.0% (sum 1.000).

## sitios-novos-reservoir/cladocerans

Emitted in-web diet weights: Detritus 50.0%, Phytoplankton 50.0% (sum 1.000).

## sitios-novos-reservoir/rotifers

Emitted in-web diet weights: Detritus 50.0%, Phytoplankton 50.0% (sum 1.000).

## sitios-novos-reservoir/copepods

Emitted in-web diet weights: Detritus 50.0%, Phytoplankton 50.0% (sum 1.000).

## sitios-novos-reservoir/phytoplankton

Emitted in-web diet weights: none (sum 0.000).

## sitios-novos-reservoir/detritus

Emitted in-web diet weights: none (sum 0.000).

## skipwith-pond

The links come from web 351 in the open GlobalWeb database (https://github.com/globalbioticinteractions/globalwebdb), which copies the paper’s table with its evidence marks.

## upper-peirce-reservoir

Matrix obtained directly from publisher Supplementary material 2 (https://binary.pensoft.net/file/577284, inner zip bdj-10-e86192-s002.zip -> MixingModelInputs_Res6/Reservoir 6 Predation Matrix.csv; MD5 a55771b013a61cf4d0b02660fb99dd5d matching XML suppdata-md5) and Supplementary material 1 R script (https://binary.pensoft.net/file/577280, MD5 5a6762c631cfae5f909cf6918d74b536 matching XML).

## upper-peirce-reservoir

Europe PMC supplementaryFiles zip endpoint returned HTTP 500 on 2026-12-27, so the exact publisher binary files listed in the article XML were downloaded directly and checksum-verified.

## upper-peirce-reservoir

The Dryad companion deposit (10.5061/dryad.jsxksn088) holding Bottom-up matrices for the other 11 reservoirs was NOT used (anonymous downloads returned HTTP 401/403 on 2026-12-24 per Stage-2 verification); this web is strictly Reservoir 6 (Upper Peirce).

## upper-peirce-reservoir

Weight provenance & human-review disclosure (Stage-2 gate): weights are NOT pure gut-content observations.

## upper-peirce-reservoir

The raw TrophicLinks.csv dietFraction medians (unnormalised sums 0.7272–0.9965) were NOT used; we used only the renormalised Predation Matrix.csv as specified by Stage-2 verification.

## upper-peirce-reservoir

Trophic levels & metrics: the paper prints no network-index or trophic-level values (Stage-2 correction; Fig. 2 only plots rounded TLs).

## upper-peirce-reservoir

Production cascade sanity (@foodweb/cascade simulateRemoval on the shipped 22-node web): NO removal causes any topological collapse (0 collapsed nodes and only 1 wave for every one of the 22 removals).

## upper-peirce-reservoir

Stage-2's modest-cascade prediction is therefore confirmed: story is food-web structure and model diet surprises, not dramatic multi-wave collapse.

## upper-peirce-reservoir/benthic-algae

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 0.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/benthic-algae

Food sources (0): .

## upper-peirce-reservoir/phytoplankton

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 0.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/phytoplankton

Food sources (0): .

## upper-peirce-reservoir/riparian-plants

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 0.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/riparian-plants

Food sources (0): .

## upper-peirce-reservoir/riparian-grasses

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 0.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/riparian-grasses

Food sources (0): .

## upper-peirce-reservoir/bivalves

Label note: Table 2 leaves the Bivalvia presence cell blank for Res 6, but Metadata.csv and the Res 6 matrix include bivalvia as an active consumer with 4 prey links (column sum 1.0); we follow the supplementary matrix.

## upper-peirce-reservoir/bivalves

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/gastropods

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/chironomid-midges

Source label note: Metadata.csv lists Taxa code 'dipterans', which the matrix relabels 'chironomidae' (Data set 2 defines Chironomidae as an invertebrate family).

## upper-peirce-reservoir/chironomid-midges

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/decapods

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/odonata

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/trichoptera

Matrix label 'trichoptera' (Metadata Taxa code 'trichoptera', file trichoptera.csv).

## upper-peirce-reservoir/trichoptera

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/copepods

Source label note: Metadata.csv Taxa code is 'zooplankton', renamed 'copepoda' in the matrix; Methods II notes Copepoda was difficult to isolate for SIA and given a sample-size exception.

## upper-peirce-reservoir/copepods

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/channa-micropeltes

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/chitala-ornata

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/cichla-temensis

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/oxyeleotris-marmorata

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/glossogobius-aureus

(Wikipedia link omitted: no standalone article for this species.) Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/channa-striata

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/geophagus-altifrons

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/scleropages-formosus

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/monopterus-javanensis

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/osphronemus-goramy

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## upper-peirce-reservoir/heterotilapia-buttikoferi

Model weights come from Reservoir 6 Predation Matrix.csv (prey share of this consumer's diet; emitted in-web weights sum to 1.000000), computed as simmr isotope-mixing-model posterior medians pruned at (1/N)*0.25 and renormalised — not raw gut-content percentages.

## azerbaijan-tetrapod-mosaic

MATRIX & SPATIAL FILTER (VERIFIED STAGE-3): Species presence per 10 x 10 km cell comes from MASTER.bin10000_allhab_tresh0.Rdata ('master', 119,178 cells x 1,152 species codes; all-habitat threshold 0 layer of Maiorano et al. 2013 upscaled to 10 x 10 km) in Galiana et al. (2022)'s CC0 archive (Dryad 10.5061/dryad.zcrjdfndg).

## azerbaijan-tetrapod-mosaic

EXTENT: Selected all source local-web grid cells whose cell centroid lies inside Azerbaijan's Natural Earth 10m country polygon (all 868 such cells are present in Mestre's network layer; bbox of cell centroids 44.86-50.29 E, 38.43-41.83 N).

## azerbaijan-tetrapod-mosaic

WHY NOT THE 46 SBM GROUPS: Stage-2's suggested O'Connor SBM grouping (SBMgroups_spp.csv, Zenodo 4308658) was tested and rejected on trophic-layout and richness grounds: all 431 pool species map to SBM codes, but they occupy 45 of the 46 SBM groups (already >25 nodes before any merge), SBM blocks mix primary consumers with apex predators in this exact pool (SBM group 3 contains Accipiter brevipes, Falco naumanni, Nyctalus lasiopterus, Felis manul and Ursus arctos; group 1 contains Rana macrocnemis, Pelophylax ridibundus, Neophron percnopterus and Gyps fulvus), and 46-group union produces 693 group links among 45 groups (connectance 0.35).

## azerbaijan-tetrapod-mosaic

BIOME & LICENSES: Biome 'grassland' is used for the steppe-dominated forest–steppe mosaic (~60% of selected cells overlap Steppic bioregion most strongly), rather than pure closed forest; grassland biome count rises from 4 to 5 live webs with this addition, above the <=3-per-biome heuristic (post-sweep saturation exception flagged for human checkpoint per verified Stage-2 precondition 4).

## azerbaijan-tetrapod-mosaic

Mestre's GitHub shapefile (license field unset) was used only for the 0.00 m coordinate cross-check.

## ithaca-dung-insect-web

The links come from web 200 of the open GlobalWeb database (https://github.com/globalbioticinteractions/globalwebdb).

## aleutian-islands-1963

Matrix source & access provenance (Stage-3 verified): official EcoBase SOAP XML host sirs.agrocampus-ouest.fr timed out on TCP connect from this curation environment (and ecobase.org domain has lapsed per prior Stage-2 checks), so the diet matrix and balanced parameters were obtained from the documented public GitHub cache of official EcoBase SOAP responses, repository idocarmel1/GlobalPPREstimation pinned to commit 7b2989fa2afce05130a198f67901d94c48cf7eec (NOT main): per-model file common_reference_data/ecobase/models/252_252_Aleutian_Islands_(1963).json (112,358 bytes, sha256 8c31e333a90e60bdf05c07b0a19dd2f320041d5d5f20fd0237ca241b6f13a465), verified byte-structure identical (==) to entry '252' of source_data/model_diet_datas.json (29,147,099 bytes, sha256 0291588b98c858fcab00a3e2e8acfb3f015ce0685514e40fc6238831fc849b3b).

## aleutian-islands-1963

Balanced TLs and cross-checks from source_data/model_datas.json (2,517,977 bytes, sha256 4842104a0e82b19cbda7f6e0999d82a3859037eada51eef30c8a7dd2cce67f7d) and metadata from source_data/model_metadatas.json (614,131 bytes, sha256 d4565656be940d04acbf539c0fb92a90916bb6e99d0735eea5c114980347a06d); all three combined-file sha256s match previously published Stage-2 verification records.

## aleutian-islands-1963

Metadata values: num_group=40, model_year=1963, country United States of America, ecosystem_type continental shelf, whole_food_web=true, dissemination_allow=true, currency_units WetWeight, area field '56936' (56,936 km² — note Stage-2 file mentioned 5,693,661 km² from another field/unit; mirror model_metadatas area string is verbatim '56936', flagging this metadata discrepancy), geographic_extent BOX(170 50,190 54) (lon 170–190°E, lat 50–54°N); representative pin chosen offshore inside the model box in the western/central Aleutian passage region at lat 52.0, lng 179.5 (near international date line, -180° longitude wraps to +180°E).

## aleutian-islands-1963

Raw link accounting: 352 positive consumer diet cells = 12 original diagonal self-loops + 340 original off-diagonal positive cells (Stage 1's '352 links' = all positive diet cells including self-loops, exactly reproduced).

## aleutian-islands-1963

Paper itself is closed access (OpenAlex); citation and journal volume/pages Crossref-exact (63(11):2495–2517, DOI 10.1139/f06-136).

## aleutian-islands-1963/transient-orca

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 1.000000 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/steller-sea-lion

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.965138 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.034862; raw weights never renormalized).

## aleutian-islands-1963/toothed-whales

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.999000 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/baleen-whales

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 1.000000 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/small-mammals

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 1.000000 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/sea-otters

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 1.000000 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/birds

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.999000 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/sharks-and-skates

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.993555 (omitted within-pool/self-loop share 0.006448, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/salmon

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 1.000000 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/pelagic-fishes

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.999745 (omitted within-pool/self-loop share 0.000082, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/atka-mackerel

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.999675 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/pollock

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.996002 (omitted within-pool/self-loop share 0.003998, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/rockfishes

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 1.000240 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/sablefish

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.999000 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/pacific-cod

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.998028 (omitted within-pool/self-loop share 0.001972, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/flatfishes

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.998926 (omitted within-pool/self-loop share 0.000310, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/demersal-fishes

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.944465 (omitted within-pool/self-loop share 0.055535, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/myctophids

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.997000 (omitted within-pool/self-loop share 0.002000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/crustacean-benthos

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.974584 (omitted within-pool/self-loop share 0.025416, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/benthic-inverts

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.992000 (omitted within-pool/self-loop share 0.008000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/cephalopods

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 1.000000 (omitted within-pool/self-loop share 0.000000, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/zooplankton

Diet weights are Q=B×Q/B-weighted averages of source diet proportions rounded to 6 d.p.; emitted cross-pool weights sum to 0.846260 (omitted within-pool/self-loop share 0.153740, external Import diet_imp share 0.000000; raw weights never renormalized).

## aleutian-islands-1963/phytoplankton

Basal non-consumer group in the model (no prey links emitted; official TL 1.0).

## aleutian-islands-1963/macrophytes

Basal non-consumer group in the model (no prey links emitted; official TL 1.0).

## aleutian-islands-1963/detritus

Basal non-consumer group in the model (no prey links emitted; official TL 1.0).

## angola-shelf

Transcription and cross-checks: Appendix 2 was parsed by exact PDF word x-coordinates from the open publisher PDF and matched cell-for-cell against the Web of Life FW_003 machine-readable download (127 non-zero cells each, 0 discrepancies; WoL typos 'Condrichtis', 'Miscelaneous', 'Cephalopodes' and 'Aristeu varidens' normalized to Table 1 / correct taxonomy).

## angola-shelf/merluccius-hakes

Diet is 20% large zooplankton, 20% small zooplankton, 15% mesobenthos, 10% Serranidae, 10% small pelagics, 10% mesopelagics (model group), 6% Sciaenidae, 5% Sardinella and 4% its own compartment (the 0.04 cannibalism self-loop is omitted, so emitted diet shares sum to 0.96; TL 3.64).

## angola-shelf/sharks-rays

Diet is 25% merluccius hakes, 25% mesopelagics (model group), 20% miscellaneous demersals, 15% large pelagics, 10% demersal fish and 5% its own compartment (the 0.05 self-loop is omitted, leaving emitted diet weights summing to 0.95; published TL 4.32, highest in Table 1).

## baltic-sea

Stage-3 source note: the archimer ID recorded during Stage-2 verification (48139) redirects to an unrelated handbook, and Tomczak et al. (2012)'s Zenodo mirror (3417387) was removed by a takedown request; the identical BaltProWeb model's complete diet matrix and parameter tables were instead obtained directly from the open-access Tomczak et al. (2013) PLOS ONE supplement, and cross-checked against Niiranen et al. (2012, 2013) and Costalago et al. (2019).

## barents-sea

Edge weights are the report's final balanced diet values where Table 4 prints them (bracketed), otherwise the printed input values; three bracketed cells printed as (0.15) - juvenile capelin in the minke-whale and other-baleen-whale columns, and dead carcasses in the benthic-micro-organism column - were read as 0.015, because the report's own printed column sums (Sum = 1) require it and 0.15 breaks them by exactly +0.135 in each case (flagged for human review).

## beaufort-sea

Retrieval: the live USF Digital Commons landing page (https://digitalcommons.usf.edu/msc_facpub/261/) is public, but automated downloads of viewcontent.cgi are Cloudflare-blocked (HTTP 403).

## beaufort-sea

The complete 108-page PDF (cover + 107 numbered pages, including Table 1 and the full "Biomass, Diets, and Harvesting Rates" section) was obtained and text-verified from the Internet Archive Wayback Machine capture 20240130113945 of that exact official file: https://web.archive.org/web/20240130113945id_/https://digitalcommons.usf.edu/cgi/viewcontent.cgi?article=1260&context=msc_facpub .

## burgess-shale-web

The links are its Table S7, "Burgess Shale Food-Web Data" (pbio.0060102.st007.doc, 1,025,024 bytes).

## ceara-tide-pool-gjbp1

Single-pool scope per verified Stage-3 rule: pool GJBP1 ONLY (Guajirú, paper site B; site A = Flecheiras FX pools — never union or average pools across rocks/sites).

## ceara-tide-pool-gjbp1

Paper text prints Ceará latitudes with "N" (e.g. 3°13′04″N) — verified Stage-2 typo for South; GATEWAy negative latitudes are correct.

## ceara-tide-pool-gjbp1

Checksums on full bundle: gateway_foodwebs.csv.zip sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba, 19212 node rows and 222151 edge rows — exact match to verified spec.

## ceara-tide-pool-gjbp1

In GJBP1: 40 distinct taxon nodes (raw GATEWAy count exact match to Stage-2 table) and 379 link rows = 12 cannibalism self-loops omitted per house convention + 367 non-self directed links (121 predacious + 258 herbivorous over ALL 379 rows incl.

## chatham-rise

Grey-literature / publication-status disclosure (Stage-1 'preliminary' caveat and Stage-2 verification note): this model is a NIWA CLIENT REPORT, not a peer-reviewed journal paper.

## chatham-rise

It meets ECOSYSTEMS.md §5's 'agency report' citation route and the ledger's 'verified (spot check)' status, but its non-journal provenance is explicitly flagged for the Stage-3 human checkpoint.

## chatham-rise

Group-count correction from reading the model PDF: ~49 groups in Stage 1 / 'unverified' in Stage 2 is superseded — the report states 'we use 37 trophic groups' (§2.2.1) and balanced Tables 6, 7a/7b and 8 all list exactly 37 groups.

## chatham-rise

Exact matrix location per verified spec: balanced diet parameters = Tables 7a (predators 1–18) and 7b (predators 19–37, ruled grid cells read via pdfplumber rect-grid extraction) and balanced parameters/TLs = Table 6 and Table 8.

## chengjiang-shale-web

The links are its Table S6, "Chengjiang Shale Food-Web Data" (pbio.0060102.st006.doc, 824,320 bytes).

## danajon-reef

Matrix provenance and access (Stage-3 finding, 2026-12-19): the verified ledger noted the matrix was unopened (paywalled J. Mar.

## danajon-reef

paper DOI 10.1016/j.jmarsys.2014.05.014 — OpenAlex confirms closed, and EcoBase model 711 unopened).

## danajon-reef

Stage 3 obtained the complete model directly from EcoBase's official public XML web services without registration: input matrix/inputs via https://sirs.agrocampus-ouest.fr/EcoBase/php/webser/soap-client.php?no_model=711 (188,415 bytes XML; dissemination_allow = true, currency_units = WetWeight, 37 <group> entries under group_descr with group_seq 1–37, diet_descr rows carrying prey_seq and proportion, fleet_descr carrying 17 fleets with catch_descr rows of catch_type 'total landings' and 'prop mort') and balanced output via soap-client_output.php?no_model=711 (37 groups with balanced tl, biomass, pb, qb, ee).

## east-bass-strait

Access route at Stage 3: frdc.com.au returned HTTP 403 to plain curl (bot challenge), so the official PDF was retrieved through real headed Chrome (passing the site's JS challenge, bytes = 6,778,970; PDF 206 pages, title metadata 'Trophodynamics of eastern shelf and slope SEF Fishery') and verified with pdfinfo/pdftotext/pdfplumber.

## east-bass-strait/redbait

Exact Latin species list for redbait is not itemized in the group tables we read, so none is invented here.

## eastern-scotian-shelf-1980

Matrix provenance & access (Stage 3, 2026-12-27): live EcoBase hosts (ecobase.ecopath.org, sirs.agrocampus-ouest.fr) timed out again, so the full-precision official EcoBase #40 deposit JSON was downloaded from public GitHub mirror idocarmel1/GlobalPPREstimation at pinned commit 7b2989fa2afce05130a198f67901d94c48cf7eec (models/40_40_Eastern_Scotian_Shelf_(1980).json, 131,854 B, sha256 0189c5641d4f3b08da5269cd384c72a85cb5ad812593447276b14f9d769b5c0d, verified field-identical by group_seq to entry "40" of source_data/model_diet_datas.json [sha256 0291588b…, 29,147,099 B]; metadata from model_metadatas.json [sha256 d4565656…] has dissemination_allow="true", num_group="39", area="100000", currency_units="WetWeight", geographic_extent BOX(-63.500325 42.383121, -56.534813 45.794068) — map pin 44.09, -60.02 is inside that box; balanced TLs from source_data/model_datas.json [sha256 4842104a…]).

## eastern-scotian-shelf-1980

Full independent cross-check against the primary scanned DFO report (image-only PDF rendered at 300 DPI, macOS Vision per-cell OCR + visual inspection of non-clean crops): all 40×37 = 1,480 cells of printed Table 59 (39 prey rows + Import row 40 across the 37 consumer columns; basal groups 38 Phytoplankton and 39 Detritus are non-consumers with no predator column) match EcoBase #40 rounded to 3 decimals with 0 substantive differences; Table 61 balanced TLs match model_datas.tl rounded to 2 decimals on all 39 groups (39/39), Table 61 biomasses match model biomass (39/39, half-up rounding on 0.7985→0.799), and Table 64 aggregated 1980–85 biomasses match sums of group biomasses (e.g. other invertebrates 138.56 = squid 0.6556 + benthos 137.9, zooplankton 50.13, total 244.89 t/km²).

## eastern-scotian-shelf-1980

Raw link accounting (re-counted here, resolving Stage-2 unverified 465 count): 465 positive diet cells = 451 off-diagonal positive cells + 14 diagonal self-loop cells (some raw cells print as 0.000 in 3-dp Table 59; positivity judged on raw XML float > 0).

## eastern-scotian-shelf-1980/cetaceans

Trophic level 3.59 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## eastern-scotian-shelf-1980/grey-seals

Trophic level 4.16 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## eastern-scotian-shelf-1980/seabirds

Trophic level 3.27 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## eastern-scotian-shelf-1980/haddock

Trophic level 3.22 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## eastern-scotian-shelf-1980/skates

Trophic level 3.46 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## eastern-scotian-shelf-1980/spiny-dogfish

Trophic level 3.83 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## eastern-scotian-shelf-1980/redfish

Trophic level 3.43 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## eastern-scotian-shelf-1980/pollock

Trophic level 3.64 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## eastern-scotian-shelf-1980/small-demersals

Trophic level 3.12 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## eastern-scotian-shelf-1980/squid

Trophic level 3.46 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## eastern-scotian-shelf-1980/shrimp

Trophic level 2.45 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## eritrea-reef-ecopath

The same text is Chapter 5 of the first author’s open PhD thesis (https://edepot.wur.nl/121917, PDF of 3,497,801 bytes), marked as in press.

## gulf-of-thailand

SNAPSHOT YEAR CORRECTION (Stage-3 finding): the research ledger described this candidate as the 1963-64 pre-trawl baseline, and EcoBase's model_year metadata field reads 1963, but the deposited parameterisation is the 1980 depleted post-trawl-expansion snapshot.

## hauraki-gulf

Verified Stage-2 matrix location followed exactly: Appendix 5 of NZAEBR-301 (balanced parameters Table A9 for 48 groups; baseline diet matrices Table A10a predators 1–21 [PDF pp. 127–128] and Table A10b predators 22–39, 44–45 [PDF pp. 128–129]).

## hauraki-gulf

Granularity correction vs Stage 2: the report's 12 'key' fish groups (Table 1 / §2.9) include Jack mackerels (Trachurus declivis, T. novaezelandiae, T. murphyi per Table 1) and Flatfish (Pleuronectidae), which are multi-species pools — marked functional-group.

## java-sea

Table 3 was transcribed directly from the PDF text layer by exact cell coordinates and cross-checked against rendered page images at native resolution.

## kerguelen-plateau

Stage-2 verified location followed exactly: verified/australia-oceania.md specifies Tables A1/A2 of Front.

## kerguelen-plateau

Cross-checks at Stage 3: Table A2 parsed by exact word x-coordinates (28 prey rows x 24 predator columns, with columns corresponding to consumer groups 1–24 of Table A1; groups 25–28 have no predator columns because phytoplankton, macroalgae, carcass and detritus are non-consumers).

## madeira-tidepool-webs

The links come from the open GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "PC1P1", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## maputo-tide-pool-webs

Source & rights: the links come from the open GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "F1P2", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## moreton-bay

Matrix provenance & cross-checks: weights are the 1:1 source group diet fractions (predator columns 1–13, prey rows 1–18) obtained from the EcoBase #730 model record (cross-checked via the GlobalPPREstimation repository's faithful EcoBase #730 JSON export, common_reference_data/ecobase/models/730_730_Moreton_Bay_Ecosystem_(1990).json, because the live ecobase.ecopath.org host timed out from this network at Stage 3 on 2026-12-26) and independently transcribed from the publisher's open S2 supplement (pone.0144543.s002 PDF, https://journals.plos.org/plosone/article/file?type=supplementary&id=10.1371/journal.pone.0144543.s002) Table E by exact PDF word x-coordinates and verified visually on a page render.

## moreton-bay

Stage-2 verification had flagged 2 print-level discrepancies in S2 Table E (Pelagic fish missing Sand crabs 0.10 / carrying Detritus 0.05, and Omnivores sum 0.982); Stage 3's exact-coordinate and visual check shows those discrepancies do NOT appear in the current publisher PDF — Sand crabs 0.1 sits in Pelagic fish column 4, Detritus 0.05 sits in Demersal fish column 5, and Omnivores column 6 contains Pelagic fish 0.002 and Demersal fish 0.016 — so all 13 consumer columns satisfy sum(diet)+Import = 1.000 exactly (Turtles Import 0.20 with in-web 0.80; Prawns Import 0.15 with in-web 0.85; all other 11 consumers in-web sum 1.00).

## moreton-bay/seabirds

Documented in-web diet shares: Pelagic fish (50.8%), Omnivores (30.0%), Fishery discards (19.2%) (emitted in-web weights sum to 1.000).

## moreton-bay/bottlenose-dolphin

Documented in-web diet shares: Pelagic fish (63.0%), Omnivores (22.0%), Fishery discards (15.0%) (emitted in-web weights sum to 1.000).

## moreton-bay/sharks

Documented in-web diet shares: Pelagic fish (56.2%), Demersal fish (24.6%), Prawns (9.2%), Sand crab (8.0%), Fishery discards (2.0%) (emitted in-web weights sum to 1.000).

## moreton-bay/pelagic-fish

Documented in-web diet shares: Zooplankton (60.0%), Demersal fish (12.1%), Jellyfish (11.2%), Sand crab (10.0%), Macroalgae (1.5%), Fishery discards (0.7%), Macrobenthos (0.5%) (emitted in-web weights sum to 0.960 after omitted within-group cannibalism self-loop 0.04).

## moreton-bay/demersal-fish

Documented in-web diet shares: Prawns (38.1%), Macrobenthos (24.9%), Sand crab (23.0%), Detritus (5.0%), Fishery discards (0.1%) (emitted in-web weights sum to 0.911 after omitted within-group cannibalism self-loop 0.089).

## moreton-bay/omnivores

Documented in-web diet shares: Macrobenthos (33.8%), Macroalgae (21.6%), Detritus (11.6%), Zooplankton (10.5%), Seagrass (10.0%), Phytoplankton (4.0%), Prawns (2.2%), Demersal fish (1.6%), Pelagic fish (0.2%) (emitted in-web weights sum to 0.955 after omitted within-group cannibalism self-loop 0.045).

## moreton-bay/dugong

Documented in-web diet shares: Seagrass (80.0%), Macroalgae (20.0%) (emitted in-web weights sum to 1.000).

## moreton-bay/green-sea-turtle

Documented in-web diet shares: Seagrass (42.7%), Macroalgae (37.3%) (emitted in-web weights sum to 0.800 after omitted external Import share 0.2).

## moreton-bay/sand-crab

Documented in-web diet shares: Macrobenthos (36.0%), Detritus (28.2%), Zooplankton (20.0%), Prawns (14.0%), Fishery discards (1.8%) (emitted in-web weights sum to 1.000).

## moreton-bay/prawns

Documented in-web diet shares: Detritus (74.5%), Zooplankton (10.5%) (emitted in-web weights sum to 0.850 after omitted external Import share 0.15).

## moreton-bay/jellyfish

Documented in-web diet shares: Zooplankton (100.0%) (emitted in-web weights sum to 1.000).

## moreton-bay/macrobenthos

Documented in-web diet shares: Zooplankton (40.0%), Detritus (29.0%), Seagrass (10.0%), Macroalgae (10.0%), Phytoplankton (9.5%), Fishery discards (1.0%) (emitted in-web weights sum to 0.995 after omitted within-group cannibalism self-loop 0.005).

## moreton-bay/zooplankton

Documented in-web diet shares: Phytoplankton (90.0%) (emitted in-web weights sum to 0.900 after omitted within-group cannibalism self-loop 0.1).

## newfoundland-labrador-shelf-1985

Ecopath model snapshot: EcoBase #655, mid-1980s (1985–1987) NAFO 2J3KL (2J3KLNO model lineage re-parameterised to area 2J3KL), NOT the Grand Banks alone (2J3KL spans southern Labrador through northeast Newfoundland shelf; label follows Stage-2 geography correction).

## newfoundland-labrador-shelf-1985

Matrix access & provenance (Stage 3, 2026-12-27 — resolves Stage-2 unverified matrix gate): live EcoBase XML/SOAP hosts timed out on TCP connect and UBC cIRcle PDF stream returned an Akamai bot-challenge HTML page, so the canonical official EcoBase #655 deposit JSON was obtained from public GitHub mirror idocarmel1/GlobalPPREstimation pinned at commit 7b2989fa2afce05130a198f67901d94c48cf7eec (models/655_655_Canada,_Grand_Banks_of_Newfoundland_(1985).json, 88,915 B, sha256 711ae628d7f7544dba06f500f90695f419aa43c20df4345a4e3326763401c070, verified field-identical by group_seq to entry "655" of source_data/model_diet_datas.json [sha256 0291588b…]; metadata from model_metadatas.json [sha256 d4565656…] verbatim reference: "Bundy A.(2002).

## newfoundland-labrador-shelf-1985

Stage-1 group count and link count independently re-counted for the first time in Stage 3: exactly 31 groups and 278 positive raw diet cells = 269 off-diagonal positive cells + 9 diagonal self-loops.

## newfoundland-labrador-shelf-1985

Stage 1's "278 links" thus equals all positive cells including self-loops.

## newfoundland-labrador-shelf-1985

Trophic levels: official balanced TLs from source_data/model_datas.json (sha256 4842104a…) — verified on this exact model by solving the linear Trophic Level recursion TL_j = 1 + sum_i(DC_ij × TL_i) over raw diet vectors with self-loops and Detritus included (basal 30 & 31 fixed at 1.0): converges to model_datas.tl with max absolute error 9.2e-7 across all 31 groups.

## newfoundland-labrador-shelf-1985

UBC volume metadata DOI 10.14288/1.0074796 (Stage-2 verified).

## newfoundland-labrador-shelf-1985/whales

Trophic level 4.11 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/harp-seals

Trophic level 4.40 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/hooded-seals

Trophic level 4.73 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/seabirds

Trophic level 4.20 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/large-cod

Trophic level 4.17 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/small-cod

Trophic level 3.86 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/flounders

Trophic level 3.05 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/skates

Trophic level 4.09 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/redfish

Trophic level 3.66 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/capelin

Trophic level 3.27 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/sand-lance

Trophic level 3.20 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/arctic-cod

Trophic level 3.41 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/large-pelagic-feeders

Trophic level 4.24 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/piscivorous-small-pelagics

Trophic level 4.13 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/planktivorous-small-pelagics

Trophic level 3.30 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/shrimp

Trophic level 2.46 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## newfoundland-labrador-shelf-1985/large-crustacea

Trophic level 2.93 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## north-west-shelf

Stage-2 gate resolved at Stage 3: verified/australia-oceania.md noted Table 7.2.1 unopened and directed Stage 3 to pull full TR9 PDF from WA DBCA library.

## northern-gulf-st-lawrence-1985

Matrix used is the canonical mass-balanced group×group deposit of #116, explicitly avoiding the report's pre-balance Tables 2–17 Mean/Min/Max/Est input variants (as instructed by Stage-2 verified spec when EcoBase XML is reachable; here obtained via official deposit mirror).

## northern-gulf-st-lawrence-1985

Matrix access & provenance (Stage 3, 2026-12-27): live EcoBase hosts timed out on TCP connect, so official EcoBase #116 deposit JSON was obtained from public GitHub mirror idocarmel1/GlobalPPREstimation pinned at commit 7b2989fa2afce05130a198f67901d94c48cf7eec (models/116_116_Northern_Gulf_St_Lawrence_(1985).json, 89,284 B, sha256 bdb97c1bae85ca114387df75f252be4c29da2250b7a552bb495893d8c47f6601, field-identical by group_seq to entry "116" of source_data/model_diet_datas.json [sha256 0291588b…]; model_metadatas.json [sha256 d4565656…] has dissemination_allow="true", num_group="32", model_year="1985", model_period="2", area="103812", currency_units="WetWeight", reference verbatim matching Morissette et al. 2003 CTRFAS 2497 including 1985-1987 title metadata, geographic_extent BOX(-67.367527 47.208425, -56.431834 51.657752) — map pin 49.43, -61.90 inside box; model_metadatas ecosystem_type field reads "estuary" but the model is the 103,812 km² northern Gulf of St.

## northern-gulf-st-lawrence-1985

Link accounting re-counted at Stage 3 (resolves unverified Stage-1 277 count): exactly 32 groups and 277 positive raw diet cells = 267 off-diagonal positive cells + 10 diagonal self-loops.

## northern-gulf-st-lawrence-1985

Stage 1's "277 links" equals all positive cells including self-loops.

## northern-gulf-st-lawrence-1985

Trophic levels: official balanced TLs from source_data/model_datas.json (sha256 4842104a…), verified by solving linear TL recursion TL_j = 1 + sum_i(DC_ij × TL_i) on raw diet vectors including self-loops and detritus (31 & 32 fixed at 1.0): max abs error 0.00041 across all 32 groups (pure cell-rounding residual).

## northern-gulf-st-lawrence-1985/cetaceans

Trophic level 4.09 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/harp-seals

Trophic level 4.25 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/hooded-seals

Trophic level 4.86 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/grey-seals

Trophic level 4.52 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/harbour-seals

Trophic level 4.16 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/seabirds

Trophic level 4.14 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/large-cod

Trophic level 4.23 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/small-cod

Trophic level 3.60 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/skates

Trophic level 3.93 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/redfish

Trophic level 3.59 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/arctic-cod

Trophic level 3.35 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/large-pelagics

Trophic level 3.86 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/piscivorous-small-pelagics

Trophic level 3.13 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/planktivorous-small-pelagics

Trophic level 3.09 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/shrimp

Trophic level 2.27 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-gulf-st-lawrence-1985/large-crustacea

Trophic level 3.08 = official balanced EcoBase trophic level (source_data/model_datas.json tl).

## northern-south-china-sea-1970

Matrix provenance & access: live EcoBase hosts timed out, so official deposit #410 was taken from GitHub mirror idocarmel1/GlobalPPREstimation at pinned commit da23a5c29a954cef03003c54f5a140f1ad485950 (group JSON sha256 40f04add766be9f2462e2d7c7ad8840e4a89a7855e3da102b66fd3ec6414718b, matched Stage-2 hash exactly; model_datas.json sha256 4842104a0e82b19cbda7f6e0999d82a3859037eada51eef30c8a7dd2cce67f7d).

## northern-south-china-sea-1970

Trace-weight policy (explicit decision per Stage-2 caveat): all positive weights were KEPT, including all 42 raw cells <0.001 (minimum raw proportion 1.099e-6).

## northern-south-china-sea-1970

Pinnipeds (group 35, omitted in Stage-1 summary and restored by Stage 2) is an odd verbatim source label for this shelf and is disclosed explicitly in the Marine mammals description rather than merged silently or interpreted as a particular seal species.

## northern-south-china-sea-1970

Geography & metadata corrections (Stage-2 verified): metadata geographic_extent = BOX(106.16022050699 17.124546464391, 122.027697564613 27.9101423562622), spanning the whole northern SCS continental shelf from the Beibu/Viet Nam side to the southern Taiwan Strait / southern Fujian — broader than only Hong Kong/Guangdong.

## northern-south-china-sea-1970/phytoplankton

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/benthic-producers

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/zooplankton

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/zooplankton

Omitted without renormalization: 0.00% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 1.0000 of the modelled diet (raw modelled column sum 1.00000).

## northern-south-china-sea-1970/jellyfish

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/jellyfish

Omitted without renormalization: 10.00% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 0.9000 of the modelled diet (raw modelled column sum 1.00000).

## northern-south-china-sea-1970/polychaetes

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/polychaetes

Omitted without renormalization: 0.00% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 1.0000 of the modelled diet (raw modelled column sum 1.00000).

## northern-south-china-sea-1970/echinoderms

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/echinoderms

Omitted without renormalization: 5.90% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 0.9410 of the modelled diet (raw modelled column sum 1.00000).

## northern-south-china-sea-1970/benthic-crustaceans

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/benthic-crustaceans

Omitted without renormalization: 0.00% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 1.0000 of the modelled diet (raw modelled column sum 1.00000).

## northern-south-china-sea-1970/non-cephalopod-molluscs

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/non-cephalopod-molluscs

Omitted without renormalization: 1.00% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 0.9900 of the modelled diet (raw modelled column sum 1.00000).

## northern-south-china-sea-1970/sessile-other-invertebrates

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/sessile-other-invertebrates

Omitted without renormalization: 0.00% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 1.0000 of the modelled diet (raw modelled column sum 1.00000).

## northern-south-china-sea-1970/shrimps

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/shrimps

Omitted without renormalization: 0.00% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 1.0000 of the modelled diet (raw modelled column sum 1.00000).

## northern-south-china-sea-1970/crabs

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/crabs

Omitted without renormalization: 0.00% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 1.0000 of the modelled diet (raw modelled column sum 1.00000).

## northern-south-china-sea-1970/cephalopods

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/cephalopods

Omitted without renormalization: 4.30% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 0.9570 of the modelled diet (raw modelled column sum 0.99999).

## northern-south-china-sea-1970/threadfin-bigeyes-lizardfish

Omitted without renormalization: 2.39% cross-member within-pool predation (prey inside this same merged pool) and 0.33% cannibalism self-loops, so emitted in-web weights sum to 0.9728 of the modelled diet (pool Q-weighted raw column sum 1.00000).

## northern-south-china-sea-1970/hairtail

Omitted without renormalization: 0.37% cross-member within-pool predation (prey inside this same merged pool) and 1.00% cannibalism self-loops, so emitted in-web weights sum to 0.9863 of the modelled diet (pool Q-weighted raw column sum 1.00000).

## northern-south-china-sea-1970/pomfret-melon-seed

Omitted without renormalization: 0.27% cross-member within-pool predation (prey inside this same merged pool) and 0.09% cannibalism self-loops, so emitted in-web weights sum to 0.9964 of the modelled diet (pool Q-weighted raw column sum 1.00000).

## northern-south-china-sea-1970/snappers-groupers

Omitted without renormalization: 0.30% cross-member within-pool predation (prey inside this same merged pool) and 0.06% cannibalism self-loops, so emitted in-web weights sum to 0.9964 of the modelled diet (pool Q-weighted raw column sum 1.00000).

## northern-south-china-sea-1970/croakers

Omitted without renormalization: 1.63% cross-member within-pool predation (prey inside this same merged pool) and 0.00% cannibalism self-loops, so emitted in-web weights sum to 0.9837 of the modelled diet (pool Q-weighted raw column sum 0.99993).

## northern-south-china-sea-1970/demersal-fish

Omitted without renormalization: 1.20% cross-member within-pool predation (prey inside this same merged pool) and 2.18% cannibalism self-loops, so emitted in-web weights sum to 0.9661 of the modelled diet (pool Q-weighted raw column sum 0.99999).

## northern-south-china-sea-1970/benthopelagic-fish

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/benthopelagic-fish

Omitted without renormalization: 0.90% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 0.9913 of the modelled diet (raw modelled column sum 1.00029).

## northern-south-china-sea-1970/pelagic-fish

Omitted without renormalization: 3.83% cross-member within-pool predation (prey inside this same merged pool) and 1.10% cannibalism self-loops, so emitted in-web weights sum to 0.9507 of the modelled diet (pool Q-weighted raw column sum 0.99999).

## northern-south-china-sea-1970/sharks-rays

Omitted without renormalization: 0.00% cross-member within-pool predation (prey inside this same merged pool) and 0.98% cannibalism self-loops, so emitted in-web weights sum to 0.9903 of the modelled diet (pool Q-weighted raw column sum 1.00010).

## northern-south-china-sea-1970/seabirds

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/seabirds

Omitted without renormalization: 0.00% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 0.9999 of the modelled diet (raw modelled column sum 0.99992).

## northern-south-china-sea-1970/marine-mammals

Emitted in-web weights sum to 1.0000 of the modelled diet (raw column sum 1.00000; tiny rounding difference only).

## northern-south-china-sea-1970/sea-turtles

The deposit leaves taxon_descr empty, so no species list is inferred.

## northern-south-china-sea-1970/sea-turtles

Omitted without renormalization: 0.00% cannibalism self-loop (diagonal self-predation is never drawn as a self-loop edge), so emitted in-web weights sum to 1.0000 of the modelled diet (raw modelled column sum 1.00000).

## northern-south-china-sea-1970/detritus

The deposit leaves taxon_descr empty, so no species list is inferred.

## plymouth-rockpool-webs

The links come from the open GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "MBP2", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## portuguese-tide-pools

The links come from the open GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "L3P2", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## rocas-atoll-reef

Matrix & parameters: EcoBase #758 (dissemination_allow=true, redistribution with attribution permitted; official EcoBase XML via GlobalPPREstimation official-dump mirror at commit 7b2989fa2afce05130a198f67901d94c48cf7eec).

## rocas-atoll-reef

Per-model file models/758_758_Rocas_Atoll_(2012).json sha256 84c9545b236e0afdea6beacdb61da3d8fa81f081911d774951dac6ebda875229 verified byte-identical to Stage-2 record; balanced outputs from model_datas.json sha256 4842104a0e82b19cbda7f6e0999d82a3859037eada51eef30c8a7dd2cce67f7d.

## rocas-atoll-reef

Table S1 species-composition metadata quoted in node descriptions was taken from the Stage-2 verified record (which had downloaded and parsed the open ESM docx, sha256 422c8693…) because at Stage 3 (2026-12-27) Springer static-content and link.springer.com returned HTTP 503 Fastly "Backend is unhealthy" (8739-byte error page; retried in headed Chrome and via in-page fetch; Wayback CDX has no capture; Springer Nature figshare search returned 0 matches).

## rocas-atoll-reef

Story numbers (1%, 8% and 44% living standing biomass loss under RCP 2.6–RCP 8.5 by 2100; Siderastrea -61% under RCP 8.5; ~230 km offshore; reserve created 1978 and effectively protected since 1991 with no local fishing/tourism/pollution) are from Capitani et al. (2022) as recorded in verified Stage-2 spec.

## rocas-atoll-reef

Production simulateRemoval cascade sanity (packages/cascade/src/cascade.ts run on this JSON): removing Detritus collapses 9 consumers across waves 1–4 (last collapse wave 4; 10 further severe stresses); removing Digenea simplex collapses Sea chubs (Kyphosus spp.) in wave 1 (loses ~88% of diet from in-web shares normalized over emitted intake); removing Lemon shark releases 12 prey nodes in wave 1 (top-down release, 0 secondary collapses).

## rocas-atoll-reef/sea-birds

Emitted in-web diet weights: Benthic microinvertebrates 10.1%, Benthic macroinvertebrates 7.0%, Jacks (Carangidae) 7.0%, Surgeonfish & parrotfish 5.0%, Cephalopods 5.0%, Cryptobenthic omnivore fish 3.0%, Goatfish, squirrelfish & grunts 2.5% (sum 0.397).

## rocas-atoll-reef/lemon-shark

Emitted in-web diet weights: Surgeonfish & parrotfish 25.1%, Goatfish, squirrelfish & grunts 11.2%, Coney 10.0%, Cryptobenthic omnivore fish 8.0%, Jacks (Carangidae) 6.3%, Cephalopods 5.0%, Sea chubs (Kyphosus spp.) 5.0%, Rocas damselfish 5.0%, Black triggerfish 4.0%, Benthic macroinvertebrates 3.0%, Benthic microinvertebrates 1.0%, Dog snapper 1.0% (sum 0.848).

## rocas-atoll-reef/nurse-shark

Emitted in-web diet weights: Spiny lobsters (Panulirus spp.) 35.2%, Benthic macroinvertebrates 29.4%, Benthic microinvertebrates 14.7%, Cephalopods 9.8%, Goatfish, squirrelfish & grunts 1.1%, Surgeonfish & parrotfish 1.0%, Dog snapper 1.0% (sum 0.922).

## rocas-atoll-reef/dog-snapper

Emitted in-web diet weights: Benthic macroinvertebrates 39.3%, Benthic microinvertebrates 30.8%, Goatfish, squirrelfish & grunts 6.7%, Surgeonfish & parrotfish 4.9%, Cephalopods 3.5%, Rocas damselfish 2.0%, Cryptobenthic omnivore fish 1.0%, Sergeant major 1.0% (sum 0.891).

## rocas-atoll-reef/coney

Emitted in-web diet weights: Benthic macroinvertebrates 35.1%, Benthic microinvertebrates 19.1%, Surgeonfish & parrotfish 11.0%, Cryptobenthic omnivore fish 9.9%, Goatfish, squirrelfish & grunts 5.5%, Rocas damselfish 4.4%, Noronha wrasse 4.0%, Cephalopods 1.1%, Sergeant major 1.0%, Dog snapper 1.0% (sum 0.921).

## rocas-atoll-reef/carangidae

Emitted in-web diet weights: Benthic microinvertebrates 39.8%, Benthic macroinvertebrates 18.9%, Detritus 10.6%, Zooplankton 6.4%, Surgeonfish & parrotfish 5.3%, Cephalopods 4.3%, Sergeant major 1.1%, Goatfish, squirrelfish & grunts 1.1%, Cryptobenthic omnivore fish 1.0%, Noronha wrasse 0.5% (sum 0.890).

## rocas-atoll-reef/surgeonfish-parrotfish

Emitted in-web diet weights: Algal turf 39.4%, Detritus 30.0%, Digenea simplex 20.0%, Benthic microinvertebrates 10.6% (sum 1.000).

## rocas-atoll-reef/stegastes-rocasensis

Emitted in-web diet weights: Algal turf 59.0%, Detritus 28.0%, Digenea simplex 10.0%, Benthic microinvertebrates 3.0% (sum 1.000).

## rocas-atoll-reef/noronha-wrasse

Emitted in-web diet weights: Algal turf 40.0%, Detritus 20.0%, Benthic microinvertebrates 15.0%, Benthic macroinvertebrates 10.0%, Zooplankton 10.0%, Digenea simplex 5.0% (sum 1.000).

## rocas-atoll-reef/sergeant-major

Emitted in-web diet weights: Algal turf 40.0%, Benthic microinvertebrates 20.0%, Zooplankton 20.0%, Detritus 10.0%, Phytoplankton 10.0% (sum 1.000).

## rocas-atoll-reef/black-triggerfish

Emitted in-web diet weights: Algal turf 60.0%, Zooplankton 15.0%, Benthic microinvertebrates 10.0%, Digenea simplex 10.0%, Detritus 5.0% (sum 1.000).

## rocas-atoll-reef/kyphosus-chubs

Emitted in-web diet weights: Digenea simplex 88.0%, Algal turf 10.0%, Benthic microinvertebrates 2.0% (sum 1.000).

## rocas-atoll-reef/goatfish-squirrelfish-grunts

Emitted in-web diet weights: Benthic macroinvertebrates 50.9%, Benthic microinvertebrates 42.4%, Zooplankton 6.7% (sum 1.000).

## rocas-atoll-reef/cryptobenthic-fish

Emitted in-web diet weights: Detritus 44.0%, Benthic microinvertebrates 21.0%, Algal turf 15.0%, Zooplankton 10.0%, Benthic macroinvertebrates 5.0%, Phytoplankton 5.0% (sum 1.000).

## rocas-atoll-reef/sea-turtles

Emitted in-web diet weights: Benthic macroinvertebrates 35.0%, Benthic microinvertebrates 25.0%, Digenea simplex 20.0%, Algal turf 10.0%, Cephalopods 5.0%, Detritus 5.0% (sum 1.000).

## rocas-atoll-reef/cephalopods

Emitted in-web diet weights: Benthic macroinvertebrates 70.0%, Benthic microinvertebrates 30.0% (sum 1.000).

## rocas-atoll-reef/spiny-lobsters

Emitted in-web diet weights: Detritus 45.0%, Benthic microinvertebrates 35.0%, Benthic macroinvertebrates 20.0% (sum 1.000).

## rocas-atoll-reef/benthic-macroinvertebrates

Emitted in-web diet weights: Detritus 65.0%, Benthic microinvertebrates 20.0%, Digenea simplex 10.0% (sum 0.950).

## rocas-atoll-reef/benthic-microinvertebrates

Emitted in-web diet weights: Detritus 89.0%, Algal turf 10.0% (sum 0.990).

## rocas-atoll-reef/star-coral

Emitted in-web diet weights: Detritus 55.0%, Zooplankton 30.0%, Phytoplankton 10.0% (sum 0.950).

## rocas-atoll-reef/zooplankton

In-web diet is phytoplankton (20%) and detritus (30%) after omitting 15% cannibalism and 35% external Import without renormalization — emitted weights sum to 0.50 of total diet.

## rocas-atoll-reef/zooplankton

Emitted in-web diet weights: Detritus 30.0%, Phytoplankton 20.0% (sum 0.500).

## rocas-atoll-reef/phytoplankton

Emitted in-web diet weights: none (sum 0.000).

## rocas-atoll-reef/digenea-simplex

Emitted in-web diet weights: none (sum 0.000).

## rocas-atoll-reef/algal-turf

Emitted in-web diet weights: none (sum 0.000).

## rocas-atoll-reef/detritus

Emitted in-web diet weights: none (sum 0.000).

## ross-sea-shelf-web

As flagged by Stage 2, the source's schematic/Mangal scaffold includes some ecologically unusual lower-zooplankton links (e.g. copepods/meroplankton listed eating pteropods and gelatinous zooplankton, and microzooplankton listed eating the copepod/meroplankton pool); these are retained from the source synthesis rather than silently rewritten and create matrix-inherent trophic-level inversions (3 edges where predator TL < prey TL among the equal-share structural TLs; TLs computed by mean-prey recursion with producers and DOM fixed at 1).

## san-jorge-gulf

Source and license: San Jorge Gulf food web as published by Funes et al. (2022, Scientific Reports 12:10876, CC BY 4.0, https://doi.org/10.1038/s41598-022-14363-y); machine-readable edge list and Supplementary Information openly deposited at GitHub EcoComplex/NetworkGolfoSanJorge (https://github.com/EcoComplex/NetworkGolfoSanJorge) and Zenodo 10.5281/zenodo.6627973 (the repository states no separate data/code license; the article is CC BY 4.0).

## santa-barbara-kelp-forest

Access note (verified 2026-12-19): the Dryad dataset landing page and v2 API manifest (version 114046; 14 CSVs + 4 photo .tgz archives) are publicly readable, but Dryad now returns HTTP 401 / 'You must be logged in to download these files' on all file downloads (/api/v2/files/*/download and /downloads/file_stream/*).

## santa-barbara-kelp-forest

The two required files were therefore obtained from the public GitHub mirror Anna-Nirvana/kelp-web (main branch, data/1_Nodes.csv and data/2_Links.csv), whose byte sizes match the Dryad v9 manifest exactly (1_Nodes.csv = 539,989 bytes, SHA-256 95604960173dd7d4529c3f9e4ecb786ad9f72df4f6de83fdd5092b1ce9ffac36; 2_Links.csv = 2,989,775 bytes, SHA-256 68b8df51a342cb7e77d5767f041df78a1014b5cb717ccc30d249c15cf8634e11).

## santa-barbara-kelp-forest

Following the Stage-2 verified spec and the authors' own inclusion rule ('a few locally extinct or rare species of special conservation or fisheries interest that had a larger historical role'), they are retained so the historical otter -> urchin -> kelp cascade can be explored; each is explicitly flagged in its node description.

## santa-barbara-kelp-forest

BIOME-SATURATION CHECKPOINT NOTE: Verified at Stage 2 when marine had fewer webs; at Stage 3 (2026-12-19) marine has 33 live webs, but all 8 biomes now exceed the ECOSYSTEMS.md §5 threshold ('aim for ≤3 webs per biome until all biomes have ≥2'), and temperate giant-kelp forest is a distinct nearshore foundation-species system not previously represented in the atlas (Prince William Sound is a sub-Arctic fjord Ecopath model; Lough Hyne is an Irish tidal lough; Taputeranga is an exploited New Zealand rocky reef).

## sao-paulo-tide-pool-cgp3

Matrix extracted verbatim from the original iDiv deposit file 283_2_FoodWebDataBase_2018_12_10.csv (as mirrored gzipped in globalbioticinteractions/brose-gateway at pinned commit c89ac44d03decc76d59908d74e2a5ff6d3cd618d — current idata.idiv.de URL 404s as of 2026-12-27) AND independently cross-checked 100% cell-identical against Netzschleuder mirror https://networks.skewed.de/net/gateway_foodwebs (nodes.csv, edges.csv): both sources give the identical 18 'Brasil (SP)' components totaling 352 taxa and 916 links (all rows link.citation = 'Mendonca et al. (2018)', link.methodology = NA/empty, unweighted).

## sao-paulo-tide-pool-cgp3

Per verified Stage-3 rule, NO pools are merged across sites and NO links are borrowed from other pools.

## sao-paulo-tide-pool-cgp3

Cascade sanity (app simulateRemoval logic, equal-share qualitative diets): removing phytoplankton collapses 8 consumers across waves 1–3 (wave 1: 2 collapsed; wave 2: 4 collapsed; wave 3: 2 collapsed) and produces severe stress on further consumers by wave 4; removing zooplankton also cascades multiple waves (4 secondary extinctions).

## sao-paulo-tide-pool-pgubp3

Matrix extracted verbatim from the original iDiv deposit file 283_2_FoodWebDataBase_2018_12_10.csv (as mirrored gzipped in globalbioticinteractions/brose-gateway at pinned commit c89ac44d03decc76d59908d74e2a5ff6d3cd618d — current idata.idiv.de URL 404s as of 2026-12-27) AND independently cross-checked 100% cell-identical against Netzschleuder mirror https://networks.skewed.de/net/gateway_foodwebs (nodes.csv, edges.csv): both sources give the identical 18 'Brasil (SP)' components totaling 352 taxa and 916 links (all rows link.citation = 'Mendonca et al. (2018)', link.methodology = NA/empty, unweighted).

## sao-paulo-tide-pool-pgubp3

Per verified Stage-3 rule, NO pools are merged across sites and NO links are borrowed from other pools.

## sao-paulo-tide-pool-pgubp3

Cascade sanity (app simulateRemoval, equal-share qualitative diets): removing phytoplankton collapses 6 consumers over 3 waves (Zooplankton in wave 1; copepods, Isognomon bicolor, Petaloconchus and Polychaetes in wave 2; Stramonita haemastoma in wave 3), while removing zooplankton collapses 4 nodes in 2 waves (Isognomon bicolor, Petaloconchus and Polychaeta in wave 1; Stramonita haemastoma in wave 2) and severely stresses copepods.

## st-lawrence-tide-pool-pp2i3

Single-pool scope per Stage-2 verified spec: pool PP2I3 ONLY (site A = Pointe-au-Père, GATEWAy prefix PP2; paper site coordinates 48°29′33.0″N 68°29′33.0″W = 48.4925, -68.4925).

## st-lawrence-tide-pool-pp2i3

Paper Methods states pool webs were compiled based on published diet information for each taxon (open S1 Text bibliography), with taxa field-sampled in each pool but feeding links literature-compiled across species diets rather than measured as pool-specific gut-content fractions — hence provenance composite per verified Stage-2/house precedent (same badge as Ceará GJBP1 and Herschel GATEWAy webs).

## st-lawrence-tide-pool-pp2i3

Source bundle checksums: gateway_foodwebs.csv.zip sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba, 1,274,012 B (19,212 node rows, 222,151 edge rows across 290 webs — exact match to house GATEWAy verification).

## st-lawrence-tide-pool-pp2i3/mytilus-sp

Curator structural trophic level (unrounded 2.5000, emitted as 2.50): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/phytoplankton

Curator structural trophic level (unrounded 1.0000, emitted as 1.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/zooplankton

Curator structural trophic level (unrounded 2.0000, emitted as 2.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/polychaeta

Curator structural trophic level (unrounded 2.4746, emitted as 2.47): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/alitta-virens

Curator structural trophic level (unrounded 2.2765, emitted as 2.28): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/hediste-diversicolor

Curator structural trophic level (unrounded 2.2070, emitted as 2.21): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/eteone-sp

Curator structural trophic level (unrounded 3.1612, emitted as 3.16): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/oligochaeta

Curator structural trophic level (unrounded 3.0000, emitted as 3.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/gammarus-oceanicus

Curator structural trophic level (unrounded 2.1111, emitted as 2.11): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/aulactinia-stella

Curator structural trophic level (unrounded 3.0000, emitted as 3.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/monostroma-grevillei

Curator structural trophic level (unrounded 1.0000, emitted as 1.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/littorina-obtusata

Curator structural trophic level (unrounded 2.0000, emitted as 2.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/littorina-saxatilis

Curator structural trophic level (unrounded 2.0000, emitted as 2.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/testudinalia-testudinalis

Curator structural trophic level (unrounded 2.0000, emitted as 2.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/nematoda

Curator structural trophic level (unrounded 2.0000, emitted as 2.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/dictyosiphon-foeniculaceus

Curator structural trophic level (unrounded 1.0000, emitted as 1.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/fucus

Curator structural trophic level (unrounded 1.0000, emitted as 1.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/petalonia-fascia

Curator structural trophic level (unrounded 1.0000, emitted as 1.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/chordaria-flagelliformis

Curator structural trophic level (unrounded 1.0000, emitted as 1.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/ralfsia-verrucosa

Curator structural trophic level (unrounded 1.0000, emitted as 1.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/coilodesme-bulligera

Curator structural trophic level (unrounded 1.0000, emitted as 1.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/clathromorphum-circumscriptum

Curator structural trophic level (unrounded 1.0000, emitted as 1.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## st-lawrence-tide-pool-pp2i3/diatomophyceae

Curator structural trophic level (unrounded 1.0000, emitted as 1.00): prey-averaged linear solution TL_i = 1 + mean(TL of non-self prey) on the binary graph with primary producers fixed at TL 1.00 (not a study-reported node TL).

## taputeranga-reef

Open author/institutional mirror PDF hosted on ISIMIP (https://www.isimip.org/media/impact_model_attachments/710-Eddy_et_al._2014_Ecological_Modelling.pdf, verified HTTP 200); DOI https://doi.org/10.1016/j.ecolmodel.2013.12.006.

## taputeranga-reef

Research file §Tier 1 stated an explicit caveat: 'choose one parameterisation (Te Tapuwae original vs Taputeranga variant) and cite accordingly; the two are sibling models of the same 22-group structure', and Stage-2 verified/australia-oceania.md explicitly sanctioned 'Eddy tables are the open route' ('Pick one parameterisation per Stage 1's caveat').

## taputeranga-reef

Why pre-MR (Table 2) rather than historical (Table 3): Stage-2 lists Table 2 (pre-MR 2008) first and pre-MR represents the 24-group reef immediately before Taputeranga MR establishment (designated August 2008, §2.1), with the lobster/kina/predator structure of the exploited modern baseline; Table 3 (1940s) is an alternative historical snapshot and was not mixed in.

## tasmanian-seamounts

Provenance, attribution and Stage-3 access route.

## tasmanian-seamounts

Source is ONE balanced Ecopath model (Bulman, Butler & Condie 2002 agency report; EcoBase model #407, model_year 1992, model_period 4 = 1992–1996 per Stage-2 live card, area 370 km², depth 1000–2000 m, currency_units=WetWeight; report cited by the grey-literature citability precedent of shipped east-bass-strait and north-west-shelf).

## tasmanian-seamounts

Matrix access (closing Stage-2/Stage-3 gate).

## tasmanian-seamounts

Verified spec verified/aus-tasmania-alps.md confirmed EcoBase #407 card (25 groups, 1 fleet) but left the diet matrix unopened; the card offered no download button and the legacy soap-client URL returned 'File not found' (Stage 2 omitted the /webser/ path segment used by the official web service).

## tasmanian-seamounts

At Stage 3 on 2026-12-26 the correct official endpoints (https://sirs.agrocampus-ouest.fr/EcoBase/php/webser/soap-client.php?no_model=407 and https://ecobase.ecopath.org/php/soap-client.php?no_model=407) timed out on TCP connect, and ecobase.ecopath.org (194.167.76.139:443) also timed out from three external check-host.net probes (Stockholm, Istanbul, Kyiv) and from a remote fetch service — i.e. a live-host/server outage, not a paywall or permission denial.

## tasmanian-seamounts

Official SOAP XML responses (parsed to JSON via xmltodict by the documented scraper in that repo's fetch_models_data.ipynb) were therefore obtained from the public GitHub mirror idocarmel1/GlobalPPREstimation at pinned commit 7b2989fa2afce05130a198f67901d94c48cf7eec — the exact mirror and commit already used for shipped port-phillip-bay, aleutian-islands-1963 and moreton-bay.

## tasmanian-seamounts

Files and SHA-256 checksums: common_reference_data/ecobase/models/407_407_Tasmanian_Seamounts_Marine_Reserve_(1992).json (55,717 bytes, sha256 42f165e259cb1d884004e2fddf0d2ccbacee8d7809cd95d383af213e422a953f; parsed object verified == entry '407' of common_reference_data/ecobase/source_data/model_diet_datas.json, sha256 0291588b98c858fcab00a3e2e8acfb3f015ce0685514e40fc6238831fc849b3b), balanced output parameters/TLs from source_data/model_datas.json (2,517,977 bytes, sha256 4842104a0e82b19cbda7f6e0999d82a3859037eada51eef30c8a7dd2cce67f7d), metadata from source_data/model_metadatas.json (sha256 d4565656be940d04acbf539c0fb92a90916bb6e99d0735eea5c114980347a06d).

## tasmanian-seamounts

This also closes Stage 1's unverified '114 links' note: the XML matrix has exactly 114 positive proportion cells = 110 off-diagonal feeding links + 4 diagonal cannibalism cells.

## tasmanian-seamounts

Every node has kind='functional-group' (including group 6 Roughy, displayed as Orange roughy because Stage 1, the companion Bulman thesis and the seamount fishery literature identify the roughy compartment as orange roughy — kept kind='functional-group' as in the shipped Chatham Rise web because the group's XML taxon_descr species list is empty).

## tasmanian-seamounts

External Import shares are disclosed per node, and in cascade mode the app's simulateRemoval normalizes each consumer's losses over its documented in-web intake.

## tasmanian-seamounts

Production simulateRemoval checks: removing Detritus collapses 4 nodes (corals, epibenthos and infauna in wave 1; benthic fishes in wave 2) across a 3-wave ripple; removing Zooplankton collapses 5 nodes (deep and shallow migratory small fishes in wave 1; large squid, non-migratory small fishes and small squid in wave 2) across 3 waves, leaving orange roughy, warty oreo, tunas and pelagic sharks severely stressed in wave 3.

## tasmanian-seamounts/pelagic-sharks

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/tunas-billfishes

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/demersal-sharks

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/scavengers

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/alepocephalids

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/orange-roughy

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/warty-oreo

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/other-oreos

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/large-pelagic-fishes

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/benthopelagic-fishes

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/benthic-fishes

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/shallow-migratory-small-fishes

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/deep-migratory-small-fishes

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/non-migratory-small-fishes

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/large-squid

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/small-squid

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/epibenthos

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/infauna

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/megabenthos

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/corals

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/gelatinous-zooplankton

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/pelagic-crustaceans

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/zooplankton

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/phytoplankton

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-seamounts/detritus

EcoBase's taxon_descr field is empty for this group, so no finer species split or unverified species list is asserted.

## tasmanian-waters

Matrix access (closing Stage-2/Stage-3 gate).

## tasmanian-waters

At Stage 3 (2026-12-26) the EcoBase host was unreachable from this machine (same global outage recorded for seamounts and port-phillip-bay that day; dissemination_allow=true in model_metadatas.json, so this is server unavailability, not a paywall).

## tasmanian-waters

The official EcoBase SOAP-derived model file was therefore obtained verbatim from the public GitHub mirror idocarmel1/GlobalPPREstimation at pinned commit 7b2989fa2afce05130a198f67901d94c48cf7eec (the exact mirror and commit already used for shipped port-phillip-bay, tasmanian-seamounts and moreton-bay): common_reference_data/ecobase/models/703_703_Tasmanian_waters_(1993).json (118,010 bytes, sha256 6318f33da8d00b67852c23a7d8e853e09bb93a7dd6984375dc08a4d6999c2414).

## tasmanian-waters

Verified byte-object identical to entry '703' of source_data/model_diet_datas.json (sha256 0291588b98c858fcab00a3e2e8acfb3f015ce0685514e40fc6238831fc849b3b).

## tasmanian-waters

Balanced output trophic levels and parameters from source_data/model_datas.json (sha256 4842104a0e82b19cbda7f6e0999d82a3859037eada51eef30c8a7dd2cce67f7d), metadata from source_data/model_metadatas.json (sha256 d4565656be940d04acbf539c0fb92a90916bb6e99d0735eea5c114980347a06d).

## tasmanian-waters

Group memberships and independent cross-checks come from the openly downloadable author's personal copy of Watson et al. (2013) at http://www.ecomarres.com/downloads/CERF.pdf (Tables 1, 2 and 4 and §§2.1-2.4 read directly via pdftotext -layout).

## tasmanian-waters

Group alignment and source cross-checks (closing Stage 1's '334 links').

## tasmanian-waters

The XML contains exactly 334 positive proportion cells = 321 off-diagonal feeding links + 13 diagonal cannibalism self-loops, confirming Stage 1's '334 links' figure (27 zero-proportion placeholder cells also sit in XML diet lists and are ignored).

## tasmanian-waters

Note that the app's cascade engine (simulateRemoval) normalizes each consumer's documented in-web weights over their drawn sum when computing percentage food loss.

## tasmanian-waters

Production simulateRemoval checks (all weights in-web, normalized per consumer over drawn in-web weights): removing Phytoplankton collapses 8 nodes — Gelatinous & large zooplankton and Meso- & small zooplankton in wave 1; Coastal schooling pelagic fishes, Oceanic planktivores & mesopelagics, Piscivorous fishes, Small pelagic fishes and Small reef & benthic teleosts in wave 2; Seabirds & penguins in wave 3 — with 4 nodes severely stressed (Benthic filter feeders and Cephalopods in wave 2; Shelf & slope demersal fishes and Pelagic sharks in wave 3) and ripple effects extending to wave 4.

## tasmanian-waters/detritus

Source compartment(s) at exact model resolution: #46 "Discards" (fishery discards (XML group 46 "Discards"; not listed in Table 2, which omits the discards compartment)); #47 "Detritus" (detritus (Table 2 row No. 46 "Detritus"; XML group_seq 47)).

## torch-bay-intertidal-web

Empirical web from Mangal network 1486 (name paine_19630601_1486, dataset 111 'paine', reference 110), machine-readable mirror of Paine, R.T. (1980) 'Food Webs: Linkage, Interaction Strength and Community Infrastructure', Journal of Animal Ecology 49(3): 666–685 (DOI 10.2307/4220; Crossref/Mangal print first page 666, some printings/citations list first page 667 — discrepancy noted in source records, page range per Stage-2 verified correction).

## torch-bay-intertidal-web

Paper closed access (OpenAlex / publisher closed); matrix pulled live from Mangal v2 API.

## weddell-sea

Rebuilt from the Weddell Sea component of GATEWAy v1.0, the open CC BY 4.0 copy of Jacob et al. (2011), using gateway_foodwebs.csv.zip SHA-256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba.

## west-hawaii-reefs

Verified-location / matrix-access note (Stage 3, 2026-12-19): the verified spec named Dryad 10.5061/dryad.4sh45 (EcopathInputData.xlsx, Table 2 diet matrix).

## west-hawaii-reefs

Dryad now requires an account login for ALL file downloads: API file and version-ZIP endpoints return HTTP 401 {'error':'Unauthorized, must have current bearer token'}, and clicking file links in a real Chrome browser redirects to /sessions/choose_login ('You must be logged in to download files').

## western-aleutians-otter-web

Paper closed access (OpenAlex); matrix obtained live from Mangal v2 API (15/26 counts verified).

## western-antarctic-peninsula

Matrix facts verified at build: 35 groups, 31 consumer compartments whose raw positive diet shares sum to 1.0000 (max deviation 1e-5), 164 positive diet-fraction cells (the deposit also holds 27 zero-proportion placeholder entries, 191 total <diet> entries — correcting Stage 2's "191 non-zero" count; Stage 1's 164 link count is exact), zero self-loops and zero external diet imports (diet_imp=0 everywhere).

## western-bering-sea

Edge weights are the diet fractions printed in Appendix Table B5 (pp. 65-66), transcribed cell-by-cell from the open NOAA PDF by exact text coordinates and checked against rendered page images: all 32 predator columns reconcile to exactly 1.000 against the printed Sum row (the continuation page's prey row numbers are misprinted shifted by one, e.g. Shrimp printed as 21 instead of 22; rows were matched by prey label and verified against the 48-group Table B6, where every shared non-basin-adjusted cell matches).

## bialowieza-seasonal-vertebrate-web

PROVENANCE & SCOPE: Provenance is 'composite' per Stage-2 verified spec (implemented/verified/poland.md): a multi-study 1985–1996 empirical diet synthesis from Jędrzejewska & Jędrzejewski (1998) whose topology was intersected with Saavedra et al. (2016) by Sauve & Barraquand (2020) and then normalized/redistributed by the authors' code — not one field campaign and not local kill-rate observations for each link.

## bialowieza-seasonal-vertebrate-web

Human-checkpoint gates from verified/poland.md are treated as approved by the user's explicit Stage-3 implementation command (house precedent bylot-island-tundra and azerbaijan-tetrapod-mosaic): (a) an honestly labelled 2-level vertebrate predator–prey subweb (precedent culbin-sands-lagoon) and (b) post-sweep terrestrial-forest saturation exception (5 live terrestrial-forest webs before this one vs ≤3 heuristic in ECOSYSTEMS.md §5; none of the 5 is a vertebrate predator–prey web, and Poland had 0 live webs).

## bialowieza-seasonal-vertebrate-web

SINGLE SEASON (SUMMER): Summer and winter are NEVER unioned, per Stage-2 gate 2.

## bialowieza-seasonal-vertebrate-web

Counts reconciled from bytes: PredPref.csv has 501 rows = 498 active rows (>0 share in ≥1 season) + 3 all-zero rows (Muscicapa_striata→Martes_martes and Porzana_porzana→Mustela_vison, prey with 0 share from every predator and absent from the 145-node active table; plus Turdus_philomelos→Nyctereutes_procyonoides, prey still active via 11 other predators).

## bialowieza-seasonal-vertebrate-web

Stage-2 cross-check: on these exact pools the annual summer∪winter union has 82 edges (and 78 on the 22-node subset omitting carrion/earthworms/Hymenoptera), matching verified/poland.md's 82/78 union figures; our summer-only slice is 69 (22-node summer would be 65).

## bialowieza-seasonal-vertebrate-web

All Stage-2 diet benchmarks reproduce exactly (wolf 96.66%, lynx 97.51% ungulates, fox 57.32/24.15/15.37%, small mustelids 88.38%, owls 53.22% summer, badger 77.14% earthworms).

## bialowieza-seasonal-vertebrate-web

Archive integrity: GitHub tag v1.1 zipball MD5 122a7d78e9e20d1a18469cecc0a1b552 matches the Zenodo-listed SeasonalFoodWeb-v1.1.zip MD5 exactly (HTTP 200 download).

## bialowieza-seasonal-vertebrate-web

simulateRemoval uses edge weights only and is completely unaffected by trophicLevel.

## bialowieza-seasonal-vertebrate-web

CASCADE SANITY & LIMITS: All cascade statements in descriptions were generated directly from the production simulateRemoval engine on these 25 nodes and 69 weights (thresholds <30% stressed, 30–70% severe, >70% collapsed; all edges weighted so diet shares sum to ~1 and normalize to 1).

## bialowieza-seasonal-vertebrate-web

LICENSES & ATTRIBUTION: GitHub tag v1.1 LICENSE is GPL-3.0 (repository code); Zenodo record metadata lists 'other-open'.

## bialowieza-seasonal-vertebrate-web/wolf

Monograph diet source (Jędrzejewska & Jędrzejewski 1998): Table 4.8 (Table4-8.csv).

## bialowieza-seasonal-vertebrate-web/wolf

Monograph Table 3.3 (PredPostBreedingBiomass.csv) reports post-breeding density 0.27 individuals/10 km² and biomass 8 g/ha (= 8 kg per 10 km², juveniles counted at half adult mass).

## bialowieza-seasonal-vertebrate-web/lynx

Monograph diet source (Jędrzejewska & Jędrzejewski 1998): Table 4.3 (Table4-3.csv).

## bialowieza-seasonal-vertebrate-web/lynx

Monograph Table 3.3 (PredPostBreedingBiomass.csv) reports post-breeding density 0.5 individuals/10 km² and biomass 8.46 g/ha (= 8.46 kg per 10 km², juveniles counted at half adult mass).

## bialowieza-seasonal-vertebrate-web/red-fox

Monograph diet source (Jędrzejewska & Jędrzejewski 1998): Table 4.11 (Table4-11.csv).

## bialowieza-seasonal-vertebrate-web/red-fox

Monograph Table 3.3 (PredPostBreedingBiomass.csv) reports post-breeding density 2.14 individuals/10 km² and biomass 9.49 g/ha (= 9.49 kg per 10 km², juveniles counted at half adult mass).

## bialowieza-seasonal-vertebrate-web/raccoon-dog

Taxonomy note: Table5-1.csv misfiles raccoon dog under 'Mustelidae'; it is a canid (Canidae), kept here as its own single-species node exactly as the verified spec directs without changing any diet number.

## bialowieza-seasonal-vertebrate-web/raccoon-dog

Monograph diet source (Jędrzejewska & Jędrzejewski 1998): Table 4.14 (Table4-14.csv).

## bialowieza-seasonal-vertebrate-web/raccoon-dog

Monograph Table 3.3 (PredPostBreedingBiomass.csv) reports post-breeding density 6.81 individuals/10 km² and biomass 25.13 g/ha (= 25.13 kg per 10 km², juveniles counted at half adult mass).

## bialowieza-seasonal-vertebrate-web/small-mustelids

Monograph diet sources: Tables 4.19 (stoat, Table4-19.csv) and 4.21 (weasel, Table4-21.csv) (Jędrzejewska & Jędrzejewski 1998).

## bialowieza-seasonal-vertebrate-web/small-mustelids

Summing monograph Table 3.3 values (PredPostBreedingBiomass.csv) across its 2 species gives post-breeding density 55.38 individuals/10 km² and biomass 4.48 g/ha (= kg per 10 km², juveniles at half adult mass; sums are curator additions of reported species values).

## bialowieza-seasonal-vertebrate-web/medium-mustelids

Monograph diet sources: Tables 4.17 (pine marten, Table4-17.csv), 4.23 (polecat, Table4-23.csv) and 4.27 (American mink, Table4-27.csv) (Jędrzejewska & Jędrzejewski 1998).

## bialowieza-seasonal-vertebrate-web/medium-mustelids

Summing monograph Table 3.3 values (PredPostBreedingBiomass.csv) across its 3 species gives post-breeding density 27.21 individuals/10 km² and biomass 23.91 g/ha (= kg per 10 km², juveniles at half adult mass; sums are curator additions of reported species values).

## bialowieza-seasonal-vertebrate-web/otter

Monograph diet source (Jędrzejewska & Jędrzejewski 1998): Table 4.25 (Table4-25.csv).

## bialowieza-seasonal-vertebrate-web/otter

Monograph Table 3.3 (PredPostBreedingBiomass.csv) reports post-breeding density 0.31 individuals/10 km² and biomass 1.47 g/ha (= 1.47 kg per 10 km², juveniles counted at half adult mass).

## bialowieza-seasonal-vertebrate-web/badger

Monograph diet source (Jędrzejewska & Jędrzejewski 1998): Table 4.15 (Table4-15.csv).

## bialowieza-seasonal-vertebrate-web/badger

Monograph Table 3.3 (PredPostBreedingBiomass.csv) reports post-breeding density 0.5 individuals/10 km² and biomass 5.68 g/ha (= 5.68 kg per 10 km², juveniles counted at half adult mass).

## bialowieza-seasonal-vertebrate-web/diurnal-raptors

Pooling blends contrasting niches, disclosed per species (unmerged modeled summer shares): goshawk 65.0% passerines/unidentified birds, sparrowhawk 84.3% passerines, hobby 96.6% birds by biomass (beetles are 41.7% of hobby occurrences but only ~1.0% of biomass in Table4-40.csv), buzzard 39.4% shrews/moles/hedgehogs (raw mole alone 32.4% in Table 4.32), and honey buzzard 94.8% Hymenoptera wasp nests (diluted in the merged pool, see Hymenoptera node).

## bialowieza-seasonal-vertebrate-web/diurnal-raptors

Monograph diet source (Jędrzejewska & Jędrzejewski 1998): Tables 4.30 (goshawk), 4.31 (sparrowhawk), 4.32 (buzzard), 4.35 (lesser spotted eagle), 4.40 (hobby) and p. 268 (honey buzzard, p268.csv).

## bialowieza-seasonal-vertebrate-web/diurnal-raptors

Summing monograph Table 3.3 values (PredPostBreedingBiomass.csv) across its 6 species gives post-breeding density 33.71 individuals/10 km² and biomass 25.47 g/ha (= kg per 10 km², juveniles at half adult mass; sums are curator additions of reported species values).

## bialowieza-seasonal-vertebrate-web/owls

Summing monograph Table 3.3 values (PredPostBreedingBiomass.csv) across its 4 species gives post-breeding density 34.75 individuals/10 km² and biomass 15.34 g/ha (= kg per 10 km², juveniles at half adult mass; sums are curator additions of reported species values).

## bialowieza-seasonal-vertebrate-web/ungulates

Bison disclosure: in the monograph's own wolf summer table (Table4-8.csv), European bison has 0% summer occurrence and 0% summer biomass share (1.8% in winter), so bison contributes NO summer edge; summer ungulate links come from red deer, roe deer and wild boar (bison's wolf link is winter-only and this web never unions winter with summer).

## bialowieza-seasonal-vertebrate-web/bats

Source body mass for this compartment is 14 g in SpDensBiomass.csv (InitDensity_Nha 0.02 N/ha).

## bialowieza-seasonal-vertebrate-web/hymenoptera

Filter disclosure: Hymenoptera is a constant resource in the authors' script and links below 10% were dropped — small raw summer Hymenoptera shares for marten (0.6%), badger (0.2%) and raccoon dog (0.11%) were removed, leaving ONLY the honey buzzard link in PredPref.csv.

## chaco-serrano-fragmentation

Single-transect empirical food web from Cagnolo, Bernaschini, Salvo & Valladares (2023), Journal of Animal Ecology 92(10):2067-2077 (doi:10.1111/1365-2656.13998), built from the study's CC0 Dryad deposit 10.5061/dryad.1g1jwsv2n (raw_interaction_data.csv, SHA-256 c021a9770e7ca84eefdd9908ce62a5dde8a76f7abcdee8a4d9c88ca027ef0e28; food_web_data.csv, 7c416fdcfd01f9137c753eb2e2a28fc4774103c7ccdf899156e670f969e1caeb) keyed to Table S1 of the paper's Supporting Information (jane13998-sup-0001-Supinfo.docx, 638,506 bytes).

## chaco-serrano-fragmentation

CODE KEY & RICHNESS RECONCILIATION (Stage-3 gates): Table S1 lists 500 species (113 plants rows 1-113, 136 leaf miners rows 114-249, 251 parasitoids rows 250-500) sorted alphabetically within trophic level (retaining the legacy sort slot of 'Acacia praecox' at row 2, now Senegalia praecox); 1-based row number equals resource_species_code / consumer_species_code, confirmed biologically by specialist links in the raw data (e.g. Calycomiza eupatorivora -> Eupatorium hookerianum; Acrocercops leucographa -> Chenopodium album; Cerodontha sp.

## duke-forest-rotting-log-webs

The links come from web 183 of the open GlobalWeb database (https://github.com/globalbioticinteractions/globalwebdb).

## gearagh-forest-floor

The links come from the open GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "Gearagh", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## nepenthes-albomarginata-web

The single extra Mangal link — Misumenops nepenthicola eating Lestodiplosis syringopais (giving the spider 9 prey rather than 8) — is NOT drawn in Luczkovich Fig. 3; it is retained per the Stage-2 verified spec's Mangal-1449 matrix and the spider's 9-prey count, and flagged here for human review.

## trelease-woods-bird-web

The links come from web 59 of the open GlobalWeb database (https://github.com/globalbioticinteractions/globalwebdb).

## bylot-island-tundra

Edges and weights are verbatim from Table A2 Panel A (lemming PEAK phase diet matrix, proportion of diet by biomass) in Ecological Archives E093-148-A1, appendix-A.htm (CC0 1.0, Wiley figshare doi:10.6084/m9.figshare.3553761.v1, 439,183 B, MD5 verified 647f8e9f7eb7e0f09a6b46e6802b3dd7).

## herschel-island-tundra

Obtained 2026-12-27 from Netzschleuder https://networks.skewed.de/net/gateway_foodwebs/files/gateway_foodwebs.csv.zip (gateway_foodwebs.csv.zip = 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba; byte-identical size and re-parsed counts to Stage 2 verification on 2026-12-24).

## herschel-island-tundra

Following verified Stage-2 guidance and house GATEWAy precedent (e.g. ceara-tide-pool-gjbp1, st-lawrence-tide-pool-webs), provenance is 'composite' (curated literature-synthesized guild web) rather than a single directly measured field matrix.

## high-himalaya-aeolian

The printed web figure inside the paywalled Scientific American article was not obtainable (JSTOR bot-walled; the Joel Cohen laboratory deposit at digitalcommons.rockefeller.edu returns HTTP 403; no archive capture), so the links were reconciled link-by-link against Swan's own published prose account of the same fieldwork (Himalayan Journal 46, 'The Highest Life') and against the GloBI DOI mirror - the aeolian pathway (debris → fungi → springtails/anthomyiid flies → spider; glacier flea on detritus and pollen) is confirmed verbatim in Swan's HJ text.

## nenets-tundra

Its links are openly redistributed in the GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "Nenetsky", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## yamal-tundra-web

Its links are openly redistributed in the GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "Yamal", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## zackenberg-arctic-web

The links are its Table S1, "Matrix of trophic interactions" (ece30005-3842-sd1.xlsx, 21,443 bytes), with names from its Table 1.

## baia-da-onca

Every text run was extracted programmatically from EMF EMR_EXTTEXTOUTW records (exact UTF-16 strings and bounding boxes, no OCR) and assigned to its predator column by exact right-edge coordinate (xmax) equality with header numbers; all 37 printed SOMA cells equal 1 and each column's parsed diet plus Import row sums to 0.999–1.000 (rounding).

## baia-da-onca/zooplankton

Edge weights are verbatim Table A1 column 5 diet fractions (no renormalization); emitted in-web weights sum to 1.0000, with 0.0000 on the excluded external Import row.

## baia-da-onca/aquatic-insects

Edge weights are verbatim Table A1 column 6 diet fractions (no renormalization); emitted in-web weights sum to 0.6000, with 0.4000 on the excluded external Import row.

## baia-da-onca/terrestrial-insects

Edge weights are verbatim Table A1 column 7 diet fractions (no renormalization); emitted in-web weights sum to 0.2000, with 0.8000 on the excluded external Import row.

## baia-da-onca/schizodon-borellii

Edge weights are verbatim Table A1 column 8 diet fractions (no renormalization); emitted in-web weights sum to 0.1000, with 0.9000 on the excluded external Import row.

## baia-da-onca/hypophthalmus-edentatus

Edge weights are verbatim Table A1 column 25 diet fractions (no renormalization); emitted in-web weights sum to 0.9500, with 0.0500 on the excluded external Import row.

## baia-da-onca/tetragonopterus-argenteus

Edge weights are verbatim Table A1 column 10 diet fractions (no renormalization); emitted in-web weights sum to 0.9700, with 0.0300 on the excluded external Import row.

## baia-da-onca/trachydoras-paraguayensis

Edge weights are verbatim Table A1 column 27 diet fractions (no renormalization); emitted in-web weights sum to 0.9710, with 0.0290 on the excluded external Import row.

## baia-da-onca/roeboides-spp

Edge weights are verbatim Table A1 column 33 diet fractions (no renormalization); emitted in-web weights sum to 0.8500, with 0.1500 on the excluded external Import row.

## baia-da-onca/pseudoplatystoma-reticulatum

Edge weights are verbatim Table A1 column 12 diet fractions (no renormalization); emitted in-web weights sum to 0.9200, with 0.0800 on the excluded external Import row.

## baia-da-onca/pseudoplatystoma-corruscans

Edge weights are verbatim Table A1 column 16 diet fractions (no renormalization); emitted in-web weights sum to 0.8100, with 0.1900 on the excluded external Import row.

## baia-da-onca/hoplias-malabaricus

Edge weights are verbatim Table A1 column 28 diet fractions (no renormalization); emitted in-web weights sum to 0.8190, with 0.1800 on the excluded external Import row.

## baia-da-onca/piranhas-serrasalmus

Edge weights are verbatim Table A1 column 29 diet fractions (no renormalization); emitted in-web weights sum to 0.7440, with 0.2550 on the excluded external Import row.

## baia-da-onca/birds

Edge weights are verbatim Table A1 column 4 diet fractions (no renormalization); emitted in-web weights sum to 1.0000, with 0.0000 on the excluded external Import row.

## baia-da-onca/caimans

Edge weights are verbatim Table A1 column 3 diet fractions (no renormalization); emitted in-web weights sum to 1.0000, with 0.0000 on the excluded external Import row.

## baia-da-onca/mammals

Edge weights are verbatim Table A1 column 2 diet fractions (no renormalization); emitted in-web weights sum to 1.0000, with 0.0000 on the excluded external Import row.

## culbin-sands-lagoon

72(2) — note the 2008 companion benthos paper is in Scientia Marina, correcting the ECSS attribution suggested at Stage 2).

## cypress-wetland

Flow structure and all edge weights derive from the 'cypwet' (wet season) carbon-flow network of Ulanowicz, Bondavalli & Egnotovich (1997, USGS Biological Resources Division report UMCES CBL 97-075), retrieved from the igraphdata R package (CC BY-SA 4.0) CRAN mirror at github.com/cran/igraphdata, file data/foodwebs.rda; the dry-season variant ('cypdry') exists but is not encoded here.

## florida-keys-mangrove-island-webs

The links come from the open GATEWAy v1.0 food web database (https://doi.org/10.25829/idiv.283-3-756, CC BY 4.0), food web "FloridaIslandE2", taken from the Netzschleuder copy (gateway_foodwebs.csv.zip, 1,274,012 bytes, sha256 f99d6239b92a3e3d7e11b7665c2f23029da3cb39e59b923f265947fbafb826ba).

## grand-caricaie-cladietum-control

Primary matrix source and GATEWAy cross-check: GATEWAy v1.0 / Netzschleuder `gateway_foodwebs` contains only consumer nodes for these 8 webs (all 11,497 Grande Cariçaie edges cite 'Cattin Blandenier (2004)'), so the basal plants, mosses and litter were taken from the openly downloadable thesis PDF itself (2,606,916 bytes), Appendix 3.4 matrix pages 81–84 of Chapter III together with the species list (Appendix 3.1, codes 1–460) and dry biomass densities (Appendix 3.3).

## grand-caricaie-cladietum-control

Matrix orientation and exact integrity check: geometric bbox parsing of all four CC1 matrix pages (rows = resource/prey, columns = consumer; verified because no consumer column has links into basal rows and basal rows only link to consumer columns) recovers exactly 166 rows, 166 columns and 2,082 ones — identical to Table 1 of Chapter III (S* = 166, L* = 2,082 for CC1).

## grand-caricaie-cladietum-control

Cascade figures quoted in node descriptions come from production simulateRemoval (DEFAULT_CASCADE_THRESHOLDS severe=0.3, collapsed=0.7; qualitative-only diets split equally across incoming links) on this exact 25-node graph.

## hwange-plankton-metaweb

Stage-3 reconciliation, applied before aggregation to 20 nodes: (1) the deposit's duplicate entries were merged by union - Eudiaptomus gracilis appears twice as prey (15 predators + 1 all-zero row) and Trichotria tetractis appears twice as prey (59 and 20 predators, the second set a subset of the first) and twice as predator (0 and 21 prey); (2) four diagonal self-loops (Dinobryon setularia, Megacyclops viridis, Trichotria tetractis, Tropocyclops tenellis) were omitted as printed non-edges; (3) 20 links between different species became within-pool after aggregation and were dropped; (4) the deposit's misspellings were corrected to the spellings printed in the 2020 paper (Spyrogira -> Spirogyra, Maetacyclops -> Mesocyclops, Staurastarum/Staurastaram/Staurastram -> Staurastrum, Chyrodidae -> Chydoridae, Tetraedron assymetricum/limnetica -> asymmetricum/limneticum); (5) Cymbella sp., present only as an all-zero column (never preyed upon), contributes no links; (6) the single Bacteria -> PomDom cell is retained as decomposition.

## laramie-basin-saline-wetlands

Human-review flag: the predatory-insect layer is model-derived (the balbina 'modeled links' concern) - approved here under the composite+model-disclosure precedent (cf. san-jorge-gulf, namib-fog-oasis) rather than the empirical badge; every fraction above is nonetheless traceable to Appendix Table A1.

## los-monegros-salt-lakes

Figure 4B also supplies which also supplies the taxonomy normalization for Mangal's literal node names: 'Arctodisptomus' -> Arctodiaptomus salinus; 'Candela' -> Candelacypris aragonica (an ostracod, also called Prionocypris aragonica — NOT Candona as Stage 2 speculated); 'nematods' -> Nematoda; 'Fabrea' -> Fabrea salina; 'Hexarthra' -> Hexarthra fennica; 'Cletocamptus' -> Cletocamptus retrogressus; 'Branchinectella' -> Branchinectella media; 'Agabus' -> Agabus nebulosus; 'Moina' kept at genus level (no epithet printed); 'Diptera' (Table 1) labeled 'Scatella' in Fig. 4B; 'algae' pooled by the source across diatoms, green algae and cyanobacteria (Table 2); 'Tapete' -> microbial mat; 'Arcillas con bacterias' -> clay & bacteria.

## los-monegros-salt-lakes

Map pin (41.435, -0.268) uses La Muerte's printed coordinates 41°26′05″N, 0°16′04″W (Alcorlo 2004, p. 38; 11.5 ha, <40 cm deep), refining Stage 1's approximate 41.405, -0.26.

## middle-parana-floodplain

Stage 3 verified that Fig. 2 DOES print numeric IsoWeb proportions beside its arrows, but only for the pooled 11-trophospecies model (all incoming shares per node sum to 1.00: Large Siluriformes 0.52 detritivorous fishes/0.23 predatory fishes/0.25 P. maculatus; Predatory fishes 0.42 detritivorous fishes/0.28 P. maculatus/0.30 generalist fishes; P. maculatus 0.22 predatory invertebrates/0.28 collectors/0.25 T. borellianus/0.25 L. fortunei; Generalist fishes 0.47 epiphyton/0.53 L. fortunei; Detritivorous fishes 0.47/0.53; P. canaliculata 0.59/0.41; Hirudinea 0.5/0.5; Predatory invertebrates 0.47 collectors/0.53 seston; T. borellianus 0.47/0.53; Collectors 0.44/0.56; L. fortunei 1.0).

## white-river-peatland-soils

Matrix source: publisher Supplementary Information 1-s2.0-S0038071724001020-mmc1.docx (https://ars.els-cdn.com/content/image/1-s2.0-S0038071724001020-mmc1.docx; 5,002,085 bytes, MD5 1cf05f09517b3adf023e2ec7aafbfded), Table S4 'Sphagnum fen – Control' modeled carbon flux matrix in g C/m²/yr.

## white-river-peatland-soils

The six Table S4 matrices are embedded EMF vector images (word/media/image4.emf–image9.emf; image4.emf mapped via document.xml rId10 directly after the 'Sphagnum fen – Control' caption); cells were extracted programmatically from EMR_EXTTEXTOUTW vector text records using exact character-center column alignment (max center residual 2.0 units vs 54-unit column pitch; all 18×18 cells present per matrix; no OCR).

## white-river-peatland-soils

In particular Table S2's printed Pseudo and Zerco rows appear transposed/shuffled relative to model behavior (S2 Zerco eating spiders/pseudoscorpions/mites — the Stage-2 Note 3 quirk — and zero nematodes, vs S4 Zerco eating only nematodes).

## white-river-peatland-soils

Biomass caveats per Stage 2: LowDet and HighDet have identical printed biomass (135,707 g C/m²) in Sphagnum fen across all scenarios because total peat carbon was split evenly by assumption — kept verbatim, distinguished by site-measured C:N (57.25 vs 18.81).

## white-river-peatland-soils

Pin coordinate conflict (Stage-2 Note 1): literature prints 48°21'N 84°20'W in most citations vs 48°21'N 85°21'W in Dieleman 2014 / Barreto 2021 Syst.

## white-river-peatland-soils

Used Stage-2 fallback (48.35, -85.35) and flag conflict: White River town lies at ~48.58, -85.27 and fens are described ~40 km SW, consistent with ~85.3°W rather than 84°20'W (which would sit ~70 km east of White River).
