---
layout: default
title: Zanubrutinib
parent: 僅模型預測 (L5)
nav_order: 311
evidence_level: L5
indication_count: 6
last_modified_at: 2026-11-20
description: "Zanubrutinib：預測新適應症為骨髓性白血病 (Myeloid Leukemia)（證據等級 L5）。原適應症：先前曾接受至少一種治療的被套細胞淋巴瘤 (MCL) 成人病人（另含 WM、MZL、CLL/SLL、FL 等適應症）"
monitor_inn: "Zanubrutinib"
predicted_indications: ["myeloid leukemia", "vertebral anomalies and variable endocrine and T-cell dysfunction", "ganglioneuroblastoma (disease)", "retroperitoneal neoplasm", "Ewing sarcoma", "neuroblastoma"]
---

# Zanubrutinib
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

## Zanubrutinib：從被套細胞淋巴瘤等 B 細胞惡性腫瘤到骨髓性白血病
{: .text-alpha }

## 一句話總結

Zanubrutinib（百悅澤）是一種 BTK 抑制劑，原本用於被套細胞淋巴瘤、華氏巨球蛋白血症、邊緣區淋巴瘤、慢性淋巴球性白血病/小淋巴球性淋巴瘤及濾泡性淋巴瘤。
TxGNN 模型預測它可能對**骨髓性白血病 (Myeloid Leukemia)** 有效，但目前僅有 **1 個間接相關的 Phase 1 試驗**，且現有文獻多為 B 細胞惡性腫瘤的研究，**尚無直接證據**支持骨髓性白血病。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 先前曾接受至少一種治療的被套細胞淋巴瘤 (MCL) 成人病人（另含 WM、MZL、CLL/SLL、FL 等適應症） |
| 預測新適應症 | 骨髓性白血病 (Myeloid Leukemia) |
| TxGNN 預測分數 | 0.9965 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效單方 2／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Zanubrutinib 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Zanubrutinib 是布魯頓氏酪胺酸激酶（BTK）的小分子抑制劑。Zanubrutinib 與 BTK 活性部位中的一個半胱胺酸殘基形成共價鍵，進而抑制 BTK 活性。BTK 是 B 細胞抗原受體（BCR）及細胞激素受體路徑的訊息傳遞分子。」英文原文："Zanubrutinib is a small-molecule inhibitor of Bruton's tyrosine kinase (BTK). Zanubrutinib forms a covalent bond with a cysteine residue in the BTK active site, leading to inhibition of BTK activity. BTK is a signaling molecule of the B-cell antigen receptor (BCR) and cytokine receptor pathways."（[DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902)，版本日期 2026-09-04；查閱日期 2026-11-19）。根據已知資訊，Zanubrutinib 是選擇性 BTK 抑制劑，可阻斷惡性 B 細胞中的 B 細胞受體訊號傳遞，在多種 B 細胞惡性腫瘤中的療效已被證實。

BTK 在骨髓系細胞中也有表現，因此在機轉上對骨髓性白血病有一定的合理性，但這仍屬未經證實的推測。目前提供的臨床證據全部集中在 B 細胞惡性腫瘤（如 CLL/SLL、WM），並非骨髓性白血病。

因此，這項預測主要來自模型分數與血液惡性腫瘤的共通特性，仍需實際研究驗證。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT05665530](https://clinicaltrials.gov/study/NCT05665530) | Phase 1 | 完成 | 86 | 評估 CDK9 抑制劑 PRT2527 單用，或與 zanubrutinib、venetoclax 併用於復發/難治性血液惡性腫瘤的安全性與初步療效；並未直接測試 zanubrutinib 於骨髓性白血病 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39647999](https://pubmed.ncbi.nlm.nih.gov/39647999/) | 2025 | RCT | J Clin Oncol | SEQUOIA 試驗中位 5 年追蹤：zanubrutinib 對比 bendamustine＋rituximab 用於初治 CLL/SLL |
| [36400069](https://pubmed.ncbi.nlm.nih.gov/36400069/) | 2023 | Cohort | Lancet Haematol | Phase 2 單臂研究：對先前 BTK 抑制劑不耐受的 B 細胞惡性腫瘤患者 |
| [40334067](https://pubmed.ncbi.nlm.nih.gov/40334067/) | 2025 | Cohort | Blood Adv | 對 ibrutinib/acalabrutinib 不耐受的 CLL/SLL 患者，zanubrutinib 耐受性良好且有效（更新結果） |
| [40829104](https://pubmed.ncbi.nlm.nih.gov/40829104/) | 2026 | Cohort | Blood Adv | 跨試驗分析 del(17p)/TP53 異常的 CLL/SLL 患者之療效與安全性 |
| [34959482](https://pubmed.ncbi.nlm.nih.gov/34959482/) | 2021 | Review | Pharmaceutics | 慢性白血病（CML、CLL）的酪胺酸激酶抑制劑治療回顧 |
| [36402930](https://pubmed.ncbi.nlm.nih.gov/36402930/) | 2023 | Review | Leukemia | BTK 抑制劑用於華氏巨球蛋白血症的治療 |
| [37150651](https://pubmed.ncbi.nlm.nih.gov/37150651/) | 2023 | Review | Clin Lymphoma Myeloma Leuk | 接受 BTK 抑制劑患者的 B 型肝炎病毒再活化 |
| [42192981](https://pubmed.ncbi.nlm.nih.gov/42192981/) | 2026 | Review | Cancers | BTK 抑制劑於 CLL 的免疫悖論：低 γ 球蛋白血症與感染風險 |

以上文獻皆以 B 細胞惡性腫瘤為主，並無直接針對骨髓性白血病的研究。

<!-- review:begin tw-lt-20261225-zanubrutinib-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Zanubrutinib 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04170283](https://clinicaltrials.gov/study/NCT04170283) | A Study to Evaluate Long-term Safety of Zanubrutinib Regimens in Participants With B-Cell Malignancies Who Participated in BeiGene Parent Studies of Z… | Phase 3 | Active Not Recruiting | 955 | Taipei Medical University Shuang Ho Hospital | 2020-01-16 – 2026-12-31 |
| [NCT03336333](https://clinicaltrials.gov/study/NCT03336333) | A Study Comparing Zanubrutinib With Bendamustine Plus Rituximab in Participants With Previously Untreated CLL or SLL | Phase 3 | Active Not Recruiting | 590 | Hualien Tzu Chi Hospital · Taipei Medical University Shuang Ho Hospital · National Taiwan University Hospital East Campus | 2017-10-31 – 2027-10-31 |
| [NCT04002297](https://clinicaltrials.gov/study/NCT04002297) | A Study to Investigate the Efficacy of Zanubrutinib Plus Rituximab Compared With Bendamustine Plus Rituximab in Adults With Previously Untreated Mantl… | Phase 3 | Active Not Recruiting | 510 | National Cheng Kung University Hospital · Chi Mei Hospital Liouying · Tri Service General Hospital | 2019-08-20 – 2031-09-30 |
| [NCT04662255](https://clinicaltrials.gov/study/NCT04662255) | Study of BTK Inhibitor LOXO-305 Versus Approved BTK Inhibitor Drugs in Patients With Mantle Cell Lymphoma (MCL) | Phase 3 | Active Not Recruiting | 500 | Tri-Service General Hospital · Chang Gung Memorial Hospital - Chiayi · Kaohsiung Medical University Chung-Ho Memorial Hospital 等 5 家 | 2021-04-08 – 2030-06 |
| [NCT03332017](https://clinicaltrials.gov/study/NCT03332017) | A Study Comparing Obinutuzumab and BGB-3111 Versus Obinutuzumab Alone in Treating R/R Follicular Lymphoma | Phase 2 | Completed | 217 | Kaohsiung Medical University Chung Ho Memorial Hospital · National Cheng Kung University Hospital · Taipei Medical University Shuang Ho Hospital 等 1 家 | 2017-11-14 – 2024-12-27 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 5 筆，表上列出 5 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-zanubrutinib-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Zanubrutinib 的不重複許可證共 **2 張**：有效單方 2 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第028160號 | 百悅澤膠囊80毫克 | 膠囊劑 | 臺灣百濟神州有限公司 | 2031/09/15 | 1. 適用於先前曾接受至少一種治療的被套細胞淋巴瘤(Mantle Cell Lymphoma, MCL)成人病人。 2. 適用於先前曾接受至少一種治療的華氏巨球蛋白血症(Walde… |
| 衛部藥輸字第029233號 | 百悅澤膜衣錠160毫克 | 膜衣錠 | 臺灣百濟神州有限公司 | 2031/10/01 | 1.適用於先前曾接受至少一種治療的被套細胞淋巴瘤(Mantle Cell Lymphoma, MCL)成人病人。 2.適用於治療華氏巨球蛋白血症(Waldenström’s Mac… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 標靶藥物（BTK 抑制劑） |
| 骨髓抑制風險 | 請參考原廠仿單的警語與注意事項 |
| 致吐性分級 | 請參考原廠仿單的警語與注意事項 |
| 監測項目 | 請參考原廠仿單的警語與注意事項（一般建議包含 CBC 等血液學參數） |
| 處置防護 | 請參考原廠仿單的警語與注意事項 |

<!-- review:begin tw-lf-20261225-zanubrutinib-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Zanubrutinib 的資料共有 2 張許可證，其中現行有效 2 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膠囊劑 | 1 |
| 劑型 | 膜衣錠 | 1 |
| 許可證持有藥商 | 臺灣百濟神州有限公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-zanubrutinib-1 -->

## 安全性考量

- **藥物交互作用**：本報告資料共彙整 159 筆交互作用，其中列出的主要項目包括：
  - 嚴重（Major）：Aprepitant、Acetylsalicylic acid（阿斯匹靈）、Dexamethasone、Clarithromycin、Cobicistat、Deferasirox、Deferiprone、Samarium (153Sm) lexidronam、Ibritumomab tiuxetan、Tositumomab (I-131)
  - 中度（Moderate）：Cimetidine、Miconazole、Clotrimazole 等
- **其他需注意事項**：文獻指出 BTK 抑制劑可能與 B 型肝炎病毒再活化及感染風險升高（含低 γ 球蛋白血症）有關。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- TxGNN 分數雖高（0.9965），但目前沒有任何直接針對骨髓性白血病的臨床試驗或文獻；唯一的試驗為間接相關的 Phase 1 研究，文獻也全在 B 細胞惡性腫瘤。證據等級僅為 L4，機轉上的合理性尚未被證實。

**若要推進需要：**
- 取得詳細的作用機轉資料（MOA），並釐清 BTK 在骨髓性白血病（如 AML）中的實際作用
- 前臨床研究（細胞株或動物模型）驗證 zanubrutinib 對骨髓性白血病的活性
- 針對特定骨髓性白血病亞型設計早期臨床試驗
- 針對血液惡性腫瘤病人建立交互作用與感染（含 B 型肝炎再活化）的監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | BTK IC50 寫約 20 nM | 報告重生後已無此錯誤（2026-10-15：新報告未再寫 BTK IC50 約 20 nM；原為更正） | [EMA：Brukinsa（zanubrutinib）EPAR 公開評估報告（EMA/627600/2021），Primary pharmacodynamics](https://www.ema.europa.eu/en/documents/assessment-report/brukinsa-epar-public-assessment-report_en.pdf) |
| 2026-10-04 | 頁首證據等級 | 報告重生後已無此錯誤（2026-10-16：報告重生後頁首依新報告為 L4，此筆記的是舊版報告的重算；原為頁首等級依總覽表重算（原 L5→L2）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L4」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Brukinsa (zanubrutinib) prescribing information, BeOne Medicines USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3e08fe23-d70e-424c-bc51-1222e320f902) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 5 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

