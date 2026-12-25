---
layout: default
title: Glatiramer
parent: 僅模型預測 (L5)
nav_order: 125
evidence_level: L5
indication_count: 1
monitor_inn: "Glatiramer"
predicted_indications: ["hemoglobinopathy"]
last_modified_at: 2026-11-20
description: "Glatiramer：預測新適應症為血紅素病變 (Hemoglobinopathy)（證據等級 L5）。原適應症：用於復發型多發性硬化症，以減少復發型多發性硬化症病人的復發頻率"
---

# Glatiramer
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

## Glatiramer：從復發型多發性硬化症到血紅素病變（Hemoglobinopathy）
{: .text-alpha }

## 一句話總結

Glatiramer 是免疫調節藥物，原本用於減少復發型多發性硬化症的復發頻率。
TxGNN 模型預測它可能對**血紅素病變 (Hemoglobinopathy)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇個案報告**（內容為 MS 病人停用 natalizumab 後的免疫反應，並非療效證據），因此證據非常薄弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 用於復發型多發性硬化症，以減少復發型多發性硬化症病人的復發頻率 |
| 預測新適應症 | 血紅素病變 (Hemoglobinopathy) |
| TxGNN 預測分數 | 0.9903 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 4 張） |
| 許可證數 | 4 張（有效單方 2／有效複方 0／已註銷 2） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Glatiramer 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Glatiramer acetate 在多發性硬化症（MS）患者體內發揮作用的機轉尚未完全明瞭。然而，一般認為 glatiramer acetate 係透過調節被認為導致 MS 致病機轉的免疫過程而發揮作用。」英文原文："The mechanism(s) by which glatiramer acetate exerts its effects in patients with MS are not fully understood. However, glatiramer acetate is thought to act by modifying immune processes that are believed to be responsible for the pathogenesis of MS."（[DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0679689e-8930-4d6a-b922-5125082b2716)，版本日期 2026-10-26；查閱日期 2026-11-19）。就已知資訊而言，Glatiramer 是一種免疫調節劑，可使 T 細胞反應偏向 Th2／調節型表現，用於多發性硬化症以降低復發。

血紅素病變是血紅素結構或合成缺陷所致的疾病。目前沒有已知機轉顯示 Glatiramer 的免疫調節作用能影響血紅素的結構或合成，因此這個預測在機轉上**缺乏支持**，分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

唯一的文獻是一例同時有 β 地中海型貧血病史的 MS 病人，在停用 natalizumab 後出現多重免疫異常。這只是病人共病的巧合，並不代表 Glatiramer 對血紅素病變有效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [28372806](https://pubmed.ncbi.nlm.nih.gov/28372806/) | 2017 | Case report | Revue neurologique | 一名有 β 地中海型貧血病史的 MS 病人，停用 natalizumab 後出現多重免疫異常；與 Glatiramer 治療血紅素病變無直接關係 |

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Glatiramer 的不重複許可證共 **4 張**：有效單方 2 張、有效複方 0 張、已註銷 2 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部罕藥輸字第000033號 | 柯珮鬆注射液20毫克 | 注射液劑 | 香港商梯瓦藥業有限公司台灣分公司 | 2030/09/01 | Copaxone用於治療首次出現臨床症狀且有MRI為佐證之多發性硬化症病人。復發型多發性硬化症Copaxone，用於減少復發型多發性硬化病人的復發頻率。 |
| 衛部罕藥輸字第000035號 | 柯珮鬆注射液40毫克 | 注射液劑 | 香港商梯瓦藥業有限公司台灣分公司 | 2031/08/25 | 用於復發型多發性硬化症，以減少復發型多發性硬化症病人的復發頻率。 |

<details><summary><strong>已註銷</strong>（2 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署罕藥輸字第000009號</td><td>可舒鬆凍晶注射劑20毫克</td><td>GLATIRAMER ACETATE、WATER FOR INJECTION</td><td>2008/10/13</td></tr><tr><td>衛署罕藥輸字第000015號</td><td>可舒鬆注射液20公絲</td><td>GLATIRAMER ACETATE</td><td>2019/03/14</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-glatiramer-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Glatiramer 的資料共有 4 張許可證，其中現行有效 2 張、已註銷 2 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射液劑 | 2 |
| 許可證持有藥商 | 香港商梯瓦藥業有限公司台灣分公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-glatiramer-1 -->

## 安全性考量

- **藥物交互作用**：資料庫顯示與 **Natalizumab** 有 **Major（重大）**等級的交互作用，併用前需審慎評估。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型，沒有臨床試驗，文獻也不是療效證據；機轉上亦無合理關聯，證據等級為 L5。

**若要推進需要：**
- 取得 Glatiramer 的作用機轉資料，並釐清是否可能影響紅血球生成或血紅素相關路徑
- 進行前臨床研究，驗證對血紅素病變模型是否有效
- 在有前臨床訊號之前，不建議投入臨床開發資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 「可舒鬆」兩張許可證已註銷 | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Glatopa (glatiramer acetate) prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0679689e-8930-4d6a-b922-5125082b2716) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

