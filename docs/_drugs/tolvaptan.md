---
layout: default
title: Tolvaptan
parent: 僅模型預測 (L5)
nav_order: 285
evidence_level: L5
indication_count: 9
monitor_inn: "Tolvaptan"
predicted_indications: ["renal-hepatic-pancreatic dysplasia", "karyomegalic interstitial nephritis", "thoracic malformation", "Joubert syndrome with renal defect", "adult familial nephronophthisis-spastic quadriparesia syndrome", "Ambras type hypertrichosis universalis congenita", "hypertrichosis (disease)", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature"]
last_modified_at: 2026-11-20
description: "Tolvaptan：預測新適應症為腎肝胰發育不良 (renal-hepatic-pancreatic dysplasia)（證據等級 L5）。原適應症：適用於自體顯性多囊性腎臟病(ADPKD)且eGFR大於25mL/min/1.73m2之慢性腎臟病成人患者，已出現病情迅速惡化跡象…"
---

# Tolvaptan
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

## Tolvaptan：血管加壓素 V2 受體拮抗劑 → 腎肝胰發育不良 (renal-hepatic-pancreatic dysplasia)
{: .text-alpha }

## 一句話總結

Tolvaptan 是口服的血管加壓素 V2 受體拮抗劑，在台灣已有上市許可證。
TxGNN 模型預測它可能對**腎肝胰發育不良 (renal-hepatic-pancreatic dysplasia)** 有效。
目前**沒有相關臨床試驗，也沒有直接研究此疾病的文獻**，證據僅來自模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 適用於自體顯性多囊性腎臟病(ADPKD)且eGFR大於25mL/min/1.73m2之慢性腎臟病成人患者，已出現病情迅速惡化跡象，用以延緩自體顯性多囊性腎臟病之囊泡的生長及腎功能的惡化。; SAMSCA適用於治療心臟衰竭及抗利尿激素分泌不當症候群（SIADH）引起之低血鈉症。 |
| 預測新適應症 | 腎肝胰發育不良 (renal-hepatic-pancreatic dysplasia) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效單方 7／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tolvaptan 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Tolvaptan 是一種選擇性血管加壓素 V 2 受體拮抗劑，其對 V 2 受體的親和力為天然精胺酸血管加壓素（AVP）的 1.8 倍。Tolvaptan 對 V 2 受體的親和力為對 V 1a 受體的 29 倍。」英文原文："Tolvaptan is a selective vasopressin V 2 -receptor antagonist with an affinity for the V 2 -receptor that is 1.8 times that of native arginine vasopressin (AVP). Tolvaptan affinity for the V 2 -receptor is 29 times that for the V 1a -receptor."（[DailyMed: Jynarque (tolvaptan) prescribing information, Otsuka America Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3febc0a1-9e5a-4ce0-843d-210f21d862c4)，版本日期 2026-09-30；查閱日期 2026-11-19）。依已知藥理，tolvaptan 阻斷腎臟集合管的 V2 受體，進而降低細胞內 cAMP 訊號。

腎肝胰發育不良屬於纖毛病變 (ciliopathy)，特徵是腎臟囊性發育不良。在囊性腎病變中，cAMP 訊號被認為會促進囊泡生長。因此從概念上看，V2 拮抗與降低 cAMP 有可能適用，這也是模型給出高分的合理背景。

但這僅是機轉層面的推測。沒有任何臨床試驗或文獻在此疾病中驗證 tolvaptan，這個假說尚未被檢驗。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-tolvaptan-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Tolvaptan 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01618448](https://clinicaltrials.gov/study/NCT01618448) | Efficacy and Safety of Tolvaptan in the Treatment of Cardiac-Induced Edema in Patients With Heart Failure | Phase 3 | Completed | 85 | National Taiwan University Hospita | 2012-07 – 2014-12 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-tolvaptan-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Tolvaptan 的不重複許可證共 **7 張**：有效單方 7 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（7 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第025295號 | 伸舒康錠30毫克 | 錠劑 | 台灣大塚製藥股份有限公司 | 2030/11/23 | SAMSCA適用於治療心臟衰竭及抗利尿激素分泌不當症候群（SIADH）引起之低血鈉症。 |
| 衛署藥輸字第025296號 | 伸舒康錠15毫克 | 錠劑 | 台灣大塚製藥股份有限公司 | 2030/11/23 | SAMSCA適用於治療心臟衰竭及抗利尿激素分泌不當症候群（SIADH）引起之低血鈉症。 |
| 衛部藥輸字第027341號 | 佳腎康錠15毫克 | 錠劑 | 台灣大塚製藥股份有限公司 | 2028/03/05 | 適用於自體顯性多囊性腎臟病(ADPKD)且eGFR大於25mL/min/1.73m2之慢性腎臟病成人患者，已出現病情迅速惡化跡象，用以延緩自體顯性多囊性腎臟病之囊泡的生長及腎功能的… |
| 衛部藥輸字第027342號 | 佳腎康錠30毫克 | 錠劑 | 台灣大塚製藥股份有限公司 | 2028/03/05 | 適用於自體顯性多囊性腎臟病(ADPKD)且eGFR大於25mL/min/1.73m2之慢性腎臟病成人患者，已出現病情迅速惡化跡象，用以延緩自體顯性多囊性腎臟病之囊泡的生長及腎功能的… |
| 衛部藥輸字第027343號 | 佳腎康錠45毫克 | 錠劑 | 台灣大塚製藥股份有限公司 | 2028/03/05 | 適用於自體顯性多囊性腎臟病(ADPKD)且eGFR大於25mL/min/1.73m2之慢性腎臟病成人患者，已出現病情迅速惡化跡象，用以延緩自體顯性多囊性腎臟病之囊泡的生長及腎功能的… |
| 衛部藥輸字第027344號 | 佳腎康錠60毫克 | 錠劑 | 台灣大塚製藥股份有限公司 | 2028/03/05 | 適用於自體顯性多囊性腎臟病(ADPKD)且eGFR大於25mL/min/1.73m2之慢性腎臟病成人患者，已出現病情迅速惡化跡象，用以延緩自體顯性多囊性腎臟病之囊泡的生長及腎功能的… |
| 衛部藥輸字第027345號 | 佳腎康錠90毫克 | 錠劑 | 台灣大塚製藥股份有限公司 | 2028/03/05 | 適用於自體顯性多囊性腎臟病(ADPKD)且eGFR大於25mL/min/1.73m2之慢性腎臟病成人患者，已出現病情迅速惡化跡象，用以延緩自體顯性多囊性腎臟病之囊泡的生長及腎功能的… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-tolvaptan-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Tolvaptan 的資料共有 7 張許可證，其中現行有效 7 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 7 |
| 許可證持有藥商 | 台灣大塚製藥股份有限公司 | 7 |
| 單複方 | 單方 | 7 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 7 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-tolvaptan-1 -->

## 安全性考量

- **藥物交互作用**：本報告彙整的資料顯示共 128 筆交互作用紀錄。
  - 嚴重程度為「重大 (Major)」者包括 **Clarithromycin**。
  - 「中度 (Moderate)」者包括 Aprepitant、Dexamethasone、Empagliflozin、Rifaximin、Rolapitant，以及多種鉀製劑（Potassium citrate、Potassium chloride、Potassium bicarbonate、Potassium gluconate）。
  - 「輕微 (Minor)」者包括 Fidaxomicin、Naloxegol、Prucalopride。

其他警語與禁忌請參考原廠仿單。此外，此預測族群若包含兒童，目前沒有兒童安全性資料可供參考。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9998），但沒有任何臨床試驗或直接研究此疾病的文獻，證據等級為 L5。
- 機轉上的合理性僅是概念推測，尚無資料支持實際療效與安全性。

**若要推進需要：**
- 補充詳細的作用機轉資料，並建立此疾病中 cAMP 與 V2 訊號相關性的前臨床證據。
- 進行文獻與病例的系統性搜尋，確認是否有任何 tolvaptan 用於此疾病或相近腎臟纖毛病變的實證。
- 若進入臨床探索，需設計針對此族群（可能含兒童）的安全性監測計畫，並評估與 Clarithromycin 等強效交互作用藥物的併用風險。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 快速總覽「許可證數：19 張」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 台灣上市資訊表下「台灣共有 19 張許可證」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 「PKD3 由 GANAB 或 DNAJB11 基因突變引起」 | 報告重生後已無此錯誤（2026-10-15：新報告寫 PKD3 為 GANAB 基因相關，未再列 DNAJB11；原為加註） | [NCBI MedGen：Polycystic kidney disease 3 with or without polycystic liver disease（C3887964）](https://www.ncbi.nlm.nih.gov/medgen/854672)；[NCBI MedGen：Polycystic kidney disease 6 with or without polycystic liver disease（C4748044）](https://www.ncbi.nlm.nih.gov/medgen/1648469) |
| 2026-10-04 | 頁首證據等級 | 頁首等級依總覽表重算（原 L5→L1） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Jynarque (tolvaptan) prescribing information, Otsuka America Pharmaceutical, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3febc0a1-9e5a-4ce0-843d-210f21d862c4) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 7 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

