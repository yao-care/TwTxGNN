---
layout: default
title: Erdafitinib
parent: 僅模型預測 (L5)
nav_order: 100
evidence_level: L5
indication_count: 6
monitor_inn: "Erdafitinib"
predicted_indications: ["pulmonary hypertension", "kyphoscoliotic heart disease", "amenorrhea (disease)", "rheumatoid arthritis", "amyotrophic lateral sclerosis", "brachydactyly-syndactyly syndrome"]
last_modified_at: 2026-11-20
description: "Erdafitinib：預測新適應症為肺動脈高壓 (Pulmonary Hypertension)（證據等級 L5）。原適應症：局部晚期或轉移性泌尿道上皮癌（需帶有敏感性 FGFR3 基因變異，且先前全身性療法治療期間或之後惡化）"
---

# Erdafitinib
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

## Erdafitinib：從泌尿道上皮癌到肺動脈高壓
{: .text-alpha }

## 一句話總結

Erdafitinib（盼樂）是一種口服 FGFR 酪胺酸激酶抑制劑，原本用於治療帶有 FGFR3 基因變異的局部晚期或轉移性泌尿道上皮癌。
TxGNN 模型預測它可能對**肺動脈高壓 (Pulmonary Hypertension)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 局部晚期或轉移性泌尿道上皮癌（需帶有敏感性 FGFR3 基因變異，且先前全身性療法治療期間或之後惡化） |
| 預測新適應症 | 肺動脈高壓 (Pulmonary Hypertension) |
| TxGNN 預測分數 | 0.9938 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效單方 3／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

Erdafitinib 是 pan-FGFR 酪胺酸激酶抑制劑，可阻斷 FGFR 訊號傳遞。在原適應症中，它針對帶有 FGFR3 變異的泌尿道上皮癌細胞發揮作用。根據美國 FDA 核准的 Erdafitinib 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「根據體外試驗數據，erdafitinib是一種激酶抑制劑，可與FGFR1、FGFR2、FGFR3及FGFR4結合並抑制其酵素活性。在表現FGFR基因變異（包括點突變、擴增及融合）的細胞株中，erdafitinib抑制了FGFR磷酸化及訊號傳遞，並降低了細胞存活率。」英文原文："Erdafitinib is a kinase inhibitor that binds to and inhibits enzymatic activity of FGFR1, FGFR2, FGFR3 and FGFR4 based on in vitro data. Erdafitinib inhibited FGFR phosphorylation and signaling and decreased cell viability in cell lines expressing FGFR genetic alterations, including point mutations, amplifications, and fusions."（[DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee)，版本日期 2025-10-24；查閱日期 2026-11-19）。）

文獻上曾有人提出 FGF/FGFR 訊號與肺血管重塑有關，而血管重塑是肺動脈高壓的核心病理變化之一，這是此預測在機轉上唯一的合理連結。

不過，這個連結目前只是推測，沒有任何臨床證據。原適應症（癌症）與肺動脈高壓在疾病性質上差異很大，且抑制 FGFR 也可能帶來心血管與血管方面的安全疑慮，甚至可能與預期方向相反。此預測應視為待驗證的假說。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

（針對肺動脈高壓這項預測，沒有檢索到任何文獻。）

<!-- review:begin tw-lt-20261225-erdafitinib-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Erdafitinib 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03390504](https://clinicaltrials.gov/study/NCT03390504) | A Study of Erdafitinib Compared With Vinflunine or Docetaxel or Pembrolizumab in Participants With Advanced Urothelial Cancer and Selected Fibroblast… | Phase 3 | Active Not Recruiting | 629 | Kaohsiung Medical University Chung Ho Memorial Hospital · Chang Gung Medical Foundation · China Medical University Hospital 等 8 家 | 2018-03-23 – 2027-12-31 |
| [NCT04083976](https://clinicaltrials.gov/study/NCT04083976) | A Study of Erdafitinib in Participants With Advanced Solid Tumors and Fibroblast Growth Factor Receptor (FGFR) Gene Alterations | Phase 2 | Completed | 316 | Changhua Christian Hospital · Kaohsiung Medical University Chung Ho Memorial Hospital · E-Da Cancer Hospital 等 9 家 | 2019-11-20 – 2026-02-28 |
| [NCT02365597](https://clinicaltrials.gov/study/NCT02365597) | An Efficacy and Safety Study of Erdafitinib (JNJ-42756493) in Participants With Urothelial Cancer | Phase 2 | Active Not Recruiting | 239 | Taichung · Tainan · Taipei 等 1 家 | 2015-04-22 – 2027-12-31 |
| [NCT03473743](https://clinicaltrials.gov/study/NCT03473743) | A Study of Erdafitinib in Participants With Metastatic or Locally Advanced Urothelial Cancer | Phase 1/2 | Active Not Recruiting | 125 | Kaohsiung Medical University Chung Ho Memorial Hospital · Kaohsiung Chang Gung Memorial Hospital · China Medical University Hospital 等 3 家 | 2018-04-05 – 2026-12-31 |
| [NCT04172675](https://clinicaltrials.gov/study/NCT04172675) | A Study of Erdafitinib Versus Investigator Choice of Intravesical Chemotherapy in Participants Who Received Bacillus Calmette-Guérin (BCG) and Recurre… | Phase 2 | Completed | 107 | Kaohsiung Medical University Chung Ho Memorial Hospital · China Medical University Hospital · Taichung Veterans General Hospital 等 3 家 | 2020-02-28 – 2025-02-27 |
| [NCT02421185](https://clinicaltrials.gov/study/NCT02421185) | Study to Evaluate the Safety, Pharmacokinetics, and Pharmacodynamics of JNJ-42756493 (Erdafitinib) in Participants With Advanced Hepatocellular Carcin… | Phase 1/2 | Completed | 53 | Kaohsiung City · Tainan · Taipei | 2015-05-25 – 2019-05-16 |
| [NCT02699606](https://clinicaltrials.gov/study/NCT02699606) | A Study to Evaluate the Clinical Efficacy of JNJ-42756493 (Erdafitinib), A Pan-Fibroblast Growth Factor Receptor (FGFR) Tyrosine Kinase Inhibitor, In… | Phase 2 | Completed | 35 | Kaohsiung City · Tainan | 2016-07-08 – 2024-03-15 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 7 筆，表上列出 7 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-erdafitinib-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Erdafitinib 的不重複許可證共 **3 張**：有效單方 3 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第027912號 | 盼樂膜衣錠3毫克 | 膜衣錠 | 嬌生股份有限公司 | 2030/07/10 | 治療患有局部晚期或轉移性泌尿道上皮癌(mUC)的成人病人，並且符合以下條件： 1. 帶有敏感性 FGFR3基因變異，以及 2. 先前曾於使用至少一種全身性療法治療期間或治療後出現惡… |
| 衛部藥輸字第027913號 | 盼樂膜衣錠4毫克 | 膜衣錠 | 嬌生股份有限公司 | 2030/07/10 | 治療患有局部晚期或轉移性泌尿道上皮癌(mUC)的成人病人，並且符合以下條件： 1. 帶有敏感性 FGFR3基因變異，以及 2. 先前曾於使用至少一種全身性療法治療期間或治療後出現惡… |
| 衛部藥輸字第027914號 | 盼樂膜衣錠5毫克 | 膜衣錠 | 嬌生股份有限公司 | 2030/07/10 | 治療患有局部晚期或轉移性泌尿道上皮癌(mUC)的成人病人，並且符合以下條件： 1. 帶有敏感性 FGFR3基因變異，以及 2. 先前曾於使用至少一種全身性療法治療期間或治療後出現惡… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（FGFR 酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

<!-- review:begin tw-lf-20261225-erdafitinib-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Erdafitinib 的資料共有 3 張許可證，其中現行有效 3 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 3 |
| 許可證持有藥商 | 嬌生股份有限公司 | 3 |
| 單複方 | 單方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-erdafitinib-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共查得 112 筆交互作用，以下列出部分：
  - 嚴重（Major）：Cholecalciferol、Calcitriol、Calcifediol、Dexamethasone、Clarithromycin、Calcium Phosphate、Calcium acetate、Magnesium oxide、Magnesium sulfate、Magnesium chloride
  - 中度（Moderate）：Metformin、Loperamide、Saxagliptin、Linagliptin、Empagliflozin、Eliglustat、Naldemedine、Naloxegol、Prucalopride、Rifaximin

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 肺動脈高壓這項預測僅有模型分數（證據等級 L5），沒有臨床試驗與文獻，機轉連結也只是推測。
- FGFR 抑制可能帶來心血管與血管安全疑慮，在缺乏證據前不宜推進。

**若要推進需要：**
- 取得詳細的作用機轉資料（MOA），並釐清 FGFR 抑制在肺血管重塑中是有益還是有害
- 進行前臨床研究（如肺動脈高壓動物模型），評估療效與血管安全性
- 補充完整的安全性資料（警語、禁忌症），特別是心血管相關風險
- 評估與肺動脈高壓常用藥物併用時的交互作用

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Balversa (erdafitinib) prescribing information, Janssen Products LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2a8aa5c0-6c92-4566-8c45-e8f4d1fc20ee) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 7 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

