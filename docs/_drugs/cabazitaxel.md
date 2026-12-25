---
layout: default
title: Cabazitaxel
parent: 僅模型預測 (L5)
nav_order: 51
evidence_level: L5
indication_count: 10
monitor_inn: "Cabazitaxel"
predicted_indications: ["female breast carcinoma", "sickle cell-hemoglobin c disease syndrome", "sickle cell-beta-thalassemia disease syndrome", "sickle cell-hemoglobin d disease syndrome", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "sickle cell-hemoglobin E disease syndrome", "HIV infectious disease", "hyperthyroidism", "neuroblastoma", "rheumatoid arthritis"]
last_modified_at: 2026-11-20
description: "Cabazitaxel：預測新適應症為女性乳癌 (Female Breast Carcinoma)（證據等級 L5）。原適應症：與 prednisone 或 prednisolone 併用治療去勢抗性轉移性前列腺癌且已接受過 docetaxel 治療者"
---

# Cabazitaxel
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

## Cabazitaxel：從去勢抗性轉移性前列腺癌到女性乳癌
{: .text-alpha }

## 一句話總結

Cabazitaxel（卡巴紫杉醇）是一種紫杉烷類（taxane）細胞毒性藥物，原本與 prednisone 或 prednisolone 併用，治療已接受過 docetaxel 的去勢抗性轉移性前列腺癌。
TxGNN 模型預測它可能對**女性乳癌 (Female Breast Carcinoma)** 有效。
目前本報告所整理的資料中**沒有已登記的臨床試驗**，文獻共 **19 篇**，多為前臨床配方研究與綜述，另有 2 篇為 GENEVIEVE 第二期研究（新輔助治療）的報告。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 與 prednisone 或 prednisolone 併用治療去勢抗性轉移性前列腺癌且已接受過 docetaxel 治療者 |
| 預測新適應症 | 女性乳癌 (Female Breast Carcinoma) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效單方 3／有效複方 0／已註銷 0） |
| 建議決策 | Proceed with Guardrails |

> 證據等級說明：有一項第二期隨機試驗（GENEVIEVE）的文獻報告，但其試驗登記資料不在本報告所整理的資料內，且未符合 L1–L3 的條件，因此依資料判定為 L4。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Cabazitaxel 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Cabazitaxel 是一種微管抑制劑。Cabazitaxel 會與微管蛋白結合，促進其組裝成微管，同時抑制其解聚。這會使微管穩定化，進而導致有絲分裂期及間期細胞功能受到抑制。」英文原文："Cabazitaxel is a microtubule inhibitor. Cabazitaxel binds to tubulin and promotes its assembly into microtubules while simultaneously inhibiting disassembly. This leads to the stabilization of microtubules, which results in the inhibition of mitotic and interphase cellular functions."（[DailyMed: Jevtana (cabazitaxel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de3d9c26-572b-4ea4-9b2d-dd58a2b3e8fa)，版本日期 2025-10-07；查閱日期 2026-11-19）。根據已知資訊，Cabazitaxel 屬於紫杉烷類微管穩定劑，透過穩定微管、阻斷有絲分裂來抑制腫瘤細胞增生。這與乳癌化療中常用的 paclitaxel、docetaxel 屬於同一類機轉。

前列腺癌與乳癌雖然器官不同，但同屬對激素與增生訊號敏感的實體瘤，且紫杉烷類在兩者中都有地位。文獻指出，cabazitaxel 受 P-glycoprotein 介導抗藥性的影響較小，對已對其他紫杉烷產生抗藥的細胞株仍有活性，這對復發或難治型乳癌具有探索價值。

現有支持證據大多是前臨床研究，例如脂質載體與奈米粒子配方在乳癌細胞株和異種移植模型中的表現，以及對三陰性乳癌免疫治療的影響。臨床方面，已有 cabazitaxel 與 capecitabine 併用於轉移性乳癌的 I/II 期研究，以及與 paclitaxel 比較的新輔助第二期研究。這些資料支持此方向值得進一步研究，但尚不足以支持臨床使用。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

下表依資料中的研究類型整理，並優先列出臨床研究，其次為綜述與前臨床研究。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [28768217](https://pubmed.ncbi.nlm.nih.gov/28768217/) | 2017 | 第二期隨機試驗 | Eur J Cancer | GENEVIEVE：比較 cabazitaxel 與每週 paclitaxel 用於 HER2 陰性（三陰性或 luminal B）乳癌的新輔助治療，主要指標為病理完全緩解率 |
| [38663168](https://pubmed.ncbi.nlm.nih.gov/38663168/) | 2024 | 第二期隨機試驗（長期追蹤） | ESMO Open | GENEVIEVE 長期結果；先前報告兩組 pCR 率有顯著差異，長期預後影響為此報告的探討重點 |
| [21339064](https://pubmed.ncbi.nlm.nih.gov/21339064/) | 2011 | 第一/二期 | Eur J Cancer | cabazitaxel 合併 capecitabine，用於經蒽環類與紫杉烷治療後惡化的轉移性乳癌，評估最大耐受劑量、安全性與活性 |
| [21076710](https://pubmed.ncbi.nlm.nih.gov/21076710/) | 2010 | Review | Drugs Today | cabazitaxel 藥物特性綜述：受 P-gp 抗藥性影響較小，常見毒性為嗜中性白血球低下與神經病變 |
| [25416788](https://pubmed.ncbi.nlm.nih.gov/25416788/) | 2015 | Review | Mol Cancer Ther | 以 MCF-7 等細胞模型研究 cabazitaxel 的抗藥機轉，其交叉抗藥性低於 paclitaxel 與 docetaxel |
| [33753567](https://pubmed.ncbi.nlm.nih.gov/33753567/) | 2021 | 前臨床 | J Immunother Cancer | cabazitaxel 作用於巨噬細胞，可改善 CD47 靶向免疫治療對三陰性乳癌的效果 |
| [30529259](https://pubmed.ncbi.nlm.nih.gov/30529259/) | 2019 | 動物 | J Control Release | 奈米粒子包覆的 cabazitaxel 在病人來源乳癌異種移植模型中，療效優於游離藥物，8 個腫瘤中有 6 個完全緩解 |
| [38562610](https://pubmed.ncbi.nlm.nih.gov/38562610/) | 2024 | 體外/前臨床 | Int J Nanomedicine | 不同聚氰基丙烯酸酯奈米粒子載藥 cabazitaxel 的前臨床療效比較 |
| [36918084](https://pubmed.ncbi.nlm.nih.gov/36918084/) | 2023 | 動物 | J Control Release | 氧化還原反應性奈米藥物合併 dasatinib，調節腫瘤與基質交互作用，用於乳癌 |
| [28504249](https://pubmed.ncbi.nlm.nih.gov/28504249/) | 2017 | 前臨床 | Acta Pharmacol Sin | 載藥高分子微胞用於治療乳癌轉移，進行體外與體內評估 |
| [30521787](https://pubmed.ncbi.nlm.nih.gov/30521787/) | 2019 | 體外 | Chem Phys Lipids | cabazitaxel 與 thymoquinone 共載脂質球，對乳癌具協同作用潛力 |
| [33360926](https://pubmed.ncbi.nlm.nih.gov/33360926/) | 2021 | 體外 | Colloids Surf B | cabazitaxel 奈米結構脂質載體在乳癌細胞株的設計與評估 |

其餘 8 篇為族群藥動學、治療藥物監測、專利與藥物遞送綜述，以及成本優化等研究，與乳癌療效的直接關聯較低，故未逐一列出。

<!-- review:begin tw-lt-20261225-cabazitaxel-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Cabazitaxel 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01308580](https://clinicaltrials.gov/study/NCT01308580) | Cabazitaxel at 20 mg/m² Compared to 25 mg/m² With Prednisone for the Treatment of Metastatic Castration Resistant Prostate Cancer | Phase 3 | Completed | 1200 | Investigational Site Number 158002 · Investigational Site Number 158003 · Investigational Site Number 158001 | 2011-04 – 2015-08 |
| [NCT01308567](https://clinicaltrials.gov/study/NCT01308567) | Cabazitaxel Versus Docetaxel Both With Prednisone in Patients With Metastatic Castration Resistant Prostate Cancer | Phase 3 | Completed | 1168 | Investigational Site Number 158004 · Investigational Site Number 158002 · Investigational Site Number 158001 等 1 家 | 2011-05-05 – 2018-05 |
| [NCT01254279](https://clinicaltrials.gov/study/NCT01254279) | Early Access to Cabazitaxel in Patients With Metastatic Hormone Refractory Prostate Cancer Previously Treated With a Docetaxel-containing Regimen | Phase 3 | Completed | 984 | Investigational Site Number 005 · Investigational Site Number 004 · Investigational Site Number 002 等 2 家 | 2010-12 – 2014-12 |
| [NCT00417079](https://clinicaltrials.gov/study/NCT00417079) | XRP6258 Plus Prednisone Compared to Mitoxantrone Plus Prednisone in Hormone Refractory Metastatic Prostate Cancer | Phase 3 | Completed | 755 | sanofi-aventis Taiwan | 2007-01 – 2009-09 |
| [NCT07213674](https://clinicaltrials.gov/study/NCT07213674) | A Study of Xaluritamig Plus Abiraterone Versus Investigator's Choice in Participants With Chemotherapy-naïve Metastatic Castration-resistant Prostate… | Phase 3 | Recruiting | 750 | Kaohsiung Medical University Chung-Ho Memorial Hospital · Taichung Veterans General Hospital · National Cheng Kung University Hospital 等 1 家 | 2025-11-28 – 2032-08-30 |
| [NCT06691984](https://clinicaltrials.gov/study/NCT06691984) | Phase 3 Study of Xaluritamig vs Cabazitaxel or Second Androgen Receptor-Directed Therapy in Participants With Progressive Metastatic Castration-Resist… | Phase 3 | Active Not Recruiting | 707 | Kaohsiung Medical University Chung-Ho Memorial Hospital · Taichung Veterans General Hospital · National Cheng Kung University Hospital 等 2 家 | 2024-12-09 – 2029-07-30 |
| [NCT07611110](https://clinicaltrials.gov/study/NCT07611110) | AZD2265 Compared With Standard of Care in PSMA-positive Metastatic Castration-resistant Prostate Cancer (VECTRA-01) | Phase 3 | Recruiting | 670 | Research Site | 2026-05-04 – 2030-06-06 |
| [NCT06353386](https://clinicaltrials.gov/study/NCT06353386) | Substudy 01A: Safety and Efficacy of Opevesostat (MK-5684)-Based Treatment Combinations or Opevesostat Alone in Participants With Metastatic Castratio… | Phase 1/2 | Active Not Recruiting | 220 | Chang Gung Memorial Hospital at Kaohsiung-Oncology and Hematology ( Site 1704) · China Medical University Hospital ( Site 1703) · Taipei Veterans General Hospital ( Site 1701) 等 1 家 | 2024-05-20 – 2029-01-15 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 8 筆，表上列出 8 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-cabazitaxel-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Cabazitaxel 的不重複許可證共 **3 張**：有效單方 3 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第025633號 | 去癌達注射劑 | 注射劑 | 賽諾菲股份有限公司 | 2027/02/28 | 與prednisone或prednisolone併用治療去勢抗性轉移性前列腺癌且已接受過docetaxel治療者。 |
| 衛部藥製字第060198號 | "永信"卡巴紫杉醇 | （粉） | 永信藥品工業股份有限公司 | 2028/11/14 | 抗腫瘤藥及免疫製劑。 |
| 衛部藥輸字第028989號 | 卡巴瑞德注射劑 | 注射劑 | 台灣瑞迪博士有限公司 | 2030/07/02 | 與prednisone或prednisolone併用治療去勢抗性轉移性前列腺癌且已接受過docetaxel治療者。 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（紫杉烷類微管穩定劑） |
| 骨髓抑制風險 | 高（文獻指出嗜中性白血球低下是主要毒性；知識圖譜也列出嗜中性白血球低下、白血球低下、血小板低下、貧血等相關禁忌疾病） |
| 致吐性分級 | 請參考原廠仿單 |
| 監測項目 | 全血球計數（含分類）、肝腎功能、膽紅素 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

<!-- review:begin tw-lf-20261225-cabazitaxel-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Cabazitaxel 的資料共有 3 張許可證，其中現行有效 3 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 2 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 賽諾菲股份有限公司 | 1 |
| 許可證持有藥商 | 永信藥品工業股份有限公司 | 1 |
| 許可證持有藥商 | 台灣瑞迪博士有限公司 | 1 |
| 單複方 | 單方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-cabazitaxel-1 -->

## 安全性考量

- **知識圖譜標示的相關禁忌疾病**（來自 TxGNN 知識圖譜，並非仿單內容）：腎臟疾病、肝臟疾病、膽囊疾病、膿輸尿管、血小板低下、嗜中性白血球低下、顆粒球缺乏症、貧血（含巨球性貧血）、高膽紅素血症（含遺傳性與 Gilbert 症候群）、白血球低下。
- **藥物交互作用**：資料庫共有 276 筆交互作用。列為 Major 的包括：
  - Deferiprone
  - Samarium (153Sm) lexidronam

  Moderate 的包括：
  - Aprepitant
  - Clarithromycin
  - Clotrimazole
  - Metronidazole
  - Miconazole
  - Rosuvastatin
  - Simvastatin
  - Ticagrelor
  - Cobicistat
  - Deferasirox
  - 其他

  其中多數屬於 CYP3A 相關的抑制劑或受質，或可能加重骨髓抑制的藥物。
- 其他警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
- 機轉上與現有乳癌紫杉烷類化療一致，且已有 GENEVIEVE 第二期隨機研究和第一/二期併用研究，使此方向有臨床探索基礎。
- 但目前沒有已登記的臨床試驗，證據多為前臨床研究，毒性（尤其骨髓抑制）也較明顯，因此只適合在有安全防護的前提下推進研究，不建議直接用於臨床。

**若要推進需要：**
- 完整取得並審閱 GENEVIEVE 的療效與安全性結果，確認相對於 paclitaxel 的獲益與風險。
- 補充作用機轉資料（MOA）。
- 設計以特定乳癌亞型（如三陰性乳癌或紫杉烷抗藥族群）為對象的第二期以上試驗。
- 建立骨髓抑制與感染風險監測計畫，以及 CYP3A 交互作用管理。
- 評估目標族群的肝腎功能與血液學條件，並確認在台灣使用的法規途徑（仿單外使用或新增適應症）。

**其他預測適應症備註：** 排名第 2–10 的預測（鐮狀細胞相關血紅素病變、HIV、甲狀腺機能亢進、神經母細胞瘤、類風濕性關節炎）目前都只有模型預測，沒有臨床或文獻證據，且多數缺乏合理的機轉連結，建議維持 Hold。神經母細胞瘤在抗有絲分裂機轉上有可能性，但仍需前臨床資料支持。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L4」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Jevtana (cabazitaxel) prescribing information, Sanofi-Aventis U.S. LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=de3d9c26-572b-4ea4-9b2d-dd58a2b3e8fa) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 8 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

