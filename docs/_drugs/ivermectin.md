---
layout: default
title: Ivermectin
parent: 僅模型預測 (L5)
nav_order: 159
evidence_level: L5
indication_count: 9
monitor_inn: "Ivermectin"
predicted_indications: ["vulvovaginal candidiasis", "esophageal candidiasis", "anogenital human papillomavirus infection", "vulvovaginitis", "congenital candidiasis", "neonatal candidiasis", "candida glabrata", "postmenopausal atrophic vaginitis", "candidiasis, invasive"]
last_modified_at: 2026-11-20
description: "Ivermectin：預測新適應症為外陰陰道念珠菌病 (Vulvovaginal Candidiasis)（證據等級 L5）。原適應症：驅蟲劑"
---

# Ivermectin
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

## Ivermectin：從疥瘡與寄生蟲感染到外陰陰道念珠菌病
{: .text-alpha }

## 一句話總結

Ivermectin（伊維菌素）是廣泛使用的抗寄生蟲藥，原本用於疥瘡、腸道糞小桿線蟲感染、蟠尾絲蟲感染，另有外用劑型治療酒糟（丘疹膿皰型）。
TxGNN 模型預測它可能對**外陰陰道念珠菌病 (Vulvovaginal Candidiasis)** 有效，但目前**沒有任何臨床試驗與相關文獻**支持，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 驅蟲劑 |
| 預測新適應症 | 外陰陰道念珠菌病 (Vulvovaginal Candidiasis) |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 4 張／共 4 張） |
| 許可證數 | 4 張（有效單方 4／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ivermectin 仿單（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「使用人類肝臟微粒體及重組CYP450酶進行的體外研究顯示，ivermectin主要經CYP3A4代謝。」英文原文："In vitro studies using human liver microsomes and recombinant CYP450 enzymes have shown that ivermectin is primarily metabolized by CYP3A4."（[DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd)，版本日期 2024-09-20；查閱日期 2026-11-19）。就已知的藥理而言，ivermectin 作用於無脊椎動物的麩胺酸門控氯離子通道，使寄生蟲麻痺死亡，這也是它在疥瘡與線蟲感染中療效的基礎。

念珠菌屬於真菌，細胞上並不具備這類通道，因此從機轉上看，**這項預測並不合理**。TxGNN 分數雖高（0.9995），但沒有任何臨床或前臨床資料佐證。原適應症（寄生蟲感染、酒糟）與外陰陰道念珠菌病之間，也沒有明確的病理或藥理關聯。

本次預測清單的前 10 名（多為念珠菌感染、外陰陰道炎、肛門生殖器 HPV 感染等）同樣缺乏機轉支持。較值得一提的只有外用劑型在酒糟中的抗發炎與抗蠕形蟎作用，但那僅是對外陰炎類疾病的遠距類比，並非證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

（備註：預測清單中其他念珠菌相關項目雖檢索到個別文獻，內容皆為疥瘡或糞小桿線蟲感染的核准用途，與念珠菌病的療效無關，故不納入。）

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Ivermectin 的不重複許可證共 **4 張**：有效單方 4 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（4 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥輸字第027060號 | 舒利達乳膏 | 乳膏劑 | 香港商高德美有限公司台灣分公司 | 2027/06/07 | Soolantra適用於成人酒槽(丘疹膿皰皮疹)發炎病灶的局部治療。 |
| 衛部藥輸字第027134號 | 絲每妥錠3毫克 | 錠劑 | 美商默沙東藥廠股份有限公司台灣分公司 | 2027/10/17 | 疥瘡。 適用於治療已在臨床上及╱或寄生蟲檢查中確立診斷的疥瘡。 未經確診時，不應給予搔癢個案治療。 腸道糞小桿線蟲感染。 蟠尾絲蟲感染。 |
| 衛部藥陸輸字第001017號 | 二氫阿維菌素 | （粉） | 宇直泰貿易股份有限公司 | 2031/09/23 | 驅蟲劑 |
| 衛部藥陸輸字第001053號 | 伊維菌素 | （粉） | 誠品貿易股份有限公司 | 2027/05/04 | 寄生蟲感染用藥 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-ivermectin-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Ivermectin 的資料共有 4 張許可證，其中現行有效 4 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | （粉） | 2 |
| 劑型 | 乳膏劑 | 1 |
| 劑型 | 錠劑 | 1 |
| 許可證持有藥商 | 香港商高德美有限公司台灣分公司 | 1 |
| 許可證持有藥商 | 美商默沙東藥廠股份有限公司台灣分公司 | 1 |
| 許可證持有藥商 | 宇直泰貿易股份有限公司 | 1 |
| 許可證持有藥商 | 誠品貿易股份有限公司 | 1 |
| 單複方 | 單方 | 4 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 4 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-ivermectin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**：絲蟲病 (filariasis)、羅阿絲蟲病 (loiasis)。此資料來自知識圖譜的藥物－疾病禁忌關聯，並非仿單文字，需對照原廠仿單確認。
- **藥物交互作用**：共查得 101 筆。中度交互作用包括：aprepitant、clarithromycin、ethanol、cobicistat、deferasirox、warfarin、dicoumarol、fostamatinib、放射性碘（I-123、I-131）、abametapir（外用）。合併使用上述藥物時應留意。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型分數，沒有臨床試驗、文獻或合理的作用機轉支持；念珠菌為真菌，不具 ivermectin 的作用標的。
- 證據等級為 L5，目前不具備推進條件。

**若要推進需要：**
- 補齊作用機轉資料，並以體外試驗驗證 ivermectin 對 Candida 屬（含 C. albicans、C. glabrata）的抗真菌活性。
- 若體外結果呈陽性，再評估給藥途徑（外用或陰道劑型）與劑量，目前台灣僅有口服錠劑、外用乳膏與粉劑許可。
- 與現有標準抗黴菌藥（azole 類等）比較，說明其必要性。
- 在上述前置資料出現之前，不建議投入臨床開發資源。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Stromectol (ivermectin) prescribing information, Merck Sharp & Dohme LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=681888c9-af79-4b7d-ae80-c3f4f6f1effd) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 4 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

