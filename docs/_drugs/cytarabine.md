---
layout: default
title: Cytarabine
parent: 中證據等級 (L3-L4)
nav_order: 78
evidence_level: L4
indication_count: 9
monitor_inn: "Cytarabine"
predicted_indications: ["small cell lung carcinoma", "primary pulmonary lymphoma", "well-differentiated fetal adenocarcinoma of the lung", "pulmonary blastoma", "upper aerodigestive tract neoplasm", "ganglioneuroblastoma (disease)", "vertebral anomalies and variable endocrine and T-cell dysfunction", "retroperitoneal neoplasm", "neuroblastoma"]
last_modified_at: 2026-11-20
description: "Cytarabine：預測新適應症為小細胞肺癌 (Small Cell Lung Carcinoma)（證據等級 L4）。原適應症：急性顆粒白血病及其他急性白血病（衛署藥輸字第001879號）"
---

# Cytarabine
{: .fs-9 }

證據等級: **L4** | 預測適應症: **9** 個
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

## Cytarabine：從急性骨髓性白血病到小細胞肺癌
{: .text-alpha }

## 一句話總結

Cytarabine 是急性骨髓性白血病（AML）標準化療方案中的核心成分，台灣 cytarabine 單方許可證核准「急性顆粒白血病及其他急性白血病」（衛署藥輸字第001879號）與「抗腫瘤劑」（衛署藥輸字第025603號、衛部藥輸字第028975號）。
TxGNN 模型預測它可能對**小細胞肺癌 (Small Cell Lung Carcinoma)** 有效，但目前**無臨床試驗登記**，僅有 **20 篇文獻**，且多為非小細胞肺癌、腦膜轉移或一般化療藥物回顧，屬間接證據。

<!-- review:begin cytarabine-original-indication-cll-summary-2026-10-16 -->

> **查核更正（2026-10-16）**：原寫「台灣目前以併用藥物（如 midostaurin、quizartinib、venetoclax）的許可證適應症呈現。」。midostaurin、quizartinib、venetoclax 是各自的許可證，cytarabine 只是其中的併用藥；台灣 cytarabine 本身有 3 張有效單方許可證，適應症為「急性顆粒白血病及其他急性白血病」與「抗腫瘤劑」。依據：[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end cytarabine-original-indication-cll-summary-2026-10-16 -->

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 急性顆粒白血病及其他急性白血病（衛署藥輸字第001879號）；抗腫瘤劑（衛署藥輸字第025603號、衛部藥輸字第028975號） |
| 預測新適應症 | 小細胞肺癌 (Small Cell Lung Carcinoma) |
| TxGNN 預測分數 | 0.9978 |
| 證據等級 | L4 |
| 台灣上市 | 上市中（有效許可證 3 張／共 17 張） |
| 許可證數 | 17 張（有效單方 3／有效複方 0／已註銷 14） |
| 建議決策 | Hold |

<!-- review:begin cytarabine-original-indication-cll-2026-10-03 -->

> **查核更正（2026-10-03）**：原寫「原適應症／與標準化療（daunorubicin 併用 cytarabine）及高劑量 cytarabine 鞏固治療併用 midostaurin，用於新確診 FLT3 突變陽性的急性骨髓性白血病（AML）成人病人；另用於侵犯性全身性肥大細胞增生症等」。2026-10-15 報告重生後，此列改寫成 midostaurin 許可證的併用適應症，仍不是 cytarabine 本身的核准適應症。台灣現行 cytarabine 單方許可證的適應症為「急性顆粒白血病及其他急性白血病」（衛署藥輸字第001879號）與「抗腫瘤劑」（衛署藥輸字第025603號、衛部藥輸字第028975號），不含慢性淋巴球性白血病；已改為台灣許可證原文。依據：[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end cytarabine-original-indication-cll-2026-10-03 -->

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cytarabine 仿單（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「雖然其作用機制尚未完全明瞭，但cytarabine似乎是透過抑制DNA聚合酶而發揮作用。亦有報告指出cytarabine會有限但顯著地嵌入DNA及RNA中。」英文原文："Although the mechanism of action is not completely understood, it appears that cytarabine acts through the inhibition of DNA polymerase. A limited, but significant, incorporation of cytarabine into both DNA and RNA has also been reported."（[DailyMed: cytarabine prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3a8c0e9-19ed-49b7-8464-11e8806f47fd)，版本日期 2026-10-19；查閱日期 2026-11-19）。根據已知資訊，cytarabine 是嘧啶核苷類似物，屬 S 期特異性的抗代謝藥物，可抑制 DNA 合成。小細胞肺癌增殖快速，機轉上理論上可能對這類藥物敏感。

原適應症為血液惡性腫瘤，新預測為實體腫瘤，兩者的關聯主要建立在「快速增殖腫瘤對抗代謝藥物敏感」的推論上。不過，文獻也指出 cytarabine 對多數實體腫瘤活性有限，這是此預測的主要疑慮。

現有文獻中，直接與小細胞肺癌相關者只有一篇高劑量 cytarabine 的早期報告（1987 年，無摘要），其餘多為非小細胞肺癌的 cisplatin 併用 cytarabine 研究，反應率偏低。因此證據屬間接。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [2158614](https://pubmed.ncbi.nlm.nih.gov/2158614/) | 1990 | RCT（隨機 Phase II） | Med Pediatr Oncol | CALGB 研究，151 位晚期非小細胞肺癌病人比較 cisplatin-cytarabine 與 cisplatin-vinblastine 兩種組合 |
| [2156598](https://pubmed.ncbi.nlm.nih.gov/2156598/) | 1990 | Phase II | Cancer | 高劑量 cytarabine 併用 cisplatin 用於 37 位未治療的非小細胞肺癌，整體反應率 14%；主要毒性為血液毒性，32% 達 IV 級骨髓抑制，4 位病人死亡 |
| [2157307](https://pubmed.ncbi.nlm.nih.gov/2157307/) | 1990 | Phase II | Tumori | Cisplatin、vindesine 併用 cytarabine 用於 32 位晚期非小細胞肺癌，約 18% 病人達反應 |
| [38377785](https://pubmed.ncbi.nlm.nih.gov/38377785/) | 2024 | 單臂 Phase II | ESMO Open | 鞘內 pemetrexed 用於 EGFR 陽性非小細胞肺癌軟腦膜轉移（非 cytarabine，相關性間接） |
| [9561978](https://pubmed.ncbi.nlm.nih.gov/9561978/) | 1998 | 病例系列 | Arch Neurol | 非小細胞肺癌所致癌性腦膜炎的合併治療 |
| [2820740](https://pubmed.ncbi.nlm.nih.gov/2820740/) | 1987 | 先導研究 | Eur J Cancer Clin Oncol | Cisplatin 併用 cytarabine 用於晚期非小細胞肺癌 |
| [3030547](https://pubmed.ncbi.nlm.nih.gov/3030547/) | 1987 | 未分類 | Cancer Treat Rep | 高劑量 cytarabine 用於小細胞肺癌（無摘要可供摘要） |
| [28223673](https://pubmed.ncbi.nlm.nih.gov/28223673/) | 2017 | 病例報告 | Gan To Kagaku Ryoho | 小細胞肺癌合併腦膜癌症的多專科治療個案 |
| [1360876](https://pubmed.ncbi.nlm.nih.gov/1360876/) | 1992 | 體外研究 | Cancer Chemother Pharmacol | 小細胞肺癌細胞株的多重抗藥性與藥物敏感性型態 |
| [1332622](https://pubmed.ncbi.nlm.nih.gov/1332622/) | 1992 | Review | Gan To Kagaku Ryoho | 指出 cytarabine 對多數實體腫瘤不敏感，並介紹 gemcitabine 等結構相關新藥 |

<!-- review:begin tw-lt-20261225-cytarabine-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Cytarabine 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07007312](https://clinicaltrials.gov/study/NCT07007312) | Studies to Assess Ziftomenib in Combination With Ven+Aza or 7+3 in Patients With Untreated NPM1-m or KMT2A-r AML | Phase 3 | Recruiting | 1300 | Chang Bing Show Chwan Memorial Hospital · Taichung Veterans General Hospital · National Taiwan University Hospital 等 2 家 | 2025-09-26 – 2031-11 |
| [NCT03416179](https://clinicaltrials.gov/study/NCT03416179) | A Study Evaluating Intensive Chemotherapy With or Without Glasdegib or Azacitidine With or Without Glasdegib In Patients With Previously Untreated Acu… | Phase 3 | Completed | 730 | National Cheng Kung University Hospital · National Taiwan University Hospital · Taipei Veterans General Hospital 等 2 家 | 2018-04-20 – 2022-01-17 |
| [NCT01721876](https://clinicaltrials.gov/study/NCT01721876) | Volasertib in Combination With Low-dose Cytarabine in Patients Aged 65 Years and Above With Previously Untreated Acute Myeloid Leukaemia, Who Are Inel… | Phase 3 | Completed | 666 | Chang-Hua Christian Hospital · National Taiwan University Hospital · Mackay Memorial Hospital | 2013-01-29 – 2021-05-28 |
| [NCT00260832](https://clinicaltrials.gov/study/NCT00260832) | Trial of Decitabine in Patients With Acute Myeloid Leukemia | Phase 3 | Completed | 485 | Changhua · Kaohsiung City · Tainan 等 1 家 | 2005-11 – 2010-12 |
| [NCT00715637](https://clinicaltrials.gov/study/NCT00715637) | Phase III Randomized Study of Amonafide (AS1413) and Cytarabine Versus Daunorubicin and Cytarabine in Patients With Secondary Acute Myeloid Leukemia (… | Phase 3 | Unknown | 420 | Chang Gung Memorial Hospital Kao Hsiung Branch · Changhua Christian Hospital (CCH) · Chinese Medical University Hospital (CMUH) 等 4 家 | 2007-06 |
| [NCT02421939](https://clinicaltrials.gov/study/NCT02421939) | A Study of ASP2215 Versus Salvage Chemotherapy in Patients With Relapsed or Refractory Acute Myeloid Leukemia (AML) With FMS-like Tyrosine Kinase (FLT… | Phase 3 | Completed | 371 | Site TW88606 · Site TW88604 · Site TW88608 等 7 家 | 2015-10-20 – 2025-02-25 |
| [NCT01564784](https://clinicaltrials.gov/study/NCT01564784) | A Study Of Inotuzumab Ozogamicin Versus Investigator's Choice Of Chemotherapy In Patients With Relapsed Or Refractory Acute Lymphoblastic Leukemia | Phase 3 | Completed | 326 | Chang Gung Medical Foundation, Kaohsiung Branch · National Taiwan University Hospital | 2012-08-02 – 2017-01-04 |
| [NCT02577406](https://clinicaltrials.gov/study/NCT02577406) | An Efficacy and Safety Study of AG-221 (CC-90007) Versus Conventional Care Regimens in Older Subjects With Late Stage Acute Myeloid Leukemia Harboring… | Phase 3 | Completed | 319 | Local Institution - 942 · Local Institution - 940 · Local Institution - 941 | 2015-12-30 – 2024-03-25 |
| [NCT03589326](https://clinicaltrials.gov/study/NCT03589326) | A Study of Ponatinib Versus Imatinib in Adults With Acute Lymphoblastic Leukemia | Phase 3 | Active Not Recruiting | 245 | Hualien Tzu Chi Hospital · China Medical University Hospital · National Cheng Kung University Hospital | 2018-10-04 – 2030-06-30 |
| [NCT06230224](https://clinicaltrials.gov/study/NCT06230224) | A Trial to Learn How Effective and Safe Odronextamab is Compared to Standard of Care for Adult Participants With Previously Treated Aggressive B-cell… | Phase 3 | Active Not Recruiting | 216 | Chang Gung Memorial Hospital - Linkou Branch · Changhua Christian Hospital · Show Chwan Memorial Hospital 等 6 家 | 2024-02-15 – 2028-05-29 |
| [NCT03069352](https://clinicaltrials.gov/study/NCT03069352) | A Study of Venetoclax in Combination With Low Dose Cytarabine Versus Low Dose Cytarabine Alone in Treatment Naive Patients With Acute Myeloid Leukemia… | Phase 3 | Completed | 211 | National Taiwan Univ Hosp /ID# 162781 · Tri-Service General Hospital /ID# 161683 · Kaohsiung Medical University /ID# 161693 | 2017-05-29 – 2025-08-21 |
| [NCT04229979](https://clinicaltrials.gov/study/NCT04229979) | Galinpepimut-S Versus Investigator's Choice of Best Available Therapy for Maintenance in AML CR2/CRp2 | Phase 3 | Active Not Recruiting | 127 | Changhua Christian Hospital · Kaohsiung Medical University Hospital · Taichung Veterans General Hospital 等 2 家 | 2021-02-08 – 2026-12 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 19 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-cytarabine-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Cytarabine 的不重複許可證共 **17 張**：有效單方 3 張、有效複方 0 張、已註銷 14 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第001879號 | 賽德薩注射劑500毫克 | 注射劑 | 輝瑞大藥廠股份有限公司 | 2028/12/04 | 急性顆粒白血病及其他急性白血病 |
| 衛署藥輸字第025603號 | 思得靈注射液 | 注射劑 | 台灣費森尤斯卡比股份有限公司 | 2027/01/11 | 抗腫瘤劑。 |
| 衛部藥輸字第028975號 | 阿糖胞苷 | （粉） | 台灣荃新股份有限公司 | 2030/06/16 | 抗腫瘤劑。 |

<details><summary><strong>已註銷</strong>（14 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第001663號</td><td>基羅塞注射液６０公絲</td><td>CYTARABINE</td><td>2007/06/23</td></tr><tr><td>衛署藥輸字第001664號</td><td>基羅塞注射液２０公絲</td><td>CYTARABINE</td><td>2007/06/23</td></tr><tr><td>衛署藥輸字第001878號</td><td>賽德薩注射劑100毫克</td><td>CYTARABINE</td><td>2019/09/25</td></tr><tr><td>衛署藥輸字第008379號</td><td>生答命注射液</td><td>CYTARABINE</td><td>1997/05/31</td></tr><tr><td>衛署藥輸字第015503號</td><td>賽達命注射劑</td><td>CYTARABINE</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第015598號</td><td>賽達命注射劑５００公絲/１０公撮</td><td>CYTARABINE</td><td>2000/10/20</td></tr><tr><td>衛署藥輸字第018002號</td><td>賽德薩滅菌粉注射劑２公克</td><td>CYTARABINE</td><td>2004/12/16</td></tr><tr><td>衛署藥輸字第018023號</td><td>賽德薩滅菌粉１公克</td><td>CYTARABINE</td><td>2010/08/24</td></tr><tr><td>衛署藥輸字第019994號</td><td>斯德律比注射液</td><td>CYTARABINE</td><td>1997/06/30</td></tr><tr><td>衛署藥輸字第020132號</td><td>賽達命注射液１００公絲/公撮</td><td>CYTARABINE</td><td>1997/09/02</td></tr><tr><td>衛署藥輸字第021695號</td><td>"賽達命" 注射液１００公絲／公撮</td><td>CYTARABINE</td><td>2017/11/07</td></tr><tr><td>衛署藥輸字第021721號</td><td>斯德律比注射液</td><td>CYTARABINE</td><td>2010/08/24</td></tr><tr><td>衛署藥輸字第023963號</td><td>賽達拉敏注射液</td><td>CYTARABINE</td><td>2018/06/07</td></tr><tr><td>衛部藥輸字第028018號</td><td>賽達賓注射液100毫克/毫升</td><td>CYTARABINE</td><td>2025/08/25</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（嘧啶類抗代謝藥物） |
| 骨髓抑制風險 | 高（文獻中高劑量 cytarabine 併用 cisplatin 可見 32% 達 IV 級骨髓抑制） |
| 致吐性分級 | 文獻提及噁心嘔吐為主要非血液毒性，詳細分級請參考原廠仿單 |
| 監測項目 | 血液學參數（CBC）、肝腎功能 |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

<!-- review:begin tw-lf-20261225-cytarabine-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Cytarabine 的資料共有 17 張許可證，其中現行有效 3 張、已註銷 14 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 2 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 輝瑞大藥廠股份有限公司 | 1 |
| 許可證持有藥商 | 台灣費森尤斯卡比股份有限公司 | 1 |
| 許可證持有藥商 | 台灣荃新股份有限公司 | 1 |
| 單複方 | 單方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-cytarabine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜的藥物－疾病禁忌關聯，非仿單文字）：腎臟疾病、肝臟疾病、胰臟炎、膽囊疾病、血小板低下、貧血、白血球低下、嗜中性白血球低下、顆粒球缺乏症、周邊神經病變、腹瀉性疾病、肺水腫、壞死性腸炎等。
- **藥物交互作用**：資料庫共收錄 365 筆。其中 Naltrexone 為中度（Moderate），Levofloxacin 為輕度（Minor），其餘列出的藥物（如 mannitol、pantoprazole、glimepiride、morphine、metformin 等）嚴重度未知。

仿單的正式警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前無臨床試驗，文獻多為非小細胞肺癌或一般化療回顧，與小細胞肺癌直接相關的證據極少，證據等級為 L4。
- 非小細胞肺癌的歷史研究中反應率偏低（約 14–18%），且高劑量方案毒性明顯，風險效益不明確。

**若要推進需要：**
- 取得 cytarabine 的作用機轉資料（MOA），補足機轉分析。
- 針對小細胞肺癌進行系統性文獻回顧，特別是 1987 年高劑量 cytarabine 研究的全文。
- 先以體外或動物模型驗證 cytarabine 對小細胞肺癌的活性，再評估是否設計早期臨床試驗。
- 評估骨髓抑制等毒性的風險控管計畫。

**其他預測適應症（供參考）：** 原始預測中另有原發性肺淋巴瘤、神經母細胞瘤等，其中神經母細胞瘤有體外證據與 3 項未能確認含 cytarabine 的試驗，可列為研究問題；其餘多為僅有模型預測的項目。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 原適應症取自 midostaurin 許可證的併用適應症 | 更正（2026-10-15 修訂，前版保留於紀錄） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 併用表「CLL 治療｜Venetoclax 併用低劑量 Ara-C」 | 報告重生後已無此錯誤（2026-10-15：新報告已無「venetoclax 併用低劑量 Ara-C 治療 CLL」的表列；原為更正） | [DailyMed：VENCLEXTA（venetoclax）美國仿單 §1](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=b118a40d-6b56-cee3-10f6-ded821a97018) |
| 2026-10-04 | 頁首證據等級 | 報告重生後已無此錯誤（2026-10-16：報告重生後頁首依新報告為 L4，此筆記的是舊版報告的重算；原為頁首等級依總覽表重算（原 L5→L3）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-10-16 | 一句話總結以併用藥物許可證呈現原適應症 | 更正 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: cytarabine prescribing information, Hospira, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e3a8c0e9-19ed-49b7-8464-11e8806f47fd) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

