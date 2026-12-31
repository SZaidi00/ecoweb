# Maghreb (Morocco, Western Sahara, Algeria, Tunisia) — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `maghreb` (P2)
**Verdict:** one **Tier 2** candidate (`gulf-of-gabes-ecopath`, open EcoBase data). Two Moroccan models are appendix.
There are no wetland or desert webs.

**Scope:** the Atlas montane zone, Saharan oases, Merja Zerga, Dakhla Bay, Lake Ichkeul, Bizerte Lagoon. Search box:
lat 21 to 37.5, lon −17.2 to 11.6.

## Sweep log
- **Web of Life** (box) → FW_005 Gulf of Cádiz (Spain; another row).
- **Mangal** → Gulf of Cádiz (91, Spain) and the Tenerife pollination network (1598); other rows or mutualistic.
- **GATEWAy** → Madeira tide pools (forwarded to `macaronesia`).
- **EcoBase** (box) →
  - **739 Gulf of Gabès** (Tunisia; 41 groups; 2000; dissemination true);
  - **654 Morocco** (Atlantic coast, mid-1980s; 38 groups; open);
  - 650/651/689 Mauritania (`banc-d-arguin` is built; another row);
  - 783 Madeira (`macaronesia`);
  - 28/29 open ocean; 95 Maspalomas (Canaries; 7 groups).
- **Web search** (verbatim):
  `Ecopath "Bizerte lagoon" OR "Nador lagoon" OR "Marchica" OR "Merja Zerga" OR "Ichkeul" OR "Dakhla Bay" OR "Ghar El Melh" OR "Boughrara" trophic model functional groups`
  → results:
  - Bocci et al. 2016 (Nador lagoon);
  - Aboussalam et al. 2026 (Moroccan Mediterranean EwE, 40 groups);
  - a Bizerte fish-assemblage paper (no model);
  - Vie et Milieu, HCMR and GEOMAR hits (out of row);
  - nothing for Merja Zerga, Ichkeul, Dakhla, Ghar El Melh or Boughrara.
- **Crossref** → three citations, listed under the candidates below.

## Candidate

### gulf-of-gabes-ecopath — Tier 2 (score 11)
- **Source:** Hattab T., Ben Rais Lasram F., Albouy C., Romdhane M.S., Jarboui O., Halouani G., Cury P., Le Loc'h F.
  2013, "An ecosystem model of an exploited southern Mediterranean shelf region (Gulf of Gabes, Tunisia) and a
  comparison with other Mediterranean ecosystem model properties", *J. Mar. Syst.* 128:159–174, DOI
  10.1016/j.jmarsys.2013.04.017 (Elsevier, paywalled).
- **Data:** EcoBase 739 XML (171,652 B) retrieved this session: **41 groups, 413 non-zero diet links**, weighted.
- **Nodes include:** *Posidonia oceanica*, macroalgae, phytoplankton, foraminifera, polychaetes, alien shrimps
  (Lessepsian), caramote prawn, mantis shrimp, cephalopods, sardine, anchovy, round sardinella, bogue, picarel,
  sparids, mullets, rays, sharks, small tuna, Atlantic bluefin tuna, dolphins, seabirds, discards, detritus.
- **Aggregation:** 41 → about 22 to 25 nodes. Merge the paired groups ("(1)/(2)" rays, feeders, macro-carnivores) and
  the small pelagics. The salmon rule applies: pool only where the source supplies biomass weights.
- **Story:** the most trawled Mediterranean shelf. *Posidonia* meadows meet bottom trawling and invasive alien shrimp;
  bluefin tuna and dolphins are the apex nodes.
- **Scores:** data 3 · story 3 · geography 1 (marine is heavily represented, though this is the first North African /
  southern Mediterranean web) · cost 2 · recognition 2 = **11**.

## Appendix leads
- **morocco-atlantic-ecopath-1985** (EcoBase 654):
  - Stanford, Lunn & Guénette 2001, pp. 314–344 in *Fisheries Impacts on North Atlantic Ecosystems*, Fish. Cent. Res.
    Rep. 9(4). Open: 38 groups, 345 diet links.
  - Generic North Atlantic template groups (size-class bins such as "Med. demersal comm."). The story is weak.
  - Scores: data 2 · story 1 · geography 1 · cost 2 · recognition 1 = 7. **Appendix (score).**
- **moroccan-mediterranean-ewe:** Aboussalam et al. 2026, "Structure and functioning of the Moroccan Mediterranean
  marine ecosystem: a trophic perspective", *Community Ecol.* 27:57–75, DOI 10.1007/s42974-026-00301-9.
  - 40 groups. Licence: TDM only. An author copy is at ricerca.ogs.it, which is blocked here.
  - **Appendix (access), local-retry, provisional 9.**
- **nador-lagoon-ecopath:** Bocci, Brigolin, Pranovi, Najih et al. 2016, *Estuar. Coast. Shelf Sci.* 171:133–143,
  DOI 10.1016/j.ecss.2016.01.004 (Elsevier). The group count is unknown. **Appendix (access), local-retry, low
  priority.**

## Local retry
- ricerca.ogs.it/retrieve/a4d13e8f-da21-447a-8e40-34c2c907d5d1/s42974-026-00301-9.pdf (Moroccan Mediterranean EwE;
  the host is blocked; no host request because the user is asleep).
- Bocci et al. 2016 (Nador): group count and diet table.

## Leads screened and rejected (not ledgered)
- Bizerte, Ichkeul, Merja Zerga, Dakhla, Ghar El Melh, Boughrara: no models found. Atlas and Saharan oases: nothing.
