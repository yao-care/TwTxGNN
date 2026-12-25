---
layout: default
title: Omalizumab
parent: 僅模型預測 (L5)
nav_order: 199
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-20
description: "Omalizumab：預測新適應症為支氣管炎 (Bronchitis)（證據等級 L5）。原適應症：過敏性氣喘附加療法（重度持續過敏性氣喘，需證實為 IgE 媒介型）"
monitor_inn: "Omalizumab"
predicted_indications: ["bronchitis", "atopic eczema", "obstructive lung disease", "dermatitis", "bronchial neoplasm (disease)", "acne keloid", "acrodermatitis chronica atrophicans", "hydroa vacciniforme, familial", "neonatal dermatomyositis", "secondary interstitial lung disease specific to childhood associated with a connective tissue disease"]
---

# Omalizumab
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

## Omalizumab：從過敏性氣喘到支氣管炎
{: .text-alpha }

## 一句話總結

Omalizumab（抗 IgE 單株抗體）原本用於重度過敏性氣喘、慢性鼻竇炎併鼻息肉及慢性自發性蕁麻疹的附加療法。
TxGNN 模型預測它可能對**支氣管炎 (Bronchitis)** 有效，目前有 **2 個臨床試驗**和 **7 篇文獻**與此方向相關。
這些證據多來自氣喘或氣喘合併 COPD 的族群，屬間接支持。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 過敏性氣喘附加療法（重度持續過敏性氣喘，需證實為 IgE 媒介型）；慢性鼻竇炎併鼻息肉附加療法；慢性自發性蕁麻疹附加療法 |
| 預測新適應症 | 支氣管炎 (Bronchitis) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效單方 3／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

<!-- review:begin omalizumab-obstructive-lung-disease-known-use-rereview-result-2026-11-03 -->

> **重審結果（2026-11-03）**：**撤回**（證據等級 本頁未列等級（僅在預測清單）→撤回（已核准用途，不列新適應症等級））。obstructive lung disease（阻塞性肺病）是本頁預測清單中的預測（正文未展開），但它是已核准用途，不是新適應症：omalizumab 美國仿單與台灣有效許可證都核准用於中重度持續性過敏性氣喘；阻塞性肺病是氣喘的上位概念。依站方 2026-11-03 的已核准用途排除原則（任一國官方仿單或許可證核准的用途即視為已知用途，不列為老藥新用預測），撤回這筆預測；模型預測原文保留不改寫。依據：[US FDA label (DailyMed)：XOLAIR (OMALIZUMAB) INJECTION, SOLUTION XOLAIR PFS (OMALIZUMAB) INJECTION, SOLUTION XOLAIR (OMALIZUMAB) INJECTION, SOLUT](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7f6a2191-adfb-48b9-9bfa-0d9920479f0d)；[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end omalizumab-obstructive-lung-disease-known-use-rereview-result-2026-11-03 -->

<!-- review:begin omalizumab-bronchitis-level-rereview-result-2026-11-04 -->

> **重審結果（2026-11-04）**：**降級**（證據等級 L4→L5）。本頁引用的 [NCT02049294](https://clinicaltrials.gov/study/NCT02049294) 已完成，但沒有公布結果（ClinicalTrials.gov 沒有 posted results、PubMed 沒有發表）；其餘文獻是氣喘或氣喘合併 COPD 的研究、回顧，以及一篇與本藥療效無關的塑型性支氣管炎個案。依用戶 2026-11-04 決定：已完成但沒有公布結果（PubMed 沒有發表、ClinicalTrials.gov 沒有 posted results）的登記試驗一律不算證據，只看已發表的結果。本藥沒有已發表的支氣管炎研究，證據等級改為 L5（撤回同日稍早的 L4→L2 升級）；原文與文獻保留不動。本頁證據等級已依重審結果更新，原值列在下方查核紀錄。依據：[TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/)；[ClinicalTrials.gov：Study of the Steroid Sparing Effect of Xolair (Omalizumab) in Patients With Persistent Eosinophilic Bronchitis（NCT02049294）](https://clinicaltrials.gov/study/NCT02049294)。

<!-- review:end omalizumab-bronchitis-level-rereview-result-2026-11-04 -->

## 為什麼這個預測合理？

根據美國 FDA 核准的 Omalizumab 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「氣喘、伴有鼻息肉的慢性鼻竇炎及IgE介導的食物過敏：Omalizumab產品可抑制IgE與肥大細胞、嗜鹼性球及樹突細胞表面的高親和力IgE受體（FcεRI）結合，導致這些細胞上的FcεRI下調。在過敏性氣喘患者中，使用omalizumab產品治療可抑制IgE介導的發炎反應，證據為血液及組織中的嗜酸性球減少，以及包括IL-4、IL-5及IL-13在內的發炎介質減少。」英文原文："Asthma, Chronic Rhinosinusitis with Nasal Polyps, and IgE-Mediated Food Allergy Omalizumab products inhibit the binding of IgE to the high-affinity IgE receptor (FcεRI) on the surface of mast cells, basophils, and dendritic cells, resulting in FcεRI down-regulation on these cells. In allergic asthmatics, treatment with omalizumab products inhibit IgE-mediated inflammation, as evidenced by reduced blood and tissue eosinophils and reduced inflammatory mediators, including IL-4, IL-5, and IL-13."（[DailyMed: Omlyclo (omalizumab-igec) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dbd8709f-1636-45d9-ba94-5a3bc5f22f84)，版本日期 2026-10-06；查閱日期 2026-11-19）。根據文獻與資料，Omalizumab 是一種人源化單株抗體，可結合游離 IgE，降低 IgE 與肥大細胞、嗜鹼性球上 FcεRI 受體的結合，進而減少過敏介質釋放與氣道發炎。

原適應症（過敏性氣喘）與支氣管炎同屬下呼吸道疾病，氣道發炎是共通的病理環節。從機轉推論，若支氣管炎的發炎有 IgE 或過敏成分，例如嗜酸性球性支氣管炎，抗 IgE 治療才有可能發揮作用。

不過，目前的證據都是間接的。相關試驗和文獻主要來自氣喘或氣喘合併 COPD 的族群，並非一般感染性或慢性支氣管炎。這個預測目前較適合視為待驗證的研究假說。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT02049294](https://clinicaltrials.gov/study/NCT02049294) | Phase 2/3 | 完成 | 11 | 雙盲安慰劑對照試驗，評估 Omalizumab 對氣喘合併嗜酸性球性支氣管炎病人的類固醇節省效果；樣本數很小 |
| [NCT02477332](https://clinicaltrials.gov/study/NCT02477332) | Phase 2 | 完成 | 382 | QGE031 用於慢性自發性蕁麻疹的劑量探索試驗，並非支氣管炎族群，僅提供 IgE 路徑的背景資訊 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [21121874](https://pubmed.ncbi.nlm.nih.gov/21121874/) | 2011 | 統合分析 | Curr Med Res Opin | 彙整分析 Omalizumab 用於兒童過敏性氣喘的安全性與耐受性 |
| [35369622](https://pubmed.ncbi.nlm.nih.gov/35369622/) | 2022 | 世代研究 | Postepy Dermatol Alergol | 生物製劑可能對中老年重度過敏性氣喘合併 COPD 重疊表型的病人有幫助 |
| [16222080](https://pubmed.ncbi.nlm.nih.gov/16222080/) | 2005 | Review | Clin Rev Allergy Immunol | Omalizumab 可降低游離 IgE 與 FcεRI 表現，對中重度持續性氣喘有效 |
| [30196731](https://pubmed.ncbi.nlm.nih.gov/30196731/) | 2018 | Review | Expert Opin Pharmacother | 討論吸菸相關氣道疾病（含慢性支氣管炎）併氣喘的治療挑戰；此類病人常被排除在臨床試驗之外 |
| [17663923](https://pubmed.ncbi.nlm.nih.gov/17663923/) | 2007 | Review | Allergol Immunopathol | 回顧單株抗體在小兒預防與治療的應用 |
| [26466493](https://pubmed.ncbi.nlm.nih.gov/26466493/) | 2015 | Review | Masui | 氣喘或慢性支氣管炎病人的術前管理，提及 Omalizumab 可用於重度過敏性氣喘 |
| [31478531](https://pubmed.ncbi.nlm.nih.gov/31478531/) | 2019 | 病例系列 | J Investig Allergol Clin Immunol | 支氣管熱成形術後罕見的塑型性支氣管炎病例 |

<!-- review:begin tw-lt-20261225-omalizumab-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Omalizumab 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03580356](https://clinicaltrials.gov/study/NCT03580356) | A Phase III Study of and Efficacy of Ligelizumab in the Treatment of CSU in Adolescents and Adults Inadequately Controlled With H1-antihistamines. | Phase 3 | Completed | 1078 | Novartis Investigative Site | 2018-10-20 – 2022-06-14 |
| [NCT06042478](https://clinicaltrials.gov/study/NCT06042478) | Phase 3b Study to Assess the Efficacy, Safety, and Tolerability of Remibrutinib in Comparison to Placebo, With Omalizumab as Active Control, in Adult… | Phase 3 | Active Not Recruiting | 470 | Novartis Investigative Site | 2023-11-15 – 2027-07-20 |
| [NCT02477332](https://clinicaltrials.gov/study/NCT02477332) | Dose-finding Study of QGE031 as add-on Therapy to Evaluate Efficacy and Safety in Patients With CSU | Phase 2 | Completed | 382 | Novartis Investigative Site | 2015-07-15 – 2017-06-12 |
| [NCT02191072](https://clinicaltrials.gov/study/NCT02191072) | Efficacy and Safety of Omalizumab in Patients With Severe Acute Urticaria | N/A | Unknown | 20 | National Taiwan University Hospital | 2014-07 – 2016-05 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 4 筆，表上列出 4 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-omalizumab-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Omalizumab 的不重複許可證共 **3 張**：有效單方 3 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署菌疫輸字第000835號 | 喜瑞樂凍晶注射劑150毫克 | 凍晶注射劑 | 台灣諾華股份有限公司 | 2032/04/09 | 1.過敏性氣喘附加療法： 為附加療法用於改善已接受高劑量吸入性類固醇製劑及長效乙二型作用劑(ß2-agonist)治療下仍有頻繁之日間症狀或夜間覺醒且具有多次重度氣喘惡化記錄之重度… |
| 衛部菌疫輸字第001062號 | 喜瑞樂注射液劑150毫克/毫升 | 注射液劑 | 台灣諾華股份有限公司 | 2027/09/13 | 1.過敏性氣喘附加療法：為附加療法用於改善已接受高劑量吸入性類固醇製劑及長效乙二型作用劑(s2- agonist) 治療下仍有頻繁之日間症狀或夜間覺醒且具有多次重度氣喘惡化紀錄之重… |
| 衛部菌疫輸字第001316號 | 休敏樂注射液劑150毫克/毫升 | 注射液劑 | 台灣賽特瑞恩有限公司 | 2031/03/11 | 1. 過敏性氣喘附加療法：為附加療法用於改善已接受高劑量吸入性類固醇製劑及長效乙二型作用劑(ß2- agonist) 治療下仍有頻繁之日間症狀或夜間覺醒且具有多次重度氣喘惡化紀錄之… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-omalizumab-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Omalizumab 的資料共有 3 張許可證，其中現行有效 3 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射液劑 | 2 |
| 劑型 | 凍晶注射劑 | 1 |
| 許可證持有藥商 | 台灣諾華股份有限公司 | 2 |
| 許可證持有藥商 | 台灣賽特瑞恩有限公司 | 1 |
| 單複方 | 單方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-omalizumab-1 -->

## 安全性考量

- **藥物交互作用**：已查詢到 8 筆。多數為輕微（Minor）等級，包括鋅製劑（硫酸鋅、醋酸鋅、葡萄糖酸鋅、氯化鋅）、紫錐花與維生素 E；另有 1 筆中度（Moderate）為 Omacetaxine mepesuccinate。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- TxGNN 分數很高，但支氣管炎的直接證據不足。唯一貼近的試驗是 11 人的嗜酸性球性支氣管炎研究，其餘文獻來自氣喘或氣喘合併 COPD。
- 證據等級僅為 L4，且缺乏作用機轉資料，目前只適合作為研究假說。

**若要推進需要：**
- 定義具 IgE 或嗜酸性球特徵的支氣管炎亞群，例如嗜酸性球性支氣管炎。
- 取得 NCT02049294 的完整結果，並設計較大規模的隨機對照試驗。
- 補充詳細的作用機轉資料（MOA）。
- 確認 Omalizumab 用於支氣管炎在台灣屬仿單外使用，須先評估法規與健保給付可行性。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測原文未改寫；證據等級與決策只依重審結果（降級、升級或撤回）更新，原值列在下表。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證數寫 2 張 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-03 | obstructive lung disease（阻塞性肺病）：疑為已核准用途，標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [US FDA label (DailyMed)：XOLAIR (OMALIZUMAB) INJECTION, SOLUTION XOLAIR PFS (OMALIZUMAB) INJECTION, SOLUTION XOLAIR (OMALIZUMAB) INJECTION, SOLUT](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7f6a2191-adfb-48b9-9bfa-0d9920479f0d)；[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-03 | obstructive lung disease（阻塞性肺病）預測重審結果（已核准用途，撤回） | 重審：撤回，證據等級 本頁未列等級（僅在預測清單）→撤回（已核准用途，不列新適應症等級） | [US FDA label (DailyMed)：XOLAIR (OMALIZUMAB) INJECTION, SOLUTION XOLAIR PFS (OMALIZUMAB) INJECTION, SOLUTION XOLAIR (OMALIZUMAB) INJECTION, SOLUT](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=7f6a2191-adfb-48b9-9bfa-0d9920479f0d)；[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-04 | 主預測證據等級與研究設計不符，標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-04 | 支氣管炎 (Bronchitis)（主預測）證據等級重審結果 | 重審：降級，證據等級 L4→L5；證據等級：原「證據等級／L4」→「證據等級／L5」（2026-11-04 修訂，前版保留於紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/)；[ClinicalTrials.gov：Study of the Steroid Sparing Effect of Xolair (Omalizumab) in Patients With Persistent Eosinophilic Bronchitis（NCT02049294）](https://clinicaltrials.gov/study/NCT02049294) |
| 2026-11-04 | 頁首證據等級 | 頁首等級依總覽表重算（原 L4→L5）（2026-11-04 修訂，前版保留於紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-04 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L4」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄）（2026-11-04 修訂，前版保留於紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Omlyclo (omalizumab-igec) prescribing information, CELLTRION USA, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=dbd8709f-1636-45d9-ba94-5a3bc5f22f84) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 4 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

