---
layout: default
title: Trihexyphenidyl
parent: 僅模型預測 (L5)
nav_order: 293
evidence_level: L5
indication_count: 10
monitor_inn: "Trihexyphenidyl"
predicted_indications: ["attention deficit-hyperactivity disorder", "faciodigitogenital syndrome", "attention deficit hyperactivity disorder, inattentive type", "Rasmussen subacute encephalitis", "PLA2G6-associated neurodegeneration", "congenital disorder of glycosylation with defective fucosylation", "polymicrogyria, perisylvian, with cerebellar hypoplasia and arthrogryposis", "retinal dystrophy with or without extraocular anomalies", "myelitis", "Charcot-Marie-Tooth disease, demyelinating, type 1G"]
last_modified_at: 2026-11-20
description: "Trihexyphenidyl：預測新適應症為注意力不足過動症 (Attention Deficit-Hyperactivity Disorder)（證據等級 L5）。原適應症：帕金森氏症候群"
---

# Trihexyphenidyl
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

## Trihexyphenidyl：從帕金森氏症候群到注意力不足過動症
{: .text-alpha }

## 一句話總結

Trihexyphenidyl（苯海索，台灣商品名如阿丹、瑞丹、顫立靜）是中樞型抗膽鹼藥物，原本用於帕金森氏症候群的治療。
TxGNN 模型預測它可能對**注意力不足過動症 (Attention Deficit-Hyperactivity Disorder, ADHD)** 有效，
但目前**沒有臨床試驗**，僅有 **1 篇**間接相關的文獻（抽動症合併肌張力不全的病例系列），證據非常有限。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 帕金森氏症候群 |
| 預測新適應症 | 注意力不足過動症 (Attention Deficit-Hyperactivity Disorder) |
| TxGNN 預測分數 | 0.9992 |
| 證據等級 | L5（僅有模型預測；唯一文獻為間接相關的病例系列） |
| 台灣上市 | 上市中（有效許可證 12 張／共 35 張） |
| 許可證數 | 35 張（有效單方 12／有效複方 0／已過期 2／已註銷 21） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Trihexyphenidyl 仿單（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Trihexyphenidyl Hydrochloride 為經取代之哌啶鹽，即 3-(1-piperidyl)- 1-phenylcyclohexyl-1-propanol hydrochloride，對副交感神經系統具有直接抑制作用。其亦對平滑肌具有鬆弛作用；此作用既直接作用於肌肉組織本身，亦經由對副交感神經系統的抑制作用而間接產生。」英文原文："Trihexyphenidyl Hydrochloride is the substituted piperidine salt, 3-(1-piperidyl)- 1-phenylcyclohexyl-1-propanol hydrochloride, which exerts a direct inhibitory effect upon the parasympathetic nervous system. It also has a relaxing effect on smooth musculature; exerted both directly upon the muscle tissue itself and indirectly through an inhibitory effect upon the parasympathetic nervous system."（[DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60ef86c-b8b6-4530-baaf-d4671ce961af)，版本日期 2026-07-23；查閱日期 2026-11-19）。根據已知資訊，Trihexyphenidyl 是中樞型毒蕈鹼 M1 受體拮抗劑，可調節紋狀體內膽鹼與多巴胺系統的平衡，這是它在帕金森氏症候群中緩解顫抖與僵直的基礎。

從機轉上推論，膽鹼與多巴胺的平衡失調，可能與過動以及抽動、肌張力不全等動作症狀共病有關，這是此預測唯一較合理的連結。不過，目前沒有任何直接在 ADHD 患者中的證據。

需要特別注意的是，抗膽鹼藥物一般與認知功能受損、注意力下降有關，這與 ADHD 的治療目標可能相反。因此這個預測應視為待驗證的研究假說，而非可直接應用的方向。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [21506147](https://pubmed.ncbi.nlm.nih.gov/21506147/) | 2011 | 病例系列 | Movement Disorders | 報告原發性抽動症合併持續性肌張力不全的臨床特徵與盛行率；並非直接研究 ADHD 或本藥療效，僅為間接相關 |

---

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Trihexyphenidyl 的不重複許可證共 **35 張**：有效單方 12 張、有效複方 0 張、已過期 2 張（未註銷但有效日期早於資料集日期）、已註銷 21 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（12 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第031036號 | 亞典內用液（耑和費定） | 內服液劑 | 恆信藥品有限公司 | 2028/08/30 | 帕金森氏症候群 |
| 衛署藥製字第035355號 | "瑪科隆"帕金鎮錠５毫克（耑和費定) | 錠劑 | 盛雲藥品股份有限公司 | 2027/06/13 | 帕金森氏症候群。 |
| 衛署藥製字第035794號 | "約克"亞坦錠 | 錠劑 | 約克製藥股份有限公司 | 2027/10/13 | 帕金森氏症侯群。 |
| 衛署藥製字第035966號 | 帕律丹錠５公絲（耑和費定） | 錠劑 | 中國化學製藥股份有限公司新豐工廠 | 2027/12/08 | 帕金森氏症侯群。 |
| 衛署藥製字第035967號 | 帕律丹錠２公絲（耑和費定） | 錠劑 | 中國化學製藥股份有限公司新豐工廠 | 2027/12/08 | 帕金森氏症候群。 |
| 衛署藥製字第037712號 | "瑪科隆"帕金鎮錠２毫克（耑和費定） | 錠劑 | 盛雲藥品股份有限公司 | 2029/06/29 | 帕金森氏症候群． |
| 衛署藥製字第038846號 | 班若舒錠２毫克（耑和費定） | 錠劑 | 利達製藥股份有限公司 | 2030/05/15 | 帕金森氏症候群 |
| 衛署藥製字第038847號 | "利達"班若舒錠５毫克（耑和費定） | 錠劑 | 利達製藥股份有限公司 | 2030/05/15 | 帕金森氏症候群 |
| 衛署藥製字第039597號 | "瑞士"瑞丹錠２毫克（耑和費定） | 錠劑 | 瑞士藥廠股份有限公司 | 2030/12/04 | 帕金森氏症候群 |
| 衛署藥製字第040977號 | 瑞丹錠５公絲（耑和費定） | 錠劑 | 瑞士藥廠股份有限公司 | 2027/03/21 | 帕金森氏症候群。 |
| 衛署藥製字第042142號 | 雅丹甜酏０．４公絲/公撮（鹽酸三氟苯塞井）〝汎生〞 | 內服液劑 | 臺灣汎生製藥廠股份有限公司 | 2028/04/16 | 帕金森氏症候群。 |
| 衛部藥輸字第027669號 | 鹽酸三己苯尼迪 | （粉） | 新雙隆生技股份有限公司 | 2029/05/20 | 副交感神經抑制藥 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（2 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛署藥輸字第010249號</td><td>顫立靜錠２公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2003/06/15</td></tr><tr><td>衛署藥輸字第010250號</td><td>顫立靜錠５公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2003/06/15</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（21 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥製字第003944號</td><td>阿丹片５公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2020/08/18</td></tr><tr><td>內衛藥製字第003947號</td><td>阿丹錠２毫克</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2020/08/18</td></tr><tr><td>內衛藥輸字第002840號</td><td>阿丹粉</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>1985/12/02</td></tr><tr><td>內衛藥輸字第007665號</td><td>都利片</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>1986/06/20</td></tr><tr><td>衛署藥製字第009006號</td><td>阿丹適時膠囊５公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)、TRIHEXYP…</td><td>1995/07/11</td></tr><tr><td>衛署藥製字第031451號</td><td>"強生"苯赫索錠５毫克（耑和費定）</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2026/09/07</td></tr><tr><td>衛署藥輸字第001390號</td><td>阿丹鹽酸鹽</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>1993/06/19</td></tr><tr><td>衛署藥輸字第001394號</td><td>著衣阿丹鹽酸鹽</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>1993/06/19</td></tr><tr><td>衛署藥輸字第005399號</td><td>巴金寧斯錠</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第005693號</td><td>撲顫錠２公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第005694號</td><td>撲顫錠５公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第007000號</td><td>驅爾痙錠５公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第007396號</td><td>驅爾痙錠２公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第010559號</td><td>保能康錠２公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>1999/10/15</td></tr><tr><td>衛署藥輸字第011641號</td><td>鹽酸苯環比醇粉劑〝阿奇馬斯〞</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2013/12/16</td></tr><tr><td>衛署藥輸字第014406號</td><td>阿丹</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>1994/03/14</td></tr><tr><td>衛署藥輸字第019506號</td><td>寶爾惠舒錠５公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2000/09/04</td></tr><tr><td>衛署藥輸字第019592號</td><td>鹽酸苯環比醇</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第021049號</td><td>阿丹錠５公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第021050號</td><td>阿丹錠２公絲</td><td>TRIHEXYPHENIDYL HCL (EQ TO BENZHEXOL HYDROCHLORIDE)</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第025969號</td><td>鹽酸三己苯尼迪</td><td>Trihexyphenidyl Hydrochloride.</td><td>2019/03/13</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-trihexyphenidyl-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Trihexyphenidyl 的資料共有 35 張許可證，其中現行有效 12 張、已註銷 21 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 9 |
| 劑型 | 內服液劑 | 2 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 盛雲藥品股份有限公司 | 2 |
| 許可證持有藥商 | 中國化學製藥股份有限公司新豐工廠 | 2 |
| 許可證持有藥商 | 利達製藥股份有限公司 | 2 |
| 許可證持有藥商 | 瑞士藥廠股份有限公司 | 2 |
| 許可證持有藥商 | 恆信藥品有限公司 | 1 |
| 許可證持有藥商 | 其餘 3 種 | 3 |
| 單複方 | 單方 | 12 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 12 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-trihexyphenidyl-1 -->

## 安全性考量

- **藥物交互作用**：共收錄 107 筆交互作用，以下為主要項目：
  - **嚴重 (Major)**：Potassium citrate、Potassium chloride
  - **中度 (Moderate)**：Hyoscyamine、Atropine、Scopolamine、Glycopyrronium、Dicyclomine、Trospium、Propantheline、Methscopolamine、Mepenzolate（其他抗膽鹼藥物，作用疊加）；Morphine、Loperamide、Eluxadoline（鴉片類相關）；Metoclopramide、Prucalopride、Pramlintide（腸胃蠕動相關）；Dronabinol、Nabilone；Magnesium hydroxide
- **知識圖譜標示的疾病禁忌（非仿單內容，僅供參考）**：
  - 眼部：開角型青光眼、閉鎖角型青光眼
  - 泌尿：良性前列腺肥大
  - 消化道：胃潰瘍、潰瘍性結腸炎、發炎性腸道疾病、困難梭狀芽孢桿菌結腸炎、壞死性腸炎、麻痺性腸阻塞、賁門失弛緩症、巨食道症、食道裂孔疝
  - 神經肌肉：重症肌無力、神經肌肉接合部疾病
  - 心血管：高血壓、低血壓、冠狀動脈疾病、心臟傳導疾病、心因性猝死
  - 其他：慢性阻塞性肺病、腎臟疾病、肝臟疾病、膽囊疾病

完整的警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有臨床試驗，唯一文獻僅間接相關，證據等級為 L5。
- 抗膽鹼藥物可能損害注意力與認知，與 ADHD 治療目標方向相反，安全性疑慮大。

**若要推進需要：**
- 取得 Trihexyphenidyl 的作用機轉資料，釐清與 ADHD 神經迴路的關聯
- 前臨床或小規模探索性研究，驗證在過動或抽動共病族群的效果
- 評估認知與注意力的不良影響，以及兒童族群的安全性
- 在目前候選預測中，PLA2G6 相關神經退化症（可能緩解肌張力不全與類帕金森症狀，為 L4）與本藥原適應症機轉較為接近，可優先評估

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: trihexyphenidyl hydrochloride prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=b60ef86c-b8b6-4530-baaf-d4671ce961af) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 12 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

