---
layout: default
title: Axitinib
parent: 中證據等級 (L3-L4)
nav_order: 37
evidence_level: L4
indication_count: 4
monitor_inn: "Axitinib"
predicted_indications: ["liposarcoma", "ovarian myxoid liposarcoma", "angiolipoma", "familial spontaneous pneumothorax"]
last_modified_at: 2026-11-20
description: "Axitinib：預測新適應症為脂肪肉瘤 (Liposarcoma)（證據等級 L4）。原適應症：治療已接受過 sunitinib 或 cytokine 治療失敗的晚期腎細胞癌病患"
---

# Axitinib
{: .fs-9 }

證據等級: **L4** | 預測適應症: **4** 個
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

## Axitinib：從晚期腎細胞癌到脂肪肉瘤
{: .text-alpha }

## 一句話總結

Axitinib 是一種口服標靶藥物，在台灣核准用於已接受過 sunitinib 或 cytokine 治療失敗的晚期腎細胞癌。
TxGNN 模型預測它可能對**脂肪肉瘤 (Liposarcoma)** 有效。
目前沒有相關臨床試驗，僅有 **1 篇**體外（細胞實驗）文獻支持，證據仍屬初步階段。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 治療已接受過 sunitinib 或 cytokine 治療失敗的晚期腎細胞癌病患 |
| 預測新適應症 | 脂肪肉瘤 (Liposarcoma) |
| TxGNN 預測分數 | 0.9987 |
| 證據等級 | L4 |
| 台灣上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效單方 2／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Axitinib 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Axitinib已證實在治療血漿濃度下可抑制受體酪胺酸激酶，包括血管內皮生長因子受體（VEGFR）-1、VEGFR-2及VEGFR-3。此等受體與病理性血管新生、腫瘤生長及癌症進展有關。」英文原文："Axitinib has been shown to inhibit receptor tyrosine kinases including vascular endothelial growth factor receptors (VEGFR)-1, VEGFR-2, and VEGFR-3 at therapeutic plasma concentrations. These receptors are implicated in pathologic angiogenesis, tumor growth, and cancer progression."（[DailyMed: Inlyta (axitinib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8a903e31-936e-4ed7-8a59-59f32374f338)，版本日期 2026-03-12；查閱日期 2026-11-19）。就一般藥理知識，Axitinib 是多標靶酪胺酸激酶抑制劑，主要作用於 VEGFR1-3，也影響 PDGFR 與 c-KIT，可阻斷由 VEGF 驅動的血管新生。

腎細胞癌是血管豐富的腫瘤，抗血管新生治療是其核心策略。黏液性脂肪肉瘤同樣依賴血管新生，因此從機轉上推測，抑制 VEGFR 有可能抑制腫瘤生長。

支持此預測的是一篇 2016 年的細胞株研究：針對黏液性脂肪肉瘤細胞株篩選多種藥物，發現抗血管新生藥物具抗腫瘤活性，Axitinib 即為其中之一。該研究的證據層級屬體外實驗，尚無臨床資料。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [27822137](https://pubmed.ncbi.nlm.nih.gov/27822137/) | 2016 | 體外研究 | Sarcoma | 在黏液性脂肪肉瘤細胞株中，Axitinib 顯示抗血管新生與抗腫瘤活性 |

<!-- review:begin tw-lt-20261225-axitinib-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Axitinib 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01599754](https://clinicaltrials.gov/study/NCT01599754) | Adjuvant Axitinib Therapy of Renal Cell Cancer in High Risk Patients | Phase 3 | Terminated | 724 | Taichung · Taipei · Taoyuan | 2012-04 – 2018-05 |
| [NCT00678392](https://clinicaltrials.gov/study/NCT00678392) | Axitinib (AG 013736) As Second Line Therapy For Metastatic Renal Cell Cancer | Phase 3 | Completed | 723 | Chang Gung Medical Foundation-Kaohsiung Branch · Taichung Veterans General Hospital, Department of Surgery · Department of Oncology, National Taiwan University Hospital 等 1 家 | 2008-09-03 – 2016-02-25 |
| [NCT00920816](https://clinicaltrials.gov/study/NCT00920816) | Axitinib (AG-013736) For the Treatment of Metastatic Renal Cell Cancer | Phase 3 | Completed | 492 | Taichung Veterans General Hospital · Taipei Veterans General Hospital | 2009-08-25 – 2021-04-29 |
| [NCT05059522](https://clinicaltrials.gov/study/NCT05059522) | Continued Access Study for Participants Deriving Benefit in Pfizer-Sponsored Avelumab Parent Studies That Are Closing | Phase 3 | Active Not Recruiting | 77 | National Cheng Kung University Hospital · National Taiwan University Hospital · Chang Gung Medical Foundation-Linkou Branch | 2021-09-29 – 2026-12-31 |
| [NCT01210495](https://clinicaltrials.gov/study/NCT01210495) | Axitinib For The Treatment Of Advanced Hepatocellular Carcinoma | Phase 2 | Completed | 224 | Changhua Christian Hospital · Chang Gung Medical Foundation - Kaohsiung Chang Gung Memorial Hospital · Taichung Veterans General Hospital 等 4 家 | 2010-12-06 – 2016-12-20 |
| [NCT00768755](https://clinicaltrials.gov/study/NCT00768755) | Evaluation Of The Efficacy Of The Combination Of Axitinib With Pemetrexed And Cisplatin In The Treatment Of Non-Squamous Non-Small Cell Lung Cancer | Phase 1/2 | Completed | 180 | Pfizer Investigational Site | 2009-01 – 2012-03 |
| [NCT03472560](https://clinicaltrials.gov/study/NCT03472560) | A Study of Avelumab in Combination With Axitinib In Non-Small Cell Lung Cancer (NSCLC) or Urothelial Cancer (Javelin Medley VEGF) | Phase 2 | Terminated | 61 | Chi Mei Hospital, Liouying · National Cheng Kung University Hospital | 2018-05-02 – 2023-02-09 |
| [NCT01273662](https://clinicaltrials.gov/study/NCT01273662) | Axitinib as Second-line Treatment for Advanced Hepatocellular Carcinoma | Phase 2 | Completed | 45 | National Taiwan University Hospital · Taipei Veterans General Hospital · Tri-Service General Hospital | 2011-04 – 2016-12 |
| [NCT04585815](https://clinicaltrials.gov/study/NCT04585815) | Study of Immunotherapy (Sasanlimab) in Combination With Targeted Therapies in People With Advanced Non-small Cell Lung Cancer (NSCLC) (Landscape 1011… | Phase 1/2 | Terminated | 34 | Chung Shan Medical University Hospital · National Taiwan University Hospital · Koo Foundation Sun Yat -Sen Cancer Center 等 1 家 | 2020-11-10 – 2024-10-29 |
| [NCT00828919](https://clinicaltrials.gov/study/NCT00828919) | Continuing Access to Axitinib (A406- AG- 013736 ) For Patients Previously Receiving AG 013736 In Clinical Trials | N/A | Completed | 52 | Taichung Veterans General Hospital | 2003-03-07 – 2023-08-14 |
| [NCT02814461](https://clinicaltrials.gov/study/NCT02814461) | The Safety and Maximum Tolerated Dose of Axitinib in Combination With Radiotherapy for HCC | Phase 1 | Completed | 9 | Shin Kong Wu Ho-Su Memorial Hospital | 2015-11 – 2018-11 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 11 筆，表上列出 11 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-axitinib-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Axitinib 的不重複許可證共 **2 張**：有效單方 2 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第025853號 | 抑癌特膜衣錠 1 毫克 | 膜衣錠 | 輝瑞大藥廠股份有限公司 | 2027/11/13 | 治療已接受過sunitinib或cytokine治療失敗的晚期腎細胞癌病患。 |
| 衛署藥輸字第025854號 | 抑癌特膜衣錠 5 毫克 | 膜衣錠 | 輝瑞大藥廠股份有限公司 | 2027/11/13 | 治療已接受過sunitinib或cytokine治療失敗的晚期腎細胞癌病患。 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（多標靶酪胺酸激酶抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

<!-- review:begin tw-lf-20261225-axitinib-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Axitinib 的資料共有 2 張許可證，其中現行有效 2 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 2 |
| 許可證持有藥商 | 輝瑞大藥廠股份有限公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-axitinib-1 -->

## 安全性考量

- **藥物交互作用**：本報告彙整的資料顯示共 178 筆交互作用紀錄，以下為其中較重要者：
  - **嚴重 (Major)**：Clarithromycin、Dexamethasone
  - **中度 (Moderate)**：Aprepitant、Clotrimazole、Miconazole、Naltrexone
  - 其餘列出的多為輕微 (Minor) 等級，例如制酸劑（氫氧化鋁、碳酸鈣、氫氧化鎂等）、H2 受體阻斷劑（Famotidine、Ranitidine、Cimetidine、Nizatidine）及氫離子幫浦抑制劑（Rabeprazole、Esomeprazole、Lansoprazole、Dexlansoprazole）。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前僅有一篇黏液性脂肪肉瘤細胞株的體外研究，無任何臨床試驗或人體資料，屬於研究假說階段。
- TxGNN 分數雖高，但單憑模型預測與前臨床資料，不足以支持進入臨床推進。

**若要推進需要：**
- 動物模型（如異種移植）驗證療效。
- 回顧性病例或小型 Phase 2 研究，評估 Axitinib 對脂肪肉瘤（尤其黏液性亞型）的療效。
- 補充 Axitinib 的作用機轉資料與安全性警語、禁忌症。
- 評估與目前標準治療的比較及合理的病人族群。

**其他預測適應症備註：** 卵巢黏液性脂肪肉瘤、血管脂肪瘤、家族性自發性氣胸三者均僅有模型預測，無臨床或文獻證據（證據等級 L5），建議皆為 Hold。其中家族性自發性氣胸在機轉上缺乏明確關聯。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | Axitinib 台灣中文品名寫成「英利達」 | 報告重生後已無此錯誤（2026-10-15：新報告正文未再出現中文品名「英利達」；原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 許可證表只列出 pembrolizumab（吉舒達）的許可證 | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Inlyta (axitinib) prescribing information, U.S. Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=8a903e31-936e-4ed7-8a59-59f32374f338) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 11 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

