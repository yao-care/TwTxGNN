---
layout: default
title: Prasugrel
parent: 僅模型預測 (L5)
nav_order: 228
evidence_level: L5
indication_count: 9
monitor_inn: "Prasugrel"
predicted_indications: ["pulmonary hypertension", "migraine disorder", "migraine with brainstem aura", "kyphoscoliotic heart disease", "rheumatoid arthritis", "homozygous familial hypercholesterolemia", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "leprosy"]
last_modified_at: 2026-11-20
description: "Prasugrel：預測新適應症為肺高壓 (Pulmonary Hypertension)（證據等級 L5）。原適應症：需要冠狀動脈介入性治療(PCI)的急性冠狀動脈症候群(ACS"
---

# Prasugrel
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

## Prasugrel：從急性冠狀動脈症候群到肺高壓
{: .text-alpha }

## 一句話總結

Prasugrel 是一種抗血小板藥物，原本用於需要冠狀動脈介入性治療（PCI）的急性冠狀動脈症候群（ACS）。
TxGNN 模型預測它可能對**肺高壓 (Pulmonary Hypertension)** 有效，但目前**沒有相關臨床試驗**，所收錄的 2 篇文獻也未直接探討 prasugrel 用於肺高壓，證據僅來自模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 需要冠狀動脈介入性治療(PCI)的急性冠狀動脈症候群(ACS；不穩定型心絞痛、非ST段上升之心肌梗塞或ST段上升之心肌梗塞) |
| 預測新適應症 | 肺高壓 (Pulmonary Hypertension) |
| TxGNN 預測分數 | 0.9988 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 5 張／共 5 張） |
| 許可證數 | 5 張（有效單方 5／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Prasugrel 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Prasugrel是一種血小板活化及凝集抑制劑，其作用係透過其活性代謝物與血小板上P2Y 12類ADP受體不可逆結合。」英文原文："Prasugrel is an inhibitor of platelet activation and aggregation through the irreversible binding of its active metabolite to the P2Y 12 class of ADP receptors on platelets."（[DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e)，版本日期 2022-09-07；查閱日期 2026-11-19）。已知 prasugrel 是不可逆的 P2Y12 血小板受體拮抗劑，可抑制血小板活化與聚集，臨床上用於預防 ACS 患者接受 PCI 後的血栓事件。

肺高壓與 ACS 看似不同，但血小板活化被認為可能參與肺血管重塑與血栓形成，因此抑制 P2Y12 在機轉上有理論上的可能性。

然而，目前收錄的文獻並未研究 prasugrel 用於肺高壓：一篇是 clopidogrel 在 ACS/PCI 病人的使用與服藥遵從性世代研究，另一篇是 COVID-19 患者背景用藥與死亡風險的登錄研究。因此這個預測的支持完全來自 TxGNN 分數，屬於假說階段。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [21241206](https://pubmed.ncbi.nlm.nih.gov/21241206/) | 2011 | Cohort | Current Medical Research and Opinion | 探討 ACS 患者接受 PCI 後 clopidogrel 的使用、服藥遵從性及相關因素；並非肺高壓研究 |
| [34713782](https://pubmed.ncbi.nlm.nih.gov/34713782/) | 2021 | Cohort | Kardiologiia | 以 ACTIVE 登錄資料分析 COVID-19 感染前的背景用藥對嚴重度與死亡結局的影響；與肺高壓無直接關聯 |

---

<!-- review:begin tw-lt-20261225-prasugrel-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Prasugrel 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03672097](https://clinicaltrials.gov/study/NCT03672097) | Prasugrel Switching Study in Patients With Acute Coronary Syndrome (ACS) Who Underwent Percutaneous Coronary Intervention (PCI) | Phase 4 | Completed | 204 | Kaohsiung Veterans General Hospital · China Medical University Hospital · Taichung Veterans General Hospital 等 7 家 | 2018-10-16 – 2020-08-19 |
| [NCT00699998](https://clinicaltrials.gov/study/NCT00699998) | A Comparison of Prasugrel and Clopidogrel in Acute Coronary Syndrome Subjects | Phase 3 | Completed | 9326 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2008-06 – 2012-04 |
| [NCT01830543](https://clinicaltrials.gov/study/NCT01830543) | A Study Exploring Two Strategies of Rivaroxaban (JNJ39039039; BAY-59-7939) and One of Oral Vitamin K Antagonist in Patients With Atrial Fibrillation W… | Phase 3 | Completed | 2124 | Kaohsiung City · Taichung · Tainan 等 2 家 | 2013-05-10 – 2016-07-28 |
| [NCT02866175](https://clinicaltrials.gov/study/NCT02866175) | Edoxaban Treatment Versus Vitamin K Antagonist in Patients With Atrial Fibrillation Undergoing Percutaneous Coronary Intervention | Phase 3 | Completed | 1506 | Hsinchu Mackay Memorial Hospital (HMMH) · Kaohsiung medical University Chung-Ho Memorial Hospital (KMUH) · E-DA Hospital 等 7 家 | 2017-02-24 – 2019-06-06 |
| [NCT00830960](https://clinicaltrials.gov/study/NCT00830960) | A Comparison of Antiplatelet Therapies in Asian Subjects With Acute Coronary Syndrome | Phase 3 | Completed | 720 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2009-02 – 2010-06 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 5 筆，表上列出 5 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-prasugrel-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Prasugrel 的不重複許可證共 **5 張**：有效單方 5 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（5 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第027361號 | 抑凝安® 膜衣錠3.75毫克 | 膜衣錠 | 台灣第一三共股份有限公司 | 2028/03/23 | Efient適用於需要冠狀動脈介入性治療(PCI)的急性冠狀動脈症候群(ACS；不穩定型心絞痛[UA]、非ST段上升之心肌梗塞[NSTEMI]或ST段上升之心肌梗塞[STEMI])… |
| 衛部藥輸字第027362號 | 抑凝安® 膜衣錠5毫克 | 膜衣錠 | 台灣第一三共股份有限公司 | 2028/03/23 | Efient適用於需要冠狀動脈介入性治療(PCI)的急性冠狀動脈症候群(ACS；不穩定型心絞痛[UA]、非ST段上升之心肌梗塞[NSTEMI]或ST段上升之心肌梗塞[STEMI])… |
| 衛部藥輸字第028397號 | 抑凝安口溶錠20毫克 | 口溶錠 | 台灣第一三共股份有限公司 | 2027/12/28 | 適用於需要冠狀動脈介入性治療(PCI)的急性冠狀動脈症候群(ACS；不穩定型心絞痛[UA]、非ST段上升之心肌梗塞[NSTEMI]或ST段上升之心肌梗塞[STEMI]。 |
| 衛部藥輸字第028782號 | 普拉格雷鹽酸鹽 | （粉） | 台灣荃新股份有限公司 | 2029/08/21 | 抗凝血劑 |
| 衛部藥輸字第028966號 | 普拉格雷鹽酸鹽 | （粉） | 龍大生技股份有限公司 | 2030/06/02 | 抗凝血劑。 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-prasugrel-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Prasugrel 的資料共有 5 張許可證，其中現行有效 5 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 2 |
| 劑型 | （粉） | 2 |
| 劑型 | 口溶錠 | 1 |
| 許可證持有藥商 | 台灣第一三共股份有限公司 | 3 |
| 許可證持有藥商 | 台灣荃新股份有限公司 | 1 |
| 許可證持有藥商 | 龍大生技股份有限公司 | 1 |
| 單複方 | 單方 | 5 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 5 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-prasugrel-1 -->

## 安全性考量

- **知識圖譜標示之潛在禁忌疾病**（來自 TxGNN 知識圖譜，非仿單內容）：肝衰竭、低血壓疾患、凝血疾病、中風、腦血管疾患、腦梗塞、顱內出血、短暫性腦缺血發作、血栓性血小板減少性紫斑症、椎基底動脈循環不全、外傷等。
- **藥物交互作用**：共查得 191 筆，其中列為重大（Major）者包括 Deferasirox、Ibritumomab tiuxetan；中度（Moderate）包括 Acetylsalicylic acid（阿斯匹靈）、Morphine、Opium、Fenfluramine、Dexfenfluramine、Sibutramine。其餘多為輕微（Minor），如多種氫離子幫浦抑制劑與 H2 受體拮抗劑。

其他警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 肺高壓這個預測目前僅有模型分數，沒有任何臨床試驗，所列文獻也未直接研究 prasugrel 用於肺高壓，證據等級為 L5。
- Prasugrel 具有出血風險，且知識圖譜顯示多項出血與腦血管相關的潛在禁忌，在缺乏療效證據下不宜推進。

**若要推進需要：**
- 補充作用機轉資料，並建立血小板 P2Y12 與肺血管重塑的機轉證據
- 前臨床研究（如肺高壓動物模型）驗證療效
- 針對肺高壓族群評估出血風險與效益
- 若前臨床結果正向，再設計小規模探索性臨床試驗

**補充說明：** 同一份資料中，**偏頭痛 (migraine disorder)**（TxGNN 分數 0.9988）的證據相對較多，包括 1 項招募中的 Phase 3 試驗（NCT07629635，為 PFO 導向治療）及 2 篇 thienopyridine/ticagrelor 於合併 PFO 偏頭痛的小型研究，證據等級 L3，建議列為後續研究問題，優先於肺高壓評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Effient (prasugrel hydrochloride) prescribing information, Cosette Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=69ea2d58-5353-4222-b61f-cab976fa7e5e) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 5 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 5 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

