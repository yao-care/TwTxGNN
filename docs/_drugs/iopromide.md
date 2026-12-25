---
layout: default
title: Iopromide
parent: 僅模型預測 (L5)
nav_order: 151
evidence_level: L5
indication_count: 9
monitor_inn: "Iopromide"
predicted_indications: ["osteoarthritis", "rheumatoid arthritis", "brachyolmia", "acromesomelic dysplasia, Hunter-Thompson type", "brachyolmia-amelogenesis imperfecta syndrome", "alopecia", "myosclerosis", "hemoglobinopathy", "pseudoachondroplasia"]
last_modified_at: 2026-11-20
description: "Iopromide：預測新適應症為骨關節炎 (Osteoarthritis)（證據等級 L5）。原適應症：電腦斷層攝影、數位化減影血管造影術、靜脈內尿路造影、動脈造影、特別是心血管造影及身體空腔部份（如關節攝影、廔管造影）"
---

# Iopromide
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

## Iopromide：從影像對比造影到退化性關節炎（骨關節炎）
{: .text-alpha }

## 一句話總結

Iopromide 是一種含碘的非離子型對比劑，在台灣用於電腦斷層、血管造影、尿路造影等 X 光影像檢查。
TxGNN 模型預測它可能對**骨關節炎 (Osteoarthritis)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅為模型的計算預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 電腦斷層攝影、數位化減影血管造影術、靜脈內尿路造影、動脈造影、特別是心血管造影及身體空腔部份（如關節攝影、廔管造影）；另適用於成人對比增強乳房攝影（CEM） |
| 預測新適應症 | 骨關節炎 (Osteoarthritis) |
| TxGNN 預測分數 | 0.9953 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 3 張） |
| 許可證數 | 3 張（有效單方 3／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Iopromide 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「血管內注射 iopromide 可使有顯影劑存在的血管顯影不透光，透過光子衰減作用，使內部結構得以進行放射線顯像。在身體造影中，含碘顯影劑會由血管擴散至血管外腔隙。」英文原文："Intravascular injection of iopromide opacifies those vessels where the contrast agent is present, permitting radiographic visualization of the internal structures through attenuation of photons. In imaging of the body, iodinated contrast agents diffuse from the vessels into the extravascular space."（[DailyMed: Ultravist (iopromide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df917c3a-59a2-4ed1-8470-8a5394c73325)，版本日期 2026-03-02；查閱日期 2026-11-19）。Iopromide 是含碘的非離子型 X 光對比劑，作用是讓組織在影像上顯影，本身沒有已知的藥理活性可作用於關節軟骨退化。

TxGNN 模型（深度學習）給出高分，可能反映模型在相關疾病之間學到的相似性，並非生物學證據。然而關節腔內使用屬於**診斷用途**，而非治療。

因此，這個預測在機轉上缺乏可信的依據，在取得實際研究證據前，應視為計算上的假說。

其他同批預測（類風濕性關節炎、短軀幹發育不良 brachyolmia、Hunter-Thompson 型肢中發育不良、假性軟骨發育不全、禿髮、肌硬化症、血紅素病變等）同樣沒有臨床試驗與文獻，機轉上也無合理連結。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Iopromide 的不重複許可證共 **3 張**：有效單方 3 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第016018號 | 優照維斯碘含量３７０毫克/毫升 | 注射劑 | 台灣拜耳股份有限公司 | 2029/09/07 | 1. 電腦斷層攝影、數位化減影血管造影術、靜脈內尿路造影、動脈造影、特別是心血管造影及身體空腔部份(如關節攝影、廔管造影)，但脊椎造影、腦室攝影及腦池攝影除外。 2. 適用於成人對… |
| 衛署藥輸字第016019號 | 優照維斯碘含量３００毫克/毫升 | 注射劑 | 台灣拜耳股份有限公司 | 2029/09/07 | 1. 電腦斷層攝影、數位化減影血管造影術、靜脈內尿路造影、末梢靜脈X-光造影、靜脈造影、動脈造影及身體空腔部份(如關節攝影、子宮輸卵管攝影，廔管造影)，但脊椎造影、腦室攝影及腦池攝… |
| 衛署藥輸字第016804號 | 優照維斯碘含量２４０毫克/毫升注射液 | 注射劑 | 台灣拜耳股份有限公司 | 2028/08/17 | 電腦斷層攝影、數位化減影血管造影術、靜脈造影、尿路造影、末梢靜脈Ｘ－光造影及身體空腔部份（如關節攝影、子宮輸卵管Ｘ光攝影、瘻管造影）、但脊椎造影、腦室攝影及腦池攝影除外 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-iopromide-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Iopromide 的資料共有 3 張許可證，其中現行有效 3 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 3 |
| 許可證持有藥商 | 台灣拜耳股份有限公司 | 3 |
| 單複方 | 單方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-iopromide-1 -->

## 安全性考量

- **藥物交互作用**：共查得 202 筆交互作用紀錄，其中以下列為嚴重等級（Major）的代表：
  - Metformin（二甲雙胍）
  - Amphotericin B（及其脂質複合物、膽固醇硫酸酯、微脂體劑型）
  - Mesalazine、Balsalazide、Olsalazine、Sulfasalazine
  - Vancomycin
  - 胺基糖苷類抗生素：Kanamycin、Neomycin、Streptomycin
  - Polymyxin B
- 另有中度等級的 Mannitol，以及等級未明的 Clotrimazole、Acetylsalicylic acid、Bupropion、Dexamethasone、Pantoprazole。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自 TxGNN 模型，沒有任何臨床試驗或文獻直接研究骨關節炎，證據等級為 L5。
- Iopromide 為診斷用對比劑，機轉上沒有治療關節退化的合理依據。

**若要推進需要：**
- 補充 iopromide 的作用機轉資料，確認是否有任何與關節軟骨或發炎相關的生物活性
- 進行文獻與試驗檢索，確認是否存在直接針對骨關節炎的研究
- 若有前臨床訊號，再評估關節腔內給藥的可行性與局部安全性（含碘對比劑對軟骨的影響）

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Ultravist (iopromide) prescribing information, Bayer HealthCare Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=df917c3a-59a2-4ed1-8470-8a5394c73325) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

