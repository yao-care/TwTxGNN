---
layout: default
title: Acetazolamide
parent: 僅模型預測 (L5)
nav_order: 12
evidence_level: L5
indication_count: 10
monitor_inn: "Acetazolamide"
predicted_indications: ["exercise-induced malignant hyperthermia", "hypertrophic cardiomyopathy", "congenital myopathy with excess of thin filaments", "hypertrophic cardiomyopathy due to intensive athletic training", "distal myopathy, Tateyama type", "cirrhotic cardiomyopathy", "cardiomyopathy", "intestinal obstruction", "glycogen storage disease due to acid maltase deficiency, late-onset", "unclassified intestinal pseudoobstruction"]
last_modified_at: 2026-11-20
description: "Acetazolamide：預測新適應症為運動誘發惡性高熱 (Exercise-induced Malignant Hyperthermia)（證據等級 L5）。原適應症：青光眼及下列疾患之輔助治療：水腫、癲癇"
---

# Acetazolamide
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

## Acetazolamide：從青光眼到運動誘發惡性高熱
{: .text-alpha }

## 一句話總結

Acetazolamide（乙醯唑胺）是碳酸酐酶抑制劑，原本用於青光眼，並作為水腫、癲癇的輔助治療。
TxGNN 模型預測它可能對**運動誘發惡性高熱 (Exercise-induced Malignant Hyperthermia)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 青光眼及下列疾患之輔助治療：水腫、癲癇 |
| 預測新適應症 | 運動誘發惡性高熱 (Exercise-induced Malignant Hyperthermia) |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 6 張／共 22 張） |
| 許可證數 | 22 張（有效單方 6／有效複方 0／已註銷 16） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Acetazolamide 仿單（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Acetazolamide為一種強效碳酸酐酶抑制劑，可有效控制液體分泌（例如某些類型的青光眼）、治療某些痙攣性疾病（例如癲癇），以及在異常液體滯留的情況下（例如心因性水腫）促進利尿。Acetazolamide並非汞類利尿劑。」英文原文："Acetazolamide is a potent carbonic anhydrase inhibitor, effective in the control of fluid secretion (e.g., some types of glaucoma), in the treatment of certain convulsive disorders (e.g., epilepsy), and in the promotion of diuresis in instances of abnormal fluid retention (e.g., cardiac edema). Acetazolamide is not a mercurial diuretic."（[DailyMed: acetazolamide prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8e48a25-5f6c-4b5a-a5f2-ee87aabea33b)，版本日期 2026-11-10；查閱日期 2026-11-19）。根據已知資訊，Acetazolamide 是碳酸酐酶抑制劑，會造成利尿與代謝性酸中毒，其在青光眼、水腫與癲癇的療效已被證實。

然而，就運動誘發惡性高熱而言，目前沒有臨床或文獻證據將兩者連結。這個關聯完全來自 TxGNN 的模型預測，機轉上是否適用尚無法確認，應視為待驗證的假說。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Acetazolamide 的不重複許可證共 **22 張**：有效單方 6 張、有效複方 0 張、已註銷 16 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（6 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 內衛藥製字第007548號 | "人人"乙醯偶氮胺錠 | 錠劑 | 人人化學製藥股份有限公司 | 2027/12/31 | 青光眼及下列疾患之輔助治療：水腫、癲癇 |
| 衛署藥製字第003389號 | "榮民" 乙醯胺基硫唑嘧錠 | 錠劑 | 榮民製藥股份有限公司 | 2029/08/23 | 青光眼及下列疾患之輔助治療：水腫、癲癇 |
| 衛署藥製字第007819號 | 安賜他明錠 | 錠劑 | 妙仁企業有限公司 | 2029/05/25 | 青光眼及下列疾患之輔助治療：水腫、癲癇 |
| 衛署藥製字第023932號 | "新喜"壓作錠（乙醯偶氮胺） | 錠劑 | 新喜國際企業股份有限公司 | 2028/05/25 | 青光眼、充血性心不全之浮鍾 |
| 衛部藥輸字第026710號 | 乙醯偶氮胺 | （粉） | 宣泓貿易有限公司 | 2030/12/22 | 碳酸酐酶抑制藥 |
| 衛部藥輸字第027543號 | 乙醯偶氮胺 | （粉） | 新雙隆生技股份有限公司 | 2028/11/20 | 碳酸酐酶抑制藥 |

<details><summary><strong>已註銷</strong>（16 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥製字第003608號</td><td>丹木斯片</td><td>ACETAZOLAMIDE</td><td>2010/02/08</td></tr><tr><td>內衛藥輸字第000423號</td><td>乙醯唑胺</td><td>ACETAZOLAMIDE</td><td>1987/07/25</td></tr><tr><td>內衛藥輸字第001709號</td><td>阿西他邁</td><td>ACETAZOLAMIDE</td><td>1985/09/13</td></tr><tr><td>衛署藥製字第005186號</td><td>愛泄達</td><td>ACETAZOLAMIDE</td><td>1989/08/17</td></tr><tr><td>衛署藥製字第008686號</td><td>丹木斯適時膠囊</td><td>ACETAZOLAMIDE、ACETAZOLAMIDE、ACETAZOLAMIDE</td><td>1995/07/11</td></tr><tr><td>衛署藥製字第015645號</td><td>丹木斯注射劑５００公絲</td><td>ACETAZOLAMIDE</td><td>1995/07/11</td></tr><tr><td>衛署藥輸字第000521號</td><td>礙落通錠</td><td>ACETAZOLAMIDE</td><td>1985/06/24</td></tr><tr><td>衛署藥輸字第001392號</td><td>乙醯唑胺</td><td>ACETAZOLAMIDE</td><td>1993/06/19</td></tr><tr><td>衛署藥輸字第001393號</td><td>著衣乙醯唑胺</td><td>ACETAZOLAMIDE</td><td>1993/06/19</td></tr><tr><td>衛署藥輸字第003959號</td><td>乙醯氨塞坐磺胺</td><td>ACETAZOLAMIDE</td><td>2000/10/18</td></tr><tr><td>衛署藥輸字第004754號</td><td>乙醯氨塞坐磺胺</td><td>ACETAZOLAMIDE</td><td>2000/10/18</td></tr><tr><td>衛署藥輸字第005270號</td><td>障解錠</td><td>ACETAZOLAMIDE</td><td>2000/09/04</td></tr><tr><td>衛署藥輸字第007395號</td><td>乙醯胺唑錠</td><td>ACETAZOLAMIDE</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第012500號</td><td>乙醯氨/唑磺胺</td><td>ACETAZOLAMIDE</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第014045號</td><td>乙醯隅氮胺粉劑</td><td>ACETAZOLAMIDE</td><td>1999/10/25</td></tr><tr><td>衛署藥輸字第015908號</td><td>乙醯唑胺</td><td>ACETAZOLAMIDE</td><td>1994/03/14</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-acetazolamide-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Acetazolamide 的資料共有 22 張許可證，其中現行有效 6 張、已註銷 16 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 4 |
| 劑型 | （粉） | 2 |
| 許可證持有藥商 | 人人化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 榮民製藥股份有限公司 | 1 |
| 許可證持有藥商 | 妙仁企業有限公司 | 1 |
| 許可證持有藥商 | 新喜國際企業股份有限公司 | 1 |
| 許可證持有藥商 | 宣泓貿易有限公司 | 1 |
| 許可證持有藥商 | 其餘 1 種 | 1 |
| 單複方 | 單方 | 6 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 6 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-acetazolamide-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共收錄 165 筆交互作用，以下為部分範例：
  - 嚴重（Major）：Acetylsalicylic acid（阿斯匹靈）、Cisapride
  - 中度（Moderate）：降血糖藥（如 Acarbose、Chlorpropamide、Canagliflozin、Dapagliflozin、Dulaglutide）、類固醇（Dexamethasone、Betamethasone、Beclomethasone）、Amphotericin B 各劑型、Bisacodyl、Castor oil
  - 輕微（Minor）：Doxycycline
- **知識圖譜顯示的潛在禁忌疾病**（來自模型知識圖譜，非仿單內容）：肝衰竭、肝病、腎病、血液疾病、膽囊疾病、痛風、第 1 型與第 2 型糖尿病、糖尿病酮酸中毒、呼吸衰竭、腎小管酸中毒、腎上腺功能不全（含 Addison 病、先天性腎上腺增生等）。
- 與預測適應症相關的額外提醒：文獻中有 Acetazolamide 引起麻痺性腸阻塞（adynamic ileus）與靜脈注射後非心因性肺水腫的個案報告。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
此預測僅來自模型分數，沒有臨床試驗、文獻或明確的機轉支持（證據等級 L5），目前不足以推進。

**若要推進需要：**
- 補齊 Acetazolamide 的作用機轉資料，並分析其與惡性高熱病理機轉（如骨骼肌鈣離子調控異常）是否有關聯
- 進行系統性文獻回顧與前臨床研究，確認是否有任何生物學合理性
- 評估酸中毒、電解質變化對此類患者的潛在風險
- 另可留意同一模型輸出中的**心肌病變／心衰竭**方向（證據等級 L4，有間接的個案與前臨床資料），其優先度可能高於本適應症，但仍屬研究假說階段

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: acetazolamide prescribing information, Chartwell RX, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e8e48a25-5f6c-4b5a-a5f2-ee87aabea33b) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 6 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

