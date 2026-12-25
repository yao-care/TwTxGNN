---
layout: default
title: Maraviroc
parent: 僅模型預測 (L5)
nav_order: 174
evidence_level: L5
indication_count: 10
monitor_inn: "Maraviroc"
predicted_indications: ["multiple endocrine neoplasia", "acne (disease)", "primary cutaneous T-cell lymphoma", "pediatric systemic lupus erythematosus", "primary cutaneous T-cell non-Hodgkin lymphoma", "primary cutaneous B-cell lymphoma", "candidiasis", "complement component 4a deficiency", "cytomegalovirus infection", "HER2 positive breast carcinoma"]
last_modified_at: 2026-11-20
description: "Maraviroc：預測新適應症為多發性內分泌腫瘤 (Multiple Endocrine Neoplasia)（證據等級 L5）。原適應症：與其他抗反轉錄病毒藥物併用，適用於對第一線抗反轉錄病毒藥物無法耐受或治療失敗，且只具 CCR5 趨性之 HIV-1 感染成人患者"
---

# Maraviroc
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

## Maraviroc：從 HIV-1 感染到多發性內分泌腫瘤
{: .text-alpha }

## 一句話總結

Maraviroc 是 CCR5 拮抗劑，原本用於治療僅具 CCR5 趨性之 HIV-1 感染成人患者。
TxGNN 模型預測它可能對**多發性內分泌腫瘤 (Multiple Endocrine Neoplasia)** 有效，
但目前**沒有任何臨床試驗與文獻**直接支持此方向，證據僅來自模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 與其他抗反轉錄病毒藥物併用，適用於對第一線抗反轉錄病毒藥物無法耐受或治療失敗，且只具 CCR5 趨性之 HIV-1 感染成人患者 |
| 預測新適應症 | 多發性內分泌腫瘤 (Multiple Endocrine Neoplasia) |
| TxGNN 預測分數 | 0.9982 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效單方 2／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Maraviroc 仿單（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Maraviroc是一種HIV-1抗病毒藥物。[…] Maraviroc屬於一類稱為CCR5輔助受體拮抗劑的治療藥物。Maraviroc選擇性地與存在於細胞膜上的人類趨化激素受體CCR5結合，阻止CCR5嗜性HIV-1進入細胞所必需的HIV-1 gp120與CCR5之間的交互作用。」英文原文："Maraviroc is an HIV-1 antiviral drug. […] Maraviroc is a member of a therapeutic class called CCR5 co-receptor antagonists. Maraviroc selectively binds to the human chemokine receptor CCR5 present on the cell membrane, preventing the interaction of HIV-1 gp120 and CCR5 necessary for CCR5-tropic HIV-1 to enter cells."（[DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5)，版本日期 2023-11-10；查閱日期 2026-11-19）。已知 Maraviroc 是 CCR5 拮抗劑，透過阻斷 HIV-1 進入細胞所需的 CCR5 共受體發揮抗病毒作用。

然而，目前沒有臨床或文獻證據將 CCR5 阻斷與多發性內分泌腫瘤連結起來。原適應症（病毒感染）與預測適應症（遺傳性內分泌腫瘤症候群）在疾病性質上差異很大，兩者之間的關聯目前僅來自 TxGNN 的預測。

因此，這個預測應視為待驗證的假設，而非已有支持的方向。

**其他預測適應症（供參考）：** 同一份預測清單中，另有以下適應症，皆為 L5、建議 Hold：

| 排名 | 預測適應症 | 分數 | 備註 |
|------|-----------|------|------|
| 2 | 痤瘡 (Acne) | 0.9976 | CCR5 表現於發炎性 T 細胞與巨噬細胞，但僅屬推測 |
| 3 | 原發性皮膚 T 細胞淋巴瘤 | 0.9972 | 趨化因子受體與 T 細胞皮膚歸巢相關，但僅有一篇 ACKR1 的一般性回顧 |
| 4 | 兒童全身性紅斑性狼瘡 | 0.9971 | CCR5 與自體免疫發炎相關，無 Maraviroc 專屬證據 |
| 10 | HER2 陽性乳癌 | 0.9922 | CCL5（CCR5 配體）與 trastuzumab 抗藥性相關，僅有前臨床研究 |

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無與多發性內分泌腫瘤直接相關的文獻。

<!-- review:begin tw-lt-20261225-maraviroc-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Maraviroc 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00426660](https://clinicaltrials.gov/study/NCT00426660) | Expanded Access Program for Maraviroc At Multiple Centers | Phase 3 | Completed | 1047 | Department of Infectious Disease, E-Da Hospital | 2007-02 – 2010-06 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-maraviroc-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Maraviroc 的不重複許可證共 **2 張**：有效單方 2 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第024927號 | 新特滋膜衣錠 150 毫克 | 膜衣錠 | 荷商葛蘭素史克藥廠股份有限公司台灣分公司 | 2028/12/01 | Celsentri與其他抗反轉錄病毒藥物併用，適用於對第一線抗反轉錄病毒藥物無法耐受或治療失敗，且只具CCR5趨性之HIV-1感染之成人患者。 |
| 衛署藥輸字第024928號 | 新特滋膜衣錠 300 毫克 | 膜衣錠 | 荷商葛蘭素史克藥廠股份有限公司台灣分公司 | 2028/12/01 | Celsentri與其他抗反轉錄病毒藥物併用，適用於對第一線抗反轉錄病毒藥物無法耐受或治療失敗，且只具CCR5趨性之HIV-1感染之成人患者。 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-maraviroc-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Maraviroc 的資料共有 2 張許可證，其中現行有效 2 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 2 |
| 許可證持有藥商 | 荷商葛蘭素史克藥廠股份有限公司台灣分公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-maraviroc-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共收錄 93 項交互作用，其中較重要者包括：
  - **重度**：Clarithromycin
  - **中度**：Aprepitant、Dexamethasone、Cimetidine、Eliglustat、Naltrexone、Clotrimazole、Miconazole、Rolapitant、Cobicistat、Deferasirox、Promethazine 等
- **知識圖譜標示之潛在禁忌疾病**（來自 TxGNN 知識圖譜的藥物－疾病關聯，非仿單內容）：
  - 肝臟相關：肝臟疾病、藥物性肝損傷、慢性 B 型肝炎、C 型肝炎
  - 腎臟相關：腎臟疾病、慢性腎臟病、慢性腎衰竭、末期腎病
  - 心血管相關：冠狀動脈疾病、心肌梗塞、心肌缺血、冠狀動脈血栓
  - 血壓調節相關：姿勢性低血壓、姿勢性直立心搏過速症候群、多系統萎縮症
  - 其他：膽囊疾病、膿尿輸尿管、血紅素病變、感染性疾病

詳細警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9982），但沒有任何臨床試驗或文獻支持，證據等級僅為 L5。
- 缺乏作用機轉資料，且 CCR5 阻斷與多發性內分泌腫瘤之間沒有已知的生物學連結。

**若要推進需要：**
- 補充 Maraviroc 的作用機轉資料，並建立 CCR5 與多發性內分泌腫瘤的機轉假設
- 進行前臨床研究（細胞或動物模型）驗證 CCR5 阻斷的效果
- 系統性檢索文獻與臨床試驗登記，確認是否有未被收錄的相關研究
- 若有進展，評估肝、腎、心血管風險族群及藥物交互作用（特別是 CYP3A 抑制劑如 Clarithromycin）的安全性監測計畫
- 同時可考慮優先評估證據相對較具機轉合理性的候選適應症（如 HER2 陽性乳癌、皮膚 T 細胞淋巴瘤）

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Selzentry (maraviroc) prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=3c52dddd-0457-41cd-99e0-d30d4fd00ec5) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

