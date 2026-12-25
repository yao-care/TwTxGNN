---
layout: default
title: Gemfibrozil
parent: 中證據等級 (L3-L4)
nav_order: 124
evidence_level: L4
indication_count: 9
last_modified_at: 2026-11-20
description: "Gemfibrozil：預測新適應症為類風濕性關節炎 (Rheumatoid Arthritis)（證據等級 L4）。原適應症：降血脂劑"
monitor_inn: "Gemfibrozil"
predicted_indications: ["rheumatoid arthritis", "multiple endocrine neoplasia", "HIV infectious disease", "hypoalphalipoproteinemia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "methemoglobinemia, alpha type", "sclerosing cholangitis", "methemoglobin reductase deficiency"]
---

# Gemfibrozil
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

## Gemfibrozil：從高脂血症到類風濕性關節炎
{: .text-alpha }

## 一句話總結

Gemfibrozil（健菲布酯）是一種 fibrate 類降血脂藥，在台灣原本用於高脂血症的治療。
TxGNN 模型預測它可能對**類風濕性關節炎 (Rheumatoid Arthritis)** 有效，
但目前**沒有臨床試驗**，僅有 **4 篇文獻**（多為動物或體外研究），證據屬於前臨床階段。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 降血脂劑 |
| 預測新適應症 | 類風濕性關節炎 (Rheumatoid Arthritis) |
| TxGNN 預測分數 | 0.9990 |
| 證據等級 | L4 |
| 台灣上市 | 上市中（有效許可證 19 張／共 43 張） |
| 許可證數 | 43 張（有效單方 19／有效複方 0／已過期 1／已註銷 23） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Gemfibrozil 仿單（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Gemfibrozil是一種血脂調節劑，可降低血清三酸甘油酯及極低密度脂蛋白（VLDL）膽固醇，並提高高密度脂蛋白（HDL）膽固醇。雖然gemfibrozil治療可能觀察到總膽固醇及低密度脂蛋白（LDL）膽固醇輕度下降，但治療因第IV型高脂蛋白血症而三酸甘油酯升高的患者時，常導致LDL膽固醇上升。」英文原文："Gemfibrozil is a lipid regulating agent which decreases serum triglycerides and very low density lipoprotein (VLDL) cholesterol, and increases high density lipoprotein (HDL) cholesterol. While modest decreases in total and low density lipoprotein (LDL) cholesterol may be observed with gemfibrozil therapy, treatment of patients with elevated triglycerides due to Type IV hyperlipoproteinemia often results in a rise in LDL-cholesterol."（[DailyMed: gemfibrozil prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5501438d-5247-4f2a-8e15-085276d01725)，版本日期 2026-11-10；查閱日期 2026-11-19）。根據已知資訊，Gemfibrozil 是 PPAR-alpha 促效劑（fibrate 類），透過活化 PPAR-alpha 調節脂質代謝，原適應症中的降脂療效已被證實。

PPAR 活化具有抗發炎與免疫調節作用，包括降低促發炎細胞介素，以及影響 T 細胞（Foxp3）調控，這些在類風濕性關節炎的病理中有其合理性。大鼠佐劑性關節炎模型顯示，Gemfibrozil 合併減量類固醇，可達到與全量類固醇相近的控制效果。

不過，目前支持證據僅限於前臨床與間接報告，尚無任何類風濕性關節炎的人體試驗，因此這個預測仍屬於「值得研究的問題」，而非可直接應用的結論。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [30074417](https://pubmed.ncbi.nlm.nih.gov/30074417/) | 2019 | 動物研究 | Modern Rheumatology | 大鼠佐劑性關節炎模型中，Gemfibrozil 合併減量類固醇，效果與全量類固醇相近 |
| [41207105](https://pubmed.ncbi.nlm.nih.gov/41207105/) | 2026 | 動物研究 | International Immunopharmacology | 同屬 fibrate 的 Bezafibrate（泛 PPAR 促效劑）可透過 PPAR 路徑減輕實驗性關節炎 |
| [20083653](https://pubmed.ncbi.nlm.nih.gov/20083653/) | 2010 | 體外研究 | Journal of Immunology | MBP 預處理會經由一氧化氮降低 T 細胞 Foxp3 表現，屬調節性 T 細胞機轉的間接證據 |
| [18039017](https://pubmed.ncbi.nlm.nih.gov/18039017/) | 2007 | 回顧 | Am J Clin Dermatol | 掌紅斑的成因回顧，與 Gemfibrozil 治療類風濕性關節炎的直接關聯有限 |

---

<!-- review:begin tw-lt-20261225-gemfibrozil-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Gemfibrozil 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01385020](https://clinicaltrials.gov/study/NCT01385020) | Effect of Gemfibrozil on the Safety and Pharmacokinetics of Red Yeast Rice in Healthy Subjects | Phase 4 | Completed | 12 | National Taiwan University Hospital | 2011-07 – 2011-07 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-gemfibrozil-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Gemfibrozil 的不重複許可證共 **43 張**：有效單方 19 張、有效複方 0 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 23 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（19 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第027676號 | 洛脂膠囊３００毫克（健菲布脂） | 膠囊劑 | 輝瑞大藥廠股份有限公司 | 2028/06/15 | 高脂血症 |
| 衛署藥製字第032833號 | "永信" 脂福膠囊３００毫克（健菲布脂） | 膠囊劑 | 永信藥品工業股份有限公司 | 2030/07/25 | 高酯血症 |
| 衛署藥製字第033476號 | "中國化學" 潔脂膠囊３００公絲（健菲布酯） | 膠囊劑 | 中國化學製藥股份有限公司新豐工廠 | 2031/01/21 | 高脂血症 |
| 衛署藥製字第035838號 | 健比得膠囊３００毫克（健菲布脂） | 膠囊劑 | 優生製藥廠股份有限公司 | 2029/07/16 | 高脂血症 |
| 衛署藥製字第036483號 | "華興"清脂膠囊300公絲（健菲布脂） | 膠囊劑 | 華興化學製藥廠股份有限公司 | 2028/06/17 | 高脂血症。 |
| 衛署藥製字第037685號 | 脂福膜衣錠600毫克（健菲布脂） | 膜衣錠 | 永信藥品工業股份有限公司 | 2029/06/21 | 高酯血症。 |
| 衛署藥製字第038016號 | 伏脂膜衣錠６００公絲（健菲布酯） | 膜衣錠 | 信東生技股份有限公司 | 2029/08/26 | 高脂血症。 |
| 衛署藥製字第038296號 | 潔脂膜衣錠６００公絲（健菲布酯） | 膜衣錠 | 中國化學製藥股份有限公司新豐工廠 | 2029/11/25 | 高脂血症。 |
| 衛署藥製字第039731號 | “永勝”降泰膠囊３００毫克 | 膠囊劑 | 永勝藥品工業股份有限公司 | 2031/01/23 | 高脂血症 |
| 衛署藥製字第041332號 | "生達" 脂佳膠囊３００公絲(健菲布脂) | 膠囊劑 | 生達化學製藥股份有限公司 | 2027/05/30 | 高脂血症。 |
| 衛署藥製字第041496號 | "瑞士"拿脂膜衣錠600毫克(健菲布旨) | 膜衣錠 | 瑞士藥廠股份有限公司 | 2027/08/13 | 高血脂症 |
| 衛署藥製字第041931號 | "瑞士"拿脂膜衣錠３００毫克（健菲布旨） | 膜衣錠 | 瑞士藥廠股份有限公司 | 2028/02/20 | 高血脂症。 |
| 衛署藥製字第042244號 | "強生"健菩臨膜衣錠６００公絲（健菲布旨） | 膜衣錠 | 強生化學製藥廠股份有限公司 | 2028/05/12 | 高脂血症。 |
| 衛署藥製字第042585號 | 汎潔膜衣錠６００毫克 | 膜衣錠 | 健喬信元醫藥生技股份有限公司 | 2028/09/23 | 高酯血症。 |
| 衛署藥製字第044780號 | "永信" 健菲布旨 | （粉） | 永信藥品工業股份有限公司 | 2031/12/31 | 降血脂劑。 |
| 衛署藥輸字第020197號 | "派德" ２．２－二甲基５（２．５－二甲苯氧基）纈草酸 | （粉） | 輝瑞大藥廠股份有限公司 | 2028/02/06 | 高脂質血症 |
| 衛署藥陸輸字第000308號 | 健菲布旨 | （粉） | 誠品貿易股份有限公司 | 2028/01/17 | 血脂調節劑。 |
| 衛署藥陸輸字第000332號 | 健菲布脂 | （粉） | 新雙隆生技股份有限公司 | 2028/12/05 | 降血脂劑。 |
| 衛署藥陸輸字第000530號 | 健菲布酯 | 原料藥粉末 | 日名國際藥品有限公司 | 2027/10/01 | 降血脂劑 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛部藥陸輸字第000734號</td><td>健菲布酯</td><td>Gemfibrozil</td><td>2026/06/29</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（23 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第029830號</td><td>降脂膠囊３００公絲（健菲布脂）</td><td>GEMFIBROZIL</td><td>1988/04/15</td></tr><tr><td>衛署藥製字第030752號</td><td>利比特膠囊３００公絲（健菲布脂）</td><td>GEMFIBROZIL</td><td>1990/09/06</td></tr><tr><td>衛署藥製字第032467號</td><td>利比特膠囊３００公絲（健菲布脂）</td><td>GEMFIBROZIL</td><td>1992/12/09</td></tr><tr><td>衛署藥製字第032563號</td><td>"優良"優瑞脂膠囊300毫克（健菲布脂）</td><td>GEMFIBROZIL</td><td>2023/07/24</td></tr><tr><td>衛署藥製字第037546號</td><td>甘費波吉（健菲布酯）</td><td>GEMFIBROZIL</td><td>2023/08/14</td></tr><tr><td>衛署藥製字第042604號</td><td>洛脂膜衣錠６００公絲（健菲布脂）</td><td>GEMFIBROZIL</td><td>2004/12/15</td></tr><tr><td>衛署藥輸字第012298號</td><td>２，２－二甲基５（２，５－二甲苯氧基）草酸</td><td>GEMFIBROZIL</td><td>1994/01/08</td></tr><tr><td>衛署藥輸字第017896號</td><td>"大發" 健菲布脂</td><td>GEMFIBROZIL</td><td>2013/12/16</td></tr><tr><td>衛署藥輸字第018690號</td><td>健菲布酯</td><td>GEMFIBROZIL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第018714號</td><td>健菲布酯</td><td>GEMFIBROZIL</td><td>2001/08/06</td></tr><tr><td>衛署藥輸字第019695號</td><td>健菲布酯</td><td>GEMFIBROZIL</td><td>2010/08/16</td></tr><tr><td>衛署藥輸字第019696號</td><td>健菲布酯</td><td>GEMFIBROZIL</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第019818號</td><td>健菲布酯</td><td>GEMFIBROZIL</td><td>1999/10/25</td></tr><tr><td>衛署藥輸字第020866號</td><td>健菲布酯</td><td>GEMFIBROZIL</td><td>2016/06/01</td></tr><tr><td>衛署藥輸字第021087號</td><td>健菲布酯</td><td>GEMFIBROZIL</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第021274號</td><td>洛脂膜衣錠６００公絲</td><td>GEMFIBROZIL</td><td>2014/04/28</td></tr><tr><td>衛署藥輸字第021400號</td><td>健菲布酯</td><td>GEMFIBROZIL</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第021871號</td><td>健菲布酯</td><td>GEMFIBROZIL</td><td>2005/06/15</td></tr><tr><td>衛署藥輸字第021875號</td><td>法蘭西斯健菲布酯</td><td>GEMFIBROZIL</td><td>2014/01/28</td></tr><tr><td>衛署藥輸字第022292號</td><td>健菲布旨</td><td>GEMFIBROZIL</td><td>2014/01/24</td></tr><tr><td>衛署藥輸字第022893號</td><td>清無脂膜衣錠６００公絲</td><td>GEMFIBROZIL</td><td>2016/06/03</td></tr><tr><td>衛署藥輸字第022935號</td><td>洛脂膠囊３００公絲</td><td>GEMFIBROZIL</td><td>2005/02/15</td></tr><tr><td>衛署藥輸字第023975號</td><td>"瑞克達帝" 健菲布酯</td><td>GEMFIBROZIL</td><td>2016/05/30</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-gemfibrozil-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Gemfibrozil 的資料共有 43 張許可證，其中現行有效 19 張、已註銷 23 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膠囊劑 | 7 |
| 劑型 | 膜衣錠 | 7 |
| 劑型 | （粉） | 4 |
| 劑型 | 原料藥粉末 | 1 |
| 許可證持有藥商 | 永信藥品工業股份有限公司 | 3 |
| 許可證持有藥商 | 輝瑞大藥廠股份有限公司 | 2 |
| 許可證持有藥商 | 中國化學製藥股份有限公司新豐工廠 | 2 |
| 許可證持有藥商 | 瑞士藥廠股份有限公司 | 2 |
| 許可證持有藥商 | 優生製藥廠股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 9 種 | 9 |
| 單複方 | 單方 | 19 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 19 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-gemfibrozil-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自知識圖譜關聯，非仿單文字）：肝病、膽囊疾病、膽結石（含膽囊結石、總膽管結石）、原發性膽汁性膽管炎、血小板減少、貧血（含巨球性貧血）、白血球減少、腎功能不全。
- **藥物交互作用**：資料庫共記錄 129 筆，以下為主要的重度（Major）交互作用：
  - **Rosuvastatin、Simvastatin**：與 statin 併用，需留意肌肉病變風險
  - **Pioglitazone、Repaglinide**：與降血糖藥併用，需留意血糖變化
  - **Eluxadoline、Loperamide**：重度交互作用
  - 另有多項中度交互作用，包括各類胰島素、Nateglinide、Rosiglitazone、Chlorpropamide、Tolazamide、Rifaximin、Chenodeoxycholic acid 等

其他警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 類風濕性關節炎的支持證據僅有動物與體外研究，沒有任何人體臨床試驗，證據等級為 L4。
- 預測分數雖高，但缺乏機轉資料與臨床數據；且該族群常合併使用其他藥物，交互作用風險需先釐清。

**若要推進需要：**
- 補齊 Gemfibrozil 的詳細作用機轉資料（MOA）
- 在更多類風濕性關節炎動物模型中驗證療效，並確認劑量與安全範圍
- 評估與類風濕性關節炎常用藥物（如類固醇、免疫抑制劑）的交互作用
- 若前臨床結果一致，再設計小規模探索性臨床試驗

---

**補充說明：** 在同批預測中，**HIV 感染者的藥物相關血脂異常**與**低 α 脂蛋白血症 (Hypoalphalipoproteinemia)** 的證據較完整（均為 L2，並有隨機對照試驗，建議為 Proceed with Guardrails）。但 HIV 方面的證據支持的是管理脂質異常，而非治療 HIV 感染本身。若以臨床可行性為優先，建議後續評估報告改以這兩項為重點。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: gemfibrozil prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5501438d-5247-4f2a-8e15-085276d01725) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 19 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

