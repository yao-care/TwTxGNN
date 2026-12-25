---
layout: default
title: Dexketoprofen
parent: 僅模型預測 (L5)
nav_order: 85
evidence_level: L5
indication_count: 10
monitor_inn: "dexketoprofen"
predicted_indications: ["tendinitis", "fibromyalgia", "myositis fibrosa", "idiopathic granulomatous myositis", "rheumatoid arthritis", "migraine disorder", "headache disorder", "migraine with brainstem aura", "exostosis", "congenital hypotrichosis milia"]
last_modified_at: 2026-11-20
description: "Dexketoprofen：預測新適應症為肌腱炎 (tendinitis)（證據等級 L5）。原適應症：治療輕度至中等強度疼痛症狀，如肌肉骨骼疼痛、經痛、牙痛"
---

# Dexketoprofen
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

## Dexketoprofen：COX 抑制型非類固醇消炎止痛藥 → 肌腱炎 (tendinitis)
{: .text-alpha }

## 一句話總結

Dexketoprofen 是一種非類固醇消炎止痛藥（NSAID），透過抑制 COX-1/COX-2 來減少前列腺素介導的發炎與疼痛。
TxGNN 模型預測它可能對**肌腱炎 (tendinitis)** 有效，但目前沒有針對肌腱炎的臨床試驗，僅有 **1 篇**間接相關的文獻（非創傷性肌肉骨骼疼痛的急診 RCT）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 治療輕度至中等強度疼痛症狀，如肌肉骨骼疼痛、經痛、牙痛。; 須使用dexketoprofen及tramadol合併療法之成人中度至重度急性疼痛短期治療 |
| 預測新適應症 | 肌腱炎 (tendinitis) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效單方 1／有效複方 1／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Dexketoprofen 作用機轉（非官方翻譯）：「環氧化酶抑制劑」。英文原文："Cyclooxygenase inhibitor"（[ChEMBL CHEMBL75435 (dexketoprofen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL75435)，CC BY-SA 3.0；查閱日期 2026-11-19）。依一般藥理知識，dexketoprofen 屬於 COX-1/COX-2 抑制劑，可降低前列腺素合成，進而減輕發炎與疼痛。肌腱炎的症狀以局部發炎與疼痛為主，因此機轉上有其合理性。

不過，目前唯一的相關文獻是一項在急診比較靜脈注射 dexketoprofen 與 paracetamol 治療非創傷性肌肉骨骼疼痛的隨機試驗。該研究只在背景說明中提到肌腱炎是肌肉骨骼疼痛的成因之一，並非直接以肌腱炎病人為對象。因此證據屬間接推論，依規則證據等級只能判為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [30744914](https://pubmed.ncbi.nlm.nih.gov/30744914/) | 2019 | RCT | The American Journal of Emergency Medicine | 比較靜脈注射 dexketoprofen 與 paracetamol 於急診非創傷性肌肉骨骼疼痛的緩解效果；研究對象並非特定肌腱炎病人 |

<!-- review:begin tw-lt-20261225-dexketoprofen-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Dexketoprofen 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01902134](https://clinicaltrials.gov/study/NCT01902134) | Oral Treatment for Orthopaedic Post-operative Pain With Dexketoprofen Trometamol and Tramadol Hydrochloride | Phase 3 | Completed | 641 | China Medical University Hospital [Orthopedic] · Kuang Tien General Hospital | 2013-04 – 2014-02 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-dexketoprofen-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Dexketoprofen 的不重複許可證共 **2 張**：有效單方 1 張、有效複方 1 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（1 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第026487號 | 克痛停錠25毫克 | 膜衣錠 | 裕利股份有限公司 | 2030/03/26 | 治療輕度至中等強度疼痛症狀，如肌肉骨骼疼痛、經痛、牙痛。 |

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（1 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛部藥輸字第027628號 | 舒宜達膜衣錠75毫克/25毫克 | Dexketoprofen trometamol、TRAMADOL HCL | 膜衣錠 | 須使用dexketoprofen及tramadol合併療法之成人中度至重度急性疼痛短期治療 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-dexketoprofen-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Dexketoprofen 的資料共有 2 張許可證，其中現行有效 2 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 2 |
| 許可證持有藥商 | 裕利股份有限公司 | 2 |
| 單複方 | 單方 | 1 |
| 單複方 | 複方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-dexketoprofen-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何直接研究肌腱炎的臨床試驗或文獻，支持僅來自模型預測與間接的肌肉骨骼疼痛研究，證據等級為 L5。

**若要推進需要：**
- 針對肌腱炎族群的臨床試驗或回溯性研究，比較 dexketoprofen 與其他 NSAID 或安慰劑。
- 補充詳細的作用機轉資料。
- 確認劑量、療程與腸胃道、心血管、腎臟風險的監測計畫。
- 取得完整的仿單安全性資訊（警語、禁忌與藥物交互作用）。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL75435 (dexketoprofen): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL75435) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

