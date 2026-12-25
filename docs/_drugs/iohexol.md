---
layout: default
title: Iohexol
parent: 僅模型預測 (L5)
nav_order: 150
evidence_level: L5
indication_count: 2
monitor_inn: "Iohexol"
predicted_indications: ["insomnia (disease)", "anxiety"]
last_modified_at: 2026-11-20
description: "Iohexol：預測新適應症為失眠 (Insomnia)（證據等級 L5）。原適應症：脊椎造影、血管造影、電腦斷層掃描增強造影劑、泌尿道造影"
---

# Iohexol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Iohexol：從脊椎／血管／泌尿道造影到失眠（預測）
{: .text-alpha }

## 一句話總結

Iohexol 是一種非離子型含碘造影劑，原本用於脊椎造影、血管造影、電腦斷層掃描增強造影與泌尿道造影。
TxGNN 模型預測它可能對**失眠 (Insomnia)** 有效，但目前**沒有任何臨床試驗與文獻**支持，屬於純模型預測，機轉上也缺乏合理依據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 脊椎造影、血管造影、電腦斷層掃描增強造影劑、泌尿道造影 |
| 預測新適應症 | 失眠 (Insomnia) |
| TxGNN 預測分數 | 0.9987 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 4 張／共 18 張） |
| 許可證數 | 18 張（有效單方 2／有效複方 2／已註銷 14） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Iohexol 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「iohexol中的碘原子可衰減X射線，衰減程度與iohexol的濃度成正比。由於濃度隨時間變化，iohexol可提供隨時間變化的影像對比，有助於顯示身體結構。」英文原文："The iodine atoms in iohexol provide attenuation of X-rays in direct proportion to the concentration of iohexol. Since concentration changes over time, iohexol provides time-dependent image contrast which may assist in visualizing body structures."（[DailyMed: Omnipaque (iohexol) prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=508c42eb-f5e5-44f1-e063-6294a90a4d1f)，版本日期 2026-04-28；查閱日期 2026-11-19）。Iohexol 是惰性的非離子型碘造影劑，作用在於影像對比，並無已知的鎮靜或調節睡眠的藥理活性。

失眠屬於中樞神經與睡眠調節問題，與造影劑的診斷用途沒有明顯關聯。分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

其他排名較前的預測（焦慮）同樣缺乏機轉或臨床支持。文獻中 Iohexol 僅作為造影工具、腎絲球過濾率測量工具或過敏反應誘因出現，並非治療用途。因此，**本預測不建議視為合理的再利用方向**。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前沒有針對「失眠」的文獻。以下為次要預測（焦慮）下檢索到的文獻，僅供參考，內容皆非治療效益證據：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [8883531](https://pubmed.ncbi.nlm.nih.gov/8883531/) | 1996 | RCT | Academic Radiology | 比較 iodixanol 與 iohexol 用於肢體靜脈攝影的療效、安全性與注射不適感，與焦慮治療無關 |
| [2352635](https://pubmed.ncbi.nlm.nih.gov/2352635/) | 1990 | Cohort | Neuroradiology | 200 名腰椎脊髓造影患者的副作用分析，頭痛、噁心、頭暈及輕微精神症狀（含焦慮或憂鬱）較常見，屬不良反應而非療效 |
| [2125805](https://pubmed.ncbi.nlm.nih.gov/2125805/) | 1990 | Cohort | Acta Neurochirurgica | 腦血管攝影期間以經顱都卜勒監測雙側腦血流動力學，屬技術與生理觀察 |

<!-- review:begin tw-lt-20261225-iohexol-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Iohexol 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01839526](https://clinicaltrials.gov/study/NCT01839526) | A Study of Renal Function in Treatment-naïve, Young Male Patients With Fabry Disease | Phase 1 | Terminated | 39 | Investigational Site Number 158001 | 2013-05 – 2016-09 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-iohexol-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Iohexol 的不重複許可證共 **18 張**：有效單方 2 張、有效複方 2 張、已註銷 14 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第022865號 | 〝奇異愛爾蘭廠〞安你拍克 注射劑350毫克碘/公撮 | 注射劑 | 奇異亞洲醫療設備股份有限公司 | 2030/04/27 | 脊椎造影、血管造影、電腦斷層掃描增強造影劑、泌尿道造影。 |
| 衛署藥輸字第022866號 | "奇異愛爾蘭廠" 安你拍克 注射劑300毫克碘/公撮 | 注射劑 | 奇異亞洲醫療設備股份有限公司 | 2030/04/27 | 脊椎造影、血管造影、電腦斷層掃描增強造影劑、泌尿道造影。 |

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（2 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛署藥製字第044709號 | 威能碘注射液300公絲碘/公撮 | TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)、IOHEXOL | 注射劑 | 脊椎造影、血管造影、電腦斷層掃描增強造影劑、泌尿道造影。 |
| 衛署藥製字第044720號 | 威能碘注射液350公絲碘/公撮 | TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)、IOHEXOL | 注射劑 | 脊椎造影、血管造影、電腦斷層掃瞄增強造影劑、泌尿道造影。 |

<details><summary><strong>已註銷</strong>（14 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第014483號</td><td>安你拍克注射劑３００毫克碘/公撮</td><td>IOHEXOL (ANHYDROUS)</td><td>1995/02/28</td></tr><tr><td>衛署藥輸字第014484號</td><td>安你拍克注射劑３５０毫克碘/公撮</td><td>IOHEXOL</td><td>1995/02/28</td></tr><tr><td>衛署藥輸字第015944號</td><td>安你拍克注射劑１８０毫克碘/公撮</td><td>TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)、IOHEXOL</td><td>1995/02/28</td></tr><tr><td>衛署藥輸字第015975號</td><td>安你拍克注射劑２４０毫克碘/公撮</td><td>IOHEXOL、TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)</td><td>1995/02/28</td></tr><tr><td>衛署藥輸字第020621號</td><td>安你拍克注射劑１８０毫克碘/公撮</td><td>TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)、IOHEXOL</td><td>1997/08/19</td></tr><tr><td>衛署藥輸字第020622號</td><td>安你拍克注射劑２４０毫克碘/公撮</td><td>IOHEXOL、TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)</td><td>1997/08/19</td></tr><tr><td>衛署藥輸字第020740號</td><td>安你拍克注射劑３５０毫克碘/公撮</td><td>IOHEXOL</td><td>1997/08/19</td></tr><tr><td>衛署藥輸字第020741號</td><td>安你拍克注射劑３００毫克碘/公撮</td><td>TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)、IOHEXOL…</td><td>1997/08/19</td></tr><tr><td>衛署藥輸字第021651號</td><td>安你拍克注射劑２４０毫克碘／公撮</td><td>TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)、IOHEXOL</td><td>2013/12/31</td></tr><tr><td>衛署藥輸字第021652號</td><td>安你拍克注射劑３００毫克碘／公撮</td><td>IOHEXOL (ANHYDROUS)</td><td>2023/11/15</td></tr><tr><td>衛署藥輸字第021653號</td><td>安你拍克注射劑３５０毫克碘／公撮</td><td>IOHEXOL</td><td>2023/11/16</td></tr><tr><td>衛署藥輸字第021654號</td><td>安你拍克注射劑１８０毫克碘／公撮</td><td>IOHEXOL、TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)</td><td>2013/12/31</td></tr><tr><td>衛署藥輸字第023241號</td><td>"奇異愛爾蘭廠" 安你拍克 注射劑180毫克碘/公撮</td><td>IOHEXOL</td><td>2025/09/15</td></tr><tr><td>衛署藥輸字第023242號</td><td>"奇異愛爾蘭廠" 安你拍克 注射劑240毫克碘/公撮</td><td>IOHEXOL</td><td>2025/09/15</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-iohexol-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Iohexol 的資料共有 18 張許可證，其中現行有效 4 張、已註銷 14 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 4 |
| 許可證持有藥商 | 奇異亞洲醫療設備股份有限公司 | 2 |
| 許可證持有藥商 | 信東生技股份有限公司 | 2 |
| 單複方 | 單方 | 2 |
| 單複方 | 複方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 4 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-iohexol-1 -->

## 安全性考量

- **藥物交互作用**：共查得 325 筆交互作用紀錄，其中多筆為 Major 等級，例如：
  - Metformin
  - Hydrocortisone、Dexamethasone、Betamethasone、Triamcinolone 等皮質類固醇
  - Amphotericin B
  - Vancomycin、Kanamycin、Neomycin 等胺基糖苷／糖肽類抗生素
  - Levofloxacin
  - Bupropion
  - Morphine
  - Metoclopramide
  - Mesalazine、Balsalazide

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 失眠預測僅來自 TxGNN 模型分數，沒有任何臨床試驗或文獻，證據等級為 L5。
- Iohexol 是惰性造影劑，無已知中樞神經或睡眠調節作用，機轉上缺乏合理性。

**若要推進需要：**
- 提出可驗證的作用機轉假說，並補足 MOA 資料
- 完成前臨床或機轉研究，證明對睡眠調節有任何作用
- 評估造影劑給藥途徑與長期使用需求是否符合失眠治療情境
- 若無上述證據，建議不進一步投入資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Omnipaque (iohexol) prescribing information, Medical Purchasing Solutions, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=508c42eb-f5e5-44f1-e063-6294a90a4d1f) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 4 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

