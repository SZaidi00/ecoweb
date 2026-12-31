import { CASCADE_DISCLAIMER } from '@foodweb/cascade'

import { CascadeStateIcon } from '@/components/CascadeStateIcon'
import { cascadeStates } from '@/theme/tokens'

const sectionHeading = 'mt-12 font-heading text-lg font-semibold text-ink'
const bodyText = 'mt-3 text-sm leading-relaxed text-ink/80'

const dataSources = [
  {
    name: 'Web of Life',
    href: 'https://www.web-of-life.es',
    note: 'A curated database of ecological networks, openly downloadable.',
  },
  {
    name: 'GloBI (Global Biotic Interactions)',
    href: 'https://www.globalbioticinteractions.org',
    note: 'An open index of who-eats-whom records aggregated from published studies.',
  },
  {
    name: 'foodwebviz (SCOR-format data mirrors)',
    href: 'https://github.com/ibs-pan/foodwebviz',
    note: 'Machine-readable mirrors of classic ecosystem network models.',
  },
  {
    name: 'Mangal',
    href: 'https://mangal.io',
    note: 'An open ecological-network database whose species, interaction and citation records supply many webs.',
  },
  {
    name: 'GATEWAy v1.0',
    href: 'https://doi.org/10.25829/idiv.283-3-756',
    note: 'The Global Web of Life Interactions Gateway, CC BY 4.0, with taxon and link records for published webs.',
  },
  {
    name: 'EcoBase',
    href: 'https://ecobase.ecopath.org',
    note: 'The EcoPath with EcoSim model repository, including diet matrices, parameters and model provenance.',
  },
  {
    name: 'GlobalWeb',
    href: 'https://globalwebdb.com',
    note: 'Open machine-readable copies of classic published food webs, including uncertainty flags checked against other copies.',
  },
  {
    name: 'Netzschleuder',
    href: 'https://networks.skewed.de',
    note: 'A public network repository supplying downloadable food-web records and citations.',
  },
  {
    name: 'iNaturalist',
    href: 'https://www.inaturalist.org',
    note: 'Species photos and observations, linked from species panels.',
  },
  {
    name: 'Wikipedia',
    href: 'https://www.wikipedia.org',
    note: 'Background reading, linked from species panels.',
  },
]

const webSources = [
  {
    name: 'Prince William Sound',
    href: 'https://github.com/ibs-pan/foodwebviz/blob/master/examples/data/Alaska_Prince_William_Sound.scor',
    note: 'Dalsgaard & Pauly 1997, UBC Fisheries Centre.',
  },
  {
    name: 'Chesapeake Bay',
    href: 'https://github.com/ibs-pan/foodwebviz/blob/master/examples/data/Chesapeake_Bay_mesohaline_C_annual.scor',
    note: 'Baird & Ulanowicz 1989, Ecological Monographs.',
  },
  {
    name: 'Tuesday Lake',
    href: 'https://github.com/cran/cheddar/blob/master/data/TL84.RData',
    note: 'Carpenter & Kitchell 1996; redistributed via the cheddar R package, GPL.',
  },
  {
    name: 'Shortgrass Prairie',
    href: 'https://sete-moulis-cnrs.fr/fr/component/flexicontent/download/525/826/30',
    note: 'Hunt et al. 1987; Olff et al. 2009; van Altena et al. 2016, CC-BY.',
  },
  {
    name: 'Serengeti',
    href: 'https://github.com/DominiqueCaron/Chapt-NicheSpace',
    note: 'de Visser, Freymann & Olff 2011, Journal of Animal Ecology.',
  },
  {
    name: 'Cypress Wetland',
    href: 'https://github.com/cran/igraphdata/blob/master/data/foodwebs.rda',
    note: 'Ulanowicz, Bondavalli & Egnotovich 1997; redistributed via igraphdata, CC BY-SA 4.0.',
  },
  {
    name: 'Weddell Sea',
    href: 'https://networks.skewed.de/net/gateway_foodwebs',
    note: 'Jacob et al. 2011 via GATEWAy v1.0 (Brose 2018, CC BY 4.0); all 490 source taxa pooled to 25 nodes, 164 qualitative links.',
  },
  {
    name: 'Tapajós River',
    href: 'https://doi.org/10.1007/s10113-021-01777-z',
    note: 'Capitani et al. 2021, Regional Environmental Change.',
  },
  {
    name: 'Southern Benguela',
    href: 'https://doi.org/10.3389/fmars.2020.00540',
    note: 'Shannon et al. 2020, Frontiers in Marine Science.',
  },
  {
    name: 'Northern Benguela',
    href: 'https://ecobase.ecopath.org',
    note: 'Heymans & Sumaila 2007, Fisheries Centre Research Reports 15(6); model via EcoBase 115.',
  },
  {
    name: "Banc d'Arguin & Mauritanian Shelf",
    href: 'https://doi.org/10.1371/journal.pone.0094742',
    note: 'Guénette, Meissa & Gascuel 2014, PLoS ONE; model via EcoBase 689.',
  },
  {
    name: 'Sene-Gambian Shelf',
    href: 'https://open.library.ubc.ca/collections/fisheriescentre/24/items/1.0074805',
    note: 'Samb & Mendy 2004, Fisheries Centre Research Reports 12(7):57-70, UBC (open access).',
  },
  {
    name: 'Magellanic/Fuegian Steppe',
    href: 'https://doi.org/10.1038/s41598-024-70511-6',
    note: 'Mann-Vollrath et al. 2024, Scientific Reports; curated composite.',
  },
  {
    name: 'Bamboung Bolong',
    href: 'https://halieutique.institut-agro.fr/files/fichiers/memoires/201003.pdf',
    note: 'Colléter 2010, MSc memoir, Agrocampus Ouest / IRD; peer-reviewed as Colléter et al. 2012, Ecological Modelling 232.',
  },
  {
    name: 'Namib Fog-Plant Oases',
    href: 'https://doi.org/10.1038/s41598-024-61796-8',
    note: 'Gan et al. 2024, Scientific Reports 14:13334, CC BY; diets are published isotope-mixing-model estimates.',
  },
  {
    name: 'Gazi Bay',
    href: 'https://doi.org/10.1016/j.jmarsys.2018.04.004',
    note: 'Tuda & Wolff 2018, Journal of Marine Systems 184:1-14; diet matrix from Tuda 2018 PhD thesis, University of Bremen, Table 10.',
  },
  {
    name: 'San José Dog Carrion',
    href: 'https://archive.org/details/journalof888919801981newy',
    note: 'Jirón & Cartín 1981, Journal of the New York Entomological Society 89(3):158-165; public-domain scan via BHL / Internet Archive.',
  },
  {
    name: 'Celestún Lagoon',
    href: 'https://www.seaaroundus.org/doc/publications/books-and-reports/2003/Zeller-et-al-Mexico-Brazil.pdf',
    note: 'Vega-Cendejas 2003, Fisheries Centre Research Reports 11(6):237-244 (open report); diet matrix Table 2.',
  },
  {
    name: 'Términos Lagoon Seagrass & Mangrove',
    href: 'https://www.seaaroundus.org/doc/publications/books-and-reports/2003/Zeller-et-al-Mexico-Brazil.pdf',
    note: 'Rivera-Arriaga et al. 2003, Fisheries Centre Research Reports 11(6):245-254 (open report); two critical habitats, not the whole lagoon.',
  },
  {
    name: 'Chantuto-Panzacola Lagoons',
    href: 'https://doi.org/10.1007/s10750-018-3770-1',
    note: 'López-Vila et al. 2019, “Young does not mean unstable: a trophic model for an estuarine lagoon system in the Southern Mexican Pacific”, Hydrobiologia 827:225-246; matrix Table 4 read via the open UNAM thesis 0796292.',
  },
  {
    name: 'Carretas-Pereyra Lagoons',
    href: 'https://doi.org/10.1007/s13157-021-01450-5',
    note: 'López-Vila et al. 2021, Wetlands 41:55; matrix Supplementary Table 2 via the open UNAM thesis 0796292; pooled 2004-2015 periods. Composite: Supplementary Table 1 assigns many diets to earlier literature.',
  },
  {
    name: 'Huizache-Caimanero Lagoons',
    href: 'https://doi.org/10.1016/S0272-7714(02)00410-9',
    note: 'Zetina-Rejón et al. 2003, Estuarine, Coastal and Shelf Science 57:803-815; matrix via Mangal network 86 / Netzschleuder mirror.',
  },
  {
    name: 'Mandinga Lagoon',
    href: 'https://s3-us-west-2.amazonaws.com/legacy.seaaroundus/doc/Researcher%20Publications/dpauly/PDF/1993/Books%20and%20Chapters/TrophicModelsAquaticEcosystems.pdf',
    note: 'De la Cruz-Agüero 1993, ICLARM Conference Proceedings 26:193-196 (open volume); preliminary model, no catch data.',
  },
  {
    name: 'Osa Toad Carrion',
    href: 'https://doi.org/10.5281/zenodo.10740541',
    note: 'Cornaby 1974, Biotropica 6(1):51-63; open-access scan (CC BY) via Zenodo/Plazi.',
  },
  {
    name: 'Barents Sea',
    href: 'https://www.cefas.co.uk/publications/techrep/techrep117.pdf',
    note: 'Blanchard, Pinnegar & Mackinson 2002, CEFAS Science Series Technical Report 117 (open report); 1995 low-capelin diet matrix Table 4, 1990 contrasts Table 8.',
  },
  {
    name: 'Uvea Atoll',
    href: 'https://doi.org/10.1051/alr:2004024',
    note: 'Bozec, Gascuel & Kulbicki 2004, Aquatic Living Resources 17:151-162 (open PDF); Appendix B diet matrix, 25 groups.',
  },
  {
    name: 'French Frigate Shoals',
    href: 'https://doi.org/10.1007/BF00306135',
    note: 'Polovina 1984, Coral Reefs 3:1-11 (open PDF); Table 1 diet matrix, 15 groups — the original ECOPATH model.',
  },
  {
    name: 'Mont Saint Michel Bay',
    href: 'https://doi.org/10.1016/j.ecss.2007.06.011',
    note: 'Arbach Leloup et al. 2008, Estuarine, Coastal and Shelf Science 76:111-120; diet matrix Table 3 of the open published PDF, 18 groups + detritus.',
  },
  {
    name: 'West Greenland Shelf',
    href: 'https://www.vliz.be/imisdocs/publications/ocrd/380273.pdf',
    note: 'Pedersen & Zeller 2001, Fisheries Centre Research Reports 9(4):111-127 (open volume); 1997 diet matrix Table 2, 21 groups + detritus mapped one-to-one.',
  },
  {
    name: 'Hudson Bay',
    href: 'https://doi.org/10.1016/j.ecolmodel.2013.02.005',
    note: 'Hoover, Pitcher & Christensen 2013, Ecological Modelling 264:130-142; diet percentages from the open supplement S.1, 40 groups pooled to 25.',
  },
  {
    name: 'Baffin Bay',
    href: 'https://doi.org/10.1525/elementa.2022.00015',
    note: 'Pedro et al. 2023, Elementa: Science of the Anthropocene 11(1):00015 (CC BY); balanced-model diet matrix Table 9 of the companion ULaval technical report, 30 groups pooled to 25.',
  },
  {
    name: 'Eastern Chukchi Sea',
    href: 'https://doi.org/10.7289/V5/TM-AFSC-318',
    note: 'Whitehouse & Aydin 2016, NOAA Technical Memorandum NMFS-AFSC-318 (open report); Appendix Table A1 diet matrix, 57 groups pooled to 25.',
  },
  {
    name: 'Eastern Bering Sea',
    href: 'https://apps-afsc.fisheries.noaa.gov/Publications/AFSC-TM/NOAA-TM-AFSC-130.pdf',
    note: 'Aydin, Lapko, Radchenko & Livingston 2002, NOAA Technical Memorandum NMFS-AFSC-130 (open report); Appendix Table B4 diet matrix, 38 groups (1979-85) pooled to 25.',
  },
  {
    name: 'Western Bering Sea',
    href: 'https://apps-afsc.fisheries.noaa.gov/Publications/AFSC-TM/NOAA-TM-AFSC-130.pdf',
    note: 'Aydin, Lapko, Radchenko & Livingston 2002, NOAA Technical Memorandum NMFS-AFSC-130 (open report); Appendix Table B5 diet matrix and Table B2 parameters, 36 shelf+slope groups (1980s) pooled to 25.',
  },
  {
    name: 'Beaufort Sea',
    href: 'https://digitalcommons.usf.edu/msc_facpub/261/',
    note: 'Suprenand, Ainsworth & Hoover 2018, USF Marine Science Faculty Publications 261 (1970 baseline Ecopath model); Table 1 parameters and "Biomass, Diets, and Harvesting Rates" diet percentages, 36 groups pooled to 25.',
  },
  {
    name: 'Midtdalsbreen Glacier Foreland',
    href: 'https://doi.org/10.1657/AAAR0014-046',
    note: 'Hågvar & Pedersen 2015, Arctic, Antarctic, and Alpine Research 47(3):561-572 (open PDF); gut-content matrices Tables 1-3, all edges qualitative. Composite because the possible ancient-carbon use by terrestrial microbial communities comes from literature.',
  },
  {
    name: 'Freeling Springs',
    href: 'https://doi.org/10.1002/ece3.5648',
    note: 'Moran, Wong & Thompson 2019, Ecology and Evolution 9:11464-11475 (CC BY); community, isotope and feeding-group data via the CC0 Dryad deposit 10.5061/dryad.j18jt4n; all edges qualitative.',
  },
  {
    name: 'Gulf of California Desert Islands',
    href: 'https://doi.org/10.1073/pnas.92.10.4382',
    note: 'Polis & Hurd 1995, PNAS 92:4382-4386 (open access); curated composite with Polis & Hurd 1996, American Naturalist 147:396-423 (Figure 2 schematic web, Appendix pp. 416-417 family lists and Tables 1-2); all edges qualitative.',
  },
  {
    name: 'Boolcoomatta Brown Web',
    href: 'https://doi.org/10.1007/s10021-022-00810-4',
    note: 'Wijas, Finlayson & Letnic 2023, Ecosystems 26:969-982; curated composite with Wijas, Cornwell & Letnic 2023, Ecology 104:e4035 and the CC0 Dryad deposit 10.5061/dryad.gb5mkkwt6 (measured species list, feeding guilds, termite and vegetation data); all edges qualitative.',
  },
  {
    name: 'Gironde Estuary',
    href: 'https://doi.org/10.3354/meps07294',
    note: 'Lobry et al. 2008, Marine Ecology Progress Series 358:13-25 (open PDF); diet matrix Table 3, 18 compartments + detritus mapped one-to-one.',
  },
  {
    name: 'Veta la Palma Wetland',
    href: 'https://doi.org/10.1016/j.aquaculture.2015.06.011',
    note: 'Walton et al. 2015, Aquaculture 448:451-463 (open CSIC manuscript); high-flow mixSIAR diet medians Tables 1-2, bird links from the companion paper (Aquaculture 448:382-390).',
  },
  {
    name: 'Bahía Málaga',
    href: 'https://doi.org/10.1007/s10750-017-3300-6',
    note: 'Castellanos-Galindo et al. 2017, Hydrobiologia 803:13-27; diet matrix Table 3 (18 groups, 13 consumers) and inputs Tables 1-2 via the publisher\'s open table pages.',
  },
  {
    name: 'High Himalaya (Everest–Makalu)',
    href: 'https://doi.org/10.1038/scientificamerican1061-68',
    note: 'Swan 1961, Scientific American 205(4):68-78; field-observation web via Mangal network 1593, all 30 links qualitative; aeolian links reconciled against Swan\'s Himalayan Journal 46 account, "The Highest Life".',
  },
  {
    name: 'Brouage Mudflat',
    href: 'https://doi.org/10.3354/meps246017',
    note: 'Leguerrier et al. 2003, Marine Ecology Progress Series 246:17-37 (open PDF); inverse-analysis flow solution Tables 5-6, 16 compartments at source resolution; weights are diet shares derived from the published carbon flows.',
  },
  {
    name: 'Qassinnguit Glacier Foreland',
    href: 'https://doi.org/10.1002/ece3.70687',
    note: 'Gravesen et al. 2024, Ecology and Evolution 14(12):e70687 (CC BY); DNA gut-content food web Figure 6 from three focal predators, 44 prey taxa pooled to 16 nodes along the source\'s own ring taxonomy, 35 qualitative links.',
  },
  {
    name: 'Râşca Beech Forest Soil',
    href: 'https://doi.org/10.1038/s41586-026-10455-1',
    note: 'Henneron et al. 2026, Nature 655:133-140 (CC BY); plot ROM13 matrix generated by running the authors\' R code on the CC BY figshare deposit (10.6084/m9.figshare.31700881), 47 guilds aggregated to the source\'s 16 trophic groups; weights are model-reconstructed diet shares.',
  },
  {
    name: 'Hwange Savanna Waterholes',
    href: 'https://doi.org/10.6084/m9.figshare.16661213.v1',
    note: 'Hulot, Msiteli-Shumba, Iung, Noûs & Thébault 2021, Inland Waters 11(4):508-521; binary potential-interaction metaweb (CC BY figshare deposit, file tinw_a_1935612_sm3842.txt, 108 taxa aggregated to 20 nodes), all edges qualitative.',
  },
  {
    name: 'Seine Estuary (Southern Channel)',
    href: 'https://doi.org/10.1016/j.ecolmodel.2015.05.026',
    note: 'Tecchio et al. 2015, Ecological Modelling 312:91-101 (open Archimer manuscript); common diet matrix Table 2 and Fosse Sud balanced trophic levels (supplementary Table 3), 15 functional groups at source resolution; two printed self-loops and the Import row omitted as non-edges.',
  },
  {
    name: 'Gulf of Nicoya',
    href: 'https://revistas.ucr.ac.cr/index.php/rbt/article/view/29645',
    note: 'Wolff, Koch, Chavarría & Vargas 1998, Revista de Biología Tropical 46(S6):63-79 (open UCR archive); diet matrix Table 3 and groups Table 1, cross-checked against the machine-readable reprint in Wolff 2006 (54(S1):69-86, Table 1), 21 groups mapped one-to-one; five cannibalism self-loops omitted.',
  },
  {
    name: 'Golfo Dulce',
    href: 'https://revistas.ucr.ac.cr/index.php/rbt/article/view/29567',
    note: 'Wolff, Hartmann & Koch 1996, Revista de Biología Tropical 44(S3):215-231 (open UCR archive); diet matrix Table 3 and input values Table 2, 21 groups (20 living + detritus) mapped one-to-one; transcription verified by column-sum and ecotrophic-efficiency flow reconciliation; six cannibalism self-loops and the two Import cells omitted.',
  },
  {
    name: 'Aiguillon Cove',
    href: 'https://doi.org/10.1016/j.ecss.2006.04.001',
    note: 'Degré et al. 2006, Estuarine, Coastal and Shelf Science 69(1-2):107-124 (open HAL manuscript); summer (15 Mar-14 Oct) coupled inverse-model solution, consumer diet percentages and flows Table 5, physical fluxes Table 4, 16 compartments at source resolution; two cannibalism self-loops and detritus internal loops omitted.',
  },
  {
    name: 'Pearl River Estuary',
    href: 'https://doi.org/10.1016/j.ocecoaman.2009.04.005',
    note: 'Duan, Li, Liu, Jiang & Failler 2008/2009, Ocean & Coastal Management 52(7):359-367 (open preprint via University of Portsmouth research portal); diet composition matrix Table 2, 26 groups merged to 25 nodes (producers pooled); within-group self-loops omitted.',
  },
  {
    name: 'Culbin Sands Lagoon',
    href: 'https://doi.org/10.3989/scimar.2007.71n4649',
    note: 'Mendonça et al. 2009, Zoological Studies 48(2):196-214 (open PDF); stomach-content diet matrix Table 2 and energy flows (150/68/65 kJ m-2 yr-1 to brown shrimp, common goby and plaice), with overwintering-fish flows (Sci. Mar. 71(4):649-660), shorebird exclosure predation (Sci. Mar. 71(3):579-591) and the 53-species benthic pool (Sci. Mar. 72(2):265-278) from the same 1994-1996 field programme; unquantified minor-prey and bird links qualitative.',
  },
  {
    name: 'Ythan Estuary',
    href: 'https://doi.org/10.2307/5416',
    note: 'Hall & Raffaelli 1991, Journal of Animal Ecology 60(3):823-841; machine-readable 92-taxon web (417 link rows) with body sizes from Emmerson & Raffaelli 2004 via the BSD-2-Clause cheddar R package (YthanEstuary), aggregated to 25 nodes with zero added inter-group links; macro-algal mat interactions from Raffaelli 2000 (Helgoland Marine Research 54:71-79); all edges qualitative.',
  },
  {
    name: 'Lough Hyne',
    href: 'https://doi.org/10.25829/idiv.283-3-756',
    note: 'Jacob et al. 2015, in Aquatic Functional Biodiversity (Academic Press), pp. 189-207; species-level web (346 taxa, 5,068 binary links) via the CC BY 4.0 GATEWAy v1.0 archive (Brose 2018, iDiv), pooled to 25 nodes along taxonomy and feeding guilds with zero added inter-group links; five-module precedent from Eskuche-Keith et al. 2023 (Frontiers in Marine Science 9:1046150); all edges qualitative.',
  },
  {
    name: 'Java Sea (North Coast of Central Java)',
    href: 'https://digitalarchive.worldfishcenter.org/bitstreams/5436c26d-004a-4233-8d5d-6a3d720687fc/download',
    note: 'Nurhakim 2003, WorldFish Center Conference Proceedings 67:299-312 (open PDF); 1979 Ecopath model, diet composition matrix Table 3 and parameters Table 2, 27 groups pooled to 25 nodes (juvenile and adult stages of the two large-predator guilds merged); <0.01 trace links qualitative.',
  },
  {
    name: 'Celtic Sea Shelf',
    href: 'https://doi.org/10.3389/fmars.2020.578717',
    note: 'Hernvann et al. 2020, Frontiers in Marine Science 7:578717 (open access, CC BY 4.0); balanced 1985 Ecopath model rebuilt from Tables 4.A2 and 4.A4 of Hernvann 2021, HAL tel-05144643 (corresponding to Suppl. App. SB), 54 compartments pooled to 25 nodes and 240 links with consumption-weighted diet shares (EcoDiet estimates from EATME stomach contents, stable isotopes and literature); cod, hake and anglerfish stanzas merged, within-pool self-loops omitted; no external imports were inferred.',
  },
  {
    name: 'Northern Oman Sea',
    href: 'https://jifro.ir/article-1-4312-en.pdf',
    note: 'Tajzadeh-Namin, Valinassab, Ramezani Fard & Ehteshami 2020, Iranian Journal of Fisheries Sciences 19(6):2804-2823 (open PDF); 2017-2018 Ecopath model of the Chabahar coast, diet composition matrix Table 3, 16 groups at source resolution; printed Table 1 trophic levels contradict the paper\'s own diet matrix and were recomputed by the Ecopath recursion (flagged in the web\'s data notes); eight diagonal self-loops and the all-zero Import row omitted; corrected consumer-column placement and recomputed trophic levels after F044.',
  },
  {
    name: 'Gulf of Thailand (1980)',
    href: 'https://doi.org/10.1111/j.1095-8649.1998.tb01023.x',
    note: 'Christensen 1998, Journal of Fish Biology 53(Suppl. A):128-142; 10-50 m shelf Ecopath model via the open EcoBase #412 XML web service, 29 groups pooled to 25 nodes (three juvenile stanzas merged into their adult predator guilds, plus mackerels with small pelagics); verified as the 1980 depleted snapshot rather than the 1963 baseline (catch mean TL 3.01); three cannibalism self-loops omitted.',
  },
  {
    name: 'East Scotia Ridge Vents',
    href: 'https://doi.org/10.1371/journal.pone.0065553',
    note: 'Reid et al. 2013, PLoS ONE 8(6):e65553 (CC BY), with behavioural observations from Marsh et al. 2012, PLoS ONE 7(10):e48348 (CC BY); E2 vent field of the first Antarctic hydrothermal vents, per-species isotope tables, all edges qualitative and assembled per-link from ESR-specific evidence only.',
  },
  {
    name: 'Guaymas Basin Seep Clam Bed',
    href: 'https://doi.org/10.1371/journal.pone.0162263',
    note: 'Portail et al. 2016, PLoS ONE 11(9):e0162263 (CC BY); Vasconcelos cold-seep vesicomyid bed (S_VesA) of the Guaymas Basin BIG cruise, per-taxon isotope supplement (S1 Table) and isotope-inferred interactions (Table 4), scoped to the assemblage with the most resolved feeding links of the nine studied; all edges qualitative and cited as potential isotope-inferred links, no cross-assemblage generalisations drawn.',
  },
  {
    name: 'Baltic Sea (Baltic Proper)',
    href: 'https://doi.org/10.1371/journal.pone.0075439',
    note: 'Tomczak et al. 2013, PLOS ONE 8(10):e75439 (open access, CC BY 4.0), BaltProWeb model after Tomczak et al. 2012, Ecological Modelling 230:123-147; 1974 Ecopath diet composition matrix (File S1, Table S2) and balanced inputs (Table S1), 21 functional groups pooled to 16 nodes (sprat, herring and four cod stanzas merged) with consumption-weighted diet shares; within-pool cannibalism and external Import rows omitted.',
  },
  {
    name: 'Gulf of Mexico Cold-Seep Macrobenthos',
    href: 'https://pubs.usgs.gov/of/2012/1032/',
    note: 'Demopoulos, Gualtieri & Kovacs 2010, Deep-Sea Research II 57(21-23):1972-1981, with its open expanded report version in USGS OFR 2012-1032 (Chapters 3–4, public domain); pooled across three lower-slope seeps (GC852, AT340, AC601) per the source\'s non-significant site ANOVAs, 16 nodes following the source\'s taxonomic guilds (polychaete families and small crustaceans pooled); all 28 edges qualitative from δ13C/δ15N basal-source assignments, with Beggiatoa 60–100% mixing-model utilization kept as a reported range rather than edge weights.',
  },
  {
    name: 'Scotch Broom Scrub (Silwood Park)',
    href: 'https://lab.rockefeller.edu/cohenje/PDFs/281MemmottMartinezCohenPredsParasitoidsPathogensJAnimEcol200.pdf',
    note: 'Memmott, Martinez & Cohen 2000, Journal of Animal Ecology 69(1):1-15 (open PDF via J.E. Cohen\'s Rockefeller laboratory, after Waloff\'s 1956–1968 field programme); all 154 taxa and 370 links transcribed from Appendix I and pooled to 20 nodes along the source\'s feeding niches (Fig. 3), primary vs hyperparasitoids (Fig. 3c–d) and predator orders (Fig. 2); all 49 inter-guild edges qualitative. Composite: Waloff collated the underlying web from 31 papers and six theses.',
  },
  {
    name: 'San Jorge Gulf',
    href: 'https://doi.org/10.1038/s41598-022-14363-y',
    note: 'Funes, Saravia, Cordone, Iribarne & Galván 2022, Scientific Reports 12:10876 (open access, CC BY 4.0); no-fishery scenario of the high-resolution gulf web (165 species/trophospecies, 1015 diet-weighted links from 137 diet studies; machine-readable edge list and Supplementary Tables S1–S2 on GitHub EcoComplex/NetworkGolfoSanJorge and Zenodo 10.5281/zenodo.6627973), pooled to 22 nodes; within-pool links omitted as self-loops.',
  },
  {
    name: 'Hainich Beech Forest Soil',
    href: 'https://doi.org/10.1111/oik.00865',
    note: 'Digel, Curtsdotter, Riede, Klarner & Brose 2014, Oikos 123(10):1157-1172; single-plot belowground web (HEW04, Hainich-Dün) from the CC BY 4.0 GATEWAy v1.0 archive (Brose 2018, doi:10.25829/idiv.283-3-756, via Netzschleuder gateway_foodwebs), 116 taxa and 1,196 binary feeding links pooled to 25 diet- and taxonomy-defined guilds; all edges qualitative.',
  },
  {
    name: 'Río de la Plata',
    href: 'https://doi.org/10.3856/vol50-issue3-fulltext-2803',
    note: 'Damiano & Lercari 2022, Latin American Journal of Aquatic Research 50(3):397-416 (open SciELO PDF); balanced 2000-2006 Ecopath model with dedicated fishery-discard compartment, diet matrix Tables 1A-2A (pp. 414-416), 38 compartments pooled to 25 nodes after Lercari et al. 2015, Hydrobiologia 742:39-58.',
  },
  {
    name: 'San Simón Bay',
    href: 'https://doi.org/10.1016/j.csr.2010.10.010',
    note: 'Filgueira & Castro 2011, Continental Shelf Research 31(5):476-487 (open CSIC manuscript); 46 most-plausible (●) isotope links from Table 3 and Figure 3, 26 samples pooled to 25 nodes (cockle and carpet shell merged); less-plausible (○) alternatives kept out of edges and documented per consumer; all edges qualitative.',
  },
  {
    name: 'La Muerte Salt Lake',
    href: 'https://doi.org/10.1023/A:1014594408119',
    note: 'Alcorlo, Baltanás & Montes 2001, Hydrobiologia 466:307-316; 1994/95 La Muerte web via Mangal network 1440 (15 nodes, 37 inter-node links + 1 omitted cannibalism self-loop), taxonomy normalized and cross-checked against the authors\' open review (Alcorlo 2004, Ecosistemas 13(2):37-51, Fig. 4B); all edges qualitative.',
  },
  {
    name: 'Chaco Serrano Forest Interior',
    href: 'https://doi.org/10.1111/1365-2656.13998',
    note: 'Cagnolo, Bernaschini, Salvo & Valladares 2023, Journal of Animal Ecology 92(10):2067-2077; single interior transect web (97 linked species) from the CC0 Dryad deposit 10.5061/dryad.1g1jwsv2n keyed to Table S1 of the paper\'s Supporting Information, pooled to 19 plant life-form, miner-family and parasitoid-family guilds; all 37 edges qualitative.',
  },
  {
    name: 'Middle Paraná Floodplain',
    href: 'https://ri.conicet.gov.ar/server/api/core/bitstreams/b3fcfe62-1d44-46c0-81b4-71e36da6da3d/content',
    note: 'Saigo, Zilli, Marchese & Demonte 2015, Ecological Research 30:843-852 (open CONICET PDF; basal-resource isotopes from Marchese et al. 2014, Limnologica 46:22-30); 21 consumer taxa from Table 1 plus the 3 DIC-selected basal resources (benthic organic matter, seston, epiphyton; macrophytes excluded by the source), 67 qualitative edges (per-species IsoWeb weights unpublished; Fig. 2\'s 11-group weights not split).',
  },
  {
    name: 'Bylot Island Tundra',
    href: 'https://doi.org/10.6084/m9.figshare.3553761.v1',
    note: 'Legagneux et al. 2012, Ecology 93(7):1707-1716 (doi:10.1890/11-1973.1); Ecological Archives E093-148-A1 appendix-A.htm (CC0 via Wiley figshare), Table A2 Panel A lemming-peak diet matrix — 19 source functional groups 1:1 (no aggregation), 61 weighted diet-fraction edges (0.16 arthropod self-feed omitted; printed column sums 0.990-1.010 kept verbatim); marine subsidies in Detritus and 8-month fox residency disclosed.',
  },
  {
    name: 'Azerbaijan Forest–Steppe Mosaic',
    href: 'https://doi.org/10.1111/ddi.70133',
    note: 'Mestre et al. 2026, Diversity and Distributions 32(2):e70133 (spatial extent including Azerbaijan and local-web method), with TETRA-EU 1.0 taxonomy (Maiorano et al. 2020, doi:10.1111/geb.13138) and Galiana et al. 2022\'s 50% BARMdiet potential-link matrix and CC0 species-presence archive (doi:10.5061/dryad.zcrjdfndg). Potential-interaction composite filtered to 868 Azerbaijani 10 x 10 km grid cells: 431 tetrapods pooled into 20 diet/taxon guilds plus 5 TETRA-EU basal food items, 219 qualitative edges; range-filtered potential interactions, not field-observed local feeding.',
  },
  {
    name: 'Nepenthes albomarginata Pitcher Web',
    href: 'https://doi.org/10.1111/j.1365-2311.1985.tb00720.x',
    note: 'Beaver 1985, Ecological Entomology 10(3):241-248; 20-node West Malaysian pitcher-plant web via Mangal network 1449 and the Netzschleuder beaver_1985__1449 mirror, cross-checked against Luczkovich et al. 2003, Journal of Theoretical Biology 220(3):303-321 (Fig. 3 & Appendix A); all 44 links qualitative.',
  },
  {
    name: 'Laramie Basin Saline Wetlands',
    href: 'https://doi.org/10.1007/s10021-022-00768-3',
    note: 'Lovvorn 2023, Ecosystems 26:457-472 (Supplementary Appendix Table A1, open DOCX) — food-web model of the oligosaline Chara wetlands (lakes George & Nelson) in Wyoming\'s Laramie Basin, 16 groups with per-group diets traced to the literature; measured basal layer from Hart & Lovvorn 2003, Ecology 84:3317-3326 (open access) and field damselfly diets from Hart & Lovvorn 2005, Hydrobiologia 541:45-54; composite badge with model-balanced diet disclosure (vertebrate predators unresolvable: Wollheim & Lovvorn 1995 and Andrei et al. 2008 full texts closed).',
  },
  {
    name: 'Bandon Bay (2016)',
    href: 'https://doi.org/10.21315/tlsr2023.34.2.6',
    note: 'Sawusdee, Koolkalya, Thapanand & Jutagate 2023, Tropical Life Sciences Research 34(2):109-130 (open access, CC BY 4.0); 2016 post-stocking Ecopath model of ten years of blue swimming crab banks, diet composition matrix Table 5 and balanced parameters Table 3, 26 groups pooled to 25 nodes (scads and unidentified carangids merged); 12 within-group self-loops omitted.',
  },
  {
    name: 'Hauraki Gulf (baseline model)',
    href: 'https://webstatic.niwa.co.nz/library/NZAEBR-301.pdf',
    note: 'Pinkerton, Moore & O\'Driscoll 2023, NZAEBR No. 301 (open NIWA report PDF, Crown copyright Fisheries New Zealand); Appendix 5 balanced diet matrix Table A10a-b and parameters Table A9 (48 groups, no printed TL column), pooled 48 -> 25 nodes along source guilds; 119 weighted diet-share edges plus 13 qualitative "0.00" (<0.5%) trace links; trophic levels computed structurally from the diet matrix (producers/detritus TL 1) and disclosed, self-loops omitted.',
  },
  {
    name: 'Otago Harbour Intertidal Mudflats',
    href: 'https://doi.org/10.6084/m9.figshare.3552063.v1',
    note: 'Mouritsen, Poulin, McLaughlin & Thieltges 2011, Ecology 92:2006 / Ecological Archives E092-173 via official figshare archive (CC0 mirror; archive non-commercial scholarly-citation terms also stated); 180 stage nodes / 142 species and 1,924 links pooled to 25 nodes and 173 qualitative consumer-resource links (diet fractions 100% blank in source); 1 non-trophic commensalism row excluded and self-loops omitted; non-lethal parasitism/castration links disclosed.',
  },
  {
    name: 'Kerguelen Plateau',
    href: 'https://doi.org/10.3389/fmars.2020.00641',
    note: 'Subramaniam et al. 2020, Frontiers in Marine Science 7:641 (open access, CC BY 4.0), Data Sheet 1 Tables A1 & A2 balanced Ecopath model (from Subramaniam et al. 2020, Deep-Sea Research II 174:104787); 28 groups pooled to 25 nodes (toothfish stanzas, non-myctophid mesopelagics, and carcass + detritus merged), 134 published diet-share edges, 5 cannibalism self-loops omitted; species descriptions cross-checked against open DSR II Appendix A.',
  },
  {
    name: 'Taputeranga Marine Reserve (pre-reserve 2008)',
    href: 'https://www.isimip.org/media/impact_model_attachments/710-Eddy_et_al._2014_Ecological_Modelling.pdf',
    note: 'Eddy et al. 2014, Ecological Modelling 275:48-72 (open ISIMIP mirror PDF; DOI 10.1016/j.ecolmodel.2013.12.006); Table 2 pre-MR 2008 diet matrix, Table 1 initial biomass and Table 4 published TLs, all 24 functional groups kept 1:1 (72 off-diagonal weighted links, 5 self-loops omitted). Shipped as Wellington / Taputeranga sibling model for candidate te-tapuwae-reef per verified spec\'s explicit parameterisation caveat, not labelled Te Tapuwae.',
  },
  {
    name: 'East Bass Strait (1994)',
    href: 'https://www.frdc.com.au/sites/default/files/products/2002-028-DLD.pdf',
    note: 'Bulman et al. 2006, FRDC Final Report 2002/028 (open report PDF, CSIRO/FRDC copyright 2005); Table 2 balanced diet matrix and Table 26 parameters for the 57-group 1994 eastern Bass Strait model (54 consumers; report group count, not the later 59-group EcoBase #406 revision), pooled to 25 nodes with 170 weighted edges; external Import row omitted per house convention (5 groups carry import shares disclosed per node) and self-loops omitted.',
  },
  {
    name: 'North West Shelf (late 1980s)',
    href: 'https://library.dbca.wa.gov.au/FullTextFiles/064833.pdf',
    note: 'Bulman 2006, NWSJEMS Technical Report No. 9 (open WA DBCA library PDF); report Table 4.5.1 final balanced diet matrix and Table 7.2.1 balanced parameters/TLs for the late-1980s 37-group model (33 consumers), pooled to 25 nodes with 182 weighted edges; printed weights used verbatim (column 14 sums to 0.983 as printed), EcoBase #405 XML variant not mixed in, self-loops omitted.',
  },
  {
    name: 'Chatham Rise',
    href: 'https://www.epa.govt.nz/assets/FileAPI/proposal/EEZ000006/Applicants-proposal-documents/bd7633238b/EEZ000006-Appendix22-Pinkerton-Trophic-model.pdf',
    note: 'Pinkerton 2013, NIWA Client Report WLG2013-17 (grey-literature agency client report, non-peer-reviewed; open statutory Appendix 22 in EPA NZ record EEZ000006, all rights reserved — facts transcribed with attribution); balanced Tables 7a/7b diet matrix and Tables 6 & 8 parameters for the 37-group model (Oct 2002-Dec 2007 budget), pooled to 25 nodes with 108 weighted edges plus 10 qualitative "0.00" (<0.5%) trace links.',
  },
  {
    name: 'Mae Klong Estuary (2005–2006)',
    href: 'https://repository.library.noaa.gov/view/noaa/40650',
    note: 'Premcharoen 2012, in Global Progress in Ecosystem-Based Fisheries Management, Alaska Sea Grant, pp. 1–27 (DOI 10.4027/gpebfm.2012.01; open proceedings PDF via NOAA IR); 2005–2006 Ecopath diet matrix Table 4 and parameters Table 3, 21 groups kept 1:1 with 77 weighted diet-share edges; zero piscivory and zero fishery harvest (Y=0), no mangrove node, six consumer diets from Vibunpant et al. 2003, benthic-invertebrate self-loop omitted.',
  },
  {
    name: 'Puakō Reef (West Hawaiʻi)',
    href: 'https://doi.org/10.1111/1365-2664.13105',
    note: 'Weijerman et al. 2018, Journal of Applied Ecology 55(4):1823–1833 (open access, CC BY 4.0); Table S2.2 Ecopath diet matrix and Table S2.1 vital rates/trophic levels from publisher Supplementary Appendix S2 (jpe13105-sup-0001-AppendixS1-S5.docx), 27 groups pooled to 25 nodes (fleshy macroalgae + turf algae, and grazers + yellow tang) with 159 weighted diet-share edges; 7 cannibalism self-loops and external Import omitted (baitfish import share 0.78 disclosed). Companion Dryad deposit 10.5061/dryad.4sh45 now login-gated.',
  },
  {
    name: 'Danajon Bank Reef',
    href: 'https://doi.org/10.1016/j.jmarsys.2014.05.014',
    note: 'Bacalso & Wolff 2014, Journal of Marine Systems 139:103–118; 2010 Ecopath model from official open EcoBase #711 XML web service, using various literature sources because local feeding studies were lacking (dissemination_allow=true, model_year 2010), 37 groups pooled to 25 nodes with 208 weighted diet-share edges (37 -> 25 guild aggregation, Q=B×Q/B-weighted for merged consumers); 19 diagonal and 8 within-pool self-loops omitted, no Import row; balanced TLs from EcoBase output XML. Landings-weighted fishery mean TL 2.947 matches published 2.95, and six named illegal fleets land 23.3% of model catch.',
  },
  {
    name: 'Białowieża Summer Vertebrate Predator–Prey Web',
    href: 'https://doi.org/10.5281/zenodo.3720260',
    note: 'Sauve & Barraquand 2020, Journal of Animal Ecology 89(7):1628–1644 (doi:10.1111/1365-2656.13227), after Saavedra et al. 2016, Ecology 97(4):865–873 and Jędrzejewska & Jędrzejewski 1998, Predation in Vertebrate Communities (Springer); SeasonalFoodWeb v1.1 archive (GitHub tag identical to Zenodo, MD5-verified; repository code GPL-3.0, Zenodo metadata other-open). Curated composite summer-only vertebrate predator–prey subweb (no producers or plant/predator-to-predator links in source): 21 predators and 124 active prey pooled to 10 predator nodes and 15 prey guilds (25 nodes, 69 weighted diet-share edges, 0% qualitative) using the authors\' summer population-harvest weights (IntakePrey_S × post-breeding density, normalized per pool). Upstream renormalization, redistribution of genus/undetermined shares, and the authors\' ≥10% constant-resource filter on carrion/earthworms/Hymenoptera are fully disclosed.',
  },
  {
    name: 'Santa Barbara Channel Kelp Forest',
    href: 'https://doi.org/10.1038/s41597-021-00880-4',
    note: 'Morton et al. 2021, Scientific Data 8:99 (CC BY 4.0), with companion analysis in Morton & Lafferty 2022, Ecological Monographs 92(2):e1506; topological metaweb from the CC0 1.0 Dryad deposit 10.25349/D9JG70 (v9; 1_Nodes.csv and 2_Links.csv obtained via the byte-identical public mirror Anna-Nirvana/kelp-web after Dryad\'s 2026 login gate). 492 free-living species (549 life-stage nodes) pooled to 25 guild nodes with 194 qualitative edges; 549 parasite life-stage nodes and predator-parasite links excluded per the source\'s energy-transfer guidance, and 5 non-feeding association rows (commensal scale worm on hosts, date clam boring into a whelk shell) excluded; links are literature-compiled across species\' ranges (only 17% of link rows cite Santa Barbara Channel or Channel Islands records), so they are documented or author-inferred interactions included in this regional metaweb, not all observed locally; locally extirpated/historical sea otter, sunflower star, California halibut and four abalones retained and flagged.',
  },
  {
    name: 'Baía da Onça Oxbow Lake',
    href: 'https://doi.org/10.1016/j.ecolmodel.2013.01.001',
    note: 'Angelini, de Morais, Catella, Resende & Libralato 2013, Ecological Modelling 253:82–96; ONC model (Baía da Onça) of the three Pantanal oxbow lakes, 39 compartments pooled to 24 nodes with 123 weighted diet-share edges (0% qualitative); diet matrix from open publisher Annex A Table A1 (EMF vector strings extracted by exact cell coordinates; SOMA and mass-balance checks pass) and parameters/TLs from Table 1 (open UFRN repository full text); external Import row and within-pool self-loops omitted, never renormalized.',
  },
  {
    name: 'Itaipu Reservoir',
    href: 'https://doi.org/10.1590/S1679-62252006000200011',
    note: 'Angelini, Agostinho & Gomes 2006, Neotropical Ichthyology 4(2):253–260 (open SciELO / UFRN PDF; title typo "a tool do evaluate" as printed); shipped for candidate upper-parana-floodplain per Stage-2 verification because the open matrix is the Itaipu Reservoir model, not the 2005 floodplain model. Table 2 diet matrix and TLs (p. 256), 32 compartments pooled to 23 nodes with 102 weighted edges (0% qualitative); 4 cannibalism self-loops omitted, one non-numeric "." cell omitted and disclosed; Table 1 vs Table 2 group-order discrepancies reconciled by name and verified by mass balance; metrics.biomass from Table 1 ITAIPU-2 (1988–92).',
  },
  {
    name: 'Ivishak Spring Stream',
    href: 'https://doi.org/10.1111/j.1365-2427.2006.01567.x',
    note: 'Parker & Huryn 2006, Freshwater Biology 51(7):1249–1263; Ivishak Spring Stream matrix via Mangal network 1526 (2002-07-25 occasion), 45 nodes / 193 links pooled to 18 nodes / 48 qualitative links.',
  },
  {
    name: 'Western Aleutians Sea Otter–Urchin Web',
    href: 'https://doi.org/10.1126/science.200.4340.403',
    note: 'Simenstad, Estes & Kenyon 1978, Science 200(4340):403–411; via Mangal network 1281, kept 1:1 at 15 nodes and all 26 qualitative links (includes the source’s prehistoric Aleut harvest compartment).',
  },
  {
    name: 'Aleutian Islands (1963)',
    href: 'https://doi.org/10.1139/f06-136',
    note: 'Guénette et al. 2006, Canadian Journal of Fisheries and Aquatic Sciences 63(11):2495–2517; 1963 Steller sea lion Ecopath diet matrix via EcoBase #252 (pinned GitHub SOAP cache, sha256-verified), 40 groups pooled to 25 weighted nodes (179 edges).',
  },
  {
    name: 'Torch Bay Rocky Intertidal',
    href: 'https://doi.org/10.2307/4220',
    note: 'Paine 1980, Journal of Animal Ecology 49(3):666–685; via Mangal network 1486 (Torch Bay, SE Alaska), 26 nodes / 45 links reduced to 25 nodes / 43 qualitative links by merging the two diet-identical Thais groups.',
  },
  {
    name: 'Grande Cariçaie Marsh (Unmown Cladietum)',
    href: 'https://grande-caricaie.ch/data/pdf/doc_neuch_these_foodwebecology_cattin_2004.pdf',
    note: 'Cattin Blandenier 2004, PhD thesis, Université de Neuchâtel (open thesis PDF via Grande Cariçaie portal); CC1 unmown Cladietum marisci web, season 1 (Appendix 3.4 matrix with Appendix 3.1 species list and Appendix 3.3 dry biomass), 166 taxa and 2,082 binary links including basal plants, mosses and litter, cross-checked against the CC BY 4.0 GATEWAy v1.0 consumer layer ClControl1 (1,666 consumer links; Brose 2018, doi:10.25829/idiv.283-3-756); pooled to 25 guilds, all 110 edges qualitative.',
  },
  {
    name: 'Angolan Shelf (1986)',
    href: 'https://doi.org/10.3989/scimar.2011.75n2309',
    note: 'Angelini & Vaz-Velho 2011, Scientia Marina 75(2):309–319 (open access, CC BY 4.0); Appendix 2 diet composition matrix (cross-checked 1:1 against Web of Life FW_003) and Table 1 parameters/TLs, 28 compartments pooled to 25 nodes (three penaeoid shrimp compartments and the Serranidae + Haemulidae families merged), 116 weighted diet-share edges; three self-loops omitted and diets disclosed as Benguela-literature/FishBase approximations.',
  },
  {
    name: 'Ross Sea Continental Shelf',
    href: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1764832/',
    note: 'Smith, Ainley & Cattaneo-Vietti 2007, Philosophical Transactions of the Royal Society B 362(1477):95–111 (open access); qualitative synthesis web from Fig. 5 and Table 2 with Mangal network 930 as scaffold. Toothfish corrected to Dissostichus mawsoni, DOM restored to dissolved organic matter (not Mangal\'s tilefish taxonomy tag), and Mangal\'s split of the single copepods/meroplankton box reunified: 24 functional groups and species with 38 qualitative edges; provenance composite.',
  },
  {
    name: 'Western Antarctic Peninsula (late 1990s baseline)',
    href: 'https://doi.org/10.1016/j.biocon.2020.108766',
    note: 'Dahood, de Mutsert & Watters 2020, Biological Conservation 251:108766; balanced Ecopath model from EcoBase #756 (input diet matrix and balanced trophic levels via official XML web-service data mirrored in GlobalPPREstimation\'s SOAP cache; live sirs host timed out). Composite model lineage (Hoover 2012 + Ballerini 2014 + Cornejo-Donoso & Antezana 2008, literature-updated and balance-adjusted), 35 groups pooled to 25 nodes with 114 weighted diet-share edges; published balanced TLs on unmerged groups and consumption-weighted TLs on merges.',
  },
  {
    name: 'Potter Cove',
    href: 'https://doi.org/10.6084/m9.figshare.4498715',
    note: 'Marina et al. 2018, Estuarine, Coastal and Shelf Science 200:141–151; site-specific literature link compilation from figshare 4498715 v4 Appendix_A.xlsx (309 per-link cited records) and Appendix_B.xlsx functional groups. All 64 inter-pool links qualitative across 23 nodes, normalising spelling variants and grouping along the source\'s Functional group column. The figshare deposit declares no license (attributed with author citation, not CC BY); composite provenance.',
  },
  {
    name: 'Cananéia Atlantic Forest Streams',
    href: 'https://doi.org/10.5281/zenodo.11242668',
    note: 'Saito et al. 2024, Journal of Animal Ecology 93(8):1022–1035, Zenodo 11242668 (CC BY 4.0); qualitative union of fish gut-content links (Original data) and literature input links (For_Ecodiet) across 5 rainforest headwater stretches, 25 nodes (8 species incl. literature-only Hoplias, 17 functional groups), authors taxonomic generalisations disclosed; posterior 61/307 matrix and weights are not in the open deposit.',
  },
  {
    name: 'Coorong South Lagoon',
    href: 'https://goyderinstitute.org/wp-content/uploads/2023/06/goyder_trs_22-11_ecosystems_models_food_web_coorong.pdf',
    note: 'Goldsworthy et al. 2022, Goyder Institute Technical Report 22/11 (open agency report, Crown copyright); Appendix C South Lagoon Ecopath diet matrix (44 consumer columns summing with Import to 1.000) and Table 4 balanced parameters, 48 groups pooled by model guilds to 25 nodes with 151 weighted edges. Baseline year 1984–85; external Import row and cannibalism/within-pool links omitted without renormalisation.',
  },
  {
    name: 'Port Phillip Bay',
    href: 'https://github.com/idocarmel1/GlobalPPREstimation/blob/7b2989fa2afce05130a198f67901d94c48cf7eec/common_reference_data/ecobase/models/431_431_Port_Phillip_Bay_(1994).json',
    note: 'Fulton & Smith 2002, Fisheries Centre Research Reports 10(2):83–93 (open book PDF at seaaroundus.org); balanced 34-group diet matrix of EcoBase #431 (dissemination_allow=true, official live host timed out, obtained from pinned GlobalPPREstimation mirror and cross-checked against Table 1 and Figure 1 of the open report). 299 positive cells = 15 self-loops + 284 links; composite diets assigned to numerous published reports; pooled to 25 nodes with 164 weighted edges, Import and cannibalism omitted without renormalisation.',
  },
  {
    name: 'Lerderderg River (Site A, May 1985)',
    href: 'https://mangal.io/api/v2/network/1089',
    note: 'Closs & Lake 1994, Ecological Monographs 64(1):1–21, DOI 10.2307/2937053; Mangal network 1089 (dataset closs_1994, Site A, 1985-05-01) downloaded via Mangal API. All 21 source compartments kept 1:1 with 50 qualitative links (Mangal rows are binary presence/absence observations; node_from is consumer, node_to is resource).',
  },
  {
    name: 'Moreton Bay (1990 baseline)',
    href: 'https://doi.org/10.1371/journal.pone.0144543',
    note: 'Fondo, Chaloupka, Heymans & Skilleter 2015, PLOS ONE 10(12):e0144543 (open access, CC BY 4.0); S2 supplement Tables B, D and E and EcoBase #730 (1990 MB1 model with discards, cross-checked 1:1 via EcoBase record mirror). 18 functional groups kept 1:1 with 51 weighted diet-share edges (5 cannibalism self-loops and external Import shares of 0.20 for turtles and 0.15 for prawns omitted without renormalisation); published Table D trophic levels and biomasses.',
  },
  {
    name: 'Mulgrave River (Wet Tropics)',
    href: 'https://mangal.io/api/v2/network/1488',
    note: 'Rayner, Pusey, Pearson & Godfrey 2010, Marine and Freshwater Research 61(8):909–917, DOI 10.1071/MF09202; Mangal network 1488 downloaded via Mangal API. 66 source records (32 fish consumers and 34 prey items from gut-content and isotope study) pooled along fish family/order guilds and prey taxonomy into 24 functional-group/species nodes with 82 qualitative links (100% qualitative presence/absence; generic Fish prey pool kept separate from named fish species).',
  },
  {
    name: 'Tasmanian Seamounts Marine Reserve',
    href: 'https://github.com/idocarmel1/GlobalPPREstimation/blob/7b2989fa2afce05130a198f67901d94c48cf7eec/common_reference_data/ecobase/models/407_407_Tasmanian_Seamounts_Marine_Reserve_(1992).json',
    note: 'Bulman, Butler & Condie 2002 report to CSIRO Marine Research, Environment Australia and FRDC, A trophodynamic model for the Tasmanian Seamounts Marine Reserve (1992–1996 baseline; orange roughy and cold-water corals); balanced 25-group diet matrix of EcoBase #407 (dissemination_allow=true; official EcoBase host timed out globally on 2026-12-26, so official SOAP responses were obtained from the pinned GlobalPPREstimation mirror and cross-checked against AquaNet\'s graphml export and balanced trophic levels). All 25 groups kept 1:1 with 110 weighted diet-share links (114 positive cells minus 4 cannibalism self-loops; external Import shares of 0.20, 0.50 and 0.20 for pelagic sharks, tunas/billfishes and large pelagic fishes omitted without renormalisation); official balanced trophic levels and biomass (t/km² wet weight).',
  },
  {
    name: 'Tasmanian Waters',
    href: 'https://github.com/idocarmel1/GlobalPPREstimation/blob/7b2989fa2afce05130a198f67901d94c48cf7eec/common_reference_data/ecobase/models/703_703_Tasmanian_waters_(1993).json',
    note: 'Watson et al. 2013, Ecological Modelling 264:115-129 (DOI 10.1016/j.ecolmodel.2012.05.008; open author PDF at ecomarres.com/downloads/CERF.pdf); balanced 47-group diet matrix of EcoBase #703, with literature-derived diets disclosed (dissemination_allow=true; official EcoBase host timed out on 2026-12-26, so official SOAP-derived JSON was obtained from the pinned GlobalPPREstimation mirror, object-identical to model_diet_datas.json and cross-checked against Table 1 TLs/biomasses and Table 4 flow totals of the paper). 47 groups pooled along source guilds to 25 functional-group nodes with 144 weighted diet-share edges (334 positive cells = 321 off-diagonal links + 13 self-loops; within-pool and external Import shares omitted without renormalisation, Q = B×Q/B-weighted merges); official balanced trophic levels (Q-weighted on merges) and area-averaged biomass (t/km² wet weight).',
  },
  {
    name: 'Caeté Mangrove Estuary',
    href: 'https://github.com/idocarmel1/GlobalPPREstimation/blob/7b2989fa2afce05130a198f67901d94c48cf7eec/common_reference_data/ecobase/models/189_189_North_Brazil_(1970).json',
    note: 'Wolff, Koch & Isaac 2000, Estuarine, Coastal and Shelf Science 50(6):789–803 (DOI 10.1006/ecss.2000.0611); 19-compartment Ecopath model of EcoBase #189, using literature from other mangrove systems "North Brazil" (1970–1990, dissemination_allow=true; official EcoBase host timed out on 2026-12-27, so the official record was obtained from the pinned GlobalPPREstimation mirror, diet-verified against model_diet_datas.json and cross-checked against the original published diet matrix reprinted as Table 2 p. 75 of Wolff 2006, Rev. Biol. Trop. 54(Supl. 1):69–86, open PDF). 19 compartments kept 1:1 with 71 weighted diet-share edges (74 positive cells minus 3 cannibalism self-loops, not renormalised; Import = 0). EcoBase #189 was autobalanced (EE>1 in Mammals and Birds); it matches Table 2\'s 70 off-diagonal links plus 1 autobalancer-added Birds→Mammals link and small mammal/bird weight adjustments — all disclosed in the web licenseNote and node descriptions. Official balanced trophic levels (2 d.p.) and domain biomass (t/km² wet weight, omitted for placeholder Detritus B); 6 omnivory trophic-level inversions retained and documented.',
  },
  {
    name: 'Potreirinho Creek',
    href: 'https://mangal.io/api/v2/network/1530',
    note: 'Motta & Uieda 2005, Austral Ecology 30(1): 58–73; qualitative gut-content/literature web via Mangal network 1530.',
  },
  {
    name: 'São Paulo Tide Pool CGP3',
    href: 'https://doi.org/10.1371/journal.pone.0200066',
    note: 'Mendonça et al. 2018, PLOS ONE 13(7): e0200066; pool CGP3 via GATEWAy v1.0 (CC BY 4.0), qualitative links.',
  },
  {
    name: 'Ubatuba Tide Pool PGUBP3',
    href: 'https://doi.org/10.1371/journal.pone.0200066',
    note: 'Mendonça et al. 2018, PLOS ONE 13(7): e0200066; pool PGUBP3 via GATEWAy v1.0 (CC BY 4.0), qualitative links.',
  },
  {
    name: 'Rocas Atoll Reef (2012 baseline)',
    href: 'https://doi.org/10.1007/s10021-021-00691-z',
    note: 'Capitani et al. 2022, Ecosystems 25(4):843–857; balanced 2012 Ecopath model via EcoBase #758, with diets from earlier studies and other models (official-dump mirror; live EcoBase down at build time), 28 groups pooled to 25 nodes with consumption-weighted merges; 4 cannibalism self-loops and external Import (up to 60.3% for seabirds) omitted without renormalization.',
  },
  {
    name: 'Sirinhaém River Estuary (2013)',
    href: 'https://doi.org/10.1016/j.jmarsys.2018.02.007',
    note: 'Lira et al. 2018, Journal of Marine Systems 182:31–45 (open Archimer AAM, Table 5 cross-checked against EcoBase #743); 25 functional groups at 1:1 model resolution, 153 weighted diet-share edges; one zooplankton self-loop and small snook/jack Import shares omitted without renormalization.',
  },
  {
    name: 'Sítios Novos Reservoir (EcoBase #744 static model)',
    href: 'https://doi.org/10.1007/s10750-017-3432-8',
    note: 'Bezerra et al. 2018, Hydrobiologia 817(1):475–489 (open UFRN PDF for site/story); matrix from mass-balanced EcoBase #744 via official-dump mirror (31 groups, static 2011 snapshot without drought forcing time series), pooled to 25 nodes by merging Arapaima stanzas and juvenile/adult cohorts only; Import and one insect self-loop omitted without renormalization.',
  },
  {
    name: 'Ceará Tide Pool GJBP1 (Guajirú)',
    href: 'https://doi.org/10.1371/journal.pone.0200066',
    note: 'Mendonça et al. 2018, PLOS ONE 13(7):e0200066 (links compiled from published diets in S1 Text; composite badge) via GATEWAy v1.0 (CC BY 4.0); single pool GJBP1 (40 taxa, 12 self-loops omitted) collapsed to its 25 trophic species with 123 qualitative edges — zero novel links and zero cross-group link loss.',
  },
  {
    name: 'Bridge Brook Lake',
    href: 'https://mangal.io/api/v2/network/1222',
    note: 'Havens 1992, Science 257(5073):1107–1109 (links literature-assigned presence/absence, unquantified) via open Mangal dataset 15, network 1222 (sampled 1984-06-01, pin 43.6, -74.6625); 75 source taxa pooled to 24 taxonomic/functional guild nodes with 96 qualitative edges (11 within-pool links omitted: 5 self-loops and 6 cross-member cyclopoid links).',
  },
  {
    name: 'Broadstone Stream',
    href: 'https://github.com/cran/cheddar/blob/master/data/pHWebs.RData',
    note: 'Layer, Riede, Hildrew & Woodward 2010, Advances in Ecological Research 42:265–299 (links from gut contents plus literature and taxonomic-similarity inference, unquantified; composite badge); pHWebs$Broadstone via cheddar (BSD-2-Clause), 25 source taxa losslessly pooled to 18 nodes with 86 qualitative edges (6 cannibalism self-loops omitted).',
  },
  {
    name: 'Upper Peirce Reservoir (Singapore)',
    href: 'https://doi.org/10.3897/bdj.10.e86192',
    note: 'Wilkinson et al. 2022, Biodiversity Data Journal 10:e86192 (CC BY 4.0); Reservoir 6 predation matrix from publisher Supplementary material 2, 22 nodes at source resolution with 101 weighted edges (0% qualitative). Weights are simmr isotope-mixing-model posterior medians, pruned and renormalised — model estimates with odd plant-heavy fish diets disclosed, not direct gut-content fractions. Composite because literature supplied the invertebrate prey pools.',
  },
  {
    name: 'Herschel Island Tundra',
    href: 'https://networks.skewed.de/net/gateway_foodwebs',
    note: 'Legagneux et al. 2014, Nature Climate Change 4:379–383 (doi:10.1038/nclimate2168; links synthesized from field/literature diets, composite badge) via GATEWAy v1.0 component Herschel (Brose 2018, CC BY 4.0); 23 source nodes 1:1 with 55 qualitative links (no aggregation), arthropods TL-1 quirk from 0 recorded diet links.',
  },
  {
    name: 'Eastern Scotian Shelf 1980–1985',
    href: 'https://publications.gc.ca/collections/collection_2012/mpo-dfo/Fs97-6-2520-eng.pdf',
    note: 'Bundy 2004, Can. Tech. Rep. Fish. Aquat. Sci. 2520 (open PDF); pre-collapse 1980–1985 snapshot from Table 59 Final Diet Input (all 1,480 cells cross-checked against mass-balanced EcoBase #40 deposit via pinned GlobalPPREstimation mirror, live EcoBase timed out; dissemination_allow=true). 39 groups pooled to 25 functional groups along source stanzas/guilds, 245 weighted diet-share edges; 14 cannibalism self-loops, 9 within-pool cross-links and external Import (up to 41.8% on Trans. Pels) omitted without renormalisation; official balanced TLs (Table 61-verified) and standing biomass (t/km² wet weight).',
  },
  {
    name: 'Newfoundland–Labrador Shelf 2J3KL (1985–1987)',
    href: 'https://github.com/idocarmel1/GlobalPPREstimation/blob/7b2989fa2afce05130a198f67901d94c48cf7eec/common_reference_data/ecobase/models/655_655_Canada,_Grand_Banks_of_Newfoundland_(1985).json',
    note: 'Bundy 2002, Fisheries Centre Research Reports 10(1):13–21 (DOI 10.14288/1.0074796); canonical balanced diet matrix of EcoBase #655 (dissemination_allow=true, obtained from pinned GlobalPPREstimation mirror because live EcoBase timed out and UBC PDF stream bot-challenged; field-identical to model_diet_datas.json). 31 groups / 278 raw positive cells (269 off-diagonal + 9 self-loops), 0 Import; 31→25 pooling to 25 functional-group nodes with 189 weighted diet-share edges (Q = B×Q/B-weighted consumer merges, not renormalised); official balanced TLs (recursion-verified to <1e-6) and biomass (t/km² wet weight).',
  },
  {
    name: 'Northern Gulf of St. Lawrence 1985–1987',
    href: 'https://publications.gc.ca/collections/collection_2012/mpo-dfo/Fs97-6-2497-eng.pdf',
    note: 'Morissette et al. 2003, Can. Tech. Rep. Fish. Aquat. Sci. 2497 (open PDF for group list/period, Table 1 pp. 7–8); matrix = canonical mass-balanced EcoBase #116 deposit via pinned GlobalPPREstimation mirror (dissemination_allow=true, not report Tables 2–17 Mean/Min/Max/Est variants and not EcoBase #462). 32 groups / 277 raw positive cells (267 off-diagonal + 10 self-loops), 0 Import; pooled to 25 functional-group nodes (four seal species and cod size stanzas kept separate) with 177 weighted diet-share edges; official balanced TLs (recursion-verified) and biomass (t/km² wet weight).',
  },
  {
    name: 'St. Lawrence Tide Pool PP2I3 (Pointe-au-Père)',
    href: 'https://doi.org/10.1371/journal.pone.0200066',
    note: 'Mendonça et al. 2018, PLOS ONE 13(7):e0200066; single cold-water pool PP2I3 (Pointe-au-Père) via GATEWAy v1.0 (CC BY 4.0, DOI 10.25829/idiv.283-3-756; composite badge — literature-compiled diets, methodology blank). 23 source taxa built 1:1 with zero merges/splits; 86 unique non-self qualitative links after omitting 7 self-loops (links mapped consumer→resource reversed to prey→predator); curator structural prey-averaged trophic levels.',
  },
  {
    name: 'White River Sphagnum Fen Soil',
    href: 'https://doi.org/10.1016/j.soilbio.2024.109413',
    note: 'Barreto, Buchkowski & Lindo 2024, Soil Biology and Biochemistry 193:109413; open publisher supplement Tables S1–S4 (https://ars.els-cdn.com/content/image/1-s2.0-S0038071724001020-mmc1.docx). Sphagnum fen Control scenario at 1:1 source resolution (18 functional groups: 16 trophic groups + 2 detritus pools) with 36 weighted diet-share edges from Table S4 Sphagnum Control modeled carbon fluxes (EMF vector text extracted by exact cell alignment); weights are flux-derived intake shares, not Table S2 feeding preferences. Composite badge, because the study combines site-measured biomasses, literature-assigned links and modeled fluxes (not pairwise plot observations); Table S2 row discrepancies and pin conflict disclosed.',
  },
  {
    name: 'Northern South China Sea Continental Shelf (1970s)',
    href: 'https://doi.org/10.14288/1.0074894',
    note: 'Cheung 2007 UBC PhD thesis (repository Issued 2011); EcoBase model #410 (1970s baseline, dissemination_allow=true, obtained from pinned GlobalPPREstimation mirror commit da23a5c2 because live EcoBase timed out). 38 groups pooled to 25 functional-group nodes with zero group splits (9 guild/stanza merges + 16 1:1 compartments) and 225 weighted diet-share edges (0% qualitative; all positive source weights incl. trace cells kept, rounded 6 d.p.). 16 cannibalism self-loops and 20 within-pool cross-links omitted without renormalisation (per-node emitted sums disclosed; all diet_imp=0); Q = B×Q/B consumption weighting for merged diets and official balanced TLs (recursion-matched to 0.00063); wet-weight biomass t/km²; verbatim source label quirks (Pinnipeds 35, Demesral fish) disclosed.',
  },
  {
    name: 'Danjiangkou Reservoir',
    href: 'https://doi.org/10.3390/fishes10110576',
    note: 'Huang et al. 2025, Fishes 10(11):576 (open access, CC BY 4.0); 2022–2023 Ecopath model of the South-to-North Water Diversion Middle Route source reservoir. Table 2 diet matrix and Table 3 parameters, 22 groups kept 1:1 at source resolution with 114 weighted diet-share edges (0% qualitative, no self-loops); columns 6 and 7 (printed cell sum 1.045 vs printed Sum 1.000) proportionally renormalised to 1.000. Weights are simmr stable-isotope estimates validated/corrected with stomach data and balancing, not raw gut fractions.',
  },
  {
    name: 'Lake Qiandaohu',
    href: 'https://doi.org/10.1016/j.ecolmodel.2006.11.028',
    note: 'Liu, Chen, Li & Chen 2007, Ecological Modelling 203(3–4):279–289 (closed access; matrix obtained via Mangal ecological interactions database, dataset 101 / network 1473, https://mangal.io/api/v2/network/1473). 16 compartments kept 1:1 with 48 weighted diet-share edges after omitting 2 cannibalism/self-loop links and renormalising their 2 consumers; trophic levels computed from the Mangal diet matrix (Mangal publishes no per-group TLs or biomass). Composite: diet origins include literature and balancing.',
  },
  {
    name: 'River Cam Fish Community',
    href: 'https://doi.org/10.2307/1604',
    note: 'Hartley 1948, Journal of Animal Ecology 17(1):1–14 (closed print; matrix via Mangal network 1520, dataset 136, https://mangal.io/api/v2/network/1520). 22 source categories kept 1:1 (8 fish species nodes, 14 genus/family/order or source-pooled functional groups) with 48 qualitative field-observation and gut-content links (100% qualitative); empirical badge; Mangal false taxon links on common fish names disregarded and structural TLs computed.',
  },
  {
    name: 'Yellow River Estuary',
    href: 'https://doi.org/10.3354/aei00430',
    note: 'Zhao et al. 2022, Aquaculture Environment Interactions 14:147–161 (open CC BY 4.0 publisher PDF and supplement); Ecopath model of bivalve aquaculture carrying capacity (24 groups kept 1:1, printed Table 1 trophic levels and biomass, 90 weighted edges after omitting 7 cannibalism self-loops and 10 "<1%" trace cells and renormalising integer shares to 1.000 per diet; literature-assembled diets and mixed biomass sources disclosed).',
  },
  {
    name: 'Great Slave Lake',
    href: 'https://publications.gc.ca/collections/collection_2015/mpo-dfo/Fs97-6-3138-eng.pdf',
    note: 'Janjua & Tallman 2015, Canadian Technical Report of Fisheries and Aquatic Sciences 3138 (open Government of Canada PDF, Crown copyright; no DOI). Mass-balanced whole-lake Ecopath model (snapshot ~1985–1995, preliminary results; 19 groups kept 1:1 as 9 species and 10 functional-group nodes, Table 2 TL and biomass verbatim). Table 3 gives 77 weighted diet-share edges (0% qualitative) after omitting 3 self-loops (pike 0.01, walleye 0.05, zooplankton 0.10) and external Import without renormalization (grayling 0.37, chub 0.20, pike 0.02, lake trout 0.01); diets compiled from lake literature and slightly adjusted to balance.',
  },
  {
    name: 'River Rheidol Main Stream',
    href: 'https://doi.org/10.2307/1525',
    note: 'Jones 1950, Journal of Animal Ecology 19(2):159–174 (closed print; matrix via Mangal network 1524, dataset 140, https://mangal.io/api/v2/network/1524). 25 source categories kept 1:1 (15 genus-level and 10 broader-taxon or non-living basal functional groups) with 131 qualitative gut-content links (100% qualitative); empirical badge; Mangal false taxonomy links (Green algae → moth Archanara algae, Cladocera → snakefly Dilar nevadensis) ignored and unresolved Oreonectes label disclosed unmerged; structural TLs computed (1 omnivory inversion, Isoperla 2.89 eating Polycentropus 3.26, explained).',
  },
  {
    name: 'Barra del Chuy Sandy Beach',
    href: 'https://doi.org/10.1016/j.ecolmodel.2010.08.027',
    note: 'Lercari, Bergamino & Defeo 2010, Ecological Modelling 221(23):2751–2759. The paper is behind a paywall, so the balanced diet table of its free supplement was used. 20 nodes and 59 weighted links. Composite badge, because the source is a model and its free part does not say where the diets come from.',
  },
  {
    name: 'Gulf of Gabès',
    href: 'https://doi.org/10.1016/j.jmarsys.2013.04.017',
    note: 'Hattab et al. 2013, Journal of Marine Systems 128:159–174. The diet table of the supplement was used. 41 groups are pooled into 25 nodes with 157 weighted links. Composite badge, because the model’s diets come from many studies.',
  },
  {
    name: 'Sumatra Lowland Rainforest',
    href: 'https://doi.org/10.1038/s41586-024-07083-y',
    note: 'Potapov et al. 2024, Nature 627(8002):116–122 (CC BY 4.0; data and program on figshare). The program was run for the 8 rainforest sites. 62 source groups are pooled into 25 nodes with 230 weighted links. Composite badge, because the links come from a model fed with field measurements and published food preferences.',
  },
  {
    name: 'Volcán Barva Forest Mammals',
    href: 'https://doi.org/10.1038/s41598-024-57500-5',
    note: 'Beaudrot et al. 2024, Scientific Reports 14:6965 (CC BY 4.0). One of the 15 forests in the paper, Volcán Barva in Costa Rica. 19 mammal species and 42 links without weights. Composite badge, because the links come from published diet studies.',
  },
  {
    name: 'Lake Malawi',
    href: 'https://doi.org/10.14288/1.0074834',
    note: 'Nsiku 1999, M.Sc. thesis, University of British Columbia (could not be opened here; links from the CC BY 4.0 GATEWAy v1.0 database, food web Lake Malawi). 27 source entries are grouped into 25 nodes with 128 qualitative links. Composite badge, because the origin of each diet could not be checked.',
  },
  {
    name: 'Icelandic Waters',
    href: 'https://www.hafogvatn.is/static/research/files/modelling-the-food-web-in-icelandic-waters.pdf',
    note: 'Sonjudóttir, Sturludóttir & Elvarsson 2024, report HV 2024-08 of the Marine and Freshwater Research Institute (open). Diets from Tables 30–32. 38 model groups are shown as 25 nodes with 204 weighted links. Composite badge, because gaps in the institute’s own stomach data were filled from other studies.',
  },
  {
    name: 'Northern Humboldt Current',
    href: 'https://doi.org/10.1016/j.pocean.2008.10.007',
    note: 'Tam et al. 2008, Progress in Oceanography 79(2–4):352–365 (open copy at AWI). Diets from Table 3, cold year 1995–96 only. 33 model groups are shown as 25 nodes with 110 weighted links. Composite badge, because some diets come from earlier studies.',
  },
  {
    name: 'Independencia Bay',
    href: 'https://doi.org/10.1016/j.pocean.2008.10.006',
    note: 'Taylor et al. 2008, Progress in Oceanography 79(2–4):336–351. The 1996 diet table of the paper was used, the year before a strong El Niño. 20 nodes and 73 weighted links. Composite badge, because the model’s diets come partly from literature and were adjusted by a computer.',
  },
  {
    name: 'Sechura Bay',
    href: 'https://doi.org/10.1007/s10152-007-0093-4',
    note: 'Taylor et al. 2008, Helgoland Marine Research 62(Suppl 1):S15–S32. The 1996 diet table of the paper was used. 21 nodes and 75 weighted links. Composite badge, because the model’s diets come partly from literature and were adjusted by a computer.',
  },
  {
    name: 'Faroe Islands Shelf',
    href: 'https://doi.org/10.1016/j.ecolmodel.2003.09.020',
    note: 'Zeller & Reinert 2004, Ecological Modelling 172(2–4):403–420 (open copy at VLIZ). Diets from Table 2. All 20 model groups are kept with 119 weighted links. Composite badge, because the diets were gathered from other models, FishBase and published studies.',
  },
  {
    name: 'Zackenberg Valley',
    href: 'https://doi.org/10.1002/ece3.1647',
    note: 'Wirta et al. 2015, Ecology and Evolution 5(17):3842–3856 (CC BY). Links from Table S1. Food plants of the caterpillars from Roslin et al. 2013, PLoS ONE 8(6):e67367. 136 animals and plants are grouped into 25 nodes with 86 qualitative links. Composite badge, because the animal links and the plant links come from different studies.',
  },
  {
    name: 'Svalbard Tundra & Sea',
    href: 'https://doi.org/10.1002/ece3.73318',
    note: 'Zhemchuzhnikov et al. 2026, Ecology and Evolution 16(4):e73318 (CC BY 4.0). A summary of about a hundred years of studies on Svalbard, not one place. 24 nodes and 61 links without weights. Composite badge, because the links come from many studies.',
  },
  {
    name: 'Lake Trichonis',
    href: 'https://doi.org/10.3390/w13233329',
    note: 'Petriki et al. 2021, Water 13(23):3329 (CC BY 4.0). Diets from Table A4. All 22 model groups are kept with 109 weighted links. Food taken outside the lake is left out, which is most of the diet for the water birds. Composite badge, because the diets were gathered from several studies.',
  },
  {
    name: 'Pagasitikos Gulf',
    href: 'https://doi.org/10.3389/fmars.2019.00648',
    note: 'Dimarchopoulou et al. 2019, Frontiers in Marine Science 6:648 (CC BY 4.0). 31 groups are pooled into 25 nodes with 168 weighted links. In the printed diet table two columns stand one row too high and were moved down. Composite badge, because the model’s diets come from many studies.',
  },
  {
    name: 'Thermaikos Gulf',
    href: 'https://doi.org/10.1016/j.ecss.2021.107667',
    note: 'Dimarchopoulou et al. 2022, Estuarine, Coastal and Shelf Science 264:107667. The diet table of the supplement was used. 33 groups are pooled into 25 nodes with 169 weighted links. Composite badge, because the model’s diets come from many studies.',
  },
  {
    name: 'Gulf of Corinth',
    href: 'https://doi.org/10.1016/j.dsr.2025.104466',
    note: 'Raptis et al. 2025, Deep Sea Research Part I 218:104466. The diet table of the supplement was used. 39 groups are pooled into 25 nodes with 183 weighted links. Composite badge, because the model’s diets come from many studies.',
  },
  {
    name: 'Gearagh Forest Floor',
    href: 'https://doi.org/10.1016/B978-0-12-381363-3.00004-6',
    note: 'McLaughlin, Jonsson & Emmerson 2010, Advances in Ecological Research 42:171–264 (paywalled; links from the CC BY 4.0 GATEWAy v1.0 database, food web Gearagh). 122 source entries are grouped into 25 nodes with 112 qualitative links. Composite badge, because 372 of the 383 source links come from published accounts.',
  },
  {
    name: 'South Georgia Shelf',
    href: 'https://doi.org/10.1016/j.dsr2.2011.09.001',
    note: 'Hill, Keeble, Atkinson & Murphy 2012, Deep-Sea Research Part II 59–60:237–252 (open accepted copy at NERC). Diets from Tables 4a and 4b. 31 model groups are shown as 25 nodes with 121 weighted links. Food taken beyond the shelf is left out, which is most of the diet for some seals and birds. Composite badge, because the diets were gathered from several studies.',
  },
  {
    name: 'Southern Scotia Sea',
    href: 'https://doi.org/10.1007/BF01681980',
    note: 'Hopkins et al. 1993, Polar Biology 13(6):389–397. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 56 groups are pooled into 24 nodes with 109 links without weights.',
  },
  {
    name: 'Falkland Shelf',
    href: 'https://doi.org/10.1017/S0025315423000887',
    note: 'Büring et al. 2024, Journal of the Marine Biological Association of the United Kingdom 104:e2 (CC BY 4.0). The diet table of the supplement was used. 35 groups are pooled into 25 nodes with 157 weighted links. Composite badge, because the model’s diets come from many studies.',
  },
  {
    name: 'Sanak Island Shore',
    href: 'https://doi.org/10.1038/srep21179',
    note: 'Dunne et al. 2016, Scientific Reports 6:21179 (CC BY 4.0; links from the Netzschleuder copy of the data, intertidal web). 235 source groups are grouped into 25 nodes with 238 qualitative links. Composite badge, because the links were gathered from many sources.',
  },
  {
    name: 'Narragansett Bay',
    href: 'https://doi.org/10.3354/meps13505',
    note: 'Innes-Gold et al. 2020, Marine Ecology Progress Series 654:17–33. The 2014–2018 diet table of the paper was used. 15 nodes and 67 weighted links. Composite badge, because the diets come from many published studies.',
  },
  {
    name: 'Northeastern Venezuela Shelf',
    href: 'https://s3-us-west-2.amazonaws.com/legacy.seaaroundus/doc/Researcher%20Publications/dpauly/PDF/1993/Books%20and%20Chapters/TrophicModelsAquaticEcosystems.pdf',
    note: 'Mendoza 1993, in ICLARM Conference Proceedings 26, pp. 285–297 (open scan). Diets from Table 4. All 16 model groups are kept with 61 weighted links. Composite badge, because the diets were gathered from many studies.',
  },
  {
    name: 'Llanos Streams',
    href: 'https://doi.org/10.1590/1982-0224-20160125',
    note: 'Peterson et al. 2017, Neotropical Ichthyology 15(2):e160125. The gut contents of 66 kinds of fish from two streams, in the supplement of the paper, were used. 25 nodes and 158 weighted links; the pools were chosen by the curator. Empirical badge, because every link comes from guts that the source team opened.',
  },
  {
    name: 'Leyte Gulf Reefs',
    href: 'https://doi.org/10.18783/cddj.v003.i01.a01',
    note: 'Tan, Anticamara & Villanueva 2018, Climate, Disaster and Development Journal 3(1):1–12 (open). Diets from Table 2, Model 1. All 18 model groups are kept with 96 weighted links. Composite badge, because the diets come from FishBase and from models of similar reefs.',
  },
  {
    name: 'Laguna de Bay in the Fish Pen Years, 1980',
    href: 'https://hdl.handle.net/20.500.12348/2905',
    note: 'Delos Reyes 1993, in Trophic Models of Aquatic Ecosystems, ICLARM Conference Proceedings 26:74–84. 16 nodes and 52 weighted links. The printed diet table has slipped columns, which were put back with the help of the paper’s own flow diagram. Composite badge, because the model’s data come from literature.',
  },
  {
    name: 'Visayan Sea',
    href: 'https://doi.org/10.3389/fmars.2023.1099400',
    note: 'Bacalso, Romagnoni & Wolff 2023, Frontiers in Marine Science 10:1099400 (CC BY 4.0). 33 groups are pooled into 25 nodes with 190 weighted links. Composite badge, because the model’s diets come from several studies.',
  },
  {
    name: 'Bolinao Reef Flat',
    href: 'https://hdl.handle.net/20.500.12348/2905',
    note: 'Aliño et al. 1993, ICLARM Conference Proceedings 26:252–258. The source has no diet table, so the links were traced from its flow drawing (Fig. 2). One line was moved, because Table 2 of the same paper contradicts it. 26 groups are pooled into 25 nodes with 98 weighted links. Composite badge, because most diets come from reefs elsewhere.',
  },
  {
    name: 'Porto da Cruz Tide Pool',
    href: 'https://doi.org/10.1371/journal.pone.0200066',
    note: 'Mendonça et al. 2018, PLOS ONE 13(7):e0200066 (CC BY; links from the CC BY 4.0 GATEWAy v1.0 database, pool PC1P1). One pool at Porto da Cruz is shown. All 22 source nodes are kept with 88 qualitative links. Composite badge, because the diets were taken from published studies.',
  },
  {
    name: 'Cape Verde Shelf',
    href: 'http://www.seaaroundus.org/doc/publications/books-and-reports/2004/Palomares-et-al-west-africa-ecosystems.pdf',
    note: 'Stobberup, Ramos & Coelho 2004, Fisheries Centre Research Reports 12(7):39–56. 31 groups are pooled into 25 nodes with 160 weighted links. Composite badge, because the model’s diets come from many studies.',
  },
  {
    name: 'Madeira Open Ocean',
    href: 'https://doi.org/10.1016/j.marenvres.2024.106382',
    note: 'Romero et al. 2024, Marine Environmental Research 195:106382. The diet table of the supplement was used. 51 groups are pooled into 25 nodes with 136 weighted links. Composite badge, because the model’s diets come from many studies.',
  },
  {
    name: 'Azores Open Ocean (1997)',
    href: 'https://doi.org/10.3389/fmars.2016.00245',
    note: 'Morato et al. 2016, Frontiers in Marine Science 3:245 (CC BY). The supplement describes every diet in words. These are the starting diets, before the model was balanced. 45 groups are pooled into 25 nodes with 163 weighted links. Composite badge, because many diets come from an earlier model and from other seas.',
  },
  {
    name: 'Mondego Eelgrass Meadow',
    href: 'https://doi.org/10.1016/j.ecolmodel.2010.12.010',
    note: 'Baeta et al. 2011, Ecological Modelling 222(6):1209–1221 (paywalled; diets from web 259 of the open GlobalWeb database, checked against Mangal network 1066). One of six models is shown, the eelgrass meadow in 2001–02. All 24 model groups are kept with 98 weighted links. Composite badge, because the origin of each diet could not be checked.',
  },
  {
    name: 'Lourinhã Coast Tide Pool',
    href: 'https://doi.org/10.1371/journal.pone.0200066',
    note: 'Mendonça et al. 2018, PLOS ONE 13(7):e0200066. The digital copy of one pool in the GATEWAy database was used. 23 nodes and 100 links without weights. Composite badge, because the paper took the links from published literature.',
  },
  {
    name: 'Portuguese Continental Shelf',
    href: 'https://doi.org/10.3354/meps12724',
    note: 'Veiga-Malta et al. 2019, Marine Ecology Progress Series 617–618:323–340. The diet table of the supplement was used. 33 groups are pooled into 25 nodes with 175 weighted links. Composite badge, because the model’s diets come from many studies.',
  },
  {
    name: 'Xin-Huwei River Estuary',
    href: 'https://doi.org/10.1371/journal.pone.0165283',
    note: 'Pan et al. 2016, PLOS ONE 11(10):e0165283 (CC BY 4.0). Diets from Table S4, Xin-Huwei model only. All 19 model groups are kept with 78 weighted links. Composite badge, because the diets were taken from other studies.',
  },
  {
    name: 'Tapong Bay Lagoon',
    href: 'https://doi.org/10.1016/j.marenvres.2006.03.003',
    note: 'Lin et al. 2006, Marine Environmental Research 62(1):61–82. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 18 nodes and 84 weighted links. Composite badge, because the source is a balanced model.',
  },
  {
    name: 'Lake Malawi Rocky Shore',
    href: 'https://doi.org/10.1111/j.1469-7998.1959.tb05521.x',
    note: 'Fryer 1959, Proceedings of the Zoological Society of London 132(2):153–281 (paywalled; food web from the open Mangal network 1466, checked against web 38 of the open GlobalWeb database). 39 source nodes are grouped into 25 with 68 qualitative links. One link marked as uncertain is left out.',
  },
  {
    name: 'Oxshott Heath Pines',
    href: 'https://doi.org/10.2307/2256021',
    note: 'Richards 1926, Journal of Ecology 14(2):244–281 (paywalled; food web from the open Mangal network 1566, checked against web 151 of the open GlobalWeb database). All 23 source nodes are kept with 48 qualitative links.',
  },
  {
    name: 'Welsh Dee Tributaries',
    href: 'https://doi.org/10.2307/1599',
    note: 'Badcock 1949, Journal of Animal Ecology 18(2):193–208. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 36 groups are pooled into 25 nodes with 93 links without weights.',
  },
  {
    name: 'Yorkshire River Beds, 1929',
    href: 'https://doi.org/10.2307/2256044',
    note: 'Percival & Whitehead 1929, Journal of Ecology 17(2):282–314. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 61 groups are pooled into 25 nodes with 71 links without weights. Composite badge, because the database does not say how each link was found.',
  },
  {
    name: 'Hardknott Gill',
    href: 'https://doi.org/10.1016/B978-0-12-381363-3.00005-8',
    note: 'Layer et al. 2010, Advances in Ecological Research 42:265–299. The digital copy in the GATEWAy database was used. 42 groups are pooled into 25 nodes with 112 links without weights. Composite badge, because the links come from published accounts.',
  },
  {
    name: 'Mill Stream',
    href: 'https://doi.org/10.1016/B978-0-12-381363-3.00005-8',
    note: 'Layer et al. 2010, Advances in Ecological Research 42:265–299. The digital copy in the GATEWAy database was used. 82 groups are pooled into 25 nodes with 193 links without weights. Composite badge, because the links come from published accounts.',
  },
  {
    name: 'Mount Batten Rock Pool',
    href: 'https://doi.org/10.1371/journal.pone.0200066',
    note: 'Mendonça et al. 2018, PLOS ONE 13(7):e0200066. The digital copy of one pool in the GATEWAy database was used. 19 nodes and 83 links without weights. Composite badge, because the paper took the links from published literature.',
  },
  {
    name: 'North Sea in 1981',
    href: 'https://www.aqua.dtu.dk/-/media/56720210475242fba5d937efba37a577.pdf',
    note: 'Christensen 1995, Dana 11(1):1–28. 29 groups are pooled into 25 nodes with 103 weighted links. Composite badge, because many diets come from earlier studies or qualified guesses.',
  },
  {
    name: 'Western English Channel (1994)',
    href: 'https://figshare.le.ac.uk/articles/thesis/Modelling_trophic_interactions_fishing_and_climatic_variations_affecting_the_western_English_Channel_ecosystem/10164158',
    note: 'Araújo 2006, PhD thesis, University of Leicester. The 1994 diet table of the thesis was used. 52 groups are pooled into 25 nodes with 168 weighted links. Composite badge, because the model’s diets come from many studies.',
  },
  {
    name: 'Tropical Open Ocean',
    href: 'https://mangal.io/api/v2/network/103',
    note: 'Parin 1970, Ichthyofauna of the Epipelagic Zone (not open; food web from the open Mangal network 103, checked against web 41 of the open GlobalWeb database). All 19 source nodes are kept with 52 qualitative links. The map pin stands for the tropical open ocean in general. Composite badge, because this is a general picture from a review book.',
  },
  {
    name: 'Eastern Tropical Pacific Tuna Grounds',
    href: 'https://www.iattc.org/GetAttachment/e121271c-ffc6-4fbd-9451-b95b6cd5163b/Vol-22-No-3-2003-OLSON,-ROBERT-J-,-and-GEORGE-W-WATTERS_A-model-of-the-pelagic-ecosystem-in-the-eastern-tropical-Pacific-Ocean.pdf',
    note: 'Olson & Watters 2003, Inter-American Tropical Tuna Commission Bulletin 22(3):135–218. 38 groups are pooled into 25 nodes with 170 weighted links. Five numbers in the printed diet table stand one column off and were moved back. Composite badge, because the model joins many diet studies.',
  },
  {
    name: 'Pacific Upwelling Plankton',
    href: 'https://github.com/globalbioticinteractions/globalwebdb',
    note: 'Vinogradov & Shushkina 1978, Marine Biology 48(4):357–366. The digital copy in GlobalWeb was used, and a second copy in the Mangal database gives the same links. 16 nodes and 44 links without weights. Composite badge, because the open copies do not say how each link was found.',
  },
  {
    name: 'Skipwith Pond',
    href: 'https://doi.org/10.2307/3565588',
    note: 'Warren 1989, Oikos 55(3):299–311 (paywalled; food web from web 351 of the open GlobalWeb database, checked against the GATEWAy v1.0 database). 35 source nodes are grouped into 22 with 158 qualitative links. Composite badge, because about half of the links rest on other studies or on similar species.',
  },
  {
    name: 'Crystal River Bay',
    href: 'https://mangal.io/api/v2/network/80',
    note: 'Kemp et al. 1977, in Hall & Day (eds), Ecosystem Modeling in Theory and Practice (not open; food web from the open Mangal network 80, checked against web 70 of the open GlobalWeb database). All 15 source nodes are kept with 31 qualitative links. Composite badge, because the links come from literature.',
  },
  {
    name: 'St. Marks Seagrass Meadow, Winter',
    href: 'https://doi.org/10.1016/S0304-3800(99)00022-8',
    note: 'Christian & Luczkovich 1999, Ecological Modelling 117(1):99–124. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links and weights. 48 groups are pooled into 25 nodes with 121 weighted links. Composite badge, because the source is a model of many groups.',
  },
  {
    name: 'Florida Keys Mangrove Island E2',
    href: 'https://doi.org/10.1111/j.0030-1299.2008.15915.x',
    note: 'Piechnik, Lawler & Martinez 2008, Oikos 117(5):665–674. The digital copy in the GATEWAy database was used. 59 groups are pooled into 25 nodes with 91 links without weights. Composite badge, because the links come from published accounts and expert judgement.',
  },
  {
    name: 'Apalachicola Bay',
    href: 'https://doi.org/10.1016/j.fooweb.2024.e00372',
    note: 'Allen & Lewis 2024, Food Webs 41:e00372 (CC BY-NC 4.0). The diet table in the appendix was used. 52 groups are pooled into 24 nodes with 197 weighted links. Composite badge, because the model’s diets come from many studies.',
  },
  {
    name: 'Florida Bay',
    href: 'https://fau.isle.flvc.org/node/28291',
    note: 'Smith 2022, PhD dissertation, Florida Atlantic University. The same model is published in Smith et al. 2020, Marine and Freshwater Research 72(4):563–583. In the printed diet table most columns do not add up to 1, so each was scaled. These are the diets from before the model was balanced. 47 groups are pooled into 25 nodes with 148 weighted links. Composite badge, because the diets come from many published sources.',
  },
  {
    name: 'Sapelo Island Salt Marsh',
    href: 'https://doi.org/10.2307/1933451',
    note: 'Teal 1962, Ecology 43(4):614–624 (paywalled; food web from the open Mangal network 3259, checked against web 5 of the open GlobalWeb database). All 20 source nodes are kept with 60 qualitative links. Composite badge, because the links come partly from literature.',
  },
  {
    name: 'Long Island Estuary, 1967',
    href: 'https://doi.org/10.1038/scientificamerican0367-24',
    note: 'Woodwell 1967, Scientific American 216(3):24–31. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 24 nodes and 34 links without weights. Composite badge, because the links come from literature.',
  },
  {
    name: 'Cape Ann Mudflat',
    href: 'https://doi.org/10.2307/1948658',
    note: 'Dexter 1947, Ecological Monographs 17(3):261–294. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 37 groups are pooled into 25 nodes with 88 links without weights.',
  },
  {
    name: 'Pamlico River Estuary',
    href: 'https://mangal.io/api/v2/network/28',
    note: 'Copeland, Tenore & Horton 1974, a chapter in Coastal Ecological Systems of the United States, Vol. 2. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 18 nodes and 38 links without weights. Composite badge, because the source is a review.',
  },
  {
    name: 'Barnegat Bay (1981)',
    href: 'https://hdl.handle.net/10929/106907',
    note: 'Vasslides, McCann & Jensen 2016, Barnegat Bay Year 3 report (New Jersey State Library). The same model is published in Vasslides et al. 2017, Estuaries and Coasts 40(2):604–616. The report prints the starting diets, not the final ones. 27 groups are pooled into 25 nodes with 102 weighted links. Composite badge, because many diets come from models of other bays.',
  },
  {
    name: 'Gulf of Maine (1977–1986)',
    href: 'http://www.seaaroundus.org/doc/publications/books-and-reports/2001/Guenette-et-al-Fisheries-impacts-on-North-Atlantic-ecosystems.pdf',
    note: 'Heymans 2001, Fisheries Centre Research Reports 9(4):129–149. The chapter gives a diet for each group, mostly from before the model was balanced. 29 groups are pooled into 25 nodes with 142 weighted links. Composite badge, because many diets come from other seas or are assumptions.',
  },
  {
    name: 'Cape Flattery Rocky Shore',
    href: 'https://doi.org/10.2307/4220',
    note: 'Paine 1980, Journal of Animal Ecology 49(3):667–685 (paywalled; food web from the open Mangal network 1487, checked against web 53 of the open GlobalWeb database). 27 source nodes are shown as 25 with 39 qualitative links.',
  },
  {
    name: 'Northern California Current, 2003',
    href: 'https://doi.org/10.1016/j.pocean.2012.02.002',
    note: 'Ruzicka et al. 2012, Progress in Oceanography 102:19–41. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links and weights. 77 groups are pooled into 25 nodes with 228 weighted links. Composite badge, because the source is a model.',
  },
  {
    name: 'Oregon & Washington Coast in the 1983 El Niño',
    href: 'https://doi.org/10.3354/meps084101',
    note: 'Brodeur & Pearcy 1992, Marine Ecology Progress Series 84:101–119. The diet tables of the paper were used. 25 nodes and 88 weighted links.',
  },
  {
    name: 'Strait of Georgia (1950)',
    href: 'https://www.seaaroundus.org/doc/publications/books-and-reports/2002/Pitcher-et-al-Ecosystem-Models.pdf',
    note: 'Martell et al. 2002, Fisheries Centre Research Reports 10(2):16–23. 27 groups are pooled into 25 nodes with 142 weighted links. The model describes the year 1950. Composite badge, because the model’s diets come from many studies.',
  },
  {
    name: 'Upper Mississippi, Dam 19',
    href: 'https://doi.org/10.2307/1933577',
    note: 'Carlson 1968, Ecology 49(1):162–169 (paywalled; food web from the open Mangal network 1458, checked against web 67 of the open GlobalWeb database). All 21 source nodes are kept with 62 qualitative links. Composite badge, because the links come partly from literature.',
  },
  {
    name: 'Kentucky Spring Brook',
    href: 'https://doi.org/10.2307/1933425',
    note: 'Minshall 1967, Ecology 48(1):139–149. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 24 nodes and 94 links without weights.',
  },
  {
    name: 'Michigan Salamander Ponds',
    href: 'https://doi.org/10.2307/1935707',
    note: 'Wilbur 1972, Ecology 53(1):3–21. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 24 nodes and 107 links without weights. Composite badge, because some links come from literature.',
  },
  {
    name: 'Lake Texoma Cove',
    href: 'https://doi.org/10.1016/b978-0-12-547203-6.50018-9',
    note: 'Patten, Egloff & Richardson 1975, a book chapter on a whole-cove model. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 20 nodes and 80 links without weights. Composite badge, because the source is a model by a large team.',
  },
  {
    name: 'Linesville Creek',
    href: 'https://doi.org/10.1080/03680770.1965.11895740',
    note: 'Cummins, Coffman & Roff 1966, SIL Proceedings 16(2):627–638. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 35 groups are pooled into 19 nodes with 28 links without weights.',
  },
  {
    name: 'Vilas County Temporary Ponds',
    href: 'https://doi.org/10.1007/s004420050197',
    note: 'Schneider 1997, Oecologia 110(4):567–575. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 79 groups are pooled into 25 nodes with 145 links without weights. Composite badge, because part of the links come from literature.',
  },
  {
    name: 'Peri Lake in January',
    href: 'https://doi.org/10.1002/ece3.3031',
    note: 'Peralta-Maraver et al. 2017, Ecology and Evolution 7(13):4534–4542 (CC BY 4.0). Links from Appendix S2 for January. 97 source nodes are grouped into 25 with 143 qualitative links. Composite badge, because more than half of the links come from published diets.',
  },
  {
    name: 'Minneriya Reservoir',
    href: 'https://doi.org/10.33997/j.afs.2007.20.3.003',
    note: 'Weliange & Amarasinghe 2007, Asian Fisheries Science 20(3):257–270 (open). Diets from Table 3, by volume of gut contents. 28 fish species are shown as 13 groups, with 12 kinds of food and 89 weighted links. The study looked only at what fish eat.',
  },
  {
    name: 'Thukela Mouth, KwaZulu-Natal Bight',
    href: 'https://doi.org/10.1371/journal.pone.0210295',
    note: 'Scharler & Ayers 2019, PLOS ONE 14(1):e0210295 (CC BY 4.0). Diets from S3 Table, which gives the starting values before the model was balanced. 32 model groups are shown as 25 nodes with 141 weighted links. Composite badge, because the diets were gathered from many studies.',
  },
  {
    name: 'Knysna Estuary',
    href: 'https://mangal.io/api/v2/network/924',
    note: 'Day 1967, in Lauff (ed.), Estuaries, AAAS Publication 83, pp. 397–407 (not open; food web from the open Mangal network 924, checked against web 2 of the GlobalWeb database). All 15 source nodes are kept with 26 qualitative links.',
  },
  {
    name: 'Lake Ontario Offshore (2001–2005)',
    href: 'https://doi.org/10.1016/j.ecolmodel.2010.10.024',
    note: 'Stewart & Sprules 2011, Ecological Modelling 222(3):692–708 (paywalled; food web from web 279 of the open GlobalWeb database, checked against Mangal network 1595). All 22 source groups are kept with 74 qualitative links. Composite badge, because the model was put together from many surveys and diet studies.',
  },
  {
    name: 'Duffin Creek Riffle',
    href: 'https://doi.org/10.2307/2963482',
    note: 'Tavares-Cromar & Williams 1996, Ecological Monographs 66(1):91–113 (food web from web 280 of the open GlobalWeb database, checked against Mangal network 1581). The summary of seven visits is shown as 25 nodes with 100 qualitative links.',
  },
  {
    name: 'Chassahowitzka Spring River',
    href: 'https://doi.org/10.1371/journal.pone.0219236',
    note: 'Lauretta, Pine, Walters & Frazer 2019, PLOS ONE 14(12):e0219236 (CC0). Diets from Table 4. 29 model groups are shown as 25 nodes with 132 weighted links. Food taken in the Gulf is left out, about half the diet of the saltwater fishes. Composite badge, because the diets combine this river with other sources.',
  },
  {
    name: 'Duke Forest Rotting Pine Log',
    href: 'https://doi.org/10.2307/1943233',
    note: 'Savely 1939, Ecological Monographs 9(3):321–385 (paywalled; food web from web 183 of the open GlobalWeb database, checked against Mangal network 1497). Pine logs dead for over three years are shown as 24 nodes with 27 qualitative links.',
  },
  {
    name: 'Martins Stream, Maine',
    href: 'https://doi.org/10.1890/0012-9658(2003)084[0145:iosfwo]2.0.co;2',
    note: 'Thompson & Townsend 2003, Ecology 84(1):145–161 (paywalled; food web from web 215 of the open GlobalWeb database, checked against Web of Life network FW_011). Martins stream in Maine is shown as 25 nodes with 100 qualitative links. Some diets rest on one or two animals.',
  },
  {
    name: 'Ithaca Cow Pat, Day One',
    href: 'https://doi.org/10.2307/2424302',
    note: 'Valiela 1974, The American Midland Naturalist 92(2):370–385 (paywalled; food web from web 200 of the open GlobalWeb database, checked against Mangal network 1507). Dung after one day is shown as 23 nodes with 49 qualitative links. Nine links marked as uncertain are left out.',
  },
  {
    name: 'Laguna Grande de Gredos',
    href: 'https://doi.org/10.1371/journal.pone.0143016',
    note: 'Sánchez-Hernández, Cobo & Amundsen 2015, PLOS ONE 10(11):e0143016 (CC BY 4.0). One of three lakes is shown. 96 source nodes are grouped into 25 with 108 qualitative links. Composite badge, because the authors took the diets from published studies.',
  },
  {
    name: 'Eritrean Red Sea Reefs',
    href: 'https://doi.org/10.1016/j.ecolmodel.2007.10.044',
    note: 'Tsehaye & Nagelkerke 2008, Ecological Modelling 212(3–4):319–333 (paywalled; values from Chapter 5 of the open Wageningen thesis). Diets from Table 2. All 19 model groups are kept with 138 weighted links. Composite badge, because the diets were gathered from several studies.',
  },
  {
    name: 'Lesser Antilles Open Ocean',
    href: 'https://www.fao.org/4/aj264e/aj264e.pdf',
    note: 'Mohammed et al. 2008, FAO Technical Document 2 of project GCP/RLA/140/JPN (open). Diets from Table 3. 31 model groups are shown as 25 nodes with 171 weighted links. Food taken outside the area is left out, which is most of the diet for some whales. Composite badge, because the diets were gathered from several studies.',
  },
  {
    name: 'Zuari Estuary',
    href: 'https://eprints.cmfri.org.in/15543/',
    note: 'Sreekanth et al. 2020, Indian Journal of Geo-Marine Sciences 49(5):774–789 (open at the CMFRI repository). Diets from Table 2. All 22 model groups are kept with 148 weighted links. Composite badge, because the diets were gathered from several studies.',
  },
  {
    name: 'Arabian Sea off Karnataka',
    href: 'https://eprints.cmfri.org.in/6253/',
    note: 'Mohamed & Zacharia 2009, Indian Journal of Marine Sciences 38(1):69–76. 24 nodes and 165 weighted links. In the printed diet table some rows have slipped sideways. 28 numbers were moved back one or two columns, and none was changed. Composite badge, because the source is a model and does not say where its diets come from.',
  },
  {
    name: 'Ébrié Lagoon',
    href: 'https://doi.org/10.1016/j.ecolmodel.2006.03.016',
    note: 'Villanueva et al. 2006, Ecological Modelling 197(3–4):461–477 (open author manuscript at Ifremer). Diets from Table 3. 42 model groups are shown as 25 nodes with 194 weighted links. Composite badge, because the diets were gathered from several studies.',
  },
  {
    name: 'Lake Nokoué',
    href: 'https://doi.org/10.1016/j.ecolmodel.2006.03.016',
    note: 'Villanueva et al. 2006, Ecological Modelling 197(3–4):461–477 (open author manuscript at Ifremer). Diets from Table 4. 31 model groups are shown as 25 nodes with 181 weighted links. Composite badge, because the diets were gathered from several studies.',
  },
  {
    name: 'Venlaw Stream After Logging',
    href: 'https://doi.org/10.1080/00288330.2004.9517265',
    note: 'Thompson & Townsend 2004, New Zealand Journal of Marine and Freshwater Research 38(4):595–608 (food web from the open Mangal network 1569, checked against web 236 of GlobalWeb). 68 source nodes are grouped into 23 with 64 qualitative links. The map pin marks the region, not the stream itself.',
  },
  {
    name: 'Inhaca Island Tide Pool',
    href: 'https://doi.org/10.1038/s41558-020-0698-z',
    note: 'Gauzens et al. 2020, Nature Climate Change 10(3):264–269 (links from the CC BY 4.0 GATEWAy v1.0 database, pool F1P2). One of eight pools is shown. 48 source nodes become 25 without loss, with 43 qualitative links. Composite badge, because the diets were taken from published studies.',
  },
  {
    name: 'Trelease Woods Summer Birds',
    href: 'https://doi.org/10.2307/1948602',
    note: 'Twomey 1945, Ecological Monographs 15(2):173–205 (paywalled; food web from web 59 of the open GlobalWeb database, checked against Mangal network 1506). 30 source boxes are shown as 25 nodes with 54 qualitative links. It covers one summer and is centred on the birds.',
  },
  {
    name: 'Cape Peninsula Sandy Beaches',
    href: 'https://hdl.handle.net/10520/AJA00382353_1153',
    note: 'Brown 1964, South African Journal of Science 60(2):35–41 (paywalled; food web from the open Mangal network 1521, checked against web 74 of the GlobalWeb database). All 21 source boxes are kept with 35 qualitative links.',
  },
  {
    name: 'Del Mar Kelp Bed',
    href: 'https://spo.nmfs.noaa.gov/content/ecology-and-natural-history-stand-giant-kelp-macrocystis-pyrifera-del-mar-california',
    note: 'Rosenthal, Clarke & Dayton 1974, Fishery Bulletin 72(3):670–684 (open at NOAA; food web of Figure 9 from the open Mangal network 94, checked against web 43 of the open GlobalWeb database). All 21 nodes are kept with 40 qualitative links: 28 from Figure 9 plus 12 database-only links. Phytoplankton, zooplankton and detritus occur only in the database copies; the unsupported urchin→anemone link was removed. Composite badge.',
  },
  {
    name: 'Elkhorn Slough',
    href: 'https://doi.org/10.2307/2420105',
    note: 'MacGinitie 1935, American Midland Naturalist 16(5):629–765. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 29 groups are pooled into 25 nodes with 46 links without weights.',
  },
  {
    name: 'Sealab II Sand Bottom',
    href: 'https://doi.org/10.1126/science.157.3795.1381',
    note: 'Clarke, Flechsig & Grigg 1967, Science 157(3795):1381–1389. The digital copy in the Mangal database was used, and a second copy in GlobalWeb gives the same links. 24 nodes and 42 links without weights. Composite badge, because the database does not say how each link was found.',
  },
  {
    name: 'Monterey Bay Barnacle & Seaweed Belt',
    href: 'https://repository.naturalis.nl/pub/504945/BEAU1965012148001.pdf',
    note: 'Glynn 1965, Beaufortia 12(148):1–198 (CC BY 4.0). A digital copy in GlobalWeb was used and checked against the paper’s own diagram, which added 8 links. 37 groups are pooled into 25 nodes with 60 links without weights. Composite badge, because some links were reported by others or inferred.',
  },
  {
    name: 'Carpinteria Salt Marsh',
    href: 'https://doi.org/10.1890/10-1383.1',
    note: 'Hechinger et al. 2011, Ecology 92(3):791. The links come from the open copy in Dunne et al. 2013, PLoS Biology 11(6):e1001579. 165 kinds are pooled into 25 nodes with 152 links without weights. Similar to the Bahía Falsa web from the same study. Composite badge, because many links come from literature or expert judgement.',
  },
  {
    name: 'Burgess Shale',
    href: 'https://doi.org/10.1371/journal.pbio.0060102',
    note: 'Dunne et al. 2008, PLoS Biology 6(4):e102 (CC BY). Links from Table S7. 142 fossil taxa are grouped into 25 nodes with 72 qualitative links. Composite badge, because the links were put together from many fossil studies and from living relatives.',
  },
  {
    name: 'Chengjiang Fossil Seabed',
    href: 'https://doi.org/10.1371/journal.pbio.0060102',
    note: 'Dunne et al. 2008, PLoS Biology 6(4):e102 (CC BY). The species and link tables of the supplement were used. 85 kinds are pooled into 25 nodes with 65 links without weights. Similar to the Burgess Shale web from the same paper, but about 15 million years older. Composite badge, because the authors worked out the links from many fossil studies.',
  },
  {
    name: 'Schiermonnikoog Dune Soil',
    href: 'https://doi.org/10.1038/nature06154',
    note: 'Neutel et al. 2007, Nature 449(7162):599–602 (paywalled; links from Added Table 2 of the authors’ free data file). One sample from the oldest dune is shown. All 17 source groups are kept with 36 qualitative links. Composite badge, because the feeding links come from earlier studies.',
  },
  {
    name: 'Dutch Heathland Soil',
    href: 'https://edepot.wur.nl/161234',
    note: 'Holtkamp et al. 2011, Soil Biology and Biochemistry 43(2):251–260. The feeding links come from the paper’s drawing of the soil food web. 21 nodes and 53 links without weights. Composite badge, because who eats whom follows general knowledge of each group.',
  },
  {
    name: 'Hulshorsterzand Pine Forest Soil',
    href: 'https://doi.org/10.1038/nature06154',
    note: 'Neutel et al. 2007, Nature 449(7162):599–602. The feeding table in the authors’ free data file was used for one sample from the oldest stage. 16 nodes and 34 links without weights. Similar to the Schiermonnikoog web from the same paper. Composite badge, because the feeding relations come from earlier work.',
  },
  {
    name: 'Nepenthes ampullaria Pitcher Web',
    href: 'https://doi.org/10.1111/j.1365-2311.1985.tb00720.x',
    note: 'Beaver 1985, Ecological Entomology 10(3):241–248. The paper was not opened. 19 nodes and 55 links without weights come from the Mangal database. Similar to the Nepenthes albomarginata web from the same paper, but for another plant species. Composite badge, because every link comes from literature.',
  },
  {
    name: 'Bahía Falsa, San Quintín',
    href: 'https://doi.org/10.1890/10-1383.1',
    note: 'Hechinger et al. 2011, Ecology 92(3):791, in the version of Dunne et al. 2013, PLoS Biology 11(6):e1001579 (workbook CC0 on Zenodo, record 4987955). 119 free-living kinds and 52 parasites are grouped into 25 nodes with 140 qualitative links. Composite badge, because sampling was filled in with published records.',
  },
  {
    name: 'Dempsters Stream',
    href: 'https://doi.org/10.1046/j.1461-0248.1998.00039.x',
    note: 'Townsend et al. 1998, Ecology Letters 1(3):200–209 (paywalled; links from the CC BY 4.0 GATEWAy v1.0 database, checked against web 226 of GlobalWeb). One of ten streams is shown. 111 source nodes are grouped into 25 with 131 qualitative links.',
  },
  {
    name: 'Yamal Tundra',
    href: 'https://doi.org/10.1038/nclimate2168',
    note: 'Legagneux et al. 2014, Nature Climate Change 4:379–383 (paywalled; links from the CC BY 4.0 GATEWAy v1.0 database, food web Yamal). All 22 source nodes are kept with 64 qualitative links. The same paper gave the Nenets Tundra web, and this one is a subset of it. Composite badge, because the study combined field records and diet literature.',
  },
  {
    name: 'Hengill Warm Stream',
    href: 'https://doi.org/10.1016/B978-0-12-398315-2.00002-8',
    note: 'O’Gorman et al. 2012, Advances in Ecological Research 47:81–176 (links from the CC BY 4.0 GATEWAy v1.0 database, stream IS8 in April 2009). 37 source nodes are shown as 17, because 21 diatoms with the same grazers are pooled, with 56 qualitative links. Composite badge, because many links were added from other studies.',
  },
  {
    name: 'Chihuahuan Rabbit Carrion',
    href: 'https://doi.org/10.2307/3671178',
    note: 'McKinnerney 1978, The Southwestern Naturalist 23(4):563–576 (paywalled; food web from the open Mangal network 1548, checked against web 193 of the GlobalWeb database). One carcass web is shown, White Sands on day 8, with all 21 nodes and 40 qualitative links. The paper’s abstract calls the feeding roles probable, so not every link was necessarily seen.',
  },
  {
    name: 'Lake Constance (open water)',
    href: 'https://doi.org/10.18728/igb-fred-1135.0',
    note: 'Gaedke 2026, FRED dataset 1135 (CC BY 4.0), the food web used in Boit, Martinez, Williams & Gaedke 2012, Ecology Letters 15(6):594–602. All 24 source groups and 107 qualitative links are kept as the dataset’s table records them. Group definitions come from Table 1 of Boit & Gaedke 2014, PLoS ONE 9(2):e90404 (CC BY). Bacteria are placed at level 2 because the source does not include the dead matter they live on.',
  },
  {
    name: 'Øvre Heimdalsvatn',
    href: 'https://doi.org/10.1111/j.1600-0587.1978.tb00965.x',
    note: 'Larsson, Brittain, Lien, Lillehammer & Tangen 1978, Holarctic Ecology 1(2–3):304–320 (paywalled; food web from the open GlobalWeb database, web 126, checked against Mangal network 1522). 22 of the 27 source groups are shown with 39 qualitative links. Five groups with no recorded food are left out, and nine links with them. The source shows Procladius midge larvae eating only algae, which is odd for a predator; it is kept and disclosed.',
  },
  {
    name: 'Yellowstone Thermal Spring',
    href: 'https://doi.org/10.2307/1935046',
    note: 'Collins, Mitchell & Wiegert 1976, Ecology 57(6):1221–1232 (paywalled; food web from the open Mangal network 1459, checked against web 203 of the GlobalWeb database). All 15 nodes and 43 qualitative links are kept. Links from brine fly eggs, pupae and adults to the mat are doubtful and are marked as such.',
  },
  {
    name: 'Deep Creek (Curlew Valley)',
    href: 'https://doi.org/10.2307/3225248',
    note: 'Koslucher & Minshall 1973, Transactions of the American Microscopical Society 92(3):441–452 (paywalled; food web from the open Mangal network 1517, checked against web 207 of the GlobalWeb database). The 32 source nodes become 18 by pooling the diatoms, which turns 140 links into 53 qualitative ones. The map pin comes from Plate 1 of Baker 1974, Utah Department of Natural Resources Technical Publication 45.',
  },
  {
    name: 'Nenets Tundra',
    href: 'https://doi.org/10.1038/nclimate2168',
    note: 'Legagneux et al. 2014, Nature Climate Change 4:379–383 (paywalled; links from the CC BY 4.0 GATEWAy v1.0 database, food web Nenetsky). The 24 source nodes are kept 1:1 with 71 qualitative links. Composite badge, as for the Herschel Island web from the same paper, because the study combined field records and diet literature. Three outdated or misprinted names are corrected, and arthropods have no recorded food in the source.',
  },
  {
    name: 'Gatun Lake (before peacock bass)',
    href: 'https://doi.org/10.1126/science.182.4111.449',
    note: 'Zaret & Paine 1973, Science 182(4111):449–455 (paywalled; food web from the open Mangal network 1511, checked against web 117 of the GlobalWeb database). The 17 Mangal nodes are kept 1:1 with 32 qualitative links, describing the lake before the introduced Cichla ocellaris arrived. Mangal splits three pooled boxes of the original figure into named members. One conflict is disclosed: the figure key calls Poecilia mexicana plant-eating, while both databases link it to insects.',
  },
  {
    name: 'Lake Võrtsjärv',
    href: 'https://doi.org/10.1080/20442041.2022.2031813',
    note: 'Bhele et al. 2022, Inland Waters 12(3):368–382 (paywalled; diet matrix from the open CC BY 4.0 supplement, figshare 10.6084/m9.figshare.19089959, Table S1). Ecopath model of a large shallow Estonian lake, 1983–2018. The 23 source groups are kept 1:1, including separate larva, juvenile and adult stages of pike and pikeperch, with 106 weighted diet links after leaving out 5 self-feeding cells. Trophic levels are calculated from the diets.',
  },
  {
    name: 'Lake Hayq',
    href: 'https://doi.org/10.1016/j.ecolmodel.2010.09.038',
    note: 'Fetahi et al. 2011, Ecological Modelling 222(3):804–813 (paywalled; diet matrix from the open Mangal network 1464, partly checked against Table 5 of the first author’s open 2010 PhD thesis). Ecopath model of an Ethiopian highland lake, October 2007 to May 2009. The 15 source groups are kept 1:1 with 41 weighted diet links, leaving out one self-feeding cell. Trophic levels are calculated from the diets.',
  },
  {
    name: 'Lake Chad (1970–1972)',
    href: 'https://hdl.handle.net/20.500.12348/2905',
    note: 'Palomares, Horton & Moreau 1993, in Trophic Models of Aquatic Ecosystems, ICLARM Conference Proceedings 26:153–158 (open WorldFish scan; no DOI). Ecopath II model of the whole lake in its normal phase before the 1973 drought. The 15 source groups are kept 1:1. Table 2, taken by the authors from Lauzanne 1983, gives 68 weighted diet links after leaving out 6 self-feeding cells. Fish biomasses are Ecopath estimates; trophic levels are calculated from the table.',
  },
  {
    name: 'Lake Victoria (Kenyan waters)',
    href: 'https://hdl.handle.net/20.500.12348/2905',
    note: 'Moreau, Ligtvoet & Palomares 1993, in Trophic Models of Aquatic Ecosystems, ICLARM Conference Proceedings 26:144–152 (open WorldFish scan; no DOI). Ecopath II model of the 4,200 km² Kenyan sector, not the whole lake. The 16 source groups are kept 1:1. Table 2 gives 96 weighted diet links for 1985–86, after the Nile perch boom, leaving out 7 self-feeding cells. Diets come from earlier stomach-content studies; trophic levels are calculated from the table.',
  },
]

function ArrowUpRightIcon() {
  return (
    <svg
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="2"
      strokeLinecap="round"
      strokeLinejoin="round"
      className="mt-0.5 h-3.5 w-3.5 flex-none text-muted"
      aria-hidden="true"
    >
      <path d="M7 17L17 7M8 7h9v9" />
    </svg>
  )
}

function SourceRow({
  name,
  href,
  note,
}: {
  name: string
  href: string
  note: string
}) {
  return (
    <li>
      <a
        href={href}
        target="_blank"
        rel="noopener noreferrer"
        className="group flex items-start justify-between gap-3 rounded-lg px-3 py-2.5 transition-colors hover:bg-paper"
      >
        <span>
          <span className="text-sm font-medium text-ink group-hover:text-canopy">{name}</span>
          <span className="mt-0.5 block text-xs leading-relaxed text-muted">{note}</span>
        </span>
        <ArrowUpRightIcon />
      </a>
    </li>
  )
}

export function AboutPage() {
  return (
    <section className="mx-auto max-w-2xl px-6 py-10">
      <p className="text-xs font-semibold uppercase tracking-[1.6px] text-canopy">
        About the project
      </p>
      <h2 className="mt-2 font-heading text-2xl font-semibold text-ink">
        How this atlas works
      </h2>
      <p className="mt-4 leading-relaxed text-ink/90">
        Food Web Explorer is an open-source, interactive documentary of
        ecosystems. Every web you see is a real, published scientific dataset —
        redrawn so you can explore it. This page explains what the nodes mean,
        where the numbers come from, and what the removal simulation does and
        doesn’t claim.
      </p>

      <h3 className={sectionHeading}>Why “Salmon” isn’t one species</h3>
      <p className={bodyText}>
        Open the Prince William Sound web and you’ll find a node called “Salmon
        (adults)”. There is no such species. That node pools all five Pacific
        salmon — Chinook, Sockeye, Coho, Pink and Chum — during their adult
        feeding phase in the Sound, because the source model (Dalsgaard &amp;
        Pauly 1997) measured them together. Pink salmon dominate the group, at
        about 83% of the catch by weight, and the diet data came from pink
        salmon stomachs: 85% small pelagic fish, 15% macrozooplankton.
      </p>
      <p className={bodyText}>
        Where the source study did track finer detail, we keep it. Wild salmon
        fry and hatchery salmon fry appear as separate nodes because the
        original researchers counted them separately. The rule across the whole
        atlas is simple: node granularity equals what the source study
        measured — we never invent resolution the data doesn’t have.
      </p>

      <h3 className={sectionHeading}>Where the data comes from</h3>
      <p className={bodyText}>
        Every web traces back to primary scientific literature, reached either
        directly or through redistributed datasets: the Web of Life database,
        GloBI (Global Biotic Interactions), R data packages such as cheddar
        and igraphdata, and the foodwebviz project’s machine-readable mirrors
        of classic ecosystem models.
      </p>
      <p className={bodyText}>
        Each web carries one of two provenance badges.{' '}
        <strong className="font-semibold text-ink">Empirical study</strong>{' '}
        means the publishing study’s own fieldwork supplied every feeding link in that place.{' '}
        <strong className="font-semibold text-ink">Curated composite</strong>{' '}
        means the links or diets were gathered from several studies or from
        published literature, as in most ecosystem models, or were
        reconstructed from published trait and diet models, as with Râşca Beech
        Forest Soil. Every web
        also carries its full citations — open its info panel in the explorer to
        see exactly what to cite — and the Sources section below links to
        everything.
      </p>

      <h3 className={sectionHeading}>How to read the visualization</h3>
      <p className={bodyText}>
        Each web is laid out vertically by trophic level: producers sit at the
        bottom, top predators at the top, and energy flows upward. Line
        thickness shows how much of a consumer’s diet comes from each food
        source — a thick line is a staple, a hairline is a snack. Where a
        feeding link is documented but its strength was never quantified, the
        line is drawn dashed and thinner, so you can tell “we know they eat
        this” apart from “we know how much”.
      </p>
      <p className={bodyText}>
        When you remove a species, effects ripple outward and every node takes
        on a state. Each state pairs a color with an icon — never color alone:
      </p>
      <ul className="mt-4 grid grid-cols-2 gap-3 sm:grid-cols-4">
        {cascadeStates.map((state) => (
          <li
            key={state.id}
            className="flex flex-col items-center gap-2 rounded border border-hairline bg-panel px-3 py-4"
          >
            <span style={{ color: state.color }}>
              <CascadeStateIcon state={state.id} className="h-6 w-6" />
            </span>
            <span className="text-xs font-medium uppercase tracking-wider text-ink/80">
              {state.label}
            </span>
            <span className="text-center text-[11px] leading-snug text-muted">
              {state.description}
            </span>
          </li>
        ))}
      </ul>

      <h3 className={sectionHeading}>
        What the removal simulation does — and doesn’t claim
      </h3>
      <p className={bodyText}>
        Removing a species propagates structural dependency outward in waves.
        A consumer that loses more than 70% of its food supply collapses, and
        its own consumers then lose that food in turn; one that loses 30–70%
        is severely affected, and one that loses less than 30% is stressed.
        Prey suddenly freed from predation can flourish — the “released”
        state. Where a source records links without diet shares, each of a
        consumer’s unquantified links is treated as an equal share of what
        remains.
      </p>
      <p className={bodyText}>
        This is a map of dependency, not a crystal ball. The model has no prey
        switching, no adaptation and no population dynamics. In the real ocean,
        a predator that loses one food often finds another; here, it doesn’t.
        Treat the cascade as “what depends on this species”, not “what will
        happen”.
      </p>
      <p className="mt-4 rounded-xl border border-hairline bg-panel px-4 py-3.5 text-xs italic leading-relaxed text-inkSoft">
        {CASCADE_DISCLAIMER}
      </p>

      <h3 className={sectionHeading}>Why webs are kept small</h3>
      <p className={bodyText}>
        Every web in this atlas has at most 25 nodes. That ceiling is
        deliberate. Research on network legibility shows that dense “hairball”
        diagrams — hundreds of nodes, thousands of crossing lines — teach
        nothing; the eye gives up. So instead of packing every recorded
        species into one tangle, depth comes through the zoom layers: from a
        Biome, to an Ecosystem, down to a single Species and its dependencies.
        Small webs, read closely, beat big webs nobody can read.
      </p>

      <h3 className={sectionHeading}>How to contribute</h3>
      <p className={bodyText}>
        Food Web Explorer is open source, and new webs, corrections and better
        descriptions are all welcome. The contribution guide covers the data
        format, the curation rules (including the no-invented-resolution rule
        above) and how to propose a new ecosystem.
      </p>
      <p className={bodyText}>
        <a
          href="https://github.com/SZaidi00/ecoweb/blob/main/CONTRIBUTING.md"
          target="_blank"
          rel="noopener noreferrer"
          className="inline-flex items-center gap-1.5 font-medium text-accent hover:underline"
        >
          Read CONTRIBUTING.md on GitHub
          <ArrowUpRightIcon />
        </a>
      </p>

      <h3 className={sectionHeading}>Sources</h3>
      <p className={bodyText}>
        Everything in the atlas is one link away. The datasets we draw from,
        and the machine-readable source for each web:
      </p>
      <div className="mt-4 rounded-xl border border-hairline bg-panel py-2">
        <h4 className="px-3 pb-1 pt-2 text-[10.5px] font-bold uppercase tracking-[0.9px] text-canopy">
          Datasets &amp; references
        </h4>
        <ul>
          {dataSources.map((source) => (
            <SourceRow key={source.name} {...source} />
          ))}
        </ul>
        <h4 className="border-t border-hairline px-3 pb-1 pt-3 text-[10.5px] font-bold uppercase tracking-[0.9px] text-canopy">
          Ecosystem webs
        </h4>
        <ul>
          {webSources.map((source) => (
            <SourceRow key={source.name} {...source} />
          ))}
        </ul>
      </div>
      <p className="mt-4 text-xs leading-relaxed text-muted">
        Data remains attributed to the original authors. Some redistributions
        carry their own licenses — current cheddar releases are BSD-2-Clause
        (earlier releases were GPL), igraphdata is CC BY-SA 4.0, and the
        Shortgrass Prairie redistribution is CC-BY 4.0. Reuse of any web
        requires citing its original source; each web’s info panel in the app
        lists exactly what to cite.
      </p>
    </section>
  )
}
