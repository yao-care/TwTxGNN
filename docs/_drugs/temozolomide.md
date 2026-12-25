---
layout: default
title: Temozolomide
parent: 僅模型預測 (L5)
nav_order: 267
evidence_level: L5
indication_count: 1
monitor_inn: "Temozolomide"
predicted_indications: ["cauda equina neoplasm"]
last_modified_at: 2026-11-20
description: "Temozolomide：預測新適應症為馬尾腫瘤 (Cauda Equina Neoplasm)（證據等級 L5）。原適應症：新診斷的多形神經膠母細胞瘤，與放射治療同步進行，然後作為輔助性治療"
---

# Temozolomide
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

## Temozolomide：從多形神經膠母細胞瘤到馬尾腫瘤
{: .text-alpha }

## 一句話總結

Temozolomide 是口服烷化劑，在台灣原本用於新診斷的多形神經膠母細胞瘤，以及標準治療後復發或惡化的惡性神經膠質瘤。
TxGNN 模型預測它可能對**馬尾腫瘤 (Cauda Equina Neoplasm)** 有效。
目前沒有相關臨床試驗登記，只有 **3 篇文獻**，其中僅 1 篇個案報告與此方向相關，證據相當有限。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 新診斷的多形神經膠母細胞瘤，與放射治療同步進行，然後作為輔助性治療；給予標準治療後復發性或惡化之惡性神經膠質瘤，例如多形神經膠母細胞瘤或退行性星狀細胞瘤 |
| 預測新適應症 | 馬尾腫瘤 (Cauda Equina Neoplasm) |
| TxGNN 預測分數 | 0.9930 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 11 張／共 21 張） |
| 許可證數 | 21 張（有效單方 11／有效複方 0／已註銷 10） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Temozolomide 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Temozolomide 本身並無直接活性，但在生理 pH 下會快速經非酵素性轉化為反應性化合物 5-(3-methyltriazen-1-yl)-imidazole-4-carboxamide（MTIC）。MTIC 的細胞毒性被認為主要源於 DNA 烷化作用，主要發生在鳥嘌呤的 O 6 及 N 7 位置，此作用會造成 DNA 雙股斷裂，並導致細胞程序性死亡。」英文原文："Temozolomide is not directly active but undergoes rapid nonenzymatic conversion at physiologic pH to the reactive compound 5-(3-methyltriazen-1-yl)-imidazole-4-carboxamide (MTIC). The cytotoxicity of MTIC is thought to be primarily due to DNA alkylation, mainly at the O 6 and N 7 positions of guanine, which causes DNA double strand breaks and results in programmed cell death."（[DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56)，版本日期 2026-02-20；查閱日期 2026-11-19）。就一般藥理知識，Temozolomide 是口服烷化劑，會使 DNA 甲基化（特別是 O6-鳥嘌呤），對分裂中的腫瘤細胞造成細胞毒性傷害。療效可能與腫瘤的 MGMT 表現有關。

原適應症是中樞神經系統的惡性神經膠質瘤，而馬尾腫瘤（例如脊髓黏液乳突型室管膜瘤）同樣位於神經軸，因此在機轉上有可能適用。

有一篇個案報告描述 Temozolomide 對復發性脊髓黏液乳突型室管膜瘤出現明顯療效。但這只是單一案例，屬間接且軼事性的證據。此疾病並非台灣核准的適應症，僅是 TxGNN 預測。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [29270703](https://pubmed.ncbi.nlm.nih.gov/29270703/) | 2018 | 個案報告（附文獻回顧） | European Spine Journal | Temozolomide 對多次復發並有腦脊髓液播散的脊髓黏液乳突型室管膜瘤顯示明顯療效 |
| [42760727](https://pubmed.ncbi.nlm.nih.gov/42760727/) | 2026 | 個案報告 | Medicine | 鼻腔 NUT 癌合併放射治療的多模式治療，反覆出現反應；與馬尾腫瘤無直接關聯 |
| [18706663](https://pubmed.ncbi.nlm.nih.gov/18706663/) | 2009 | 個案報告（附文獻回顧） | Neuro-Chirurgie | 腦橋膠質瘤兒童的非典型神經腦膜隱球菌症；與馬尾腫瘤無直接關聯 |

<!-- review:begin tw-lt-20261225-temozolomide-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Temozolomide 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01480479](https://clinicaltrials.gov/study/NCT01480479) | Phase III Study of Rindopepimut/GM-CSF in Patients With Newly Diagnosed Glioblastoma | Phase 3 | Completed | 745 | National Cheng Kung University Hospital · Kaohsiung Chang Gung Memorial Hospital · Chang Gung Memorial Hospital Linkou Branch 等 3 家 | 2011-11 – 2016-11 |
| [NCT02573324](https://clinicaltrials.gov/study/NCT02573324) | A Study of ABT-414 in Participants With Newly Diagnosed Glioblastoma (GBM) With Epidermal Growth Factor Receptor (EGFR) Amplification | Phase 3 | Completed | 691 | National Taiwan University Hospital /ID# 143940 · Taipei Veterans General Hosp /ID# 143955 · Linkou Chang Gung Memorial Hospital /ID# 143941 | 2015-01-04 – 2022-04-04 |
| [NCT04164199](https://clinicaltrials.gov/study/NCT04164199) | Study of Tislelizumab, Pamiparib, and Other Investigational Agents in Participants With Advanced Malignancies | Phase 3 | Completed | 404 | Chiayi Chang Gung Memorial Hospital · Linkou Chang Gung Memorial Hospital · Kaohsiung Chang Gung Memorial Hospital 等 4 家 | 2019-12-19 – 2026-05-23 |
| [NCT03008148](https://clinicaltrials.gov/study/NCT03008148) | Phase II/III Trial of CCRT With or Without JP001 for Newly Diagnosed GBM | Phase 2/3 | Unknown | 288 | Taipei Veterans General Hospital · Tri-Service General Hospital | 2018-10-11 – 2025-04 |
| [NCT00761280](https://clinicaltrials.gov/study/NCT00761280) | Efficacy and Safety of AP 12009 in Patients With Recurrent or Refractory Anaplastic Astrocytoma or Secondary Glioblastoma | Phase 3 | Terminated | 27 | China Medical University Hospital · Taichung Veterans General Hospital · Tri-Service General Hospital | 2008-12 – 2012-06 |
| [NCT03899155](https://clinicaltrials.gov/study/NCT03899155) | Pan Tumor Rollover Study | Phase 2 | Recruiting | 1500 | Taichung Veterans General Hospital · Local Institution - 0197 · Local Institution - 0412 等 1 家 | 2019-08-09 – 2029-08-25 |
| [NCT02343406](https://clinicaltrials.gov/study/NCT02343406) | Adult Study: ABT-414 Alone or ABT-414 Plus Temozolomide vs. Lomustine or Temozolomide for Recurrent Glioblastoma Pediatric Study: Evaluation of ABT-41… | Phase 2 | Completed | 266 | China Medical University Hosp /ID# 136976 · National Taiwan Univ Hosp /ID# 136975 · Taichung Veterans General Hosp /ID# 136977 等 2 家 | 2015-02-17 – 2019-06-24 |
| [NCT04587830](https://clinicaltrials.gov/study/NCT04587830) | ADI-PEG 20 Plus Radiotherapy and Temozolomide in Subjects With Glioblastoma Multiforme | Phase 2 | Active Not Recruiting | 100 | Chang Gung-Medical Foundation-Keelung (CGMF-KL) · Chang Gung Memorial Hospital, Linkou Branch · Chang Gung Medical Foundation-Kaohsiung 等 2 家 | 2020-09-14 – 2027-12-31 |
| [NCT06012695](https://clinicaltrials.gov/study/NCT06012695) | NBM-BMX Administered Orally to Patients With Solid Tumors or Newly Diagnosed Glioblastoma | Phase 1/2 | Recruiting | 79 | Kaohsiung Medical University Chung-Ho Memorial Hospital · Taichung Veterans General Hospital · Koo Foundation Sun Yat-Sen Cancer Center 等 1 家 | 2023-08-11 – 2029-09-30 |
| [NCT04566380](https://clinicaltrials.gov/study/NCT04566380) | ONO-4538 Phase II Rollover Study (ONO-4538-98) | Phase 2 | Recruiting | 70 | Taoyuan Clinical Site1 · Kaohsiung Clinical Site1 · Kaohsiung Clinical Site2 等 5 家 | 2020-09-10 – 2027-12-31 |
| [NCT00455286](https://clinicaltrials.gov/study/NCT00455286) | a Phase II Study in Primary Central Nervous System Lymphoma | Phase 2 | Unknown | 25 | Changhua Christian Hospital · China Medical University Hospital · National Cheng Kung University Hospital 等 1 家 | 2006-11 – 2011-11 |
| [NCT02133677](https://clinicaltrials.gov/study/NCT02133677) | A Phase II Multi-center Pilot Study of Concurrent Temozolomide and Whole Brain Irradiation in Lung Cancer and Breast Cancer Patients With Brain Metast… | Phase 2 | Unknown | 24 | Far Eastern Memorial Hospital | 2014-05 – 2016-05 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 14 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-temozolomide-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Temozolomide 的不重複許可證共 **21 張**：有效單方 11 張、有效複方 0 張、已註銷 10 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（11 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第055422號 | “台耀”妥莫挫若邁 | （粉） | 台耀化學股份有限公司 | 2030/10/22 | 抗腫瘤藥。 |
| 衛署藥製字第056316號 | 特莫斯膠囊 100 毫克 | 膠囊劑 | 美時化學製藥股份有限公司 | 2031/05/24 | 新診斷的多形神經膠母細胞瘤，與放射治療同步進行，然後作為輔助性治療。給予標準治療後復發性或惡化之惡性神經膠質瘤，例如多形神經膠母細胞瘤或退行性星狀細胞瘤。 |
| 衛署藥輸字第023323號 | 帝盟多膠囊２０毫克 | 膠囊劑 | 美商默沙東藥廠股份有限公司台灣分公司 | 2031/12/05 | 新診斷的多型性神經膠母細胞瘤，與放射線治療同步進行，然後作為輔助性治療。給予標準治療後復發性或惡化之惡性神經膠質瘤，例如多型神經膠母細胞瘤或退行性星狀細胞瘤。 |
| 衛署藥輸字第023324號 | 帝盟多膠囊１００毫克 | 膠囊劑 | 美商默沙東藥廠股份有限公司台灣分公司 | 2031/12/05 | --新診斷的多型性神經膠母細胞瘤，與放射線治療同步進行，然後作為輔助性治療。給予標準治療後復發性或惡化之惡性神經膠質瘤，例如多型神經膠母細胞瘤或退行性星狀細胞瘤。 |
| 衛署藥輸字第023325號 | 帝盟多膠囊２５０毫克 | 膠囊劑 | 美商默沙東藥廠股份有限公司台灣分公司 | 2031/12/05 | 新診斷的多型性神經膠母細胞瘤，與放射線治療同步進行，然後作為輔助性治療。給予標準治療後復發性或惡化之惡性神經膠質瘤，例如多型神經膠母細胞瘤或退行性星狀細胞瘤。 |
| 衛署藥輸字第025027號 | 帝盟多膠囊 140 毫克 | 膠囊劑 | 美商默沙東藥廠股份有限公司台灣分公司 | 2029/05/12 | --新診斷的多形神經膠母細胞瘤，與放射治療同步進行，然後作為輔助性治療。--給予標準治療後復發性或惡化之惡性神經膠質瘤，例如多形神經膠母細胞瘤或退行性星狀細胞瘤。 |
| 衛署藥輸字第025028號 | 帝盟多 膠囊 180 毫克 | 膠囊劑 | 美商默沙東藥廠股份有限公司台灣分公司 | 2029/05/12 | --新診斷的多形神經膠母細胞瘤，與放射治療同步進行，然後作為輔助性治療。--給予標準治療後復發性或惡化之惡性神經膠質瘤，例如多形神經膠母細胞瘤或退行性星狀細胞瘤。 |
| 衛部藥製字第058025號 | 特莫斯膠囊20毫克 | 膠囊劑 | 美時化學製藥股份有限公司 | 2028/07/29 | 新診斷的多形神經膠母細胞瘤，與放射治療同步進行，然後作為輔助性治療。給予標準治療後復發性或惡化之惡性神經膠質瘤，例如多形神經膠母細胞瘤或退行性星狀細胞瘤。 |
| 衛部藥製字第058193號 | 特莫斯膠囊250毫克 | 膠囊劑 | 美時化學製藥股份有限公司 | 2029/01/23 | 新診斷的多形神經膠母細胞瘤，與放射治療同步進行，然後作為輔助性治療。給予標準治療後復發性或惡化之惡性神經膠質瘤，例如多形神經膠母細胞瘤或退行性星狀細胞瘤。 |
| 衛部藥製字第058372號 | 特莫斯膠囊180毫克 | 膠囊劑 | 美時化學製藥股份有限公司 | 2029/08/25 | 新診斷的多形神經膠母細胞瘤，與放射治療同步進行，然後作為輔助性治療。給予標準治療後復發性或惡化之惡性神經膠質瘤，例如多形神經膠母細胞瘤或退行性星狀細胞瘤。 |
| 衛部藥製字第061462號 | 奧沃思特莫斯膠囊100毫克 | 膠囊劑 | 奧沃思醫藥生技有限公司 | 2028/05/25 | - 新診斷的多形神經膠母細胞瘤，與放射治療同步進行，然後作為輔助性治療。- 給予標準治療後復發性或惡化之惡性神經膠質瘤，例如多形神經膠母細胞瘤或退行性星狀細胞瘤。 |

<details><summary><strong>已註銷</strong>（10 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第023322號</td><td>帝盟多膠囊５毫克</td><td>TEMOZOLOMIDE</td><td>2015/01/05</td></tr><tr><td>衛署藥輸字第025238號</td><td>帝盟多凍晶注射劑</td><td>TEMOZOLOMIDE</td><td>2014/12/25</td></tr><tr><td>衛署藥輸字第025509號</td><td>泰莫柔膠囊20毫克</td><td>TEMOZOLOMIDE</td><td>2022/06/22</td></tr><tr><td>衛署藥輸字第025510號</td><td>泰莫柔膠囊250毫克</td><td>TEMOZOLOMIDE</td><td>2022/06/22</td></tr><tr><td>衛署藥輸字第025677號</td><td>泰莫柔膠囊5毫克</td><td>TEMOZOLOMIDE</td><td>2023/06/12</td></tr><tr><td>衛署藥輸字第025678號</td><td>泰莫柔膠囊100毫克</td><td>TEMOZOLOMIDE</td><td>2023/06/12</td></tr><tr><td>衛署藥輸字第025679號</td><td>泰莫柔膠囊180毫克</td><td>TEMOZOLOMIDE</td><td>2023/06/12</td></tr><tr><td>衛署藥輸字第025680號</td><td>泰莫柔膠囊140毫克</td><td>TEMOZOLOMIDE</td><td>2023/06/12</td></tr><tr><td>衛部藥輸字第028066號</td><td>定盟治膠囊100毫克</td><td>TEMOZOLOMIDE</td><td>2025/08/25</td></tr><tr><td>衛部藥輸字第028203號</td><td>定盟治膠囊20毫克</td><td>TEMOZOLOMIDE</td><td>2025/08/25</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（烷化劑） |
| 骨髓抑制風險 | 中至高。知識圖譜記錄的禁忌關聯包含血小板低下、嗜中性白血球低下、全血球低下、再生不良性貧血等血液相關疾病 |
| 致吐性分級 | 中度 |
| 監測項目 | CBC（含分類與血小板）、肝功能 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

其餘細節請參考原廠仿單的警語與注意事項。

<!-- review:begin tw-lf-20261225-temozolomide-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Temozolomide 的資料共有 21 張許可證，其中現行有效 11 張、已註銷 10 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膠囊劑 | 10 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 美商默沙東藥廠股份有限公司台灣分公司 | 5 |
| 許可證持有藥商 | 美時化學製藥股份有限公司 | 4 |
| 許可證持有藥商 | 台耀化學股份有限公司 | 1 |
| 許可證持有藥商 | 奧沃思醫藥生技有限公司 | 1 |
| 單複方 | 單方 | 11 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 11 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-temozolomide-1 -->

## 安全性考量

- **知識圖譜記錄的禁忌關聯（非仿單內容）**：肝衰竭、血小板低下、嗜中性白血球低下、顆粒球缺乏症、貧血、巨球性貧血、肺囊蟲症、全血球低下、淋巴球低下、骨髓增生異常症候群、再生不良性貧血。
- **藥物交互作用**：資料庫共記錄 320 筆。其中 Naltrexone 為中度，Levofloxacin 為輕度，其他多數（如 Pantoprazole、Omeprazole、Metformin、Morphine、Prednisone）等級未明。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何直接研究馬尾腫瘤的臨床試驗，文獻僅有 1 篇相關個案報告，因此證據等級為 L5，僅屬模型預測。
- 作用機轉資料缺漏，且藥物具骨髓抑制等顯著風險，目前不宜推進。

**若要推進需要：**
- 補齊詳細的作用機轉資料。
- 系統性蒐集 Temozolomide 用於馬尾區腫瘤（如黏液乳突型室管膜瘤）的病例系列或回溯性研究。
- 評估腫瘤 MGMT 狀態與療效的關聯。
- 研擬含血液學監測的安全性計畫，再考慮設計前瞻性試驗。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 台灣上市資訊表把 bevacizumab（艾法施）列為 temozolomide 製劑 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Temodar (temozolomide) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=046a9011-3911-4d3f-a15f-fbb56d5aad56) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 11 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

