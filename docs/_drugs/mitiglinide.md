---
layout: default
title: Mitiglinide
parent: 僅模型預測 (L5)
nav_order: 183
evidence_level: L5
indication_count: 1
monitor_inn: "mitiglinide"
predicted_indications: ["opsismodysplasia"]
last_modified_at: 2026-10-29
description: "Mitiglinide：預測新適應症為Opsismodysplasia（證據等級 L5）。原適應症：對無法經由飲食控制與運動達到良好控制的第二型糖尿病患者，有助於改善餐後血糖"
---

# Mitiglinide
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

## Mitiglinide：從第二型糖尿病到 Opsismodysplasia
{: .text-alpha }

## 一句話總結

Mitiglinide 是短效型促胰島素分泌劑，原本用於改善第二型糖尿病患者的餐後血糖。
TxGNN 模型預測它可能對 **Opsismodysplasia（一種罕見骨骼發育不良）** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 對無法經由飲食控制與運動達到良好控制的第二型糖尿病患者，有助於改善餐後血糖 |
| 預測新適應症 | Opsismodysplasia |
| TxGNN 預測分數 | 0.9904 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效單方 1／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料（原廠 MOA 資料欠缺）。依一般藥理知識，Mitiglinide 是短效型促胰島素分泌劑，作用於胰臟 β 細胞的 K-ATP 通道（Kir6.2/SUR1），使通道關閉而促進胰島素分泌。

Opsismodysplasia 是一種罕見的骨骼發育不良，由 INPPL1（SHIP2）功能喪失所致，而 SHIP2 與 PI3K／胰島素訊號路徑有關。因此兩者在「胰島素訊號」層面有間接的連結想像空間。

然而，K-ATP 通道阻斷與 INPPL1 路徑之間**並沒有已確立的直接機轉關聯**。0.9904 的預測分數目前沒有任何臨床或文獻證據佐證，應視為待驗證的假說，而非有力的再利用依據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-mitiglinide-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Mitiglinide 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04349696](https://clinicaltrials.gov/study/NCT04349696) | Pharmacokinetic and Pharmacodynamic Study of Glufast Tablets 10mg(Mitiglinide) | Phase 4 | Completed | 16 | Chiayi Chang Gung Memorial Hospital · Taipei Veterans General Hospital | 2014-02-11 – 2018-04 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-mitiglinide-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Mitiglinide 的不重複許可證共 **1 張**：有效單方 1 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（1 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第052337號 | 快如妥錠10毫克 | 錠劑 | 友霖生技醫藥股份有限公司 | 2027/06/07 | 對無法經由飲食控制與運動達到良好控制的第二型糖尿病患者，有助於改善餐後血糖。 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-mitiglinide-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Mitiglinide 的資料共有 1 張許可證，其中現行有效 1 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 1 |
| 許可證持有藥商 | 友霖生技醫藥股份有限公司 | 1 |
| 單複方 | 單方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 1 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-mitiglinide-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型，沒有臨床試驗、文獻或明確的機轉證據支持（證據等級 L5）。
- 藥物的 K-ATP 通道作用與 Opsismodysplasia 的致病機轉（INPPL1 功能喪失）之間缺乏直接關聯。此外，Opsismodysplasia 為罕見的骨骼發育疾病，與成人糖尿病用藥的使用情境差異很大。

**若要推進需要：**
- 補齊完整的作用機轉（MOA）資料，並進行機轉層面的連結分析
- 以前臨床研究（如 INPPL1 缺失的細胞或動物模型）檢驗 Mitiglinide 是否有任何作用
- 系統性檢索文獻與臨床試驗登記，確認是否有相關的先行研究
- 評估目標族群（多為兒童）使用此藥的可行性與安全性，並補充安全性資料（警語、禁忌、藥物交互作用）

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 1 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

