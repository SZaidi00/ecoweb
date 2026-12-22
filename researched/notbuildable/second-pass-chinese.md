# Second pass in Chinese — Stage 1 sweep

**Researched:** 2026-12-22 · **Branch:** `feat/check-languages` (adds to the earlier, mostly English sweeps; no earlier file is edited)
**Verdict:** Nothing buildable. Two leads read without a usable matrix; the Poyang Lake pair is the best local retry.

## Sweep log
- **Web search** (verbatim, standard mode; the engine does not honour `OR` or quotation marks strictly):
  - `湖泊 Ecopath 模型 食物网结构 食物组成矩阵 功能组 东北 OR 云南 OR 青海湖 OR 内蒙古 能量流动`
  - `草原 OR 高寒草甸 OR 森林 食物网 捕食关系 矩阵 物种 网络 营养级 学位论文 食性分析`
  - `水库 OR 河流 OR 河口 Ecopath 生态系统 食物矩阵 食性组成 营养通道 表2 功能群`
  - `稻田 节肢动物 食物网 捕食 营养关系 群落 种类 矩阵 蜘蛛 稻飞虱`
  - `青海湖 食物网 普通鸬鹚 裸鲤 Ecopath 营养结构 功能组`
  - `洱海 OR 滇池 OR 抚仙湖 OR 呼伦湖 OR 兴凯湖 Ecopath 食物网模型 食物组成 功能组 矩阵 表`
  - `红树林 OR 海草床 OR 盐沼 食物网 Ecopath 模型 食性矩阵 功能群 湿地 鸟类 蟹类`
  - `鄱阳湖 十年禁渔 Ecopath 食物网 江豚 功能组 食性矩阵 附表`
- Leads were compared with the ledger, then opened where the host answered.

## Appendix
- **lake-shankou-ecopath:** Shi Z.Y., Zhang J.T., Huang W.H. et al. 2023. Trophic structure and evolution trend of Lake Shankou ecosystem, in northeast China. *Journal of Environmental Engineering Technology* 13(3):1204–1213, 10.12153/j.issn.1674-991X.20220533. A mountain reservoir lake in north-east China with taimen, pike and catfish, **17 groups** (2014). It would fit well, but links appear only as a drawing (Fig. 2) whose curves cross and merge, and we do not guess links. Appendix: matrix not printed. Asking the authors is the way forward.

## Not buildable
- **Mulan River, Fujian** (*Journal of Hohai University* 2026, 54(2)): three models of 11 (river), 13 (estuary) and 15 (bay) groups. No diet matrix found in the paper.
- **Qiandao, Danjiangkou:** already in the ledger. **Dianchi:** already rejected (12 groups).
- Nothing for Qinghai Lake, Hulun, Fuxian, Xingkai, grassland or forest.

## Local retry
- **poyang-lake-fishing-ban-ecopath:** Yang et al. 2024, *Acta Hydrobiologica Sinica*, 10.7541/2024.2023.0429; the lake before and after the Yangtze fishing ban (2018 and 2021). Candidate copy: `https://www.sciengine.com/doi/pdfView/7EE18AB2A6BA4E02B64259A3F393B797`. The host rate-limited us (429), so we stopped. Number of groups and presence of a matrix unknown.
- **fuzhou-rice-paddy-arthropod-web:** *Chinese Journal of Applied Ecology* 1993, 4(3):278, rice arthropods analysed with an adjacency matrix: `https://www.cjae.net/CN/Y1993/V4/I3/278`; the host closed the connection.
- **Changtan Reservoir Ecopath** (`hjgcjsxb.org.cn`, 20220131): not opened.
