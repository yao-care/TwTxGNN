---
layout: default
title: Cefoperazone
parent: 僅模型預測 (L5)
nav_order: 59
evidence_level: L5
indication_count: 9
last_modified_at: 2026-10-29
description: "Cefoperazone：預測新適應症為硬化性膽管炎 (Sclerosing Cholangitis)（證據等級 L5）。原適應症：抗生素（用於感受性細菌感染）"
monitor_inn: "Cefoperazone"
predicted_indications: ["sclerosing cholangitis", "rheumatoid arthritis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachydactyly-syndactyly syndrome", "gout", "bronchitis", "meningococcal infection", "infectious otitis media", "IgG4-related sclerosing cholangitis"]
---

# Cefoperazone
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
{: .fs-6 .fw-300 }

---

## 目錄
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## 藥師評估報告

</div>

## Cefoperazone：從抗生素（細菌感染）到硬化性膽管炎
{: .text-alpha }

## 一句話總結

Cefoperazone（頭孢哌酮）是一種頭孢菌素類抗生素，原本用於治療感受性細菌引起的感染。
TxGNN 模型預測它可能對**硬化性膽管炎 (Sclerosing Cholangitis)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 抗生素（用於感受性細菌感染） |
| 預測新適應症 | 硬化性膽管炎 (Sclerosing Cholangitis) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 19 張／共 44 張） |
| 許可證數 | 44 張（有效單方 12／有效複方 7／已註銷 25） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Cefoperazone 作用機轉（非官方翻譯）：「細菌青黴素結合蛋白抑制劑」。英文原文："Bacterial penicillin-binding protein inhibitor"（[ChEMBL CHEMBL1200482 (cefoperazone sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200482)，CC BY-SA 3.0；查閱日期 2026-12-01）。就已知資訊，Cefoperazone 是 β-內醯胺類抗生素，透過結合細菌的青黴素結合蛋白 (PBP) 來抑制細胞壁合成。它在膽汁中的排泄濃度很高，這是它與膽道疾病之間最直接的連結。

因此，這個預測在機轉上只有一種合理的情況：**硬化性膽管炎併發細菌性膽管炎**。這種情況下，抗生素可以治療感染。

但硬化性膽管炎本身的核心病程是自體免疫與纖維化，Cefoperazone 對這個過程沒有已知作用。因此，它不太可能改變疾病本身的進程，只能處理合併的細菌感染。這也與原適應症中已列有膽囊炎、膽管炎等感染重疊，不算真正的新適應症。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

<!-- review:begin tw-lt-20261225-cefoperazone-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Cefoperazone 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05654090](https://clinicaltrials.gov/study/NCT05654090) | Evaluate Bioequivalence of Burotam (1/1 g/Vial) | Phase 4 | Unknown | 14 | Taichung Veterans General Hospital | 2022-08-25 – 2023-02-20 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-cefoperazone-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Cefoperazone 的不重複許可證共 **44 張**：有效單方 12 張、有效複方 7 張、已註銷 25 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（12 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第028538號 | "生達"綠膿黴素注射劑１公克（西弗匹拉隆） | 注射劑 | 生達化學製藥股份有限公司 | 2030/03/17 | 適用於治療感受性細菌所引起的下列感染：上下呼吸道感染、上下泌尿道感染、腹膜炎、膽囊炎、膽管炎及其他腹腔內感染、敗血病、腦膜炎皮膚及軟組織感染、骨關節感染、骨盆發炎、子宮內膜炎、淋病… |
| 衛署藥製字第028539號 | "生達"綠膿黴素注射劑５００公絲（西弗匹拉隆） | 注射劑 | 生達化學製藥股份有限公司 | 2030/03/17 | 適用於治療由感受性細菌所引起的下列感染：上下呼吸道感染、上下泌尿道感染、腹膜炎、膽囊炎、膽管炎、及其他腹腔內感染、敗血病、腦膜炎、皮膚及軟組織感染、骨關節感染、骨盆發炎、淋病及其他… |
| 衛署藥製字第029078號 | "永信"信福黴素注射劑（西弗匹拉隆） | 乾粉注射劑 | 永信藥品工業股份有限公司 | 2028/08/05 | 由感受性細菌所引起的下列感染症：呼吸道感染症、腹膜炎及其他腹腔內感染症、細菌性敗血症、皮膚及皮膚組織之感染症、骨盆炎症性疾患、子宮內膜炎及其他女性生殖道感染症 |
| 衛署藥製字第029351號 | "優良"優頌黴素注射劑１公克（西弗匹拉隆） | 注射劑 | 優良化學製藥股份有限公司 | 2029/01/07 | 治療具有感受性細菌所引起之感染症、如呼吸道器官感染、腹膜炎及腹腔內感染、細菌性敗血症、皮膚及皮膚組織感染、泌尿器官感染、骨盆炎症、子宮內膜炎及其他女性生殖器官感染症 |
| 衛署藥製字第034331號 | "瑞安"速妥注射劑（西弗匹拉隆） | 乾粉注射劑 | 瑞安大藥廠股份有限公司 | 2031/09/13 | 由感受性細菌所引起之下列感染症：呼吸道感染症、腹膜炎及其他腹腔內感染症、細菌性敗血症、皮膚及皮膚組織之感染症、骨盆炎症性疾患、子宮內膜炎及其他女性生殖道感染症。 |
| 衛署藥製字第035473號 | "政德" 歐力隆乾粉注射劑 | 乾粉注射劑 | 政德製藥股份有限公司 | 2027/07/21 | 由感受性細菌所引起的下列感染症：呼吸道感染症、腹膜炎及其他 腹腔內感染症、細菌性敗血症、皮膚及皮膚組織之感染症、骨盆炎 症性疾患、子宮內膜炎及其他女性生殖道感染症。 |
| 衛署藥製字第036510號 | 安治妥肌肉/靜脈乾粉注射劑 | 乾粉注射劑 | 意欣國際有限公司 | 2028/06/25 | 適用於治療由感受性細菌所引起的下列感染：上下呼吸道感染、上下泌尿道感染、腹膜炎、膽囊炎、膽管炎、及其他腹腔內感染、敗血病、腦膜炎、皮膚及軟組織感染、骨關節感染、骨盆發炎、淋病及其他… |
| 衛署藥製字第036763號 | 清華注射劑（西弗匹拉隆） | 注射劑 | 瑞士藥廠股份有限公司 | 2028/09/21 | 葡萄球菌、鏈球菌、肺炎雙球菌、腦膜炎球菌及其他具有感受性細菌引起之感染性。 |
| 衛署藥製字第039078號 | 歐寶賜福注射劑（西弗匹拉隆） | 乾粉注射劑 | 中國化學製藥股份有限公司台南三廠 | 2030/07/22 | 適用於治療由感受性細菌所引起的下列感染：上、下呼吸道感染、上、泌尿道感染、腹膜炎、膽囊炎、膽管炎及其它腹腔內感染、敗血病、腦膜炎、皮膚及軟組織感染、骨關節感染、骨盆發炎、淋病及其它… |
| 衛署藥製字第039094號 | "榮民"舒復得注射劑(西弗匹拉隆) | 乾粉注射劑 | 榮民製藥股份有限公司 | 2030/10/27 | 葡萄球菌、鏈球菌、肺炎雙球菌、腦膜炎球菌及其他具有感受性細菌引起之感染性。 |
| 衛部藥陸輸字第000909號 | 頭孢匹拉腙鈉 | （粉） | 龍大生技股份有限公司 | 2029/12/09 | 抗生素 |
| 衛部藥陸輸字第001241號 | 頭孢匹拉腙納鹽 | （粉） | 台灣荃新股份有限公司 | 2030/11/05 | 抗生素 |

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（7 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛部藥製字第058156號 | 博益欣注射劑 | SULBACTAM(AS SODIUM)STERILE、SULBACTAM(AS SODIUM)STERILE、SULB… | 乾粉注射劑 | 適用於治療由感受性細菌所引起的下列感染：上、下呼吸道感染、上、下泌尿道感染、腹膜炎、膽囊炎、膽管炎及其他腹腔內感染、骨盆發炎、子宮內膜炎及其他生殖道感染、以及創傷燙傷、手術後之二次… |
| 衛部藥製字第060278號 | 賜復坦乾粉靜脈注射劑 | SULBACTAM(AS SODIUM)STERILE、SULBACTAM(AS SODIUM)STERILE、SULB… | 乾粉注射劑 | 適用於治療由感受性細菌所引起的下列感染：上、下呼吸道感染、上、下泌尿道感染、腹膜炎、膽囊炎、膽管炎及其它腹腔內感染、骨盆發炎、子宮內膜炎及其它生殖道感染、以及創傷燙傷、手術後之二次… |
| 衛部藥製字第061039號 | 布洛坦乾粉注射劑 | SULBACTAM(AS SODIUM)STERILE、SULBACTAM(AS SODIUM)STERILE、SULB… | 乾粉注射劑 | 適用於治療由感受性細菌所引起的下列感染：上、下呼吸道感染、上、下泌尿道感染、腹膜炎、膽囊炎、膽管炎及其他腹腔內感染、骨盆發炎、子宮內膜炎及其他生殖道感染、以及創傷燙傷、手術後之二次… |
| 衛部藥陸輸字第000971號 | 頭孢匹拉腙鈉舒巴坦鈉 | Cefoperazone Sodium、Sulbactam Sodium | （粉） | 抗生素。 |
| 衛部藥陸輸字第001007號 | 頭孢哌𠯤酮鈉鹽-碸丙內醯胺鈉鹽 | Cefoperazone Sodium、Sulbactam Sodium (1:1) | （粉） | 抗生素 |
| 衛部藥陸輸字第001008號 | 頭孢哌𠯤酮鈉鹽-碸丙內醯胺鈉鹽 | Cefoperazone Sodium、Sulbactam Sodium (1:1) | （粉） | 抗生素。 |
| 衛部藥陸輸字第001273號 | 頭孢哌𠯤酮鈉鹽-碸丙內醯胺鈉鹽 | Cefoperazone Sodium、Sulbactam Sodium (1:1) | （粉） | 抗生素 |

<details><summary><strong>已註銷</strong>（25 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第025325號</td><td>先復癒黴素肌肉及靜脈注射劑１公克（西弗匹拉隆）</td><td>CEFOPERAZONE (SODIUM)</td><td>2013/10/08</td></tr><tr><td>衛署藥製字第025397號</td><td>先復癒黴素肌肉及靜脈注射劑２公克（西弗匹拉隆）</td><td>CEFOPERAZONE (SODIUM)</td><td>2013/10/08</td></tr><tr><td>衛署藥製字第025398號</td><td>先復癒黴素肌肉及靜脈注射劑０．５公克（西弗匹拉隆）</td><td>CEFOPERAZONE (SODIUM)</td><td>2013/10/08</td></tr><tr><td>衛署藥製字第029093號</td><td>欣朗注射劑５００公絲（西弗匹拉隆）</td><td>CEFOPERAZONE (SODIUM)</td><td>1996/04/27</td></tr><tr><td>衛署藥製字第030625號</td><td>西弗宗注射劑０．５公克、１公克（西弗拉隆）</td><td>CEFAZOLIN (SODIUM)、CEFOPERAZONE (SODIUM)</td><td>2015/04/21</td></tr><tr><td>衛署藥製字第030781號</td><td>"聯邦" 優榮注射劑０．５公克、１公克（西弗匹拉隆）</td><td>CEFOPERAZONE (SODIUM)、CEFOPERAZONE (SODIUM)</td><td>2023/08/15</td></tr><tr><td>衛署藥製字第032061號</td><td>賜復壯注射劑（西弗匹拉隆）</td><td>CEFOPERAZONE (SODIUM)、CEFOPERAZONE (SODIUM)</td><td>2015/01/09</td></tr><tr><td>衛署藥製字第039084號</td><td>喜龍乾粉注射劑（西弗匹拉隆）</td><td>CEFOPERAZONE (SODIUM)、CEFOPERAZONE (SODIUM)</td><td>2016/09/19</td></tr><tr><td>衛署藥製字第039714號</td><td>欣朗注射劑５００公絲（西弗匹拉隆）</td><td>CEFOPERAZONE (SODIUM)</td><td>2016/09/07</td></tr><tr><td>衛署藥輸字第010404號</td><td>西弗匹拉隆鈉</td><td>CEFOPERAZONE SODIUM</td><td>2005/06/15</td></tr><tr><td>衛署藥輸字第015658號</td><td>西弗匹拉隆鈉注射用</td><td>CEFOPERAZONE SODIUM</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第016255號</td><td>西弗匹拉隆</td><td>CEFOPERAZONE (SODIUM)</td><td>2000/10/20</td></tr><tr><td>衛署藥輸字第016385號</td><td>西佛朗黴素注射劑２公克</td><td>CEFOPERAZONE (SODIUM)</td><td>1994/03/11</td></tr><tr><td>衛署藥輸字第016565號</td><td>西佛朗黴素注射劑１公克</td><td>CEFOPERAZONE SODIUM</td><td>1994/03/11</td></tr><tr><td>衛署藥輸字第017034號</td><td>達得肌肉注射劑１０００公絲</td><td>CEFOPERAZONE (SODIUM)</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第018246號</td><td>西弗匹拉隆鈉</td><td>CEFOPERAZONE SODIUM</td><td>2005/06/15</td></tr><tr><td>衛署藥輸字第019790號</td><td>西弗匹拉隆鈉</td><td>CEFOPERAZONE SODIUM</td><td>2003/03/03</td></tr><tr><td>衛署藥輸字第020357號</td><td>先復癒黴素肌肉及靜脈注射劑１公克</td><td>CEFOPERAZONE SODIUM</td><td>2010/08/24</td></tr><tr><td>衛署藥輸字第020358號</td><td>先復癒黴素肌肉疾靜脈注射劑０．５公克</td><td>CEFOPERAZONE SODIUM</td><td>2010/08/24</td></tr><tr><td>衛署藥輸字第020359號</td><td>先復癒黴素肌肉疾靜脈注射劑二公克</td><td>CEFOPERAZONE SODIUM</td><td>2010/08/24</td></tr><tr><td>衛署藥輸字第020491號</td><td>"艾施多華" 無菌西福博拉樂鈉</td><td>CEFOPERAZONE(AS SODIUM)STERILE</td><td>2009/12/21</td></tr><tr><td>衛署藥輸字第021013號</td><td>斯服幸肌肉注射劑１０００公絲</td><td>CEFOPERAZONE SODIUM、LIDOCAINE HCL</td><td>2005/06/03</td></tr><tr><td>衛署藥陸輸字第000570號</td><td>西弗匹拉隆鈉</td><td>Cefoperazone Sodium</td><td>2024/05/06</td></tr><tr><td>衛部藥製字第060979號</td><td>雪服安注射劑</td><td>CEFOPERAZONE (SODIUM)、CEFOPERAZONE (SODIUM)、CEFOPERAZONE (SO…</td><td>2024/12/18</td></tr><tr><td>衛部藥陸輸字第000837號</td><td>頭孢匹拉腙鈉舒巴坦鈉</td><td>Cefoperazone Sodium、Sulbactam Sodium 1：1 sterile mixture</td><td>2024/05/06</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-cefoperazone-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Cefoperazone 的資料共有 44 張許可證，其中現行有效 19 張、已註銷 25 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 乾粉注射劑 | 9 |
| 劑型 | （粉） | 6 |
| 劑型 | 注射劑 | 4 |
| 許可證持有藥商 | 龍大生技股份有限公司 | 3 |
| 許可證持有藥商 | 生達化學製藥股份有限公司 | 2 |
| 許可證持有藥商 | 永信藥品工業股份有限公司 | 2 |
| 許可證持有藥商 | 中國化學製藥股份有限公司台南三廠 | 2 |
| 許可證持有藥商 | 台灣荃新股份有限公司 | 2 |
| 許可證持有藥商 | 其餘 8 種 | 8 |
| 單複方 | 單方 | 12 |
| 單複方 | 複方 | 7 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 19 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-cefoperazone-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自模型知識圖譜的藥物－疾病關聯，不是仿單內容）：肝病、膽囊疾病、血液凝固疾病、困難梭狀桿菌結腸炎、新生兒壞死性腸炎、先天性凝血酶原缺乏、維生素 K 缺乏出血症、消化系統疾病、腸道疾病。其中肝病與膽囊疾病與預測的新適應症直接相關，使用前需特別評估。
- **藥物交互作用**：共 14 項，皆為中度。主要包括：
  - 胺基糖苷類抗生素：Kanamycin、Neomycin、Streptomycin、Amikacin、Gentamicin
  - 抗凝血藥：Warfarin、Heparin
  - 其他：Ethanol、Chloramphenicol、Ethinylestradiol、Mycophenolic acid、Pemetrexed、Picosulfuric acid

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這個預測只有模型分數支持，沒有臨床試驗或文獻佐證（L5）。
- 藥物的作用方式是抗菌，對硬化性膽管炎的自體免疫與纖維化病程沒有已知作用。唯一合理的用途是治療合併的細菌性膽管炎，而這已涵蓋在既有的感染適應症內。

**若要推進需要：**
- 釐清目標是「治療疾病本身」還是「治療合併的細菌性膽管炎」。若為後者，應視為既有適應症的延伸使用，而非新適應症。
- 搜尋並蒐集 Cefoperazone 用於硬化性膽管炎病人的臨床或觀察性資料。
- 補齊詳細的作用機轉資料。
- 評估肝膽疾病病人使用時的安全性，包括凝血功能與肝功能監測，以及已知交互作用藥物的管理。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證表中 4 列為 cefoperazone＋sulbactam 複方 | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 把鮑曼不動桿菌列為 cefoperazone 主要抗菌目標 | 報告重生後已無此錯誤（2026-10-15：新報告未再把鮑曼不動桿菌列為 cefoperazone 的抗菌目標；原為加註） | [Drugs@FDA：CEFOBID（cefoperazone）仿單（2017），Microbiology](https://www.accessdata.fda.gov/drugsatfda_docs/label/2017/050551s045lbl.pdf) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1200482 (cefoperazone sodium): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1200482) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 19 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

