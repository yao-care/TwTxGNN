---
layout: default
title: Inclisiran
parent: 僅模型預測 (L5)
nav_order: 144
evidence_level: L5
indication_count: 9
monitor_inn: "Inclisiran"
predicted_indications: ["potassium deficiency disease", "esophageal disease", "atypical coarctation of aorta", "migraine disorder", "non-syndromic esophageal malformation", "migraine with brainstem aura", "aortic malformation", "esophageal ulcer", "Raynaud disease"]
last_modified_at: 2026-11-20
description: "Inclisiran：預測新適應症為鉀缺乏症 (Potassium Deficiency Disease)（證據等級 L5）。原適應症：原發性高血脂症（家族性高膽固醇血症僅適用於異合子型 HeFH）：作為飲食及其他降血脂藥品（例如最大耐受劑量 statin 類藥品）的輔助治…"
---

# Inclisiran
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

## Inclisiran：從原發性高血脂症到鉀缺乏症（預測證據薄弱）
{: .text-alpha }

## 一句話總結

Inclisiran（樂脂益）是一種作用於肝臟的 siRNA 藥物，原本用於原發性高血脂症，以降低成人病人的低密度脂蛋白膽固醇（LDL-C）。
TxGNN 模型預測它可能對**鉀缺乏症 (Potassium Deficiency Disease)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅屬模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 原發性高血脂症（家族性高膽固醇血症僅適用於異合子型 HeFH）：作為飲食及其他降血脂藥品（例如最大耐受劑量 statin 類藥品）的輔助治療，以降低成人病人之 LDL-C |
| 預測新適應症 | 鉀缺乏症 (Potassium Deficiency Disease) |
| TxGNN 預測分數 | 0.9993 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效單方 1／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Inclisiran 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Inclisiran 是一種雙股小干擾核糖核酸（siRNA），其正義股上接合三觸角 N-乙醯半乳糖胺（GalNAc），以促進肝細胞攝取。在肝細胞中，inclisiran 利用 RNA 干擾機制，引導 PCSK9 mRNA 的催化性分解。」英文原文："Inclisiran is a double-stranded small interfering ribonucleic acid (siRNA), conjugated on the sense strand with triantennary N-Acetylgalactosamine (GalNAc) to facilitate uptake by hepatocytes. In hepatocytes, inclisiran utilizes the RNA interference mechanism and directs catalytic breakdown of mRNA for PCSK9."（[DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44)，版本日期 2026-08-19；查閱日期 2026-11-19）。根據已知資訊，Inclisiran 是一種小干擾 RNA（siRNA），在肝細胞中抑制 PCSK9 mRNA，藉此降低 LDL-C。

這個作用路徑與鉀的體內平衡沒有已知的關聯。原適應症（高血脂）屬於脂質代謝問題，鉀缺乏症則屬於電解質失衡，兩者在病理機轉上沒有明確的交集。

因此，TxGNN 模型（深度學習）給出的高分（0.9993）可能反映模型從相關疾病之間學到的相似性，而非生物學證據，也不是實際的臨床證據。目前不能認為這個預測有機轉上的支持。

另外，在 TxGNN 的其他預測中（如食道疾病、偏頭痛、雷諾氏病等），同樣沒有找到有力的機轉或臨床證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Inclisiran 的不重複許可證共 **1 張**：有效單方 1 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（1 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第028761號 | 樂脂益注射劑 | 注射液劑 | 台灣諾華股份有限公司 | 2029/10/04 | 原發性高血脂症(其中之家族性高膽固醇血症僅適用於異合子家族性高膽固醇血症(HeFH))：作為飲食及其他降血脂藥品(例如：最大耐受劑量statin類藥品)的輔助治療，以降低12歲以上… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-inclisiran-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Inclisiran 的資料共有 1 張許可證，其中現行有效 1 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射液劑 | 1 |
| 許可證持有藥商 | 台灣諾華股份有限公司 | 1 |
| 單複方 | 單方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 1 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-inclisiran-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測的新適應症（鉀缺乏症）沒有任何臨床試驗或文獻支持，機轉上也缺乏合理連結，證據等級僅為 L5。
- 雖然模型分數很高，但這不足以支持推進再利用開發。

**若要推進需要：**
- 補充 Inclisiran 完整的作用機轉資料，並釐清是否存在與鉀代謝相關的任何生物學路徑
- 進行文獻回顧與前臨床研究，確認是否有支持此預測的訊號
- 補齊安全性資料（警語、禁忌症、藥物交互作用），再評估是否值得啟動臨床研究
- 若仍想探索新適應症，可考慮優先檢視與原適應症較相關的方向（例如兒童家族性高膽固醇血症，目前已有 Phase 3 試驗進行中），而非本預測

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Leqvio (inclisiran) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6fc0afca-4513-4c35-b594-6544aee29a44) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 1 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

