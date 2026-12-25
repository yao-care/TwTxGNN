---
layout: default
title: Polyethylene Glycol 400
parent: 僅模型預測 (L5)
nav_order: 221
evidence_level: L5
indication_count: 2
monitor_inn: "Polyethylene glycol 400"
predicted_indications: ["bronchitis", "congenital ichthyosiform erythroderma"]
last_modified_at: 2026-11-25
description: "Polyethylene Glycol 400：預測新適應症為支氣管炎 (Bronchitis)（證據等級 L5）。原適應症：暫時緩解因眼睛乾澀所引起之灼熱感與刺激感（人工淚液複方）"
---

# Polyethylene Glycol 400
{: .fs-9 }

證據等級: **L5** | 預測適應症: **2** 個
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

## Polyethylene glycol 400：從人工淚液到支氣管炎
{: .text-alpha }

<!-- review:begin polyethylene_glycol_400-title-2026-11-25 -->

> **查核更正（2026-11-25）**：原寫「## Polyethylene glycol 400：從便秘到支氣管炎」。便秘是聚乙二醇 4000（PEG 4000／macrogol 4000）製劑的適應症；含 PEG 400 的現行有效許可證都是人工淚液複方。依據：[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end polyethylene_glycol_400-title-2026-11-25 -->

## 一句話總結

Polyethylene glycol 400（聚乙二醇 400）是一種親水性高分子，在台灣的許可證中是人工淚液與軟膏基劑的成分（現行有效許可證都是人工淚液複方，核准暫時緩解眼睛乾澀引起的灼熱感與刺激感）；成人及八歲以上兒童便秘的症狀治療是聚乙二醇 4000 製劑的適應症。
TxGNN 模型預測它可能對**支氣管炎 (Bronchitis)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個預測，僅屬模型推論。

<!-- review:begin polyethylene_glycol_400-summary-2026-11-25 -->

> **查核更正（2026-11-25）**：原寫「在台灣原本用於成人及八歲以上兒童便秘的症狀治療，也常作為軟膏基劑與人工淚液的成分。」。「成人及八歲以上兒童便秘的症狀治療」是聚乙二醇 4000（如衛署藥輸字第023462號「腹樂疏」）的適應症，不是 PEG 400；含 PEG 400 的現行有效許可證都是人工淚液複方（如衛署藥輸字第024065號「視舒坦」點眼液）。依據：[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end polyethylene_glycol_400-summary-2026-11-25 -->

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 暫時緩解因眼睛乾澀所引起之灼熱感與刺激感（含 PEG 400 的現行有效許可證都是人工淚液複方，如衛署藥輸字第024065號） |
| 預測新適應症 | 支氣管炎 (Bronchitis) |
| TxGNN 預測分數 | 0.9958 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 14 張） |
| 許可證數 | 14 張（有效單方 0／有效複方 3／已註銷 11） |
| 建議決策 | Hold |

<!-- review:begin polyethylene_glycol_400-original-indication-2026-11-25 -->

> **查核更正（2026-11-25）**：原寫「原適應症／成人和八歲及以上兒童便秘的症狀治療」。原文是聚乙二醇 4000 製劑（衛署藥輸字第023462號「腹樂疏」、衛部藥製字第060864號「寶淨」）的適應症，是另一個藥；改為含 PEG 400 的現行有效許可證（人工淚液複方）核准的適應症。依據：[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end polyethylene_glycol_400-original-indication-2026-11-25 -->

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。根據已知資訊，Polyethylene glycol 400 是一種惰性的親水性聚合物，主要用作賦形劑、潤滑劑，以及滲透性或保濕成分。在便秘適應症中，其作用來自滲透性緩瀉；在眼用與軟膏製劑中，則作為保濕與基劑成分。

目前找不到與支氣管炎相關的已確立藥理機轉。便秘與支氣管炎在病理與治療標的上沒有明顯關聯，因此這項預測缺乏臨床與機轉證據支持。高預測分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，而非生物學證據。

<!-- review:begin polyethylene_glycol_400-why-constipation-2026-11-25 -->

> **查核加註（2026-11-25）**：本段與上一段所說的「便秘適應症」是聚乙二醇 4000 製劑（如衛署藥輸字第023462號「腹樂疏」）的適應症，不是 PEG 400；含 PEG 400 的現行有效許可證都是人工淚液複方。原文保留。依據：[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end polyethylene_glycol_400-why-constipation-2026-11-25 -->

另一個被預測的適應症是**先天性魚鱗癬樣紅皮症 (Congenital Ichthyosiform Erythroderma)**，預測分數為 0.9910。PEG 400 的保濕特性在外用基劑中理論上可幫助皮膚補水，但它對角質化缺陷沒有疾病修飾作用，此連結同樣僅屬推測，也沒有試驗或文獻佐證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Polyethylene Glycol 400 的不重複許可證共 **14 張**：有效單方 0 張、有效複方 3 張、已註銷 11 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（3 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛署藥輸字第024065號 | 視舒坦人工淚液點眼液 | PROPYLENE GLYCOL (EQ TO 1,2-DIHYDROXYPROPANE)(EQ TO 1,2-PROP… | 點眼液劑 | 暫時緩解因眼睛乾澀所引起灼熱感與刺激感。 |
| 衛署藥輸字第025042號 | “愛爾康法國廠”視舒坦單支裝人工淚液點眼液 | POLYETHYLENE GLYCOL 400、PROPYLENE GLYCOL | 點眼液劑 | 暫時緩解因眼睛乾澀所引起灼熱感與刺激感。 暫時緩解因配戴隱形眼鏡造成之不適。 |
| 衛部藥輸字第027112號 | 視舒坦玻尿酸人工淚液點眼液 | POLYETHYLENE GLYCOL 400、PROPYLENE GLYCOL、HYALURONATE SODIUM… | 無菌眼用液劑 | 暫時緩解因眼睛乾澀所引起的灼熱感及刺激感。 |

<details><summary><strong>已註銷</strong>（11 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥製字第002725號</td><td>水溶性軟膏</td><td>POLYETHYLENE GLYCOL 4000、POLYETHYLENE GLYCOL 400</td><td>2013/10/15</td></tr><tr><td>內衛藥製字第003001號</td><td>聚乙烯二醇膏</td><td>POLYETHYLENE GLYCOL 400、POLYETHYLENE GLYCOL 4000</td><td>1988/07/19</td></tr><tr><td>內衛藥製字第005043號</td><td>水溶性軟膏</td><td>POLYETHYLENE GLYCOL 400、POLYETHYLENE GLYCOL 4000</td><td>2013/09/26</td></tr><tr><td>衛署藥製字第017155號</td><td>妥那膚藥膏</td><td>POLYETHYLENE GLYCOL 4000、POLYETHYLENE GLYCOL 400、TOLNAFTATE</td><td>2010/02/08</td></tr><tr><td>衛署藥輸字第007359號</td><td>密類維他糖衣錠</td><td>POVIDONE (EQ TO POLYVINYL PYRROLIDONE)( EQ TO PVP ) ( EQ TO…</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第008036號</td><td>蘇兒別斯軟膏</td><td>POLYETHYLENE GLYCOL 400、POLYETHYLENE GLYCOL 4000</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第008778號</td><td>膚定寧抗生素紗布</td><td>NEOMYCIN SULFATE、POLYETHYLENE GLYCOL 400、LIQUID PARAFFIN (EQ…</td><td>1993/04/15</td></tr><tr><td>衛署藥輸字第022220號</td><td>專業眼藥水－特殊配方</td><td>POLYETHYLENE GLYCOL 400、TETRAHYDROZOLINE HCL</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第022590號</td><td>眼聖滋潤眼藥水</td><td>POVIDONE (EQ TO POLYVINYL PYRROLIDONE)( EQ TO PVP ) ( EQ TO…</td><td>2013/12/16</td></tr><tr><td>衛署藥輸字第026035號</td><td>視舒坦人工淚液凝膠</td><td>PROPYLENE GLYCOL (EQ TO 1,2-DIHYDROXYPROPANE)(EQ TO 1,2-PROP…</td><td>2024/05/17</td></tr><tr><td>衛部藥輸字第027214號</td><td>"愛爾康新加坡廠"視舒坦人工淚液點眼液</td><td>PROPYLENE GLYCOL (EQ TO 1,2-DIHYDROXYPROPANE)(EQ TO 1,2-PROP…</td><td>2022/02/14</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-polyethylene_glycol_400-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Polyethylene Glycol 400 的資料共有 14 張許可證，其中現行有效 3 張、已註銷 11 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 點眼液劑 | 2 |
| 劑型 | 無菌眼用液劑 | 1 |
| 許可證持有藥商 | 瑞士商愛爾康大藥廠股份有限公司台灣分公司 | 3 |
| 單複方 | 複方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-polyethylene_glycol_400-1 -->

## 安全性考量

- **知識圖譜標示的禁忌相關疾病**（來自 TxGNN 知識圖譜的藥物－疾病關聯，非仿單內容），主要包括：
  - 腸道相關：腸阻塞、腸梗阻、麻痺性腸阻塞、毒性巨結腸、幽門狹窄、闌尾炎
  - 腎臟與電解質：腎臟疾病、無尿、鉀缺乏、高血鈣、腎鈣質沉著症、磷代謝異常
  - 心血管與代謝：高血壓、鬱血性心衰竭、心血管疾病、糖尿病、糖尿病酮酸中毒、高血糖
  - 其他：癲癇、甲狀腺功能亢進（含 Graves 病）、閉角型青光眼、眼部感染、結膜炎

  這些關聯不一定代表單方 PEG 400 的正式禁忌，使用前仍須對照各製劑的原廠仿單。
- **藥物交互作用**：本次資料中查無交互作用紀錄。

其餘警語與禁忌症資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型，沒有臨床試驗與文獻，證據等級為 L5。
- PEG 400 是惰性賦形劑與滲透性成分，與支氣管炎之間沒有已知的機轉連結。

**若要推進需要：**
- 補齊作用機轉資料，並評估是否存在與呼吸道發炎相關的生物學路徑
- 進行系統性文獻檢索，確認是否有任何前臨床或臨床訊號
- 釐清給藥途徑（口服、吸入或其他）與支氣管炎治療的可行性
- 若有初步訊號，再設計前臨床研究驗證，之後才考慮臨床試驗

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 「腹樂疏口服懸液用粉劑」列（主成分為 PEG 4000） | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-25 | 標題以便秘為原用途（便秘是 PEG 4000 的適應症） | 更正 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-25 | 稱 PEG 400 在台灣原本用於便秘（便秘是 PEG 4000 的適應症） | 更正 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-25 | 「原適應症」取自 PEG 4000 許可證 | 更正 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-25 | description 的原適應症取自 PEG 4000 許可證 | 頁面描述（description）更正：原「原適應症：成人和八歲及以上兒童便秘的症狀治療」→「原適應症：暫時緩解因眼睛乾澀所引起之灼熱感與刺激感（人工淚液複方）」 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-25 | 推論以便秘為本藥的適應症 | 加註 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

