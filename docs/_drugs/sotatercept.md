---
layout: default
title: Sotatercept
parent: 僅模型預測 (L5)
nav_order: 263
evidence_level: L5
indication_count: 10
monitor_inn: "Sotatercept"
predicted_indications: ["acute lymphoblastic leukemia (disease)", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "drug-induced osteoporosis", "diabetic cataract", "HER2 positive breast carcinoma", "transitional cell carcinoma", "prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant"]
last_modified_at: 2026-11-20
description: "Sotatercept：預測新適應症為急性淋巴性白血病（證據等級 L5）。原適應症：適用於治療患有特發性或遺傳性肺動脈高壓的成人病人"
---

# Sotatercept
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

## Sotatercept：從肺動脈高壓到急性淋巴性白血病
{: .text-alpha }

## 一句話總結

Sotatercept 是一種活化素受體 IIA-Fc 融合蛋白，原本用於治療特發性或遺傳性肺動脈高壓的成人病人。
TxGNN 模型預測它可能對**急性淋巴性白血病 (Acute Lymphoblastic Leukemia)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個預測，僅屬模型推論。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 適用於治療患有特發性或遺傳性肺動脈高壓的成人病人（註：台灣現有許可證歸類為複方，無單方有效許可證，此處引用該許可證所載適應症） |
| 預測新適應症 | 急性淋巴性白血病 (Acute Lymphoblastic Leukemia) |
| TxGNN 預測分數 | 0.9978 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效單方 2／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Sotatercept 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Sotatercept-csrk 是一種重組活化素受體 IIA 型-Fc（ActRIIA-Fc）融合蛋白，為活化素訊號傳遞抑制劑，可與活化素 A 及其他 TGF- β 超家族配體結合。因此，sotatercept-csrk 可改善促增生（ActRIIA/Smad2/3 介導）與抗增生（BMPRII/Smad1/5/8 介導）訊號傳遞之間的平衡，從而調節血管增生。」英文原文："Sotatercept-csrk, a recombinant activin receptor type IIA-Fc (ActRIIA-Fc) fusion protein, is an activin signaling inhibitor that binds to activin A and other TGF- β superfamily ligands. As a result, sotatercept-csrk improves the balance between the pro-proliferative (ActRIIA/Smad2/3-mediated) and anti-proliferative (BMPRII/Smad1/5/8-mediated) signaling to modulate vascular proliferation."（[DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7)，版本日期 2026-09-21；查閱日期 2026-11-19）。根據已知資訊，Sotatercept 是活化素受體 IIA-Fc 融合蛋白，可捕捉活化素與生長分化因子 (GDF) 等配體。它在肺動脈高壓中的療效已獲核准，但與急性淋巴性白血病的發病機轉之間，目前沒有已確立的直接關聯。

這個預測的 TxGNN 分數很高，但沒有任何臨床或文獻證據佐證。活化素／TGF-β 家族訊號在腫瘤生物學中的角色因情境而異，只能視為推測性的假設，不足以支持實際應用。

另外，TxGNN 前 10 名預測還包括糖尿病視網膜病變（含重度非增殖性）、藥物引起的骨質疏鬆、糖尿病白內障、HER2 陽性乳癌，以及數種泌尿上皮癌亞型。這些預測同樣沒有臨床試驗或文獻佐證，其中部分（如泌尿上皮癌亞型）可能反映疾病本體論的相近性，而非生物學上的合理性。糖尿病視網膜病變與骨質疏鬆在機轉上略為合理，但仍屬推測。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-sotatercept-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Sotatercept 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07218029](https://clinicaltrials.gov/study/NCT07218029) | A Clinical Study of Sotatercept (MK-7962) in People With Pulmonary Arterial Hypertension (MK-7962-038) | Phase 3 | Active Not Recruiting | 815 | Kaohsiung Veteran General Hospital ( Site 3702) · National Cheng Kung University Hospital ( Site 3703) | 2021-05-12 – 2028-12-07 |
| [NCT04811092](https://clinicaltrials.gov/study/NCT04811092) | Study of Sotatercept in Newly Diagnosed Intermediate- and High-Risk PAH Participants (MK-7962-005/A011-13) | Phase 3 | Terminated | 321 | Kaohsiung Veterans General Hospital ( Site 3702) · China Medical University Hospital ( Site 3701) · National Cheng Kung University Hospital ( Site 3703) | 2022-03-18 – 2025-04-03 |
| [NCT06664801](https://clinicaltrials.gov/study/NCT06664801) | A Clinical Study of Sotatercept (MK-7962) in People With Pulmonary Arterial Hypertension (PAH) (MK-7962-024) | Phase 2 | Completed | 164 | Kaohsiung Veterans General Hospital ( Site 1503) · National Cheng Kung University Hospital ( Site 1501) · Taipei Veterans General Hospital ( Site 1502) | 2024-11-14 – 2025-11-20 |
| [NCT06925750](https://clinicaltrials.gov/study/NCT06925750) | A Clinical Study of Sotatercept (MK-7962) in People With Pulmonary Arterial Hypertension (MK-7962-031/LIGHTRAY EXTENSION) | Phase 2 | Active Not Recruiting | 130 | National Cheng Kung University Hospital ( Site 1501) · Taipei Veterans General Hospital ( Site 1502) | 2025-05-12 – 2028-06-16 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 4 筆，表上列出 4 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-sotatercept-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Sotatercept 的不重複許可證共 **2 張**：有效單方 2 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部罕菌疫輸字第000057號 | 穩納肺凍晶注射劑50毫克/毫升 | 凍晶注射劑 | 美商默沙東藥廠股份有限公司台灣分公司 | 2035/11/26 | 適用於治療患有特發性或遺傳性肺動脈高壓的成人病人。 |
| 衛部菌疫輸字第001309號 | 威納肺凍晶注射劑50毫克/毫升 | 凍晶注射劑 | 美商默沙東藥廠股份有限公司台灣分公司 | 2031/01/12 | 治療患有肺動脈高壓(PAH, WHO Group 1)的成人病人。 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-sotatercept-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Sotatercept 的資料共有 2 張許可證，其中現行有效 2 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 凍晶注射劑 | 2 |
| 許可證持有藥商 | 美商默沙東藥廠股份有限公司台灣分公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-sotatercept-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

另外，本報告所整理的資料顯示，Sotatercept 已知有微血管擴張與出血風險，若考慮用於視網膜相關疾病，需特別留意眼部安全性。藥物交互作用查詢無結果。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有任何臨床試驗或文獻支持，證據等級僅為 L5。
- 作用機轉資料缺乏，與急性淋巴性白血病之間也沒有已確立的生物學關聯。

**若要推進需要：**
- 補齊 DrugBank 的詳細作用機轉資料。
- 進行系統性文獻檢索，確認活化素／GDF 訊號與急性淋巴性白血病的前臨床證據。
- 若有前臨床證據，再設計細胞或動物模型驗證。
- 取得原廠仿單的警語、禁忌與交互作用資料，並評估在血液惡性腫瘤族群中的安全性。
- 其他較具機轉合理性的預測（如藥物引起的骨質疏鬆）可平行評估，優先度可能更高。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 快速總覽「許可證數 4 張」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Winrevair (sotatercept-csrk) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=21693ee2-cd23-4137-ac67-066bb3a4a9b7) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 4 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

