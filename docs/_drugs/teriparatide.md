---
layout: default
title: Teriparatide
parent: 僅模型預測 (L5)
nav_order: 270
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-20
description: "Teriparatide：預測新適應症為十二指腸潰瘍 (duodenal ulcer)（證據等級 L5）。原適應症：停經後婦女骨質疏鬆症具高度骨折風險者"
monitor_inn: "Teriparatide"
predicted_indications: ["duodenal ulcer (disease)", "non-syndromic esophageal malformation", "duodenal obstruction", "duodenogastric reflux", "esophageal disease", "Worth syndrome", "autosomal dominant neovascular inflammatory vitreoretinopathy", "succinyl-CoA:3-ketoacid CoA transferase deficiency", "amenorrhea (disease)"]
---

# Teriparatide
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

## Teriparatide：從停經後婦女骨質疏鬆症到十二指腸潰瘍（模型首位預測）
{: .text-alpha }

> 註：模型排名第 1 的預測為十二指腸潰瘍，但該預測缺乏任何研究支持。依本次整理的資料，證據最完整、機轉最合理的是**懷孕相關骨質疏鬆症**（排名第 8）。本報告以排名第 1 的預測作主軸，並在後文補充說明此一較有意義的候選。

---

## 一句話總結

Teriparatide（重組人類副甲狀腺素 PTH 1-34）原本用於治療高骨折風險的骨質疏鬆症。
TxGNN 模型預測它可能對**十二指腸潰瘍 (duodenal ulcer)** 有效，但目前**沒有任何臨床試驗或文獻**支持，屬於僅有模型預測的訊號（L5）。
相較之下，排名第 8 的**懷孕相關骨質疏鬆症**有 20 篇文獻支持，且機轉合理。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 停經後婦女骨質疏鬆症具高度骨折風險者；男性原發性或次發於性腺功能低下症之骨質疏鬆且具高度骨折風險者；女性及男性因糖化皮質類固醇治療引起之骨質疏鬆症且具高度骨折風險者 |
| 預測新適應症 | 十二指腸潰瘍 (duodenal ulcer) |
| TxGNN 預測分數 | 0.9986 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 5 張／共 6 張） |
| 許可證數 | 6 張（有效單方 5／有效複方 0／已註銷 1） |
| 建議決策 | Hold |

**其他值得注意的預測：**

| 預測適應症 | TxGNN 分數 | 證據等級 | 建議 |
|-----------|-----------|---------|------|
| 閉經 (amenorrhea)，主要指功能性下視丘閉經的低骨密度 | 0.9904 | L4 | Research Question（研究性問題） |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Teriparatide 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「內源性 84 個胺基酸的副甲狀腺素（PTH）是骨骼及腎臟中鈣與磷酸鹽代謝的主要調節因子。PTH 的生理作用包括調節骨骼代謝、腎小管對鈣與磷酸鹽的再吸收，以及腸道對鈣的吸收。[…] PTH 與 teriparatide 的生物作用是透過與特定高親和力細胞表面受體結合而介導。」英文原文："Endogenous 84-amino acid parathyroid hormone (PTH) is the primary regulator of calcium and phosphate metabolism in bone and kidney. Physiological actions of PTH include regulation of bone metabolism, renal tubular reabsorption of calcium and phosphate, and intestinal calcium absorption. […] The biological actions of PTH and teriparatide are mediated through binding to specific high-affinity cell-surface receptors."（[DailyMed: Bonsity (teriparatide) prescribing information, Alvogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d0c89a2-3849-adf6-007d-aeca21cf417c)，版本日期 2026-08-31；查閱日期 2026-11-19）。根據已知的藥理資料，Teriparatide 是 PTH1R（PTH1 受體）的促效劑，也與 PTH2 受體有關聯，透過刺激成骨細胞促進骨形成，間歇性給藥可增加骨密度並降低骨折風險。

**十二指腸潰瘍：**PTH1R 訊號與十二指腸黏膜修復之間沒有已知的機轉連結，原適應症（骨質疏鬆）與胃腸潰瘍在病理上也無關聯。因此這個預測目前只能視為模型的統計訊號，缺乏生物學支持。

**懷孕相關骨質疏鬆症（較合理的候選）：**這類疾病的核心問題是妊娠與哺乳期的骨脆弱和椎體骨折，與 Teriparatide 的原適應症（骨質疏鬆、高骨折風險）在疾病本質上相近。促進骨形成的作用可直接針對骨量不足，機轉上具合理性。不過現有證據以觀察性研究與回顧為主。

---

## 臨床試驗證據

目前無相關臨床試驗登記（十二指腸潰瘍）。

排名第 8 的懷孕相關骨質疏鬆症同樣沒有登記的臨床試驗，證據來自文獻。

---

## 文獻證據

十二指腸潰瘍目前無相關文獻。以下列出支持性較高的候選（懷孕相關骨質疏鬆症）之代表性文獻：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [37708365](https://pubmed.ncbi.nlm.nih.gov/37708365/) | 2024 | 統合分析 | J Clin Endocrinol Metab | 比較懷孕及哺乳相關骨質疏鬆症各種治療的相對效果 |
| [40205203](https://pubmed.ncbi.nlm.nih.gov/40205203/) | 2025 | 系統性回顧與統合分析 | Osteoporos Int | 納入 35 項研究、943 位病人；椎體骨折與背痛常見，但因資料有限，治療反應分析無定論 |
| [34132853](https://pubmed.ncbi.nlm.nih.gov/34132853/) | 2021 | 世代研究 | Calcif Tissue Int | 多中心回溯研究，比較 Teriparatide 與常規處置對骨密度及骨小梁分數的影響 |
| [42234275](https://pubmed.ncbi.nlm.nih.gov/42234275/) | 2026 | 世代研究 | Arch Osteoporos | 病人自述調查顯示，Teriparatide 是最常被處方的抗骨鬆藥物 |
| [42113234](https://pubmed.ncbi.nlm.nih.gov/42113234/) | 2026 | 觀察性研究 | Osteoporos Int | 產後 12 個月內開始使用 Teriparatide 者，骨密度增幅約為較晚開始者的 2–3 倍 |
| [35903718](https://pubmed.ncbi.nlm.nih.gov/35903718/) | 2022 | 觀察性研究 | Geburtshilfe Frauenheilkd | 47 位病人，評估 Teriparatide 對後續骨折及骨密度的影響 |
| [39008200](https://pubmed.ncbi.nlm.nih.gov/39008200/) | 2024 | Review | Endocrine | 聚焦 Teriparatide 在此疾病的應用，並指出缺乏臨床試驗 |
| [34037833](https://pubmed.ncbi.nlm.nih.gov/34037833/) | 2021 | 回溯研究 | Calcif Tissue Int | 探討停用 Teriparatide 後，有無接續抗骨吸收治療對骨密度的影響 |

另有多篇回顧與病例報告（如 PMID 33620518、37175006、37551335、40837111），僅提供背景資訊。

---

<!-- review:begin tw-lt-20261225-teriparatide-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Teriparatide 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01473589](https://clinicaltrials.gov/study/NCT01473589) | Effect of Teriparatide on Hip Fracture Healing | Phase 3 | Completed | 122 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2012-02 – 2013-12 |
| [NCT00543218](https://clinicaltrials.gov/study/NCT00543218) | PTH Comparison in Post Menopausal Women | Phase 3 | Completed | 63 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559) Mon-Fri from 9 am - 5 pm Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician | 2002-12 – 2004-06 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 2 筆，表上列出 2 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-teriparatide-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Teriparatide 的不重複許可證共 **6 張**：有效單方 5 張、有效複方 0 張、已註銷 1 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（5 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署菌疫輸字第000787號 | 骨穩 注射液 | 注射劑 | 台灣禮來股份有限公司 | 2028/12/16 | 停經後婦女骨質疏鬆症具高度骨折風險者。男性原發性或次發於性腺功能低下症之骨質疏鬆且具有高度骨折風險者。女性及男性因糖化皮質類固醇治療引起之骨質疏鬆症且具高度骨折風險者。 |
| 衛部菌疫輸字第001151號 | 艾歐骨得注射液20微克/80微升 | 注射液劑 | 美時化學製藥股份有限公司 | 2031/05/28 | Alvosteo適用於治療成人之下列適應症：1.停經後婦女骨質疏鬆症具高度骨折風險者 2.男性原發性或次發於性腺功能低下症之骨質疏鬆症且高度骨折風險者 3.女性及男性因糖化皮質類固… |
| 衛部菌疫輸字第001252號 | 骨立維注射液 20微克/80微升 | 注射液劑 | 東生華製藥股份有限公司 | 2029/03/13 | １、停經後婦女骨質疏鬆症具高度骨折風險者。 ２、男性原發性或次發於性腺功能低下症之骨質疏鬆且具有高度骨折風險者。 ３、女性及男性因糖化皮質類固醇治療引起之骨質疏鬆症且具高度骨折風險… |
| 衛部藥製字第061392號 | "霖揚"重組人類副甲狀腺素 | （粉） | 霖揚生技製藥股份有限公司 | 2027/12/23 | 副甲狀腺激素補充劑。 |
| 衛部藥製字第062425號 | 合成副甲狀腺素 | （粉） | 台灣神隆股份有限公司 | 2031/10/12 | 副甲狀腺激素補充劑 |

<details><summary><strong>已註銷</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛部菌疫輸字第001194號</td><td>福穩骨 注射劑</td><td>TERIPARATIDE</td><td></td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-teriparatide-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Teriparatide 的資料共有 6 張許可證，其中現行有效 5 張、已註銷 1 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射液劑 | 2 |
| 劑型 | （粉） | 2 |
| 劑型 | 注射劑 | 1 |
| 許可證持有藥商 | 台灣禮來股份有限公司 | 1 |
| 許可證持有藥商 | 美時化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 東生華製藥股份有限公司 | 1 |
| 許可證持有藥商 | 霖揚生技製藥股份有限公司 | 1 |
| 許可證持有藥商 | 台灣神隆股份有限公司 | 1 |
| 單複方 | 單方 | 5 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 5 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-teriparatide-1 -->

## 安全性考量

- **藥物交互作用（共 8 筆）：**
  - 中度：Calcitriol（外用）、Calcipotriol（外用）、Digoxin、Digitoxin
  - 輕度：Hydrochlorothiazide、Furosemide
  - 高血鈣可能增加強心配醣體（Digoxin、Digitoxin）的毒性風險，需特別留意。
- **知識圖譜標示的疾病禁忌：**高血鈣症、腎鈣質沉著症、磷代謝疾病、骨肉瘤、Paget 氏骨病（含幼年型）、骨軟化症、佝僂病、泌尿道結石、腎性骨病變、纖維性骨炎、副甲狀腺機能亢進、低血壓性疾患。此為模型資料庫的關聯，並非仿單文字，仍須以仿單為準。
- **文獻提及的不良事件：**有病例報告指出，兩位自體免疫疾病病人使用 Teriparatide 後，皮膚鈣質沉著症惡化（PMID 26992073）；另有回顧文獻討論骨質疏鬆治療的不良事件，包括骨肉瘤等（PMID 19412101）。
- **Worth 症候群（排名第 6）：**該病為高骨量的硬化性骨病，Teriparatide 的促骨形成作用可能適得其反，有潛在傷害風險。

仿單的警語與禁忌詳細內容請參考原廠仿單。

---

## 結論與下一步

**決策：Hold（十二指腸潰瘍）**

**理由：**
- 十二指腸潰瘍的預測沒有任何臨床試驗或文獻，也沒有合理的機轉連結，僅為模型訊號。
- 本次預測清單中，除懷孕相關骨質疏鬆症（Proceed with Guardrails）與閉經相關的低骨密度（研究性問題）外，其餘預測皆缺乏證據，建議暫緩。

**若要推進需要：**
- 十二指腸潰瘍：需先有基礎研究或機轉證據，目前不建議投入資源。
- 懷孕相關骨質疏鬆症（若改為優先評估此項）：
  - 以專科醫師監督使用，並確認已結束懷孕與哺乳。
  - 監測血鈣與維生素 D。
  - 需要前瞻性或對照研究，以確認療效，特別是用藥時機（產後 12 個月內）與停藥後的後續治療策略。
- 補充詳細的作用機轉資料。
- 完整的仿單警語與禁忌資料，用於台灣核准適應症外使用的風險評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 台灣上市資訊表許可證 衛部藥輸字第026543號 與品名不符 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 台灣上市資訊表許可證 衛部藥輸字第027865號 與品名不符 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 台灣上市資訊表許可證 衛部藥輸字第028123號 與品名不符 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 台灣上市資訊表許可證 衛部藥輸字第028456號 與品名不符 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 「已核准產品（共 12 項）」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Bonsity (teriparatide) prescribing information, Alvogen Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d0c89a2-3849-adf6-007d-aeca21cf417c) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 5 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 2 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

