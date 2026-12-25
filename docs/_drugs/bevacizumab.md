---
layout: default
title: Bevacizumab
parent: 僅模型預測 (L5)
nav_order: 45
evidence_level: L5
indication_count: 10
monitor_inn: "Bevacizumab"
predicted_indications: ["epiglottis neoplasm", "benign neoplasm of tongue", "tumor of testis and paratestis", "benign neoplasm of hypopharynx", "benign neoplasm of floor of mouth", "cervical neuroblastoma", "cystic neoplasm", "nasal cavity inverting papilloma", "mesenchymoma", "schwannoma of jugular foramen"]
last_modified_at: 2026-11-20
description: "Bevacizumab：預測新適應症為會厭腫瘤 (Epiglottis Neoplasm)（證據等級 L5）。原適應症：轉移性大腸直腸癌（mCRC）：與含 5-fluorouracil 的化學療法併用，作為第一線治療"
---

# Bevacizumab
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

## Bevacizumab：從轉移性大腸直腸癌到會厭腫瘤
{: .text-alpha }

## 一句話總結

Bevacizumab 是一種抗血管內皮生長因子（VEGF）的單株抗體，原本用於轉移性大腸直腸癌、乳癌、神經膠母細胞瘤、肺癌、卵巢癌與子宮頸癌等治療。
TxGNN 模型預測它可能對**會厭腫瘤 (Epiglottis Neoplasm)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持，證據僅來自模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 轉移性大腸直腸癌（mCRC）：與含 5-fluorouracil 的化學療法併用，作為第一線治療 |
| 預測新適應症 | 會厭腫瘤 (Epiglottis Neoplasm) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 5 張／共 8 張） |
| 許可證數 | 8 張（有效單方 5／有效複方 0／已註銷 3） |
| 建議決策 | Hold |

<!-- review:begin bevacizumab-epiglottis-rereview-result-2026-10-03 -->

> **重審結果（2026-10-03）**：**撤回**（證據等級 L5 不變）。本筆重審的對象是 2026-10-03 版報告；當時的主要理由「已核准用於頭頸部鱗癌」不成立，剩下的只是通用的抗血管新生機轉；查無會厭腫瘤的專屬研究。最接近的證據是頭頸部鱗癌（含喉癌）的第三期試驗：加上 bevacizumab 後整體存活沒有改善，3–5 級出血與治療相關死亡增加（[PMID 31618129](https://pubmed.ncbi.nlm.nih.gov/31618129/)，[NCT00588770](https://clinicaltrials.gov/study/NCT00588770)）；另一項第二期試驗也是毒性增加、療效沒有提升（[PMID 27177865](https://pubmed.ncbi.nlm.nih.gov/27177865/)），因此撤回此推論。2026-10-15 重生的報告已不再寫頭頸部鱗癌核准，證據等級 L5、決策 Hold，與重審結論一致；上述相近族群的反面證據新報告未提及。依據：[PubMed：Phase III Randomized Trial of Chemotherapy With or Without Bevacizumab in Patients With Recurrent or Metastatic Head and Neck Cancer（PMID 31618129）](https://pubmed.ncbi.nlm.nih.gov/31618129/)；[ClinicalTrials.gov：Chemotherapy With or Without Bevacizumab in Treating Patients With Recurrent or Metastatic Head and Neck Squamous Cell Carcinoma（NCT00588770）](https://clinicaltrials.gov/study/NCT00588770)；[PubMed：Phase II randomized trial of radiation therapy, cetuximab, and pemetrexed with or without bevacizumab in patients with locally advanced head and neck cancer（PMID 27177865）](https://pubmed.ncbi.nlm.nih.gov/27177865/)；[ClinicalTrials.gov：Testing the Use of Investigational Drugs Atezolizumab and/or Bevacizumab With or Without Standard Chemotherapy in the Second-Line Treatment of Advanced-Stage Head and Neck Cancers（NCT05063552）](https://clinicaltrials.gov/study/NCT05063552)。

<!-- review:end bevacizumab-epiglottis-rereview-result-2026-10-03 -->

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Bevacizumab 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Bevacizumab 產品會與 VEGF 結合，並阻止 VEGF 與其位於內皮細胞表面的受體（Flt-1 及 KDR）交互作用。在血管新生的體外模型中，VEGF 與其受體的交互作用會導致內皮細胞增生及新血管形成。」英文原文："Bevacizumab products bind VEGF and prevent the interaction of VEGF to its receptors (Flt-1 and KDR) on the surface of endothelial cells. The interaction of VEGF with its receptors leads to endothelial cell proliferation and new blood vessel formation in in vitro models of angiogenesis."（[DailyMed: Vegzelma (bevacizumab-adcd) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4cdcccda-7b9a-49d0-ac50-f4605a3c0ebe)，版本日期 2026-08-21；查閱日期 2026-11-19）。根據已知資訊，Bevacizumab 是中和 VEGF-A 的單株抗體，理論上可抑制腫瘤血管新生，進而限制腫瘤生長。

原適應症（大腸直腸癌、肺癌、卵巢癌等）都是依賴血管新生的實體腫瘤，而會厭腫瘤同屬頭頸部腫瘤。從機轉上看，抗血管新生策略有可能適用，但這只是一般性的推論。

需要注意：目前沒有針對會厭腫瘤的臨床或文獻證據，這項預測的合理性僅建立在 TxGNN 模型分數與通用的抗血管新生機轉上。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

目前無相關文獻。

---

<!-- review:begin tw-lt-20261225-bevacizumab-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Bevacizumab 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00451906](https://clinicaltrials.gov/study/NCT00451906) | A Study of Avastin (Bevacizumab) in Combination With Platinum-Containing Chemotherapy in Patients With Advanced or Recurrent Non-Squamous Cell Lung Ca… | Phase 4 | Completed | 2252 | Taichung · Tainan · Taipei 等 1 家 | 2006-08 – 2009-06 |
| [NCT02582970](https://clinicaltrials.gov/study/NCT02582970) | A Study of Bevacizumab (Avastin) in Combination With Chemotherapy in Participants With Metastatic Cancer of the Colon or Rectum | Phase 4 | Completed | 40 | Chai Yi · Kaohsiung City · Taichung 等 2 家 | 2005-05 – 2008-04 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Changhua Christian Hospital · Kaohsiung Medical University Chung · National Cheng Kung University 等 3 家 | 2008-04 – 2014-07 |
| [NCT00528567](https://clinicaltrials.gov/study/NCT00528567) | BEATRICE Study: A Study of Bevacizumab (Avastin) Adjuvant Therapy in Triple Negative Breast Cancer | Phase 3 | Completed | 2591 | Changhua · Kaohsiung City · Tainan 等 2 家 | 2007-12 – 2014-06 |
| [NCT00069095](https://clinicaltrials.gov/study/NCT00069095) | A Study of Capecitabine (Xeloda) and Bevacizumab as a First-line Therapy in Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 2035 | Kueishan · Taipei | 2003-07 – 2009-04 |
| [NCT00384176](https://clinicaltrials.gov/study/NCT00384176) | First Line Metastatic Colorectal Cancer Therapy in Combination With FOLFOX | Phase 2/3 | Completed | 1814 | Research Site | 2006-08-30 – 2015-08-19 |
| [NCT07213804](https://clinicaltrials.gov/study/NCT07213804) | A Three-Part Phase 3 Study of Sofetabart Mipitecan in Participants With Platinum-Resistant (Part A) and Platinum-Sensitive (Parts B and C) Ovarian Can… | Phase 3 | Recruiting | 1630 | Chang Gung Memorial Hospital at Kaohsiung · China Medical University Hospital · Taichung Veterans General Hospital 等 5 家 | 2025-10-22 – 2031-08 |
| [NCT03740165](https://clinicaltrials.gov/study/NCT03740165) | Study of Chemotherapy With Pembrolizumab (MK-3475) Followed by Maintenance With Olaparib (MK-7339) for the First-Line Treatment of Women With BRCA Non… | Phase 3 | Completed | 1367 | Changhua Christian Hospital ( Site 2507) · China Medical University Hospital ( Site 2506) · Taichung Veterans General Hospital ( Site 2510) 等 5 家 | 2018-12-18 – 2026-06-16 |
| [NCT00262067](https://clinicaltrials.gov/study/NCT00262067) | A Study Evaluating the Efficacy and Safety of Bevacizumab in Combination With Chemotherapy in Untreated Metastatic Breast Cancer (RIBBON 1) | Phase 3 | Unknown | 1237 | Tainan · Taoyuan | 2005-12 – 2013-12 |
| [NCT06921785](https://clinicaltrials.gov/study/NCT06921785) | Phase III Study of Rilvegostomig in Combination With Bevacizumab With or Without Tremelimumab as First-line Treatment of Hepatocellular Carcinoma | Phase 3 | Recruiting | 1220 | Research Site | 2025-05-06 – 2030-09-30 |
| [NCT02366143](https://clinicaltrials.gov/study/NCT02366143) | A Study of Atezolizumab in Combination With Carboplatin Plus (+) Paclitaxel With or Without Bevacizumab Compared With Carboplatin+Paclitaxel+Bevacizum… | Phase 3 | Completed | 1202 | Changhua Christian Hospital; Hematology-Oncology · Kaohsiung Medical University Hospital; Department of Urology · Chi Mei Medical Center Liou Ying Campus 等 7 家 | 2015-03-31 – 2020-12-07 |
| [NCT00257608](https://clinicaltrials.gov/study/NCT00257608) | A Study Comparing Bevacizumab Therapy With or Without Erlotinib for First-Line Treatment of Non-Small Cell Lung Cancer (ATLAS) | Phase 3 | Completed | 1145 | Taichung Veterans Gen Hosp · China Medical Univ Hosp · National Taiwan University | 2006-01 – 2014-11 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 120 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-bevacizumab-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Bevacizumab 的不重複許可證共 **8 張**：有效單方 5 張、有效複方 0 張、已註銷 3 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（5 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署菌疫輸字第000807號 | 癌思停 注射劑 | 注射劑 | 羅氏大藥廠股份有限公司 | 2030/05/24 | 1. 轉移性大腸直腸癌 (mCRC)： Avastin (bevacizumab) 與含有5-fluorouracil為基礎的化學療法合併使用，可以作為轉移性大腸或直腸癌病人的第一… |
| 衛部菌疫輸字第001117號 | 艾法施注射液 | 注射液劑 | 台灣安進藥品有限公司 | 2029/12/17 | 1.轉移性大腸直腸癌(mCRC)：(1)與含有5-fluorouracil為基礎的化學療法合併使用，可以作為轉移性大腸或直腸癌病人的第一線治療。(2)與含有5-fluorourac… |
| 衛部菌疫輸字第001156號 | 癌畢弭 注射劑 | 注射液劑 | 台灣生資科技股份有限公司 | 2031/06/29 | 一、轉移性大腸直腸癌 ( mCRC )： (1)與含有5-fluorouracil為基礎的化學療法合併使用，可以作為轉移性大腸或直腸癌病人的第一線治療。 (2)與含有5-fluor… |
| 衛部菌疫輸字第001185號 | 艾麥思注射劑 | 注射劑 | 美時化學製藥股份有限公司 | 2032/01/14 | 1. 轉移性大腸直腸癌 (mCRC)： (1) 與含有5-fluorouracil為基礎的化學療法合併使用，可以作為轉移性大腸或直腸癌病人的第一線治療。 (2) 與含有5-fluo… |
| 衛部菌疫輸字第001245號 | 衛癌瑪注射液 | 注射液劑 | 台灣賽特瑞恩有限公司 | 2029/01/09 | 轉移性大腸直腸癌(mCRC) 與含有5-fluorouracil為基礎的化學療法合併使用，可以作為轉移性大腸或直腸癌病人的第一線治療。 與含有5-fluorouracil/leuc… |

<details><summary><strong>已註銷</strong>（3 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署菌疫輸字第000874號</td><td>癌思停 注射劑 (瑞士廠)</td><td>BEVACIZUMAB</td><td>2017/08/04</td></tr><tr><td>衛部菌疫輸字第001146號</td><td>力癌停注射劑</td><td>BEVACIZUMAB</td><td>2025/07/23</td></tr><tr><td>衛部菌疫輸字第001193號</td><td>安備咨注射劑25毫克/毫升</td><td>BEVACIZUMAB</td><td>2024/03/21</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（抗 VEGF 單株抗體），非傳統細胞毒性藥物 |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

---

<!-- review:begin tw-lf-20261225-bevacizumab-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Bevacizumab 的資料共有 8 張許可證，其中現行有效 5 張、已註銷 3 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射液劑 | 3 |
| 劑型 | 注射劑 | 2 |
| 許可證持有藥商 | 羅氏大藥廠股份有限公司 | 1 |
| 許可證持有藥商 | 台灣安進藥品有限公司 | 1 |
| 許可證持有藥商 | 台灣生資科技股份有限公司 | 1 |
| 許可證持有藥商 | 美時化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 台灣賽特瑞恩有限公司 | 1 |
| 單複方 | 單方 | 5 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 5 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-bevacizumab-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共記錄 22 項交互作用。屬於**嚴重（Major）**等級者包括 Deferiprone、Samarium (153Sm) lexidronam、Panitumumab、Sunitinib、Thalidomide。其餘多為中度（Moderate），例如雙磷酸鹽類（Alendronic acid、Risedronic acid、Pamidronic acid 等）、Filgrastim、Pegfilgrastim、Sargramostim 等。

其他警語與禁忌症資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 會厭腫瘤的預測分數雖高（0.9990），但沒有任何臨床試驗或文獻支持，證據等級僅為 L5。
- 機轉資料也不完整，目前無法以證據支持進一步推進。

**若要推進需要：**
- 補充詳細的作用機轉（MOA）資料。
- 進行會厭及相關頭頸部腫瘤的文獻與臨床試驗系統性檢索。
- 釐清此預測疾病的實際臨床定義，以及與原適應症的關聯。
- 評估頭頸部癌前臨床與早期臨床資料，再決定是否設計探索性研究。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 預測理由「已核准用於頭頸部鱗狀細胞癌(HNSCC)的治療」 | 報告重生後已無此錯誤（2026-10-15：新報告未再寫 bevacizumab 已核准用於頭頸部鱗狀細胞癌；原為加註） | [DailyMed：AVASTIN（bevacizumab）美國仿單 §1 Indications and Usage](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=939b5d1f-9fb2-4499-80ef-0607aa6b114e)；[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 會厭腫瘤預測標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [DailyMed：AVASTIN（bevacizumab）美國仿單 §1 Indications and Usage](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=939b5d1f-9fb2-4499-80ef-0607aa6b114e)；[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 「Vegzelma (艾法施) - 信東」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 「ABEVMY - 三星生技」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 會厭腫瘤預測重審結果 | 重審：撤回，證據等級 L5 不變（2026-10-16 修訂，前版保留於紀錄） | [PubMed：Phase III Randomized Trial of Chemotherapy With or Without Bevacizumab in Patients With Recurrent or Metastatic Head and Neck Cancer（PMID 31618129）](https://pubmed.ncbi.nlm.nih.gov/31618129/)；[ClinicalTrials.gov：Chemotherapy With or Without Bevacizumab in Treating Patients With Recurrent or Metastatic Head and Neck Squamous Cell Carcinoma（NCT00588770）](https://clinicaltrials.gov/study/NCT00588770)；[PubMed：Phase II randomized trial of radiation therapy, cetuximab, and pemetrexed with or without bevacizumab in patients with locally advanced head and neck cancer（PMID 27177865）](https://pubmed.ncbi.nlm.nih.gov/27177865/)；[ClinicalTrials.gov：Testing the Use of Investigational Drugs Atezolizumab and/or Bevacizumab With or Without Standard Chemotherapy in the Second-Line Treatment of Advanced-Stage Head and Neck Cancers（NCT05063552）](https://clinicaltrials.gov/study/NCT05063552) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Vegzelma (bevacizumab-adcd) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4cdcccda-7b9a-49d0-ac50-f4605a3c0ebe) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 5 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

