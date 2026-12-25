---
layout: default
title: Imatinib
parent: 僅模型預測 (L5)
nav_order: 143
evidence_level: L5
indication_count: 10
monitor_inn: "Imatinib"
predicted_indications: ["heart fibrosarcoma", "fibroblastic neoplasm", "conventional fibrosarcoma", "kidney fibrosarcoma", "low grade fibromyxoid sarcoma", "liposarcoma", "liver fibrosarcoma", "autosomal recessive familial Mediterranean fever", "ovarian myxoid liposarcoma", "familial rhabdoid tumor"]
last_modified_at: 2026-11-20
description: "Imatinib：預測新適應症為心臟纖維肉瘤 (Heart Fibrosarcoma)（證據等級 L5）。原適應症：治療急性轉化期、加速期或經 α-干擾素治療無效之慢性期慢性骨髓性白血病（CML）"
---

# Imatinib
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

## Imatinib：從慢性骨髓性白血病到心臟纖維肉瘤
{: .text-alpha }

## 一句話總結

Imatinib 是一種酪胺酸激酶抑制劑，原本用於慢性骨髓性白血病（CML）與惡性胃腸道基質瘤（GIST）。
TxGNN 模型預測它可能對**心臟纖維肉瘤 (Heart Fibrosarcoma)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇文獻**（為評論性文章），證據非常有限。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 治療急性轉化期、加速期或經 α-干擾素治療無效之慢性期慢性骨髓性白血病（CML）；無法手術切除或轉移的惡性胃腸道基質瘤（GIST）等 |
| 預測新適應症 | 心臟纖維肉瘤 (Heart Fibrosarcoma) |
| TxGNN 預測分數 | 0.9994 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 17 張／共 28 張） |
| 許可證數 | 28 張（有效單方 17／有效複方 0／已過期 3／已註銷 8） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Imatinib 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Imatinib mesylate是一種蛋白質酪胺酸激酶抑制劑，可抑制BCR-ABL酪胺酸激酶，此為CML中費城染色體異常所產生的持續活化異常酪胺酸激酶。Imatinib可抑制BCR-ABL陽性細胞株以及費城染色體陽性慢性骨髓性白血病之新鮮白血病細胞的增生，並誘導其凋亡。」英文原文："Imatinib mesylate is a protein-tyrosine kinase inhibitor that inhibits the BCR-ABL tyrosine kinase, the constitutive abnormal tyrosine kinase created by the Philadelphia chromosome abnormality in CML. Imatinib inhibits proliferation and induces apoptosis in BCR-ABL positive cell lines as well as fresh leukemic cells from Philadelphia chromosome positive chronic myeloid leukemia."（[DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b)，版本日期 2026-07-13；查閱日期 2026-11-19）。根據文獻與已知資訊，Imatinib 可抑制 PDGFR、KIT 與 BCR-ABL 酪胺酸激酶，並已在台灣核准用於帶有 PDGFR 基因重組的隆突性皮膚纖維肉瘤（DFSP）。

DFSP 與纖維肉瘤同屬纖維母細胞來源的肉瘤，這是模型預測的可能依據之一。不過，目前沒有證據顯示這個機轉可延伸到原發性心臟纖維肉瘤，預測主要仍來自 TxGNN 模型本身。

另外，排名較後的候選適應症（如纖維母細胞腫瘤、傳統纖維肉瘤）雖有 DFSP 相關文獻支持，但那些證據對應的是 DFSP，不是本報告聚焦的心臟纖維肉瘤。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [18623899](https://pubmed.ncbi.nlm.nih.gov/18623899/) | 2008 | Review | Prescrire International | 回顧 imatinib 新增適應症的證據，指出新適應症的證據並不夠堅實 |

此文獻僅為 imatinib 適應症擴增的總體評論，並未直接討論心臟纖維肉瘤。

<!-- review:begin tw-lt-20261225-imatinib-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Imatinib 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04877522](https://clinicaltrials.gov/study/NCT04877522) | Asciminib Roll-over Study | Phase 4 | Recruiting | 347 | Novartis Investigative Site | 2022-08-30 – 2030-08-30 |
| [NCT00471497](https://clinicaltrials.gov/study/NCT00471497) | A Study of Imatinib Versus Nilotinib in Adult Patients With Newly Diagnosed Philadelphia Chromosome Positive (Ph+) Chronic Myelogenous Leukemia in Chr… | Phase 3 | Completed | 846 | Novartis Investigative Site | 2007-07-31 – 2019-08-21 |
| [NCT07585266](https://clinicaltrials.gov/study/NCT07585266) | A Study to Investigate Velzatinib Compared With Imatinib in Adult Participants With Previously Untreated Metastatic and/or Unresectable Gastrointestin… | Phase 3 | Recruiting | 800 | GSK Investigational Site | 2026-07-27 – 2032-09-28 |
| [NCT00785785](https://clinicaltrials.gov/study/NCT00785785) | A Study of Nilotinib Versus Imatinib in GIST Patients | Phase 3 | Completed | 644 | Novartis Investigative Site | 2009-03 – 2014-10 |
| [NCT02130557](https://clinicaltrials.gov/study/NCT02130557) | A Multicenter Phase 3, Open-Label Study of Bosutinib Versus Imatinib in Adult Patients With Newly Diagnosed Chronic Phase Chronic Myelogenous Leukemia | Phase 3 | Completed | 536 | China Medical University Hospital · Chi-Mei Medical Center · Mackay Memorial Hospital 等 1 家 | 2014-07-15 – 2020-04-17 |
| [NCT00574873](https://clinicaltrials.gov/study/NCT00574873) | Compare Bosutinib To Imatinib In Subjects With Newly Diagnosed Chronic Phase Philadelphia Chromosome Positive CML | Phase 3 | Completed | 502 | Changhua Christian Hospital · National Taiwan University Hospital | 2008-02-05 – 2015-05-27 |
| [NCT04971226](https://clinicaltrials.gov/study/NCT04971226) | A Study of Oral Asciminib Versus Other TKIs in Adult Patients With Newly Diagnosed Ph+ CML-CP | Phase 3 | Active Not Recruiting | 405 | Novartis Investigative Site | 2021-10-06 – 2031-01-18 |
| [NCT01650805](https://clinicaltrials.gov/study/NCT01650805) | Ponatinib in Newly Diagnosed Chronic Myeloid Leukemia (CML) (EPIC) | Phase 3 | Terminated | 307 | Kaohsiung Chang Gung Memorial Hospital, Site #980 · China Medical University Hospital, Site #978 · National Taiwan University Hospital, Site #979 | 2012-06 – 2013-10 |
| [NCT03589326](https://clinicaltrials.gov/study/NCT03589326) | A Study of Ponatinib Versus Imatinib in Adults With Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 245 | Hualien Tzu Chi Hospital · China Medical University Hospital · National Cheng Kung University Hospital | 2018-10-04 – 2030-06-30 |
| [NCT00103844](https://clinicaltrials.gov/study/NCT00103844) | Dasatinib (BMS-354835) Versus Imatinib Mesylate in Subjects With Chronic Myeloid Leukemia | Phase 2 | Completed | 150 | Local Institution | 2005-02 – 2008-03 |
| [NCT01172548](https://clinicaltrials.gov/study/NCT01172548) | Safety and Efficacy Evaluation of Two Year Imatinib Treatment in Adjuvant Gastrointestinal Stromal Tumor (GIST) | Phase 2 | Completed | 132 | Novartis Investigative Site | 2008-08 – 2014-03 |
| [NCT03578367](https://clinicaltrials.gov/study/NCT03578367) | Study of Efficacy and Safety of Asciminib in Combination With Imatinib in Patients With Chronic Myeloid Leukemia in Chronic Phase (CML-CP) Who Have Be… | Phase 2 | Completed | 104 | Novartis Investigative Site | 2018-11-22 – 2025-02-26 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 15 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-imatinib-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Imatinib 的不重複許可證共 **28 張**：有效單方 17 張、有效複方 0 張、已過期 3 張（未註銷但有效日期早於資料集日期）、已註銷 8 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（17 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第057915號 | 利伏抗膜衣錠100毫克 | 膜衣錠 | 中國化學製藥股份有限公司新豐工廠 | 2028/04/26 | 治療正值急性轉化期(blast crisis)、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病(CML)患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛署藥輸字第024027號 | 基利克膜衣錠100毫克 | 膜衣錠 | 台灣諾華股份有限公司 | 2029/06/29 | 治療正值急性轉化期(BLAST CRISIS)、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病(CML)患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥製字第058242號 | "台耀"伊馬替尼 | 粉劑 | 台耀化學股份有限公司 | 2029/04/02 | 治療正值急性轉化期(BLAST CRISIS)、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病(CML)患者，治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥製字第058288號 | 癌微可膜衣錠100毫克 | 膜衣錠 | 台灣東洋藥品工業股份有限公司 | 2029/06/09 | 治療正值急性轉化期（BLAST CRISIS）、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病（CML）患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥製字第058763號 | 利伏抗膠囊100毫克 | 膠囊劑 | 中國化學製藥股份有限公司新豐工廠 | 2030/04/28 | 治療正值急性轉化期（blast crisis）、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病（CML）患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥製字第059272號 | 立悠克膠囊100毫克 | 膠囊劑 | 國邑藥品科技股份有限公司 | 2031/09/05 | 治療正值急性轉化期（BLAST CRISIS）、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病（CML）患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥製字第059680號 | "杏輝"杏利克膜衣錠100毫克 | 膜衣錠 | 杏輝藥品工業股份有限公司 | 2027/05/10 | 治療正值急性轉化期(BLAST CRISIS)、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病(CML)患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥輸字第026613號 | 艾亭寧膜衣錠100毫克 | 膜衣錠 | 美時化學製藥股份有限公司 | 2030/09/01 | 治療正值急性轉化期（BLAST CRISIS）、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病（CML）患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥輸字第026614號 | 艾亭寧膜衣錠400毫克 | 膜衣錠 | 美時化學製藥股份有限公司 | 2030/09/01 | 治療正值急性轉化期（BLAST CRISIS）、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病（CML）患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥輸字第027372號 | 安滅靈膜衣錠100毫克 | 膜衣錠 | 富富企業股份有限公司 | 2028/01/10 | 治療正值急性轉化期（blast crisis）、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病（CML）患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥輸字第027373號 | 安滅靈膜衣錠400毫克 | 膜衣錠 | 富富企業股份有限公司 | 2028/01/10 | 治療正值急性轉化期（blast crisis）、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病（CML）患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥輸字第027553號 | 甲磺酸伊馬替尼 | （粉） | 台灣荃新股份有限公司 | 2028/12/07 | 白血病用藥 |
| 衛部藥輸字第027650號 | 甲磺酸伊馬替尼 | 粉劑 | 百歐敏國際有限公司 | 2029/05/03 | 白血病用藥 |
| 衛部藥輸字第027972號 | 瑞迪采膜衣錠100毫克 | 膜衣錠 | 台灣瑞迪博士有限公司 | 2030/12/03 | 治療正值急性轉化期（BLAST CRISIS）、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病（CML）患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥輸字第027973號 | 瑞迪采膜衣錠400毫克 | 膜衣錠 | 台灣瑞迪博士有限公司 | 2030/12/03 | 治療正值急性轉化期（BLAST CRISIS）、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病（CML）患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥輸字第027993號 | 立滅伏膜衣錠100毫克 | 膜衣錠 | 毅有生技醫藥股份有限公司 | 2030/11/30 | 治療正值急性轉化期（BLAST CRISIS）、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病（CML）患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |
| 衛部藥輸字第029161號 | 護血寶膜衣錠100毫克 | 膜衣錠 | 意欣國際有限公司 | 2031/05/20 | 治療正值急性轉化期(BLAST CRISIS)、加速期或經ALPHA-干擾素治療無效之慢性期的慢性骨髓性白血病(CML)患者。治療成年人無法手術切除或轉移的惡性胃腸道基質瘤。用於治… |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（3 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛部藥輸字第028045號</td><td>甲磺酸伊馬替尼</td><td>Imatinib Mesylate</td><td>2026/03/15</td></tr><tr><td>衛部藥陸輸字第001009號</td><td>抑嘧啶挺命甲磺酸鹽</td><td>Imatinib Mesylate</td><td>2026/08/20</td></tr><tr><td>衛部藥陸輸字第001010號</td><td>抑嘧啶挺命甲磺酸鹽</td><td>Imatinib Mesilate</td><td>2026/08/20</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（8 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第023291號</td><td>基利克膠囊100毫克</td><td>IMATINIB MESYLATE</td><td>2021/05/07</td></tr><tr><td>衛署藥輸字第024026號</td><td>基利克膜衣錠400毫克</td><td>IMATINIB MESYLATE</td><td>2021/05/10</td></tr><tr><td>衛部藥輸字第026383號</td><td>維提歐膜衣錠100毫克</td><td>IMATINIB MESYLATE</td><td>2021/02/19</td></tr><tr><td>衛部藥輸字第027351號</td><td>伊麻提寧膜衣錠100毫克</td><td>IMATINIB MESYLATE</td><td>2025/04/28</td></tr><tr><td>衛部藥輸字第027352號</td><td>伊麻提寧膜衣錠400毫克</td><td>IMATINIB MESYLATE</td><td>2025/07/14</td></tr><tr><td>衛部藥輸字第027788號</td><td>瑞迪釆膠囊100毫克</td><td>IMATINIB MESYLATE</td><td>2026/06/09</td></tr><tr><td>衛部藥輸字第027910號</td><td>甲磺酸伊馬替尼</td><td>Imatinib Mesylate</td><td>2026/11/02</td></tr><tr><td>衛部藥輸字第028452號</td><td>癌滅靈膜衣錠100毫克</td><td>IMATINIB MESYLATE</td><td>2023/09/25</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項（一般建議包含血液學參數與肝腎功能） |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

<!-- review:begin tw-lf-20261225-imatinib-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Imatinib 的資料共有 28 張許可證，其中現行有效 17 張、已註銷 8 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 12 |
| 劑型 | 粉劑 | 2 |
| 劑型 | 膠囊劑 | 2 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 中國化學製藥股份有限公司新豐工廠 | 2 |
| 許可證持有藥商 | 美時化學製藥股份有限公司 | 2 |
| 許可證持有藥商 | 富富企業股份有限公司 | 2 |
| 許可證持有藥商 | 台灣瑞迪博士有限公司 | 2 |
| 許可證持有藥商 | 台灣諾華股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 8 種 | 8 |
| 單複方 | 單方 | 17 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 17 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-imatinib-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共記錄 675 筆交互作用。列出的主要項目包括：
  - 嚴重（Major）：Eliglustat、Naloxegol
  - 中度（Moderate）：Hydrocortisone、Dexamethasone、Clarithromycin、Cimetidine、Pioglitazone、Glimepiride、Morphine 等
- **知識圖譜標示的相關疾病風險**（非仿單內容，僅供參考）：高血壓、肝衰竭／肝病、腎臟病、血小板減少、嗜中性白血球低下、貧血、鬱血性心衰竭、肺水腫、心包膜積液等。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 心臟纖維肉瘤沒有任何臨床試驗，也沒有直接相關的研究，僅有模型預測與一篇評論，證據等級為 L5。
- 雖然 imatinib 對 PDGFR 驅動的 DFSP 已有核准，但這不足以直接支持原發性心臟纖維肉瘤。

**若要推進需要：**
- 確認心臟纖維肉瘤是否具有 PDGFR／KIT 相關的分子驅動（例如 COL1A1-PDGFB 融合）。
- 補充病例報告或前臨床資料，驗證 imatinib 對該腫瘤的作用。
- 取得詳細的作用機轉（MOA）資料。
- 若考慮臨床應用，建議先評估將研究方向轉向證據較多的相關肉瘤，如帶有 PDGFB 融合的纖維母細胞腫瘤，或納入籃式試驗（basket trial）設計。
- 完整安全性評估（心臟毒性、肝腎功能、藥物交互作用）。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Gleevec (imatinib mesylate) prescribing information, Novartis Pharmaceuticals Corporation](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=211ef2da-2868-4a77-8055-1cb2cd78e24b) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 17 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

