---
layout: default
title: Carisoprodol
parent: 僅模型預測 (L5)
nav_order: 56
evidence_level: L5
indication_count: 1
monitor_inn: "Carisoprodol"
predicted_indications: ["insomnia (disease)"]
last_modified_at: 2026-11-20
description: "Carisoprodol：預測新適應症為失眠 (Insomnia)（證據等級 L5）。原適應症：焦慮緊張症、經常緊張、肌炎、椎間神經痛、坐骨神經痛、頸痛、風濕性關節炎、骨關節炎、肌肉僵硬、肌肉痛"
---

# Carisoprodol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Carisoprodol：從肌肉異常緊張到失眠
{: .text-alpha }

## 一句話總結

Carisoprodol（卡利索普若多）是一種中樞性骨骼肌鬆弛劑，原本用於肌肉緊張、痙攣及相關疼痛症狀。
TxGNN 模型預測它可能對**失眠 (Insomnia)** 有效，
但目前**沒有臨床試驗**，僅有 **1 篇間接相關文獻**（夜間腿抽筋的回顧），證據相當薄弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 焦慮緊張症、經常緊張、肌炎、椎間神經痛、坐骨神經痛、頸痛、風濕性關節炎、骨關節炎、肌肉僵硬、肌肉痛 |
| 預測新適應症 | 失眠 (Insomnia) |
| TxGNN 預測分數 | 0.9902 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 20 張／共 37 張） |
| 許可證數 | 37 張（有效單方 11／有效複方 9／已過期 1／已註銷 16） |
| 建議決策 | Hold |

<!-- review:begin carisoprodol-moa-2026-10-03 -->

## Carisoprodol 的作用機轉

<!-- moa-sourced: 2026-10-03 用戶拍板例外，只限附來源的作用機轉段 -->

以下只說明這個藥原本怎麼作用，每一點都摘自官方仿單的藥理段落並附連結；與本頁的老藥新用預測無關，也不構成用藥建議。

- 仿單寫明：carisoprodol 緩解急性肌肉骨骼疼痛的機轉**尚未明確**；動物試驗中，它造成的肌肉鬆弛與脊髓及腦部下行網狀結構的中間神經元活性改變有關。（[仿單](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=6297cf20-830a-11dc-94c8-0002a5d5c51b)）
- Carisoprodol 是中樞作用型骨骼肌鬆弛劑，不會直接讓骨骼肌放鬆。（[仿單](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=6297cf20-830a-11dc-94c8-0002a5d5c51b)）
- 它的代謝物 meprobamate 有抗焦慮與鎮靜作用，但這對療效與安全性的貢獻有多少，目前未知。（[仿單](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=6297cf20-830a-11dc-94c8-0002a5d5c51b)）

**來源**：[DailyMed：SOMA（carisoprodol）美國仿單（Viatris），§12.1、§12.2](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=6297cf20-830a-11dc-94c8-0002a5d5c51b)，版本日期 2025-08-29；查閱日期 2026-10-03。

---

<!-- review:end carisoprodol-moa-2026-10-03 -->

## 為什麼這個預測合理？

根據美國 FDA 核准的 Carisoprodol 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Carisoprodol 緩解急性疼痛性肌肉骨骼疾病相關不適的作用機轉尚未明確確立。在動物研究中，carisoprodol 誘發的肌肉鬆弛與脊髓及腦部下行網狀結構中的中間神經元活性改變有關。」英文原文："The mechanism of action of carisoprodol in relieving discomfort associated with acute painful musculoskeletal conditions has not been clearly identified. In animal studies, muscle relaxation induced by carisoprodol is associated with altered interneuronal activity in the spinal cord and in the descending reticular formation of the brain."（[DailyMed: Carisoprodol Tablets, Usp, 350 Mg (carisoprodol) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1f08f4af-37c2-49b5-a4e3-284414f866fa)，版本日期 2026-11-03；查閱日期 2026-11-19）。根據已知資訊，Carisoprodol 是中樞性肌肉鬆弛劑，其活性代謝物 meprobamate 具有 GABA-A 調節作用與類巴比妥的鎮靜效果。

原適應症多為肌肉緊張與疼痛，台灣部分許可證也列有「焦慮緊張症」，並有一張許可證註明「骨骼肌鬆弛、鎮靜」。鎮靜作用在機轉上可能有助於入睡，這是預測合理的主要依據。

不過，這個推論目前仍屬假設。已取得的唯一文獻談的是夜間腿抽筋可能造成嚴重失眠，屬於間接證據，並未直接評估 Carisoprodol 對失眠的療效。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [22963024](https://pubmed.ncbi.nlm.nih.gov/22963024/) | 2012 | Review | American Family Physician | 成人夜間腿抽筋很常見，可造成嚴重失眠，機轉不明，可能與肌肉疲勞和神經功能異常有關。此文並未直接評估 Carisoprodol 治療失眠 |

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Carisoprodol 的不重複許可證共 **37 張**：有效單方 11 張、有效複方 9 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 16 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（11 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第006638號 | 筋健錠 | 錠劑 | 太田藥品股份有限公司 | 2027/06/10 | 焦慮緊張症、經常緊張、肌炎、椎間神經痛、坐骨神經痛、頸痛、風濕性關節炎、骨關節炎、肌肉僵硬、肌肉痛 |
| 衛署藥製字第029866號 | 比拉寧膠囊３５０公絲（卡利索普杜） | 膠囊劑 | 黃氏製藥股份有限公司 | 2028/05/25 | 腰背痛、四肢痛、筋硬痛、運動後肌肉痛、五十肩、腳跟痛或筋痙攣、筋硬後帶來之異常緊張之疾患 |
| 衛署藥製字第050152號 | 健佳力錠 350 毫克 | 錠劑 | 健亞生物科技股份有限公司 | 2029/05/26 | 焦慮緊張症、經常緊張、肌炎、椎間神經痛、坐骨神經痛、頸痛、風濕性關節炎、骨關節炎、肌肉僵硬、肌肉痛。 |
| 衛署藥製字第055961號 | 卡力舒錠250毫克 | 錠劑 | 健亞生物科技股份有限公司 | 2031/03/14 | 焦慮緊張症, 經常緊張, 肌炎, 椎間神經痛, 坐骨神經痛, 頸痛, 風濕性關節炎, 骨關節炎, 肌肉僵硬, 肌肉痛. |
| 衛署藥輸字第025461號 | 卡利索普若多 | （粉） | 新雙隆生技股份有限公司 | 2031/07/18 | 骨骼肌弛緩劑。 |
| 衛署藥輸字第025611號 | 卡利索普若多 | （粉） | 新雙隆生技股份有限公司 | 2027/01/17 | 骨骼肌弛緩劑 |
| 衛部藥製字第058030號 | "元宙"肌舒達錠 | 錠劑 | 元宙化學製藥股份有限公司 | 2028/07/31 | 焦慮緊張症、經常緊張、肌炎、椎間神經痛、坐骨神經痛、頸痛、風濕性關節炎、骨關節炎、肌肉僵硬、肌肉痛。 |
| 衛部藥製字第058244號 | "元宙"緩僵痛錠 | 錠劑 | 元宙化學製藥股份有限公司 | 2029/04/02 | 焦慮緊張症、經常緊張、肌炎、椎間神經痛、坐骨神經痛、頸痛、風濕性關節炎、骨關節炎、肌肉僵硬、肌肉痛。 |
| 衛部藥製字第058303號 | 卡鬆錠250毫克 | 錠劑 | 五洲製藥股份有限公司 | 2029/06/18 | 焦慮緊張症，經常緊張，肌炎，椎間神經痛，坐骨神經痛，頸痛，風濕性關節炎，骨關節炎，肌肉僵硬，肌肉痛。 |
| 衛部藥製字第058551號 | 可舒利筋錠350毫克 | 錠劑 | 滎洋醫藥股份有限公司 | 2029/12/08 | 焦慮緊張症、經常緊張、肌炎、椎間神經痛、坐骨神經痛、頸痛、風濕性關節炎、骨關節炎、肌肉僵硬、肌肉痛。 |
| 衛部藥輸字第028545號 | 卡利索普若多 | （粉） | 新雙隆生技股份有限公司 | 2028/08/14 | 骨骼肌弛緩劑 |

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（9 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛署藥製字第029037號 | 如來舒膠囊 | ACETAMINOPHEN (EQ TO PARACETAMOL)、CARISOPRODOL | 膠囊劑 | 骨骼肌肉之異常緊張（包括外傷、扭傷、骨折、脫臼、肌炎、風溼性）所引起之各種症狀、如酸痛、痙攣、強直、僵硬 |
| 衛署藥製字第029090號 | 痛福錠 | CARISOPRODOL、ACETAMINOPHEN (EQ TO PARACETAMOL) | 錠劑 | 神經痛、關節痛、腰痛、背痛、扭傷、肌肉痛、脊椎炎、肌肉痙攣、關節周圍炎、斜頸 |
| 衛署藥製字第046682號 | "強生"肌舒錠 | CARISOPRODOL、ACETAMINOPHEN (EQ TO PARACETAMOL) | 錠劑 | 骨骼肌肉之異常緊張(包括外傷、扭傷、骨折、脫臼、肌炎、風濕性)所引起之各種症狀，如痠痛、痙攣、強直、僵硬。 |
| 衛署藥製字第047877號 | 萊世膠囊 | ACETAMINOPHEN (EQ TO PARACETAMOL)、CARISOPRODOL | 膠囊劑 | 骨骼肌肉之異常緊張(包括外傷、扭傷、骨折、脫臼、肌炎、風濕性)所引起之各種症狀，如酸痛、痙攣、強直、僵硬等。 |
| 衛署藥製字第047884號 | 妥痛膠囊 | GELATIN、CARISOPRODOL、GELATIN、ACETAMINOPHEN (EQ TO PARACETAMO… | 膠囊劑 | 骨骼肌肉異常緊張包括外傷、扭傷、骨折、脫臼、肌炎、風濕性所引起之各種症狀，如酸痛、痙攣、強直、僵硬等。 |
| 衛署藥製字第048320號 | "元宙" 肌力康錠 | ACETAMINOPHEN (EQ TO PARACETAMOL)、CARISOPRODOL | 錠劑 | 骨骼肌肉之異常緊張(包括外傷、扭傷、骨折、脫臼、肌炎、風濕性)所引起之各種症狀，如酸痛、痙攣、強直、僵硬。 |
| 衛署藥製字第057404號 | "杏輝"弛筋定錠 | ACETAMINOPHEN (EQ TO PARACETAMOL)、CARISOPRODOL | 錠劑 | 骨骼肌肉之異常緊張(包括外傷、扭傷、骨折、脫臼、肌炎、風濕性)所引起之各種症狀，如酸痛、痙攣、強直、僵硬。 |
| 衛部藥製字第058048號 | 肌倍康錠 | ACETAMINOPHEN (EQ TO PARACETAMOL)、CARISOPRODOL | 錠劑 | 骨骼肌肉之異常緊張(包括外傷、扭傷、骨折、脫臼、肌炎、風濕性)所引起之各種症狀，如酸痛、痙攣、強直、僵硬。 |
| 衛部藥製字第060185號 | "應元"舒穩錠 | CARISOPRODOL、ACETAMINOPHEN (EQ TO PARACETAMOL)、CAFFEINE | 錠劑 | 頸肩腕症候群、肩關節周圍炎、變形性脊椎症之肌肉鬆弛劑。 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛署藥輸字第024478號</td><td>卡利索普若多"佛萊明"</td><td>CARISOPRODOL USP</td><td>2026/07/06</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（16 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥製字第000097號</td><td>司吾朗錠</td><td>PHENACETIN (ACETOPHENETIDIN)、CAFFEINE ANHYDROUS、CARISOPRODOL</td><td>1988/07/19</td></tr><tr><td>衛署藥製字第012220號</td><td>"三東"福濕膠囊</td><td>CARISOPRODOL、PHENYLBUTAZONE (DI-PHENYLBUTAZONE)</td><td>2018/10/17</td></tr><tr><td>衛署藥製字第018330號</td><td>炎制錠</td><td>PHENYLBUTAZONE (DI-PHENYLBUTAZONE)、CARISOPRODOL</td><td>1989/12/31</td></tr><tr><td>衛署藥製字第047963號</td><td>"中化合成生技" 卡利索普若多</td><td>CARISOPRODOL</td><td>2015/10/27</td></tr><tr><td>衛署藥製字第057250號</td><td>克力舒錠350毫克</td><td>CARISOPRODOL</td><td>2023/08/08</td></tr><tr><td>衛署藥輸字第000450號</td><td>卡利索普若多</td><td>CARISOPRODOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第005066號</td><td>丙基氨基甲酸鹽</td><td>CARISOPRODOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第006031號</td><td>Ｎ－異丙基－２－甲基－２－丙基－１，３－丙二醇二氨基甲酸酯</td><td>CARISOPRODOL</td><td>1999/12/02</td></tr><tr><td>衛署藥輸字第006827號</td><td>卡利異普魯杜</td><td>CARISOPRODOL</td><td>2000/10/18</td></tr><tr><td>衛署藥輸字第008440號</td><td>卡利索普魯道</td><td>CARISOPRODOL</td><td>1999/10/25</td></tr><tr><td>衛署藥輸字第011016號</td><td>科發克痛錠</td><td>CHLORTHENOXAZIN、PHENYLBUTAZONE (DI-PHENYLBUTAZONE)、CARISOPRO…</td><td>1987/08/20</td></tr><tr><td>衛署藥輸字第011891號</td><td>可立舒錠３５０公絲</td><td>CARISOPRODOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第011927號</td><td>卡利異普魯杜粉劑</td><td>CARISOPRODOL</td><td>2022/06/21</td></tr><tr><td>衛署藥輸字第012106號</td><td>佳立舒錠</td><td>CAFFEINE、ACETAMINOPHEN (EQ TO PARACETAMOL)、CARISOPRODOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第012447號</td><td>卡利索普洛杜</td><td>CARISOPRODOL</td><td>2000/10/18</td></tr><tr><td>衛署藥輸字第013763號</td><td>卡力蘇波粉劑</td><td>CARISOPRODOL</td><td>1999/10/25</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-carisoprodol-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Carisoprodol 的資料共有 37 張許可證，其中現行有效 20 張、已註銷 16 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 13 |
| 劑型 | 膠囊劑 | 4 |
| 劑型 | （粉） | 3 |
| 許可證持有藥商 | 新雙隆生技股份有限公司 | 3 |
| 許可證持有藥商 | 元宙化學製藥股份有限公司 | 3 |
| 許可證持有藥商 | 健亞生物科技股份有限公司 | 2 |
| 許可證持有藥商 | 太田藥品股份有限公司 | 1 |
| 許可證持有藥商 | 黃氏製藥股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 10 種 | 10 |
| 單複方 | 單方 | 11 |
| 單複方 | 複方 | 9 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 20 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-carisoprodol-1 -->

## 安全性考量

- **藥物交互作用**：共有 158 筆已知交互作用。主要包括：
  - 重大（Major）：Morphine、Morphine (liposomal)，與其他中樞抑制劑併用須特別留意
  - 中度（Moderate）：Dronabinol、Metoclopramide、Nabilone、Opium、Sibutramine、Difenoxin、Diphenoxylate
- **知識圖譜標示的潛在禁忌疾病**（來自知識圖譜的藥物與疾病關聯，非仿單內容）：癲癇、腎臟疾病、肝臟疾病、膽囊疾病、血小板低下、甲狀腺功能低下、消化性潰瘍、發炎性腸道疾病、良性攝護腺肥大、低血壓、痛風、物質濫用/依賴、血友病、貧血、呼吸衰竭、心臟傳導疾病、腎上腺功能不全等。實際禁忌請以原廠仿單為準。
- **其他考量**：此藥有濫用與依賴的潛在風險，用於需長期或睡前使用的失眠情境時須特別審慎。

詳細警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- TxGNN 分數雖高，但沒有任何臨床試驗，唯一文獻也只是間接證據，缺乏作用機轉資料。
- 藥物有濫用、依賴風險，且有多項重大交互作用，用於失眠的風險效益尚不明確。

**若要推進需要：**
- 補齊 Carisoprodol 與 meprobamate 的作用機轉資料
- 搜尋並評估直接探討其助眠效果的臨床研究
- 與現有失眠治療比較依賴性、鎮靜過度與交互作用風險
- 如有必要，設計小規模探索性試驗，並建立濫用與依賴的監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 新增「作用機轉」段（每點附仿單來源） | 新增附來源段落 | [DailyMed：SOMA 美國仿單 §12.1](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=6297cf20-830a-11dc-94c8-0002a5d5c51b) |
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L4」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Carisoprodol Tablets, Usp, 350 Mg (carisoprodol) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1f08f4af-37c2-49b5-a4e3-284414f866fa) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 20 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

