---
layout: default
title: Simoctocog Alfa
parent: 僅模型預測 (L5)
nav_order: 258
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-20
description: "Simoctocog Alfa：預測新適應症為偽性類血友病 (pseudo-von Willebrand disease)（證據等級 L5）。原適應症：治療與預防A型血友病(先天性第八凝血因子缺乏)病人的出血"
monitor_inn: "Simoctocog alfa"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome", "acquired coagulation factor deficiency", "bleeding diathesis due to a collagen receptor defect", "hemorrhagic disorder due to a constitutional thrombocytopenia", "fetal and neonatal alloimmune thrombocytopenia", "thrombotic thrombocytopenic purpura"]
---

# Simoctocog Alfa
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

## Simoctocog alfa：從 A 型血友病到偽性類血友病（pseudo-von Willebrand disease）
{: .text-alpha }

## 一句話總結

Simoctocog alfa 是一種重組人類第八凝血因子（B 區域刪除型），原本用於治療與預防 A 型血友病病人的出血。
TxGNN 模型預測它可能對 **偽性類血友病 (pseudo-von Willebrand disease)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 治療與預防A型血友病(先天性第八凝血因子缺乏)病人的出血 |
| 預測新適應症 | 偽性類血友病 (pseudo-von Willebrand disease) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效單方 3／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Simoctocog Alfa 作用機轉（非官方翻譯）：「凝血因子 VIII 外源性蛋白質」。英文原文："Coagulation factor VIII exogenous protein"（[ChEMBL CHEMBL2108319 (simoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108319)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Simoctocog alfa 是重組第八凝血因子，作用是補充缺乏的 FVIII 活性，在 A 型血友病中的療效已被證實。

然而，偽性類血友病是一種血小板型疾病，成因是 GP1BA 基因的功能增強變異，使血小板過度結合 von Willebrand 因子。其病理核心在血小板，而非 FVIII 缺乏，因此補充 FVIII 在機轉上沒有明確依據。

換言之，這個高分預測的分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性（兩者同屬出血或凝血相關疾病），而非生物學或臨床證據，應謹慎解讀。

> 補充：多數預測（如血小板功能異常、血小板減少症、TTP 等）皆缺乏機轉支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Simoctocog Alfa 的不重複許可證共 **3 張**：有效單方 3 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部菌疫輸字第001068號 | 寧衛 基因工程第八凝血因子注射劑 250 IU | 凍晶注射劑 | 艾科索股份有限公司 | 2028/03/19 | 治療與預防A型血友病(先天性第八凝血因子缺乏)病人的出血。 |
| 衛部菌疫輸字第001069號 | 寧衛 基因工程第八凝血因子注射劑 500 IU | 凍晶注射劑 | 艾科索股份有限公司 | 2028/03/19 | 治療與預防A型血友病(先天性第八凝血因子缺乏)病人的出血。 |
| 衛部菌疫輸字第001070號 | 寧衛 基因工程第八凝血因子注射劑 1000 IU | 凍晶注射劑 | 艾科索股份有限公司 | 2028/03/19 | 治療與預防A型血友病(先天性第八凝血因子缺乏)病人的出血。 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-simoctocog_alfa-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Simoctocog Alfa 的資料共有 3 張許可證，其中現行有效 3 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 凍晶注射劑 | 3 |
| 許可證持有藥商 | 艾科索股份有限公司 | 3 |
| 單複方 | 單方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-simoctocog_alfa-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

另外，就預測適應症的機轉分析而言，TTP（排名第 10 的預測）給予 FVIII 理論上可能增加血栓風險；後天性凝血因子缺乏（如後天性血友病 A）則可能因抑制性自體抗體而使產品被中和。這些屬於機轉層面的考量，並非仿單所載的警語。

## 結論與下一步

**決策：Hold**

**理由：**
- 偽性類血友病是血小板功能異常，FVIII 補充無明確機轉依據，且沒有任何臨床試驗或文獻佐證，僅為 TxGNN 網路預測（L5）。

**若要推進需要：**
- 取得完整的作用機轉資料（MOA）
- 系統性檢索偽性類血友病與 FVIII 製劑的文獻、病例報告與臨床試驗
- 釐清 FVIII 與 GP1BA 功能增強變異、血小板—vWF 交互作用之間的機轉關聯
- 評估是否改以機轉較直接的「合併血管異常的 A 型血友病」作為優先研究問題
- 取得該族群的安全性資料與仿單警語、禁忌資訊

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證數寫 9 張 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL2108319 (simoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2108319) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

