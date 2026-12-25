---
layout: default
title: Guselkumab
parent: 僅模型預測 (L5)
nav_order: 130
evidence_level: L5
indication_count: 8
last_modified_at: 2026-11-20
description: "Guselkumab：預測新適應症為藥物誘發性骨質疏鬆 (Drug-induced Osteoporosis)（證據等級 L5）。原適應症：對傳統或生物製劑治療反應不佳、失去反應或無法耐受的中度至重度活動性潰瘍性結腸炎與克隆氏症成人病人"
monitor_inn: "Guselkumab"
predicted_indications: ["drug-induced osteoporosis", "severe nonproliferative diabetic retinopathy", "diabetic retinopathy", "renal osteodystrophy", "congenital hypotrichosis with juvenile macular dystrophy", "primary release disorder of platelets", "Glanzmann thrombasthenia", "non-renal secondary hyperparathyroidism"]
---

# Guselkumab
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Guselkumab：從潰瘍性結腸炎／克隆氏症到藥物誘發性骨質疏鬆
{: .text-alpha }

## 一句話總結

Guselkumab（特諾雅）是一種 IL-23 p19 單株抗體，在台灣原本用於治療中至重度活動性潰瘍性結腸炎與克隆氏症，也用於乾癬等自體免疫疾病。
TxGNN 模型預測它可能對**藥物誘發性骨質疏鬆 (Drug-induced Osteoporosis)** 有效。
目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 對傳統或生物製劑治療反應不佳、失去反應或無法耐受的中度至重度活動性潰瘍性結腸炎與克隆氏症成人病人 |
| 預測新適應症 | 藥物誘發性骨質疏鬆 (Drug-induced Osteoporosis) |
| TxGNN 預測分數 | 0.9984 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效單方 2／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Guselkumab 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Guselkumab是一種人類單株IgG1λ抗體，可選擇性地與介白素23（IL-23）的p19次單元結合，並抑制其與IL-23受體的交互作用。IL-23是一種天然存在的細胞激素，參與正常的發炎及免疫反應。」英文原文："Guselkumab is a human monoclonal IgG1λ antibody that selectively binds to the p19 subunit of interleukin 23 (IL-23) and inhibits its interaction with the IL-23 receptor. IL-23 is a naturally occurring cytokine that is involved in normal inflammatory and immune responses."（[DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56)，版本日期 2026-10-20；查閱日期 2026-11-19）。就已知資訊，Guselkumab 會選擇性結合 IL-23 的 p19 次單位，阻斷 IL-23/Th17 發炎路徑，因此能治療乾癬、潰瘍性結腸炎、克隆氏症等免疫媒介疾病。

IL-23/IL-17 訊號可能影響破骨細胞生成，所以理論上可能與骨流失有關。不過這只是推測，並無臨床或文獻證據。

原適應症（發炎性腸道疾病、乾癬）屬於免疫發炎性疾病，與藥物誘發性骨質疏鬆在病因上差異大。後者主要由藥物（如類固醇）直接影響骨代謝所致，兩者的關聯性目前仍待驗證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-guselkumab-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Guselkumab 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04929210](https://clinicaltrials.gov/study/NCT04929210) | A Study of Guselkumab Administered Subcutaneously in Bio-naive Participants With Active Psoriatic Arthritis Axial Disease | Phase 4 | Active Not Recruiting | 411 | National Taiwan University Hospital · National Cheng Kung University Hospital · Linkou Chang Gung Memorial Hospital | 2021-08-30 – 2027-04-13 |
| [NCT03466411](https://clinicaltrials.gov/study/NCT03466411) | A Study of the Efficacy and Safety of Guselkumab in Participants With Moderately to Severely Active Crohn's Disease | Phase 2/3 | Active Not Recruiting | 1409 | Chang-Hua Christian Hospital · China Medical University Hospital · National Taiwan University Hospital 等 1 家 | 2018-04-13 – 2028-01-28 |
| [NCT04033445](https://clinicaltrials.gov/study/NCT04033445) | A Study of Guselkumab in Participants With Moderately to Severely Active Ulcerative Colitis | Phase 2/3 | Active Not Recruiting | 1064 | Chang-Hua Christian Hospital · Taichung Veterans General Hospital · National Taiwan University Hospital 等 1 家 | 2019-09-26 – 2027-07-16 |
| [NCT04882098](https://clinicaltrials.gov/study/NCT04882098) | A Study of Guselkumab in Participants With Active Psoriatic Arthritis | Phase 3 | Active Not Recruiting | 1054 | National Taiwan University Hospital 1 · Kaohsiung Veterans General Hospital · Chang Gung Medical Foundation 等 5 家 | 2021-06-17 – 2027-10-06 |
| [NCT02203032](https://clinicaltrials.gov/study/NCT02203032) | A Study of Guselkumab in Participants With Moderate to Severe Plaque-type Psoriasis and an Inadequate Response to Ustekinumab | Phase 3 | Completed | 872 | Taichung · Tainan · Taipei 等 1 家 | 2014-10-07 – 2016-05-24 |
| [NCT02207231](https://clinicaltrials.gov/study/NCT02207231) | A Study of Guselkumab in the Treatment of Participants With Moderate to Severe Plaque-Type Psoriasis | Phase 3 | Completed | 837 | Kaohsiung City · Taichung · Tainan 等 2 家 | 2014-11-26 – 2020-06-17 |
| [NCT03158285](https://clinicaltrials.gov/study/NCT03158285) | A Study Evaluating the Efficacy and Safety of Guselkumab Administered Subcutaneously in Participants With Active Psoriatic Arthritis | Phase 3 | Completed | 741 | Hualien Tzu Chi Hospital · Chang Gung Memorial Hospital Kaohsiung Branch · National Cheng Kung University Medical Center 等 2 家 | 2017-07-12 – 2020-11-10 |
| [NCT07577856](https://clinicaltrials.gov/study/NCT07577856) | A Study of JNJ-78934804 in Participants With Moderately to Severely Active Ulcerative Colitis | Phase 3 | Recruiting | 644 | Taichung Veterans General Hospital · National Cheng Kung University Hospital · National Taiwan University Hospital 等 2 家 | 2026-05-23 – 2030-10-16 |
| [NCT07577843](https://clinicaltrials.gov/study/NCT07577843) | A Study of JNJ-78934804 in Participants With Moderately to Severely Active Crohn's Disease | Phase 3 | Recruiting | 460 | National Cheng Kung University Hospital · National Taiwan University Hospital · Linkou Chang Gung Memorial Hospital 等 1 家 | 2026-05-22 – 2030-07-12 |
| [NCT05528510](https://clinicaltrials.gov/study/NCT05528510) | A Study of Guselkumab Therapy in Participants With Moderately to Severely Active Ulcerative Colitis | Phase 3 | Active Not Recruiting | 418 | China Medical University Hospital · Taichung Veterans General Hospital · National Taiwan University Hospital 等 1 家 | 2022-09-13 – 2028-10-06 |
| [NCT03162796](https://clinicaltrials.gov/study/NCT03162796) | A Study Evaluating the Efficacy and Safety of Guselkumab Administered Subcutaneously in Participants With Active Psoriatic Arthritis Including Those P… | Phase 3 | Completed | 383 | Hualien Tzu Chi Hospital · Kaohsiung Veterans General Hospital · Chang Gung Memorial Hospital Kaohsiung Branch 等 5 家 | 2017-08-24 – 2019-11-18 |
| [NCT05197049](https://clinicaltrials.gov/study/NCT05197049) | A Study of Guselkumab Subcutaneous Therapy in Participants With Moderately to Severely Active Crohn's Disease | Phase 3 | Active Not Recruiting | 350 | Kaohsiung Medical University Chung Ho Memorial Hospital · China Medical University Hospital · National Taiwan University Hospital, Division of Infectious Diseases 等 2 家 | 2022-01-19 – 2028-03-27 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 17 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-guselkumab-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Guselkumab 的不重複許可證共 **2 張**：有效單方 2 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部菌疫輸字第001077號 | 特諾雅注射液 | 預充填式注射劑 | 嬌生股份有限公司 | 2028/04/26 | 1.斑塊性乾癬：適用於治療適合接受全身性治療或光療法的中至重度斑塊性乾癬成人及體重至少40公斤的6歲以上兒童病人。 2.掌蹠膿皰症：適用於治療對傳統療法未能產生有效反應的中至重度掌… |
| 衛部菌疫輸字第001298號 | 特諾雅 靜脈注射液 200 毫克 | 注射液 | 嬌生股份有限公司 | 2030/10/17 | ●對傳統或生物製劑治療反應不佳、失去反應、或無法耐受的中度至重度活動性潰瘍性結腸炎(Ulcerative colitis)成人病人 ●對傳統或生物製劑治療反應不佳、失去反應、或無法… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-guselkumab-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Guselkumab 的資料共有 2 張許可證，其中現行有效 2 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 預充填式注射劑 | 1 |
| 劑型 | 注射液 | 1 |
| 許可證持有藥商 | 嬌生股份有限公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-guselkumab-1 -->

## 安全性考量

- **藥物交互作用**：已查得 136 筆交互作用紀錄，主要如下。
  - **嚴重 (Major)**：Adalimumab
  - **中度 (Moderate)**：Simvastatin、Warfarin、Apixaban、Rivaroxaban、Dicoumarol、Tacrolimus、Theophylline、Aminophylline、Roflumilast、Lidocaine、Fentanyl、Hydrocodone、Nifedipine、破傷風類毒素疫苗
  - **輕微 (Minor)**：各種鋅鹽類（硫酸鋅、醋酸鋅、葡萄糖酸鋅、氯化鋅）

其他警語與禁忌症請參考原廠仿單。使用前應依一般指引評估感染風險，並篩檢結核病。

## 結論與下一步

**決策：Hold**

**理由：**
- 這個預測只來自 TxGNN 模型（分數 0.9984），沒有任何臨床試驗或文獻佐證，證據等級為 L5。
- 機轉連結僅是推測，建議暫緩投入。

**若要推進需要：**
- 前臨床研究，例如驗證 IL-23 阻斷對破骨細胞與骨代謝的影響（動物模型或細胞實驗）。
- 回溯性真實世界資料，觀察使用 Guselkumab 的病人（尤其是長期使用類固醇者）骨密度或骨折風險的變化。
- 釐清 IL-23 路徑在藥物誘發性骨質疏鬆中的角色，並建立可驗證的假說。
- 詳細的作用機轉資料與長期骨骼安全性資料。

**補充說明：**同一模型的其他高分預測中，乾癬與潰瘍性結腸炎已是核准適應症（有 Phase 3 證據），不屬於真正的藥物再利用。其餘預測（如糖尿病視網膜病變、續發性腎性骨病變等）同樣僅有模型預測，無實際研究支持。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證數「8 張」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tremfya (guselkumab) prescribing information, Janssen Biotech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1e6dc9ae-1c4c-42d9-87aa-c315ecc51b56) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

