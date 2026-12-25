---
layout: default
title: Ioversol
parent: 僅模型預測 (L5)
nav_order: 152
evidence_level: L5
indication_count: 9
monitor_inn: "Ioversol"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis", "brachyolmia", "hemoglobinopathy", "brachyolmia-amelogenesis imperfecta syndrome", "acromesomelic dysplasia, Hunter-Thompson type", "myosclerosis", "colobomatous microphthalmia-rhizomelic dysplasia syndrome", "alopecia"]
last_modified_at: 2026-11-20
description: "Ioversol：預測新適應症為退化性關節炎 (Osteoarthritis)（證據等級 L5）。原適應症：作為心臟血管系統之 X 射線攝影，包括腦部、冠狀、末梢、內臟及腎動脈攝影、主動脈攝影、左心室攝影"
---

# Ioversol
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

## Ioversol：從心臟血管 X 射線攝影到退化性關節炎
{: .text-alpha }

## 一句話總結

Ioversol 是碘化造影劑，原本用於心臟血管、腦部血管及電腦斷層等 X 射線攝影。
TxGNN 模型預測它可能對**退化性關節炎 (Osteoarthritis)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇**間接相關文獻，且該文獻研究的是以碘化油劑進行的栓塞術，不是 ioversol 本身的治療作用。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 作為心臟血管系統之 X 射線攝影，包括腦部、冠狀、末梢、內臟及腎動脈攝影、主動脈攝影、左心室攝影；亦用於電腦斷層掃描時頭部及身體的對照增強，以及靜脈排泄性尿路 X 射線攝影 |
| 預測新適應症 | 退化性關節炎 (Osteoarthritis) |
| TxGNN 預測分數 | 0.9963 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 6 張） |
| 許可證數 | 6 張（有效單方 2／有效複方 0／已註銷 4） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ioversol 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「血管內注射ioversol可使造影劑流經路徑上的血管顯影，從而在出現顯著血液稀釋之前，可透過放射攝影顯示內部結構。快速靜脈注射後30至60秒內，即可在腎實質中觀察到ioversol。」英文原文："Intravascular injection of ioversol opacifies those vessels in the path of the flow of the contrast medium, permitting radiographic visualization of the internal structures until significant hemodilution occurs. Ioversol may be visualized in the renal parenchyma within 30 to 60 seconds following rapid intravenous injection."（[DailyMed: Optiray 320 (ioversol) prescribing information, Liebel-Flarsheim Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6cb6ca5f-b249-49b0-a9eb-8aa583da7c74)，版本日期 2025-12-29；查閱日期 2026-11-19）。Ioversol 是不具藥理活性的碘化造影劑，作用在於影像對比增強，沒有已知的抗發炎或軟骨保護作用。

唯一被連結的文獻 (LipioJoint-1) 研究的是使用碘化油性乳劑進行膝部動脈栓塞，用於治療膝關節退化性關節炎。這是一種介入性手術，與 ioversol 的關聯屬間接，不構成 ioversol 的治療機轉。因此，這項預測目前主要依賴 TxGNN 的網路分數，缺乏藥理上的支持。

由於沒有任何已引用的研究直接探討 ioversol 用於退化性關節炎，證據等級依規則定為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [38102013](https://pubmed.ncbi.nlm.nih.gov/38102013/) | 2024 | Cohort | Diagnostic and interventional imaging | LipioJoint-1 試驗評估以碘化油性乳劑進行暫時性膝動脈栓塞治療膝關節退化性關節炎的安全性與療效；使用的並非 ioversol，屬間接相關 |

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Ioversol 的不重複許可證共 **6 張**：有效單方 2 張、有效複方 0 張、已註銷 4 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第020493號 | 歐得利３２０造影劑 | 注射劑 | 台灣古爾貝特股份有限公司 | 2029/06/15 | 作為心臟血管系統之Ｘ射線攝影。其用途包括：腦部冠狀、末稍、內臟及腎動脈Ｘ射線攝影，主動脈Ｘ射線攝影及左心室Ｘ射線攝影。亦同時拍電腦斷層掃瞄時頭部及身體之對照介質顯影加強劑及靜脈排泄… |
| 衛署藥輸字第022492號 | 歐得利350造影劑 | 注射劑 | 台灣古爾貝特股份有限公司 | 2029/05/31 | 成人冠狀動脈攝影和心室Ｘ射線攝影、週邊和內臟血管攝影、拍攝電腦斷層掃描時頭部及身體之靜脈對照增強劑、排泄性尿路Ｘ射線攝影、靜脈數位減法血管Ｘ射線攝影和靜脈Ｘ射線攝影。兒童心臟血管Ｘ… |

<details><summary><strong>已註銷</strong>（4 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第018460號</td><td>歐得利１６０造影劑</td><td>TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)、IOVERSO…</td><td>2014/04/28</td></tr><tr><td>衛署藥輸字第018461號</td><td>歐得利２４０造影劑</td><td>IOVERSOL、TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL…</td><td>2014/11/05</td></tr><tr><td>衛署藥輸字第018463號</td><td>歐得利３２０造影劑</td><td>IOVERSOL</td><td>2022/04/11</td></tr><tr><td>衛署藥輸字第021156號</td><td>加拿大 "麥林可" 歐得利２４０造影劑</td><td>TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)、IOVERSO…</td><td>2014/11/12</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-ioversol-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Ioversol 的資料共有 6 張許可證，其中現行有效 2 張、已註銷 4 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 2 |
| 許可證持有藥商 | 台灣古爾貝特股份有限公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-ioversol-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共記錄 167 筆交互作用，以下為部分列為「Major」等級者：
  - Metformin
  - Amphotericin B（含脂質複合體、膽固醇硫酸酯、脂質體劑型）
  - Mesalazine、Balsalazide、Olsalazine、Sulfasalazine
  - Vancomycin
  - Kanamycin、Neomycin、Streptomycin
  - Polymyxin B

  Mannitol 為「Moderate」等級。

其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自 TxGNN 分數，沒有任何臨床試驗，唯一文獻研究的是不同的栓塞手術，且 ioversol 本身沒有已知的抗關節炎藥理作用。
- Ioversol 為診斷用造影劑，目前沒有支持其治療退化性關節炎的證據。

**若要推進需要：**
- 補充 ioversol 的作用機轉資料，釐清是否存在可信的藥理路徑
- 找到直接以 ioversol 研究退化性關節炎的前臨床或臨床研究
- 若仍想探討，需先釐清造影劑作為診斷輔助與作為治療的差異，以及可行的給藥途徑

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Optiray 320 (ioversol) prescribing information, Liebel-Flarsheim Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=6cb6ca5f-b249-49b0-a9eb-8aa583da7c74) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

