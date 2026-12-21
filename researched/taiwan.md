# Taiwan — Stage 1 sweep

**Researched:** 2026-12-21 · **Part D row:** `taiwan` (P2)
**Verdict:**
- **Tier 1** candidate: `xinhuwei-estuary-dolphin-ecopath`. The open CC BY diet matrices were read in full.
- **Tier 2** candidates: `kuosheng-bay-ecopath` (EcoBase) and `tapong-bay-lagoon-ecopath` (Mangal).
- Two are appendix (EcoBase withheld; host blocked), marked local-retry. One was rejected.

**Scope:** the Kuroshio coast, Tamsui estuary, Kenting reefs, Feitsui reservoir and montane streams. Search box:
lat 21.5 to 26, lon 119 to 122.5.

## Sweep log
- **Web of Life, GATEWAy** (box, plus keywords taiwan, kuroshio, tamsui, kenting, penghu, chiku, tsengwen) → 0.
- **Mangal** (box) →
  - **89** Lin et al. 2006, Tapong Bay dietary matrix (dataset 25);
  - 1102 (Bulman 2001, SE Australian shelf), which is mis-georeferenced to Tapong Bay coordinates. Off-target.
- **EcoBase** (box) →
  - **266** Kuosheng Bay (17 groups, dissemination true);
  - **267** Chiku lagoon (13 groups, dissemination true);
  - **453** Tapong Bay 2000 (Lin et al. 2008) and **454** Nanwan Bay reef (Liu et al., 2001 data), both "Datas for this model are not available";
  - 445/451 East China Sea and 410/469 South China Sea, which are other rows.
- **Web search** (verbatim):
  `Taiwan Ecopath OR "food web" "Tapong Bay" oyster culture removal OR "Nanwan Bay" coral reef OR Tamsui OR Danshui estuary OR "Feitsui Reservoir" OR "Wuling" stream trophic model functional groups`
  → results:
  - **PMC5079652**, the western-Taiwan humpback dolphin Ecopaths;
  - an NTU thesis with an eastern-Taiwan EwE (tdr.lib.ntu.edu.tw);
  - a PICES 2022 Taiwan presentation, which is slides only;
  - a southern Taiwan Strait Ecopath cited in MDPI *Diversity* 16:572 (primary not identified);
  - Xiamen Bay, which is out of row.
  - Nothing for Tamsui, Feitsui or the montane streams.
- **Access notes:**
  - The PMC supplement links returned a Google reCAPTCHA challenge page. It was not bypassed, and the files were discarded.
  - The same supplements were downloaded from the publisher's own host (journals.plos.org, `article/file?type=supplementary`) as real .docx files.

## Candidates

### xinhuwei-estuary-dolphin-ecopath — Tier 1 (score 12)
- **Source:** Pan C.-W., Chen M.-H., Chou L.-S., Lin H.-J. 2016. The Trophic Significance of the Indo-Pacific
  Humpback Dolphin, *Sousa chinensis*, in Western Taiwan. *PLOS ONE* 11(10):e0165283.
  DOI 10.1371/journal.pone.0165283. **CC BY 4.0**.
- **Files** (PLOS supplements; scratchpad, not committed):
  - S1 Table: input B, P/B, Q/B for the three models (sha256 b835e21b…).
  - S2/S3/S4 Tables: diet matrices for Ez (Zhuoshui estuary; f2a9d9c4…), Dm (offshore; fc027203…) and Ex (Xin-Huwei
    estuary; 83875da4…).
  - S5 Table: data sources (4cc7184c…).
- **Matrix:** each model is **19 groups (17 consumers × 19 prey)**, parsed in full. Each consumer column sums to
  0.99–1.01. Link counts are Ez 114, Dm 112 and Ex 116.
  - Caveat: 33–37 entries per model are printed as "<0.01". These are presence links with no exact weight. Per the salmon rule, they are kept as present with no invented value.
- **Nodes:**
  - top predator: Indo-Pacific humpback dolphin;
  - fish: pelagic piscivorous, benthic piscivorous, large benthic-feeding, small benthic-feeding, zooplanktivorous, omnivorous;
  - invertebrates: cephalopods, stomatopods, crabs, shrimp, gastropods, bivalves, amphipods, polychaetes,
    carnivorous zooplankton, herbivorous zooplankton;
  - basal: phytoplankton, detritus.
  - Usable raw.
- **Story:** the critically endangered Eastern Taiwan Strait humpback dolphin is the apex consumer. The paper argues it
  is a keystone species. Three sites (two estuaries plus offshore) explain why the dolphins favour Xin-Huwei.
  Increased fishing cuts their food, and dolphin decline would not help fishers, because crabs and shrimp would fall too.
- **Scores:** data 3 · story 3 · geography 1 (estuary, heavily represented) · cost 3 · recognition 2 = **12**.
- Recommend Ex (Xin-Huwei) as the primary web. Ez and Dm are companions.

### kuosheng-bay-ecopath — Tier 2 (score 10)
- **Source:** Lin H.-J., Shao K.-T., Hwang J.-S., Lo W.-T., Cheng I.-J., Lee L.-H. 2004. A Trophic Model for
  Kuosheng Bay in Northern Taiwan. *Journal of Marine Science and Technology* 12:424–432.
  DOI 10.51400/2709-6998.2264. EcoBase **266**, dissemination allowed.
- **Matrix:** the EcoBase XML was parsed: **17 groups, 50 non-zero diet links**. Every consumer column sums to 1.000.
- **Nodes:**
  - fish: piscivorous, zooplanktivorous, benthic-feeding, herbivorous, detritivorous;
  - invertebrates: crabs, shrimp, holothuroids, infauna, bivalves, gastropods, barnacles, carnivorous zooplankton, herbivorous zooplankton;
  - basal: phytoplankton, periphyton, detritus.
- **Story:** a small embayment on Taiwan's north coast, beside the Kuosheng nuclear power plant. Lin's group used it
  as the open-coast reference for their lagoon models.
- **Scores:** data 3 · story 2 · geography 1 · cost 3 · recognition 1 = **10**.

### tapong-bay-lagoon-ecopath — Tier 2 (score 10)
- **Source:** Lin H.-J., Dai X.-X., Shao K.-T., Su H.-M., Lo W.-T., Hsieh H.-L., Fang L.-S., Hung J.-J. 2006.
  Trophic structure and functioning in a eutrophic and poorly flushed lagoon in southwestern Taiwan.
  *Marine Environmental Research* 62(1):61–82. DOI 10.1016/j.marenvres.2006.03.003. Mangal **89** (dataset 25).
- **Data:** **18 nodes, 85 weighted links**. The consumer (`node_from`) sums are 0.97–1.00.
- **Nodes:**
  - fish: piscivorous, zooplanktivorous, benthic-feeding, herbivorous, detritivorous;
  - invertebrates: crabs, shrimps, amphipods, barnacles, bivalves, gastropods, polychaetes, **oysters**, carnivorous zooplankton, herbivorous zooplankton;
  - basal: phytoplankton, periphyton, detritus.
- **Story:** an oyster-raft-choked, eutrophic lagoon. A post-removal model exists (Lin et al. 2008; EcoBase 453,
  withheld). Once retrieved, it would make a before/after restoration pair.
- **Scores:** data 3 · story 2 · geography 1 · cost 3 · recognition 1 = **10**.
- Overlaps Kuosheng (same lab and group scheme). If only one is built, prefer Kuosheng for the open-coast contrast,
  or Tapong if the 2008 model is obtained.

### nanwan-bay-reef-ecopath — appendix (access; EcoBase withheld; local-retry)
- Liu P.-J., Shao K.-T., Jan R.-Q., Fan T.-Y., Wong S.-L., Hwang J.-S. et al. Nanwan Bay (Kenting) coral reef
  Ecopath, 2001 data. EcoBase **454**, 18 groups, withheld. Publication details were not confirmed this session.
- Provisional score: data 1 · story 2 (Kenting reef, nuclear-plant thermal outfall) · geography 1 · cost 2 · recognition 2 = **8**.
  It cannot be tiered until a matrix is seen.

### east-taiwan-ewe-thesis — appendix (access; host blocked; local-retry)
- An NTU master's/doctoral thesis (2014, "ntu-103-1") with an EwE model of eastern Taiwan waters (Kuroshio).
  It uses stable isotopes and stomach contents. The PDF is at tdr.lib.ntu.edu.tw, which is blocked by the session
  host allowlist. Group count is unknown.

## Leads screened and rejected (not ledgered unless noted)
- **chiku-lagoon-ecopath** (ledgered as rejected): EcoBase 267, Lin et al. 1999, *Estuar Coast Shelf Sci*, has only
  **13 groups**, below the 15 floor.
- Mangal 1102 is mis-georeferenced (Australian data).
- Tamsui estuary, Feitsui reservoir, montane streams (Wuling, Formosan landlocked salmon): no food-web model found.
  The Chinese-language literature (Airiti) was not searched.
- Southern Taiwan Strait Ecopath (cited in MDPI *Diversity* 16:572): the primary source was not identified. This is a gap.

## Local retry
- `nanwan-bay-reef-ecopath`: find the published paper (Liu et al., probably *Ecol Model* or *J Mar Sci Technol*) and
  its diet table. Or request EcoBase 454.
- `tapong-bay-lagoon-ecopath` companion: Lin et al. 2008 (post-oyster-removal), EcoBase 453. Find the published diet table.
- `east-taiwan-ewe-thesis`: https://tdr.lib.ntu.edu.tw/bitstream/123456789/5511/1/ntu-103-1.pdf (host blocked here).
  Check group count and diet matrix.
