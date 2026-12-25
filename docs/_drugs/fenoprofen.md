---
layout: default
title: Fenoprofen
parent: 僅模型預測 (L5)
nav_order: 107
evidence_level: L5
indication_count: 9
monitor_inn: "Fenoprofen"
predicted_indications: ["acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "myosclerosis", "brachyolmia", "brachydactyly-syndactyly syndrome", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "pseudoachondroplasia", "WHIM syndrome", "ankylosing spondylitis"]
last_modified_at: 2026-11-20
description: "Fenoprofen：預測新適應症為肢端中段發育不良，Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)（證據等級 L5）。原適應症：鎮痛"
---

# Fenoprofen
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

## Fenoprofen：非類固醇抗發炎藥（COX 抑制劑） → 肢端中段發育不良，Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)
{: .text-alpha }

## 一句話總結

Fenoprofen 是一種非類固醇抗發炎藥（NSAID），透過抑制環氧化酶（COX）來發揮止痛、消炎與解熱作用。
TxGNN 模型預測它可能對**肢端中段發育不良，Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個預測，僅有模型分數。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 鎮痛（現行有效許可證：衛署藥製字第037862號、第041435號；其餘 8 張已註銷） |
| 預測新適應症 | 肢端中段發育不良，Hunter-Thompson 型 (acromesomelic dysplasia, Hunter-Thompson type) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 10 張） |
| 許可證數 | 10 張（有效單方 2／有效複方 0／已註銷 8） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fenoprofen 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Fenoprofen 具有止痛、抗發炎及解熱特性。與其他 NSAIDs 一樣，FENOPRON TM 的作用機轉尚未完全明瞭，但涉及抑制環氧化酶（COX-1 及 COX-2）。」英文原文："Fenoprofen has analgesic, anti-inflammatory, and antipyretic properties. The mechanism of action of FENOPRON TM, like that of other NSAIDs, is not completely understood but involves inhibition of cyclooxygenase (COX-1 and COX-2)."（[DailyMed: Fenopron Tm (fenoprofen calcium) prescribing information, Galt Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ed1a69a-2375-4cc8-ac2f-1201d7e0b9d0)，版本日期 2026-02-16；查閱日期 2026-11-19）。已知 Fenoprofen 屬於 COX-1/COX-2 抑制劑，主要透過減少前列腺素合成來緩解疼痛與發炎。

Hunter-Thompson 型肢端中段發育不良是一種罕見的骨骼發育疾病，與 CDMP1/GDF5 訊號傳遞缺陷有關。這條路徑與 COX 抑制並無已知關聯，因此從機轉上看，這個預測缺乏支持。就算 NSAID 對骨骼疾病的繼發性疼痛有緩解可能，也無法處理疾病本身的成因。

總體而言，這個預測目前僅是模型輸出，沒有任何實證依據，應視為假說。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Fenoprofen 的不重複許可證共 **10 張**：有效單方 2 張、有效複方 0 張、已註銷 8 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第037862號 | 伏炎痛膠囊 | 膠囊劑 | 西德有機化學藥品股份有限公司 | 2029/08/02 | 鎮痛。 |
| 衛署藥製字第041435號 | "應元"炎普朗膠囊２００毫克（芬諾普芬） | 膠囊劑 | 應元化學製藥股份有限公司 | 2027/06/26 | 鎮痛。 |

<details><summary><strong>已註銷</strong>（8 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第011765號</td><td>風諾保膠囊３００公絲</td><td>FENOPROFEN (CALCIUM)</td><td>2002/09/02</td></tr><tr><td>衛署藥製字第022278號</td><td>痛保膠囊２００公絲（芬諾普芬）</td><td>FENOPROFEN (CALCIUM)</td><td>2002/09/02</td></tr><tr><td>衛署藥輸字第001373號</td><td>菲諾普魯芬鈣</td><td>FENOPROFEN CALCIUM</td><td>1987/09/21</td></tr><tr><td>衛署藥輸字第015760號</td><td>芬諾普芬鈣（膠囊用）</td><td>FENOPROFEN CALCIUM</td><td>2016/05/18</td></tr><tr><td>衛署藥輸字第016969號</td><td>芬諾普芬鈣</td><td>FENOPROFEN CALCIUM</td><td>2004/12/23</td></tr><tr><td>衛署藥輸字第019161號</td><td>芬諾普芬鈣</td><td>FENOPROFEN CALCIUM</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第019882號</td><td>芬諾普芬鈣</td><td>FENOPROFEN CALCIUM</td><td>1999/10/25</td></tr><tr><td>衛署藥輸字第019945號</td><td>芬諾普芬鈣</td><td>FENOPROFEN CALCIUM</td><td>2000/10/18</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-fenoprofen-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Fenoprofen 的資料共有 10 張許可證，其中現行有效 2 張、已註銷 8 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膠囊劑 | 2 |
| 許可證持有藥商 | 西德有機化學藥品股份有限公司 | 1 |
| 許可證持有藥商 | 應元化學製藥股份有限公司 | 1 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-fenoprofen-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共收錄 159 筆交互作用，其中較需留意的中度交互作用包括：
  - 皮質類固醇類：Hydrocortisone、Dexamethasone、Betamethasone、Triamcinolone、Budesonide
  - 阿斯匹靈 (Acetylsalicylic acid)
  - 降血糖藥：Metformin、Glimepiride、Chlorpropamide
  - 水楊酸類腸道消炎藥：Mesalazine、Balsalazide
  - 其他：鉀鹽類（Potassium citrate、Potassium bicarbonate）及部分瀉劑腸道準備製劑
- 與 Famotidine、Ranitidine、Cimetidine、Linaclotide 之交互作用屬輕度。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測沒有任何臨床試驗或文獻支持，機轉上也與 COX 抑制無明確關聯，證據等級為 L5。

**若要推進需要：**
- 釐清 Fenoprofen 與 CDMP1/GDF5 訊號路徑之間是否存在任何機轉連結
- 取得前臨床或疾病模型的實驗證據
- 確認此罕見疾病族群的潛在療效目標（例如僅緩解疼痛，或改變疾病進程）
- 補充完整的作用機轉資料與仿單安全性資訊

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 原核准適應症取自已註銷許可證 | 報告重生後已無此錯誤（2026-10-15：新報告「原適應症」列為有效許可證的「鎮痛」；標題、一句話總結、預測理由與結論仍把已註銷許可證的關節炎適應症當原用途，另有查核紀錄處理；原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 「原核准適應症中也包含關節強硬性脊椎炎」 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為加註（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-04 | 頁首證據等級 | 報告重生後已無此錯誤（2026-10-16：報告重生後頁首依新報告為 L3，此筆記的是舊版報告的重算；原為頁首等級依總覽表重算（原 L5→L2）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-10-16 | 標題以風濕性關節炎為原用途 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 一句話總結把已註銷許可證的適應症寫成原用途 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 結論稱與既有核准適應症（關節強硬性脊椎炎）重疊 | 許可證表程式修正後已無此錯誤（2026-10-28：原適應症列改為現行有效許可證（衛署藥製字第037862號、第041435號）所載「鎮痛」；已註銷的 011765 號適應症（含關節強硬性脊椎炎）不再列為原適應症（2026-10-28 用戶核准的處理方案）；原為加註（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 模型排名寫第 1839 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為更正（2026-10-16 修訂，前版保留於紀錄）） | [TwTxGNN TxGNN 深度學習預測檔 txgnn_dl_predictions.csv.gz（2026-10-12 產出；封存於 GitHub Release data-20261015 的 TwTxGNN-data 包，yao-care/txgnn 私有 repo）](https://github.com/yao-care/txgnn/releases/tag/data-20261015) |
| 2026-10-16 | 一句話總結稱含 2 篇雙盲交叉試驗 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為加註） | [本頁「文獻證據」表](https://twtxgnn.yao.care/drugs/fenoprofen/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Fenopron Tm (fenoprofen calcium) prescribing information, Galt Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2ed1a69a-2375-4cc8-ac2f-1201d7e0b9d0) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

