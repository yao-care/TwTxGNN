---
layout: default
title: Atracurium Besylate
parent: 僅模型預測 (L5)
nav_order: 35
evidence_level: L5
indication_count: 10
monitor_inn: "Atracurium besylate"
predicted_indications: ["preeclampsia", "cauda equina syndrome", "blepharospasm", "migraine disorder", "obsolete neurogenic bladder (disease)", "thrombotic disease", "migraine with brainstem aura", "severe pre-eclampsia", "mild pre-eclampsia", "irritable bowel syndrome"]
last_modified_at: 2026-11-20
description: "Atracurium Besylate：預測新適應症為子癇前症 (Preeclampsia)（證據等級 L5）。原適應症：本藥乃一高選擇性及競爭性的非去極化神經肌肉阻斷劑。可作為手術全身麻醉或加護病房鎮靜的輔助劑、以鬆弛骨骼肌、幫助氣管插管與人工吸器的協調"
---

# Atracurium Besylate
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

## Atracurium besylate：從手術麻醉輔助（神經肌肉阻斷）到子癇前症
{: .text-alpha }

## 一句話總結

Atracurium besylate 是一種非去極化神經肌肉阻斷劑，原本用於全身麻醉與加護病房的骨骼肌鬆弛。
TxGNN 模型預測它可能對**子癇前症 (Preeclampsia)** 有效，但目前**沒有任何臨床試驗與文獻**支持，僅有模型預測分數。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 本藥乃一高選擇性及競爭性的非去極化神經肌肉阻斷劑。可作為手術全身麻醉或加護病房鎮靜的輔助劑、以鬆弛骨骼肌、幫助氣管插管與人工吸器的協調。（衛署藥製字第042879號許可證原文） |
| 預測新適應症 | 子癇前症 (Preeclampsia) |
| TxGNN 預測分數 | 0.9997 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 6 張） |
| 許可證數 | 6 張（有效單方 2／有效複方 0／已註銷 4） |
| 建議決策 | Hold |

<!-- review:begin atracurium-preeclampsia-rereview-result-2026-10-03 -->

> **重審結果（2026-10-03）**：**降級**（證據等級 L3→L5）。本筆重審的對象是 2026-10-03 版報告；當時把 L3 建立在「不釋放組織胺、血壓穩定」（與仿單不符）與三篇文獻上，但 [PMID 3778800](https://pubmed.ncbi.nlm.nih.gov/3778800/) 是麻醉經驗讀者來信、[PMID 9646009](https://pubmed.ncbi.nlm.nih.gov/9646009/) 是藥動學回顧、[PMID 18383970](https://pubmed.ncbi.nlm.nih.gov/18383970/) 用的是 cisatracurium，都沒有評估 atracurium 治療子癇前症；PubMed 與 ClinicalTrials.gov 也查無以子癇前症為適應症的研究，因此降為 L5。2026-10-15 重生的報告已不再引用這些理由與文獻，證據等級 L5、決策 Hold，與重審結論一致。依據：[PubMed：Use of atracurium in pre-eclamptic patients（PMID 3778800）](https://pubmed.ncbi.nlm.nih.gov/3778800/)；[PubMed：Clinical pharmacokinetics of neuromuscular relaxants in pregnancy（PMID 9646009）](https://pubmed.ncbi.nlm.nih.gov/9646009/)；[PubMed：[Remifentanil bolus for cesarean section in high-risk patients: study of 12 cases]（PMID 18383970）](https://pubmed.ncbi.nlm.nih.gov/18383970/)。

<!-- review:end atracurium-preeclampsia-rereview-result-2026-10-03 -->

<!-- review:begin atracurium-histamine-release-row-2026-10-16 -->

> **查核更正（2026-10-16）**：原寫「原適應症／高選擇性及競爭性的非去極化神經肌肉阻斷劑，可作為手術全身麻醉劑之輔助劑或加護病房使用，用以鬆弛骨骼肌，幫助氣管插管及與人工呼吸器的協調」。「高選擇性及競爭性的非去極化神經肌肉阻斷劑，可作為手術全身麻醉劑之輔助劑或加護病房使用」是 cisatracurium 許可證（如衛署藥輸字第022770號肌弛適注射液）的原文；atracurium 本身的有效許可證是衛署藥製字第042879號「健亞」健舒注射液與衛部藥輸字第029182號阿曲庫銨苯磺酸鹽原料藥（骨骼肌鬆弛劑），已改為健舒注射液適應症的逐字原文（含原文的「人工吸器」）。依據：[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end atracurium-histamine-release-row-2026-10-16 -->

## 為什麼這個預測合理？

根據美國 FDA 核准的 Atracurium Besylate 仿單（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Atracurium besylate 為一種非去極化骨骼肌鬆弛劑。非去極化藥物藉由與運動終板上的膽鹼性受體部位競爭性結合，拮抗乙醯膽鹼的神經傳導物質作用。」英文原文："Atracurium besylate is a nondepolarizing skeletal muscle relaxant. Nondepolarizing agents antagonize the neurotransmitter action of acetylcholine by binding competitively with cholinergic receptor sites on the motor end-plate."（[DailyMed: atracurium besylate prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=efe90ee2-fe9e-421f-9e54-2961085d3b12)，版本日期 2024-12-04；查閱日期 2026-11-19）。根據已知的藥理分類，Atracurium 是作用於神經肌肉接合處菸鹼型乙醯膽鹼受體的非去極化神經肌肉阻斷劑，主要用於麻醉時的骨骼肌鬆弛。

目前**沒有已知機轉**能把這類藥物與子癇前症的病理（胎盤與血管內皮功能異常）連結起來。肌肉鬆弛劑在子癇前症的相關性，僅限於分娩時的麻醉處置，並不是治療疾病本身。這項預測的分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據，缺乏藥理學或臨床支持，應謹慎看待。

其他排名較前的預測（如子癇前症亞型、馬尾症候群、眼瞼痙攣、偏頭痛、腸躁症等）同樣沒有任何臨床試驗或文獻佐證。其中眼瞼痙攣在機轉上較可想像（涉及不自主肌肉收縮），但全身性使用 atracurium 並不實際且不安全。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-atracurium_besylate-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Atracurium Besylate 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07807046](https://clinicaltrials.gov/study/NCT07807046) | TwichView-guided Atricurium Dose Adjustment Trial | N/A | Recruiting | 120 | Fu-Jen Catholic University Hospital | 2026-08-19 – 2028-07-31 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-atracurium_besylate-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Atracurium Besylate 的不重複許可證共 **6 張**：有效單方 2 張、有效複方 0 張、已註銷 4 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第042879號 | 〝健亞〞健舒注射液１０公絲/公撮（艾翠克瑞） | 注射劑 | 健亞生物科技股份有限公司 | 2029/04/02 | 本藥乃一高選擇性及競爭性的非去極化神經肌肉阻斷劑。可作為手術全身麻醉或加護病房鎮靜的輔助劑、以鬆弛骨骼肌、幫助氣管插管與人工吸器的協調。 |
| 衛部藥輸字第029182號 | 阿曲庫銨苯磺酸鹽 | （粉） | 宇直泰貿易股份有限公司 | 2031/06/04 | 骨骼肌鬆弛劑 |

<details><summary><strong>已註銷</strong>（4 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第013148號</td><td>妥開利注射劑</td><td>ATRACURIUM BESYLATE</td><td>2025/06/09</td></tr><tr><td>衛署藥輸字第022066號</td><td>爾促開利注射劑１０公絲／公撮〝岱比博〞</td><td>ATRACURIUM BESYLATE</td><td>2010/10/18</td></tr><tr><td>衛署藥輸字第023136號</td><td>亞庫凱林注射劑５０公絲/小瓶</td><td>ATRACURIUM BESYLATE</td><td>2013/01/03</td></tr><tr><td>衛署藥輸字第023147號</td><td>亞庫凱林注射劑１０公絲/公撮（多次劑量）</td><td>ATRACURIUM BESYLATE</td><td>2013/01/03</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-atracurium_besylate-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Atracurium Besylate 的資料共有 6 張許可證，其中現行有效 2 張、已註銷 4 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 1 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 健亞生物科技股份有限公司 | 1 |
| 許可證持有藥商 | 宇直泰貿易股份有限公司 | 1 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-atracurium_besylate-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型分數（證據等級 L5），沒有臨床試驗、文獻或可說明的作用機轉支持。
- 藥物的藥理作用（神經肌肉阻斷）與子癇前症的病理無明確關聯，且全身性神經肌肉阻斷劑需在具備呼吸支持的環境使用，風險高。

**若要推進需要：**
- 補齊作用機轉資料，並釐清是否存在任何可成立的機轉假說
- 進行系統性文獻檢索，確認是否有前臨床或臨床研究
- 在有可信機轉假說之前，不建議啟動臨床開發
- 若要探索其他預測適應症，可優先評估機轉較合理者，但仍須先確認給藥途徑與安全性是否可行

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 「不引起組織胺釋放相關的血壓波動」 | 報告重生後已無此錯誤（2026-10-15：新報告未再寫 atracurium 不引起組織胺釋放；原為加註） | [DailyMed：Atracurium Besylate Injection USP 仿單（Hospira），Clinical Pharmacology](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=de1c2dcd-295b-47ce-b7a1-a8be59939a54) |
| 2026-10-03 | 子癇前症預測標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [DailyMed：Atracurium Besylate Injection USP 仿單（Hospira），Clinical Pharmacology](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=de1c2dcd-295b-47ce-b7a1-a8be59939a54) |
| 2026-10-03 | 許可證表中三張是 cisatracurium 製劑 | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 子癇前症預測重審結果 | 重審：降級，證據等級 L3→L5（2026-10-16 修訂，前版保留於紀錄） | [PubMed：Use of atracurium in pre-eclamptic patients（PMID 3778800）](https://pubmed.ncbi.nlm.nih.gov/3778800/)；[PubMed：Clinical pharmacokinetics of neuromuscular relaxants in pregnancy（PMID 9646009）](https://pubmed.ncbi.nlm.nih.gov/9646009/)；[PubMed：[Remifentanil bolus for cesarean section in high-risk patients: study of 12 cases]（PMID 18383970）](https://pubmed.ncbi.nlm.nih.gov/18383970/) |
| 2026-10-16 | 原適應症取自 cisatracurium 許可證原文 | 更正（2026-10-16 修訂，前版保留於紀錄） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: atracurium besylate prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=efe90ee2-fe9e-421f-9e54-2961085d3b12) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

