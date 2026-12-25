---
layout: default
title: Remdesivir
parent: 僅模型預測 (L5)
nav_order: 242
evidence_level: L5
indication_count: 6
monitor_inn: "Remdesivir"
predicted_indications: ["multiple endocrine neoplasia", "HIV infectious disease", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "homozygous familial hypercholesterolemia"]
last_modified_at: 2026-11-20
description: "Remdesivir：預測新適應症為多發性內分泌腫瘤 (Multiple Endocrine Neoplasia)（證據等級 L5）。原適應症：適用於治療新型冠狀病毒疾病 (COVID-19)：發生肺炎並須給予氧氣治療的成人與 28 天大以上且體重至少 3 公斤之兒童"
---

# Remdesivir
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

## Remdesivir：從重度 COVID-19 到多發性內分泌腫瘤
{: .text-alpha }

## 一句話總結

Remdesivir 是一種核苷酸類似物前驅藥，原本用於治療新型冠狀病毒感染症 (COVID-19)。
TxGNN 模型預測它可能對**多發性內分泌腫瘤 (Multiple Endocrine Neoplasia)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 適用於治療新型冠狀病毒疾病 (COVID-19)：發生肺炎並須給予氧氣治療的成人與 28 天大以上且體重至少 3 公斤之兒童；不須氧氣治療但惡化成重度 COVID-19 風險較高的成人與兒童 |
| 預測新適應症 | 多發性內分泌腫瘤 (Multiple Endocrine Neoplasia) |
| TxGNN 預測分數 | 0.9950 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 1 張／共 2 張） |
| 許可證數 | 2 張（有效單方 1／有效複方 0／已註銷 1） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Remdesivir 仿單（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Remdesivir 為一種抗病毒藥物，具有對抗嚴重急性呼吸道症候群冠狀病毒 2 型（SARS-CoV-2）的活性。[…] Remdesivir 為 SARS-CoV-2 RNA 依賴性 RNA 聚合酶（RdRp）的抑制劑，而 RdRp 為病毒複製所必需。Remdesivir 為一種腺苷核苷酸前驅藥，可分布至細胞內，並視細胞類型而經由羧酸酯酶 1 及／或組織蛋白酶 A 代謝為核苷單磷酸中間產物。」英文原文："Remdesivir is an antiviral drug with activity against severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2). […] Remdesivir is an inhibitor of the SARS-CoV-2 RNA-dependent RNA polymerase (RdRp), which is essential for viral replication. Remdesivir is an adenosine nucleotide prodrug that distributes into cells where it is metabolized to a nucleoside monophosphate intermediate by carboxyesterase 1 and/or cathepsin A, depending upon the cell type."（[DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca)，版本日期 2026-07-29；查閱日期 2026-11-19）。就已知資訊，Remdesivir 是腺苷核苷酸類似物的前驅藥，作用於病毒的 RNA 依賴性 RNA 聚合酶，用於抑制 SARS-CoV-2 複製。

多發性內分泌腫瘤是由 MEN1、RET 等抑癌基因或致癌基因異常所驅動的遺傳性疾病。這條致病路徑與病毒聚合酶抑制之間，沒有已知的合理機轉連結。因此，這項預測的分數來自 TxGNN 模型（深度學習），可能反映模型在相關疾病之間學到的相似性，而非生物學證據，應視為低可信度的假說。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-remdesivir-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Remdesivir 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04292899](https://clinicaltrials.gov/study/NCT04292899) | Study to Evaluate the Safety and Antiviral Activity of Remdesivir (GS-5734™) in Participants With Severe Coronavirus Disease (COVID-19) | Phase 3 | Completed | 4891 | Kaohsiung Veterans General Hospital · China Medical University Hospital · National Taiwan University Hospital | 2020-03-06 – 2020-06-30 |
| [NCT04292730](https://clinicaltrials.gov/study/NCT04292730) | Study to Evaluate the Safety and Antiviral Activity of Remdesivir (GS-5734™) in Participants With Moderate Coronavirus Disease (COVID-19) Compared to… | Phase 3 | Completed | 1113 | Kaohsiung Veterans General Hospital · China Medical University Hospital · National Taiwan University Hospital | 2020-03-15 – 2020-06-26 |
| [NCT07013474](https://clinicaltrials.gov/study/NCT07013474) | A Study to Learn About the Study Medicine Ibuzatrelvir in Adults With COVID-19 Who Are Severely Immunocompromised | Phase 3 | Active Not Recruiting | 50 | Kaohsiung Medical University Chung-Ho Memorial Hospital · Far Eastern Memorial Hospital · Taichung Veterans General Hospital 等 1 家 | 2025-07-14 – 2028-02-05 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 3 筆，表上列出 3 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-remdesivir-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Remdesivir 的不重複許可證共 **2 張**：有效單方 1 張、有效複方 0 張、已註銷 1 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（1 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第027899號 | 韋如意凍晶乾燥注射劑100毫克/瓶 | 凍晶乾燥注射劑 | 香港商吉立亞醫藥有限公司台灣分公司 | 2028/06/07 | 適用於治療下列病人的新型冠狀病毒疾病(COVID-19，嚴重特殊傳染性肺炎)：發生肺炎並須給予氧氣治療(開始本品治療時須使用低或高流量氧氣或其他非侵入性呼吸器)的成人與28 天大以… |

<details><summary><strong>已註銷</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛部藥輸字第027898號</td><td>韋如意注射用溶液劑100毫克/20毫升</td><td>Remdesivir</td><td>2021/06/02</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-remdesivir-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Remdesivir 的資料共有 2 張許可證，其中現行有效 1 張、已註銷 1 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 凍晶乾燥注射劑 | 1 |
| 許可證持有藥商 | 香港商吉立亞醫藥有限公司台灣分公司 | 1 |
| 單複方 | 單方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 1 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-remdesivir-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 182 筆交互作用紀錄，以下為部分中度等級項目：
  - Acarbose
  - Doxycycline
  - Pioglitazone
  - Amphotericin B
  - Bupropion
  - Clarithromycin
  - Levofloxacin
  - Vancomycin

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有任何臨床試驗或文獻支持。
- 作用機轉（抑制病毒聚合酶）與多發性內分泌腫瘤的致病機轉（MEN1、RET 路徑）缺乏關聯，不建議投入資源推進。

**若要推進需要：**
- 補充 Remdesivir 的作用機轉資料，並提出具體的生物學假說。
- 進行前臨床研究（如細胞或動物模型），檢視其對相關腫瘤路徑的影響。
- 在取得前臨床證據之前，不建議啟動臨床試驗。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證字號寫成「衛部藥輸字第XXXXXX號」（且該證已註銷） | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Veklury (remdesivir) prescribing information, Gilead Sciences, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c0978fa8-53ff-4ca2-82a7-567fd3e958ca) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 1 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 3 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

