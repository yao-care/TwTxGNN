---
layout: default
title: Iodixanol
parent: 僅模型預測 (L5)
nav_order: 149
evidence_level: L5
indication_count: 2
monitor_inn: "Iodixanol"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis"]
last_modified_at: 2026-11-20
description: "Iodixanol：預測新適應症為退化性關節炎 (Osteoarthritis)（證據等級 L5）。原適應症：X 光對比劑：用於心臟血管、腦血管、周邊動脈造影、腹腔動脈造影、泌尿道攝影、靜脈造影、電腦斷層影像加強"
---

# Iodixanol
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

## Iodixanol：從 X 光對比劑到退化性關節炎
{: .text-alpha }

## 一句話總結

Iodixanol 是一種等滲透壓的碘化 X 光對比劑，在台灣核准用於血管造影、泌尿道造影、電腦斷層加強及脊髓造影。
TxGNN 模型預測它可能對**退化性關節炎 (Osteoarthritis)** 有效，但目前**沒有臨床試驗**，僅有 **5 篇文獻**，且內容都是把它當作影像診斷劑使用，並非治療證據。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | X 光對比劑：用於心臟血管、腦血管、周邊動脈造影、腹腔動脈造影、泌尿道攝影、靜脈造影、電腦斷層影像加強；腰椎、胸椎及頸椎之脊髓造影 |
| 預測新適應症 | 退化性關節炎 (Osteoarthritis) |
| TxGNN 預測分數 | 0.9907 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 2 張／共 2 張） |
| 許可證數 | 2 張（有效單方 2／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Iodixanol 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「血管內注射 iodixanol 可使顯影劑流經路徑上的血管顯影不透光，從而使內部結構得以顯像。在身體造影中，含碘顯影劑會由血管內擴散至血管外腔隙。」英文原文："Intravascular injection of iodixanol opacifies vessels in the path of flow of the contrast agent, permitting visualization of internal structures. In imaging of the body, iodinated contrast agents diffuse from the vascular into the extravascular space."（[DailyMed: Visipaque (iodixanol) prescribing information, GE Healthcare Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d964c13-88ad-43be-88d4-a3a7ea4d5b5e)，版本日期 2026-10-16；查閱日期 2026-11-19）。Iodixanol 是等滲透壓的碘化對比劑，其功能是在 X 光下提高組織與血管的影像對比，而不是調節疾病過程。

退化性關節炎是關節軟骨與軟骨下骨的退化性疾病。目前查到的文獻，是把 iodixanol 當作電腦斷層的示蹤劑，用來觀察軟骨結構以及溶質在軟骨與軟骨下骨之間的傳輸，也就是診斷與研究工具的用途，並非治療用途。

因此，從機轉上看不出 iodixanol 有抗發炎、保護軟骨或改善疾病進程的作用。TxGNN 的高分是模型預測，並沒有實際的治療證據支持。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39012563](https://pubmed.ncbi.nlm.nih.gov/39012563/) | 2024 | 體外研究 | Annals of Biomedical Engineering | 以奈米粒子擴散的電腦斷層影像與有限元素模型，呈現軟骨的功能細節 |
| [40155520](https://pubmed.ncbi.nlm.nih.gov/40155520/) | 2025 | 體外研究 | Annals of Biomedical Engineering | 在光子計數電腦斷層中使用雙重對比劑，評估關節軟骨健康 |
| [28063646](https://pubmed.ncbi.nlm.nih.gov/28063646/) | 2017 | 體外研究 | Journal of Biomechanics | 以 iodixanol 作為電腦斷層對比劑，研究軟骨與軟骨下骨板交界處的通透性 |
| [27793406](https://pubmed.ncbi.nlm.nih.gov/27793406/) | 2016 | 體外研究 | Journal of Biomechanics | 以電腦斷層與有限元素模型分析中性溶質穿越骨軟骨交界的傳輸 |
| [30374787](https://pubmed.ncbi.nlm.nih.gov/30374787/) | 2018 | 體外研究 | Journal of Experimental Orthopaedics | 碘對比劑在早期時間點不影響富血小板血漿的功能 |

以上文獻均未評估 iodixanol 對退化性關節炎的治療效果。

---

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Iodixanol 的不重複許可證共 **2 張**：有效單方 2 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（2 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第023365號 | 易渠派克  注射劑  270公絲碘/公撮 | 注射劑 | 奇異亞洲醫療設備股份有限公司 | 2032/01/24 | X光對比劑:用於心臟血管、腦血管、周邊動脈造影、腹腔動脈造影、泌尿道攝影、靜脈造影、電腦斷層影像加強。腰椎、胸椎及頸椎之脊髓造影。 |
| 衛署藥輸字第023367號 | 易渠派克 注射劑 320 毫克碘/毫升 | 注射劑 | 奇異亞洲醫療設備股份有限公司 | 2032/01/28 | X光對比劑:用於心臟血管、腦血管、周邊動脈造影、腹腔動脈造影、泌尿道造影、靜脈造影、電腦斷層影像加強。腰椎、胸椎及頸椎之脊髓造影。 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-iodixanol-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Iodixanol 的資料共有 2 張許可證，其中現行有效 2 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 2 |
| 許可證持有藥商 | 奇異亞洲醫療設備股份有限公司 | 2 |
| 單複方 | 單方 | 2 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 2 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-iodixanol-1 -->

## 安全性考量

- **藥物交互作用**：共查到 148 筆交互作用紀錄，其中多筆為嚴重等級（Major），主要包括：
  - Metformin
  - Amphotericin B 及其各種劑型
  - Mesalazine、Balsalazide、Olsalazine、Sulfasalazine
  - 胺基糖苷類與多肽類抗生素：Vancomycin、Kanamycin、Neomycin、Streptomycin、Polymyxin B
  - Mannitol 為中度（Moderate）

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 目前沒有任何臨床試驗，文獻也只涉及 iodixanol 作為影像診斷劑的用途，沒有直接研究它對退化性關節炎的治療效果，證據等級為 L5。
- 缺乏作用機轉資料，也看不出合理的治療機轉。

**若要推進需要：**
- 補充 iodixanol 的作用機轉資料，並釐清是否存在對關節組織的生物學作用。
- 進行前臨床研究，驗證其對軟骨或關節發炎的潛在治療效果。
- 評估關節內給藥的可行性與安全性，因為目前核准的劑型與給藥途徑並非針對關節治療。

---

**補充：** 本次資料中的第二個預測（類風濕性關節炎）同樣只有模型預測，沒有臨床試驗；唯一的文獻是另一種對比劑（iohexol）的過敏脫敏個案報告，與治療無關，證據等級同為 L5，建議同樣維持 Hold。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Visipaque (iodixanol) prescribing information, GE Healthcare Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d964c13-88ad-43be-88d4-a3a7ea4d5b5e) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 2 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

