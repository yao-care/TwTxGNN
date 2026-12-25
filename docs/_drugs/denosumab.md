---
layout: default
title: Denosumab
parent: 僅模型預測 (L5)
nav_order: 81
evidence_level: L5
indication_count: 2
monitor_inn: "Denosumab"
predicted_indications: ["severe nonproliferative diabetic retinopathy", "diabetic retinopathy"]
last_modified_at: 2026-11-20
description: "Denosumab：預測新適應症為嚴重非增殖性糖尿病視網膜病變 (Severe Nonproliferative Diabetic Retinopathy)（證據等級 L5）。原適應症：多發性骨髓瘤及實質腫瘤骨轉移：適用於實體腫瘤已有骨轉移及多發性骨髓瘤之成人病人，預防發生骨骼相關事件"
---

# Denosumab
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Denosumab：從骨髓瘤及實質腫瘤骨轉移到嚴重非增殖性糖尿病視網膜病變
{: .text-alpha }

## 一句話總結

Denosumab 是 RANKL 抑制性單株抗體，原本用於預防多發性骨髓瘤及實質腫瘤骨轉移患者的骨骼相關事件，另有骨質疏鬆症等適應症。
TxGNN 模型預測它可能對**嚴重非增殖性糖尿病視網膜病變 (Severe Nonproliferative Diabetic Retinopathy)** 有效。
目前**沒有相關臨床試驗與文獻**支持，證據僅來自模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 多發性骨髓瘤及實質腫瘤骨轉移：適用於實體腫瘤已有骨轉移及多發性骨髓瘤之成人病人，預防發生骨骼相關事件 |
| 預測新適應症 | 嚴重非增殖性糖尿病視網膜病變 (Severe Nonproliferative Diabetic Retinopathy) |
| TxGNN 預測分數 | 0.9963 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 13 張／共 13 張） |
| 許可證數 | 13 張（有效單方 13／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Denosumab 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Denosumab 產品與 RANKL 結合；RANKL 是一種跨膜或可溶性蛋白質，對蝕骨細胞（負責骨吸收的細胞）的形成、功能及存活至關重要。Denosumab 產品可阻止 RANKL 活化其位於蝕骨細胞及其前驅細胞表面的受體 RANK。」英文原文："Denosumab products bind to RANKL, a transmembrane or soluble protein essential for the formation, function, and survival of osteoclasts, the cells responsible for bone resorption. Denosumab products prevent RANKL from activating its receptor, RANK, on the surface of osteoclasts and their precursors."（[DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd)，版本日期 2026-11-04；查閱日期 2026-11-19）。就已知資訊，Denosumab 是一種 RANKL 中和性單株抗體，可抑制破骨細胞的活性，因此用於骨轉移、骨巨細胞瘤、惡性高血鈣症與骨質疏鬆症等骨骼相關疾病。

原適應症（骨骼疾病）與糖尿病視網膜病變（視網膜微血管病變）在病理上差異很大。視網膜病變主要與 VEGF 驅動的血管新生和發炎有關，目前沒有已確立的機轉連結。因此，這項預測僅建立在 TxGNN 模型的計算結果上。

另一個值得注意的相鄰預測是**糖尿病視網膜病變 (Diabetic Retinopathy)**（TxGNN 分數 0.9923）。有假說認為 RANKL/RANK/OPG 訊號與血管鈣化及糖尿病併發症有關，但與視網膜病變的直接關聯尚未證實，只屬間接推論。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對「嚴重非增殖性糖尿病視網膜病變」，目前無相關文獻。

針對較廣義的「糖尿病視網膜病變」，有以下 2 篇間接相關的文獻，皆為世代研究，並未直接評估視網膜病變的治療效果：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38899553](https://pubmed.ncbi.nlm.nih.gov/38899553/) | 2024 | Cohort | Diabetes, Obesity & Metabolism | 評估 denosumab 對第 2 型糖尿病發生率及長期結果（含微血管併發症如視網膜病變）的影響，並與既有研究進行統合分析；與雙磷酸鹽類相比，denosumab 與較低的糖尿病發生率、足部潰瘍風險及全因死亡率相關 |
| [36960265](https://pubmed.ncbi.nlm.nih.gov/36960265/) | 2023 | Cohort | Cureus | 以 FRAX 工具評估第 2 型糖尿病成人的骨折風險，及接受抗骨質疏鬆治療的高風險比例；與視網膜病變無直接關聯 |

---

<!-- review:begin tw-lt-20261225-denosumab-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Denosumab 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03868033](https://clinicaltrials.gov/study/NCT03868033) | Denosumab Sequential Therapy | Phase 4 | Completed | 101 | Department of Orthopedics, National Taiwan University Hospital | 2019-04-12 – 2023-12-31 |
| [NCT07283887](https://clinicaltrials.gov/study/NCT07283887) | Romosozumab and Denosumab, Alone or Combined, in Postmenopausal Osteoporosis | Phase 4 | Recruiting | 90 | National Taiwan University Hospital Yunlin Branch | 2025-12-03 – 2026-07-31 |
| [NCT06938152](https://clinicaltrials.gov/study/NCT06938152) | Effects of Cycle Therapy vs Sequential Therapy With Romosozumab and Denosumab in Postmenopausal Osteoporosis Patients | Phase 4 | Recruiting | 70 | National Taiwan University Hospital | 2025-04-08 – 2029-12-31 |
| [NCT05091086](https://clinicaltrials.gov/study/NCT05091086) | The Optimal Long Term Treatment Strategy of Anti-resorptive Medications | Phase 4 | Active Not Recruiting | 60 | National Taiwan University Hospital, Yunlin branch | 2021-11-20 – 2030-12-31 |
| [NCT07281586](https://clinicaltrials.gov/study/NCT07281586) | Step-down Therapy After Long-term Osteoporosis Treatment | Phase 4 | Recruiting | 44 | National Taiwan University Hospital Yunlin Branch | 2026-01-01 – 2028-12-31 |
| [NCT04586660](https://clinicaltrials.gov/study/NCT04586660) | Study of XGEVA® (Denosumab) in Chinese Adults and Skeletally Mature Adolescents With Giant Cell Tumor of the Bone | Phase 4 | Active Not Recruiting | 36 | National Taiwan University Hospital · Taipei Veterans General Hospital | 2023-08-17 – 2028-03-07 |
| [NCT01077154](https://clinicaltrials.gov/study/NCT01077154) | Study of Denosumab as Adjuvant Treatment for Women With High Risk Early Breast Cancer Receiving Neoadjuvant or Adjuvant Therapy (D-CARE) | Phase 3 | Terminated | 4509 | Research Site | 2010-06-02 – 2018-03-26 |
| [NCT01345019](https://clinicaltrials.gov/study/NCT01345019) | Denosumab Compared to Zoledronic Acid in the Treatment of Bone Disease in Patients With Multiple Myeloma | Phase 3 | Completed | 1718 | Research Site | 2012-05-17 – 2019-03-29 |
| [NCT01920568](https://clinicaltrials.gov/study/NCT01920568) | A Study to Compare Denosumab With Zoledronic Acid in Subjects With Bone Metastases From Solid Tumors | Phase 3 | Completed | 487 | GSK Investigational Site | 2013-08 – 2016-04 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 9 筆，表上列出 9 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-denosumab-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Denosumab 的不重複許可證共 **13 張**：有效單方 13 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（13 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署菌疫輸字第000918號 | 保骼麗注射液 | 注射劑 | 台灣安進藥品有限公司 | 2031/08/18 | 治療有骨折高風險性之停經後婦女骨質疏鬆症。說明：有骨折高風險性之停經後婦女骨質疏鬆症，包含下列任一狀況：有骨質疏鬆症骨折病史、具有多項骨折危險因子、先前接受其他骨質疏鬆症療法失敗或… |
| 衛署菌疫輸字第000924號 | 癌骨瓦 注射液 | 注射液 | 台灣安進藥品有限公司 | 2027/06/14 | 1.1 多發性骨髓瘤及實質腫瘤骨轉移 XGEVA適用於實體腫瘤已有骨轉移及多發性骨髓瘤之成人病患，預防發生骨骼相關事件。 1.2骨巨細胞瘤XGEVA適用於治療其骨巨細胞瘤無法以手術… |
| 衛部菌疫輸字第001288號 | 癌骨瓦預充填針筒注射劑120毫克 | 注射液劑 | 台灣安進藥品有限公司 | 2030/06/04 | 1.多發性骨髓瘤及實質腫瘤骨轉移 適用於實體腫瘤已有骨轉移及多發性骨髓瘤之成人病人，預防發生骨骼相關事件。 2.骨巨細胞瘤 適用於治療其骨巨細胞瘤無法以手術切除或手術切除可能導致重… |
| 衛部菌疫輸字第001296號 | 諾骨盛注射液70毫克 / 毫升 | 注射液劑 | 美商亞培股份有限公司台灣分公司 | 2030/09/10 | 1. 多發性骨髓瘤及實質腫瘤骨轉移:適用於實體腫瘤已有骨轉移及多發性骨髓瘤之成人病人，預防發生骨骼相關事件。 2. 骨巨細胞瘤:適用於治療其骨巨細胞瘤無法以手術切除或手術切除可能導… |
| 衛部菌疫輸字第001297號 | 骨律欣預充填針筒注射液 60 毫克/毫升 | 注射液劑 | 美商亞培股份有限公司台灣分公司 | 2030/09/10 | 1. 治療有骨折高風險性之停經後婦女骨質疏鬆症。 說明：有骨折高風險性之停經後婦女骨質疏鬆症，包含下列任一狀況：有骨質疏鬆症骨折病史、具有多項骨折危險因子、先前接受其他骨質疏鬆症療… |
| 衛部菌疫輸字第001300號 | 骨馳注射液 | 注射液劑 | 美時化學製藥股份有限公司 | 2030/11/21 | ●治療有骨折高風險性之停經後婦女骨質疏鬆症。 說明：有骨折高風險性之停經後婦女骨質疏鬆症，包含下列任一狀況：有骨質疏鬆症骨折病史、具有多項骨折危險因子、先前接受其他骨質疏鬆症療法失… |
| 衛部菌疫輸字第001301號 | 歐舒骨注射液 | 注射液劑 | 美時化學製藥股份有限公司 | 2030/11/21 | 1. 多發性骨髓瘤及實質腫瘤骨轉移：適用於實體腫瘤已有骨轉移及多發性骨髓瘤之成人病人，預防發生骨骼相關事件。 2. 骨巨細胞瘤：適用於治療其骨巨細胞瘤無法以手術切除或手術切除可能導… |
| 衛部菌疫輸字第001313號 | 渥骨注射液 | 注射液劑 | 台灣山德士藥業股份有限公司 | 2031/03/10 | 1. 多發性骨髓瘤及實質腫瘤骨轉移：適用於實體腫瘤已有骨轉移及多發性骨髓瘤之成人病人，預防發生骨骼相關事件。 2. 骨巨細胞瘤：適用於治療其骨巨細胞瘤無法以手術切除或手術切除可能導… |
| 衛部菌疫輸字第001314號 | 賈伯帝注射液 | 注射液劑 | 台灣山德士藥業股份有限公司 | 2031/03/02 | 1. 治療有骨折高風險性之停經後婦女骨質疏鬆症。 說明：有骨折高風險性之停經後婦女骨質疏鬆症，包含下列任一狀況:有骨質疏鬆症骨折病史、具有多項骨折危險因子、先前接受其他骨質疏鬆症療… |
| 衛部菌疫輸字第001323號 | 斯拓倍克注射液 | 注射液劑 | 台灣賽特瑞恩有限公司 | 2031/07/06 | 1. 治療有骨折高風險性之停經後婦女骨質疏鬆症。說明：有骨折高風險性之停經後婦女骨質疏鬆症，包含下列任一狀況：有骨質疏鬆症骨折病史、具有多項骨折危險因子、先前接受其他骨質疏鬆症療法… |
| 衛部菌疫輸字第001324號 | 歐勝維注射液 | 注射液劑 | 台灣賽特瑞恩有限公司 | 2031/07/07 | 1. 多發性骨髓瘤及實質腫瘤骨轉移：適用於實體腫瘤已有骨轉移及多發性骨髓瘤之成人病人，預防發生骨骼相關事件。 2. 骨巨細胞瘤：適用於治療其骨巨細胞瘤無法以手術切除或手術切除可能導… |
| 衛部菌疫輸字第001330號 | 逸骨欣 注射劑 | 注射液劑 | 台灣生資科技股份有限公司 | 2031/07/27 | 1. 治療有骨折高風險性之停經後婦女骨質疏鬆症。 說明：有骨折高風險性之停經後婦女骨質疏鬆症，包含下列任一狀況：有骨質疏鬆症骨折病史、具有多項骨折危險因子、先前接受其他骨質疏鬆症療… |
| 衛部菌疫輸字第001331號 | 威骨適 注射劑 | 注射液劑 | 台灣生資科技股份有限公司 | 2031/07/27 | 1. 多發性骨髓瘤及實質腫瘤骨轉移：適用於實體腫瘤已有骨轉移及多發性骨髓瘤之成人病人，預防發生骨骼相關事件。 2. 骨巨細胞瘤：適用於治療其骨巨細胞瘤無法以手術切除或手術切除可能導… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-denosumab-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Denosumab 的資料共有 13 張許可證，其中現行有效 13 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射液劑 | 11 |
| 劑型 | 注射劑 | 1 |
| 劑型 | 注射液 | 1 |
| 許可證持有藥商 | 台灣安進藥品有限公司 | 3 |
| 許可證持有藥商 | 美商亞培股份有限公司台灣分公司 | 2 |
| 許可證持有藥商 | 美時化學製藥股份有限公司 | 2 |
| 許可證持有藥商 | 台灣山德士藥業股份有限公司 | 2 |
| 許可證持有藥商 | 台灣賽特瑞恩有限公司 | 2 |
| 許可證持有藥商 | 其餘 1 種 | 2 |
| 單複方 | 單方 | 13 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 13 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-denosumab-1 -->

## 安全性考量

- **藥物交互作用**：已查得 193 筆交互作用紀錄，列出的多為中等程度（Moderate），主要包括：
  - 皮質類固醇類：Hydrocortisone、Triamcinolone、Dexamethasone、Betamethasone、Budesonide、Prednisolone、Prednisone、Methylprednisolone
  - 免疫抑制或其他藥物：Tacrolimus、Mercaptopurine、Dupilumab、Levamisole、Trimetrexate
  - 放射性藥物：Ibritumomab tiuxetan、Tositumomab、Iobenguane (I-131)

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 嚴重非增殖性糖尿病視網膜病變的預測僅來自模型，沒有任何臨床試驗或直接文獻，證據等級為 L5。
- 機轉上，RANKL 抑制與視網膜微血管病變之間缺乏已確立的連結。

**若要推進需要：**
- 補充詳細的作用機轉資料，並釐清 RANKL/RANK/OPG 訊號與視網膜病變的關聯。
- 進行前臨床研究（如糖尿病視網膜病變動物模型），驗證是否有保護效果。
- 針對現有世代資料，進行以視網膜病變為終點的回溯性分析。
- 評估給藥途徑（目前為皮下注射）與眼部疾病的可行性，以及糖尿病族群的安全性。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 保骼麗許可證效期 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Conexxence (denosumab) prescribing information, Fresenius Kabi USA, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=39a0a789-778f-4695-b3a9-61643e6396cd) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 13 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 9 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

