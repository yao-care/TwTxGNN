---
layout: default
title: Choline Salicylate
parent: 僅模型預測 (L5)
nav_order: 66
evidence_level: L5
indication_count: 10
monitor_inn: "Choline salicylate"
predicted_indications: ["Prinzmetal angina", "rheumatoid arthritis", "hypertensive disorder", "migraine disorder", "pulmonary hypertension owing to lung disease and/or hypoxia", "pulmonary hypertension with unclear multifactorial mechanism", "malignant hypertensive renal disease", "malignant renovascular hypertension", "Raynaud disease", "pulmonary hypertension"]
last_modified_at: 2026-11-03
description: "Choline Salicylate：預測新適應症為變異型心絞痛 (Prinzmetal angina)（證據等級 L5）。原適應症：解熱鎮痛劑"
---

# Choline Salicylate
{: .fs-9 }

證據等級: **L5** | 預測適應症: **10** 個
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

## Choline salicylate：水楊酸類消炎止痛成分 → 變異型心絞痛 (Prinzmetal angina)
{: .text-alpha }

## 一句話總結

Choline salicylate 是一種非乙醯化的水楊酸類藥物，具有解熱、消炎與止痛作用。
TxGNN 模型預測它可能對**變異型心絞痛 (Prinzmetal angina)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 解熱鎮痛劑; 解熱、鎮痛劑; 發炎、疼痛、單純疱瘡; 發炎、疼痛、單純庖瘡; 發炎、疼痛、單純？瘡; 發炎、疼痛、單純&#30129;瘡。 |
| 預測新適應症 | 變異型心絞痛 (Prinzmetal angina) |
| TxGNN 預測分數 | 0.9984 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 6 張） |
| 許可證數 | 6 張（有效單方 0／有效複方 2／已過期 1／已註銷 3） |
| 建議決策 | Hold |

<!-- review:begin choline-salicylate-rheumatoid-arthritis-known-use-rereview-result-2026-11-03 -->

> **重審結果（2026-11-03）**：**撤回**（證據等級 本頁未列等級（僅在預測清單）→撤回（已核准用途，不列新適應症等級））。rheumatoid arthritis（類風濕性關節炎）是本頁預測清單中的預測（正文未展開），但它是已核准用途，不是新適應症：口服 choline salicylate（如美國的 Arthropan 口服液）過去核准用於類風濕性關節炎與骨關節炎，屬已下市藥的歷史核准用途；目前找不到可查證的現行官方仿單（美國 DailyMed 現存的 choline salicylate 產品都是 OTC 止痛複方，台灣有效許可證只有外用凝膠，口服原料藥「解熱鎮痛劑」許可證皆已註銷），出處待補。依站方 2026-11-03 的已核准用途排除原則（任一國官方仿單或許可證核准的用途即視為已知用途，不列為老藥新用預測），撤回這筆預測（國外現行官方仿單出處待補，見上）；模型預測原文保留不改寫。依據：[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end choline-salicylate-rheumatoid-arthritis-known-use-rereview-result-2026-11-03 -->

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Choline Salicylate 作用機轉（非官方翻譯）：「診斷用藥劑」。英文原文："Diagnostic agent"（[ChEMBL CHEMBL2095207 (choline c-11): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2095207)，CC BY-SA 3.0；查閱日期 2026-12-01）。就已知資訊，水楊酸類藥物可抑制環氧合酶 (COX) 與血小板血栓素 A2 的生成，理論上可能影響血管痙攣相關的路徑。

然而，變異型心絞痛的核心病理是冠狀動脈痙攣，而水楊酸類（尤其是高劑量阿斯匹靈）反而可能加重血管痙攣。Choline salicylate 本身也沒有明確的血管擴張作用，因此機轉上的支持相當薄弱。

整體而言，這項預測目前僅來自模型分數，缺乏機轉與臨床證據的佐證，需要謹慎看待。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-choline_salicylate-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Choline Salicylate 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03555487](https://clinicaltrials.gov/study/NCT03555487) | Clinical Value of 18F-FCH PET in Localizing Parathyroid Lesions: Comparison With MIBI Scan. | Phase 3 | Completed | 103 | National Taiwan Univeristy Hospital | 2015-05-05 – 2018-10-01 |
| [NCT05291104](https://clinicaltrials.gov/study/NCT05291104) | Dietary Allowance of Methyl Donor Nutrients to Minimize Risks of Non-alcoholic Fatty Liver Progression | N/A | Completed | 51 | Taipei Hospital, Ministry of Health and Welfare | 2022-04-25 – 2024-07-31 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 2 筆，表上列出 2 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-choline_salicylate-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Choline Salicylate 的不重複許可證共 **6 張**：有效單方 0 張、有效複方 2 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 3 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（2 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛署藥製字第039009號 | 治膜炎凝膠 | CHOLINE SALICYLATE、CETALKONIUM CHLORIDE | 外用凝膠劑 | 發炎、疼痛、單純庖瘡 |
| 衛署藥製字第047620號 | 允消炎凝膠 | CETALKONIUM CHLORIDE、CHOLINE SALICYLATE | 外用凝膠劑 | 發炎、疼痛、單純&#30129;瘡。 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛署藥輸字第021417號</td><td>蒙得莎凝膠</td><td>CHOLINE SALICYLATE</td><td>2026/11/06</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（3 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第008406號</td><td>炎可愈凝膠</td><td>CHOLINE SALICYLATE、CETALKONIUM CHLORIDE</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第009882號</td><td>水楊酸膽素８０％</td><td>CHOLINE SALICYLATE</td><td>2014/01/28</td></tr><tr><td>衛署藥輸字第011187號</td><td>柳酸膽/</td><td>CHOLINE SALICYLATE</td><td>1999/09/22</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-choline_salicylate-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Choline Salicylate 的資料共有 6 張許可證，其中現行有效 2 張、已註銷 3 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 外用凝膠劑 | 2 |
| 許可證持有藥商 | 寶齡富錦生技股份有限公司 | 1 |
| 許可證持有藥商 | 永信藥品工業股份有限公司 | 1 |
| 單複方 | 複方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-choline_salicylate-1 -->

## 安全性考量

**藥物交互作用：** 資料庫共記錄 107 筆交互作用，以下為部分範例：
- **中度**：Hydrocortisone、Triamcinolone、Dexamethasone、Betamethasone、Budesonide 等皮質類固醇
- **中度**：Chlorpropamide、Glimepiride、Glipizide、Glyburide 等磺醯脲類降血糖藥，以及人類胰島素與 Insulin aspart
- **中度**：Aluminum hydroxide、Calcium carbonate、Activated charcoal
- **中度**：Fenfluramine、Dexfenfluramine
- **輕度**：Rabeprazole、Dexlansoprazole

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型分數，沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5。
- 水楊酸類可能加重冠狀動脈痙攣，機轉上存在反向風險，不宜推進。

**若要推進需要：**
- 詳細的作用機轉資料，並釐清對冠狀動脈痙攣的實際影響
- 針對變異型心絞痛的前臨床或觀察性研究，驗證安全性與療效
- 評估外用劑型與心血管適應症之間的給藥途徑相容性
- 完整的安全性與禁忌症資料，特別是對心血管與腎功能的影響

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證表中原料藥已註銷、兩張凝膠為複方 | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-03 | rheumatoid arthritis（類風濕性關節炎）：疑為已核准用途，標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-03 | rheumatoid arthritis（類風濕性關節炎）預測重審結果（已核准用途，撤回） | 重審：撤回，證據等級 本頁未列等級（僅在預測清單）→撤回（已核准用途，不列新適應症等級） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL2095207 (choline c-11): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2095207) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 2 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

