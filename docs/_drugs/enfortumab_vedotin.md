---
layout: default
title: Enfortumab Vedotin
parent: 僅模型預測 (L5)
nav_order: 99
evidence_level: L5
indication_count: 9
monitor_inn: "Enfortumab vedotin"
predicted_indications: ["leprosy", "multiple endocrine neoplasia", "cytomegalovirus infection", "candidiasis", "cerebral infarction", "HIV infectious disease", "homozygous familial hypercholesterolemia", "malignant catarrh", "infectious bovine rhinotracheitis"]
last_modified_at: 2026-11-25
description: "Enfortumab Vedotin：預測新適應症為痲瘋病 (leprosy)（證據等級 L5）。原適應症：１…"
---

# Enfortumab Vedotin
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

## Enfortumab vedotin：Nectin-4 標靶抗體藥物複合體 → 痲瘋病 (leprosy)
{: .text-alpha }

## 一句話總結

Enfortumab vedotin 是一種以 Nectin-4 為標靶、攜帶 MMAE 細胞毒性藥物的抗體藥物複合體。
TxGNN 模型預測它可能對**痲瘋病 (leprosy)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | １、單獨使用適用於治療患有局部晚期或轉移性泌尿道上皮癌(mUC)的成人病人：(１)先前接受過PD-1（programmed death receptor-1） 或PDL1（programmed death-ligand 1）抑制劑和含鉑化學治療；或(２)不適合接受含cisplatin 化學治療，且先前接受過一線以上治療。２、併用pembrolizumab適用於治療局部晚期或轉移性泌尿道上皮癌(mUC)的成人病人。３、與 pembrolizumab 併用於不適合含 cisplatin 化療之肌肉侵犯性膀胱癌（MIBC）的前導性及術後輔助治療（衛部菌疫輸字第001212號） |
| 預測新適應症 | 痲瘋病 (leprosy) |
| TxGNN 預測分數 | 0.9953 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效單方 2／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

<!-- review:begin enfortumab_vedotin-original-indication-pembrolizumab-2026-11-25 -->

> **查核更正（2026-11-25）**：原寫「原適應症／１、單獨使用適用於治療患有局部晚期或轉移性泌尿道上皮癌(mUC)的成人病人：(１)先前接受過PD-1（programmed death receptor-1） 或PDL1（programmed death-ligand 1）抑制劑和含鉑化學治療；或(２)不適合接受含cisplatin 化學治療，且先前接受過一線以上治療。２、併用pembrolizumab適用於治療局部晚期或轉移性泌尿道上皮癌(mUC)的成人病人。; 1.黑色素細胞瘤： 治療無法切除或轉移性黑色素瘤病人。 作為輔助性療法治療患有第IIB或IIC期黑色素瘤並已進行完全切除的成人與12歲以上兒童病人。 作為輔助性療法治療侵犯至淋巴結；另與 pembrolizumab 併用於不適合含 cisplatin 化療之肌肉侵犯性膀胱癌（MIBC）的前導性及術後輔助治療（衛部菌疫輸字第001212號）」。原文混入的「黑色素細胞瘤」等適應症取自 pembrolizumab 的許可證（衛部菌疫輸字第001025號），是另一個藥；改為本藥許可證（衛部菌疫輸字第001212號、第001213號）核准的三項適應症。依據：[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end enfortumab_vedotin-original-indication-pembrolizumab-2026-11-25 -->

## 為什麼這個預測合理？

根據美國 FDA 核准的 Enfortumab Vedotin 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Enfortumab vedotin-ejfv 為一種 ADC。其抗體為針對 Nectin-4 的人類 IgG1 kappa 抗體，Nectin-4 為一種位於細胞表面的黏附蛋白。小分子 MMAE 為一種微管破壞劑，經由可被蛋白酶切割的連接子與抗體相連。」英文原文："Enfortumab vedotin-ejfv is an ADC. The antibody is a human IgG1 kappa directed against Nectin-4, an adhesion protein located on the surface of cells. The small molecule, MMAE, is a microtubule-disrupting agent, attached to the antibody via a protease-cleavable linker."（[DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed)，版本日期 2026-08-04；查閱日期 2026-11-19）。就已知資訊，enfortumab vedotin 是針對 Nectin-4 的抗體藥物複合體，透過 MMAE 干擾微管、殺傷表現 Nectin-4 的腫瘤細胞。

痲瘋病是由麻風分枝桿菌 (Mycobacterium leprae) 引起的慢性感染，與 Nectin-4 標靶的細胞毒性遞送之間，並沒有已知的機轉關聯。這項預測目前只來自 TxGNN 模型，缺乏生物學上的支持，應視為純假設，不宜據此推論療效。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

<!-- review:begin tw-lt-20261225-enfortumab_vedotin-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Enfortumab Vedotin 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07720284](https://clinicaltrials.gov/study/NCT07720284) | An Open-label Study to Investigate the Efficacy and Safety of Dato-DXd + Rilvegostomig vs SoC in Adult Participants With High-risk MIUC | Phase 3 | Recruiting | 915 | Research Site | 2026-07-16 – 2032-11-23 |
| [NCT04223856](https://clinicaltrials.gov/study/NCT04223856) | Enfortumab Vedotin and Pembrolizumab vs. Chemotherapy Alone in Untreated Locally Advanced or Metastatic Urothelial Cancer | Phase 3 | Active Not Recruiting | 886 | Site TW88603 · Site TW88602 · Site TW88607 等 4 家 | 2020-03-30 – 2028-03-01 |
| [NCT04700124](https://clinicaltrials.gov/study/NCT04700124) | Perioperative Enfortumab Vedotin (EV) Plus Pembrolizumab (MK-3475) Versus Neoadjuvant Chemotherapy for Cisplatin-Eligible Muscle Invasive Bladder Canc… | Phase 3 | Active Not Recruiting | 808 | Chang Gung Memorial Hospital at Kaohsiung ( Site 1203) · China Medical University Hospital ( Site 1202) · Taipei Veterans General Hospital ( Site 1201) | 2021-04-21 – 2028-05-18 |
| [NCT04960709](https://clinicaltrials.gov/study/NCT04960709) | Treatment Combination of Durvalumab, Tremelimumab and Enfortumab Vedotin or Durvalumab and Enfortumab Vedotin in Patients With Muscle Invasive Bladder… | Phase 3 | Active Not Recruiting | 712 | Research Site | 2021-08-05 – 2028-09-08 |
| [NCT03474107](https://clinicaltrials.gov/study/NCT03474107) | A Study to Evaluate Enfortumab Vedotin Versus (vs) Chemotherapy in Subjects With Previously Treated Locally Advanced or Metastatic Urothelial Cancer (… | Phase 3 | Completed | 608 | Site TW88602 · Site TW88605 · Site TW88606 等 3 家 | 2018-06-27 – 2025-11-27 |
| [NCT07566156](https://clinicaltrials.gov/study/NCT07566156) | Enfortumab Vedotin in Combination With Pembrolizumab vs. Concurrent Chemoradiotherapy (cCRT) in People With Muscle Invasive Bladder Cancer (EV-309) | Phase 3 | Recruiting | 390 | Site TW01117 · Site TW01136 | 2026-05-11 – 2032-02-29 |
| [NCT03869190](https://clinicaltrials.gov/study/NCT03869190) | Study Evaluating the Efficacy and Safety of Multiple Immunotherapy-Based Treatments and Combinations in Patients With Urothelial Carcinoma (MORPHEUS-U… | Phase 1/2 | Terminated | 272 | Kaohsiung Medical University Chung-Ho Memorial Hospital | 2019-06-01 – 2025-12-22 |
| [NCT07890714](https://clinicaltrials.gov/study/NCT07890714) | A Study of Dato-DXd in Participants With Solid Tumors [TROPION-PanTumor04 (TP04)] | Phase 1/2 | Recruiting | 268 | TCVGH (Taichung Veterans General Hospital) | 2026-10-16 – 2030-01-31 |
| [NCT06483334](https://clinicaltrials.gov/study/NCT06483334) | A Study of Efficacy and Safety of Sacituzumab Tirumotecan (MK-2870) Plus Enfortumab Vedotin (EV) With and Without Pembrolizumab in Advanced Urothelial… | Phase 1/2 | Active Not Recruiting | 38 | National Cheng Kung University Hospital-Clinical Trial Center ( Site 4803) | 2024-07-17 – 2028-03-31 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 9 筆，表上列出 9 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-enfortumab_vedotin-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Enfortumab Vedotin 的不重複許可證共 **2 張**：有效單方 2 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部菌疫輸字第001212號 | 備思復凍晶注射劑20毫克 | 凍晶注射劑 | 台灣安斯泰來製藥股份有限公司 | 2027/12/28 | １、單獨使用適用於治療患有局部晚期或轉移性泌尿道上皮癌（mUC）的成人病人： (１)先前接受過PD-1（programmed death receptor-1）或PDL1（prog… |
| 衛部菌疫輸字第001213號 | 備思復凍晶注射劑30毫克 | 凍晶注射劑 | 台灣安斯泰來製藥股份有限公司 | 2027/12/28 | １、單獨使用適用於治療患有局部晚期或轉移性泌尿道上皮癌（mUC）的成人病人： (１)先前接受過PD-1（programmed death receptor-1）或PDL1（prog… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（抗體藥物複合體，攜帶微管抑制劑 MMAE） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單；一般建議監測全血球計數 (CBC)、肝腎功能與血糖 |
| 處置防護 | 含細胞毒性成分，應依細胞毒性藥物處置規範操作 |

<!-- review:begin tw-lf-20261225-enfortumab_vedotin-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Enfortumab Vedotin 的資料共有 2 張許可證，其中現行有效 2 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 凍晶注射劑 | 2 |
| 許可證持有藥商 | 台灣安斯泰來製藥股份有限公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-enfortumab_vedotin-1 -->

## 安全性考量

- **藥物交互作用**：本報告彙整的資料顯示共有 147 筆交互作用紀錄。其中 Clarithromycin 為嚴重 (Major) 等級；其餘多為中度 (Moderate)，包括降血糖藥物（如 Metformin、Pioglitazone、Glimepiride、Glipizide、Glyburide、Dapagliflozin、Empagliflozin 等）以及 Aprepitant。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 痲瘋病的預測僅來自模型分數，沒有臨床試驗或文獻，機轉上也缺乏合理連結，證據等級為 L5。
- 此藥為細胞毒性抗體藥物複合體，用於感染性疾病的風險效益難以支持。

**若要推進需要：**
- 補齊詳細的作用機轉資料，並釐清 Nectin-4 與麻風分枝桿菌感染或宿主免疫反應是否有關
- 先進行前臨床研究，確認是否存在生物學訊號
- 在取得任何支持性證據之前，不建議啟動臨床開發

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 原適應症漏列肌肉侵犯性膀胱癌（MIBC） | 許可證表程式修正後已無此錯誤（2026-10-28：原適應症列依本紀錄更正補上 MIBC 前導性及術後輔助治療（衛部菌疫輸字第001212號）（2026-10-28 用戶核准的處理方案）；原為更正（2026-10-15 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 一句話總結漏列肌肉侵犯性膀胱癌 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 稱 EV-202 有 HER2 陽性乳癌依據 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為加註） | [ClinicalTrials.gov：NCT04225117（EV-202）](https://clinicaltrials.gov/study/NCT04225117) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Padcev Ejfv (enfortumab vedotin) prescribing information, SEAGEN INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5631d3e-4604-4363-8f20-11dfc5a4a8ed) |
| 2026-11-25 | 「原適應症」混入 pembrolizumab（吉舒達）的黑色素瘤適應症 | 更正 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 9 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

