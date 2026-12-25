---
layout: default
title: Diosmin
parent: 僅模型預測 (L5)
nav_order: 86
evidence_level: L5
indication_count: 1
monitor_inn: "Diosmin"
predicted_indications: ["amenorrhea (disease)"]
last_modified_at: 2026-11-20
description: "Diosmin：預測新適應症為閉經 (Amenorrhea)（證據等級 L5）。原適應症：協助改善慢性靜脈功能不全引起之局部腫脹或疼痛、痔瘡症狀之緩解"
---

# Diosmin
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

## Diosmin：從靜脈曲張與痔瘡到閉經
{: .text-alpha }

## 一句話總結

Diosmin 是一種靜脈活性類黃酮，原本用於改善慢性靜脈功能不全與痔瘡症狀。
TxGNN 模型預測它可能對**閉經 (Amenorrhea)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 協助改善慢性靜脈功能不全引起之局部腫脹或疼痛、痔瘡症狀之緩解 |
| 預測新適應症 | 閉經 (Amenorrhea) |
| TxGNN 預測分數 | 0.9942 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 8 張／共 10 張） |
| 許可證數 | 10 張（有效單方 8／有效複方 0／已註銷 2） |
| 建議決策 | Hold |

<!-- review:begin diosmin-amenorrhea-rereview-result-2026-10-03 -->

> **重審結果（2026-10-03）**：**撤回**（證據等級 L5 不變）。本筆重審的對象是 2026-10-03 版報告；當時唯一與本藥有關的理由「原適應症含機能性月經過多症」與台灣許可證不符，剩下的只是血管保護作用的理論推測。PubMed 與 ClinicalTrials.gov 都查無 diosmin 用於閉經的研究；最接近的人體資料是異常子宮出血：diosmin 合併 tranexamic acid 與 mefenamic acid 的隨機對照試驗中經血量與出血天數減少更多（[PMID 38029032](https://pubmed.ncbi.nlm.nih.gov/38029032/)），作用方向與閉經的需求相反；大鼠卵巢保護研究（[PMID 33802633](https://pubmed.ncbi.nlm.nih.gov/33802633/)）沒有評估月經，因此撤回。2026-10-15 重生的報告已改寫為「舊許可證曾核准機能性月經過多症，與閉經是不同病理」，L5、Hold，與重審結論一致。依據：[PubMed：To Study the Efficacy and Safety of Diosmin with Tranexamic Acid and Mefenamic Acid Versus only Tranexamic Acid and Mefenamic Acid in Medical Management of Abnormal Uterine Bleeding: A Randomized Controlled Trial（PMID 38029032）](https://pubmed.ncbi.nlm.nih.gov/38029032/)；[PubMed：Treatment of abnormal uterine bleeding with micronized flavonoids（PMID 15847886）](https://pubmed.ncbi.nlm.nih.gov/15847886/)；[ClinicalTrials.gov：Oral Tranexamic Acid Versus Diosmin for Treatment of Menorrhagia in Women Using Copper IUD（NCT02616731）](https://clinicaltrials.gov/study/NCT02616731)；[PubMed：Diosmin Mitigates Cyclophosphamide Induced Premature Ovarian Insufficiency in Rat Model（PMID 33802633）](https://pubmed.ncbi.nlm.nih.gov/33802633/)；[ClinicalTrials.gov：Evaluation of the Effects of Diosmin/Hespiridin Combination on the Clinical Outcomes in Patients With Polycystic Ovary Syndrome（NCT06083935）](https://clinicaltrials.gov/study/NCT06083935)。

<!-- review:end diosmin-amenorrhea-rereview-result-2026-10-03 -->

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Diosmin 作用機轉（非官方翻譯）：「不明」。英文原文："Unknown"（[ChEMBL CHEMBL231884 (diosmin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL231884)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Diosmin 是一種靜脈活性類黃酮，可改善靜脈張力與毛細血管抵抗力，在慢性靜脈功能不全與痔瘡中的使用已被認可。

台灣部分舊許可證曾核准「機能性月經過多症」，這是與月經相關的適應症。但月經過多與閉經是不同的病理狀態，目前沒有機轉資料能把 Diosmin 與閉經連結起來。

因此，這個預測目前僅建立在 TxGNN 模型分數（0.9942）上，合理性有限，需要進一步的機轉與臨床資料驗證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-diosmin-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Diosmin 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT06184438](https://clinicaltrials.gov/study/NCT06184438) | Randomized Control Trial of Micronized Purified Flavonoid Fraction for Post Operative Treatment in Anal Fistula Surgery | Phase 4 | Completed | 106 | Taipei Medical University Shuang-Ho Hospital | 2023-12-13 – 2025-03-31 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-diosmin-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Diosmin 的不重複許可證共 **10 張**：有效單方 8 張、有效複方 0 張、已註銷 2 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（8 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥製字第060902號 | 法迪朗膜衣錠500毫克 | 膜衣錠 | 法諾亞生技藥品股份有限公司 | 2031/06/10 | 協助改善慢性靜脈功能不全引起之局部腫脹或疼痛、痔瘡症狀之緩解。 |
| 衛部藥製字第061185號 | 迪歐明膜衣錠500毫克 | 膜衣錠 | 黃氏製藥股份有限公司 | 2027/12/01 | 協助改善慢性靜脈功能不全引起之局部腫脹或疼痛、痔瘡症狀之緩解。 |
| 衛部藥製字第061418號 | 淨脈舒膜衣錠500毫克 | 膜衣錠 | 易陞植物生技有限公司 | 2028/02/07 | 協助改善慢性靜脈功能不全引起之局部腫脹或疼痛、痔瘡症狀之緩解。 |
| 衛部藥製字第061424號 | 治昌優膜衣錠500毫克 | 膜衣錠 | 瑩碩生技醫藥股份有限公司 | 2028/03/01 | 協助改善慢性靜脈功能不全引起之局部腫脹或疼痛、痔瘡症狀之緩解。 |
| 衛部藥輸字第026665號 | 艾歐復隆膜衣錠500毫克 | 膜衣錠 | 美時化學製藥股份有限公司 | 2031/01/28 | 協助改善慢性靜脈功能不全引起之局部腫脹或疼痛、痔瘡症狀之緩解 。 |
| 衛部藥輸字第027992號 | 地奧司明 | （粉） | 宇直泰貿易股份有限公司 | 2030/11/18 | 協助改善慢性靜脈功能不全引起之局部腫脹或疼痛、痔瘡症狀之緩解 |
| 衛部藥陸輸字第001025號 | 香葉木素芸香糖苷 | （粉） | 東譽興業股份有限公司 | 2031/10/15 | 協助改善慢性靜脈功能不全引起之局部腫脹或疼痛、痔瘡症狀之緩解。 |
| 衛部藥陸輸字第001111號 | 香葉木苷 | （粉） | 誠品貿易股份有限公司 | 2028/07/14 | 靜脈曲張與痔瘡用藥。 |

<details><summary><strong>已註銷</strong>（2 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第006093號</td><td>狄歐斯民</td><td>DIOSMINE</td><td>1990/10/11</td></tr><tr><td>衛署藥輸字第010377號</td><td>達復朗糖衣錠</td><td>DIOSMINE RUTACEAE EXTRACT</td><td>1994/06/10</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-diosmin-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Diosmin 的資料共有 10 張許可證，其中現行有效 8 張、已註銷 2 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 5 |
| 劑型 | （粉） | 3 |
| 許可證持有藥商 | 法諾亞生技藥品股份有限公司 | 1 |
| 許可證持有藥商 | 黃氏製藥股份有限公司 | 1 |
| 許可證持有藥商 | 易陞植物生技有限公司 | 1 |
| 許可證持有藥商 | 瑩碩生技醫藥股份有限公司 | 1 |
| 許可證持有藥商 | 美時化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 3 種 | 3 |
| 單複方 | 單方 | 8 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 8 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-diosmin-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
預測僅來自模型分數，沒有臨床試驗、文獻或機轉資料支持，證據等級為 L5。
且 Diosmin 已知的月經相關用途（月經過多）與閉經病理不同，不宜直接推論。

<!-- review:begin diosmin-amenorrhea-premise-conclusion-2026-10-16 -->

> **查核加註（2026-10-16）**：台灣現行有效的 diosmin 許可證都不含月經相關適應症，「機能性月經過多症」只見於已註銷的許可證；減少經血量屬於臨床試驗證據（[PMID 38029032](https://pubmed.ncbi.nlm.nih.gov/38029032/)），不是核准用途。原文保留。依據：[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end diosmin-amenorrhea-premise-conclusion-2026-10-16 -->

**若要推進需要：**
- 補充 Diosmin 的作用機轉資料，並評估與閉經病理的關聯
- 進行文獻回顧，確認是否有任何月經或內分泌相關的研究
- 若機轉上有合理依據，再設計前臨床或探索性臨床研究
- 釐清閉經的具體類型（原發性或續發性），確認目標族群

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 法迪朗膜衣錠許可證效期 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 香葉木素芸香糖苷許可證效期 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 原適應症列入已註銷證的「機能性月經過多」 | 報告重生後已無此錯誤（2026-10-15：新報告「原適應症」列為有效許可證原文，未再列機能性月經過多；原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 閉經預測理由引用「機能性月經過多症」為原適應症 | 報告重生後已無此錯誤（2026-10-15：新報告改寫為「台灣部分舊許可證曾核准機能性月經過多症」，未再當作現行原適應症；原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 閉經預測標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 閉經預測重審結果 | 重審：撤回，證據等級 L5 不變（2026-10-16 修訂，前版保留於紀錄） | [PubMed：To Study the Efficacy and Safety of Diosmin with Tranexamic Acid and Mefenamic Acid Versus only Tranexamic Acid and Mefenamic Acid in Medical Management of Abnormal Uterine Bleeding: A Randomized Controlled Trial（PMID 38029032）](https://pubmed.ncbi.nlm.nih.gov/38029032/)；[PubMed：Treatment of abnormal uterine bleeding with micronized flavonoids（PMID 15847886）](https://pubmed.ncbi.nlm.nih.gov/15847886/)；[ClinicalTrials.gov：Oral Tranexamic Acid Versus Diosmin for Treatment of Menorrhagia in Women Using Copper IUD（NCT02616731）](https://clinicaltrials.gov/study/NCT02616731)；[PubMed：Diosmin Mitigates Cyclophosphamide Induced Premature Ovarian Insufficiency in Rat Model（PMID 33802633）](https://pubmed.ncbi.nlm.nih.gov/33802633/)；[ClinicalTrials.gov：Evaluation of the Effects of Diosmin/Hespiridin Combination on the Clinical Outcomes in Patients With Polycystic Ovary Syndrome（NCT06083935）](https://clinicaltrials.gov/study/NCT06083935) |
| 2026-10-16 | 結論稱月經過多為已知用途 | 加註 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL231884 (diosmin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL231884) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 8 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

