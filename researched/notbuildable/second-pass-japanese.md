# Second pass in Japanese — Stage 1 sweep

**Researched:** 2026-12-22 · **Branch:** `feat/check-languages` (adds to the earlier, mostly English sweeps; no earlier file is edited)
**Verdict:** Nothing buildable yet. The Lake Biwa models are a good local retry.

## Sweep log
- **Web search** (verbatim, standard mode; the engine does not honour `OR` or quotation marks strictly):
  - `食物網 Ecopath 琵琶湖 OR 霞ヶ浦 OR 干潟 OR 藻場 生態系モデル 食性行列 論文`
  - `水田 食物網 捕食者 クモ カエル 胃内容 食物連鎖 種間関係 表`
  - `琵琶湖の年代別食物網モデルにみられた生物生産力の変化 井戸本純一 Ecopath 滋賀県水産試験場 研究報告`
  - `森林 OR 草原 OR 高山 食物網 種間関係 捕食 被食 行列 島 OR 尾瀬 OR 屋久島 OR 知床 哺乳類 鳥類 昆虫 食物網構造`
- Leads were compared with the ledger, then opened where the host answered.

## Not buildable
- **Sanriku, Kyoto coast:** already in the ledger (appendix).
- No matrix for rice paddies, forests, alpine areas, Shiretoko, Yakushima or Oze.

## Local retry
- **lake-biwa-ecopath:** Idomoto J., Shiga Prefecture report comparing Lake Biwa's food web in the 1960s, 1980s and 2000s with Ecopath: `https://www.pref.shiga.lg.jp/file/attachment/2022979.pdf`. Search engines list the file, but the server returned 404 to us twice. A related report is `.../2022773.pdf` (also 404). Number of groups and presence of a matrix unknown.
