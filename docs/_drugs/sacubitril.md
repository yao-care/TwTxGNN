---
layout: default
title: Sacubitril
parent: 僅模型預測 (L5)
nav_order: 251
evidence_level: L5
indication_count: 5
monitor_inn: "sacubitril"
predicted_indications: ["brain small vessel disease 1 with or without ocular anomalies", "autosomal dominant familial hematuria-retinal arteriolar tortuosity-contractures syndrome", "diabetic nephropathy", "rheumatoid arthritis", "hemoglobinopathy"]
last_modified_at: 2026-11-20
description: "Sacubitril：預測新適應症為腦小血管病 1 型（伴或不伴眼部異常）(brain small vessel disease 1 with or without ocular anomalies)（證據等級 L5）。原適應症：治療慢性心臟衰竭（紐約心臟學會[NYHA]第二級至第四級）且左心室射出分率降低的病人，減少心血管死亡和心臟衰竭住院風險"
---

# Sacubitril
{: .fs-9 }

證據等級: **L5** | 預測適應症: **5** 個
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

## Sacubitril：神經腎素抑制劑 → 腦小血管病 1 型（伴或不伴眼部異常）(brain small vessel disease 1 with or without ocular anomalies)
{: .text-alpha }

## 一句話總結

Sacubitril 是神經腎素（neprilysin）抑制劑，屬於心衰竭治療藥物的成分之一。
TxGNN 模型預測它可能對**腦小血管病 1 型（伴或不伴眼部異常）(brain small vessel disease 1 with or without ocular anomalies)** 有效，
但目前**沒有臨床試驗**，僅有 **1 篇**間接相關文獻（針對全身性右心室衰竭，並非此疾病），證據非常有限。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 治療慢性心臟衰竭（紐約心臟學會[NYHA]第二級至第四級）且左心室射出分率降低的病人，減少心血管死亡和心臟衰竭住院風險。; 治療慢性心臟衰竭; 治療慢性心衰竭 |
| 預測新適應症 | 腦小血管病 1 型（伴或不伴眼部異常）(brain small vessel disease 1 with or without ocular anomalies) |
| TxGNN 預測分數 | 0.9958 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 7 張／共 7 張） |
| 許可證數 | 7 張（有效單方 4／有效複方 3／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 sacubitril and valsartan（含 Sacubitril 的複方） 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Sacubitril and valsartan 含有一種腦啡肽酶（neprilysin）抑制劑 sacubitril，以及一種血管收縮素受體阻斷劑 valsartan。Sacubitril and valsartan 經由前驅藥 sacubitril 的活性代謝物 LBQ657 抑制腦啡肽酶（中性內肽酶；NEP），並經由 valsartan 阻斷血管收縮素 II 第 1 型（AT 1 ）受體。」英文原文："Sacubitril and valsartan contains a neprilysin inhibitor, sacubitril, and an angiotensin receptor blocker, valsartan. Sacubitril and valsartan inhibits neprilysin (neutral endopeptidase; NEP) via LBQ657, the active metabolite of the prodrug sacubitril, and blocks the angiotensin II type-1 (AT 1 ) receptor via valsartan."（[DailyMed: sacubitril and valsartan prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44db8114-622e-41f6-96a1-447d47b0267c)，版本日期 2026-10-30；查閱日期 2026-11-19）。就已知資訊，sacubitril 是神經腎素抑制劑，可減少利尿鈉肽的分解、提高其濃度，通常與纈沙坦（valsartan）組成複方使用。

腦小血管病 1 型與 COL4A1 基因相關，屬於血管與基底膜的罕見遺傳疾病。目前沒有資料顯示神經腎素抑制與此疾病的病理機轉之間有可信的關聯。

因此，這項預測目前僅來自 TxGNN 模型的計算結果，沒有機轉或臨床證據支持，應視為待驗證的假說。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [37169551](https://pubmed.ncbi.nlm.nih.gov/37169551/) | 2023 | Cohort | Heart | 探討 sacubitril/valsartan 對全身性右心室衰竭成人病人的耐受性與效果；並未直接研究腦小血管病 |

<!-- review:begin tw-lt-20261225-sacubitril-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Sacubitril 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04575675](https://clinicaltrials.gov/study/NCT04575675) | Dapagliflozin on Hypotensive Heart Failure Patients After Sacubitril/Valsartan Therapy | Phase 4 | Completed | 78 | Cheng Hsin General Hospital | 2020-05-29 – 2020-12-30 |
| [NCT02924727](https://clinicaltrials.gov/study/NCT02924727) | Prospective ARNI vs ACE Inhibitor Trial to DetermIne Superiority in Reducing Heart Failure Events After MI | Phase 3 | Completed | 5669 | Novartis Investigative Site | 2016-12-09 – 2021-02-26 |
| [NCT03785405](https://clinicaltrials.gov/study/NCT03785405) | Open-label Extension Study to Evaluate Long-term Safety of Sacubitril/Valsartan in Pediatric Patients With HF | Phase 3 | Completed | 216 | Novartis Investigative Site | 2019-05-02 – 2023-12-29 |
| [NCT01692301](https://clinicaltrials.gov/study/NCT01692301) | Study of the Safety and Efficacy of LCZ696 on Arterial Stiffness in Elderly Patients With Hypertension | Phase 2 | Completed | 454 | Novartis Investigative Site | 2012-12 – 2015-04 |
| [NCT06142383](https://clinicaltrials.gov/study/NCT06142383) | A Proof of Concept and Dose-finding Study of XXB750 in Patients With Heart Failure | Phase 2 | Terminated | 136 | Novartis Investigative Site | 2023-12-12 – 2024-11-01 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 5 筆，表上列出 5 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-sacubitril-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Sacubitril 的不重複許可證共 **7 張**：有效單方 4 張、有效複方 3 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（4 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第026670號 | 健安心50毫克膜衣錠 | 膜衣錠 | 台灣諾華股份有限公司 | 2030/12/08 | 治療慢性心臟衰竭（紐約心臟學會[NYHA]第二級至第四級）且左心室射出分率降低的病人，減少心血管死亡和心臟衰竭住院風險。 |
| 衛部藥輸字第026671號 | 健安心200毫克膜衣錠 | 膜衣錠 | 台灣諾華股份有限公司 | 2030/12/08 | 治療慢性心臟衰竭（紐約心臟學會[NYHA]第二級至第四級）且左心室射出分率降低的病人，減少心血管死亡和心臟衰竭住院風險。 |
| 衛部藥輸字第026672號 | 健安心100毫克膜衣錠 | 膜衣錠 | 台灣諾華股份有限公司 | 2030/12/08 | 治療慢性心臟衰竭（紐約心臟學會[NYHA]第二級至第四級）且左心室射出分率降低的病人，減少心血管死亡和心臟衰竭住院風險。 |
| 衛部藥陸輸字第001138號 | 琥醯聯苯壓利-纈戊醯拮壓鈉鹽 | 原料藥粉劑 | 西海生技股份有限公司 | 2029/01/02 | 治療慢性心衰竭 |

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（3 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛部藥輸字第029155號 | 琥醯聯苯壓利-纈戊醯拮壓 | Sacubitril、Valsartan | （粉） | 治療慢性心臟衰竭 |
| 衛部藥陸輸字第001127號 | 琥醯聯苯壓利-纈戊醯洒坦 | Sacubitril、Valsartan | 原料藥粉劑 | 治療慢性心臟衰竭 |
| 衛部藥陸輸字第001163號 | 琥醯聯苯壓利/纈戊醯拮壓 | Sacubitril、Valsartan | （粉） | 治療慢性心臟衰竭 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-sacubitril-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Sacubitril 的資料共有 7 張許可證，其中現行有效 7 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 3 |
| 劑型 | 原料藥粉劑 | 2 |
| 劑型 | （粉） | 2 |
| 許可證持有藥商 | 台灣諾華股份有限公司 | 3 |
| 許可證持有藥商 | 西海生技股份有限公司 | 2 |
| 許可證持有藥商 | 台灣荃新股份有限公司 | 1 |
| 許可證持有藥商 | 丞泰企業有限公司 | 1 |
| 單複方 | 單方 | 4 |
| 單複方 | 複方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 7 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-sacubitril-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共記錄 6 項中度交互作用，包括 Nitisinone、Rosuvastatin、Simvastatin、Cobicistat、Revefenacin、Alpelisib。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅有模型分數，沒有任何直接研究該疾病的臨床試驗或文獻，也缺乏合理的機轉連結，證據等級為 L5。

**若要推進需要：**
- 取得 sacubitril 詳細的作用機轉資料，並釐清與 COL4A1 相關血管病變的可能關聯
- 進行前臨床研究（如細胞或動物模型）驗證是否有益
- 評估罕見疾病族群使用的安全性，以及與現有用藥的交互作用

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-16 | 一句話總結稱有 15 篇文獻 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為加註） | [本頁「文獻證據」表](https://twtxgnn.yao.care/drugs/sacubitril/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: sacubitril and valsartan prescribing information, Novadoz Pharmaceuticals LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44db8114-622e-41f6-96a1-447d47b0267c) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 7 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 5 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

