# Second pass in Portuguese — Stage 1 sweep

**Researched:** 2026-12-22 · **Branch:** `feat/check-languages` (adds to the earlier, mostly English sweeps; no earlier file is edited)
**Verdict:** Nothing buildable yet. One lead read and rejected; four blocked theses are worth a local retry.

## Sweep log
- **Web search** (verbatim, standard mode; the engine does not honour `OR` or quotation marks strictly):
  - `"teia trófica" OR "rede trófica" reservatório OR lagoa OR riacho Ecopath dissertação "matriz de dieta" caatinga OR cerrado OR pantanal`
  - `modelo Ecopath manguezal OR estuário OR baía tese dissertação "composição da dieta" compartimentos teia alimentar Brasil OR Moçambique OR Angola OR "Guiné-Bissau"`
  - `"rede trófica" restinga OR "mata atlântica" OR campo rupestre OR bromélia matriz de interações predador-presa artrópodes tese teia alimentar conectância`
- Leads were compared with the ledger, then opened where the host answered.

## Not buildable
- **rio-corrente-goias-ecopath:** Aloisio G.R. 2006, master's thesis, Universidade Federal de Goiás. The diet matrix is printed (Table 3), but the web has only **12 groups**, under the 15 minimum. Rejected.
- Sítios Novos and Sirinhaém: already in the ledger.
- Nothing usable for restinga, Atlantic Forest, campo rupestre, Mozambique, Angola or Guinea-Bissau.

## Local retry
Not opened; group counts come from search results.
- **pirangi-estuary-ecopath** (Ceará, hypersaline estuary, about 20 groups, UFC 2018): `https://repositorio.ufc.br/handle/riufc/34986`; the host reset or closed every connection from this container.
- **Second UFC thesis** (2020, hypersaline semi-arid estuary; which estuary is to confirm): `https://repositorio.ufc.br/bitstream/riufc/55370/1/2020_diss_lmpinto.pdf`; same fault.
- **ribeirao-das-lajes-ecopath** (reservoir, Rio de Janeiro state, UFRRJ): `https://rima.ufrrj.br/jspui/handle/20.500.14407/9170` (see also 14407/11359); the site's security certificate has expired, and we do not bypass that.
- **angelini-usp-reservoir-ecopath** (USP master's thesis with a section titled "Matriz de composição da dieta"; probably the Broa/Lobo reservoir, to confirm): `https://www.teses.usp.br/teses/disponiveis/18/18139/tde-21092022-101203/publico/Angelini_Ronaldo_mestrado.pdf`; connection reset.
- **Semi-arid reservoir, Rio Grande do Norte** (UFRN 2020, item 7e63cc27-436e-4a74-bb13-20a961be865c): `https://repositorio.ufrn.br/` answered 403.
- **Guaratiba/Sepetiba mangrove model** (UFPR 2018, includes the crab *Ucides cordatus*): listed on `bdtd.ibict.br`; host not allowed here.
