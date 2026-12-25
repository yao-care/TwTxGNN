---
layout: default
title: Riluzole
parent: 僅模型預測 (L5)
nav_order: 245
evidence_level: L5
indication_count: 9
last_modified_at: 2026-11-20
description: "Riluzole：預測新適應症為雙側副矢狀頂枕多小腦回症 (bilateral parasagittal parieto-occipital polymicrogyria)（證據等級 L5）。原適應症：肌萎縮脊髓側索硬化症（ALS）"
monitor_inn: "Riluzole"
predicted_indications: ["bilateral parasagittal parieto-occipital polymicrogyria", "axial spondylometaphyseal dysplasia", "lower motor neuron syndrome with late-adult onset", "trichomegaly-retina pigmentary degeneration-dwarfism syndrome", "lethal arthrogryposis-anterior horn cell disease syndrome", "monomelic amyotrophy", "Mills syndrome", "autosomal dominant mitochondrial myopathy with exercise intolerance", "amyotrohpic lateral sclerosis type 22"]
---

# Riluzole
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

## Riluzole：從肌萎縮脊髓側索硬化症到雙側副矢狀頂枕多小腦回症
{: .text-alpha }

## 一句話總結

Riluzole 原本用於治療肌萎縮脊髓側索硬化症（ALS）。
TxGNN 模型預測排名第一的新適應症是**雙側副矢狀頂枕多小腦回症 (bilateral parasagittal parieto-occipital polymicrogyria)**，但目前**沒有任何臨床試驗或文獻**支持，僅有模型預測。
在所有預測中，與原適應症機轉最相近、且有文獻可供參考的是「ALS 易感性 (amyotrophic lateral sclerosis, susceptibility to)」，僅有綜述等間接證據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 肌萎縮脊髓側索硬化症（ALS） |
| 預測新適應症 | 雙側副矢狀頂枕多小腦回症 (bilateral parasagittal parieto-occipital polymicrogyria) |
| TxGNN 預測分數 | 0.9999 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 4 張／共 5 張） |
| 許可證數 | 5 張（有效單方 4／有效複方 0／已註銷 1） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Riluzole 作用機轉（非官方翻譯）：「鈉離子通道 α 次單元阻斷劑」。英文原文："Sodium channel alpha subunit blocker"（[ChEMBL CHEMBL744 (riluzole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL744)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Riluzole 能減少麩胺酸釋放，並阻斷電壓門控鈉離子通道，以此減輕興奮性毒性，這是它用於 ALS 的主要理論基礎。

對於排名第一的皮質發育異常（多小腦回症），資料中找不到與上述機轉的明確連結，這個預測目前只來自 TxGNN 模型，缺乏任何實證。因此合理性偏低。

相較之下，排名較後的幾項預測與運動神經元疾病有重疊，機轉上較說得通，例如下運動神經元症候群、單肢肌萎縮症、Mills 症候群、ALS 第 22 型。不過這些同樣沒有臨床證據，只能視為待驗證的假說。

<!-- review:begin riluzole-amyotrohpic-lateral-sclerosis-type-22-known-use-rereview-result-2026-11-03 -->

> **重審結果（2026-11-03）**：**撤回**（證據等級 本頁未列等級（「為什麼這個預測合理」段的敘述）→撤回（已核准用途，不列新適應症等級））。ALS 第 22 型 (amyotrophic lateral sclerosis type 22)是本頁正文提到的預測，但它是已核准用途，不是新適應症：riluzole 美國仿單與台灣有效許可證都核准用於肌萎縮性脊髓側索硬化症（ALS）；ALS 第 22 型是 ALS 的遺傳亞型。依站方 2026-11-03 的已核准用途排除原則（任一國官方仿單或許可證核准的用途即視為已知用途，不列為老藥新用預測），撤回這筆預測；模型預測原文保留不改寫。依據：[US FDA label (DailyMed)：RILUZOLE TABLET, FILM COATED [FLORIDA PHARMACEUTICAL PRODUCTS, LLC]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ccead445-970c-46a1-9532-2848cc2aa3b6)；[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end riluzole-amyotrohpic-lateral-sclerosis-type-22-known-use-rereview-result-2026-11-03 -->

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

排名第一的預測沒有任何文獻。以下為排名第 8 的相關概念「ALS 易感性」的文獻，僅供機轉背景參考，並不直接支持排名第一的預測：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [22763933](https://pubmed.ncbi.nlm.nih.gov/22763933/) | 2012 | Review | Praxis | ALS 的診斷與治療概述 |
| [9178165](https://pubmed.ncbi.nlm.nih.gov/9178165/) | 1997 | Review | Journal of neurology | 麩胺酸興奮性毒性是運動神經元損傷的主要機轉之一 |
| [16723044](https://pubmed.ncbi.nlm.nih.gov/16723044/) | 2006 | Review | Expert reviews in molecular medicine | 整理 ALS 的可能機轉（氧化壓力、興奮性毒性、粒線體功能障礙等）與治療途徑 |
| [21128691](https://pubmed.ncbi.nlm.nih.gov/21128691/) | 2011 | Review | CNS drugs | Riluzole 是唯一被證實可適度延長 ALS 存活期的藥物 |
| [20698807](https://pubmed.ncbi.nlm.nih.gov/20698807/) | 2011 | 綜述類 | Amyotrophic lateral sclerosis | 僅 riluzole 能改善存活，幅度有限；討論疾病異質性與試驗設計 |
| [42161327](https://pubmed.ncbi.nlm.nih.gov/42161327/) | 2026 | Case-control | Brain | 探討 CYP2D6 變異與 ALS 風險及存活的關聯，riluzole 療效可能因人而異 |
| [8061281](https://pubmed.ncbi.nlm.nih.gov/8061281/) | 1994 | 前臨床 | Neuroreport | Riluzole 對 ALS 腦脊髓液毒性具神經保護作用 |
| [32040174](https://pubmed.ncbi.nlm.nih.gov/32040174/) | 2020 | 模擬研究 | Toxicological sciences | 口服錠劑約 50% 患者 ALT 高於正常上限；舌下劑型可能降低肝損傷風險 |

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Riluzole 的不重複許可證共 **5 張**：有效單方 4 張、有效複方 0 張、已註銷 1 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（4 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第044485號 | 解凍膜衣錠５０毫克 | 膜衣錠 | 吉帝藥品股份有限公司 | 2031/06/19 | 肌萎縮脊髓側索硬化症（ＡＭＹＯＴＲＯＰＨＩＣ ＬＡＴＥＲＡＬ ＳＣＬＥＲＯＳＩＳ，ＡＬＳ）。 |
| 衛署藥製字第056777號 | "台灣神隆"瑞隆首 | （粉） | 台灣神隆股份有限公司 | 2032/01/19 | 肌萎縮脊髓側索硬化症。 |
| 衛署藥輸字第021905號 | 銳力得膜衣錠 | 膜衣錠 | 賽諾菲股份有限公司 | 2027/09/22 | 肌萎縮脊髓側索硬化症（ＡＭＹＯＴＲＯＰＨＩＣ ＬＡＴＥＲＡＬＳＣＬＥＲＯＳＩＳ，ＡＬＳ） |
| 衛部藥輸字第028266號 | 特魯希口服懸浮液 5毫克/毫升 | 口服懸液劑 | 台灣李氏藥業有限公司 | 2027/03/18 | 肌萎縮脊髓側索硬化症(AMYOTROPHIC LATERL SCLEROSIS, ALS) |

<details><summary><strong>已註銷</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第044452號</td><td>瑞如諾〝健亞〞</td><td>RILUZOLE</td><td>2014/12/19</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-riluzole-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Riluzole 的資料共有 5 張許可證，其中現行有效 4 張、已註銷 1 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 2 |
| 劑型 | （粉） | 1 |
| 劑型 | 口服懸液劑 | 1 |
| 許可證持有藥商 | 吉帝藥品股份有限公司 | 1 |
| 許可證持有藥商 | 台灣神隆股份有限公司 | 1 |
| 許可證持有藥商 | 賽諾菲股份有限公司 | 1 |
| 許可證持有藥商 | 台灣李氏藥業有限公司 | 1 |
| 單複方 | 單方 | 4 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 4 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-riluzole-1 -->

## 安全性考量

- **藥物交互作用**：已查得 44 筆交互作用紀錄，以下為部分中度等級項目：Obeticholic acid、Naltrexone、Deferasirox、Osilodrostat、Anagrelide、Asparaginase、Brentuximab vedotin、Clofarabine、Methotrexate、Epirubicin。
- **知識圖譜中與疾病相關的禁忌訊號**（非仿單內容）：嗜中性白血球減少、顆粒球缺乏症、物質濫用/依賴、高膽紅素血症、Gilbert 症候群、間質性肺病、藥物性肝損傷。
- 文獻也指出口服 riluzole 常見 ALT 升高，使用時應留意肝功能。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
排名第一的預測沒有臨床試驗、沒有文獻，也找不到合理的機轉連結，證據等級為 L5，僅是模型輸出。前十名中多數同為 L5，只有「ALS 易感性」有間接的綜述證據（L4）。

**若要推進需要：**
- 取得 Riluzole 詳細的作用機轉資料
- 針對多小腦回症等皮質發育異常，進行機轉與前臨床文獻檢索
- 若優先考慮機轉較合理的運動神經元疾病（如單肢肌萎縮症、ALS 第 22 型），需進一步蒐集病例或試驗證據
- 確認劑型、給藥途徑與目標族群（如兒童）的適用性
- 納入肝功能與血球監測的安全性計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證字號寫成「衛部藥輸字第XXXXXX號」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 「Riluzole 是目前唯一被核准用於 ALS 治療的藥物」 | 報告重生後已無此錯誤（2026-10-15：新報告正文未再寫 riluzole 是唯一核准用於 ALS 的藥物（文獻表引述的是回顧文章「唯一被證實可延長存活」的結論）；原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-03 | ALS 第 22 型 (amyotrophic lateral sclerosis type 22)：疑為已核准用途，標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [US FDA label (DailyMed)：RILUZOLE TABLET, FILM COATED [FLORIDA PHARMACEUTICAL PRODUCTS, LLC]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ccead445-970c-46a1-9532-2848cc2aa3b6)；[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-03 | ALS 第 22 型 (amyotrophic lateral sclerosis type 22)預測重審結果（已核准用途，撤回） | 重審：撤回，證據等級 本頁未列等級（「為什麼這個預測合理」段的敘述）→撤回（已核准用途，不列新適應症等級） | [US FDA label (DailyMed)：RILUZOLE TABLET, FILM COATED [FLORIDA PHARMACEUTICAL PRODUCTS, LLC]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=ccead445-970c-46a1-9532-2848cc2aa3b6)；[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-12-01 修訂，前版保留於紀錄） | [ChEMBL CHEMBL744 (riluzole): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL744) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 4 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

