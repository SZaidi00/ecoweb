# China — Yunnan & Sichuan — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `china-southwest` (P2)
**Verdict:** NOT BUILDABLE as swept. One appendix lead, `dianchi-lake-ecopath`, is paywalled and marked local-retry.

**Scope:** Xishuangbanna rainforest, Wolong, and the plateau lakes Erhai, Dianchi, Fuxian and Lugu. Search box: lat 21 to 34, lon 97 to 108.5.

## Sweep log
- **Web of Life, Mangal, GATEWAy, EcoBase** (box, plus keywords yunnan, sichuan, dianchi, erhai, fuxian, xishuangbanna, wolong) → only the EcoBase marine models 408/409 (Beibu Gulf), 410 (northern South China Sea) and 469 (South China Sea). All of these are outside the box's land area and belong to other rows. No inland networks.
- **Web search 1** (verbatim):
  `Ecopath OR "food web" "Erhai" OR "Dianchi" OR "Fuxian Lake" OR "Lugu Lake" OR Xishuangbanna trophic model functional groups diet matrix Yunnan`
  → Lake Dianchi 2009–2010 Ecopath (Ecol Model 291:82–95); a Dianchi 2009 vs 2019 Ecopath comparison (IHB CAS listing); Bao'an Lake (Hubei; out of row); an IHB page.
- **Web search 2** (verbatim):
  `Dianchi Lake Ecopath 2009 2019 comparison zooplankton decrease microbial loop collapse stability food web`
  → the same Dianchi papers (econpapers/ideas RePEc listing for 291:82–95; ihb.cas.cn listing t20250901_7946495). The other hits were Baiyangdian (PMC12334362; Hebei, out of row) and Lake Datong.
- **Crossref check:** the search engine attached DOI 10.1186/s12302-022-00595-2 to the Dianchi comparison. Crossref shows it is actually Hu et al. 2022, *Environ Sci Eur* 34:19, "Effects of aquaculture on the shallow lake aquatic ecological environment of Lake Datong, China" (CC BY 4.0). Lake Datong is in Hunan (Dongting/Yangtze basin), so it is out of row. **Forwarded as an addendum lead for `china-yangtze`.**

## Candidates
### dianchi-lake-ecopath — appendix (access; local-retry)
- **Source:** Lake Dianchi Ecopath for 2009–2010, *Ecological Modelling* 291:82–95 (2014), DOI 10.1016/j.ecolmodel.2014.07.015. The RePEc listing reports low connectance and bottom-up control under chronic cyanobacterial blooms. A 2009 vs 2019 follow-up exists (IHB CAS listing, 2025); its DOI and access were not confirmed.
- **Access:** Elsevier is `inaccessible` from here and is on the host allowlist block. The group count and diet matrix were not seen.
- **Gates:** citable yes. Data obtainable is unknown (paywalled). The group count is unknown, but a typical lake Ecopath has 15–25 groups. Trophic structure is likely.
- **Provisional score:** data 1, story 3 (hypereutrophic plateau lake, the classic Chinese bloom case), geography 2 (freshwater lake, under-represented), cost 2, recognition 2 = **10**. This is only provisional: it cannot be tiered until the matrix is seen.

## Leads screened and rejected (not ledgered)
- **Erhai, Fuxian, Lugu:** no food-web or Ecopath model found in either search. Erhai Ecopath work may exist in Chinese-language journals; CNKI was not accessible.
- **Xishuangbanna and Wolong (terrestrial):** no community food web found. The giant panda and bamboo literature is single-species.

## Local retry
- `dianchi-lake-ecopath`: fetch DOI 10.1016/j.ecolmodel.2014.07.015 (Elsevier) and check the group count and diet table. Also look up the 2009 vs 2019 follow-up (ihb.cas.cn/sourcedb/cn/gb/lw/202509/t20250901_7946495.html) for its DOI and whether it is open access.
