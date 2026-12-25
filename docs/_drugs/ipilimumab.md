---
layout: default
title: Ipilimumab
parent: 僅模型預測 (L5)
nav_order: 153
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-20
description: "Ipilimumab：預測新適應症為脈絡膜缺失症 (Choroideremia)（證據等級 L5）。原適應症：無法切除或轉移性黑色素瘤（併用 nivolumab）、晚期腎細胞癌、MSI-H/dMMR 轉移性大腸直腸癌、肝細胞癌、非小細胞肺癌…"
monitor_inn: "Ipilimumab"
predicted_indications: ["choroideremia"]
---

# Ipilimumab
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Ipilimumab：從無法切除或轉移性黑色素瘤到脈絡膜缺失症 (Choroideremia)
{: .text-alpha }

## 一句話總結

Ipilimumab 是抗 CTLA-4 的免疫檢查點抑制劑，原本用於無法切除或轉移性黑色素瘤等多種癌症。
TxGNN 模型預測它可能對**脈絡膜缺失症 (Choroideremia)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 無法切除或轉移性黑色素瘤（併用 nivolumab）、晚期腎細胞癌、MSI-H/dMMR 轉移性大腸直腸癌、肝細胞癌、非小細胞肺癌、惡性肋膜間皮瘤、食道鱗狀細胞癌 |
| 預測新適應症 | 脈絡膜缺失症 (Choroideremia) |
| TxGNN 預測分數 | 0.9906 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效單方 1／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ipilimumab 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「CTLA-4 是 T 細胞活性的負向調節因子。Ipilimumab 是一種單株抗體，可與 CTLA-4 結合，並阻斷 CTLA-4 與其配體 CD80/CD86 之間的交互作用。研究顯示，阻斷 CTLA-4 可增強 T 細胞的活化及增生，包括腫瘤浸潤性效應 T 細胞的活化及增生。」英文原文："CTLA-4 is a negative regulator of T-cell activity. Ipilimumab is a monoclonal antibody that binds to CTLA-4 and blocks the interaction of CTLA-4 with its ligands, CD80/CD86. Blockade of CTLA-4 has been shown to augment T-cell activation and proliferation, including the activation and proliferation of tumor infiltrating T-effector cells."（[DailyMed: Yervoy (ipilimumab) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2265ef30-253e-11df-8a39-0800200c9a66)，版本日期 2026-08-20；查閱日期 2026-11-19）。根據已知資訊，Ipilimumab 透過阻斷 CTLA-4 來解除 T 細胞的活化抑制，增強抗腫瘤 T 細胞反應，這也是它在黑色素瘤等癌症中有效的原因。

脈絡膜缺失症是一種 X 染色體連鎖的單基因視網膜退化疾病，起因是 CHM/REP1 基因功能喪失。它與腫瘤免疫沒有已知的關聯，也沒有已建立的免疫檢查點機轉。

因此，這個預測的合理性目前僅來自 TxGNN 模型的分數。原適應症與新適應症在機轉和疾病性質上差異很大，無法從現有資料推導出可信的藥理關聯。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-ipilimumab-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Ipilimumab 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02477826](https://clinicaltrials.gov/study/NCT02477826) | An Investigational Immuno-therapy Trial of Nivolumab, or Nivolumab Plus Ipilimumab, or Nivolumab Plus Platinum-doublet Chemotherapy, Compared to Plati… | Phase 3 | Completed | 2747 | Local Institution - 0139 · Local Institution - 0138 · Local Institution - 0140 等 2 家 | 2015-08-05 – 2024-10-25 |
| [NCT02872116](https://clinicaltrials.gov/study/NCT02872116) | Efficacy Study of Nivolumab Plus Ipilimumab or Nivolumab Plus Chemotherapy Against Chemotherapy in Stomach Cancer or Stomach/Esophagus Junction Cancer | Phase 3 | Completed | 2031 | Local Institution - 0148 · Local Institution - 0133 · Local Institution - 0134 | 2016-10-12 – 2024-06-06 |
| [NCT01450761](https://clinicaltrials.gov/study/NCT01450761) | Trial in Extensive-Disease Small Cell Lung Cancer (ED-SCLC) Subjects Comparing Ipilimumab Plus Etoposide and Platinum Therapy to Etoposide and Platinu… | Phase 3 | Completed | 1351 | Local Institution | 2011-12-13 – 2017-05-17 |
| [NCT03036098](https://clinicaltrials.gov/study/NCT03036098) | Study of Nivolumab in Combination With Ipilimumab or Standard of Care Chemotherapy Compared to the Standard of Care Chemotherapy Alone in Treatment of… | Phase 3 | Completed | 1314 | Local Institution - 0156 · Local Institution - 0159 · Local Institution - 0158 等 2 家 | 2017-03-24 – 2026-10-20 |
| [NCT01285609](https://clinicaltrials.gov/study/NCT01285609) | Phase 3 Trial in Squamous Non Small Cell Lung Cancer Subjects Comparing Ipilimumab Versus Placebo in Addition to Paclitaxel and Carboplatin | Phase 3 | Completed | 1289 | Local Institution | 2011-01-16 – 2017-08-22 |
| [NCT02231749](https://clinicaltrials.gov/study/NCT02231749) | Nivolumab Combined With Ipilimumab Versus Sunitinib in Previously Untreated Advanced or Metastatic Renal Cell Carcinoma (CheckMate 214) | Phase 3 | Completed | 1096 | Local Institution - 0179 · Local Institution - 0180 · Local Institution - 0181 | 2014-10-16 – 2025-03-21 |
| [NCT03143153](https://clinicaltrials.gov/study/NCT03143153) | A Study to Evaluate Efficacy in Subjects With Esophageal Cancer Treated With Nivolumab and Ipilimumab or Nivolumab Combined With Fluorouracil Plus Cis… | Phase 3 | Completed | 970 | Local Institution - 0158 · Local Institution - 0161 · Local Institution - 0167 等 9 家 | 2017-06-29 – 2025-01-13 |
| [NCT02741570](https://clinicaltrials.gov/study/NCT02741570) | Study of Nivolumab in Combination With Ipilimumab Compared to the Standard of Care (Extreme Regimen) as First Line Treatment in Patients With Recurren… | Phase 3 | Completed | 947 | Local Institution - 0097 · Local Institution - 0098 | 2016-10-05 – 2022-09-22 |
| [NCT04026412](https://clinicaltrials.gov/study/NCT04026412) | A Study of Nivolumab and Ipilimumab in Untreated Participants With Stage 3 Non-small Cell Lung Cancer (NSCLC) That is Unable or Not Planned to be Remo… | Phase 3 | Completed | 925 | Local Institution - 0208 · Local Institution - 0214 · Local Institution - 0209 等 3 家 | 2019-10-08 – 2024-11-26 |
| [NCT02538666](https://clinicaltrials.gov/study/NCT02538666) | An Investigational Immuno-therapy Study of Nivolumab, or Nivolumab in Combination With Ipilimumab, or Placebo in Patients With Extensive-Stage Disease… | Phase 3 | Completed | 907 | Local Institution - 0049 · Local Institution - 0048 | 2015-10-13 – 2021-11-11 |
| [NCT02388906](https://clinicaltrials.gov/study/NCT02388906) | Efficacy Study of Nivolumab Compared to Ipilimumab in Prevention of Recurrence of Melanoma After Complete Resection of Stage IIIb/c or Stage IV Melano… | Phase 3 | Completed | 906 | Local Institution - 0131 · Local Institution - 0132 · Local Institution - 0130 | 2015-03-16 – 2024-10-16 |
| [NCT06097728](https://clinicaltrials.gov/study/NCT06097728) | MEDI5752 in Combination With Carboplatin Plus Pemetrexed in Unresectable Pleural Mesothelioma | Phase 3 | Active Not Recruiting | 863 | Research Site | 2023-11-09 – 2028-11-16 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 27 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-ipilimumab-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Ipilimumab 的不重複許可證共 **1 張**：有效單方 1 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（1 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部菌疫輸字第000958號 | 益伏注射劑 5毫克/毫升 | 注射液劑 | 台灣必治妥施貴寶股份有限公司 | 2029/08/18 | 1.無法切除或轉移性黑色素瘤：併用 nivolumab 適用於治療無法切除或轉移性黑色素瘤之12歲以上病人。 2.晚期腎細胞癌：併用 nivolumab 適用於中度/重度風險 (i… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 免疫治療（抗 CTLA-4 單株抗體），非傳統細胞毒性藥物 |
| 其他項目（骨髓抑制風險、致吐性、監測項目、處置防護） | 請參考原廠仿單的警語與注意事項 |

<!-- review:begin tw-lf-20261225-ipilimumab-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Ipilimumab 的資料共有 1 張許可證，其中現行有效 1 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射液劑 | 1 |
| 許可證持有藥商 | 台灣必治妥施貴寶股份有限公司 | 1 |
| 單複方 | 單方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 1 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-ipilimumab-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 132 筆交互作用，以下列出主要類別：
  - **Major 等級**：抗凝血藥物，包括 Apixaban、Betrixaban、Edoxaban、Dalteparin、Danaparoid、Bivalirudin、Desirudin、Argatroban。
  - **Moderate 等級**：
    - 皮質類固醇：Hydrocortisone、Prednisone、Prednisolone、Dexamethasone、Betamethasone、Triamcinolone、Budesonide。
    - 其他：Metronidazole、Tinidazole、Naltrexone、Rosuvastatin、Simvastatin。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這個預測僅有模型分數支持，沒有臨床試驗、文獻或機轉證據。
- 脈絡膜缺失症是單基因視網膜退化疾病，與免疫檢查點阻斷缺乏合理的生物學連結。
- Ipilimumab 有嚴重的免疫相關不良反應風險，在沒有任何療效訊號的非腫瘤疾病中不宜推進。

**若要推進需要：**
- 釐清 CTLA-4 抑制與 CHM/REP1 缺失造成的視網膜退化之間有無可驗證的機轉假說。
- 進行前臨床研究（如視網膜細胞或動物模型），以取得初步療效與安全性訊號。
- 補齊 DrugBank 作用機轉資料。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Yervoy (ipilimumab) prescribing information, E.R. Squibb & Sons, L.L.C.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2265ef30-253e-11df-8a39-0800200c9a66) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 1 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

