---
layout: default
title: Rotigotine
parent: 僅模型預測 (L5)
nav_order: 249
evidence_level: L5
indication_count: 10
monitor_inn: "Rotigotine"
predicted_indications: ["attention deficit-hyperactivity disorder", "schizophrenia", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "faciodigitogenital syndrome", "congenital disorder of glycosylation with defective fucosylation", "retinal dystrophy with or without extraocular anomalies", "myopia X-linked", "atypical glycine encephalopathy", "Charcot-Marie-Tooth disease, demyelinating, type 1G", "myopia 26, X-linked, female-limited"]
last_modified_at: 2026-11-20
description: "Rotigotine：預測新適應症為注意力不足過動症 (Attention Deficit-Hyperactivity Disorder)（證據等級 L5）。原適應症：原發性帕金森氏症"
---

# Rotigotine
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

## Rotigotine：從原發性帕金森氏症到注意力不足過動症
{: .text-alpha }

## 一句話總結

Rotigotine 是一種經皮貼片劑型的多巴胺受體促效劑，原本用於治療原發性帕金森氏症。
TxGNN 模型預測它可能對**注意力不足過動症 (Attention Deficit-Hyperactivity Disorder, ADHD)** 有效，
但目前**沒有臨床試驗**，僅有 **3 篇間接相關文獻**（主要為不寧腿症候群回顧與受體機轉研究），證據屬於早期研究假說階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 原發性帕金森氏症 |
| 預測新適應症 | 注意力不足過動症 (Attention Deficit-Hyperactivity Disorder) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效單方 4／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Rotigotine 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Rotigotine 是一種非麥角類多巴胺促效劑。Rotigotine 治療帕金森氏症的確切作用機轉尚不明確，但一般認為與其刺激腦內尾狀核－殼核中多巴胺受體的能力有關。」英文原文："Rotigotine is a non-ergoline dopamine agonist. The precise mechanism of action of rotigotine as a treatment for Parkinson's disease is unknown, although it is thought to be related to its ability to stimulate dopamine receptors within the caudate-putamen in the brain."（[DailyMed: Neupro (rotigotine) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=939e28c5-f3a9-42c0-9a2d-8d471d82a6e0)，版本日期 2026-11-11；查閱日期 2026-11-19）。根據已知資訊，Rotigotine 是非麥角鹼類多巴胺促效劑，對 D1–D5 受體皆有作用，其中以 D3/D2 活性較為顯著，另有部分 5-HT1A 與 alpha2B 活性。

ADHD 的病理被認為與多巴胺及正腎上腺素調節失衡有關。文獻指出多巴胺 D4 受體基因多型性與 α2A 腎上腺素受體皆與 ADHD 相關，例如 guanfacine 即作用於 α2A 受體。因此，從機轉上看，Rotigotine 作用於多巴胺系統有其合理性。

但這一支持僅屬**間接**證據。所檢索到的文獻多與不寧腿症候群（一種相關但不同的疾病）有關，並非 Rotigotine 直接用於 ADHD 的研究；Rotigotine 對 D4 受體的作用也未見直接資料。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [18656214](https://pubmed.ncbi.nlm.nih.gov/18656214/) | 2008 | Review | Revue neurologique | 不寧腿症候群的回顧，描述其臨床特徵與盛行率（約 2–3%），與 ADHD 的關聯為間接 |
| [21476956](https://pubmed.ncbi.nlm.nih.gov/21476956/) | 2011 | Review | Current pharmaceutical design | 兒童不寧腿症候群的藥物選項回顧 |
| [34182128](https://pubmed.ncbi.nlm.nih.gov/34182128/) | 2021 | In vitro | Pharmacological research | α2A 腎上腺素受體與多巴胺 D4 受體多型性變異的異聚體化造成藥理與功能差異，對衝動控制障礙（含 ADHD）有啟示 |

<!-- review:begin tw-lt-20261225-rotigotine-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Rotigotine 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01711866](https://clinicaltrials.gov/study/NCT01711866) | A Phase 4, Open-label Study to Assess the Feasibility and Efficacy on Motor and Non-motor Symptoms of Switching From Pramipexole or Ropinirole to Roti… | Phase 4 | Completed | 87 | 301 · 304 · 305 | 2012-09 – 2013-03 |
| [NCT01723904](https://clinicaltrials.gov/study/NCT01723904) | A Phase 3b, Open-Label, Safety and Efficacy Study of Rotigotine as Add-On Therapy With Low Doses of Pramipexole or Ropinirole in Patients With Advance… | Phase 3 | Completed | 90 | 302 · 303 · 306 | 2012-10 – 2013-04 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 2 筆，表上列出 2 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-rotigotine-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Rotigotine 的不重複許可證共 **4 張**：有效單方 4 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（4 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第024933號 | 紐普洛穿皮貼片劑 2 毫克/ 24 小時 | 穿皮貼片劑 | 台灣優時比貿易有限公司 | 2028/12/09 | 原發性帕金森氏症。 |
| 衛署藥輸字第024934號 | 紐普洛穿皮貼片劑 4 毫克/ 24 小時 | 穿皮貼片劑 | 台灣優時比貿易有限公司 | 2028/12/09 | 原發性帕金森氏症。 |
| 衛署藥輸字第024935號 | 紐普洛穿皮貼片劑 6 毫克/ 24 小時 | 穿皮貼片劑 | 台灣優時比貿易有限公司 | 2028/12/09 | 原發性帕金森氏症。 |
| 衛署藥輸字第024936號 | 紐普洛穿皮貼片劑 8 毫克/ 24 小時 | 穿皮貼片劑 | 台灣優時比貿易有限公司 | 2028/12/09 | 原發性帕金森氏症。 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-rotigotine-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Rotigotine 的資料共有 4 張許可證，其中現行有效 4 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 穿皮貼片劑 | 4 |
| 許可證持有藥商 | 台灣優時比貿易有限公司 | 4 |
| 單複方 | 單方 | 4 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 4 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-rotigotine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自藥物與疾病關係資料，非仿單原文）：高血壓、多重系統萎縮症、姿勢性姿態心搏過速症候群、姿勢性低血壓、藥物誘發的運動困難。
- **藥物交互作用**：共查得 51 筆，目前列出者皆為中度等級，主要包括：
  - 鴉片類與止咳類：Morphine、Codeine、Opium、Difenoxin、Diphenoxylate、Dextromethorphan
  - 大麻素類：Dronabinol、Nabilone
  - 抗組織胺類：Promethazine、Chlorpheniramine、Cetirizine、Brompheniramine、Carbinoxamine、Clemastine、Azelastine（鼻用）
  - 其他：Metoclopramide、Sibutramine、乙醇、Ioflupane I-123

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測僅有模型分數與間接的機轉、文獻線索，沒有任何臨床試驗，證據停留在 L4。
- 主要文獻討論的是不寧腿症候群與受體層級的基礎研究，無法直接支持 Rotigotine 用於 ADHD；另外，知識圖譜提示的血壓相關禁忌（高血壓、姿勢性低血壓）也需在目標族群中審慎評估。

**若要推進需要：**
- 取得完整的作用機轉資料，特別是對 D4 與 α2 受體的親和性與活性。
- 進行前臨床或動物模型研究，驗證對 ADHD 相關行為的效果。
- 搜尋並評估 Rotigotine（或同類多巴胺促效劑）用於 ADHD 的臨床資料，包含兒童與青少年族群。
- 評估貼片劑型是否適用於 ADHD 的給藥情境，並確認適用族群的安全性與耐受性。
- 補齊原廠仿單的警語與禁忌資訊。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證數寫 12 張 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L4」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Neupro (rotigotine) prescribing information, UCB, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=939e28c5-f3a9-42c0-9a2d-8d471d82a6e0) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 4 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 2 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

