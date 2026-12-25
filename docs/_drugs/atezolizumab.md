---
layout: default
title: Atezolizumab
parent: 僅模型預測 (L5)
nav_order: 34
evidence_level: L5
indication_count: 6
monitor_inn: "Atezolizumab"
predicted_indications: ["uterine ligament adenocarcinoma", "endocervical carcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament serous adenocarcinoma", "signet ring cell variant cervical mucinous adenocarcinoma", "intestinal variant cervical mucinous adenocarcinoma"]
last_modified_at: 2026-11-20
description: "Atezolizumab：預測新適應症為子宮韌帶腺癌 (uterine ligament adenocarcinoma)（證據等級 L5）。原適應症：1. 非小細胞肺癌： (1) 單獨使用…"
---

# Atezolizumab
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Atezolizumab：PD-L1 免疫檢查點抑制劑 → 子宮韌帶腺癌 (uterine ligament adenocarcinoma)
{: .text-alpha }

## 一句話總結

Atezolizumab 是一種抗 PD-L1 的單株抗體，屬免疫檢查點抑制劑。
TxGNN 模型預測它可能對**子宮韌帶腺癌 (uterine ligament adenocarcinoma)** 有效，
但目前針對此疾病**沒有任何臨床試驗或文獻**支持，預測僅來自模型本身。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 1. 非小細胞肺癌： (1) 單獨使用，適用於第II至IIIA期(UICC/AJCC分期系統第7版)且腫瘤具PD-L1表現(tumor cell (TC) ≥ 1%)之非小細胞肺癌病人接受手術切除及含鉑藥物化學治療後的輔助性治療。 (2) 單獨使用，適用於治療接受含鉑化學治療後，疾病惡化之局部晚期或轉移性非小細胞肺癌病人。病人若具有EGFR或ALK腫瘤基因異常，則須先經EGFR或ALK抑制劑治療，若治療後疾病惡化方可使用本品。 (3) 與bevacizumab、paclitaxel和carboplatin併用，做為轉移性之非鱗狀非小細胞肺癌的第一線治療藥物。病人若具有 EGFR 突變或 ALK |
| 預測新適應症 | 子宮韌帶腺癌 (uterine ligament adenocarcinoma) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效單方 2／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Atezolizumab 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「PD-L1可表達於腫瘤細胞及／或腫瘤浸潤免疫細胞上，並可促成腫瘤微環境中抗腫瘤免疫反應的抑制。PD-L1與T細胞及抗原呈現細胞上的PD-1及B7.1受體結合，會抑制細胞毒性T細胞活性、T細胞增殖及細胞激素產生。[…] Atezolizumab是一種單株抗體，可與PD-L1結合，並阻斷其與PD-1及B7.1受體兩者的交互作用。」英文原文："PD L1 may be expressed on tumor cells and/or tumor infiltrating immune cells and can contribute to the inhibition of the anti-tumor immune response in the tumor microenvironment. Binding of PD L1 to the PD 1 and B7.1 receptors found on T cells and antigen presenting cells suppresses cytotoxic T-cell activity, T-cell proliferation and cytokine production. […] Atezolizumab is a monoclonal antibody that binds to PD L1 and blocks its interactions with both PD 1 and B7.1 receptors."（[DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee)，版本日期 2026-10-13；查閱日期 2026-11-19）。根據已知資訊，Atezolizumab 是阻斷 PD-L1 的單株抗體，可解除腫瘤對 T 細胞的抑制，恢復抗腫瘤免疫反應。

對於表現 PD-L1 的腺癌，這種機轉在理論上可能適用。但目前沒有任何研究直接探討子宮韌帶腺癌，這項連結僅建立在 TxGNN 的預測上，需謹慎看待。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

<!-- review:begin tw-lt-20261225-atezolizumab-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Atezolizumab 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03498716](https://clinicaltrials.gov/study/NCT03498716) | A Study Comparing Atezolizumab (Anti PD-L1 Antibody) In Combination With Adjuvant Anthracycline/Taxane-Based Chemotherapy Versus Chemotherapy Alone In… | Phase 3 | Terminated | 2199 | Chunghua Christian hospital · Kaohsiung Medical University Hospital; Chung-Ho Memorial Hospital · E-Da Cancer Hospital; Hematology- Oncology Department 等 7 家 | 2018-08-02 – 2023-08-14 |
| [NCT02486718](https://clinicaltrials.gov/study/NCT02486718) | Study to Assess Safety and Efficacy of Atezolizumab (MPDL3280A) Compared to Best Supportive Care Following Chemotherapy in Patients With Lung Cancer [… | Phase 3 | Completed | 1280 | Changhua Christian Hospital · Kaohsiung Medical University Hospital · Chang Gung Memorial Hospital Chiayi 等 6 家 | 2015-10-31 – 2026-08-26 |
| [NCT02008227](https://clinicaltrials.gov/study/NCT02008227) | A Study of Atezolizumab Compared With Docetaxel in Participants With Locally Advanced or Metastatic Non-Small Cell Lung Cancer Who Have Failed Platinu… | Phase 3 | Completed | 1225 | China Medical University Hospital · National Taiwan Uni Hospital; Internal Medicine · Taipei Veterans General Hospital; Chest Dept , Section of Thoracic Oncology 等 1 家 | 2014-03-11 – 2019-01-09 |
| [NCT06921785](https://clinicaltrials.gov/study/NCT06921785) | Phase III Study of Rilvegostomig in Combination With Bevacizumab With or Without Tremelimumab as First-line Treatment of Hepatocellular Carcinoma | Phase 3 | Recruiting | 1220 | Research Site | 2025-05-06 – 2030-09-30 |
| [NCT02807636](https://clinicaltrials.gov/study/NCT02807636) | Study of Atezolizumab as Monotherapy and in Combination With Platinum-Based Chemotherapy in Participants With Untreated Locally Advanced or Metastatic… | Phase 3 | Completed | 1213 | Chang Gung Medical Foundation - Kaohsiung · China Medical University Hospital · Taichung Veterans General Hospital 等 3 家 | 2016-06-30 – 2024-02-12 |
| [NCT02366143](https://clinicaltrials.gov/study/NCT02366143) | A Study of Atezolizumab in Combination With Carboplatin Plus (+) Paclitaxel With or Without Bevacizumab Compared With Carboplatin+Paclitaxel+Bevacizum… | Phase 3 | Completed | 1202 | Changhua Christian Hospital; Hematology-Oncology · Kaohsiung Medical University Hospital; Department of Urology · Chi Mei Medical Center Liou Ying Campus 等 7 家 | 2015-03-31 – 2020-12-07 |
| [NCT04873362](https://clinicaltrials.gov/study/NCT04873362) | A Study Evaluating the Efficacy and Safety of Adjuvant Atezolizumab or Placebo and Trastuzumab Emtansine for Participants With HER2-Positive Breast Ca… | Phase 3 | Active Not Recruiting | 1188 | China Medical University Hospital · National Cheng Kung Uni Hospital · Taipei Veterans General Hospital 等 2 家 | 2021-05-04 – 2034-10-02 |
| [NCT02367794](https://clinicaltrials.gov/study/NCT02367794) | A Study of Atezolizumab in Combination With Carboplatin + Paclitaxel or Carboplatin + Nab-Paclitaxel Compared With Carboplatin + Nab-Paclitaxel in Par… | Phase 3 | Completed | 1021 | Changhua Christian Hospital; Hematology-Oncology · Kaohsiung Medical University Hospital; Department of Urology · Chi Mei Medical Center Liou Ying Campus 等 4 家 | 2015-06-11 – 2021-02-17 |
| [NCT02928406](https://clinicaltrials.gov/study/NCT02928406) | A Study of Atezolizumab in Locally Advanced or Metastatic Urothelial or Non-Urothelial Carcinoma of the Urinary Tract | Phase 3 | Completed | 1004 | National Cheng Kung Uni Hospital; Dept of Hematology and Oncology · Chang Gung Medical Foundation-Linkou, Urinary Oncology | 2016-11-30 – 2022-12-12 |
| [NCT03178552](https://clinicaltrials.gov/study/NCT03178552) | A Study to Evaluate the Efficacy and Safety of Multiple Targeted Therapies as Treatments for Participants With Non-Small Cell Lung Cancer (NSCLC) | Phase 2/3 | Active Not Recruiting | 1000 | Kaohsiung Chang Gung Memorial Hospital · National Taiwan Uni Hospital · Taipei Veterans General Hospital 等 1 家 | 2017-09-22 – 2027-06-30 |
| [NCT02302807](https://clinicaltrials.gov/study/NCT02302807) | A Study of Atezolizumab Compared With Chemotherapy in Participants With Locally Advanced or Metastatic Urothelial Bladder Cancer [IMvigor211] | Phase 3 | Completed | 931 | China Medical University Hospital; Urology · Taichung Veterans General Hospital; Division of Urology · National Taiwan Uni Hospital; Dept of Oncology 等 1 家 | 2015-01-13 – 2018-11-08 |
| [NCT02420821](https://clinicaltrials.gov/study/NCT02420821) | A Study of Atezolizumab in Combination With Bevacizumab Versus Sunitinib in Participants With Untreated Advanced Renal Cell Carcinoma (RCC) | Phase 3 | Completed | 915 | Taichung Veterans General Hospital; Division of Urology · National Taiwan Uni Hospital; Dept of Oncology · Chang Gung Medical Foundation-Linkou, Urinary Oncology | 2015-05-20 – 2021-12-13 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 80 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-atezolizumab-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Atezolizumab 的不重複許可證共 **2 張**：有效單方 2 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部菌疫輸字第001050號 | 癌自禦 注射劑 | 注射液劑 | 羅氏大藥廠股份有限公司 | 2027/07/17 | 1. 非小細胞肺癌： (1) 單獨使用，適用於第II至IIIA期(UICC/AJCC分期系統第7版)且腫瘤具PD-L1表現(tumor cell (TC) ≥ 1%)之非小細胞肺癌… |
| 衛部菌疫輸字第001258號 | 癌自禦皮下注射劑 | 皮下注射劑 | 羅氏大藥廠股份有限公司 | 2029/05/29 | 1. 非小細胞肺癌： (1) 單獨使用，適用於第II至IIIA期(UICC/AJCC分期系統第7版)且腫瘤具PD-L1表現(tumor cell (TC) ≥ 1%)之非小細胞肺癌… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 免疫治療（免疫檢查點抑制劑，非傳統細胞毒性藥物） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

<!-- review:begin tw-lf-20261225-atezolizumab-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Atezolizumab 的資料共有 2 張許可證，其中現行有效 2 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射液劑 | 1 |
| 劑型 | 皮下注射劑 | 1 |
| 許可證持有藥商 | 羅氏大藥廠股份有限公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-atezolizumab-1 -->

## 安全性考量

- **藥物交互作用**：已查得 75 筆交互作用紀錄，以下為部分主要項目：
  - 重度（Major）：Adalimumab、Baricitinib、卡介苗（Bacillus Calmette-Guérin）活菌製劑
  - 中度（Moderate）：多種皮質類固醇（如 Hydrocortisone、Dexamethasone、Prednisone、Methylprednisolone）、Azathioprine、Alemtuzumab、Anakinra、Roflumilast，以及部分疫苗

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
針對子宮韌帶腺癌，目前沒有臨床試驗或文獻證據，預測僅來自 TxGNN 模型，屬於 L5 等級，不足以支持進一步投入。

**若要推進需要：**
- 搜尋並確認此疾病（或相近的子宮頸、子宮腺癌）是否有直接研究
- 評估腫瘤 PD-L1 表現情形，建立機轉上的依據
- 補充詳細的作用機轉資料（MOA）
- 取得完整的警語與禁忌症資料，供安全性評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-04 | 頁首證據等級 | 報告重生後已無此錯誤（2026-10-16：報告重生後頁首依新報告為 L4，此筆記的是舊版報告的重算；原為頁首等級依總覽表重算（原 L5→L2）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tecentriq (atezolizumab) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fa682c9-a312-4932-9831-f286908660ee) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

