---
layout: default
title: Alirocumab
parent: 僅模型預測 (L5)
nav_order: 16
evidence_level: L5
indication_count: 10
monitor_inn: "Alirocumab"
predicted_indications: ["ichthyosis, X-linked, without steroid sulfatase deficiency", "disorder of other vitamins and cofactors metabolism and transport", "xanthomatosis (disease)", "46,XY disorder of sexual development due to dihydrotestosterone backdoor pathway biosynthesis defect", "cholesterol catabolic process disease", "46,XY disorder of sex development due to a cholesterol synthesis defect", "dappled diaphyseal dysplasia", "neutral lipid storage disease", "3-hydroxyacyl-CoA dehydrogenase deficiency", "spastic paraplegia-optic atrophy-neuropathy and spastic paraplegia-optic atrophy-neuropathy-related disorder"]
last_modified_at: 2026-11-20
description: "Alirocumab：預測新適應症為X 染色體性聯魚鱗癬，無類固醇硫酸酯酶缺乏 (ichthyosis, X-linked…（證據等級 L5）。原適應症：預防心血管事件：已確診心血管疾病的成年病人，降低心肌梗塞…"
---

# Alirocumab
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

## Alirocumab：從原發性高血脂症與心血管事件預防到 X 染色體性聯魚鱗癬（無類固醇硫酸酯酶缺乏）
{: .text-alpha }

## 一句話總結

Alirocumab（保脂通）是一種 PCSK9 抑制型單株抗體，原本用於降低低密度脂蛋白膽固醇（LDL-C）、預防心血管事件。
TxGNN 模型預測它可能對 **X 染色體性聯魚鱗癬（ichthyosis, X-linked, without steroid sulfatase deficiency）** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個預測，僅有模型預測分數。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 預防心血管事件：已確診心血管疾病的成年病人，降低心肌梗塞、中風及需住院治療的不穩定心絞痛之風險（另含原發性高血脂症與 8 歲以上 HeFH 的 LDL-C 降低） |
| 預測新適應症 | X 染色體性聯魚鱗癬，無類固醇硫酸酯酶缺乏 (ichthyosis, X-linked, without steroid sulfatase deficiency) |
| TxGNN 預測分數 | 0.9943 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效單方 2／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Alirocumab 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Alirocumab為一種人類單株抗體，可與前蛋白轉化酶枯草桿菌蛋白酶/kexin第9型（PCSK9）結合。PCSK9會與肝細胞表面的低密度脂蛋白（LDL）受體（LDLR）結合，以促進LDLR於肝臟內降解。」英文原文："Alirocumab is a human monoclonal antibody that binds to proprotein convertase subtilisin kexin type 9 (PCSK9). PCSK9 binds to the low-density lipoprotein (LDL) receptors (LDLR) on the surface of hepatocytes to promote LDLR degradation within the liver."（[DailyMed: Praluent (alirocumab) prescribing information, Regeneron Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7bcfbac2-e8ac-4569-8edc-bcde3b1fd172)，版本日期 2026-07-16；查閱日期 2026-11-19）。已知 Alirocumab 是針對 PCSK9 的單株抗體，透過阻斷 PCSK9 對 LDL 受體的降解，增加肝臟的 LDL-C 清除，進而降低血中 LDL-C。

X 染色體性聯魚鱗癬與膽固醇硫酸鹽代謝異常有關，因此與膽固醇相關的路徑在概念上有些交集。但目前並沒有任何直接的機轉或臨床證據，顯示抑制 PCSK9 能改善這個疾病。這個預測目前只能視為模型產生的假說，合理性有限。

值得一提的是，排名較後的預測中，有些疾病與膽固醇代謝的關聯較為明確（見下方「其他預測適應症」），但本報告以排名第一的預測為主軸。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 其他預測適應症的參考資訊

為了協助判斷後續研究方向，以下簡述其他排名較前、且有一定證據的預測：

| 排名 | 預測適應症 | 分數 | 證據等級 | 說明 |
|------|-----------|------|---------|------|
| 3 | 黃色瘤 (Xanthomatosis) | 0.9937 | L5 | 僅有 2 篇病例報告類文獻，其中一篇 ([32713907](https://pubmed.ncbi.nlm.nih.gov/32713907/), 2020, Internal Medicine) 描述谷固醇血症病人合併使用 ezetimibe 與 alirocumab 治療；證據間接，未直接檢驗 alirocumab |
| 5 | 膽固醇分解代謝疾病 (Cholesterol catabolic process disease) | 0.9936 | L5 | 有多篇回顧與一篇統合分析，例如 [38658193](https://pubmed.ncbi.nlm.nih.gov/38658193/)（2024，ODYSSEY OUTCOMES 逾 47,000 病人年的安全性分析）；但這些證據主要針對高膽固醇血症，與此廣泛疾病類別為間接關聯 |

其餘排名（2、4、6–10）皆為 L5，僅有模型分數，且機轉上無明確關聯，建議維持 Hold。

<!-- review:begin tw-lt-20261225-alirocumab-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Alirocumab 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01663402](https://clinicaltrials.gov/study/NCT01663402) | ODYSSEY Outcomes: Evaluation of Cardiovascular Outcomes After an Acute Coronary Syndrome During Treatment With Alirocumab | Phase 3 | Completed | 18924 | Investigational Site Number 158003 · Investigational Site Number 158008 · Investigational Site Number 158014 等 10 家 | 2012-10 – 2018-01-23 |
| [NCT02289963](https://clinicaltrials.gov/study/NCT02289963) | Evaluation of Alirocumab in Addition to Lipid-Modifying Therapy in Patients With High Cardiovascular Risk and Hypercholesterolemia in South Korea and… | Phase 3 | Completed | 199 | Investigational Site Number 158007 · Investigational Site Number 158005 · Investigational Site Number 158011 等 8 家 | 2015-01 – 2016-04 |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterolemia | Phase 3 | Completed | 153 | Investigational Site Number :1580001 | 2018-05-31 – 2022-08-05 |
| [NCT03156621](https://clinicaltrials.gov/study/NCT03156621) | Study in Participants With Homozygous Familial Hypercholesterolemia (HoFH) | Phase 3 | Completed | 69 | Regeneron Study Site | 2017-10-03 – 2020-02-13 |
| [NCT03510715](https://clinicaltrials.gov/study/NCT03510715) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Homozygous Familial Hypercholesterolemia | Phase 3 | Completed | 18 | Investigational Site Number 1580001 | 2018-08-31 – 2020-02-17 |
| [NCT05001984](https://clinicaltrials.gov/study/NCT05001984) | Trial of PCSK9 Inhibition in Patients with Acute Stroke and Symptomatic Intracranial Atherosclerosis | Phase 2 | Active Not Recruiting | 60 | Yenchu Huang | 2021-08-01 – 2025-04-15 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 6 筆，表上列出 6 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-alirocumab-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Alirocumab 的不重複許可證共 **2 張**：有效單方 2 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部菌疫輸字第001037號 | 保脂通注射劑75毫克 | 注射劑 | 賽諾菲股份有限公司 | 2032/02/09 | 1. 預防心血管事件：對於已確診心血管疾病的成年病人，Praluent可用於降低心肌梗塞、中風以及需住院治療的不穩定心絞痛之風險。 2. 原發性高血脂症 [包含異合子家族性高膽固醇… |
| 衛部菌疫輸字第001038號 | 保脂通注射劑150毫克/毫升 | 注射劑 | 賽諾菲股份有限公司 | 2032/02/09 | 1. 預防心血管事件：對於已確診心血管疾病的成年病人，Praluent可用於降低心肌梗塞、中風以及需住院治療的不穩定心絞痛之風險。 2. 原發性高血脂症 [包含異合子家族性高膽固醇… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-alirocumab-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Alirocumab 的資料共有 2 張許可證，其中現行有效 2 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 2 |
| 許可證持有藥商 | 賽諾菲股份有限公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-alirocumab-1 -->

## 安全性考量

- **藥物交互作用**：資料庫僅記錄 Alirocumab 與其作用標的 PCSK9（proprotein convertase subtilisin/kexin type 9）的藥理關係，並非與其他藥物的臨床交互作用。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
排名第一的預測（X 染色體性聯魚鱗癬）僅有模型分數支持，沒有臨床試驗、文獻或明確的機轉連結，證據等級為 L5。在缺乏任何實證的情況下，不建議推進。

**若要推進需要：**
- 補充 Alirocumab 的作用機轉資料，並釐清 PCSK9 抑制與膽固醇硫酸鹽代謝之間是否存在生物學連結
- 先進行前臨床或機轉研究（如細胞或動物模型），驗證假說
- 若希望優先投入資源，可考慮改評估證據相對較多的方向（如黃色瘤、嚴重高膽固醇血症合併組織膽固醇沉積），並蒐集直接使用 Alirocumab 的臨床資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-04 | 頁首證據等級 | 報告重生後已無此錯誤（2026-10-16：報告重生後頁首依新報告為 L5，此筆記的是舊版報告的重算；原為頁首等級依總覽表重算（原 L5→L3）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Praluent (alirocumab) prescribing information, Regeneron Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=7bcfbac2-e8ac-4569-8edc-bcde3b1fd172) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 6 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

