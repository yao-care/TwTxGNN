---
layout: default
title: Dupilumab
parent: 僅模型預測 (L5)
nav_order: 95
evidence_level: L5
indication_count: 9
monitor_inn: "Dupilumab"
predicted_indications: ["bronchitis", "acne keloid", "exanthem (disease)", "neonatal dermatomyositis", "acrodermatitis chronica atrophicans", "amyopathic dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease", "hydroa vacciniforme, familial", "severe nonproliferative diabetic retinopathy"]
last_modified_at: 2026-11-20
description: "Dupilumab：預測新適應症為支氣管炎 (bronchitis)（證據等級 L5）。原適應症：1. 異位性皮膚炎：可用於治療患有中度至重度異位性皮膚炎且對局部處方治療控制不佳或不適合使用該療法的成人病人及6個月以上的兒童病人。可併用…"
---

# Dupilumab
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Dupilumab：IL-4Rα 單株抗體 → 支氣管炎 (bronchitis)
{: .text-alpha }

## 一句話總結

Dupilumab 是一種阻斷 IL-4 受體 α 次單位的單株抗體，可抑制 IL-4/IL-13 的第 2 型發炎訊號。
TxGNN 模型預測它可能對**支氣管炎 (bronchitis)** 有效。
目前有 **1 個相關臨床試驗**（針對相鄰疾病，並非支氣管炎本身）和 **11 篇文獻**，但沒有任何研究直接針對一般支氣管炎，證據屬於模型預測層級。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 1. 異位性皮膚炎：可用於治療患有中度至重度異位性皮膚炎且對局部處方治療控制不佳或不適合使用該療法的成人病人及6個月以上的兒童病人。可併用或不併用局部皮質類固醇治療。 ２.氣喘：可作為6歲以上患有嗜伊紅性白血球表現型或口服皮質類固醇依賴型之中度至重度氣喘病人，在已接受中劑量或高劑量吸入性皮質類固醇(ICS)及第2種控制藥物(如，LABA, LTRA, LAMA或methylxanthines)治療，或單獨接受高劑量ICS治療，仍有氣喘控制不佳現象時的附加維持治療(add-on maintenance therapy)。 ３.慢性鼻竇炎合併鼻息肉：可作為患有慢性鼻竇炎合併鼻息肉(CRSwNP)之 |
| 預測新適應症 | 支氣管炎 (bronchitis) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效單方 2／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Dupilumab 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Dupilumab是一種人類單株IgG4抗體，透過專一性結合IL-4與IL-13受體複合物共有的IL-4Rα次單元，抑制介白素-4（IL-4）及介白素-13（IL-13）的訊號傳遞。Dupilumab抑制經由第I型受體的IL-4訊號傳遞，以及經由第II型受體的IL-4和IL-13訊號傳遞。」英文原文："Dupilumab is a human monoclonal IgG4 antibody that inhibits interleukin-4 (IL-4) and interleukin-13 (IL-13) signaling by specifically binding to the IL-4Rα subunit shared by the IL-4 and IL-13 receptor complexes. Dupilumab inhibits IL-4 signaling via the Type I receptor and both IL-4 and IL-13 signaling through the Type II receptor."（[DailyMed: Dupixent (dupilumab) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595f437d-2729-40bb-9c62-c8ece1f82780)，版本日期 2026-04-22；查閱日期 2026-11-19）。就已知的藥理特性，dupilumab 阻斷 IL-4Rα，抑制 IL-4/IL-13 驅動的第 2 型發炎，這類發炎與嗜伊紅性氣道發炎及黏液栓塞有關。

因此，在嗜伊紅性氣道疾病（如氣喘、慢性阻塞性肺病）以及嗜伊紅性塑型性支氣管炎的個案報告中，可看到此機轉被討論。但一般支氣管炎多為感染性或吸菸相關的嗜中性發炎，並非以第 2 型發炎為主，因此機轉上的適用性有限。

必須強調：目前沒有任何研究直接評估 dupilumab 用於一般支氣管炎。現有資料僅支持相鄰的嗜伊紅性氣道疾病，不能直接推論至支氣管炎。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT04362501](https://clinicaltrials.gov/study/NCT04362501) | Phase 2 | 完成 | 33 | 以隨機、雙盲、安慰劑對照設計評估 dupilumab 用於無鼻息肉的慢性鼻竇炎；屬不同疾病，僅反映上、下呼吸道第 2 型發炎的共通機轉 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [30273510](https://pubmed.ncbi.nlm.nih.gov/30273510/) | 2019 | 統合分析 | J Asthma | 彙整隨機對照試驗，評估 dupilumab 用於未控制氣喘的安全性與療效 |
| [34597534](https://pubmed.ncbi.nlm.nih.gov/34597534/) | 2022 | 世代研究 | Lancet Respir Med | TRAVERSE 開放標籤延伸研究，評估中重度氣喘的長期安全性與療效 |
| [42617837](https://pubmed.ncbi.nlm.nih.gov/42617837/) | 2026 | 世代研究 | Chest | 配對調整間接比較：mepolizumab 與 dupilumab 在嗜伊紅性 COPD 減少急性惡化上無顯著差異 |
| [42839285](https://pubmed.ncbi.nlm.nih.gov/42839285/) | 2026 | 世代研究 | Respir Res | 德國多中心真實世界資料，探討 dupilumab 用於 COPD |
| [42511891](https://pubmed.ncbi.nlm.nih.gov/42511891/) | 2026 | 世代研究 | Biomedicines | 12 例第 2 型發炎 COPD 的恩慈使用病例系列，涵蓋以慢性支氣管炎表現型為主的older 病人 |
| [38488768](https://pubmed.ncbi.nlm.nih.gov/38488768/) | 2024 | 回顧 | Pediatr Pulmonol | 嗜伊紅性兒童塑型性支氣管炎的新療法回顧 |
| [42773542](https://pubmed.ncbi.nlm.nih.gov/42773542/) | 2026 | 回顧 | Eur J Clin Invest | COPD 從發炎路徑到標靶治療的處置進展 |
| [39904363](https://pubmed.ncbi.nlm.nih.gov/39904363/) | 2025 | 回顧 | Tuberc Respir Dis | 預防 COPD 急性惡化的藥物治療綜述 |
| [30196731](https://pubmed.ncbi.nlm.nih.gov/30196731/) | 2018 | 回顧 | Expert Opin Pharmacother | 氣喘合併吸菸相關氣道疾病（含慢性支氣管炎）的處置挑戰 |
| [32428511](https://pubmed.ncbi.nlm.nih.gov/32428511/) | 2020 | 世代研究 | Chest | 以 MRI 評估抗第 2 型生物製劑對類固醇依賴型氣喘肺通氣的影響 |
| [41672525](https://pubmed.ncbi.nlm.nih.gov/41672525/) | 2026 | 病例報告 | Intern Med | 兩例嗜伊紅性細支氣管炎經 dupilumab 等生物製劑成功治療 |

<!-- review:begin tw-lt-20261225-dupilumab-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Dupilumab 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05097287](https://clinicaltrials.gov/study/NCT05097287) | Study Assessing the Long-term Effect of Dupilumab on Prevention of Lung Function Decline in Adult Patients With Uncontrolled Moderate to Severe Asthma | Phase 4 | Active Not Recruiting | 1339 | Investigational Site Number : 1580003 · Investigational Site Number : 1580001 · Investigational Site Number : 1580004 等 1 家 | 2021-12-16 – 2029-06-08 |
| [NCT07053423](https://clinicaltrials.gov/study/NCT07053423) | A Study to Investigate Airway Inflammation With Dupilumab Subcutaneously in Participants Aged ≥40 to ≤85 Years With Chronic Obstructive Pulmonary Dise… | Phase 4 | Recruiting | 218 | Investigational Site Number : 1580001 · Investigational Site Number : 1580002 | 2025-09-22 – 2029-02-02 |
| [NCT04400318](https://clinicaltrials.gov/study/NCT04400318) | The Effect of Dupilumab on Lung Inflammation and Related Changes in Airway Volumes Detectable by Functional Respiratory Imaging in Patients With Moder… | Phase 4 | Completed | 109 | Investigational Site Number : 1580004 · Investigational Site Number : 1580002 · Investigational Site Number : 1580003 等 1 家 | 2020-06-20 – 2023-08-21 |
| [NCT02134028](https://clinicaltrials.gov/study/NCT02134028) | Long-Term Safety Evaluation of Dupilumab in Patients With Asthma (LIBERTY ASTHMA TRAVERSE) | Phase 3 | Completed | 2282 | Investigational Site Number 158008 · Investigational Site Number 158007 · Investigational Site Number 158009 | 2014-08-05 – 2019-10-11 |
| [NCT02414854](https://clinicaltrials.gov/study/NCT02414854) | Evaluation of Dupilumab in Patients With Persistent Asthma (Liberty Asthma Quest) | Phase 3 | Completed | 1902 | Investigational Site Number 158004 · Investigational Site Number 158002 · Investigational Site Number 158008 等 5 家 | 2015-04-27 – 2017-11-23 |
| [NCT07783425](https://clinicaltrials.gov/study/NCT07783425) | A Study to Learn About the Study Medicine Called Tilrekimig in People With Moderate-to Severe Eczema | Phase 3 | Recruiting | 1375 | China Medical University Hospital | 2026-08-24 – 2029-06-15 |
| [NCT05601882](https://clinicaltrials.gov/study/NCT05601882) | A Study to Evaluate Adverse Events and Change in Disease Activity Comparing Oral Upadacitinib to Subcutaneous Dupilumab in Adolescent and Adult Partic… | Phase 3 | Completed | 920 | Kaohsiung Chang Gung Memorial Hospital /ID# 249260 · Taichung Veterans General Hospital /ID# 249261 · National Taiwan University Hospital /ID# 249258 等 6 家 | 2022-11-28 – 2024-08-08 |
| [NCT03720470](https://clinicaltrials.gov/study/NCT03720470) | Study Evaluating Efficacy and Safety of PF-04965842 and Dupilumab in Adult Subjects With Moderate to Severe Atopic Dermatitis on Background Topical Th… | Phase 3 | Completed | 838 | Taipei Veterans General Hospital · Chung Shan Medical University Hospital (CSMUH) · Taichung Veterans General Hospital 等 3 家 | 2018-10-29 – 2020-03-06 |
| [NCT04345367](https://clinicaltrials.gov/study/NCT04345367) | Study of Abrocitinib Compared With Dupilumab in Adults With Moderate to Severe Atopic Dermatitis on Background Topical Therapy | Phase 3 | Completed | 727 | Taipei Veterans General Hospital · Taipei Medical University-Shuang Ho Hospital · National Taiwan University Hospital | 2020-06-11 – 2021-07-13 |
| [NCT06461897](https://clinicaltrials.gov/study/NCT06461897) | A Study to Assess Adverse Events and Change in Disease Activity Comparing Oral Upadacitinib to Subcutaneous Dupilumab in Children From 2 to Less Than… | Phase 3 | Active Not Recruiting | 699 | Kaohsiung Chang Gung Memorial Hospital /ID# 267791 · New Taipei Municipal TuCheng Hospital (Built and Operated by Chang Gung Medical /ID# 266349 · National Taiwan University Hospital /ID# 265510 等 2 家 | 2024-08-19 – 2029-11 |
| [NCT03738397](https://clinicaltrials.gov/study/NCT03738397) | A Study to Compare Safety and Efficacy of Upadacitinib to Dupilumab in Adult Participants With Moderate to Severe Atopic Dermatitis | Phase 3 | Completed | 673 | China Medical University Hosp /ID# 209770 · National Taiwan University Hospital /ID# 208309 · Chung Shan Medical University /ID# 208311 等 1 家 | 2019-02-21 – 2020-12-09 |
| [NCT05263206](https://clinicaltrials.gov/study/NCT05263206) | Efficacy and Safety of Subcutaneous Dupilumab for the Treatment of Adult Participants With Chronic Pruritus of Unknown Origin (CPUO) (LIBERTY-CPUO-CHI… | Phase 3 | Recruiting | 284 | Investigational Site Number : 1580003 · Investigational Site Number : 1580004 · Investigational Site Number : 1580001 等 1 家 | 2022-02-15 – 2027-08-25 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 17 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-dupilumab-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Dupilumab 的不重複許可證共 **2 張**：有效單方 2 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部菌疫輸字第001082號 | 杜避炎注射劑300毫克 | 預充填式注射劑 | 賽諾菲股份有限公司 | 2028/05/10 | 1、異位性皮膚炎：可用於治療患有中度至重度異位性皮膚炎且對局部處方治療控制不佳或不適合使用該療法的成人病人及6個月以上的兒童病人。可併用或不併用局部皮質類固醇治療。 2、氣喘：可作… |
| 衛部菌疫輸字第001133號 | 杜避炎注射劑200毫克 | 預充填式注射劑 | 賽諾菲股份有限公司 | 2030/07/20 | 1. 異位性皮膚炎：可用於治療患有中度至重度異位性皮膚炎且對局部處方治療控制不佳或不適合使用該療法的成人病人及6個月以上的兒童病人。可併用或不併用局部皮質類固醇治療。 2. 氣喘：… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-dupilumab-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Dupilumab 的資料共有 2 張許可證，其中現行有效 2 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 預充填式注射劑 | 2 |
| 許可證持有藥商 | 賽諾菲股份有限公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-dupilumab-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共記錄 53 項交互作用，其中較需留意的重度（Major）項目包括 adalimumab、baricitinib、certolizumab pegol 與 cladribine；中度項目包括 warfarin、roflumilast、cyclosporine、azathioprine、denosumab 等；鋅鹽類（醋酸鋅、葡萄糖酸鋅、硫酸鋅、氯化鋅）為輕度。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何已列出的研究直接針對一般支氣管炎，現有資料僅涉及氣喘、COPD、鼻竇炎等相鄰疾病，因此證據等級只能判定為 L5，僅為模型預測。
- 一般支氣管炎多非第 2 型發炎驅動，機轉上的支持度有限。

**若要推進需要：**
- 補齊詳細的作用機轉資料
- 界定可能受益的次族群（如嗜伊紅性支氣管炎、第 2 型發炎的慢性支氣管炎表現型），並針對該族群設計研究
- 取得直接以支氣管炎為對象的臨床或前瞻性觀察研究證據
- 評估與免疫抑制劑等藥物併用時的交互作用風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 「Dupilumab 是一種人源化單株抗體」 | 報告重生後已無此錯誤（2026-10-15：新報告未再稱 dupilumab 為人源化抗體；原為更正） | [DailyMed：DUPIXENT（dupilumab）injection 美國仿單 §12.1](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=595f437d-2729-40bb-9c62-c8ece1f82780) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Dupixent (dupilumab) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595f437d-2729-40bb-9c62-c8ece1f82780) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

