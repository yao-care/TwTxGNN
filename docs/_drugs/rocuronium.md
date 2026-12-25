---
layout: default
title: Rocuronium
parent: 僅模型預測 (L5)
nav_order: 247
evidence_level: L5
indication_count: 9
monitor_inn: "Rocuronium"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "cauda equina syndrome", "atrophoderma vermiculata", "ulerythema ophryogenesis", "obsolete neurogenic bladder (disease)", "irritable bowel syndrome", "sciatic neuropathy", "headache disorder"]
last_modified_at: 2026-11-20
description: "Rocuronium：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L5）。原適應症：全身麻醉的輔佐藥，以幫助支氣管內插管、提供手術需快速麻醉誘導時骨骼肌肉鬆弛狀態、加護病房中需插管及使用人工呼吸器時"
---

# Rocuronium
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

## Rocuronium：從全身麻醉輔助肌肉鬆弛到偏頭痛
{: .text-alpha }

## 一句話總結

Rocuronium 是一種非去極化型神經肌肉阻斷劑，原本用於全身麻醉時協助氣管內插管與骨骼肌鬆弛。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，
但目前僅有 **1 個無直接關聯的臨床試驗**，且**無直接支持療效的文獻**，證據僅停留在模型預測層級。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 全身麻醉的輔佐藥，以幫助支氣管內插管、提供手術需快速麻醉誘導時骨骼肌肉鬆弛狀態、加護病房中需插管及使用人工呼吸器時 |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 6 張／共 8 張） |
| 許可證數 | 8 張（有效單方 6／有效複方 0／已過期 2／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Rocuronium 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Rocuronium bromide注射劑是一種非去極化神經肌肉阻斷劑，依劑量不同，其起效時間為快速至中等，作用持續時間為中等。其作用機轉為在運動終板競爭膽鹼性受體。」英文原文："Rocuronium bromide injection is a nondepolarizing neuromuscular blocking agent with a rapid to intermediate onset depending on dose and intermediate duration. It acts by competing for cholinergic receptors at the motor end-plate."（[DailyMed: rocuronium bromide prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a18fce42-0f3d-4354-845e-57c37ac3a147)，版本日期 2026-10-01；查閱日期 2026-11-19）。根據已知資訊，Rocuronium 是競爭性菸鹼型乙醯膽鹼受體拮抗劑，作用於運動終板，使骨骼肌暫時麻痺，臨床上用於麻醉誘導與加護病房的插管、呼吸器使用情境。

偏頭痛的病理機轉主要涉及 CGRP、三叉神經血管系統活化與皮質擴散性抑制。Rocuronium 作用於周邊神經肌肉接合處，與上述路徑並無已知關聯。

因此，這個預測目前**缺乏機轉上的支持**，高分僅代表 TxGNN 模型（深度學習）的關聯推測，可能反映模型從相關疾病間學到的相似性，並非生物學證據，不應視為療效證據。排名前列的其他預測（如腦幹型偏頭痛、馬尾症候群、腸躁症、坐骨神經病變等）同樣沒有合理的機轉或臨床資料。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | 完成 | 3520 | 針對兒童常規使用之藥物進行藥動學研究；並未檢驗 rocuronium 對偏頭痛的療效，無療效證據 |

## 文獻證據

目前無針對偏頭痛的相關文獻。

（在較廣泛的「頭痛」預測項目下，檢索到的 2 篇文獻皆為病例系列，且頭痛是術後不良反應的背景，並非治療適應症，不具支持性。）

<!-- review:begin tw-lt-20261225-rocuronium-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Rocuronium 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02393664](https://clinicaltrials.gov/study/NCT02393664) | Effects of Nonintubated Versus Intubated General Anesthesia on Recovery After Thoracoscopic Lung Resection | Phase 2/3 | Unknown | 300 | National Taiwan University Hospital | 2015-03 – 2016-10 |
| [NCT05294523](https://clinicaltrials.gov/study/NCT05294523) | Rocuronium and Supramaximal Stimulation | N/A | Unknown | 300 | Taipei Medical University Hospital | 2021-12-20 – 2024-12-31 |
| [NCT01532466](https://clinicaltrials.gov/study/NCT01532466) | The Effect of Priming Intravenous Rocuronium on Fentanyl-Induced Coughing | N/A | Completed | 260 | Taichung Armed Forces General Hospital | 2011-03 – 2011-11 |
| [NCT06150001](https://clinicaltrials.gov/study/NCT06150001) | Reduction of Rocuronium-induced Injection Pain With Aspiration of Blood | N/A | Completed | 102 | ChangGung MH | 2023-12-01 – 2024-07-31 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 4 筆，表上列出 4 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-rocuronium-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Rocuronium 的不重複許可證共 **8 張**：有效單方 6 張、有效複方 0 張、已過期 2 張（未註銷但有效日期早於資料集日期）、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（6 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第052611號 | 肌麻注射劑 10 毫克/毫升 | 注射劑 | 歐舒邁克有限公司 | 2030/04/09 | 全身麻醉的輔佐藥，以幫助支氣管內插管、提供手術需快速麻醉誘導時骨骼肌肉鬆弛狀態、加護病房中需插管及使用人工呼吸器時。 |
| 衛署藥輸字第022140號 | 安心麻儂注射劑10毫克/毫升 | 注射劑 | 美商默沙東藥廠股份有限公司台灣分公司 | 2028/04/29 | 全身麻醉的輔佐藥，以幫助支氣管內插管、提供手術需快速麻醉誘導時骨骼肌肉鬆弛狀態，加護病房中需插管及使用人工呼吸器時。 |
| 衛部藥製字第058097號 | 若可麻注射劑10毫克/毫升 | 注射劑 | 健亞生物科技股份有限公司 | 2028/10/16 | 全身麻醉的輔佐藥，以幫助支氣管內插管、提供手術需快速麻醉誘導時骨骼肌肉鬆弛狀態，加護病房中需插管及使用人工呼吸器時。 |
| 衛部藥輸字第026336號 | "卡比"羅庫諾林注射液10毫克/毫升 | 注射劑 | 台灣費森尤斯卡比股份有限公司 | 2029/06/26 | 全身麻醉的輔佐藥，以幫助支氣管內插管、提供手術需快速麻醉誘導時骨骼肌肉鬆弛狀態，加護病房中須插管及使用人工呼吸器時。 |
| 衛部藥輸字第029021號 | 羅庫德姆注射劑10毫克/毫升 | 注射劑 | 美達特有限公司 | 2030/09/04 | 全身麻醉的輔佐藥，以幫助支氣管內插管、提供手術需快速麻醉誘導時骨骼肌肉鬆弛狀態、加護病房中需插管及使用人工呼吸器時。 |
| 衛部藥陸輸字第001282號 | 羅庫銨溴鹽 | （粉） | 漢旭股份有限公司 | 2031/06/02 | 骨骼肌鬆弛劑。 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（2 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛部藥輸字第027026號</td><td>橫樂肌安寧10毫克/毫升注射液</td><td>ROCURONIUM BROMIDE</td><td>2026/12/20</td></tr><tr><td>衛部藥輸字第027933號</td><td>羅庫溴銨</td><td>Rocuronium Bromide</td><td>2025/08/07</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-rocuronium-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Rocuronium 的資料共有 8 張許可證，其中現行有效 6 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 5 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 歐舒邁克有限公司 | 1 |
| 許可證持有藥商 | 美商默沙東藥廠股份有限公司台灣分公司 | 1 |
| 許可證持有藥商 | 健亞生物科技股份有限公司 | 1 |
| 許可證持有藥商 | 台灣費森尤斯卡比股份有限公司 | 1 |
| 許可證持有藥商 | 美達特有限公司 | 1 |
| 許可證持有藥商 | 其餘 1 種 | 1 |
| 單複方 | 單方 | 6 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 6 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-rocuronium-1 -->

## 安全性考量

- **藥物交互作用**：共查得 73 筆交互作用紀錄，其中較須注意的重大（Major）等級包括：
  - Paromomycin
  - Kanamycin
  - Neomycin
  
  中度（Moderate）等級包括多種胺基糖苷類／四環黴素類抗生素（如 Doxycycline、Tetracycline、Minocycline、Vancomycin）、皮質類固醇（Hydrocortisone、Dexamethasone、Prednisone 等）、鎂鹽（Magnesium sulfate、Magnesium chloride）、Amphotericin B、Mannitol 與 Metoclopramide。

其他警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9990），但沒有任何直接的臨床或文獻證據，且神經肌肉阻斷劑與偏頭痛病理機轉之間缺乏合理關聯，證據等級僅為 L5。
- 此藥為需在監測下由專業人員使用的注射型肌肉鬆弛劑，用於偏頭痛等非急重症情境，風險效益比不佳。

**若要推進需要：**
- 提出可驗證的機轉假說，並取得詳細作用機轉資料
- 進行前臨床研究，確認是否對偏頭痛相關路徑有任何作用
- 在有前臨床訊號之前，不建議啟動臨床試驗
- 取得完整的仿單警語與禁忌資料，以評估安全性

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 「原適應症」寫成 sugammadex 的適應症 | 報告重生後已無此錯誤（2026-10-15：新報告「原適應症」列為 rocuronium 許可證原文；原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 許可證數寫 20 張（計入 sugammadex） | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 許可證表全為 sugammadex | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: rocuronium bromide prescribing information, Baxter Healthcare Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a18fce42-0f3d-4354-845e-57c37ac3a147) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 6 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 4 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

