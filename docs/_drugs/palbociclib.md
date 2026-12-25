---
layout: default
title: Palbociclib
parent: 僅模型預測 (L5)
nav_order: 205
evidence_level: L5
indication_count: 4
monitor_inn: "Palbociclib"
predicted_indications: ["hyperthyroidism", "rheumatoid arthritis", "thrombotic disease", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta"]
last_modified_at: 2026-11-20
description: "Palbociclib：預測新適應症為甲狀腺機能亢進 (Hyperthyroidism)（證據等級 L5）。原適應症：荷爾蒙受體 (HR) 陽性、HER2 陰性之局部晚期或轉移性乳癌，可與芳香環轉化酶抑制劑或 fulvestrant 併用"
---

# Palbociclib
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Palbociclib：從乳癌到甲狀腺機能亢進（hyperthyroidism）
{: .text-alpha }

## 一句話總結

Palbociclib 是 CDK4/6 抑制劑，原本用於荷爾蒙受體陽性、HER2 陰性的局部晚期或轉移性乳癌。
TxGNN 模型對 **甲狀腺機能亢進 (Hyperthyroidism)** 給出最高的預測分數，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。
在本次預測清單中，證據相對較多的方向是**類風濕性關節炎**（4 篇文獻，含 1 例個案報告）與**骨髓性白血病**（4 個臨床試驗、約 20 篇文獻），詳見下方補充說明。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 荷爾蒙受體 (HR) 陽性、HER2 陰性之局部晚期或轉移性乳癌，可與芳香環轉化酶抑制劑或 fulvestrant 併用 |
| 預測新適應症 | 甲狀腺機能亢進 (Hyperthyroidism) |
| TxGNN 預測分數 | 0.9944 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 6 張／共 6 張） |
| 許可證數 | 6 張（有效單方 6／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

Palbociclib 是 CDK4/6 抑制劑，作用是阻斷 Rb 蛋白磷酸化，使細胞停滯在 G1-S 期，抑制細胞增殖。根據美國 FDA 核准的 Palbociclib 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Palbociclib 是細胞週期蛋白依賴性激酶（CDK）4 及 6 的抑制劑。細胞週期蛋白 D1 及 CDK4/6 位於導致細胞增殖的訊息傳遞路徑下游。在體外試驗中，palbociclib 透過阻斷細胞週期由 G1 期進入 S 期，減少雌激素受體（ER）陽性乳癌細胞株的細胞增殖。」英文原文："Palbociclib is an inhibitor of cyclin-dependent kinases (CDK) 4 and 6. Cyclin D1 and CDK4/6 are downstream of signaling pathways which lead to cellular proliferation. In vitro, palbociclib reduced cellular proliferation of estrogen receptor (ER)-positive breast cancer cell lines by blocking progression of the cell from G1 into S phase of the cell cycle."（[DailyMed: Ibrance (palbociclib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89a142d5-7e61-48bf-9e77-e2cd124c4792)，版本日期 2026-07-06；查閱日期 2026-11-19）。

就甲狀腺機能亢進而言，目前**沒有已知機轉**將 CDK4/6 抑制與甲狀腺素過量連結起來。此分數來自 TxGNN 模型（深度學習），可能反映模型從相關疾病間學到的相似性，而非生物學證據。分數雖高，但缺乏任何實證支持，應視為假說而非有力線索。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 其他預測方向補充

以下為同一份預測清單中證據相對較多的方向，供後續優先順序參考：

| 預測適應症 | TxGNN 分數 | 證據等級 | 摘要 |
|-----------|-----------|---------|------|
| 類風濕性關節炎 | 0.9936 | L4 | 1 例乳癌合併類風濕性關節炎病人使用 palbociclib 後關節炎改善的個案報告 ([33587021](https://pubmed.ncbi.nlm.nih.gov/33587021/))；動物研究顯示抑制 CDK6 可減少滑膜增生 ([39940918](https://pubmed.ncbi.nlm.nih.gov/39940918/))。尚無臨床試驗。 |
| 血栓性疾病 | 0.9932 | L5 | 文獻顯示 CDK4/6 抑制劑可能**增加**血栓風險，這是安全性警訊，不是治療機會。 |

其餘預測（甲狀腺素抵抗）均無支持證據或機轉。

<!-- review:begin tw-lt-20261225-palbociclib-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Palbociclib 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02513394](https://clinicaltrials.gov/study/NCT02513394) | PALbociclib CoLlaborative Adjuvant Study | Phase 3 | Active Not Recruiting | 5796 | Changhua Christian Hospital/General Surgery · Kaohsiung Medical University Hospital · National Cheng Kung University Hospital, Division of Hemato-Oncology, Dept. Internal Medicine 等 2 家 | 2015-08 – 2028-12 |
| [NCT04711252](https://clinicaltrials.gov/study/NCT04711252) | A Comparative Study of AZD9833 Plus Palbociclib Versus Anastrozole Plus Palbociclib in Patients With ER-Positive HER2 Negative Breast Cancer Who Have… | Phase 3 | Active Not Recruiting | 1371 | Research Site | 2021-01-28 – 2029-02-01 |
| [NCT07492641](https://clinicaltrials.gov/study/NCT07492641) | BGB-43395 Plus Letrozole Versus CDK4/6i Plus Letrozole for Patients With Advanced or Metastatic HR+/HER2- Breast Cancer Who Have Not Received Prior Tr… | Phase 3 | Recruiting | 1200 | Taipei Veterans General Hospital · China Medical University Hospital · National Cheng Kung University Hospital 等 1 家 | 2026-05-22 – 2035-01 |
| [NCT06757634](https://clinicaltrials.gov/study/NCT06757634) | Phase 3 Study of Gedatolisib as First-Line Treatment for Patients With HR-Positive, HER2-Negative Advanced Breast Cancer (VIKTORIA-2) | Phase 3 | Recruiting | 1180 | Changhua Christian Medical Foundation - Changhua Christian Hospital - Neurology · National Taiwan University Hospital - Yunlin Branch - Oncology · Kaohsiung Medical University - Chung-Ho Memorial Hospital - Breast Surgery 等 9 家 | 2025-07-24 – 2033-07-30 |
| [NCT04478266](https://clinicaltrials.gov/study/NCT04478266) | Amcenestrant (SAR439859) Plus Palbociclib as First Line Therapy for Patients With ER (+) HER2(-) Advanced Breast Cancer | Phase 3 | Terminated | 1068 | Investigational Site Number :1580007 · Investigational Site Number :1580002 · Investigational Site Number :1580001 等 1 家 | 2020-10-14 – 2023-05-26 |
| [NCT06065748](https://clinicaltrials.gov/study/NCT06065748) | A Study to Evaluate Efficacy and Safety of Giredestrant Compared With Fulvestrant (Plus a CDK4/6 Inhibitor), in Participants With ER-Positive, HER2-Ne… | Phase 3 | Active Not Recruiting | 1050 | Hsin-Chu Branch of National Taiwan University Hospital · China Medical University Hospital · Veterans General Hospital 等 3 家 | 2023-12-11 – 2029-02-12 |
| [NCT06760637](https://clinicaltrials.gov/study/NCT06760637) | Study of PF-07220060 With Letrozole in Adults With HR-positive HER2-negative Breast Cancer Who Have Not Received Anticancer Treatment for Advanced/Met… | Phase 3 | Active Not Recruiting | 1037 | National Taiwan University Hospital - Hsinchu branch · Taichung Veterans General Hospital · National Cheng Kung University Hospital 等 5 家 | 2025-01-06 – 2037-12-29 |
| [NCT04546009](https://clinicaltrials.gov/study/NCT04546009) | A Study Evaluating the Efficacy and Safety of Giredestrant Combined With Palbociclib Compared With Letrozole Combined With Palbociclib in Participants… | Phase 3 | Active Not Recruiting | 992 | China Medical University Hospital · National Cheng Kung Uni Hospital · Veterans General Hospital 等 3 家 | 2020-10-09 – 2028-07-28 |
| [NCT04862663](https://clinicaltrials.gov/study/NCT04862663) | Capivasertib + CDK4/6i + Fulvestrant for Advanced/Metastatic HR+/HER2- Breast Cancer (CAPItello-292) | Phase 3 | Active Not Recruiting | 893 | Research Site | 2021-05-10 – 2029-08-14 |
| [NCT07174336](https://clinicaltrials.gov/study/NCT07174336) | A Study of Tersolisib (LY4064809/STX-478) With Other Anti-Cancer Treatments in Participants With Advanced Breast Cancer With a Genetic Change (PIK3CA) | Phase 3 | Recruiting | 800 | Taichung Veterans General Hospital · National Cheng Kung University Hospital · Chi Mei Medical Center 等 4 家 | 2025-12-22 – 2033-05 |
| [NCT06380751](https://clinicaltrials.gov/study/NCT06380751) | Saruparib (AZD5305) Plus Camizestrant or Plus Endocrine Therapy, Compared With CDK4/6 Inhibitor Plus Endocrine Therapy or Plus Camizestrant in HR-Posi… | Phase 3 | Recruiting | 788 | Research Site | 2024-08-01 – 2031-12-30 |
| [NCT05501886](https://clinicaltrials.gov/study/NCT05501886) | Gedatolisib Plus Fulvestrant With or Without Palbociclib vs Standard-of-Care for the Treatment of Patients With Advanced or Metastatic HR+/HER2- Breas… | Phase 3 | Active Not Recruiting | 701 | Changhua Christian Hospital · Kaohsiung Medical University Chung-Ho Memorial Hospital · Taipei Medical University - Shuang Ho Hospital 等 5 家 | 2022-12-08 – 2026-12-31 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 25 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-palbociclib-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Palbociclib 的不重複許可證共 **6 張**：有效單方 6 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（6 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第027102號 | 愛乳適 膠囊75毫克 | 膠囊劑 | 輝瑞大藥廠股份有限公司 | 2032/05/04 | 一、 HER2陰性乳癌 1. 對於荷爾蒙受體為陽性、第二型人類表皮生長因子接受體(HER2)呈陰性之局部晚期或轉移性乳癌之婦女或男性，本品可與芳香環轉化酶抑制劑(aromatase… |
| 衛部藥輸字第027103號 | 愛乳適 膠囊100毫克 | 膠囊劑 | 輝瑞大藥廠股份有限公司 | 2032/05/04 | 一、 HER2陰性乳癌 1. 對於荷爾蒙受體為陽性、第二型人類表皮生長因子接受體(HER2)呈陰性之局部晚期或轉移性乳癌之婦女或男性，本品可與芳香環轉化酶抑制劑(aromatase… |
| 衛部藥輸字第027104號 | 愛乳適 膠囊125毫克 | 膠囊劑 | 輝瑞大藥廠股份有限公司 | 2032/05/04 | 一、 HER2陰性乳癌 1. 對於荷爾蒙受體為陽性、第二型人類表皮生長因子接受體(HER2)呈陰性之局部晚期或轉移性乳癌之婦女或男性，本品可與芳香環轉化酶抑制劑(aromatase… |
| 衛部藥輸字第028005號 | 愛乳適膜衣錠75毫克 | 膜衣錠 | 輝瑞大藥廠股份有限公司 | 2031/01/15 | 一、 HER2陰性乳癌 1. 對於荷爾蒙受體為陽性、第二型人類表皮生長因子接受體(HER2)呈陰性之局部晚期或轉移性乳癌之婦女或男性，本品可與芳香環轉化酶抑制劑(aromatase… |
| 衛部藥輸字第028006號 | 愛乳適膜衣錠100毫克 | 膜衣錠 | 輝瑞大藥廠股份有限公司 | 2031/01/14 | 一、 HER2陰性乳癌 1. 對於荷爾蒙受體為陽性、第二型人類表皮生長因子接受體(HER2)呈陰性之局部晚期或轉移性乳癌之婦女或男性，本品可與芳香環轉化酶抑制劑(aromatase… |
| 衛部藥輸字第028007號 | 愛乳適膜衣錠125毫克 | 膜衣錠 | 輝瑞大藥廠股份有限公司 | 2031/01/14 | 一、 HER2陰性乳癌 1. 對於荷爾蒙受體為陽性、第二型人類表皮生長因子接受體(HER2)呈陰性之局部晚期或轉移性乳癌之婦女或男性，本品可與芳香環轉化酶抑制劑(aromatase… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（CDK4/6 抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單；文獻中提及 palbociclib 與骨髓抑制相關 |
| 監測項目 | 血液學參數（CBC）等，請依原廠仿單 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

<!-- review:begin tw-lf-20261225-palbociclib-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Palbociclib 的資料共有 6 張許可證，其中現行有效 6 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膠囊劑 | 3 |
| 劑型 | 膜衣錠 | 3 |
| 許可證持有藥商 | 輝瑞大藥廠股份有限公司 | 6 |
| 單複方 | 單方 | 6 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 6 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-palbociclib-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 305 筆交互作用。主要（Major）等級包括 Clarithromycin、Cobicistat、Deferiprone、Samarium (153Sm) lexidronam；常見中度（Moderate）等級包括 Aprepitant、Dexamethasone、Cimetidine、Simvastatin、Miconazole 等。
- **血栓風險**：藥物安全性監測研究與個案報告提示 CDK4/6 抑制劑可能與血栓栓塞事件相關。
- **肺部毒性**：文獻提及 CDK4/6 抑制劑可能與間質性肺病等肺部毒性相關。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 排名第一的預測（甲狀腺機能亢進）只有模型分數，沒有試驗、文獻或已知機轉支持，屬 L5。
- 該預測缺乏任何合理的生物學連結，不建議投入資源。

**若要推進需要：**
- 若要探索新適應症，建議改以證據較多的**類風濕性關節炎**（需先做前臨床驗證與安全性評估）或**骨髓性白血病**（可追蹤進行中的 Phase 1/2 試驗結果）為優先。
- 補充 palbociclib 的作用機轉資料。
- 針對甲狀腺機能亢進，需先有機轉或前臨床研究，才值得進一步評估。
- 若考慮非腫瘤適應症，需評估骨髓抑制、血栓與肺部毒性的風險效益。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證數寫 18 張 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 「總計 18 張許可證（另包含膠囊劑及注射劑劑型）」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ibrance (palbociclib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=89a142d5-7e61-48bf-9e77-e2cd124c4792) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 6 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

