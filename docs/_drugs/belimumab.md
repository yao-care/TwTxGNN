---
layout: default
title: Belimumab
parent: 僅模型預測 (L5)
nav_order: 39
evidence_level: L5
indication_count: 6
monitor_inn: "Belimumab"
predicted_indications: ["primary release disorder of platelets", "pseudo-von Willebrand disease", "Glanzmann thrombasthenia", "fetal and neonatal alloimmune thrombocytopenia", "severe nonproliferative diabetic retinopathy", "autosomal dominant macrothrombocytopenia"]
last_modified_at: 2026-11-20
description: "Belimumab：預測新適應症為原發性血小板釋放障礙 (primary release disorder of platelets)（證據等級 L5）。原適應症：與標準治療併用，適用於在標準治療下仍存有高疾病活性（如同時符合 anti-dsDNA 陽性、低補體…"
---

# Belimumab
{: .fs-9 }

證據等級: **L5** | 預測適應症: **6** 個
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

## Belimumab：從全身性紅斑性狼瘡到原發性血小板釋放障礙
{: .text-alpha }

## 一句話總結

Belimumab（奔麗生）是一種 BLyS（BAFF）抑制劑，原本與標準治療併用於高疾病活性的自體免疫抗體陽性全身性紅斑性狼瘡（5 歲以上）及活動性狼瘡腎炎（成年）。
TxGNN 模型預測它可能對**原發性血小板釋放障礙 (primary release disorder of platelets)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 與標準治療併用，適用於在標準治療下仍存有高疾病活性（如同時符合 anti-dsDNA 陽性、低補體、SELENA SLEDAI≧8）的自體免疫抗體陽性全身性紅斑性狼瘡 5 歲以上病人；以及與標準治療併用，適用於活動性狼瘡腎炎的成年病人 |
| 預測新適應症 | 原發性血小板釋放障礙 (primary release disorder of platelets) |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效單方 1／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Belimumab 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「BENLYSTA 是一種 BLyS 專一性抑制劑，可阻斷可溶性 BLyS（一種 B 細胞存活因子）與其位於 B 細胞上之受體結合。BENLYSTA 並不直接與 B 細胞結合，而是藉由與 BLyS 結合，抑制 B 細胞（包括自體反應性 B 細胞）的存活，並減少 B 細胞分化為產生免疫球蛋白的漿細胞。」英文原文："BENLYSTA is a BLyS-specific inhibitor that blocks the binding of soluble BLyS, a B-cell survival factor, to its receptors on B cells. BENLYSTA does not bind B cells directly, but by binding BLyS, BENLYSTA inhibits the survival of B cells, including autoreactive B cells, and reduces the differentiation of B cells into immunoglobulin-producing plasma cells."（[DailyMed: Benlysta (belimumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2fa3c528-1777-4628-8a55-a69dae2381a3)，版本日期 2026-10-30；查閱日期 2026-11-19）。根據已知資訊，Belimumab 是一種抑制 BLyS（BAFF）的生物製劑，可降低 B 細胞存活與自體抗體產生，在自體免疫型疾病（如狼瘡）中的療效已被證實。

然而，原發性血小板釋放障礙是遺傳性的血小板功能缺陷，並非由 B 細胞自體免疫所驅動，與 Belimumab 的作用路徑之間沒有明確的機轉連結。因此這項預測目前只能視為模型輸出的假說，缺乏臨床或文獻佐證。

另外，其他預測結果（如 pseudo-von Willebrand 病、Glanzmann 血小板無力症、胎兒與新生兒同種免疫性血小板低下症、重度非增殖性糖尿病視網膜病變、體染色體顯性巨血小板低下症）同樣沒有實證支持。其中僅「胎兒與新生兒同種免疫性血小板低下症」在概念上與抗體生成有些關聯，但孕期使用的安全性疑慮使其仍停留在假說階段。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-belimumab-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Belimumab 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01705977](https://clinicaltrials.gov/study/NCT01705977) | Belimumab Assessment of Safety in SLE | Phase 4 | Completed | 4019 | GSK Investigational Site | 2012-11-27 – 2022-08-10 |
| [NCT00424476](https://clinicaltrials.gov/study/NCT00424476) | A Study of Belimumab in Subjects With Systemic Lupus Erythematosus (SLE) | Phase 3 | Completed | 865 | Buddhist Tzu Chi General Hospital, Dalin · Buddhist Tzu Chi General Hospital - Hualien · Chung-Ho Memorial Hospital, Kaohsiung Medical University 等 8 家 | 2007-05 – 2010-03 |
| [NCT01484496](https://clinicaltrials.gov/study/NCT01484496) | A Study of Belimumab Administered Subcutaneously in Subjects With Systemic Lupus Erythematosus (SLE) | Phase 3 | Completed | 839 | GSK Investigational Site | 2011-11-16 – 2015-10-01 |
| [NCT00712933](https://clinicaltrials.gov/study/NCT00712933) | A Continuation Trial for Subjects With Lupus That Completed Protocol HGS1006-C1056 or HGS1006-C1057 | Phase 3 | Completed | 738 | GSK Investigational Site | 2008-05-30 – 2016-12-09 |
| [NCT01639339](https://clinicaltrials.gov/study/NCT01639339) | Efficacy and Safety of Belimumab in Patients With Active Lupus Nephritis | Phase 3 | Completed | 448 | GSK Investigational Site | 2012-07-12 – 2020-03-12 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 5 筆，表上列出 5 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-belimumab-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Belimumab 的不重複許可證共 **1 張**：有效單方 1 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（1 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署菌疫輸字第000935號 | 奔麗生凍晶注射劑 | 凍晶注射劑 | 荷商葛蘭素史克藥廠股份有限公司台灣分公司 | 2027/11/06 | 1.與標準治療併用，適用於在標準治療下仍存有高疾病活性(如：同時符合anti-dsDNA陽性、低補體、SELENA SLEDAI≧8)的自體免疫抗體陽性的全身性紅斑性狼瘡5歲以上病… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-belimumab-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Belimumab 的資料共有 1 張許可證，其中現行有效 1 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 凍晶注射劑 | 1 |
| 許可證持有藥商 | 荷商葛蘭素史克藥廠股份有限公司台灣分公司 | 1 |
| 單複方 | 單方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 1 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-belimumab-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 69 筆潛在交互作用，主要包括：
  - **嚴重 (Major)**：Adalimumab、Baricitinib、Certolizumab pegol、卡介苗（BCG，活菌株）
  - **中度 (Moderate)**：Roflumilast、Azathioprine、Alemtuzumab、Anakinra、Canakinumab、Alefacept、破傷風類毒素疫苗、炭疽疫苗、腺病毒疫苗、霍亂活疫苗等
  - **輕微 (Minor)**：各種鋅鹽（醋酸鋅、葡萄糖酸鋅、硫酸鋅、氯化鋅）

  整體而言，與其他免疫抑制生物製劑／JAK 抑制劑併用，以及接種活性減毒疫苗，需特別留意。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 六個預測適應症皆無臨床試驗或文獻支持，證據等級僅為 L5，且排名第一的預測在機轉上缺乏合理連結。

**若要推進需要：**
- 補齊 Belimumab 的作用機轉資料，並重新評估其與血小板功能障礙的機轉關聯
- 進行系統性文獻與試驗檢索，確認是否有任何相關的前臨床或臨床證據
- 若後續考慮與抗體介導的血小板疾病（如同種免疫性血小板低下症）相關的方向，需先釐清孕期使用的安全性
- 在取得任何實證前，不建議進入臨床開發或適應症擴增評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-04 | 頁首證據等級 | 報告重生後已無此錯誤（2026-10-16：報告重生後頁首依新報告為 L5，此筆記的是舊版報告的重算；原為頁首等級依總覽表重算（原 L5→L3）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Benlysta (belimumab) prescribing information, GlaxoSmithKline LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2fa3c528-1777-4628-8a55-a69dae2381a3) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 1 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 5 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

