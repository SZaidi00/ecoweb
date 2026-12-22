# Antarctic shelf seas beyond the Weddell Sea — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `antarctic-ross-peninsula` (P3)
**Verdict:**
- **Tier 1:** `ross-sea-shelf-web` (12) and `western-antarctic-peninsula-ecopath` (12).
- **Tier 2:** `potter-cove-benthic-web` (9).
- **Appendix:** `ross-sea-balanced-model`, `prydz-bay-ecopath`, `antarctic-peninsula-61-group-ewe`, `ameriez-winter-ice-edge-web`, `antarctic-marine-knox-1970-web`.

**Scope:** Ross Sea, Western Antarctic Peninsula (Palmer LTER), Prydz Bay, Scotia Sea. The Weddell Sea and East Scotia vents are built. `southern-scotia-sea-web` and `south-georgia-krill-foodweb` are already ledgered.
**Search box:** lat −78 to −60, all longitudes.

## Sweep log
- **`geo.py -78 -60 -180 180 "Ross Sea,Antarctic,McMurdo,Weddell,Shetland,Southern Ocean,Potter Cove,Signy"`:**
  - **Mangal:** 82 (Patten & Finn 1979), 88 (Lancraft et al. 1991), 930 (Smith et al.), 100 (Mackintosh), 102 (Knox 1970), 1103 (Cornejo-Donoso & Antezana 2008).
  - **GATEWAy:** only the Weddell Sea (built). **Web of Life:** nothing.
- **EcoBase index regex:** 756, 447 and 663 are readable. 422, 427, 184 and 480 are not disseminated. In the readable models every diet sums to 1 within 0.02.
- **Web searches** (verbatim):
  - `"Ross Sea" OR "Antarctic Peninsula" OR "Prydz Bay" OR "Scotia Sea" food web Ecopath OR "trophic model" OR "food web" diet matrix supplementary`
  - `McCormack Prydz Bay Ecopath food web model Southern Ocean 28 functional groups diet matrix supplementary`
  - `Potter Cove food web Marina 2018 Antarctic marine network species trophic links open data matrix`
- **Model inventory:** a krill review (PMC6800442, model table) and Hill et al. 2021 (*J. Mar. Syst.* 220:103556, NORA PDF, Table 1) were read to cross-check group counts.

## Tier 1
- **ross-sea-shelf-web (12):**
  - **Source:** Smith W.O., Ainley D.G., Cattaneo-Vietti R. Trophic interactions within the Ross Sea continental shelf ecosystem. *Phil. Trans. R. Soc. B* 362(1477):95–111. DOI 10.1098/rstb.2006.1956 (the record is dated 2006; the Mangal label says 2007). Mangal **930**.
  - **Read:** **25 nodes, 44 links**, no isolated nodes. Killer whales are split into types A (eat baleen whales), B (eat seals and emperor penguins) and C (eat toothfish). Also toothfish, crystal krill, crabeater, Weddell and leopard seals, Adélie and emperor penguins, petrels, squid, small fish, pteropods, copepods, *Phaeocystis*, diatoms and ice algae.
  - **Caveats:** links are unweighted and Mangal marks them as method "literature": this is the authors' synthesis web. The web is sparse, and some digitised links look odd (copepods eating gelatinous zooplankton). Check every link against the paper.
  - **Story:** the most intact large marine ecosystem, with three killer whale types and the toothfish fishery.
  - **Scores:** data 2 · story 3 · geo 1 · cost 3 · rec 3 = **12**.
- **western-antarctic-peninsula-ecopath (12):**
  - **Source:** Dahood A., de Mutsert K., Watters G.M. 2020. Evaluating Antarctic marine protected area scenarios using a dynamic food web model. *Biological Conservation* 251:108766. DOI 10.1016/j.biocon.2020.108766. EcoBase **756** (1996).
  - **Read:** **35 groups, 164 links.** Krill (small, large), Adélie, chinstrap, gentoo, macaroni and emperor penguins, crabeater, Weddell, leopard, fur and elephant seals, killer, blue, fin, humpback, minke and sperm whales, icefish, salps, ice algae.
  - **Caveat:** EcoBase says the diets were merged from three earlier models (Hoover et al. 2012, Ballerini et al. 2014, Cornejo-Donoso & Antezana 2008), updated from the literature and adjusted to balance.
  - **Alternate:** Cornejo-Donoso & Antezana 2008 (*Ecol. Modell.* 218:1–17), Mangal **1103**: 28 nodes, 218 links, already in range.
  - **Story:** warming, sea-ice loss, krill against salps, and shifting penguins.
  - **Scores:** data 3 · story 3 · geo 1 · cost 2 (35 → ~25) · rec 3 = **12**.

## Tier 2
- **potter-cove-benthic-web (9):**
  - **Source:** Marina T.I. et al. 2018. The food web of Potter Cove (Antarctica): complexity, structure and function. *Estuar. Coast. Shelf Sci.* 200:141–151. DOI 10.1016/j.ecss.2017.10.015. Data: figshare 10.6084/m9.figshare.4498715 (search result lists CC BY 4.0; confirm).
  - **Read:** Appendix A (predator, prey, reference, method per link) and Appendix B (91 trophic species). My parse gives 219 distinct links over 88 nodes. That is lower than the web's published density (3.4 links per species) implies, so re-parse both files before use.
  - **Evidence:** each link is tagged gut content, in situ observation or in vitro observation. The links are compiled from the literature for this one site's species list, unlike the generic literature-compiled webs rejected elsewhere.
  - **Story:** a retreating-glacier fjord with a red- and brown-algal forest.
  - **Scores:** data 3 · story 2 · geo 1 · cost 1 (91 → ~25) · rec 2 = **9**.

## Appendix
- **ross-sea-balanced-model (`local-retry`):** Pinkerton M.H., Bradford-Grieve J.M., Hanchet S.M. 2010. A balanced model of the food web of the Ross Sea, Antarctica. *CCAMLR Science* 17:1–32. 38 groups. Would give weights for `ross-sea-shelf-web`.
- **prydz-bay-ecopath (`inaccessible`):** McCormack S.A. et al. *Deep-Sea Res. II*, DOI 10.1016/j.dsr2.2019.07.001. 28 groups. The UTAS repository lists the file as under permanent embargo, and no open diet matrix was found.
- **antarctic-peninsula-61-group-ewe (size; alternate):** Hoover 2009, EcoBase 447. 61 groups, 691 links.
- **ameriez-winter-ice-edge-web (alternate of `southern-scotia-sea-web`):** Lancraft T.M. et al. 1991. *Polar Biology* 11(3). DOI 10.1007/BF00240204. Mangal 88: 46 nodes, 131 links, zooplankton and micronekton only.
- **antarctic-marine-knox-1970-web (generic, no single site):** Knox G.A. 1970, in Holdgate (ed.) *Antarctic Ecology*. Mangal 102: 29 nodes, 65 links.

## Not ledgered
- **EcoBase 663** (Bredesen 2003, *Krill and the Antarctic: Finding the Balance*; 30 groups, 209 links; areas 48.2/48.3) is probably the UBC thesis already ledgered as `south-georgia-orkneys-ewe`. If confirmed, that row's "tables unseen" note is out of date, because the diets are readable in EcoBase.
- **Rejected (fewer than 15 nodes):** Mangal 82 (10 nodes), Mangal 100 (14 nodes).
- **Lead, not opened:** Hopkins T.L. 1987. Midwater food web in McMurdo Sound, Ross Sea. *Marine Biology* 96:93–106. DOI 10.1007/BF00394842.
- **Lead, not opened:** Ballerini T. et al. 2014. *Prog. Oceanogr.* 122:10–29. DOI 10.1016/j.pocean.2013.11.007. 24 groups.

## Local retry
- Pinkerton et al. 2010: https://www.ccamlr.org/en/system/files/science_journal_papers/01pinkerton-et-al.pdf (the host was allowed later in the session, but this link and the article landing page both returned 404; find the current link on the CCAMLR site).
- Marina et al. 2018 author PDF: https://lsaravia.github.io/publication/marina-2018/marina-2018.pdf (host blocked here; the data were read from figshare).
- Scotia Sea network supplement: https://repository.essex.ac.uk/32539/7/Scotia_Sea_foodweb_network_PDF_supplements-1.pdf (host blocked here).
