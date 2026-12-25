---
layout: default
title: Desogestrel
parent: 僅模型預測 (L5)
nav_order: 83
evidence_level: L5
indication_count: 10
monitor_inn: "Desogestrel"
predicted_indications: ["amenorrhea (disease)", "blunt duct adenosis of breast", "apocrine adenosis of breast", "acne (disease)", "breast abscess", "fat necrosis of breast", "lactation disease", "breast adenosis", "primary ovarian failure", "symptomatic form of fragile X syndrome in female carrier"]
last_modified_at: 2026-11-20
description: "Desogestrel：預測新適應症為閉經 (Amenorrhea)（證據等級 L5）。原適應症：避孕"
---

# Desogestrel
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

## Desogestrel：從避孕到閉經
{: .text-alpha }

## 一句話總結

Desogestrel 是一種黃體素（progestin），原本用於避孕，目前在台灣皆以複方形式上市。
TxGNN 模型預測它可能對**閉經 (Amenorrhea)** 有效，
目前有 **1 個臨床試驗**和 **10 篇文獻**與此方向相關，但多為間接證據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 避孕（台灣目前無單方有效許可證，以複方許可證的核准適應症為準） |
| 預測新適應症 | 閉經 (Amenorrhea) |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 5 張／共 9 張） |
| 許可證數 | 9 張（有效單方 0／有效複方 5／已註銷 4） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Desogestrel 作用機轉（非官方翻譯）：「黃體素受體促效劑」。英文原文："Progesterone receptor agonist"（[ChEMBL CHEMBL1533 (desogestrel): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1533)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據已知資訊，Desogestrel 是活性代謝物 etonogestrel 的前驅藥，屬於黃體素類，常與乙炔雌二醇組成口服避孕複方，其避孕療效已被證實。

閉經（尤其是下視丘性或運動相關的低雌激素閉經）常伴隨骨密度流失。含黃體素的荷爾蒙療法可提供週期性的荷爾蒙補充，並可能有助保護骨密度，因此在機轉上有推論空間。不過這個連結是從藥物類別藥理推論而來，並非直接證據。

需要注意的是，現有資料中尚未看到以 Desogestrel 本身治療閉經的直接研究。相關文獻多半是避孕藥的一般性回顧，或將閉經視為黃體素單方避孕藥的出血型態之一（也就是副作用），而非治療目標。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00946192](https://clinicaltrials.gov/study/NCT00946192) | Phase 3 | 完成 | 121 | 探討年輕運動員停經的身體組成與荷爾蒙差異，並評估經皮或口服雌激素是否改善骨密度；未顯示 Desogestrel 為指定介入藥物，僅屬荷爾蒙療法的間接證據 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [11725730](https://pubmed.ncbi.nlm.nih.gov/11725730/) | 2001 | Cohort | J Reprod Med | 評估不同乙炔雌二醇劑量的口服避孕藥對下視丘性寡經／閉經年輕女性骨密度的影響 |
| [8218004](https://pubmed.ncbi.nlm.nih.gov/8218004/) | 1993 | Cohort | Br J Obstet Gynaecol | 比較含 150 μg Desogestrel 搭配 20 或 30 μg 乙炔雌二醇的兩種避孕藥之可靠性、週期控制與副作用 |
| [8447356](https://pubmed.ncbi.nlm.nih.gov/8447356/) | 1993 | Cohort | Am J Obstet Gynecol | Desogestrel／乙炔雌二醇複方耐受性良好，並具多項非避孕益處 |
| [3161265](https://pubmed.ncbi.nlm.nih.gov/3161265/) | 1985 | Cohort | Acta Obstet Gynecol Scand Suppl | 評估 Desogestrel 單用及合併乙炔雌二醇的雄性素活性 |
| [35261299](https://pubmed.ncbi.nlm.nih.gov/35261299/) | 2022 | Cohort | Gynecol Endocrinol | 比較 Drospirenone 單方避孕藥與 Desogestrel 0.075 mg 的出血型態；後者週期控制較差 |
| [8324604](https://pubmed.ncbi.nlm.nih.gov/8324604/) | 1993 | Review | Br Med Bull | 複方口服避孕藥的安全性、可接受性與有效使用 |
| [1436906](https://pubmed.ncbi.nlm.nih.gov/1436906/) | 1992 | Review | Obstet Gynecol Surv | 回顧 gestodene、norgestimate、desogestrel 三種新黃體素 |
| [2576257](https://pubmed.ncbi.nlm.nih.gov/2576257/) | 1989 | Review | Int J Fertil | 含 gestodene 的三相避孕藥臨床概述，以 Desogestrel 複方為對照之一 |
| [7838435](https://pubmed.ncbi.nlm.nih.gov/7838435/) | 1994 | Review | Nurse Pract | 複方口服避孕藥簡要回顧 |
| [1604074](https://pubmed.ncbi.nlm.nih.gov/1604074/) | 1992 | Review | Rev Med Liege | 荷爾蒙避孕概述 |

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Desogestrel 的不重複許可證共 **9 張**：有效單方 0 張、有效複方 5 張、已註銷 4 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（5 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛署藥製字第048386號 | "永信" 息妊佳錠 | 2% ETHINYL ESTRADIOL TRITURATION、DESOGESTREL | 錠劑 | 避妊。 |
| 衛署藥輸字第018424號 | 美適儂錠 | DESOGESTREL、ESTRADIOL ETHINYL (EQ TO ETHINYLOESTRADIOL)(EQ T… | 錠劑 | 避孕 |
| 衛部藥製字第058638號 | 蜜止妊錠 | DESOGESTREL、Ethinyl estradiol | 錠劑 | 避孕。 |
| 衛部藥輸字第027194號 | 美偌琳膜衣錠 | DESOGESTREL、ETHINYLESTRADIOL MICRONIZED | 膜衣錠 | 避孕。 |
| 衛部藥輸字第028613號 | 母扶樂膜衣錠 | ESTRADIOL ETHINYL (EQ TO ETHINYLOESTRADIOL)(EQ TO ETHINYLEST… | 膜衣錠 | 口服避孕劑。 |

<details><summary><strong>已註銷</strong>（4 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第012690號</td><td>母扶樂錠</td><td>DESOGESTREL、ESTRADIOL ETHINYL (EQ TO ETHINYLOESTRADIOL)(EQ T…</td><td>1987/10/19</td></tr><tr><td>衛署藥輸字第016025號</td><td>母扶樂錠</td><td>ESTRADIOL ETHINYL (EQ TO ETHINYLOESTRADIOL)(EQ TO ETHINYLEST…</td><td>2019/01/18</td></tr><tr><td>衛署藥輸字第025375號</td><td>可若絲膚錠</td><td>DESOGESTREL、DESOGESTREL、ESTRADIOL ETHINYL (EQ TO ETHINYLOEST…</td><td>2022/07/07</td></tr><tr><td>衛署藥輸字第025503號</td><td>愛逸定膜衣錠</td><td>DESOGESTREL、ESTRADIOL ETHINYL (EQ TO ETHINYLOESTRADIOL)(EQ T…</td><td>2026/10/02</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-desogestrel-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Desogestrel 的資料共有 9 張許可證，其中現行有效 5 張、已註銷 4 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 3 |
| 劑型 | 膜衣錠 | 2 |
| 許可證持有藥商 | 荷蘭商歐嘉隆有限公司台灣分公司 | 2 |
| 許可證持有藥商 | 永信藥品工業股份有限公司 | 1 |
| 許可證持有藥商 | 健喬信元醫藥生技股份有限公司 | 1 |
| 許可證持有藥商 | 培力藥品工業股份有限公司 | 1 |
| 單複方 | 複方 | 5 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 5 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-desogestrel-1 -->

## 安全性考量

- **禁忌症（知識圖譜推論，非仿單內容）**：知識圖譜中與本藥相關的禁忌疾病包括高血壓、癲癇、肝病、膽囊疾病、糖尿病、高三酸甘油脂血症、紅斑性狼瘡、氣喘、血栓性靜脈炎、乳癌及子宮肌瘤等；實際禁忌請以原廠仿單為準。
- **藥物交互作用**：共查得 43 筆，以下為資料中列出的中度交互作用，主要涉及降血糖藥物，可能影響血糖控制：
  - 胰島素類（insulin aspart、degludec、detemir、glulisine 等）
  - Metformin、Nateglinide、Rosiglitazone
  - GLP-1 類（Liraglutide、Lixisenatide、Albiglutide）
  - DPP-4 抑制劑（Alogliptin、Linagliptin）
  - SGLT2 抑制劑（Dapagliflozin、Ertugliflozin）
  - 其他：Aprepitant、Glycerol phenylbutyrate、Metreleptin

主要警語與仿單禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 閉經的預測分數很高，但現有證據都是間接的：唯一的臨床試驗並未指定 Desogestrel 為介入藥物，文獻也多為避孕藥的一般性回顧或觀察性研究，缺乏 Desogestrel 治療閉經的直接證據。
- 作用機轉資料缺漏，目前的機轉連結僅是依藥物類別推論。
- 在台灣，Desogestrel 目前皆以複方許可證上市，且閉經的病因多樣，需先釐清族群與用法。

**若要推進需要：**
- 補齊 Desogestrel 的作用機轉資料（MOA）
- 針對特定閉經類型（如下視丘性或運動相關閉經）設計或搜尋以 Desogestrel 為介入的對照研究，並評估骨密度等終點
- 確認黃體素單方與複方用於閉經的適用性，並釐清閉經作為單方避孕藥出血型態的區別
- 評估禁忌疾病與降血糖藥物交互作用等安全性風險，建立納入與排除條件
- 若有意探討其他預測適應症，痤瘡（acne）已有 Phase 4 試驗與多篇文獻，證據等級為 L2，可優先納入評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證表皆為複方，母扶樂錠已註銷 | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L3」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1533 (desogestrel): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1533) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 5 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

