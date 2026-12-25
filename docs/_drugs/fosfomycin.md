---
layout: default
title: Fosfomycin
parent: 僅模型預測 (L5)
nav_order: 118
evidence_level: L5
indication_count: 8
monitor_inn: "Fosfomycin"
predicted_indications: ["uterine inflammatory disease", "xanthogranulomatous pyelonephritis", "epiglottitis", "urogenital tuberculosis", "laryngitis", "polyclonal hyperviscosity syndrome", "hyperamylasemia", "pyelitis"]
last_modified_at: 2026-11-20
description: "Fosfomycin：預測新適應症為子宮發炎性疾病 (Uterine Inflammatory Disease)（證據等級 L5）。原適應症：抗菌劑"
---

# Fosfomycin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Fosfomycin：從泌尿道與全身性細菌感染到子宮發炎性疾病
{: .text-alpha }

## 一句話總結

Fosfomycin（膦絲菌素／福斯黴素）是抑制細菌細胞壁合成的抗生素，原本用於膀胱炎、泌尿道感染及多種敏感菌所致的全身性感染。
TxGNN 模型預測排名第一的新適應症為**子宮發炎性疾病 (Uterine Inflammatory Disease)**，目前有 **2 個臨床試驗**（皆為一般性藥動學研究）和 **1 篇文獻**（主題為膀胱炎），皆非直接研究此疾病，證據薄弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 抗菌劑（台灣單方有效許可證之核准文字；另有單方許可證載明成年女性及青少女急性非複雜性膀胱炎，及成年男性經直腸前列腺切片檢查之預防性抗生素） |
| 預測新適應症 | 子宮發炎性疾病 (Uterine Inflammatory Disease) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5（所列試驗與文獻均未直接研究子宮發炎性疾病） |
| 台灣上市 | 上市中（有效許可證 9 張／共 20 張） |
| 許可證數 | 20 張（有效單方 9／有效複方 0／已註銷 11） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fosfomycin 仿單（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「CONTEPO 為一種抗菌藥物。[…] Fosfomycin 為一種環氧化物類抗菌藥物，藉由共價結合並抑制磷酸烯醇丙酮酸轉移酶 (MurA)，從而阻斷肽聚糖的合成，以破壞細菌細胞壁合成。Fosfomycin 對腸桿菌目 (Enterobacterales) 具殺菌作用。」英文原文："CONTEPO is an antibacterial drug. […] Fosfomycin is an epoxide antibacterial drug that disrupts bacterial cell wall synthesis by covalently binding and inhibiting phosphoenolpyruvate transferase (MurA), thereby blocking the synthesis of peptidoglycan. Fosfomycin is bactericidal against Enterobacterales."（[DailyMed: Contepo (fosfomycin disodium) prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=855574f2-39f8-43bc-a3d2-79dbb578cb94)，版本日期 2025-11-04；查閱日期 2026-11-19）。根據已知的藥理特性，Fosfomycin 抑制細菌 MurA 酶（UDP-N-乙醯葡萄糖胺烯醇丙酮酸轉移酶），阻斷肽聚醣前驅物合成，具殺菌作用，且在尿液中濃度高。

子宮發炎性疾病若屬細菌性（如骨盆腔或子宮內感染），理論上可由廣譜殺菌抗生素治療，這是模型預測的可能依據。但現有資料中，與此預測連結的唯一文獻討論的是 dienogest 相關膀胱炎，並非子宮發炎，也未評估 Fosfomycin 用於子宮疾病。兩個臨床試驗是兒童藥動學研究，與此疾病無關。因此這項預測目前僅屬模型推論。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT01431326](https://clinicaltrials.gov/study/NCT01431326) | N/A | 完成 | 3520 | 兒童標準照護下使用「研究不足藥物」的藥動學研究；非針對子宮發炎，僅提供一般暴露與安全性背景 |
| [NCT04278404](https://clinicaltrials.gov/study/NCT04278404) | N/A | 招募中 | 5000 | 兒童及年輕成人研究不足藥物的藥動學、藥效學與安全性研究；非疾病特異性 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [35653789](https://pubmed.ncbi.nlm.nih.gov/35653789/) | 2022 | 世代研究 | Journal of Obstetrics and Gynaecology | 子宮內膜異位症女性術後使用 dienogest 相關膀胱炎的症狀與菌尿程度；主題為膀胱炎，非 Fosfomycin 治療子宮發炎 |

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Fosfomycin 的不重複許可證共 **20 張**：有效單方 9 張、有效複方 0 張、已註銷 11 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（9 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第029724號 | 福斯黴素注射劑 | 注射劑 | 意欣國際有限公司 | 2028/05/28 | 不適合其他抗生素單獨治療之感染症，包括複雜性泌尿道感染、感染性心內膜炎、骨及關節感染、院內型肺炎 (含呼吸器相關肺炎)、複雜性皮膚及軟組織感染、細菌性腦膜炎、複雜性腹腔內感染，以及… |
| 衛署藥製字第035049號 | 優福乾粉注射劑（弗斯黴素） | 乾粉注射劑 | 達富康國際有限公司 | 2027/03/27 | 不適合其他抗生素單獨治療之感染症，包括複雜性泌尿道感染、感染性心內膜炎、骨及關節感染、院內型肺炎(含呼吸器相關肺炎)、複雜性皮膚及軟組織感染、細菌性腦膜炎、複雜性腹腔內感染，以及其… |
| 衛署藥製字第038962號 | "優良"優弗斯黴素靜脈注射劑（弗斯黴素） | 乾粉注射劑 | 優良化學製藥股份有限公司 | 2030/06/20 | 不適合其他抗生素單獨治療之感染症，包括複雜性泌尿道感染、感染性⼼內膜炎、骨及關節感染、院內型肺炎(含呼吸器相關肺炎)、複雜性⽪膚及軟組織感染、細菌性腦膜炎、複雜性腹腔內感染，以及其… |
| 衛署藥製字第039689號 | "永信"復司黴素注射劑（弗斯黴素） | 乾粉注射劑 | 永信藥品工業股份有限公司 | 2031/01/08 | 不適合其他抗生素單獨治療之感染症，包括複雜性泌尿道感染、感染性心內膜炎、骨及關節感染、院內型肺炎(含呼吸器相關肺炎)、複雜性皮膚及軟組織感染、細菌性腦膜炎、複雜性腹腔內感染，以及其… |
| 衛署藥製字第057875號 | 復幸黴素注射劑 | 乾粉注射劑 | 永甲興業股份有限公司 | 2028/03/25 | 不適合其他抗生素單獨治療之感染症，包括複雜性泌尿道感染、感染性心內膜炎、骨及關節感染、院內型肺炎（含呼吸器相關肺炎）、複雜性皮膚及軟組織感染、細菌性腦膜炎、複雜性腹腔內感染，以及其… |
| 衛署藥輸字第020462號 | 弗司福徽素 | （粉） | 偉淳企業股份有限公司 | 2029/05/24 | 綠膿菌、變形菌、沙雷氏菌、葡萄球菌、大腸桿菌等具有感受性細菌引起之下列感染症（敗血症、支氣管炎、細支氣管炎、支氣管擴張症、肺炎、肺化膿症、膿胸、腹膜炎、腎盂炎、膀胱炎） |
| 衛署藥輸字第023974號 | "贊邦" 梅樂黴素顆粒劑 | 顆粒劑 | 幸生實業股份有限公司 | 2029/05/10 | 成年女性及青少女之急性非複雜性膀胱炎、成年男性接受經直腸前列腺切片檢查之預防性抗生素。 |
| 衛部藥陸輸字第001032號 | 膦絲菌素叔丁三醇胺鹽 | （粉） | 恒亞貿易股份有限公司 | 2031/11/26 | 抗菌劑。 |
| 衛部藥陸輸字第001113號 | 弗司弗黴素鈉鹽 | （粉） | 達富康國際有限公司 | 2028/07/18 | 抗生素 |

<details><summary><strong>已註銷</strong>（11 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第028158號</td><td>景福黴素注射劑５００公絲（弗斯黴素）</td><td>FOSFOMYCIN (SODIUM)</td><td>2009/07/22</td></tr><tr><td>衛署藥製字第035289號</td><td>復西黴素乾粉注射劑（弗斯黴素）〝永豐〞</td><td>FOSFOMYCIN (SODIUM)</td><td>2017/06/02</td></tr><tr><td>衛署藥製字第037512號</td><td>褔活新注射劑（弗斯黴素）</td><td>FOSFOMYCIN SODIUM、FOSFOMYCIN SODIUM、FOSFOMYCIN SODIUM</td><td>2017/02/09</td></tr><tr><td>衛署藥製字第039347號</td><td>杏穫徽素注射劑０．５公克（弗斯徽素）</td><td>FOSFOMYCIN (SODIUM)</td><td>2016/09/07</td></tr><tr><td>衛署藥輸字第011537號</td><td>好順黴素注射劑２公克</td><td>FOSFOMYCIN (SODIUM)</td><td>1996/02/26</td></tr><tr><td>衛署藥輸字第012510號</td><td>好順黴素注射劑１公克　〝明治〞</td><td>FOSFOMYCIN (SODIUM)</td><td>2013/12/31</td></tr><tr><td>衛署藥輸字第015825號</td><td>弗斯黴素</td><td>FOSFOMYCIN (SODIUM)</td><td>2000/10/20</td></tr><tr><td>衛署藥輸字第016472號</td><td>弗斯黴素注射劑１０００公絲</td><td>FOSFOMYCIN (SODIUM)</td><td>1994/03/11</td></tr><tr><td>衛署藥輸字第018999號</td><td>弗斯黴素</td><td>FOSFOMYCIN SODIUM (FOR PARENTERAL USE)</td><td>1999/09/28</td></tr><tr><td>衛署藥輸字第020000號</td><td>榮蒙黴素散劑</td><td>FOSFOMYCIN</td><td>1994/06/28</td></tr><tr><td>衛署藥輸字第020397號</td><td>榮蒙黴素散劑</td><td>FOSFOMYCIN</td><td>2010/08/16</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-fosfomycin-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Fosfomycin 的資料共有 20 張許可證，其中現行有效 9 張、已註銷 11 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 乾粉注射劑 | 4 |
| 劑型 | （粉） | 3 |
| 劑型 | 注射劑 | 1 |
| 劑型 | 顆粒劑 | 1 |
| 許可證持有藥商 | 達富康國際有限公司 | 2 |
| 許可證持有藥商 | 意欣國際有限公司 | 1 |
| 許可證持有藥商 | 優良化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 永信藥品工業股份有限公司 | 1 |
| 許可證持有藥商 | 永甲興業股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 3 種 | 3 |
| 單複方 | 單方 | 9 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 9 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-fosfomycin-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（非仿單文字）：腎臟疾病、輸尿管積膿、困難梭菌結腸炎、周產期壞死性腸炎。
- **藥物交互作用**（共 3 項）：
  - Balsalazide：中等
  - Picosulfuric acid：中等
  - Metoclopramide：輕微

其他安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
子宮發炎性疾病雖有合理的抗菌機轉推論，但所列研究均未直接探討此疾病，證據僅為模型預測（L5），且缺乏針對此用途的安全性評估。

**若要推進需要：**
- 取得 DrugBank 作用機轉資料並釐清子宮發炎的病原菌與 Fosfomycin 的感受性
- 評估 Fosfomycin 在子宮／骨盆腔組織的穿透性與藥動學
- 搜尋或設計直接針對子宮發炎性疾病（如子宮內膜炎、骨盆腔炎）的臨床研究
- 依腎功能、鈉負荷（靜脈劑型）及上述 3 項交互作用制定安全性監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Contepo (fosfomycin disodium) prescribing information, Meitheal Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=855574f2-39f8-43bc-a3d2-79dbb578cb94) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 9 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

