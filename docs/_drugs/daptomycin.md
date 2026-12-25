---
layout: default
title: Daptomycin
parent: 僅模型預測 (L5)
nav_order: 79
evidence_level: L5
indication_count: 9
monitor_inn: "Daptomycin"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis", "gout", "pseudoachondroplasia", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "brachyolmia-amelogenesis imperfecta syndrome"]
last_modified_at: 2026-11-20
description: "Daptomycin：預測新適應症為骨關節炎 (osteoarthritis)（證據等級 L5）。原適應症：成人及兒童（1至17歲）革蘭氏陽性菌引起的複雜性皮膚和皮膚組織感染（cSSSI）"
---

# Daptomycin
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

## Daptomycin：從複雜性皮膚感染與菌血症到骨關節炎
{: .text-alpha }

## 一句話總結

Daptomycin 是環狀脂肽類抗生素，原本用於治療革蘭氏陽性菌引起的複雜性皮膚和皮膚組織感染（cSSSI）及金黃色葡萄球菌菌血症。
TxGNN 模型預測它可能對**骨關節炎 (osteoarthritis)** 有效，但目前**沒有臨床試驗**，文獻僅有 10 篇，且多數談的是骨關節「感染」而非退化性骨關節炎，因此證據相當薄弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 成人及兒童（1至17歲）革蘭氏陽性菌引起的複雜性皮膚和皮膚組織感染（cSSSI）；成人金黃色葡萄球菌菌血症（含右側感染性心內膜炎）；兒童金黃色葡萄球菌菌血症 |
| 預測新適應症 | 骨關節炎 (osteoarthritis) |
| TxGNN 預測分數 | 0.9986 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 5 張／共 6 張） |
| 許可證數 | 6 張（有效單方 5／有效複方 0／已註銷 1） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Daptomycin 仿單（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Daptomycin為一種抗菌藥物。[…] Daptomycin會與細菌細胞膜結合，並引起膜電位迅速去極化。此膜電位的喪失會導致DNA、RNA及蛋白質合成受抑制，進而導致細菌細胞死亡。」英文原文："Daptomycin is an antibacterial drug. […] Daptomycin binds to bacterial cell membranes and causes a rapid depolarization of membrane potential. This loss of membrane potential causes inhibition of DNA, RNA, and protein synthesis, which results in bacterial cell death."（[DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8)，版本日期 2022-01-25；查閱日期 2026-11-19）。已知 Daptomycin 是環狀脂肽類抗生素，可使革蘭氏陽性菌的細胞膜去極化而殺菌。這是抗菌作用，與退化性骨關節炎的病理（軟骨退化、關節慢性發炎）沒有直接關聯。

模型給出高分，較可能是「疾病標籤重疊」所致：文獻中的 Daptomycin 研究主要是骨關節感染（如人工關節感染、骨髓炎），檢索時被歸到「osteoarthritis」相關詞彙。這些研究支持的是**感染性**骨關節疾病的治療，不能推論到**退化性**骨關節炎。

值得留意的是，同一份預測清單中排名第 2 的**類風濕性關節炎**有 2025 年的動物研究（膠原誘導關節炎模型），顯示 Daptomycin 可能透過抑制發炎細胞激素與 NF-κB 路徑產生抗發炎作用。但這僅是動物證據，且不屬於本報告主要預測的骨關節炎。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [23519823](https://pubmed.ncbi.nlm.nih.gov/23519823/) | 2013 | 世代研究 | International Orthopaedics | 評估高劑量 Daptomycin 併用 rifampicin 治療革蘭氏陽性菌骨關節感染的安全性與療效 |
| [17999973](https://pubmed.ncbi.nlm.nih.gov/17999973/) | 2008 | 世代研究 | J Antimicrob Chemother | 比較 Daptomycin 與標準治療用於金黃色葡萄球菌菌血症相關骨關節感染的結果 |
| [26235888](https://pubmed.ncbi.nlm.nih.gov/26235888/) | 2015 | 世代研究 | Int J Antimicrob Agents | 高劑量（>6 mg/kg）Daptomycin 用於複雜骨關節及植入物相關感染 |
| [21477701](https://pubmed.ncbi.nlm.nih.gov/21477701/) | 2010 | 世代研究 | Medicina Clinica | 西班牙 EU-CORE 資料庫，Daptomycin 於各類革蘭氏陽性菌感染的實際使用結果 |
| [25650692](https://pubmed.ncbi.nlm.nih.gov/25650692/) | 2015 | 世代研究 | Surgical Infections | 十年間骨關節感染葡萄球菌的微生物特性變化 |
| [22511636](https://pubmed.ncbi.nlm.nih.gov/22511636/) | 2012 | 病例系列 | J Antimicrob Chemother | Daptomycin 用於膝、髖人工關節感染的臨床經驗 |
| [23312602](https://pubmed.ncbi.nlm.nih.gov/23312602/) | 2013 | 調查/綜述 | Int J Antimicrob Agents | 美國感染症醫師處理人工關節感染的用藥偏好調查 |
| [22854340](https://pubmed.ncbi.nlm.nih.gov/22854340/) | 2012 | 體外研究 | J Antibiotics | 人工關節感染分離菌株的體外藥物感受性 |
| [32206362](https://pubmed.ncbi.nlm.nih.gov/32206362/) | 2020 | 病例報告 | Case Reports in Orthopedics | 一名疑似骨關節炎病人，實為慢性紋狀棒狀桿菌化膿性關節炎 |
| [41853106](https://pubmed.ncbi.nlm.nih.gov/41853106/) | 2026 | 病例報告 | ASM Case Reports | 原生關節滑液分離出 Corynebacterium propinquum 的化膿性關節炎 |

以上文獻皆屬骨關節感染或微生物學研究，沒有任何一篇評估 Daptomycin 對退化性骨關節炎的療效。

<!-- review:begin tw-lt-20261225-daptomycin-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Daptomycin 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00451373](https://clinicaltrials.gov/study/NCT00451373) | Acute Renal Failure in the Surgical Intense Care Units - NTUH-SICU-ARF (NSARF) Study | N/A | Unknown | 300 | National Taiwan University Hospital | 2006-07 – 2012-12 |
| [NCT06189885](https://clinicaltrials.gov/study/NCT06189885) | Preoperative Daptomycin Prophylaxis in Two-Stage Exchange Arthroplasty: A Prospective, Randomized, Double-Blinded Trial | N/A | Unknown | 184 | Kaohsiung Chang Gung Memorial Hospital | 2024-08-01 – 2026-07-31 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 2 筆，表上列出 2 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-daptomycin-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Daptomycin 的不重複許可證共 **6 張**：有效單方 5 張、有效複方 0 張、已註銷 1 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（5 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第024565號 | 救必辛注射劑 | 凍晶注射劑 | 台灣東洋藥品工業股份有限公司 | 2031/11/14 | 1. 治療成人及兒童（1至17歲）病人因下列感受性革蘭氏陽性菌引起的複雜性皮膚和皮膚組織感染 (cSSSI)：Staphylococcus aureus（包括methicillin… |
| 衛部藥製字第062130號 | 救必優凍晶注射劑350毫克 | 凍晶注射劑 | 台灣東洋藥品工業股份有限公司 | 2031/03/06 | 1.治療成人及兒童（1至17歲）病人因下列感受性革蘭氏陽性菌引起的複雜性皮膚和皮膚組織感染(cSSSI):Staphylococcus aureus (包括 methicillin… |
| 衛部藥輸字第028622號 | 安托幸 凍晶注射劑 500毫克 | 凍晶注射劑 | 佑立康藥業生技有限公司 | 2028/11/30 | 1. 治療成人及兒童（1至17歲）病人因下列感受性革蘭氏陽性菌引起的複雜性皮膚和皮膚組織感染 (cSSSI)：Staphylococcus aureus（包括methicillin… |
| 衛部藥輸字第028939號 | 欣達效注射劑 | 凍晶注射劑 | 意欣國際有限公司 | 2030/04/10 | 1. 治療成人及兒童（1至17歲）病人因下列感受性革蘭氏陽性菌引起的複雜性皮膚和皮膚組織感染 (cSSSI)： Staphylococcus aureus（包括methicilli… |
| 衛部藥陸輸字第001072號 | 癸醯環肽絲菌素 | （粉） | 誠品貿易股份有限公司 | 2027/10/07 | 抗生素 |

<details><summary><strong>已註銷</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第024700號</td><td>可倍行注射劑</td><td>DAPTOMYCIN</td><td>2019/03/28</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-daptomycin-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Daptomycin 的資料共有 6 張許可證，其中現行有效 5 張、已註銷 1 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 凍晶注射劑 | 4 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 台灣東洋藥品工業股份有限公司 | 2 |
| 許可證持有藥商 | 佑立康藥業生技有限公司 | 1 |
| 許可證持有藥商 | 意欣國際有限公司 | 1 |
| 許可證持有藥商 | 誠品貿易股份有限公司 | 1 |
| 單複方 | 單方 | 5 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 5 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-daptomycin-1 -->

## 安全性考量

- **藥物交互作用**：共查得 12 項交互作用，多為中度，主要包括：
  - 他汀類（Rosuvastatin、Simvastatin）：中度
  - 非類固醇消炎藥（Ibuprofen、Diclofenac、Celecoxib）：中度
  - Cyclosporine、Mycophenolic acid、Ethinylestradiol、Picosulfuric acid、Iobenguane (I-131)：中度
  - Warfarin、Dicoumarol：輕度
- **知識圖譜標示的禁忌相關疾病**（非仿單文字）：肌病變、骨骼肌疾病、家族性週期性麻痺、腹瀉性疾病、困難梭菌結腸炎、新生兒壞死性腸炎、嗜酸性肺炎、肺嗜酸性球增多症、周邊神經病變。
- 文獻中也有 Daptomycin 引起橫紋肌溶解的病例（併發急性痛風性關節炎），顯示肌肉相關安全性須留意，特別是與他汀類併用時。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有任何臨床試驗，文獻皆為骨關節「感染」研究，無法支持退化性骨關節炎的療效。作用機轉（膜去極化抗菌）與疾病病理缺乏合理連結，高分較可能來自疾病標籤重疊。
- 安全性上，肌肉毒性風險與骨關節炎常用的 NSAID、他汀類存在交互作用顧慮，在無療效證據下不宜推進。

**若要推進需要：**
- 補齊 Daptomycin 的作用機轉資料，並釐清與退化性骨關節炎病理的關聯。
- 先以細胞或動物的骨關節炎模型驗證抗發炎或軟骨保護效果。
- 若要探索免疫調節方向，類風濕性關節炎（已有膠原誘導關節炎動物證據）可能是較合理的研究問題，但仍屬早期階段。
- 若仍有興趣於骨關節領域，應將「骨關節感染」與「骨關節炎」明確區分，前者本就屬於抗生素的既有用途範疇。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L4」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Dapzura Rt (daptomycin) prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cb1283e1-35b8-425c-b338-d9ac0c7161f8) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 5 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 2 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

