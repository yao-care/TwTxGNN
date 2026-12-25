---
layout: default
title: Mitomycin
parent: 僅模型預測 (L5)
nav_order: 184
evidence_level: L5
indication_count: 10
monitor_inn: "mitomycin"
predicted_indications: ["solid pseudopapillary carcinoma of pancreas", "osteoclastic giant cell tumor of pancreas", "pancreatic carcinoma with mixed differentiation", "pancreatic intraductal papillary-mucinous carcinoma", "mixed ductal-endocrine carcinoma of pancreas", "pancreatic signet ring cell adenocarcinoma", "undifferentiated pancreatic carcinoma", "malignant exocrine pancreas neoplasm", "pancreatic intraductal papillary-mucinous neoplasm", "pancreatic acinar cell cystadenocarcinoma"]
last_modified_at: 2026-11-20
description: "Mitomycin：預測新適應症為胰臟實體假乳突癌 (Solid Pseudopapillary Carcinoma of Pancreas)（證據等級 L5）。原適應症：胃癌、膀胱癌（灌注使用）、肺癌、肉瘤、白血病等症狀之緩解"
---

# Mitomycin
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

## Mitomycin：從胃癌、膀胱癌到胰臟實體假乳突癌
{: .text-alpha }

## 一句話總結

Mitomycin（密多邁杏）是一種 DNA 交聯型的細胞毒性抗腫瘤藥物，在台灣核准用於胃癌、膀胱癌（灌注使用）、肺癌、肉瘤、白血病等症狀的緩解。
TxGNN 模型預測它可能對**胰臟實體假乳突癌 (Solid Pseudopapillary Carcinoma of Pancreas)** 有效，但目前**沒有相關臨床試驗與文獻**支持，證據僅來自模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 胃癌、膀胱癌（灌注使用）、肺癌、肉瘤、白血病等症狀之緩解 |
| 預測新適應症 | 胰臟實體假乳突癌 (Solid Pseudopapillary Carcinoma of Pancreas) |
| TxGNN 預測分數 | 0.9986 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 1 張／共 9 張） |
| 許可證數 | 9 張（有效單方 1／有效複方 0／已註銷 8） |
| 建議決策 | Hold |

<!-- review:begin mitomycin-pancreatic-intraductal-papillary-mucinou-known-use-rereview-result-2026-11-03 -->

> **重審結果（2026-11-03）**：**撤回**（證據等級 本頁未列等級（僅在預測清單）→撤回（已核准用途，不列新適應症等級））。pancreatic intraductal papillary-mucinous carcinoma、胰臟印戒細胞腺癌 (pancreatic signet ring cell adenocarcinoma)、malignant exocrine pancreas neoplasm是本頁預測清單中的預測（正文未展開），但它是已核准用途，不是新適應症：mitomycin 美國仿單核准用於播散性胃腺癌或胰臟腺癌（與其他核准化療併用）；胰臟外分泌惡性腫瘤與胰臟腺癌是同一疾病，導管內乳突黏液性癌與印戒細胞腺癌是胰臟腺癌的亞型。依站方 2026-11-03 的已核准用途排除原則（任一國官方仿單或許可證核准的用途即視為已知用途，不列為老藥新用預測），撤回這筆預測；模型預測原文保留不改寫。依據：[US FDA label (DailyMed)：MITOMYCIN INJECTION, POWDER, LYOPHILIZED, FOR SOLUTION [MEITHEAL PHARMACEUTICALS INC.]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9dd0e3f2-0938-4c57-8d09-040b5405b44f)。

<!-- review:end mitomycin-pancreatic-intraductal-papillary-mucinou-known-use-rereview-result-2026-11-03 -->

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Mitomycin 仿單（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Mitomycin選擇性抑制去氧核糖核酸（DNA）的合成。鳥嘌呤及胞嘧啶的含量與mitomycin所誘導的交聯程度相關。在高藥物濃度下，細胞的RNA及蛋白質合成亦受到抑制。」英文原文："Mitomycin selectively inhibits the synthesis of deoxyribonucleic acid (DNA). The guanine and cytosine content correlates with the degree of mitomycin-induced cross-linking. At high concentrations of the drug, cellular RNA and protein synthesis are also suppressed."（[DailyMed: Mutamycin (mitomycin) prescribing information, Accord BioPharma Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbf0f6ba-3a53-4791-9a85-5c6b271eeb8e)，版本日期 2025-03-12；查閱日期 2026-11-19）。根據已知資訊，Mitomycin 屬於 DNA 交聯型烷化劑，是一種需經生物還原活化的細胞毒性藥物，能抑制增生中腫瘤細胞的 DNA 複製。這類廣譜的抗增生作用，在機轉上有可能延伸到胰臟上皮來源的腫瘤。

本次 TxGNN 模型（深度學習）的前 10 名預測皆為胰臟腫瘤，主要預測為胰臟實體假乳突癌（胰臟實體假乳突癌，solid pseudopapillary carcinoma of pancreas），分數 0.9986；其餘分數介於 0.9982 至 0.9986。這些分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據。

不過，這些連結目前只建立在模型預測上。就實體假乳突癌而言，沒有任何臨床或文獻證據顯示 Mitomycin 對其有效，因此只能視為待驗證的假說。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對首位預測（實體假乳突癌）目前無相關文獻。

以下為同屬胰臟腫瘤的其他預測項目所檢索到的文獻，僅供背景參考，均未直接證明 Mitomycin 的療效：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [15983445](https://pubmed.ncbi.nlm.nih.gov/15983445/) | 2005 | Case series | Pancreatology | 偽黏液性腹膜瘤合併胰臟導管內乳突黏液性腫瘤的個案，以腹腔內溫熱化療灌注處理；並未提供 Mitomycin 對該疾病的療效證據 |
| [8361472](https://pubmed.ncbi.nlm.nih.gov/8361472/) | 1993 | Cohort | Nihon Geka Gakkai Zasshi | 胰臟癌切除後，在免疫化學療法（含 Tegafur、Mitomycin 等）上加用 Tamoxifen；重點在荷爾蒙治療，不能直接支持 Mitomycin |
| [10897253](https://pubmed.ncbi.nlm.nih.gov/10897253/) | 2000 | Review | Strahlenther Onkol | 導管型胰臟癌的術後輔助與術前放化療回顧 |
| [2695183](https://pubmed.ncbi.nlm.nih.gov/2695183/) | 1989 | Review | Bull Cancer | 原發部位不明腫瘤的診斷與治療，與 Mitomycin 無特定關聯 |

---

<!-- review:begin tw-lt-20261225-mitomycin-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Mitomycin 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT04241185](https://clinicaltrials.gov/study/NCT04241185) | Efficacy and Safety of Pembrolizumab (MK-3475) in Combination With Chemoradiotherapy (CRT) Versus CRT Alone in Muscle-invasive Bladder Cancer (MIBC) (… | Phase 3 | Active Not Recruiting | 520 | Chi Mei Medical Center ( Site 0215) · Kaohsiung Chang Gung Memorial Hospital ( Site 0209) · Taichung Veterans General Hospital ( Site 0213) 等 4 家 | 2020-05-19 – 2031-11-01 |
| [NCT00201396](https://clinicaltrials.gov/study/NCT00201396) | A Multicenter Trial Comparing Induction C/T Followed by CCRT v.s. CCRT Alone in Stage IV Nasopharyngeal Carcinoma | Phase 3 | Completed | 480 | Kaohsiung Medical University Hospital · China Medical University Hospital · National Taiwan University Hospital 等 1 家 | 2003-08 – 2011-12 |
| [NCT07566156](https://clinicaltrials.gov/study/NCT07566156) | Enfortumab Vedotin in Combination With Pembrolizumab vs. Concurrent Chemoradiotherapy (cCRT) in People With Muscle Invasive Bladder Cancer (EV-309) | Phase 3 | Recruiting | 390 | Site TW01117 · Site TW01136 | 2026-05-11 – 2032-02-29 |
| [NCT04172675](https://clinicaltrials.gov/study/NCT04172675) | A Study of Erdafitinib Versus Investigator Choice of Intravesical Chemotherapy in Participants Who Received Bacillus Calmette-Guérin (BCG) and Recurre… | Phase 2 | Completed | 107 | Kaohsiung Medical University Chung Ho Memorial Hospital · China Medical University Hospital · Taichung Veterans General Hospital 等 3 家 | 2020-02-28 – 2025-02-27 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 4 筆，表上列出 4 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-mitomycin-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Mitomycin 的不重複許可證共 **9 張**：有效單方 1 張、有效複方 0 張、已註銷 8 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（1 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第028315號 | 密多邁杏凍晶注射劑 | 凍晶注射劑 | 韋淳貿易股份有限公司 | 2027/05/26 | 胃癌、膀胱癌（灌注使用）、肺癌、肉瘤、白血病等症狀之緩解。 |

<details><summary><strong>已註銷</strong>（8 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥輸字第003510號</td><td>排多癌錠</td><td>MITOMYCIN C</td><td>1999/09/22</td></tr><tr><td>內衛藥輸字第003756號</td><td>排多癌針</td><td>MITOMYCIN C</td><td>1985/08/09</td></tr><tr><td>衛署藥輸字第008190號</td><td>排多癌注射劑１０公絲</td><td>MITOMYCIN C</td><td>1988/03/25</td></tr><tr><td>衛署藥輸字第013731號</td><td>排多癌注射劑</td><td>MITOMYCIN C</td><td>1988/03/25</td></tr><tr><td>衛署藥輸字第016381號</td><td>排多癌注射劑１０公絲</td><td>MITOMYCIN C</td><td>1995/12/08</td></tr><tr><td>衛署藥輸字第016382號</td><td>排多癌注射劑</td><td>MITOMYCIN C</td><td>1995/12/08</td></tr><tr><td>衛署藥輸字第021025號</td><td>排多癌注射劑</td><td>MITOMYCIN C</td><td>2016/05/30</td></tr><tr><td>衛署藥輸字第021026號</td><td>"協和" 排多癌注射劑１０公絲</td><td>MITOMYCIN C</td><td>2025/06/11</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（DNA 交聯烷化劑，抗腫瘤抗生素類） |
| 骨髓抑制風險 | 高（知識圖譜顯示與血小板低下、白血球低下、貧血等血液學疾病有禁忌關聯） |
| 致吐性分級 | 中度 |
| 監測項目 | CBC（含血小板與分類）、腎功能、肝功能 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

詳細警語請參考原廠仿單。

---

<!-- review:begin tw-lf-20261225-mitomycin-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Mitomycin 的資料共有 9 張許可證，其中現行有效 1 張、已註銷 8 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 凍晶注射劑 | 1 |
| 許可證持有藥商 | 韋淳貿易股份有限公司 | 1 |
| 單複方 | 單方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 1 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-mitomycin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌關聯疾病**（來自 TxGNN 知識圖譜，並非仿單內容）：腎臟疾病、膿尿輸尿管、血小板低下、凝血疾病、貧血、巨球性貧血、白血球低下、溶血尿毒症候群（含典型）、充血性心衰竭、心臟衰竭、口腔炎。
- **藥物交互作用**：共查得 193 筆，主要例子如下：
  - **Major**：Deferiprone、Samarium (153Sm) lexidronam
  - **Moderate**：Palifermin、Strontium chloride Sr-89、Fostamatinib
  - **Minor**：Levofloxacin
  - 其餘（如 Warfarin、Dexamethasone、Ondansetron 等）等級未知，需進一步確認。

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9986），但沒有任何臨床試驗或直接文獻支持，證據等級為 L5。
- 實體假乳突癌通常以手術為主，Mitomycin 的角色缺乏依據；同時 Mitomycin 骨髓抑制風險高、安全性負擔大，現階段不宜推進。

**若要推進需要：**
- 補齊作用機轉（MOA）資料，釐清與胰臟腫瘤的機轉連結。
- 系統性搜尋 Mitomycin 用於各類胰臟腫瘤（特別是胰臟腺癌、胰臟印戒細胞腺癌）的臨床與前臨床證據。
- 進行前臨床研究（如細胞株或類器官試驗）驗證對實體假乳突癌的敏感性。
- 取得完整的仿單警語、禁忌症與血液毒性監測計畫。
- 評估各預測項目的優先順序，並考慮改以證據較多的胰臟癌亞型作為驗證起點。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-03 | pancreatic intraductal papillary-mucinous carcinoma、胰臟印戒細胞腺癌 (pancreatic signet ring cell adenocarcinoma)、malignant exocrine pancreas neoplasm：疑為已核准用途，標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [US FDA label (DailyMed)：MITOMYCIN INJECTION, POWDER, LYOPHILIZED, FOR SOLUTION [MEITHEAL PHARMACEUTICALS INC.]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9dd0e3f2-0938-4c57-8d09-040b5405b44f) |
| 2026-11-03 | pancreatic intraductal papillary-mucinous carcinoma、胰臟印戒細胞腺癌 (pancreatic signet ring cell adenocarcinoma)、malignant exocrine pancreas neoplasm預測重審結果（已核准用途，撤回） | 重審：撤回，證據等級 本頁未列等級（僅在預測清單）→撤回（已核准用途，不列新適應症等級） | [US FDA label (DailyMed)：MITOMYCIN INJECTION, POWDER, LYOPHILIZED, FOR SOLUTION [MEITHEAL PHARMACEUTICALS INC.]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=9dd0e3f2-0938-4c57-8d09-040b5405b44f) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Mutamycin (mitomycin) prescribing information, Accord BioPharma Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=cbf0f6ba-3a53-4791-9a85-5c6b271eeb8e) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 1 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 4 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

