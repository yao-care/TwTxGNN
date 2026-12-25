---
layout: default
title: Sodium Acetate
parent: 僅模型預測 (L5)
nav_order: 259
evidence_level: L5
indication_count: 10
monitor_inn: "Sodium acetate"
predicted_indications: ["congenital prothrombin deficiency", "epiglottitis", "urinary tract infection (disease)", "sclerosing cholangitis", "gonococcal urethritis", "Ureaplasma urethritis", "dyspepsia", "uterine inflammatory disease", "gastroparesis (disease)", "xanthogranulomatous pyelonephritis"]
last_modified_at: 2026-10-29
description: "Sodium Acetate：預測新適應症為先天性凝血酶原缺乏症 (Congenital Prothrombin Deficiency)（證據等級 L5）。原適應症：血液透析藥"
---

# Sodium Acetate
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

## Sodium acetate：從血液透析輔助到先天性凝血酶原缺乏症
{: .text-alpha }

## 一句話總結

Sodium acetate（乙酸鈉）是一種電解質補充劑與鹼化劑，在台灣原本用於血液透析液與靜脈營養液的調配。
TxGNN 模型預測它可能對**先天性凝血酶原缺乏症 (Congenital Prothrombin Deficiency)** 有效，
但目前**沒有任何臨床試驗與文獻**支持，機轉上也找不到合理連結，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 血液透析藥 |
| 預測新適應症 | 先天性凝血酶原缺乏症 (Congenital Prothrombin Deficiency) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 70 張／共 196 張） |
| 許可證數 | 196 張（有效單方 5／有效複方 65／已過期 1／已註銷 125） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。已知乙酸鈉是電解質補充與鹼化劑，進入體內後會代謝為碳酸氫鹽，用於透析液、全靜脈營養調配及解酸中毒。

先天性凝血酶原缺乏症是凝血因子 II（prothrombin）不足所致的出血性疾病。乙酸鈉既不補充也不取代凝血酶原，也沒有已知的凝血調節作用。因此，原適應症與預測的新適應症之間找不到合理的機轉關聯。

這項預測僅來自 TxGNN 模型的分數（排名 1095），分數高並不代表有生物學上的可信度，應視為需要進一步驗證的假說，目前不具實質支持。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Sodium Acetate 的不重複許可證共 **196 張**：有效單方 5 張、有效複方 65 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 125 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（5 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第032807號 | "優良"醋酸鈉注射液2毫當量/毫升 | 注射劑 | 優良化學製藥股份有限公司 | 2030/07/23 | 鈉質缺乏症、酸中毒、脫水、腹瀉 |
| 衛署藥製字第033582號 | "健喬" 醋酸鈉注射液4MEQ/ML | 注射劑 | 健喬信元醫藥生技股份有限公司 | 2031/02/01 | 補充電解質，解酸中毒。 |
| 衛部藥輸字第027452號 | 醋酸鈉 | 原料藥結晶性粉末 | 台灣默克股份有限公司 | 2028/06/13 | 血液透析藥 |
| 衛部藥輸字第028565號 | 無水乙酸鈉 | （粉） | 台灣荃新股份有限公司 | 2028/09/05 | 血液透析藥。 |
| 衛部藥陸輸字第001075號 | 乙酸鈉三水合物 | 原料藥結晶性粉末 | 台灣默克股份有限公司 | 2027/11/15 | 血液透析藥 |

<details><summary><strong>有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）</strong>（65 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>劑型</th><th>核准適應症</th></tr></thead><tbody><tr><td>衛署菌疫輸字第000843號</td><td>“國血製劑益康”高純度第九凝血因子注射劑</td><td>SODIUM (ACETATE)、FACTOR IX、PHOSPHATE、HEPARIN、ANTITHROMBIN II…</td><td>凍晶乾燥注射劑</td><td>用以治療和預防，因缺乏第九凝血因子而引起之B型血友病相關的出血病症。</td></tr><tr><td>衛署藥製字第005499號</td><td>"信東" 人工腎臟透析液３５倍</td><td>MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESIUM CHLORIDE 6H2…</td><td>透析用液劑</td><td>急性腎不全、中毒性腎疾患、急性藥物中毒、急性腎疾患之惡化時</td></tr><tr><td>衛署藥製字第010320號</td><td>益力葡萄糖輸注液</td><td>SODIUM LACTATE ANHYDROUS、SODIUM ACETATE、MAGNESIUM CHLORIDE H…</td><td>注射劑</td><td>體液及熱能之補充（嘔吐、腹瀉引起的脫水症狀及電解質缺乏或火傷、手術、外傷出血所引起的休克現象之治療）</td></tr><tr><td>衛署藥製字第016300號</td><td>人工洗腎液</td><td>MAGNESIUM CHLORIDE、SODIUM CHLORIDE、SODIUM ACETATE、POTASSIUM…</td><td>灌洗劑</td><td>急性腎疾患、急性腎不全、中毒性腎疾患、急性藥物中毒、慢性腎疾患之急劇性惡化症</td></tr><tr><td>衛署藥製字第019935號</td><td>"南光"維力葡輸注液</td><td>MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESIUM CHLORIDE 6H2…</td><td>注射劑</td><td>手術或其他疾患之水分電解質及營養的補給</td></tr><tr><td>衛署藥製字第019941號</td><td>"台裕"維他胺注射液</td><td>PHENYLALANINE、ALANINE、SODIUM (ACETATE)、LEUCINE、SORBITOL、PROL…</td><td>注射劑</td><td>蛋白質水分、礦物質及維他命之營養補給</td></tr><tr><td>衛署藥製字第021629號</td><td>"大塚"台大三號注射液</td><td>SODIUM CHLORIDE、DEXTROSE ANHYDROUS、SODIUM ACETATE ANHYDROUS、…</td><td>注射劑</td><td>水份、電解質、養份補充、維持液等張性下痢及真性糖尿病引起之酮病的治療</td></tr><tr><td>衛署藥製字第021630號</td><td>"大塚"台大二號注射液</td><td>DEXTROSE ANHYDROUS、SODIUM CHLORIDE、SODIUM ACETATE ANHYDROUS、…</td><td>注射劑</td><td>高張性下痢及小兒下痢之水份、電解質、養份補充</td></tr><tr><td>衛署藥製字第021632號</td><td>"大塚" 台大一號注射液</td><td>SODIUM ACETATE ANHYDROUS、SODIUM CHLORIDE、DEXTROSE ANHYDROUS、…</td><td>注射劑</td><td>水份、電解質、養分補充、新生兒維持液</td></tr><tr><td>衛署藥製字第022682號</td><td>"大塚"台大五號注射液</td><td>SODIUM CHLORIDE、DEXTROSE ANHYDROUS、POTASSIUM ACETATE、SODIUM…</td><td>注射劑</td><td>手術前後及未能進食病人之水份、電解質、熱能補充、維持液</td></tr><tr><td>衛署藥製字第023624號</td><td>百樂蒙多注射液一號</td><td>MAGNESIUM SULFATE、SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM AC…</td><td>注射劑</td><td>經口、經腸管營養不能或不充分時之水份電解質和熱量的營養補給</td></tr><tr><td>衛署藥製字第023625號</td><td>百樂蒙多注射液二號</td><td>MAGNESIUM SULFATE、SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM AC…</td><td>注射劑</td><td>經口、經腸管營養不能或不充分時之水份電解質和熱量的營養補給</td></tr><tr><td>衛署藥製字第024006號</td><td>信東八號Ａ點滴注射液</td><td>CALCIUM GLUCONATE MONOHYDRATE、SODIUM CHLORIDE、DEXTROSE MONOH…</td><td>注射劑</td><td>本劑適於不能或無法充分經口、經腸管補給營養、而經由中心靜脈、營養療法賴以補給水分、電解質和熱量之患者</td></tr><tr><td>衛署藥製字第024258號</td><td>"大塚"台大四號注射液</td><td>SODIUM ACETATE ANHYDROUS、POTASSIUM ACETATE、POTASSIUM PHOSPHA…</td><td>注射劑</td><td>低張性下痢時之水份、電解質、養份之補充</td></tr><tr><td>衛署藥製字第024990號</td><td>信東八號Ｂ點滴注射液</td><td>SODIUM CHLORIDE、SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACET…</td><td>注射劑</td><td>水分、電解質及熱量之補充</td></tr><tr><td>衛署藥製字第026400號</td><td>信東二號點滴注射液</td><td>SODIUM CHLORIDE、POTASSIUM ACETATE、SODIUM ACETATE ANHYDROUS、D…</td><td>注射劑</td><td>高張性下痢及小兒下痢之水分電解質營養補給</td></tr><tr><td>衛署藥製字第026401號</td><td>信東四號點滴注射液</td><td>SODIUM ACETATE、DEXTROSE、POTASSIUM ACETATE、SODIUM CHLORIDE</td><td>注射劑</td><td>低張性下痢時之水份電解質營養補給</td></tr><tr><td>衛署藥製字第026402號</td><td>信東三號點滴注射液</td><td>POTASSIUM ACETATE、SODIUM ACETATE ANHYDROUS、DEXTROSE、SODIUM C…</td><td>注射劑</td><td>水分、電解質、養份補充維持液、等張性下痢及真性糖尿病引起酮病的治療</td></tr><tr><td>衛署藥製字第026420號</td><td>信東一號點滴注射液</td><td>GLUCOSE MONOHYDRATE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MA…</td><td>注射劑</td><td>小兒之水分電解質營養補給、尤其新生兒維持液</td></tr><tr><td>衛署藥製字第028988號</td><td>醫寧人工腎臟透析液（１３４）</td><td>SODIUM CHLORIDE、GLUCOSE MONOHYDRATE、SODIUM ACETATE TRIHYDRAT…</td><td>透析用液劑</td><td>配合洗腎禨及人工腎臟、用以清洗腎臟病人之血中尿毒</td></tr><tr><td>衛署藥製字第029330號</td><td>"南光"四號注射液</td><td>POTASSIUM ACETATE、SODIUM ACETATE ANHYDROUS、POTASSIUM PHOSPHA…</td><td>注射劑</td><td>低張性下痢之水份、電解質、養份補充</td></tr><tr><td>衛署藥製字第029331號</td><td>"南光" 二號注射液</td><td>SODIUM ACETATE ANHYDROUS、POTASSIUM ACETATE、SODIUM PHOSPHATE…</td><td>注射劑</td><td>手術前後及高張性下痢、小兒下痢時之水分、電解質、熱能補充</td></tr><tr><td>衛署藥製字第029332號</td><td>"南光"三號注射液</td><td>SODIUM PHOSPHATE MONOBASIC MONOHYDRATE (SODIUM DIHYDROGEN PH…</td><td>注射劑</td><td>手術前後及等張性下痢時之水份、電解質、熱能之補充、治療真性糖尿病所引起之酮病</td></tr><tr><td>衛署藥製字第029333號</td><td>"南光"一號注射液</td><td>SODIUM ACETATE ANHYDROUS、DEXTROSE MONOHYDRATE、POTASSIUM ACET…</td><td>注射劑</td><td>補充水份、電解質、熱能、當做新生兒維持液。</td></tr><tr><td>衛署藥製字第029334號</td><td>"南光" 五號注射液</td><td>SODIUM CHLORIDE、DEXTROSE MONOHYDRATE、POTASSIUM PHOSPHATE MON…</td><td>注射劑</td><td>手術前後及未能進食之病人之水份、電解質、熱能補充或維持液</td></tr><tr><td>衛署藥製字第029417號</td><td>"濟生"達爾安命益注射液</td><td>L-TRYPTOPHAN、L-ALANINE、L-VALINE、L-ISOLEUCINE、SODIUM BISULFIT…</td><td>注射劑</td><td>蛋白質、電解質及水份之補給</td></tr><tr><td>衛署藥製字第029455號</td><td>"台灣大塚"補樂益一號注射液</td><td>GLUCOSE、MAGNESIUM SULFATE HEPTAHYDRATE、SODIUM CHLORIDE、POTAS…</td><td>注射劑</td><td>小兒病患經口不能攝食時或不能完全攝食之中心靜脈輸注液、小兒電解質熱能補充</td></tr><tr><td>衛署藥製字第029471號</td><td>人工腎臟透析液（１４０）３５倍</td><td>SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACETATE 3H2O )、MAGNE…</td><td>透析用液劑</td><td>急性腎衰竭</td></tr><tr><td>衛署藥製字第029719號</td><td>礦安命注射液８．５％</td><td>L-PROLINE、L-TRYPTOPHAN、L-ALANINE、SODIUM ACETATE TRIHYDRATE (…</td><td>注射劑</td><td>不能攝取適當食物之患者之補助治療劑、蛋白質消化吸收障礙及合成利用障礙、手術前後嚴重創傷、火傷、骨折時蛋白質之補給、蛋白質攝取減少之營養失調症</td></tr><tr><td>衛署藥製字第032120號</td><td>血液透析液１號</td><td>GLUCOSE MONOHYDRATE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MA…</td><td>透析用液劑</td><td>配合洗腎機及人工腎臟，用以清洗腎臟病病人之血中尿毒</td></tr><tr><td>衛署藥製字第032121號</td><td>血液透析液２號</td><td>SODIUM CHLORIDE、SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACET…</td><td>透析用液劑</td><td>配合洗腎機及人工腎臟，用以清洗腎臟病人之血中尿毒</td></tr><tr><td>衛署藥製字第036229號</td><td>博視灌洗液</td><td>SODIUM CITRATE DIHYDRATE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ…</td><td>體腔用液劑</td><td>眼睛、耳朵、鼻子或喉嚨作各種手術過程中之灌洗用。</td></tr><tr><td>衛署藥製字第036579號</td><td>血液透析液３號</td><td>POTASSIUM CHLORIDE、CALCIUM CHLORIDE DIHYDRATE、SODIUM CHLORID…</td><td>透析用液劑</td><td>配合人工腎臟機用、以清洗病人血中尿毒。</td></tr><tr><td>衛署藥製字第040813號</td><td>力卡安命注射液</td><td>L-THREONINE、CYSTEINE L- HCL (MONOHYDRATE)、L-PHENYLALANINE、CA…</td><td>注射劑</td><td>不能攝取適當食物之患者之補助治療劑、蛋白質之消化吸收機能及合成利用障礙、嚴重創傷、火傷、骨折時蛋白質之補給、蛋白質攝取減少之營養夫調症。</td></tr><tr><td>衛署藥製字第041561號</td><td>力達輸液</td><td>POTASSIUM CHLORIDE、MAGNESIUM CHLORIDE、SORBITOL、SODIUM CHLORI…</td><td>注射劑</td><td>手術或其它疾患之水份及電解質補充、營養失調、消耗性疾患、糖尿病等疾患之營養補給。</td></tr><tr><td>衛署藥製字第042223號</td><td>補力康注射液</td><td>SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACETATE 3H2O )、CALCI…</td><td>注射劑</td><td>手術或其他疾患之水份、電解質及營養的補給。</td></tr><tr><td>衛署藥製字第042265號</td><td>力視美液</td><td>SODIUM CHLORIDE、CALCIUM CHLORIDE DIHYDRATE、POTASSIUM CHLORID…</td><td>體腔用液劑</td><td>眼睛、耳朵、鼻子或喉嚨作各種手術過程中灌洗用。</td></tr><tr><td>衛署藥製字第048831號</td><td>濟生二號注射液</td><td>SODIUM PHOSPHATE MONOBASIC MONOHYDRATE (SODIUM DIHYDROGEN PH…</td><td>注射劑</td><td>手術前後及高張性下痢、小兒下痢之水份、電解質、養分補充。</td></tr><tr><td>衛署藥製字第048873號</td><td>濟生三號注射液</td><td>SODIUM PHOSPHATE MONOBASIC MONOHYDRATE (SODIUM DIHYDROGEN PH…</td><td>注射劑</td><td>水份、電解質、養分補充、維持液、等張性下痢及真性糖尿病引起之酮病的治療。</td></tr><tr><td>衛署藥製字第048896號</td><td>濟生四號注射液</td><td>SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACETATE 3H2O )、SODIU…</td><td>注射劑</td><td>低張性下痢之水份、電解質、養份之補充。</td></tr><tr><td>衛署藥製字第048960號</td><td>濟生一號注射液</td><td>POTASSIUM ACETATE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGN…</td><td>注射劑</td><td>水份、電解質、養份補充、新生兒維持液。</td></tr><tr><td>衛署藥製字第049115號</td><td>濟生五號注射液</td><td>SODIUM CHLORIDE、POTASSIUM PHOSPHATE MONOBASIC(EQ TO POTASSIU…</td><td>注射劑</td><td>手術前後及未能進食病人之水份、電解質、熱能補充、維持液。</td></tr><tr><td>衛署藥製字第049431號</td><td>”雅特”檸檬酸洗腎液 ART-1006及”雅特”重碳酸鹽粉 B-101</td><td>ACETATE、POTASSIUM CHLORIDE、CALCIUM CHLORIDE DIHYDRATE、SODIUM…</td><td>透析用液劑+透析用粉劑</td><td>配合洗腎機及人工腎臟用以清洗腎臟病病人中之血中尿毒。</td></tr><tr><td>衛署藥製字第049432號</td><td>”雅特”檸檬酸洗腎液 ART-1056及”雅特”重碳酸鹽粉 B-100</td><td>CALCIUM、BICARBONATE、CITRATE、MAGNESIUM CHLORIDE HEXAHYDRATE (…</td><td>透析用液劑+透析用粉劑</td><td>配合洗腎機及人工腎臟用以清洗腎臟病病人中之血中尿毒。</td></tr><tr><td>衛署藥製字第050156號</td><td>“雅特”檸檬酸洗腎液 ART-1003及“雅特”重碳酸鹽液 B-1000</td><td>CITRIC ACID MONOHYDRATE、SODIUM BICARBONATE ( EQ TO SODIUM HY…</td><td>透析用液劑</td><td>配合洗腎機及人工腎臟用以清洗腎臟病病人之血中尿毒。</td></tr><tr><td>衛署藥製字第050157號</td><td>“雅特”檸檬酸洗腎藥粉ART-106及“雅特”重碳酸鹽粉B-101</td><td>SODIUM、DEXTROSE MONOHYDRATE、DEXTROSE、CITRIC ACID ANHYDROUS、C…</td><td>透析用粉劑</td><td>配合洗腎機及人工腎臟用以清洗腎臟病病人之血中尿毒。</td></tr><tr><td>衛署藥製字第050158號</td><td>“雅特”檸檬酸洗腎藥粉ART-103及“雅特”重碳酸鹽液B-1000</td><td>POTASSIUM、MAGNESIUM、SODIUM BICARBONATE ( EQ TO SODIUM HYDROG…</td><td>透析用液劑+透析用粉劑</td><td>配合洗腎機及人工腎臟用以清洗腎臟病病人之血中尿毒。</td></tr><tr><td>衛署藥製字第050159號</td><td>“雅特”檸檬酸洗腎藥粉ART-156及“雅特”重碳酸鹽液B-1000</td><td>CITRIC ACID ANHYDROUS、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO…</td><td>透析用液劑+透析用粉劑</td><td>配合洗腎機及人工腎臟用以清洗腎臟病病人之血中尿毒。</td></tr><tr><td>衛署藥製字第054641號</td><td>“台裕”裕補力注射劑</td><td>SODIUM ACETATE (TRIHYDRATE)、DEXTROSE MONOHYDRATE、MAGNESIUM C…</td><td>注射劑</td><td>手術或其他疾患之水分電解質及營養的補給。</td></tr><tr><td>衛署藥製字第057277號</td><td>"濟生"檸檬酸洗腎液C-948及"濟生"重碳酸鹽粉C-948P</td><td>CALCIUM CHLORIDE DIHYDRATE、POTASSIUM CHLORIDE、MAGNESIUM CHLO…</td><td>透析用液劑+透析用粉劑</td><td>配合洗腎機及人工腎臟用以清洗腎臟病病人中之血中尿毒。</td></tr><tr><td>衛署藥製字第057294號</td><td>"濟生"檸檬酸洗腎液C-813及"濟生"重碳酸鹽粉C-813P</td><td>SODIUM CHLORIDE、SODIUM CHLORIDE、SODIUM BICARBONATE ( EQ TO S…</td><td>透析用液劑+透析用粉劑</td><td>配合洗腎機及人工腎臟用以清洗腎臟病病人中之血中尿毒。</td></tr><tr><td>衛署藥製字第057388號</td><td>"台裕"因伏赫斯6%靜脈輸液</td><td>SODIUM CHLORIDE、POLY(O-2- HYDROXYETHYL)STARCH (HES)(MOLAR SU…</td><td>注射液</td><td>單獨使用晶質輸注液無法治療且無其他合適替代療法可用之急性出血導致之低血容積病人，本品無法取代紅血球及血漿中的凝血因子。</td></tr><tr><td>衛署藥輸字第020975號</td><td>欣保康優靜脈營養輸注液</td><td>GLUCOSE ANHYDROUS、L-PHENYLALANINE、POTASSIUM DIHYDROGEN PHOSP…</td><td>注射劑</td><td>無法經口服攝食或腸道吸收營養、功能不全有禁忌症時，對中等到嚴重異化 作用狀態的病人的靜脈營養提供氨基酸、 葡萄糖、電解質和液體。欣保康 優靜脈營養輸注液適用於成人和 2 到17 歲…</td></tr><tr><td>衛署藥輸字第022849號</td><td>"愛爾康" 均衡鹽溶液</td><td>SODIUM ACETATE (TRIHYDRATE)、CALCIUM CHLORIDE (DIHYDRATE)、SOD…</td><td>眼耳鼻喉用灌洗劑</td><td>眼睛、耳朵、鼻子或喉嚨作各種外科手術過程中灌注之用。</td></tr><tr><td>衛署藥輸字第023218號</td><td>〝百特〞克里密絲輸注液　（N17G35E）</td><td>SODIUM CHLORIDE、L-TYROSINE、L-PHENYLALANINE、L-ARGININE、L-VALI…</td><td>注射劑</td><td>用於非經腸道營養，當腸無法吸收或吸收不良，經判斷為不可經腸道營養時使用。</td></tr><tr><td>衛署藥輸字第023224號</td><td>"百特" 克里密絲輸注液　（Ｎ９Ｇ１５Ｅ）</td><td>L-PHENYLALANINE、SODIUM CHLORIDE、L-TYROSINE、L-ARGININE、L-THRE…</td><td>注射劑</td><td>用於非經腸道營養，當腸無法吸收或吸收不良，經判斷為不可經腸道營養時使用。</td></tr><tr><td>衛署藥輸字第024270號</td><td>"百特" 歐諾美N7-1000E輸注乳液</td><td>LYSINE L-、L-METHIONINE、L-SERINE、MAGNESIUM CHLORIDE HEXAHYDRA…</td><td>注射劑</td><td>適用於成人及二歲以上孩童在無法或因有禁忌症而不適宜進食或使用口服腸道營養劑時之靜脈營養。</td></tr><tr><td>衛署藥輸字第024679號</td><td>“百特”歐諾美 N4-550E 輸注乳液</td><td>L-GLYCINE、L-LEUCINE、REFINE SOYA + OLIVE OIL、L-HISTIDINE、SODI…</td><td>注射劑</td><td>適於成人及二歲以上孩童在無法或因有禁忌症而不適宜進食或使用口服腸道營養劑時之靜脈營養。</td></tr><tr><td>衛署藥輸字第025150號</td><td>斯莫克必恩周邊靜脈輸注液</td><td>SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACETATE 3H2O )、GLUCO…</td><td>注射劑</td><td>靜脈營養輸注，適用於無法由口腔進食或經腸道獲取足夠營養，或禁止由口腔及腸道進食之成年患者及2歲以上兒童。</td></tr><tr><td>衛署藥輸字第025203號</td><td>斯莫克必恩中心靜脈輸注液</td><td>VALINE、VALINE、MAGNESIUM SULFATE、MAGNESIUM SULFATE、THREONINE、…</td><td>注射劑</td><td>靜脈營養輸注，適用於無法由口腔進食或經腸道獲取足夠營養，或禁止由口腔及腸道進食之成年患者及2歲以上兒童。</td></tr><tr><td>衛部藥製字第059848號</td><td>"信東" 利甦注射液</td><td>MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESIUM CHLORIDE 6H2…</td><td>注射劑</td><td>當血液體積減少時，本藥作為補充水份及電解質或鹼化劑，可用於下列成人病人： ●補充因外科手術、外傷、燒燙傷或休克所引起的急性細胞外液之體液流失。 ●中度失血病人心血管循環體液之補充。</td></tr><tr><td>衛部藥輸字第026388號</td><td>斯莫克必恩中心靜脈輸注液493毫升</td><td>L-ARGININE、ZINC SULPHATE HEPTAHYDRATE、CALCIUM CHLORIDE DEHYD…</td><td>注射劑</td><td>靜脈營養輸注，適用於無法由口腔進食或經腸道獲取足夠營養，或禁止由口腔及腸道進食之成年患者及2歲以上兒童。</td></tr><tr><td>衛部藥輸字第028121號</td><td>"百特"歐立美N12E輸注乳液</td><td>GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、MAGNESIUM…</td><td>注射液劑</td><td>適用於成人及兩歲以上孩童在無法或因有禁忌症而不適宜進食或使用口服腸道營養劑時之靜脈營養。</td></tr><tr><td>衛部藥輸字第028122號</td><td>"百特"沛立美N4E輸注乳液</td><td>MAGNESIUM CHLORIDE (HEXAHYDRATE)、L-LEUCINE、GLUCOSE MONOHYDRA…</td><td>注射液劑</td><td>適用於成人及兩歲以上孩童在無法或因有禁忌症而不適宜進食或使用口服腸道營養劑時之靜脈營養。</td></tr><tr><td>衛部藥輸字第029001號</td><td>"百特"歐立美N9E輸注乳液</td><td>L-SERINE、L-ALANINE、L-TRYPTOPHAN、L-ISOLEUCINE、L-VALINE、CALCIU…</td><td>注射液劑</td><td>適用於成人及兩歲以上孩童在無法或因有禁忌症而不適宜進食或使用口服腸道營養劑時之靜脈營養。</td></tr></tbody></table></details>

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛部藥輸字第028197號</td><td>斯莫克必恩(升氮)中心靜脈輸注液</td><td>L-METHIONINE、SODIUM GLYCEROPHOSPHATE ANHYDROUS、ZINC SULFATE…</td><td>2026/11/22</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（125 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥輸字第005073號</td><td>多力蘇</td><td>SODIUM ACETATE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESI…</td><td>1986/04/30</td></tr><tr><td>衛署藥製字第002653號</td><td>潔腎透析液</td><td>SODIUM CHLORIDE、POTASSIUM CHLORIDE、DEXTROSE、SODIUM ACETATE T…</td><td>2013/09/26</td></tr><tr><td>衛署藥製字第003217號</td><td>賜培力注射液</td><td>DEXTROSE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESIUM CHL…</td><td>1999/09/30</td></tr><tr><td>衛署藥製字第014198號</td><td>洗腎液</td><td>SODIUM ACETATE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESI…</td><td>2009/12/30</td></tr><tr><td>衛署藥製字第018686號</td><td>潔腎透析液二號</td><td>DEXTROSE ANHYDROUS、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAG…</td><td>2000/08/08</td></tr><tr><td>衛署藥製字第019294號</td><td>"永豐"腹析液４．２５％</td><td>DEXTROSE (HYDROUS)、CALCIUM CHLORIDE、SODIUM CHLORIDE、SODIUM B…</td><td>2014/11/12</td></tr><tr><td>衛署藥製字第028579號</td><td>潔腎透析液三號</td><td>SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACETATE 3H2O )、MAGNE…</td><td>1999/09/30</td></tr><tr><td>衛署藥製字第029088號</td><td>腦得平注射液（披喇瑟盪）</td><td>PIRACETAM、SODIUM ACETATE</td><td>2009/12/30</td></tr><tr><td>衛署藥製字第029297號</td><td>泛安命注射液</td><td>L-LEUCINE、LYSINE L- (HCL)、HISTIDINE L- (HCL)、SODIUM ACETATE…</td><td>2013/10/03</td></tr><tr><td>衛署藥製字第030272號</td><td>百樂蒙多注射液三號</td><td>CALCIUM GLUCONATE MONOHYDRATE、SODIUM BISULFITE (EQ TO SODIUM…</td><td>2016/09/08</td></tr><tr><td>衛署藥製字第030273號</td><td>百樂蒙多注射液四號</td><td>POTASSIUM ACETATE、DEXTROSE MONOHYDRATE、SODIUM CHLORIDE、SODIU…</td><td>2016/09/08</td></tr><tr><td>衛署藥製字第030627號</td><td>輸樂注射液２號</td><td>POTASSIUM CHLORIDE、MAGNESIUM CHLORIDE、SODIUM CHLORIDE、XYLITO…</td><td>2013/10/03</td></tr><tr><td>衛署藥製字第030734號</td><td>舒復血液透析液</td><td>SODIUM CHLORIDE、CALCIUM CHLORIDE DIHYDRATE、POTASSIUM CHLORID…</td><td>2013/10/03</td></tr><tr><td>衛署藥製字第030756號</td><td>愛克妥注射液</td><td>MALTOSE、SODIUM CHLORIDE、SODIUM ACETATE TRIHYDRATE (EQ TO SOD…</td><td>2013/10/03</td></tr><tr><td>衛署藥製字第030884號</td><td>血液透析濃縮液１０１</td><td>CALCIUM CHLORIDE DIHYDRATE、POTASSIUM CHLORIDE、SODIUM CHLORID…</td><td>2009/12/30</td></tr><tr><td>衛署藥製字第030886號</td><td>血液透析濃縮液２０２</td><td>CALCIUM CHLORIDE DIHYDRATE、POTASSIUM CHLORIDE、SODIUM ACETATE…</td><td>2009/12/30</td></tr><tr><td>衛署藥製字第034616號</td><td>比舒液</td><td>SODIUM CHLORIDE、SODIUM CITRATE (DIHYDRATE)、CALCIUM CHLORIDE…</td><td>1998/05/12</td></tr><tr><td>衛署藥製字第036984號</td><td>永福２號注射液　〝永豐〞</td><td>SODIUM PHOSPHATE MONOBASIC MONOHYDRATE (SODIUM DIHYDROGEN PH…</td><td>2023/09/11</td></tr><tr><td>衛署藥製字第037810號</td><td>保利命注射液３％</td><td>LYSINE L-、PHOSPHORIC ACID、GLYCERIN (eq to GLYCEROL)、L-LEUCIN…</td><td>2016/09/07</td></tr><tr><td>衛署藥製字第039163號</td><td>醋酸鈉注射液３２．８％</td><td>SODIUM ACETATE ANHYDROUS</td><td>2017/02/09</td></tr><tr><td>衛署藥製字第039251號</td><td>永福１號注射液</td><td>SODIUM CHLORIDE、MAGNESIUM CHLORIDE、POTASSIUM PHOSPHATE MONOB…</td><td>2023/09/11</td></tr><tr><td>衛署藥製字第039252號</td><td>永福３號注號射液</td><td>SODIUM CHLORIDE、POTASSIUM ACETATE、SODIUM ACETATE、GLUCOSE、SOD…</td><td>2023/09/21</td></tr><tr><td>衛署藥製字第039278號</td><td>永福５號注射液</td><td>GLUCOSE、MAGNESIUM CHLORIDE、SODIUM CHLORIDE、POTASSIUM ACETATE…</td><td>2023/09/21</td></tr><tr><td>衛署藥製字第039279號</td><td>永福４號注射液</td><td>SODIUM CHLORIDE、SODIUM ACETATE、POTASSIUM ACETATE、GLUCOSE、POT…</td><td>2023/09/21</td></tr><tr><td>衛署藥製字第040660號</td><td>"南光" 百利得－Ａ注射液</td><td>CALCIUM GLUCONATE MONOHYDRATE、SODIUM ACETATE TRIHYDRATE (EQ…</td><td>2013/10/03</td></tr><tr><td>衛署藥製字第040661號</td><td>百利得－Ｂ注射液</td><td>SODIUM PHOSPHATE MONOBASIC DIHYDRATE、SODIUM CHLORIDE、MAGNESI…</td><td>2013/10/03</td></tr><tr><td>衛署藥製字第041878號</td><td>百適液</td><td>SODIUM ACETATE (TRIHYDRATE)、MAGNESIUM CHLORIDE (HEXAHYDRATE)…</td><td>2023/07/21</td></tr><tr><td>衛署藥輸字第003605號</td><td>輔維得利滴注射液</td><td>PHENYLALANINE DL-、HISTIDINE L- (HCL)、SODIUM ACETATE TRIHYDRA…</td><td>1988/06/24</td></tr><tr><td>衛署藥輸字第004736號</td><td>特惠生－代謝注射液</td><td>SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACETATE 3H2O )、SODIU…</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第005130號</td><td>泛氨群注射液</td><td>INOSITOL (MESO-INOSITOL)、SODIUM ACETATE、L-TRYPTOPHAN、L-ISOLE…</td><td>2004/05/11</td></tr><tr><td>衛署藥輸字第007190號</td><td>泛益民注射液</td><td>POTASSIUM CHLORIDE、L-TRYPTOPHAN、L-ISOLEUCINE、L-ARGININE、L-VA…</td><td>1990/12/06</td></tr><tr><td>衛署藥輸字第007937號</td><td>德泰力源注射液</td><td>EDETATE DISODIUM DIHYDRATE (EQ TO DISODIUM EDETATE DIHYDRATE…</td><td>1990/02/26</td></tr><tr><td>衛署藥輸字第008050號</td><td>德泰固命注射液</td><td>SODIUM ACETATE、XYLITOL、RIBOFLAVIN PHOSPHATE SODIUM、MALIC ACI…</td><td>1990/02/26</td></tr><tr><td>衛署藥輸字第008052號</td><td>德泰利多注射液</td><td>ORNITHINE L- ASPARTATE L-、THIAMINE HYDROCHLORIDE、LIPON ACID…</td><td>1988/01/28</td></tr><tr><td>衛署藥輸字第008053號</td><td>德泰安命注射液</td><td>L-VALINE、ASPARTATE ZINC-BIS HYDROGEN DL-、L-ISOLEUCINE、L-ARGI…</td><td>1990/02/26</td></tr><tr><td>衛署藥輸字第008101號</td><td>安命諾補樂注射液１０％</td><td>GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、L-METHIONI…</td><td>1989/12/29</td></tr><tr><td>衛署藥輸字第008102號</td><td>安命諾補樂注射液５％</td><td>L-ISOLEUCINE、N-ACETYL TYROSINE L-、L-SERINE、MAGNESIUM ACETATE…</td><td>1989/12/29</td></tr><tr><td>衛署藥輸字第008103號</td><td>安命諾補樂注射液３％</td><td>L-ALANINE、L-TRYPTOPHAN、SODIUM ACETATE TRIHYDRATE (EQ TO SODI…</td><td>1991/09/05</td></tr><tr><td>衛署藥輸字第008247號</td><td>透析液</td><td>CALCIUM CHLORIDE、DEXTROSE、SODIUM ACETATE、POTASSIUM CHLORIDE、…</td><td>1993/06/21</td></tr><tr><td>衛署藥輸字第008362號</td><td>氨基酸電解質糖類點滴注射液</td><td>L-ARGININE、ASPARAGINE L- MONOHYDRATE (EQ TO ASPARAGINE H2O L…</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第008419號</td><td>興得民１３注射液（添加電解質）</td><td>L-ARGININE、L-ALANINE、L-TRYPTOPHAN、L-VALINE、L-ISOLEUCINE、MAGN…</td><td>1988/07/29</td></tr><tr><td>衛署藥輸字第008425號</td><td>興得民９注射液（添加電解質）</td><td>LYSINE L- (HCL)、L-HISTIDINE、L-ALANINE、L-TRYPTOPHAN、L-PROLINE…</td><td>1988/07/29</td></tr><tr><td>衛署藥輸字第008432號</td><td>興得民１７注射液（添加電解質）</td><td>L-THREONINE、L-TYROSINE、L-PHENYLALANINE、MAGNESIUM CHLORIDE、SO…</td><td>1988/07/29</td></tr><tr><td>衛署藥輸字第008477號</td><td>安美若胖得注射液２．５％</td><td>L-THREONINE、L-PHENYLALANINE、MAGNESIUM CHLORIDE、SORBITOL、SODI…</td><td>1997/11/22</td></tr><tr><td>衛署藥輸字第008588號</td><td>洗腎液</td><td>DEXTROSE ANHYDROUS、MAGNESIUM CHLORIDE、SODIUM CHLORIDE、SODIUM…</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第009094號</td><td>輸樂注射液（開始液）</td><td>SODIUM CHLORIDE、SODIUM ACETATE、XYLITOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第009096號</td><td>輸樂注射液（維持液）</td><td>SODIUM CHLORIDE、MAGNESIUM CHLORIDE、POTASSIUM CHLORIDE、XYLITO…</td><td>1988/06/16</td></tr><tr><td>衛署藥輸字第009121號</td><td>德達血補注射液</td><td>MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESIUM CHLORIDE 6H2…</td><td>1988/12/21</td></tr><tr><td>衛署藥輸字第009214號</td><td>德達滿通注射液</td><td>SODIUM ACETATE、SODIUM BISULFITE (EQ TO SODIUM HYDROGEN SULFI…</td><td>1988/03/09</td></tr><tr><td>衛署藥輸字第009277號</td><td>洗腎液</td><td>CALCIUM CHLORIDE DIHYDRATE、POTASSIUM CHLORIDE、MAGNESIUM CHLO…</td><td>2000/09/05</td></tr><tr><td>衛署藥輸字第010242號</td><td>富樂胺注射液８％</td><td>L-SERINE、SODIUM HYDROXIDE、L-PROLINE、L-ASPARTIC ACID、L-LEUCIN…</td><td>1986/04/29</td></tr><tr><td>衛署藥輸字第010948號</td><td>正常素葡萄糖注射液５％</td><td>SODIUM ACETATE ANHYDROUS、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ…</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第010949號</td><td>正常素注射液</td><td>SODIUM ACETATE ANHYDROUS、SODIUM GLUCONATE、POTASSIUM CHLORIDE…</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第011625號</td><td>均衡鹽溶液０．６４％</td><td>SODIUM CHLORIDE、SODIUM CITRATE (SODIUM CITRATE TRIBASIC)、POT…</td><td>1987/07/23</td></tr><tr><td>衛署藥輸字第011873號</td><td>均衡鹽溶液</td><td>SODIUM CHLORIDE、SODIUM CITRATE (SODIUM CITRATE TRIBASIC)、POT…</td><td>1990/10/05</td></tr><tr><td>衛署藥輸字第011916號</td><td>胺基新諾注射液</td><td>L-PROLINE、SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACETATE 3H…</td><td>2000/09/04</td></tr><tr><td>衛署藥輸字第011982號</td><td>康脈得注射液</td><td>L-THREONINE、GLUTAMIC ACID L-、HISTIDINE L- HCL (EQ TO L-HISTI…</td><td>1988/01/18</td></tr><tr><td>衛署藥輸字第012088號</td><td>喜巴胺美舒注射液</td><td>XYLITOL、SODIUM ACETATE、L-PROLINE、PYRIDOXINE HCL、INOSITOL (ME…</td><td>1988/03/21</td></tr><tr><td>衛署藥輸字第012634號</td><td>洗腎液</td><td>MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESIUM CHLORIDE 6H2…</td><td>1993/02/02</td></tr><tr><td>衛署藥輸字第012698號</td><td>普勞克明注射液</td><td>L-PHENYLALANINE、SODIUM CHLORIDE、ACETIC ACID GLACIAL( eq to…</td><td>1991/01/28</td></tr><tr><td>衛署藥輸字第014834號</td><td>愛明普利８０</td><td>L-ASPARTIC ACID、L-LEUCINE、L-SERINE、SODIUM ACETATE TRIHYDRATE…</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第014843號</td><td>固力醣鹽－二號注射液</td><td>POTASSIUM PHOSPHATE MONOBASIC(EQ TO POTASSIUM BIPHOSPHATE)(E…</td><td>1988/03/25</td></tr><tr><td>衛署藥輸字第014844號</td><td>固力醣鹽－一號注射液</td><td>SODIUM CHLORIDE、SODIUM ACETATE、XYLITOL</td><td>1988/03/01</td></tr><tr><td>衛署藥輸字第015075號</td><td>安命納精注射液５％</td><td>LYSINE L- HCL ( EQ TO L-LYSINE HCL)、CALCIUM ACETATE ANHYDRID…</td><td>2005/06/15</td></tr><tr><td>衛署藥輸字第015352號</td><td>均衡鹽溶液〝愛爾康〞</td><td>SODIUM ACETATE、WATER FOR INJECTION、SODIUM CITRATE (SODIUM CI…</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第015415號</td><td>泛氨寧注射液</td><td>L-ISOLEUCINE、POTASSIUM CHLORIDE、L-TRYPTOPHAN、INOSITOL (MESO-…</td><td>2004/05/11</td></tr><tr><td>衛署藥輸字第016091號</td><td>欣保康優７０輸注液</td><td>POTASSIUM PHOSPHATE MONOBASIC(EQ TO POTASSIUM BIPHOSPHATE)(E…</td><td>1992/04/28</td></tr><tr><td>衛署藥輸字第016128號</td><td>德達血補注射液</td><td>SODIUM BISULFITE (EQ TO SODIUM HYDROGEN SULFITE)、CALCIUM CHL…</td><td>2004/12/23</td></tr><tr><td>衛署藥輸字第016134號</td><td>康脈得注射液</td><td>SODIUM CHLORIDE、MALIC ACID DL-、L-ARGININE、L-ISOLEUCINE、L-VAL…</td><td>2004/12/23</td></tr><tr><td>衛署藥輸字第016224號</td><td>基多戴爾洗腎用粉劑</td><td>SODIUM ION、CALCIUM CHLORIDE DIHYDRATE、SODIUM ACETATE TRIHYDR…</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第016248號</td><td>愛明普利４０</td><td>L-PHENYLALANINE、GLUTAMIC ACID L-、SODIUM CHLORIDE、L-THREONINE…</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第016254號</td><td>喜巴胺美舒注射液</td><td>XYLITOL、SODIUM ACETATE、PYRIDOXINE HCL、L-PROLINE、NIACINAMIDE…</td><td>2004/12/23</td></tr><tr><td>衛署藥輸字第016288號</td><td>固力醣鹽一號注射液</td><td>SODIUM CHLORIDE、SODIUM ACETATE、XYLITOL</td><td>1998/09/16</td></tr><tr><td>衛署藥輸字第016302號</td><td>德達滿通注射液</td><td>SODIUM ACETATE、SODIUM CHLORIDE、EDETATE DISODIUM DIHYDRATE (E…</td><td>2004/12/23</td></tr><tr><td>衛署藥輸字第016406號</td><td>郝士曼安命酸注射液１０％</td><td>L-METHIONINE、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOL…</td><td>1994/03/24</td></tr><tr><td>衛署藥輸字第016411號</td><td>固力醣鹽二號注射液</td><td>SODIUM CHLORIDE、MAGNESIUM CHLORIDE、SODIUM ACETATE、POTASSIUM…</td><td>1998/09/16</td></tr><tr><td>衛署藥輸字第016522號</td><td>代用血漿”輝美”　　　　　　　　　　　　　　　　　　　　　　 P</td><td>MALIC ACID L-、SODIUM HYDROXIDE、SODIUM ACETATE TRIHYDRATE (EQ…</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第016597號</td><td>興得民１３注射液（添加電解質）</td><td>SODIUM CHLORIDE、L-THREONINE、L-PHENYLALANINE、MAGNESIUM CHLORI…</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第016598號</td><td>興得民９注射液（添加電解質）</td><td>L-ISOLEUCINE、L-VALINE、L-ALANINE、L-TRYPTOPHAN、L-ARGININE、L-TY…</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第016599號</td><td>興得民１７注射液（添加電解質）</td><td>SODIUM METABISULFITE (SOD. PYROSULFITE)、GLYCINE (EQ TO AMINO…</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第016645號</td><td>輔維得利滴注射液</td><td>SORBITOL、THIAMINE (VITAMIN B1)、THREONINE DL-、PYRIDOXINE(VITA…</td><td>1992/01/17</td></tr><tr><td>衛署藥輸字第017418號</td><td>３４號洗腎液</td><td>CALCIUM CHLORIDE、MAGNESIUM CHLORIDE、DEXTROSE ANHYDROUS、SODIU…</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第017465號</td><td>安命諾補樂注射液１０％</td><td>L-THREONINE、L-VALINE、L-CYSTEINE HCL MONOHYDRATE、L-ARGININE、A…</td><td>1990/10/11</td></tr><tr><td>衛署藥輸字第017466號</td><td>安命諾補樂注射液５％</td><td>L-ORNITHINE  HCL、SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACE…</td><td>1990/10/11</td></tr><tr><td>衛署藥輸字第017489號</td><td>愛克依注射液</td><td>GLYCEROL-1-DIHYDROGEN PHOSPHATE DISODIUM 5H2O、L-LEUCINE、POTA…</td><td>1995/06/16</td></tr><tr><td>衛署藥輸字第017705號</td><td>德泰力源注射液</td><td>SODIUM CHLORIDE、SORBITOL、DEXTRAN 40、EDETATE DISODIUM DIHYDRA…</td><td>1992/07/02</td></tr><tr><td>衛署藥輸字第017706號</td><td>德泰固命注射液</td><td>GLUTAMIC ACID L-、PANTHENOL、L-PHENYLALANINE、MAGNESIUM CHLORID…</td><td>2000/09/04</td></tr><tr><td>衛署藥輸字第017726號</td><td>德泰安命注射液</td><td>LYSINE L- HCL ( EQ TO L-LYSINE HCL)、POTASSIUM CARBONATE、L-ME…</td><td>2000/09/04</td></tr><tr><td>衛署藥輸字第017749號</td><td>基多利瑪透析液用粉劑</td><td>MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESIUM CHLORIDE 6H2…</td><td>1997/03/14</td></tr><tr><td>衛署藥輸字第017986號</td><td>安命諾補樂－益注射液１０％</td><td>L-PROLINE、SODIUM HYDROXIDE、L-ORNITHINE  HCL、L-ASPARTIC ACID、…</td><td>1991/03/20</td></tr><tr><td>衛署藥輸字第018036號</td><td>亞特素注射劑</td><td>SODIUM ACETATE、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOC…</td><td>2000/09/20</td></tr><tr><td>衛署藥輸字第018199號</td><td>安命諾補樂注射液１０％</td><td>L-TYROSINE、L-THREONINE、GLUTAMIC ACID L-、SORBITOL、L-PHENYLALA…</td><td>2014/04/28</td></tr><tr><td>衛署藥輸字第018200號</td><td>安命諾補樂注射液５％</td><td>L-VALINE、L-CYSTEINE HCL MONOHYDRATE、L-ARGININE、L-TYROSINE、AS…</td><td>2014/04/28</td></tr><tr><td>衛署藥輸字第018384號</td><td>安命諾補樂含電解質注射液-10％</td><td>L-ARGININE、ASPARAGINE L- MONOHYDRATE (EQ TO ASPARAGINE H2O L…</td><td>2016/09/08</td></tr><tr><td>衛署藥輸字第018394號</td><td>普勞克明注射劑</td><td>L-METHIONINE、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOL…</td><td>2005/10/05</td></tr><tr><td>衛署藥輸字第018515號</td><td>安命諾補樂注射液３％</td><td>L-METHIONINE、LYSINE L- HCL ( EQ TO L-LYSINE HCL)、GLYCINE (EQ…</td><td>2014/04/28</td></tr><tr><td>衛署藥輸字第018948號</td><td>均衡鹽溶液</td><td>MAGNESIUM CHLORIDE (HEXAHYDRATE)、SODIUM ACETATE (TRIHYDRATE)…</td><td>1999/06/24</td></tr><tr><td>衛署藥輸字第019005號</td><td>欣保康優７０輸注液</td><td>GLUCOSE ANHYDROUS、L-PHENYLALANINE、GLUTAMIC ACID L-、L-THREONI…</td><td>1994/01/21</td></tr><tr><td>衛署藥輸字第019189號</td><td>〝愛爾康比利時廠〞愛爾康均衡鹽溶液</td><td>POTASSIUM CHLORIDE、SODIUM CHLORIDE、MAGNESIUM CHLORIDE HEXAHY…</td><td>2023/06/05</td></tr><tr><td>衛署藥輸字第019515號</td><td>洗腎濃縮液ＲＳ－２７</td><td>DEXTROSE、CALCIUM CHLORIDE、SODIUM CHLORIDE、POTASSIUM CHLORIDE…</td><td>2016/05/24</td></tr><tr><td>衛署藥輸字第019543號</td><td>"全保 " 洗腎液－８３６４</td><td>DEXTROSE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESIUM CHL…</td><td>1995/07/29</td></tr><tr><td>衛署藥輸字第020115號</td><td>欣保康優７０輸注液</td><td>MAGNESIUM ACETATE TETRAHYDRATE、HISTIDINE L- (HCL MONOHYDRATE…</td><td>1995/09/12</td></tr><tr><td>衛署藥輸字第020885號</td><td>愛克依注射液</td><td>POTASSIUM HYDROXIDE、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO G…</td><td>2004/10/26</td></tr><tr><td>衛署藥輸字第020940號</td><td>欣保康力靜脈營養輸注液</td><td>LEUCINE、SODIUM CHLORIDE、PROLINE、POTASSIUM DIHYDROGEN PHOSPHA…</td><td>2025/07/08</td></tr><tr><td>衛署藥輸字第020954號</td><td>"全保" 洗腎液－８３６４</td><td>SODIUM、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESIUM CHLOR…</td><td>2000/09/04</td></tr><tr><td>衛署藥輸字第021490號</td><td>基多利瑪透析液用粉劑</td><td>SODIUM CHLORIDE、SODIUM BICARBONATE ( EQ TO SODIUM HYDROGEN C…</td><td>2004/12/23</td></tr><tr><td>衛署藥輸字第023116號</td><td>安命諾補樂含電解質注射液５％</td><td>SODIUM PHOSPHATE MONOBASIC (EQ TO MONOSODIUM PHOSPHATE)(EQ T…</td><td>2017/04/14</td></tr><tr><td>衛署藥輸字第023210號</td><td>"百特" 克里密絲輸注液　（Ｎ１４Ｇ３０Ｅ）</td><td>GLUCOSE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESIUM CHLO…</td><td>2022/06/21</td></tr><tr><td>衛署藥輸字第023217號</td><td>"百特" 克里密絲輸注液　（Ｎ９Ｇ２０Ｅ）</td><td>L-LEUCINE、GLUCOSE、L-PROLINE、L-HISTIDINE、CALCIUM CHLORIDE DIH…</td><td>2012/12/20</td></tr><tr><td>衛署藥輸字第024271號</td><td>"百特" 歐諾美 N6-900 E 輸注乳液</td><td>L-SERINE、L-HISTIDINE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO M…</td><td>2016/06/01</td></tr><tr><td>衛署藥輸字第024313號</td><td>"百特"歐諾美 N5-800E輸注乳液</td><td>L-ARGININE、CALCIUM CHLORIDE DIHYDRATE、POTASSIUM CHLORIDE、L-V…</td><td>2016/06/01</td></tr><tr><td>衛署藥輸字第024329號</td><td>速立恩中心靜脈輸注液</td><td>PURIFIED STRUCTURED TRIGLYCERIDE、L-LYSINE ACETATE、ISOLEUCINE…</td><td>2022/07/07</td></tr><tr><td>衛署藥輸字第024338號</td><td>速立恩周邊靜脈輸注液</td><td>ZINC SULFATE 7H2O、L-LEUCINE、GLUCOSE MONOHYDRATE、L-PROLINE、L-…</td><td>2022/07/07</td></tr><tr><td>衛署藥輸字第024899號</td><td>欣保富力靜脈營養輸注液</td><td>HISTIDINE HCL MONOHYDRATE、TRYPTOPHAN、VALINE、METHIONINE、ASPAR…</td><td>2025/07/24</td></tr><tr><td>衛署藥輸字第024900號</td><td>欣保富佳靜脈營養輸注液</td><td>METHIONINE、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)…</td><td>2015/08/04</td></tr><tr><td>衛署藥輸字第024901號</td><td>欣保富瀀靜脈營養輸注液</td><td>LEUCINE、PROLINE、SODIUM CHLORIDE、SODIUM ACETATE TRIHYDRATE (E…</td><td>2025/07/24</td></tr><tr><td>衛署藥輸字第025079號</td><td>特慕血舒 10% 靜脈輸注液</td><td>POTASSIUM CHLORIDE、POLY(O-2- HYDROXYETHYL)STARCH (HES)(MOLAR…</td><td>2022/06/23</td></tr><tr><td>衛署藥輸字第025080號</td><td>特慕血舒 6% 靜脈輸注液</td><td>SODIUM CHLORIDE、CALCIUM CHLORIDE DIHYDRATE、POLY(O-2- HYDROXY…</td><td>2026/06/09</td></tr><tr><td>衛署藥輸字第025091號</td><td>量可循靜脈輸注液</td><td>SODIUM CHLORIDE、POLY(O-2 HYDROXYETHYL)STARCH (MOLAR SUBS 0.3…</td><td>2026/04/07</td></tr><tr><td>衛署藥輸字第025172號</td><td>安命諾得含電解質輸注液5%</td><td>GLUTAMIC ACID、POTASSIUM ACETATE、LYSINE HCL、THREONINE、ISOLEUC…</td><td>2026/06/09</td></tr><tr><td>衛署藥輸字第025174號</td><td>安命諾得含電解質輸注液10%</td><td>HISTIDINE、ASPARTIC ACID、TRYPTOPHAN、GLYCINE (EQ TO AMINOACETI…</td><td>2026/06/09</td></tr><tr><td>衛署藥輸字第025320號</td><td>唯代若靜脈輸注液</td><td>SODIUM CHLORIDE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNES…</td><td>2016/06/01</td></tr><tr><td>衛署藥輸字第025553號</td><td>欣保維優靜脈營養輸注液</td><td>ASPARTIC ACID、HISTIDINE HCL MONOHYDRATE、TRYPTOPHAN、METHIONIN…</td><td>2021/10/04</td></tr><tr><td>衛署藥輸字第025554號</td><td>欣保維家靜脈營養輸注液</td><td>THREONINE、POTASSIUM ACETATE、ASPARTIC ACID、VALINE、HISTIDINE H…</td><td>2016/04/29</td></tr><tr><td>衛部藥輸字第027780號</td><td>安敏若優周邊靜脈輸注液</td><td>L-PROLINE、MAGNESIUM SULPHATE HEPTAHYDRATE、SODIUM ACETATE (TR…</td><td>2025/10/09</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-sodium_acetate-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Sodium Acetate 的資料共有 196 張許可證，其中現行有效 70 張、已註銷 125 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 44 |
| 劑型 | 透析用液劑 | 7 |
| 劑型 | 透析用液劑+透析用粉劑 | 6 |
| 劑型 | 注射液劑 | 3 |
| 劑型 | 原料藥結晶性粉末 | 2 |
| 劑型 | 體腔用液劑 | 2 |
| 劑型 | （粉） | 1 |
| 劑型 | 凍晶乾燥注射劑 | 1 |
| 劑型 | 其餘 4 種 | 4 |
| 許可證持有藥商 | 信東生技股份有限公司 | 14 |
| 許可證持有藥商 | 濟生醫藥生技股份有限公司 | 11 |
| 許可證持有藥商 | 百特醫療產品股份有限公司 | 7 |
| 許可證持有藥商 | 南光化學製藥股份有限公司 | 6 |
| 許可證持有藥商 | 佳醫健康事業股份有限公司 | 6 |
| 許可證持有藥商 | 其餘 13 種 | 26 |
| 單複方 | 複方 | 65 |
| 單複方 | 單方 | 5 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 70 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-sodium_acetate-1 -->

## 安全性考量

- **知識圖譜中的禁忌疾病**（來自 TxGNN 知識圖譜的藥物－疾病禁忌關聯，並非仿單內容）：腎臟疾病（含慢性腎病、慢性腎衰竭、末期腎衰竭）、無尿症、高鈣血症、腎鈣質沉著症、腎結石、心臟病與心血管疾病、房室傳導阻滯、心室顫動、洋地黃中毒、高血鉀型週期性麻痺、低醛固酮症、先天性肌強直、苯酮尿症等。
- **藥物交互作用**：共查得 30 筆，以下為主要項目：
  - 中度：Doxycycline、Tetracycline、Minocycline、Acetylsalicylic acid、Choline salicylate、Ephedrine、Pseudoephedrine、Amphetamine、Dextroamphetamine、Benzphetamine、Methenamine
  - 輕度：Chlorpropamide、Tolazamide、Glipizide、Glyburide、Acetohexamide、Tolbutamide、Memantine、Methotrexate

其他警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 證據等級為 L5，只有模型預測，沒有臨床試驗或文獻，機轉上也看不出乙酸鈉與凝血酶原缺乏之間的關聯。
- 凝血酶原缺乏症有明確的替代治療（補充凝血因子），乙酸鈉無法取代，不建議推進。

**若要推進需要：**
- 補齊作用機轉資料，並說明乙酸鈉如何可能影響凝血酶原的合成或功能
- 前臨床或機轉研究，作為任何臨床試驗的前提
- 若仍想探索，可評估 TxGNN 排名較後但生物學上較合理的候選適應症，並與專科醫師討論可行性

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證表「腦得平注射液」列 | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 70 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

