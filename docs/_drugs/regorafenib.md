---
layout: default
title: Regorafenib
parent: 高證據等級 (L1-L2)
nav_order: 241
evidence_level: L2
indication_count: 8
monitor_inn: "Regorafenib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "clear cell renal carcinoma", "renal cell carcinoma associated with neuroblastoma", "unclassified renal cell carcinoma", "renal cell carcinoma associated with Xp11.2 translocations/TFE3 gene fusions", "childhood kidney cell carcinoma", "vulva sarcoma"]
last_modified_at: 2026-11-20
description: "Regorafenib：預測新適應症為脂肪肉瘤 (Liposarcoma)（證據等級 L2）。原適應症：大腸直腸癌（轉移性，曾接受含 fluoropyrimidine、oxaliplatin、irinotecan 之化療及抗 VEGF 等療法）"
---

# Regorafenib
{: .fs-9 }

證據等級: **L2** | 預測適應症: **8** 個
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

## Regorafenib：從大腸直腸癌到脂肪肉瘤
{: .text-alpha }

## 一句話總結

Regorafenib 是一種口服多標靶激酶抑制劑，原本用於治療轉移性大腸直腸癌、腸胃道間質腫瘤與肝細胞癌。
TxGNN 模型預測它可能對**脂肪肉瘤 (Liposarcoma)** 有效，目前有 **1 個臨床試驗**和 **9 篇文獻**可供參考。
不過，已完成的隨機分派試驗結果**並不支持**在脂肪肉瘤常規使用。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 大腸直腸癌（轉移性，曾接受含 fluoropyrimidine、oxaliplatin、irinotecan 之化療及抗 VEGF 等療法）；腸胃道間質腫瘤；肝細胞癌（曾接受 sorafenib 治療者） |
| 預測新適應症 | 脂肪肉瘤 (Liposarcoma) |
| TxGNN 預測分數 | 0.9976 |
| 證據等級 | L2 |
| 台灣上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效單方 1／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Regorafenib 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Regorafenib 為一種小分子抑制劑，可抑制多種膜結合型及細胞內激酶，此等激酶參與正常細胞功能，以及致癌作用、腫瘤血管新生、轉移及腫瘤免疫等病理過程。在體外生化或細胞試驗中，regorafenib 或其主要人體活性代謝物 M-2 及 M-5，於臨床上已達到的 regorafenib 濃度下，可抑制 RET、VEGFR1、VEGFR2、VEGFR3、KIT、PDGFR-alpha、PDGFR-beta、FGFR1、FGFR2、TIE2、DDR2、TrkA、Eph2A、RAF-1、BRAF、BRAF V600E、SAPK2、PTK5、Abl 及 CSF1R 的活性。」英文原文："Regorafenib is a small molecule inhibitor of multiple membrane-bound and intracellular kinases involved in normal cellular functions and in pathologic processes such as oncogenesis, tumor angiogenesis, metastasis and tumor immunity. In in vitro biochemical or cellular assays, regorafenib or its major human active metabolites M-2 and M-5 inhibited the activity of RET, VEGFR1, VEGFR2, VEGFR3, KIT, PDGFR-alpha, PDGFR-beta, FGFR1, FGFR2, TIE2, DDR2, TrkA, Eph2A, RAF-1, BRAF, BRAF V600E, SAPK2, PTK5, Abl and CSF1R at concentrations of regorafenib that have been achieved clinically."（[DailyMed: Stivarga (regorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=824f19c9-0546-4a8a-8d8f-c4055c04f7c7)，版本日期 2026-02-09；查閱日期 2026-11-19）。根據已知文獻，Regorafenib 是口服雙芳基尿素類多標靶激酶抑制劑，作用標的包括血管新生相關激酶（VEGFR1-3、TIE2）、基質相關激酶（PDGFR-β、FGFR）及致癌激酶（KIT、RET、RAF）。

原適應症（大腸直腸癌、腸胃道間質腫瘤、肝細胞癌）皆為實體腫瘤，且依賴血管新生與激酶訊號。軟組織肉瘤（含脂肪肉瘤）同樣與這些路徑有關，因此模型的預測在機轉上有其道理。

但需特別注意：REGOSARC 試驗顯示 Regorafenib 對平滑肌肉瘤、滑膜肉瘤等非脂肪細胞型肉瘤有效，**對脂肪肉瘤則未見明確效益**。SARC024 的脂肪肉瘤族群結果也不支持常規使用。因此，這個預測雖有機轉依據，臨床證據目前偏向負面或不確定。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02048371](https://clinicaltrials.gov/study/NCT02048371) | Phase 2 | 完成 | 131 | SARC024：評估口服 Regorafenib 用於特定肉瘤亞型（含脂肪肉瘤族群） |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [32701199](https://pubmed.ncbi.nlm.nih.gov/32701199/) | 2020 | RCT | The Oncologist | SARC024 脂肪肉瘤族群的隨機、雙盲、安慰劑對照 Phase 2 試驗；結果不支持在此族群常規使用 Regorafenib |
| [27751846](https://pubmed.ncbi.nlm.nih.gov/27751846/) | 2016 | RCT | Lancet Oncology | REGOSARC：Regorafenib 用於曾接受 anthracycline 治療的轉移性軟組織肉瘤的 Phase 2 試驗 |
| [29902612](https://pubmed.ncbi.nlm.nih.gov/29902612/) | 2018 | RCT | Eur J Cancer | REGOSARC 更新分析：對平滑肌肉瘤、滑膜肉瘤等非脂肪細胞型肉瘤有效，對脂肪肉瘤無效 |
| [28295221](https://pubmed.ncbi.nlm.nih.gov/28295221/) | 2017 | RCT | Cancer | REGOSARC 的生活品質調整無惡化存活（Q-TWiST）事後分析，針對非脂肪細胞型肉瘤 |
| [25884155](https://pubmed.ncbi.nlm.nih.gov/25884155/) | 2015 | RCT（試驗計畫書） | BMC Cancer | REGOSARC 試驗設計說明 |
| [29931504](https://pubmed.ncbi.nlm.nih.gov/29931504/) | 2018 | Review | Targeted Oncology | 回顧 Regorafenib 在肉瘤治療中的角色 |
| [40975452](https://pubmed.ncbi.nlm.nih.gov/40975452/) | 2025 | Review | Crit Rev Oncol Hematol | 晚期軟組織肉瘤第一線治療後的維持治療回顧 |
| [33290314](https://pubmed.ncbi.nlm.nih.gov/33290314/) | 2021 | Cohort | Anti-Cancer Drugs | 以 Anlotinib（另一種 TKI）治療高分化／去分化脂肪肉瘤的單中心回顧性研究 |
| [26266019](https://pubmed.ncbi.nlm.nih.gov/26266019/) | 2015 | Case series | Rare Tumors | Pazopanib 用於轉移性骨外尤文氏肉瘤；為 SARC024 增設尤文氏肉瘤組提供依據 |

<!-- review:begin tw-lt-20261225-regorafenib-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Regorafenib 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05425940](https://clinicaltrials.gov/study/NCT05425940) | Study of XL092 + Atezolizumab vs Regorafenib in Participants With Metastatic Colorectal Cancer | Phase 3 | Active Not Recruiting | 901 | Exelixis Clinical Site #119 · Exelixis Clinical Site #85 · Exelixis Clinical Site #107 等 3 家 | 2022-09-07 – 2027-01-31 |
| [NCT05328908](https://clinicaltrials.gov/study/NCT05328908) | A Study of Nivolumab-relatlimab Fixed-dose Combination Versus Regorafenib or TAS-102 in Participants With Later-lines of Metastatic Colorectal Cancer | Phase 3 | Terminated | 769 | Local Institution - 0128 · Local Institution - 0111 · Local Institution - 0076 等 2 家 | 2022-04-28 – 2025-07-14 |
| [NCT01774344](https://clinicaltrials.gov/study/NCT01774344) | Study of Regorafenib After Sorafenib in Patients With Hepatocellular Carcinoma | Phase 3 | Completed | 573 | Kaohsiung City · Taipei · Taoyuan | 2013-05-14 – 2019-07-05 |
| [NCT04776148](https://clinicaltrials.gov/study/NCT04776148) | Study of Lenvatinib (MK-7902/E7080) in Combination With Pembrolizumab (MK-3475) Versus Standard of Care in Participants With Metastatic Colorectal Can… | Phase 3 | Completed | 563 | China Medical University Hospital-Surgical Department ( Site 1903) · NATIONAL CHENG-KUNG UNI. HOSP. ( Site 1904) · National Taiwan University Hospital ( Site 1900) 等 2 家 | 2021-03-29 – 2024-09-27 |
| [NCT04879368](https://clinicaltrials.gov/study/NCT04879368) | RegoNivo vs Standard of Care Chemotherapy in AGOC | Phase 3 | Completed | 462 | Kaohsiung Medical University Chung-Ho Memorial Hospital · China Medical University Hospital (CMUH) · National Cheng Kung University Hospital 等 2 家 | 2021-05-05 – 2025-04-30 |
| [NCT05064059](https://clinicaltrials.gov/study/NCT05064059) | A Study of Coformulated Favezelimab/Pembrolizumab (MK-4280A) Versus Standard of Care in Subjects With Previously Treated Metastatic PD-L1 Positive Col… | Phase 3 | Completed | 441 | Chang Gung Medical Foundation - Kaohsiung ( Site 0956) · China Medical University Hospital ( Site 0953) · National Cheng Kung University Hospital ( Site 0955) 等 3 家 | 2021-11-10 – 2025-02-21 |
| [NCT02773524](https://clinicaltrials.gov/study/NCT02773524) | A Study of Regorafenib in Refractory Advanced Gastro-Oesophageal Cancer | Phase 3 | Unknown | 250 | Kaohsiung Medical University Chung-Ho Memorial Hospital · China Medical University Hospital · National Cheng Kung University Hospital 等 2 家 | 2016-11 – 2022-12 |
| [NCT01584830](https://clinicaltrials.gov/study/NCT01584830) | Asian Subjects With Metastatic Colorectal Cancer Treated With Regorafenib or Placebo After Failure of Standard Therapy | Phase 3 | Completed | 204 | Taipei · Taoyuan | 2012-04 – 2016-01 |
| [NCT05198934](https://clinicaltrials.gov/study/NCT05198934) | Sotorasib and Panitumumab Versus Investigator's Choice for Participants With Kirsten Rat Sarcoma (KRAS) p.G12C Mutation | Phase 3 | Completed | 160 | Kaohsiung Medical University Chung-Ho Memorial Hospital · National Cheng Kung University Hospital · National Taiwan University Hospital 等 2 家 | 2022-04-19 – 2026-04-14 |
| [NCT04777851](https://clinicaltrials.gov/study/NCT04777851) | Regorafenib-pembrolizumab vs. TACE/TARE in Intermediate Stage HCC Beyond Up-to-7 | Phase 3 | Terminated | 45 | National Taiwan University Hospital · Chang Gung Memorial Hospital - Linkou | 2023-10-11 – 2026-02-26 |
| [NCT04704154](https://clinicaltrials.gov/study/NCT04704154) | A Trial to Learn Whether Regorafenib in Combination With Nivolumab Can Improve Tumor Responses and How Safe it is for Participants With Solid Tumors | Phase 2 | Completed | 175 | Chi Mei Medical Center · China Medical University Hospital · Taipei Veterans General Hospital | 2021-02-03 – 2024-03-29 |
| [NCT03880877](https://clinicaltrials.gov/study/NCT03880877) | Regorafenib Plus FOLFIRI With Irinotecan Dose Escalated in Patients With Previously Treated Metastatic Colorectal Cancer | Phase 2 | Unknown | 153 | Chung-Ho Memorial Hospital, Kaohsiung Medical University: | 2019-02-26 – 2021-12-31 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 18 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-regorafenib-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Regorafenib 的不重複許可證共 **1 張**：有效單方 1 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（1 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第026168號 | 癌瑞格膜衣錠40毫克 | 膜衣錠 | 台灣拜耳股份有限公司 | 2028/10/11 | 大腸直腸癌：Regorafenib適用於治療先前曾接受下列療法的轉移性大腸直腸癌(mCRC)病人，療法包含fluoropyrimidine-, oxaliplatin- 和 iri… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（多標靶激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 文獻提及相關毒性包括肝毒性、手足皮膚反應、蛋白尿與高血壓，建議監測肝功能、血壓、尿蛋白及皮膚狀況；其他請參考原廠仿單 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

<!-- review:begin tw-lf-20261225-regorafenib-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Regorafenib 的資料共有 1 張許可證，其中現行有效 1 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 1 |
| 許可證持有藥商 | 台灣拜耳股份有限公司 | 1 |
| 單複方 | 單方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 1 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-regorafenib-1 -->

## 安全性考量

- **藥物交互作用**：已查得 213 筆交互作用紀錄，以下列出部分主要項目：
  - **嚴重 (Major)**：Acetylsalicylic acid、Deferasirox、Ibritumomab tiuxetan、Tositumomab、Abciximab、Alteplase、Antithrombin III human、Apixaban（多數涉及出血風險或抗凝血／血栓溶解作用，使用時需特別留意）
  - **中度 (Moderate)**：Dexamethasone、Clarithromycin、Naltrexone、Rosuvastatin、Cobicistat 等
  - **輕微 (Minor)**：Dapagliflozin、Naloxegol、Prucalopride

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 脂肪肉瘤族群已有隨機、雙盲、安慰劑對照的 Phase 2 試驗（SARC024、REGOSARC），結果顯示 Regorafenib 在此亞型缺乏明確效益，作者也指出不支持常規使用。TxGNN 分數雖高，但臨床證據不支持推進。
- 其他預測適應症（如腎細胞癌）證據較弱，且多為早期研究或僅有模型預測。

**若要推進需要：**
- 補充詳細的作用機轉資料（MOA），釐清脂肪肉瘤反應不佳的原因。
- 探討特定脂肪肉瘤亞型（如去分化型）或合併療法是否有訊號，須有新的臨床前或臨床資料支持。
- 若轉向其他預測適應症（如透明細胞腎細胞癌），需有更具針對性的臨床試驗，而非廣泛的多癌種試驗。
- 完整整理原廠仿單中的警語、禁忌症與特定族群的安全性監測計畫。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證字號寫成「衛部藥輸字第XXXXXX號」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Stivarga (regorafenib) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=824f19c9-0546-4a8a-8d8f-c4055c04f7c7) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 1 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

