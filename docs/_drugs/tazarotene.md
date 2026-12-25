---
layout: default
title: Tazarotene
parent: 僅模型預測 (L5)
nav_order: 266
evidence_level: L5
indication_count: 3
monitor_inn: "Tazarotene"
predicted_indications: ["seborrheic dermatitis", "seborrheic keratosis", "vulvar inverted follicular keratosis"]
last_modified_at: 2026-11-20
description: "Tazarotene：預測新適應症為脂漏性皮膚炎 (Seborrheic Dermatitis)（證據等級 L5）。原適應症：乾癬及尋常性痤瘡"
---

# Tazarotene
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Tazarotene：從乾癬到脂漏性皮膚炎
{: .text-alpha }

## 一句話總結

Tazarotene（他扎羅汀）是外用類視黃醇（retinoid），原本用於乾癬及尋常性痤瘡。
TxGNN 模型預測它可能對**脂漏性皮膚炎 (Seborrheic Dermatitis)** 有效，
但目前**沒有臨床試驗和文獻**直接支持，證據僅來自模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 乾癬及尋常性痤瘡 |
| 預測新適應症 | 脂漏性皮膚炎 (Seborrheic Dermatitis) |
| TxGNN 預測分數 | 0.9979 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 10 張／共 18 張） |
| 許可證數 | 18 張（有效單方 10／有效複方 0／已註銷 8） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Tazarotene 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Tazarotene 是一種類視色素前驅藥，經去酯化作用轉化為其活性形式，即 tazarotene 的羧酸。Tazarotenic acid 可與視黃酸受體（RAR）家族的全部三個成員結合：RARα、RARβ 及 RARγ，但對 RARβ 及 RARγ 顯示相對選擇性，並可能調節基因表現。」英文原文："Tazarotene is a retinoid prodrug which is converted to its active form, the carboxylic acid of tazarotene, by deesterification. Tazarotenic acid binds to all three members of the retinoic acid receptor (RAR) family: RARα, RARβ, and RARγ, but shows relative selectivity for RARβ, and RARγ and may modify gene expression."（[DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e4e4b81-420e-4492-8a74-80b692a80057)，版本日期 2026-11-04；查閱日期 2026-11-19）。根據已知資訊，Tazarotene 是外用類視黃醇前驅藥，在體內轉換為活性形式 tazarotenic acid，可選擇性結合 RAR-beta/gamma 受體，調節角質細胞分化並減少過度增生與發炎。

乾癬與脂漏性皮膚炎都是以皮膚發炎、角質細胞異常增生與脫屑為特徵的慢性皮膚病。Tazarotene 在乾癬中的作用（使角質細胞分化正常化、減少過度增生）在機轉上可能也與脂漏性皮膚炎的脫屑和發炎相關。

不過，這個關聯目前僅建立在 TxGNN 預測與機轉推論上，並無臨床試驗或文獻驗證。

**其他預測適應症（供參考）：**
- **脂溢性角化症 (Seborrheic Keratosis)**，預測分數 0.9951：有 2 篇相關文獻（1 篇 2023 年外用治療系統性回顧、1 篇 2004 年比較冷凍治療與外用 calcipotriene、tazarotene、imiquimod 的研究），證據等級 L3。但僅憑現有摘要，無法確認其對 tazarotene 療效的具體結論。
- **外陰倒置性毛囊角化症 (Vulvar Inverted Follicular Keratosis)**，預測分數 0.9938：無任何臨床或文獻證據（L5），且外陰部位對類視黃醇的刺激耐受性較差。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

針對首位預測適應症（脂漏性皮膚炎），目前無相關文獻。

作為參考，第二位預測適應症（脂溢性角化症）有以下文獻：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36215682](https://pubmed.ncbi.nlm.nih.gov/36215682/) | 2023 | 系統性回顧 / Meta-analysis | J Dermatolog Treat | 評估外用藥物治療脂溢性角化症的療效與安全性，納入 26 篇報告；摘要未提供 tazarotene 的具體結論 |
| [15090020](https://pubmed.ncbi.nlm.nih.gov/15090020/) | 2004 | 世代研究 | Int J Dermatol | 比較標準冷凍治療與外用 calcipotriene、tazarotene、imiquimod 治療脂溢性角化症；摘要未提供具體結果 |

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Tazarotene 的不重複許可證共 **18 張**：有效單方 10 張、有效複方 0 張、已註銷 8 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（10 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第047954號 | 療膚原外用凝膠 0.1% | 外用凝膠劑 | 瑩碩生技醫藥股份有限公司 | 2031/04/25 | 乾癬及尋常性痤瘡。 |
| 衛署藥製字第048066號 | 剋安外用乳膏劑 0.1% | 乳膏劑 | 瑩碩生技醫藥股份有限公司 | 2031/06/29 | 乾癬及尋常性痤瘡。 |
| 衛署藥製字第048511號 | 美妍凝膠0.1% | 外用凝膠劑 | 華盛頓製藥廠股份有限公司 | 2027/01/12 | 乾癬及尋常性痤瘡。 |
| 衛署藥製字第049239號 | "黃氏"施膚雅乳膏 | 乳膏劑 | 黃氏製藥股份有限公司 | 2028/01/11 | 乾癬及尋常性痤瘡。 |
| 衛署藥製字第049357號 | ”井田”膚可麗乳膏 0.1%(w/w) | 乳膏劑 | 井田國際醫藥廠股份有限公司 | 2028/04/01 | 乾癬及尋常性痤瘡。 |
| 衛署藥製字第049670號 | 癬痘克乳膏 | 乳膏劑 | 中生生技製藥股份有限公司淡水廠 | 2028/09/18 | 乾癬及尋常性痤瘡。 |
| 衛署藥製字第049709號 | “瑞安”特膚格外用乳膏 0.05% | 乳膏劑 | 瑞安大藥廠股份有限公司 | 2028/10/08 | 乾癬。 |
| 衛署藥製字第049786號 | “派頓”托樂蒂乳膏 1 毫克/公克 | 乳膏劑 | 臺灣派頓化學製藥股份有限公司 | 2028/11/10 | 乾癬及尋常性痤瘡。 |
| 衛署藥製字第049903號 | “瑞安”特膚格外用乳膏 0.1% | 乳膏劑 | 瑞安大藥廠股份有限公司 | 2029/01/12 | 乾癬及尋常性痤瘡。 |
| 衛部藥輸字第027834號 | 他扎羅汀 | （粉） | 新雙隆生技股份有限公司 | 2030/03/10 | 乾癬及尋常性痤瘡。 |

<details><summary><strong>已註銷</strong>（8 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第046149號</td><td>汰癬痘凝膠 0.1%</td><td>TAZAROTENE</td><td>2015/10/15</td></tr><tr><td>衛署藥製字第046171號</td><td>汰癬痘凝膠 0.05%</td><td>TAZAROTENE</td><td>2015/10/15</td></tr><tr><td>衛署藥製字第048638號</td><td>舒美婷外用凝膠0.05%</td><td>TAZAROTENE</td><td>2013/02/23</td></tr><tr><td>衛署藥製字第049210號</td><td>"十全" 達膚美凝膠 0.1%</td><td>TAZAROTENE</td><td>2024/04/29</td></tr><tr><td>衛署藥輸字第023192號</td><td>羅膚格外用凝膠０．０５％</td><td>TAZAROTENE</td><td>2010/08/24</td></tr><tr><td>衛署藥輸字第023194號</td><td>羅膚格外用凝膠　０．１％</td><td>TAZAROTENE</td><td>2010/08/24</td></tr><tr><td>衛署藥輸字第023854號</td><td>羅膚格外用乳膏劑 0.1%</td><td>TAZAROTENE</td><td>2020/04/16</td></tr><tr><td>衛署藥輸字第023855號</td><td>羅膚格外用乳膏劑 0.05%</td><td>TAZAROTENE</td><td>2020/04/16</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-tazarotene-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Tazarotene 的資料共有 18 張許可證，其中現行有效 10 張、已註銷 8 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 乳膏劑 | 7 |
| 劑型 | 外用凝膠劑 | 2 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 瑩碩生技醫藥股份有限公司 | 2 |
| 許可證持有藥商 | 瑞安大藥廠股份有限公司 | 2 |
| 許可證持有藥商 | 華盛頓製藥廠股份有限公司 | 1 |
| 許可證持有藥商 | 黃氏製藥股份有限公司 | 1 |
| 許可證持有藥商 | 井田國際醫藥廠股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 3 種 | 3 |
| 單複方 | 單方 | 10 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 10 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-tazarotene-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜關聯，非仿單內容）：光反應性癲癇反應 (photoparoxysmal response)、光敏感性疾病 (photosensitivity disease)、曬傷 (sunburn)。
- **藥物交互作用**：資料庫共查得 25 筆，列出的項目包括 Doxycycline、Minocycline、Adapalene、Tretinoin、Clobetasol、Tacrolimus、Omeprazole、Diclofenac 等，但嚴重程度分級均為未知。其中同為類視黃醇的 Adapalene、Tretinoin，以及四環素類（Doxycycline、Minocycline），在臨床上合併使用時應特別留意。
- 此外，預測部位若為外陰，需考量類視黃醇的刺激性，且懷孕期間應避免使用。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
脂漏性皮膚炎的預測僅有 TxGNN 模型分數（0.9979）與機轉推論支持，沒有任何臨床試驗或文獻，證據等級為 L5。Tazarotene 已在台灣廣泛上市，但現有核准適應症為乾癬及尋常性痤瘡，尚無依據推進新適應症。

**若要推進需要：**
- 取得詳細的作用機轉資料（MOA），釐清 RAR-beta/gamma 路徑與脂漏性皮膚炎病理的關聯
- 系統性檢索脂漏性皮膚炎相關的臨床前與臨床研究，確認是否有任何初步證據
- 若要考慮脂溢性角化症，需詳讀上述兩篇文獻全文，確認 tazarotene 的實際療效與與其他外用藥物（如冷凍治療）的比較結果
- 設計小規模探索性試驗，並評估局部刺激性與光敏感相關風險
- 補充原廠仿單的警語與禁忌症資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 「對 RARB 具有最高親和力」 | 報告重生後已無此錯誤（2026-10-15：新報告寫 tazarotenic acid 選擇性結合 RAR-beta/gamma，未再寫對 RARβ 親和力最高；原為加註） | [DailyMed：TAZORAC (tazarotene) Cream 仿單 §12.1（Almirall）](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=021744d1-a6d7-4ad6-99c2-7187c24e64c6) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Tazorac (tazarotene) prescribing information, Almirall, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4e4e4b81-420e-4492-8a74-80b692a80057) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 10 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

