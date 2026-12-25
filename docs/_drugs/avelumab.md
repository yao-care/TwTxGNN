---
layout: default
title: Avelumab
parent: 僅模型預測 (L5)
nav_order: 36
evidence_level: L5
indication_count: 9
monitor_inn: "Avelumab"
predicted_indications: ["human herpesvirus 8-related tumor", "middle ear neuroendocrine tumor", "malignant cutaneous granular cell skin tumor", "ectomesenchymoma", "adenosine deaminase deficiency", "reticular dysgenesis", "Immunoerythromyeloid hypoplasia", "non-severe combined immunodeficiency", "kidney pelvis sarcomatoid transitional cell carcinoma"]
last_modified_at: 2026-11-20
description: "Avelumab：預測新適應症為人類疱疹病毒 8 型相關腫瘤 (human herpesvirus 8-related tumor)（證據等級 L5）。原適應症：轉移性默克細胞癌 (Merkel Cell Carcinoma)"
---

# Avelumab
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

## Avelumab：人類疱疹病毒 8 型相關腫瘤
{: .text-alpha }

## 一句話總結

Avelumab 是一種 PD-L1 阻斷抗體，原本用於轉移性默克細胞癌、晚期腎細胞癌（併用 axitinib）及泌尿道上皮癌的維持療法。
TxGNN 模型預測它可能對**人類疱疹病毒 8 型相關腫瘤 (human herpesvirus 8-related tumor)** 有效，
但目前**沒有臨床試驗和文獻**支持，證據僅來自模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 轉移性默克細胞癌 (Merkel Cell Carcinoma)；併用 axitinib 用於晚期腎細胞癌 (RCC) 第一線治療；第一線含鉑化療後疾病未惡化之局部晚期或轉移性泌尿道上皮癌 (UC) 維持療法 |
| 預測新適應症 | 人類疱疹病毒 8 型相關腫瘤 (human herpesvirus 8-related tumor) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效單方 1／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Avelumab 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「PD-L1 可表現於腫瘤細胞及腫瘤浸潤免疫細胞上，並可能促成腫瘤微環境中抗腫瘤免疫反應的抑制。PD-L1 與 T 細胞及抗原呈現細胞上的 PD-1 及 B7.1 受體結合後，會抑制細胞毒性 T 細胞活性、T 細胞增生及細胞激素生成。[…] Avelumab 與 PD-L1 結合，並阻斷 PD-L1 與其受體 PD-1 及 B7.1 之間的交互作用。」英文原文："PD-L1 may be expressed on tumor cells and tumor-infiltrating immune cells and can contribute to the inhibition of the anti-tumor immune response in the tumor microenvironment. Binding of PD-L1 to the PD-1 and B7.1 receptors found on T cells and antigen presenting cells suppresses cytotoxic T-cell activity, T-cell proliferation, and cytokine production. […] Avelumab binds PD-L1 and blocks the interaction between PD-L1 and its receptors PD-1 and B7.1."（[DailyMed: Bavencio (avelumab) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5cd725a1-2fa4-408a-a651-57a7b84b2118)，版本日期 2026-09-22；查閱日期 2026-11-19）。根據已知資訊，Avelumab 是 PD-L1 阻斷抗體，可解除腫瘤對 T 細胞的免疫抑制，恢復抗腫瘤免疫反應。

HHV-8 相關腫瘤（例如卡波西氏肉瘤）由病毒驅動，且可能表現 PD-L1，因此在機轉上有可能適用。
此外，Avelumab 已核准用於默克細胞癌，而默克細胞癌同樣與病毒（默克細胞多瘤病毒）相關，兩者在免疫機轉上有部分類比性。

但這個推論**尚未經任何臨床或文獻資料驗證**，目前僅能視為假說。

**其他預測結果（供參考）：**

| 排名 | 預測疾病 | 分數 | 證據等級 | 備註 |
|------|---------|------|---------|------|
| 2 | 中耳神經內分泌腫瘤 | 0.9997 | L5 | 與默克細胞癌（皮膚神經內分泌癌）僅有間接類比 |
| 3 | 惡性皮膚顆粒細胞瘤 | 0.9997 | L5 | 機轉推論屬推測性 |
| 4 | 外胚間葉瘤 | 0.9997 | L5 | 無已知機轉關聯 |
| 9 | 前列腺尿道泌尿道上皮癌 | 0.9992 | L5 | 組織學屬泌尿道上皮癌，可由現有適應症外推，支持度相對較高 |
| 10 | 腎盂肉瘤樣移行細胞癌 | 0.9991 | L5 | 屬泌尿道上皮癌，肉瘤樣分化常伴 PD-L1 表現，間接支持 |
| 5–8 | 腺苷脫胺酶缺乏症、網狀發育不全、免疫紅血球骨髓發育低下、非重症複合免疫缺乏 | 99.92–0.9995 | L5 | 先天性免疫缺陷，無合理機轉橋接，且免疫活化可能有安全疑慮，應視為模型假象 |

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin tw-lt-20261225-avelumab-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Avelumab 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02576574](https://clinicaltrials.gov/study/NCT02576574) | Avelumab in First-line NSCLC (JAVELIN Lung 100) | Phase 3 | Completed | 1214 | Kaohsiung Chang Gung Memorial Hospital · China Medical University Hospital · Taichung Veterans General Hospital 等 4 家 | 2015-10-29 – 2024-01-29 |
| [NCT02718417](https://clinicaltrials.gov/study/NCT02718417) | Avelumab in Previously Untreated Patients With Epithelial Ovarian Cancer (JAVELIN OVARIAN 100) | Phase 3 | Terminated | 998 | Taichung Veterans General Hospital · National Taiwan University Hospital · Clinical Trial Pharmacy, MacKay Memorial Hospital 等 8 家 | 2016-05-19 – 2019-05-16 |
| [NCT02395172](https://clinicaltrials.gov/study/NCT02395172) | Avelumab in Non-Small Cell Lung Cancer (JAVELIN Lung 200) | Phase 3 | Completed | 792 | Taichung Veterans General Hospital · National Cheng Kung University Hospital · National Taiwan University Hospital 等 3 家 | 2015-03-24 – 2019-12-03 |
| [NCT02603432](https://clinicaltrials.gov/study/NCT02603432) | A Study Of Avelumab In Patients With Locally Advanced Or Metastatic Urothelial Cancer (JAVELIN Bladder 100) | Phase 3 | Completed | 700 | Clinical Trial Pharmacy, China Medical University Hospital · China Medical University Hospital · Department of Pharmacy, National Cheng Kung University Hospital 等 7 家 | 2016-04-25 – 2023-03-28 |
| [NCT02952586](https://clinicaltrials.gov/study/NCT02952586) | Study To Compare Avelumab In Combination With Standard of Care Chemoradiotherapy (SoC CRT) Versus SoC CRT for Definitive Treatment In Patients With Lo… | Phase 3 | Terminated | 697 | China Medical University Hospital · Taichung Veterans General Hospital · National Cheng Kung University Hospital 等 4 家 | 2016-11-28 – 2020-08-25 |
| [NCT02580058](https://clinicaltrials.gov/study/NCT02580058) | A Study Of Avelumab Alone Or In Combination With Pegylated Liposomal Doxorubicin Versus Pegylated Liposomal Doxorubicin Alone In Patients With Platinu… | Phase 3 | Completed | 566 | Clinical Trial Pharmacy, National Cheng Kung University Hospital · National Cheng Kung University Hospital · National Taiwan University Hospital 等 8 家 | 2015-12-21 – 2022-07-12 |
| [NCT02625610](https://clinicaltrials.gov/study/NCT02625610) | Avelumab in First-Line Maintenance Gastric Cancer (JAVELIN Gastric 100) | Phase 3 | Completed | 499 | Kaohsiung Chang Gung Memorial Hospital · China Medical University Hospital · Taichung Veterans General Hospital 等 5 家 | 2015-12-24 – 2021-06-03 |
| [NCT03642132](https://clinicaltrials.gov/study/NCT03642132) | Avelumab and Talazoparib in Untreated Advanced Ovarian Cancer (JAVELIN OVARIAN PARP 100) | Phase 3 | Terminated | 79 | Taipei Veterans General Hospital · Department of Radiology, Koo Foundation Sun Yat-Sen Cancer Center · Division of Pharmacy, Koo Foundation Sun Yat-Sen Cancer Center 等 1 家 | 2018-07-19 – 2021-12-22 |
| [NCT05059522](https://clinicaltrials.gov/study/NCT05059522) | Continued Access Study for Participants Deriving Benefit in Pfizer-Sponsored Avelumab Parent Studies That Are Closing | Phase 3 | Active Not Recruiting | 77 | National Cheng Kung University Hospital · National Taiwan University Hospital · Chang Gung Medical Foundation-Linkou Branch | 2021-09-29 – 2026-12-31 |
| [NCT02554812](https://clinicaltrials.gov/study/NCT02554812) | A Study Of Avelumab In Combination With Other Cancer Immunotherapies In Advanced Malignancies (JAVELIN Medley) | Phase 1/2 | Terminated | 409 | Investigational Drug Services, National Taiwan University Hospital · National Taiwan University Hospital | 2015-11-09 – 2023-03-23 |
| [NCT06225596](https://clinicaltrials.gov/study/NCT06225596) | Study BT8009-230 in Participants With Locally Advanced or Metastatic Urothelial Cancer (Duravelo-2) | Phase 2 | Active Not Recruiting | 375 | Kaohsiung Medical University Chung-Ho Memorial Hospital · China Medical University Hospital · National Cheng Kung University Hospital 等 3 家 | 2024-01-24 – 2028-03 |
| [NCT05327530](https://clinicaltrials.gov/study/NCT05327530) | A Study of the Safety and Efficacy of Various Combinations of Avelumab as Therapy in Locally Advanced or Metastatic Urothelial Carcinoma (JAVELIN Blad… | Phase 2 | Active Not Recruiting | 256 | Kaohsiung Chang Gung Memorial Hospital · Kaohsiung Medical University Chung-Ho Memorial Hospital · China Medical University Hospital 等 4 家 | 2022-08-17 – 2027-01-22 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 15 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-avelumab-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Avelumab 的不重複許可證共 **1 張**：有效單方 1 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（1 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部菌疫輸字第001085號 | 百穩益注射劑20毫克/毫升 | 注射液劑 | 台灣默克股份有限公司 | 2028/08/07 | 適用於治療轉移性默克細胞癌 (Merkel Cell Carcinoma)之成人病人。 併用 axitinib 適用於晚期腎細胞癌 (Renal Cell Carcinoma, R… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-avelumab-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Avelumab 的資料共有 1 張許可證，其中現行有效 1 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射液劑 | 1 |
| 許可證持有藥商 | 台灣默克股份有限公司 | 1 |
| 單複方 | 單方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 1 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-avelumab-1 -->

## 安全性考量

- **藥物交互作用**：資料庫收錄 3 項嚴重（Major）等級的交互作用，皆為免疫調節劑：
  - Lenalidomide
  - Pomalidomide
  - Thalidomide

其餘警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9997），但沒有任何臨床試驗或文獻佐證，證據等級僅為 L5，不足以支持推進。
- 排名前 8 的預測多缺乏合理機轉；相對而言，排名 9、10 的泌尿道上皮癌亞型因可由現有適應症外推，較值得優先作為研究問題。

**若要推進需要：**
- 補齊 Avelumab 的作用機轉資料（MOA）
- 搜尋 HHV-8 相關腫瘤（如卡波西氏肉瘤）中 PD-L1 表現及免疫檢查點抑制劑的文獻與臨床試驗
- 評估是否改以泌尿道上皮癌亞型（前列腺尿道、腎盂）為優先驗證對象
- 針對目標族群（如 HIV 相關或免疫低下病人）建立安全性評估，並留意與 lenalidomide、pomalidomide、thalidomide 併用的風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Bavencio (avelumab) prescribing information, EMD Serono, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5cd725a1-2fa4-408a-a651-57a7b84b2118) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 1 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

