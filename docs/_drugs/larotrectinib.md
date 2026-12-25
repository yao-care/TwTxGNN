---
layout: default
title: Larotrectinib
parent: 僅模型預測 (L5)
nav_order: 162
evidence_level: L5
indication_count: 2
monitor_inn: "Larotrectinib"
predicted_indications: ["multiple endocrine neoplasia", "HER2 positive breast carcinoma"]
last_modified_at: 2026-11-20
description: "Larotrectinib：預測新適應症為多發性內分泌腫瘤 (Multiple Endocrine Neoplasia)（證據等級 L5）。原適應症：具 NTRK 基因融合的實體腫瘤（成人和兒童），須符合：無已知後天阻抗性突變、為轉移性或手術切除極可能造成嚴重病症…"
---

# Larotrectinib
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

## Larotrectinib：從 NTRK 基因融合實體腫瘤到多發性內分泌腫瘤
{: .text-alpha }

## 一句話總結

Larotrectinib 是選擇性 TRK（NTRK1/2/3）抑制劑，在台灣核准用於具 NTRK 基因融合的實體腫瘤成人與兒童病人。
TxGNN 模型預測它可能對**多發性內分泌腫瘤 (Multiple Endocrine Neoplasia, MEN)** 有效，
但目前僅有 **1 個泛腫瘤籃式臨床試驗**（與本適應症間接相關）和 **2 篇文獻**（皆為間接證據），屬於研究假說階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 具 NTRK 基因融合的實體腫瘤（成人和兒童），須符合：無已知後天阻抗性突變、為轉移性或手術切除極可能造成嚴重病症、無合適替代治療或治療後惡化 |
| 預測新適應症 | 多發性內分泌腫瘤 (Multiple Endocrine Neoplasia) |
| TxGNN 預測分數 | 0.9924 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效單方 3／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Larotrectinib 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Larotrectinib是原肌球蛋白受體激酶（TRK）TRKA、TRKB及TRKC的抑制劑。在一系列廣泛的純化酵素分析中，larotrectinib抑制TRKA、TRKB及TRKC的IC 50值介於5-11 nM之間。另有一種激酶TNK2在約高100倍的濃度下受到抑制。」英文原文："Larotrectinib is an inhibitor of the tropomyosin receptor kinases (TRK), TRKA, TRKB, and TRKC. In a broad panel of purified enzyme assays, larotrectinib inhibited TRKA, TRKB, and TRKC with IC 50 values between 5-11 nM. One other kinase TNK2 was inhibited at approximately 100-fold higher concentration."（[DailyMed: Vitrakvi (larotrectinib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c8ca614-58b2-4aa4-83d3-0387a8f782fd)，版本日期 2026-05-22；查閱日期 2026-11-19）。根據已知資訊，Larotrectinib 是選擇性 TRK 抑制劑，在 NTRK 融合陽性實體腫瘤中的療效已被確立。

多發性內分泌腫瘤主要由 RET 或 MEN1 基因異常驅動，與 TRK 訊號路徑並無直接關聯。因此，若 Larotrectinib 有任何益處，也屬間接性：例如用於罕見的 NTRK 融合陽性內分泌腫瘤，或作為 RET 抑制劑治療後的旁路路徑標靶。

提供的文獻中，一篇為晚期甲狀腺癌標靶治療的回顧，另一篇為 RET 抑制劑抗藥性機制的體外研究。兩者皆未直接測試 Larotrectinib 對多發性內分泌腫瘤的效果。這個預測目前較適合視為待驗證的研究問題。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02465060](https://clinicaltrials.gov/study/NCT02465060) | Phase 2 | 進行中（未招募） | 6452 | NCI-MATCH：依基因檢測結果分派治療的泛腫瘤籃式試驗，針對標準治療後惡化的晚期實體腫瘤、淋巴瘤或多發性骨髓瘤；並非針對 MEN 或 Larotrectinib，僅能支持機轉層面的合理性 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31322645](https://pubmed.ncbi.nlm.nih.gov/31322645/) | 2019 | Review | Endocrine Reviews | 回顧晚期甲狀腺癌的激酶抑制劑與標靶治療進展 |
| [38438731](https://pubmed.ncbi.nlm.nih.gov/38438731/) | 2024 | In vitro | NPJ Precision Oncology | 一名 RET 突變的轉移性甲狀腺髓質癌病人使用 selpercatinib 後，出現 RET 以外的替代致癌基因所致抗藥性 |

<!-- review:begin tw-lt-20261225-larotrectinib-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Larotrectinib 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02576431](https://clinicaltrials.gov/study/NCT02576431) | A Study to Test the Effect of the Drug Larotrectinib in Adults and Children With NTRK-fusion Positive Solid Tumors | Phase 2 | Completed | 215 | Tri-Service General Hospital | 2015-09-30 – 2025-09-29 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-larotrectinib-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Larotrectinib 的不重複許可證共 **3 張**：有效單方 3 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第027746號 | 維泰凱20毫克/毫升口服溶液 | 口服液劑 | 台灣拜耳股份有限公司 | 2029/12/03 | 適用於有NTRK 基因融合的實體腫瘤之成人和兒童病人，並應符合以下三項條件: 1、具NTRK基因融合且無已知的後天阻抗性突變(acquired resistance mutatio… |
| 衛部藥輸字第027747號 | 維泰凱 膠囊25毫克 | 膠囊劑 | 台灣拜耳股份有限公司 | 2029/12/03 | 適用於有NTRK 基因融合的實體腫瘤之成人和兒童病人，並應符合以下三項條件: 1、具NTRK基因融合且無已知的後天阻抗性突變(acquired resistance mutatio… |
| 衛部藥輸字第027748號 | 維泰凱 膠囊100毫克 | 膠囊劑 | 台灣拜耳股份有限公司 | 2029/12/03 | 適用於有NTRK 基因融合的實體腫瘤之成人和兒童病人，並應符合以下三項條件: 1、具NTRK基因融合且無已知的後天阻抗性突變(acquired resistance mutatio… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（TRK 激酶抑制劑） |

其他細胞毒性相關項目（骨髓抑制風險、致吐性、監測項目、處置防護）請參考原廠仿單的警語與注意事項。

<!-- review:begin tw-lf-20261225-larotrectinib-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Larotrectinib 的資料共有 3 張許可證，其中現行有效 3 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膠囊劑 | 2 |
| 劑型 | 口服液劑 | 1 |
| 許可證持有藥商 | 台灣拜耳股份有限公司 | 3 |
| 單複方 | 單方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-larotrectinib-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共收錄 427 筆交互作用。其中列為 **Major** 的有 Clarithromycin；多數為 **Moderate**，例如：
  - 皮質類固醇類：Hydrocortisone、Dexamethasone、Betamethasone、Triamcinolone、Budesonide
  - 腸胃用藥：Omeprazole、Cimetidine、Aprepitant、Cisapride
  - 其他：Pioglitazone、Saxagliptin、Naltrexone、Eliglustat、Dolasetron、Dronabinol、Clotrimazole

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- TxGNN 分數雖高（0.9924），但 Larotrectinib 作用於 TRK，而多發性內分泌腫瘤主要由 RET 或 MEN1 異常驅動，缺乏直接機轉連結。現有試驗為泛腫瘤籃式試驗，文獻也沒有針對 MEN 的 Larotrectinib 臨床資料，證據僅達 L4。
- Larotrectinib 已在台灣上市，但核准範圍僅限 NTRK 融合陽性實體腫瘤，本預測並不在範圍內。

**若要推進需要：**
- 確認 MEN 相關腫瘤（如甲狀腺髓質癌、胰臟神經內分泌腫瘤）中 NTRK 融合的實際發生率
- 評估 NTRK 融合陽性的內分泌腫瘤個案，是否已可透過現有適應症（NTRK 融合實體腫瘤）使用
- 補充詳細的作用機轉（MOA）資料
- 蒐集 Larotrectinib 用於 RET 抑制劑抗藥後旁路活化病人的臨床或轉譯研究證據
- 查閱原廠仿單，補齊警語與禁忌症資訊

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L4」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Vitrakvi (larotrectinib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=0c8ca614-58b2-4aa4-83d3-0387a8f782fd) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

