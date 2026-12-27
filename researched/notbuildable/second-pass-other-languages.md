# Second pass in eleven other languages — Stage 1 sweep

**Researched:** 2026-12-22 · **Branch:** `feat/check-languages` (adds to the earlier, mostly English sweeps; no earlier file is edited)
**Verdict:** Nothing buildable. One new appendix row (Ekas Bay). Languages: German, Polish, Nordic (Swedish, Norwegian and Danish terms in one query), Russian, Turkish, Arabic, Persian, Indonesian, Vietnamese, Thai, Korean. Most had only one query, so this is a light check, not proof that nothing exists.

## Sweep log
- **Web search** (verbatim, standard mode; the engine does not honour `OR` or quotation marks strictly):
  - `Nahrungsnetz Dissertation Räuber-Beute-Beziehungen See OR Fluss OR Höhle OR Moor OR Alpen Matrix Arten Magenanalyse`
  - `Nahrungsnetz Ecopath Bodensee OR Ostsee OR Bodden OR Neusiedler See OR Stechlinsee Diätmatrix trophisches Modell Kompartimente Diplomarbeit OR Dissertation`
  - `Nahrungsnetz Tabelle Beute Räuber Arten Lebensgemeinschaft Wattenmeer OR Trockenrasen OR Wald OR Hecke OR Schilf Konsumenten Nahrungsbeziehungen Gilden Ökosystemforschung Bericht pdf`
  - `"sieć troficzna" OR "sieć pokarmowa" jezioro OR las OR torfowisko OR jaskinia gatunki zależności pokarmowe macierz drapieżnik ofiara`
  - `model Ecopath Zatoka Pucka OR "Zalew Szczeciński" OR Mazury OR Śniardwy sieć troficzna skład pokarmu ryb macierz diet`
  - `näringsväv OR næringsnett OR fødenet sjö OR innsjø OR fjord OR myr arter byttedyr predator mageinnhold rapport matrise Ecopath`
  - `трофическая сеть озеро OR тундра OR степь OR водохранилище модель Ecopath матрица питания хищник жертва диссертация виды`
  - `трофические связи биоценоз пустыня OR тундра OR лес OR пещера схема пищевых связей виды хищники жертвы таблица питание птиц млекопитающих насекомых сообщество`
  - `besin ağı Ecopath göl OR lagün OR körfez diyet matrisi fonksiyonel gruplar tez Türkiye`
  - `الشبكة الغذائية نموذج Ecopath بحيرة OR هور OR خليج التركيب الغذائي للأسماك مصفوفة الافتراس`
  - `شبکه غذایی مدل Ecopath دریاچه OR تالاب انزلی OR خلیج فارس OR دریای خزر ماتریس رژیم غذایی گروه های عملکردی`
  - `jaring makanan Ecopath waduk OR danau OR mangrove OR lamun komposisi makanan matriks kelompok fungsional skripsi OR tesis OR disertasi`
  - `lưới thức ăn mô hình Ecopath hồ OR đầm phá OR rừng ngập mặn OR ruộng lúa ma trận thức ăn nhóm chức năng`
  - `สายใยอาหาร แบบจำลอง Ecopath อ่างเก็บน้ำ OR ทะเลสาบ OR ป่าชายเลน OR นาข้าว องค์ประกอบอาหาร วิทยานิพนธ์`
  - `먹이망 Ecopath 모델 호수 OR 저수지 OR 갯벌 OR 논 먹이조성 행렬 기능군 생태계`
- Leads were compared with the ledger, then opened where the host answered.

## Appendix
- **ekas-bay-seagrass-ecopath:** Indrayanti E. 2005. Studi ekosistem Teluk Ekas melalui pendekatan keseimbangan masa. *Ilmu Kelautan* 10(2):85–89. Ekas Bay, Lombok, Indonesia, 1999–2000, **18 groups** from seagrass and seaweed to dolphins. The article prints no diet matrix; Fig. 2 is a box diagram whose lines merge. Diets come largely from FishBase. Appendix: matrix not printed.

## By language
- **German:** no matrix. The Wadden Sea model with 235 species is a marine guild model and was not opened. Nothing for forest, dry grassland, hedges, caves or bogs.
- **Polish, Russian, Arabic, Vietnamese, Thai:** no candidate web.
- **Nordic:** a 2024 *Hydrobiologia* paper on lakes in bog areas (below); the Ullsfjord/Sørfjord system is already in the ledger (`sorfjord-cod-ecopath`).
- **Turkish:** marine models only (Mersin Bay, Marmara). **Korean:** Namyang and Nakdong, already covered.
- **Persian:** Qeshm Island (33 groups) was already noted by the Iran sweep; the Sea of Oman model is below.

## Local retry
- **Bog-area lakes Ecopath** (two lakes with fish, one without): 10.1007/s10750-024-05525-2; Springer redirects to a blocked login host, and Europe PMC returned no record.
- **Northern Sea of Oman, 16 groups:** `https://jifro.ir/article-1-4312-en.pdf`; the host reset or closed every connection from this container.
- **Seruway mangrove, Aceh Tamiang, Indonesia:** `https://repository.ipb.ac.id/handle/123456789/103338`; the file link returned a web page instead of the PDF, probably a login.
