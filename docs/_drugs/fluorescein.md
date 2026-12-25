---
layout: default
title: Fluorescein
parent: 僅模型預測 (L5)
nav_order: 114
evidence_level: L5
indication_count: 10
monitor_inn: "Fluorescein"
predicted_indications: ["Prinzmetal angina", "antithrombin deficiency type 2", "rheumatoid arthritis", "factor 5 excess with spontaneous thrombosis", "hemoglobinopathy", "heparin cofactor 2 deficiency", "thrombophilia", "hyperthyroidism", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations"]
last_modified_at: 2026-11-20
description: "Fluorescein：預測新適應症為變異型心絞痛 (Prinzmetal angina)（證據等級 L5）。原適應症：血管造影劑"
---

# Fluorescein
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

## Fluorescein：從血管造影診斷到變異型心絞痛（Prinzmetal angina）
{: .text-alpha }

## 一句話總結

Fluorescein（螢紅鈉）是眼科與血管造影用的螢光診斷染劑，並非治療藥物。
TxGNN 模型預測它可能對**變異型心絞痛 (Prinzmetal angina)** 有效，但目前**沒有任何臨床試驗與文獻**支持這個方向，僅有模型預測分數。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 血管造影劑 |
| 預測新適應症 | 變異型心絞痛 (Prinzmetal angina) |
| TxGNN 預測分數 | 0.9981 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 1 張／共 14 張） |
| 許可證數 | 14 張（有效單方 1／有效複方 0／已註銷 13） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fluorescein 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Fluorescein sodium 對波長介於 465 至 490 nm 之間的電磁輻射及光產生反應並發出螢光，即發出波長為 520 至 530 nm 的光。因此，該碳氫化合物受藍光激發，並發出呈黃綠色的光。」英文原文："Fluorescein sodium responds to electromagnetic radiation and light between the wavelengths of 465 to 490 nm and fluoresces, i.e., emits light at wavelengths of 520 to 530 nm. Thus, the hydrocarbon is excited by blue light and emits light that appears yellowish green."（[DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0)，版本日期 2026-02-26；查閱日期 2026-11-19）。Fluorescein 是一種螢光染劑，用於眼科檢查（如眼壓測量、角膜病變檢查）及螢光血管造影，作用在於顯影，而非藥理治療。

變異型心絞痛的成因是冠狀動脈痙攣，治療需要血管擴張或鈣離子通道阻斷等藥理作用。Fluorescein 沒有已知的血管活性藥理作用，與冠狀動脈痙攣之間找不到合理的機轉連結。

因此，這個預測目前只是模型輸出的統計關聯，並沒有機轉或實證基礎。在此預測分數很高，不代表藥理上可行。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Fluorescein 的不重複許可證共 **14 張**：有效單方 1 張、有效複方 0 張、已註銷 13 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（1 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第025806號 | "愛爾康"服攝得注射劑10% | 注射劑 | 瑞士商愛爾康大藥廠股份有限公司台灣分公司 | 2027/08/27 | 血管造影劑。 |

<details><summary><strong>已註銷</strong>（13 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥輸字第006158號</td><td>螢紅鈉</td><td>FLUORESCEIN SODIUM (URANIN)(URANIN YELLOW)</td><td>1985/10/16</td></tr><tr><td>衛署藥輸字第000616號</td><td>復露條－Ａ．Ｔ．</td><td>FLUORESCEIN SODIUM (URANIN)(URANIN YELLOW)</td><td>1986/06/16</td></tr><tr><td>衛署藥輸字第001090號</td><td>螢光紅</td><td>FLUORESCEIN</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第003874號</td><td>服攝得注射劑１０％</td><td>FLUORESCEIN (SODIUM)、SODIUM BICARBONATE ( EQ TO SODIUM HYDRO…</td><td>1986/07/08</td></tr><tr><td>衛署藥輸字第006450號</td><td>複樂力淨診斷用注射劑１０％Ｗ/Ｖ</td><td>FLUORESCEIN SODIUM (URANIN)(URANIN YELLOW)</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第014228號</td><td>螢紅鈉</td><td>FLUORESCEIN SODIUM (URANIN)(URANIN YELLOW)</td><td>1999/10/25</td></tr><tr><td>衛署藥輸字第014877號</td><td>服攝得注射劑１０％</td><td>FLUORESCEIN</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第017676號</td><td>２％服攝得點眼液</td><td>SODIUM HYDROXIDE、FLUORESCEIN</td><td>1997/06/07</td></tr><tr><td>衛署藥輸字第019218號</td><td>愛爾康服攝得注射劑　１０％</td><td>FLUORESCEIN</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第019617號</td><td>服攝得注射劑〝愛爾康〞</td><td>FLUORESCEIN、WATER FOR INJECTION、HYDROCHLORIC ACID</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第022242號</td><td>服攝得點眼液２％</td><td>FLUORESCEIN SODIUM (URANIN)(URANIN YELLOW)</td><td>2016/05/31</td></tr><tr><td>衛署藥輸字第024616號</td><td>服攝得注射劑10%</td><td>FLUORESCEIN</td><td>2019/03/22</td></tr><tr><td>衛署藥輸字第024943號</td><td>服眼欣注射劑</td><td>FLUORESCEIN SODIUM (URANIN)(URANIN YELLOW)</td><td>2020/04/07</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-fluorescein-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Fluorescein 的資料共有 14 張許可證，其中現行有效 1 張、已註銷 13 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 1 |
| 許可證持有藥商 | 瑞士商愛爾康大藥廠股份有限公司台灣分公司 | 1 |
| 單複方 | 單方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 1 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-fluorescein-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這個預測只有模型分數，沒有臨床試驗、文獻或機轉支持。Fluorescein 是診斷染劑，沒有血管擴張或抗痙攣作用，不具備治療冠狀動脈痙攣的合理依據。
- 其他排名較前的預測（如抗凝血相關缺乏症、染色體缺失等）同樣沒有機轉或實證支持，也不建議推進。

**若要推進需要：**
- 取得 Fluorescein 的作用機轉資料，確認是否有任何血管活性或抗痙攣作用
- 進行前臨床研究（如冠狀動脈血管反應性試驗），檢驗是否有生物學效應
- 評估靜脈注射途徑作為治療用途時的安全性與劑量
- 補充安全性資料（警語、禁忌症、藥物交互作用）

**補充說明：**
在預測清單中，Fluorescein 與血液疾病（如鐮狀細胞視網膜病變）及視網膜血管阻塞等相關的文獻，皆是將其作為**診斷用的血管造影工具**，並非治療。這屬於原有的診斷用途，不構成新的治療適應症。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 「在體內幾乎不被代謝即原形排出」 | 報告重生後已無此錯誤（2026-10-15：新報告未再寫 fluorescein 幾乎不被代謝；原為更正） | [DailyMed：FLUORESCITE（fluorescein injection, USP）10% 美國仿單 §12.3](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ebb3883c-71f6-4fd0-a7e6-0ba8e1136dd9) |
| 2026-10-03 | 許可證表 5 張全數已註銷 | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ak-Fluor (fluorescein) prescribing information, Long Grove Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=73511e79-c050-4dc0-aa2f-a79ed320b5b0) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 1 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

