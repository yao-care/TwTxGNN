---
layout: default
title: Oxybutynin
parent: 僅模型預測 (L5)
nav_order: 202
evidence_level: L5
indication_count: 3
monitor_inn: "Oxybutynin"
predicted_indications: ["restless legs syndrome", "gastroduodenitis", "peptic ulcer disease"]
last_modified_at: 2026-11-20
description: "Oxybutynin：預測新適應症為不寧腿症候群 (Restless Legs Syndrome)（證據等級 L5）。原適應症：適用於12歲以上之原發性手掌多汗症病人（擦劑）"
---

# Oxybutynin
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

## Oxybutynin：從膀胱過動症到不寧腿症候群
{: .text-alpha }

## 一句話總結

Oxybutynin 是一種抗膽鹼（抗毒蕈鹼）藥物，原本用於緩解膀胱神經控制不佳所造成的排尿症狀（膀胱過動症），外用劑型也用於原發性手掌多汗症。
TxGNN 模型預測它可能對**不寧腿症候群 (Restless Legs Syndrome)** 有效，但目前**沒有任何臨床試驗或文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 適用於12歲以上之原發性手掌多汗症病人（擦劑）；錠劑、貼片則用於膀胱過動症及排尿症狀緩解 |
| 預測新適應症 | 不寧腿症候群 (Restless Legs Syndrome) |
| TxGNN 預測分數 | 0.9974 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 23 張／共 36 張） |
| 許可證數 | 36 張（有效單方 23／有效複方 0／已過期 1／已註銷 12） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Oxybutynin 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Oxybutynin 可使膀胱平滑肌鬆弛。Oxybutynin chloride 對平滑肌具有直接的解痙作用，並可抑制乙醯膽鹼對平滑肌的蕈毒鹼作用。在骨骼肌神經肌肉接合處或自主神經節不會產生阻斷作用（抗菸鹼作用）。」英文原文："Oxybutynin relaxes bladder smooth muscle. Oxybutynin chloride exerts a direct antispasmodic effect on smooth muscle and inhibits the muscarinic action of acetylcholine on smooth muscle. No blocking effects occur at skeletal neuromuscular junctions or autonomic ganglia (antinicotinic effects)."（[DailyMed: Oxybutynin Chloride Extended Release (oxybutynin chloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5653b7e-1e3b-4da3-b3a2-33318f448c67)，版本日期 2026-11-11；查閱日期 2026-11-19）。根據已知資訊，Oxybutynin 是一種具有抗痙攣作用的毒蕈鹼受體拮抗劑，透過阻斷膽鹼作用來放鬆膀胱平滑肌、減少不自主收縮。

不寧腿症候群的病理主要與多巴胺系統及鐵代謝異常有關，目前沒有已知的路徑將抗毒蕈鹼作用與此疾病連結。這個預測分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病之間的相似性，並非生物學證據。

更需要注意的是，抗膽鹼作用反而可能使不寧腿症狀惡化，因此此預測的合理性有限，需謹慎看待。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

針對預測的新適應症（不寧腿症候群），目前無相關文獻。

<!-- review:begin tw-lt-20261225-oxybutynin-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Oxybutynin 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01824420](https://clinicaltrials.gov/study/NCT01824420) | Flexibly adding-on Second Antimuscarinic Agent to the First Antimuscarinics for Refractory Overactive Bladder Syndrome | Phase 4 | Completed | 129 | Buddhist Tzu Chi General Hospital | 2013-03 – 2017-02 |
| [NCT04909255](https://clinicaltrials.gov/study/NCT04909255) | Beta-3 Agonist and Anti-muscarinic Agent for Sjogren's Syndrome With Overactive Bladder | Phase 4 | Unknown | 50 | China Medical University Hospital | 2021-03-23 – 2022-08-15 |
| [NCT06295562](https://clinicaltrials.gov/study/NCT06295562) | Pharmacological Treatment Targeting Endotypic Traits of Obstructive Sleep Apnea | Phase 4 | Completed | 45 | China Medical University Hospital | 2024-11-05 – 2025-10-22 |
| [NCT07114640](https://clinicaltrials.gov/study/NCT07114640) | The Effect of Nighttime Mirabegron, Solifenacin, Tolterodine, or Oxybutynin on Nocturia, Sexual Function, Autonomic Function, and Lower Urinary Tract… | Phase 3 | Not Yet Recruiting | 220 | Department of Obstetrics and Gynecology, Far Eastern Memorial Hospital, | 2025-08-07 – 2028-12-31 |
| [NCT01557244](https://clinicaltrials.gov/study/NCT01557244) | A Study To Find Out How Fesoterodine Works In Children Aged 6 To 17 Years With Bladder Overactivity Caused By A Neurological Condition | Phase 3 | Completed | 181 | National Cheng Kung University Hospital | 2012-07-02 – 2020-02-13 |
| [NCT06966778](https://clinicaltrials.gov/study/NCT06966778) | Oxybutynin ER to Promote Early Continence Recovery After Robotic Prostatectomy: A Randomized Controlled Trial | N/A | Recruiting | 135 | National Taiwan University Hospital | 2025-09-15 – 2028-12-31 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 6 筆，表上列出 6 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-oxybutynin-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Oxybutynin 的不重複許可證共 **36 張**：有效單方 23 張、有效複方 0 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 12 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（23 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第027361號 | 達多幫錠５公絲（奧斯必得寧） | 錠劑 | 寶齡富錦生技股份有限公司 | 2031/08/26 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解 |
| 衛署藥製字第030803號 | "寶齡"達多幫錠２．５毫克（奧斯必得寧） | 錠劑 | 寶齡富錦生技股份有限公司 | 2028/04/05 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解 |
| 衛署藥製字第034366號 | "衛達"我喜滿錠５公絲（奧斯必得寧） | 錠劑 | 衛達化學製藥股份有限公司 | 2031/09/24 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥製字第035009號 | "井田" 尿疾安錠５公絲（奧斯必得寧） | 錠劑 | 井田國際醫藥廠股份有限公司 | 2027/03/09 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥製字第035069號 | "瑪科隆" 膀泄克錠５毫克（奧斯必得寧） | 錠劑 | 盛雲藥品股份有限公司 | 2027/03/31 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥製字第035082號 | "約克"抑膀錠５毫克 | 錠劑 | 約克製藥股份有限公司 | 2032/04/02 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥製字第035278號 | "生達" 優樂控錠５公絲（奧斯必得寧） | 錠劑 | 生達化學製藥股份有限公司 | 2032/05/23 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥製字第035467號 | "羅得" 尿安錠５公絲（奧斯必得寧） | 錠劑 | 羅得化學製藥股份有限公司 | 2027/07/15 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥製字第036280號 | 理頻寧錠５毫克（奧斯必得寧） | 錠劑 | 衛肯生技製藥股份有限公司 | 2028/04/13 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥製字第036370號 | "大豐" 制尿舒錠５公絲（奧斯必得寧） | 錠劑 | 大豐製藥股份有限公司 | 2028/05/12 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥製字第038056號 | "瑪科隆" 膀泄克錠２.５毫克（奧斯必得寧） | 錠劑 | 盛雲藥品股份有限公司 | 2029/09/05 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥製字第040424號 | "正和"膀抑錠５公絲（羥布托尼） | 錠劑 | 正和製藥股份有限公司新營廠 | 2031/10/11 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥製字第041360號 | "國嘉"頻尿寧錠5毫克（羥布托尼） | 錠劑 | 國嘉製藥工業股份有限公司幼獅三廠 | 2029/06/15 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解 |
| 衛署藥製字第041944號 | "永勝"歐適錠５公絲（羥布托尼） | 錠劑 | 永勝藥品工業股份有限公司 | 2028/03/02 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥製字第049153號 | 歐舒緩釋錠5毫克 | 緩釋錠 | 健喬信元醫藥生技股份有限公司 | 2027/11/15 | 治療伴有急尿、頻尿或急迫性尿失禁症狀的膀胱過動症。 |
| 衛署藥製字第057414號 | 泌停緩釋錠5毫克 | 緩釋錠 | 永茂藥業股份有限公司 | 2027/10/25 | 治療伴有急尿、頻尿或急迫性尿失禁症狀的膀胱過動症。 |
| 衛署藥輸字第022638號 | "西可" 歐斯別丁寧 | （粉） | 新雙隆生技股份有限公司 | 2029/10/19 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛署藥輸字第025655號 | 歐斯別丁寧 | （粉） | 新雙隆生技股份有限公司 | 2027/03/15 | 因膀胱神經之控制不適所伴隨排尿諸症之緩解。 |
| 衛部藥製字第060167號 | 歐舒碧隆緩釋錠5毫克 | 緩釋錠 | 優良化學製藥股份有限公司 | 2028/09/03 | 治療伴有急尿、頻尿或急迫性尿失禁症狀的膀胱過動症。 |
| 衛部藥輸字第028008號 | 歐保尿克快適貼布 | 穿皮貼片劑 | 日商久光製藥股份有限公司台北分公司 | 2031/01/19 | 膀胱過動症 |
| 衛部藥輸字第028242號 | 羥布托尼 | （粉） | 新雙隆生技股份有限公司 | 2027/01/06 | 副交感神經抑制藥 |
| 衛部藥輸字第028910號 | 安薄汗擦劑 20% | 擦劑 | 日商久光製藥股份有限公司台北分公司 | 2030/03/21 | 適用於12歲以上之原發性手掌多汗症病人 |
| 衛部藥輸字第029106號 | 羥布托尼鹽酸鹽 | （粉） | 宇直泰貿易股份有限公司 | 2031/02/24 | 平滑肌解痙藥 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛部藥輸字第026767號</td><td>氯化羥布托尼</td><td>Oxybutynin Hydrochloride</td><td>2026/03/21</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（12 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第037664號</td><td>頻尿寧錠５公絲（奧斯必得寧）</td><td>OXYBUTYNIN CHLORIDE (EQ TO OXIBUTININA HCL )</td><td>1997/10/30</td></tr><tr><td>衛署藥製字第037665號</td><td>便利通錠５公絲（奧斯必得寧）</td><td>OXYBUTYNIN CHLORIDE (EQ TO OXIBUTININA HCL )</td><td>2011/01/31</td></tr><tr><td>衛署藥製字第037850號</td><td>"美時" 奧斯寧錠５公絲（奧斯必得寧）</td><td>OXYBUTYNIN CHLORIDE (EQ TO OXIBUTININA HCL )</td><td>2013/10/11</td></tr><tr><td>衛署藥製字第039825號</td><td>"十全" 癒尿寧錠５公絲（羥布托尼）</td><td>OXYBUTYNIN CHLORIDE (EQ TO OXIBUTININA HCL )</td><td>2013/10/03</td></tr><tr><td>衛署藥製字第040360號</td><td>歐必樂錠５公絲（羥布托尼）</td><td>OXYBUTYNIN CHLORIDE (EQ TO OXIBUTININA HCL )</td><td>2014/07/11</td></tr><tr><td>衛署藥輸字第018092號</td><td>塩酸奧斯必得寧</td><td>OXYBUTYNIN CHLORIDE (EQ TO OXIBUTININA HCL )</td><td>2022/06/21</td></tr><tr><td>衛署藥輸字第018225號</td><td>歐斯別丁寧</td><td>OXYBUTYNIN CHLORIDE (EQ TO OXIBUTININA HCL )</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第023995號</td><td>柔治芙緩釋錠１５公絲</td><td>OXYBUTYNIN CHLORIDE (EQ TO OXIBUTININA HCL )、OXYBUTYNIN CHLO…</td><td>2004/08/17</td></tr><tr><td>衛署藥輸字第023996號</td><td>柔治芙緩釋錠5公絲</td><td>OXYBUTYNIN CHLORIDE (EQ TO OXIBUTININA HCL )</td><td>2013/12/16</td></tr><tr><td>衛署藥輸字第023997號</td><td>柔治芙緩釋錠１０公絲</td><td>OXYBUTYNIN CHLORIDE (EQ TO OXIBUTININA HCL )、OXYBUTYNIN CHLO…</td><td>2013/12/16</td></tr><tr><td>衛署藥輸字第024456號</td><td>羥布托尼</td><td>Oxybutynin Chloride</td><td>2018/03/14</td></tr><tr><td>衛部藥輸字第027496號</td><td>歐保尿克貼布</td><td>OXYBUTYNIN CHLORIDE (EQ TO OXIBUTININA HCL )</td><td>2025/07/15</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-oxybutynin-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Oxybutynin 的資料共有 36 張許可證，其中現行有效 23 張、已註銷 12 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 14 |
| 劑型 | （粉） | 4 |
| 劑型 | 緩釋錠 | 3 |
| 劑型 | 穿皮貼片劑 | 1 |
| 劑型 | 擦劑 | 1 |
| 許可證持有藥商 | 新雙隆生技股份有限公司 | 3 |
| 許可證持有藥商 | 寶齡富錦生技股份有限公司 | 2 |
| 許可證持有藥商 | 盛雲藥品股份有限公司 | 2 |
| 許可證持有藥商 | 日商久光製藥股份有限公司台北分公司 | 2 |
| 許可證持有藥商 | 衛達化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 13 種 | 13 |
| 單複方 | 單方 | 23 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 23 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-oxybutynin-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜，非仿單內容）：
  - 泌尿／消化道阻塞類：膀胱頸阻塞、腸阻塞、麻痺性腸阻塞、毒性巨結腸、良性攝護腺增生
  - 眼科：閉角型青光眼
  - 神經肌肉：重症肌無力及相關神經肌肉接合處疾病
  - 心血管：高血壓、冠狀動脈疾病、心臟傳導疾病、心臟驟停
  - 消化道其他：潰瘍性結腸炎、發炎性腸道疾病、胃食道逆流、食道炎、裂孔疝
  - 內分泌：甲狀腺機能亢進、葛瑞夫茲氏病
  - 肝、腎、膽囊疾病
- **藥物交互作用**：資料庫共收錄 205 筆交互作用。其中較需注意的為**重度**交互作用：氯化鉀 (Potassium chloride)、檸檬酸鉀 (Potassium citrate)。其餘多為中度，主要是其他抗膽鹼／抗痙攣藥物（如 Atropine、Hyoscyamine、Dicyclomine、Glycopyrronium、Trospium、Propantheline）及鴉片類藥物（如 Morphine、Opium），合併使用可能加重抗膽鹼副作用。

其他警語與正式禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型（L5），沒有臨床試驗或文獻佐證，且抗膽鹼作用機轉與不寧腿症候群的病理（多巴胺、鐵代謝）無明確關聯，甚至可能惡化症狀。
- 另外兩個預測適應症（胃十二指腸炎、消化性潰瘍）同樣缺乏現代證據；消化性潰瘍僅有 1960 年代的舊文獻，且有 Oxybutynin 引起逆流性食道炎的病例報告，顯示可能對上消化道有害。

**若要推進需要：**
- 補充詳細的作用機轉（MOA）資料
- 先進行系統性文獻回顧，確認抗膽鹼藥物對不寧腿症候群的影響（是否惡化症狀）
- 若機轉上仍有支持，再設計前臨床或小規模探索性研究
- 確認給藥途徑與劑型的適配性（目前路徑相容性尚未評估）

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Oxybutynin Chloride Extended Release (oxybutynin chloride) prescribing information, PD-Rx Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b5653b7e-1e3b-4da3-b3a2-33318f448c67) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 23 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 6 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

