---
layout: default
title: Tyrosine
parent: 僅模型預測 (L5)
nav_order: 294
evidence_level: L5
indication_count: 10
monitor_inn: "Tyrosine"
predicted_indications: ["cauda equina syndrome", "obsolete neurogenic bladder (disease)", "angle-closure glaucoma", "hyperthyroidism", "postural orthostatic tachycardia syndrome", "hyperthyroxinemia", "resistance to thyroid hormone due to a mutation in thyroid hormone receptor beta", "aqueous misdirection", "traumatic glaucoma", "neovascular glaucoma"]
last_modified_at: 2026-10-29
description: "Tyrosine：預測新適應症為馬尾症候群 (Cauda Equina Syndrome)（證據等級 L5）。原適應症：氨基酸補給劑、營養劑（胺基酸）"
---

# Tyrosine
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

## Tyrosine：從酪胺酸補給與血液腫瘤適應症到 Cauda Equina Syndrome（馬尾症候群）
{: .text-alpha }

## 一句話總結

Tyrosine（酪胺酸）是人體的胺基酸，在台灣許可證中同時涵蓋胺基酸營養劑與數種酪胺酸激酶抑制劑（TKI）產品。
TxGNN 模型預測它可能對**馬尾症候群 (Cauda Equina Syndrome)** 有效，但目前**沒有臨床試驗**，也**沒有文獻**支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 氨基酸補給劑、營養劑（胺基酸）（取自台灣單一成分許可證中現行有效者；有效證另有 TKI 類產品的血液腫瘤適應症，其藥理與酪胺酸營養劑不同） |
| 預測新適應症 | 馬尾症候群 (Cauda Equina Syndrome) |
| TxGNN 預測分數 | 0.9977 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 37 張／共 174 張） |
| 許可證數 | 174 張（有效單方 0／有效複方 37／已過期 1／已註銷 136） |
| 建議決策 | Hold |

> 備註：現行有效的單一成分許可證，其核准適應症文字皆為 TKI 類產品（慢性骨髓性白血病、急性淋巴性白血病、被套細胞淋巴瘤等）。本國仍有有效許可證（張數見「許可證數」列），藥品仍在市場上流通。以上「原適應症」為依據資料彙整所得的營養劑用途，請讀者留意這個資料對應上的混雜。

<!-- review:begin tyrosine-stale-license-count-2026-11-25 -->

> **查核更正（2026-11-25）**：原寫「本國許可證共 174 張，其中 38 張仍有效，藥品仍在市場上流通。」。原句的有效張數是舊資料集的數字，改成不寫死張數；目前張數見「許可證數」列。依據：[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end tyrosine-stale-license-count-2026-11-25 -->

## 為什麼這個預測合理？

目前缺乏詳細的作用機轉資料。酪胺酸是兒茶酚胺（多巴胺、正腎上腺素等）的前驅物，也是甲狀腺激素合成的原料，但沒有任何已知機轉能把它與馬尾症候群連結。

馬尾症候群是脊椎神經根受壓迫所造成的神經外科急症，治療核心是手術減壓，而非補充營養或藥物。因此這項預測的分數來自 TxGNN 模型（深度學習），可能反映的是模型從相關疾病之間學到的相似性，並非生物學證據，缺少機轉上或臨床上的合理依據。

此外，資料中另有幾個排名較後的預測（如甲狀腺機能亢進、高甲狀腺素血症），機轉上反而可能對病情不利，因為酪胺酸是甲狀腺激素的結構基礎。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-tyrosine-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Tyrosine 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT07698457](https://clinicaltrials.gov/study/NCT07698457) | Clinical Benefit of 18F-FET in Glioma. | Phase 3 | Not Yet Recruiting | 36 | Linkou Chang Gung Memorial Hospital · Keelung Chang Gung Memorial Hospital · Chiayi Chang Gung Memorial Hospital 等 1 家 | 2027-02-01 – 2028-01-31 |
| [NCT05497453](https://clinicaltrials.gov/study/NCT05497453) | A Phase 1/2 Study to Evaluate OTX-2002 in Patients with Hepatocellular Carcinoma and Other Solid Tumor Types Known for Association with the MYC Oncoge… | Phase 1/2 | Terminated | 24 | National Cheng Kung University Hospital · National Taiwan University Hospital | 2022-08-19 – 2024-11-21 |
| [NCT04204174](https://clinicaltrials.gov/study/NCT04204174) | Identification of P-cresyl Sulfate Producer Phenotype by Oral Tyrosine Challenge Test: Interactions Among Diet, Gut Microbiota, and Host Genome | N/A | Unknown | 80 | Taipei Tzu Chi Hospital | 2019-12-16 – 2020-02-28 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 3 筆，表上列出 3 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-tyrosine-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Tyrosine 的不重複許可證共 **174 張**：有效單方 0 張、有效複方 37 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 136 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

<details><summary><strong>有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）</strong>（37 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>劑型</th><th>核准適應症</th></tr></thead><tbody><tr><td>內衛藥製字第011832號</td><td>維他新多命膠囊</td><td>CYSTINE L-、L-PHENYLALANINE、THIAMINE (VITAMIN B1)、CYANOCOBALA…</td><td>膠囊劑</td><td>維他命缺乏症、營養補給、體力恢復、貧血、神經炎、病後促進復元、夜盲症</td></tr><tr><td>衛署藥製字第011723號</td><td>"信東" 胺美樂瑞注射液</td><td>L-VALINE、L-THREONINE、L-ALANINE、L-TRYPTOPHAN、XYLITOL、L-ISOLEU…</td><td>注射劑</td><td>手術前後之營養補給、不能經口之補給營養及水分時</td></tr><tr><td>衛署藥製字第019962號</td><td>"台裕 "綜胺酸五碳糖注射液</td><td>ARGININE HCL L-、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCO…</td><td>注射劑</td><td>糖尿病患者或手術後糖利用障害需補充胺基酸及水份者經口服不能攝取營養及水份或手術前後營養補給</td></tr><tr><td>衛署藥製字第021883號</td><td>"信東" 胺美樂舒注射液</td><td>L-PHENYLALANINE、HISTIDINE L- HCL (EQ TO L-HISTIDINE HYDROCHL…</td><td>注射劑</td><td>不能攝取適當食物之患者補助治療劑、蛋白質之消化吸收機能及合成利用障礙、嚴重創傷、火傷、骨折時蛋白質之補給、蛋白攝取減少之營養失調症</td></tr><tr><td>衛署藥製字第024029號</td><td>"中國化學" 蒙利安命賜源注射液</td><td>L-ARGININE、LYSINE ACETATE、L-VALINE、L-ISOLEUCINE、L-THREONINE、…</td><td>注射劑</td><td>不能攝取適當食物之患者之補助治療劑、蛋白質消化吸收障礙及其合成利用障礙、嚴重創傷、火傷、骨折時蛋白質之補給、蛋白質攝取減少之營養失調症</td></tr><tr><td>衛署藥製字第025507號</td><td>胺美樂點滴注射液</td><td>L-METHIONINE、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOL…</td><td>注射劑</td><td>蛋白質、電解質及水分的補給</td></tr><tr><td>衛署藥製字第029276號</td><td>富安命注射液</td><td>L-TYROSINE、L-THREONINE、L-PHENYLALANINE、L-VALINE、L-ARGININE、L…</td><td>注射劑</td><td>肝昏迷時氨基酸之補給</td></tr><tr><td>衛署藥製字第029417號</td><td>"濟生"達爾安命益注射液</td><td>L-TRYPTOPHAN、L-ALANINE、L-VALINE、L-ISOLEUCINE、SODIUM BISULFIT…</td><td>注射劑</td><td>蛋白質、電解質及水份之補給</td></tr><tr><td>衛署藥製字第029719號</td><td>礦安命注射液８．５％</td><td>L-PROLINE、L-TRYPTOPHAN、L-ALANINE、SODIUM ACETATE TRIHYDRATE (…</td><td>注射劑</td><td>不能攝取適當食物之患者之補助治療劑、蛋白質消化吸收障礙及合成利用障礙、手術前後嚴重創傷、火傷、骨折時蛋白質之補給、蛋白質攝取減少之營養失調症</td></tr><tr><td>衛署藥製字第031743號</td><td>安命生膠囊</td><td>THREONINE、GLUTAMIC ACID、METHIONINE DL-、ISOLEUCINE、ARGININE、V…</td><td>膠囊劑</td><td>營養補給</td></tr><tr><td>衛署藥製字第032498號</td><td>安命多－恩注射液</td><td>L-PHENYLALANINE、L-THREONINE、HISTIDINE L- HCL MONOHYDRATE、L-T…</td><td>注射劑</td><td>蛋白質消化吸收障礙及其合成利用障礙、其他各種營養補給低蛋白血症</td></tr><tr><td>衛署藥製字第034067號</td><td>固力醣胺注射液</td><td>ARGININE HCL L-、LYSINE L- HCL ( EQ TO L-LYSINE HCL)、L-METHIO…</td><td>注射劑</td><td>手術前後的營養補給，不能經口攝取營養及水分的補給。</td></tr><tr><td>衛署藥製字第039687號</td><td>"南光" 立得命注射液５％</td><td>L-TYROSINE、CYSTINE L-、L-THREONINE、GLUTAMIC ACID L-、HISTIDINE…</td><td>注射劑</td><td>手術前後之營養補給、低蛋白血症、消化道潰瘍、營養障礙之補給</td></tr><tr><td>衛署藥製字第042607號</td><td>保生安命注射液６％</td><td>N-ACETYL TYROSINE L-、L-TYROSINE、L-ARGININE、L-ISOLEUCINE、L-VA…</td><td>注射劑</td><td>用於嬰幼兒及早產兒之全靜脈營養注射、包括中央或周邊之給與、亦適用於不能攝取適當食物之患者之補助治療劑、蛋白質之消化吸收機能及合成利用障礙、嚴重創傷、火傷、骨折時蛋白質之補給、蛋白質…</td></tr><tr><td>衛署藥製字第045035號</td><td>"南光" 優安命注射液 3%</td><td>L-THREONINE、CYSTINE L-、GLUTAMIC ACID L-、L-PHENYLALANINE、L-TY…</td><td>注射劑</td><td>手術前後之營養補給、低蛋白血症、消化道潰瘍、營養障礙之補給。</td></tr><tr><td>衛署藥製字第045310號</td><td>"台灣大塚" 安命保寧注射液 10% W/V</td><td>L-THREONINE、L-PHENYLALANINE、L-TYROSINE、L-ARGININE、L-VALINE、L…</td><td>注射劑</td><td>低蛋白血症、低營養狀態、手術前後等的氨基酸補給。</td></tr><tr><td>衛署藥製字第049060號</td><td>愛普命膜衣錠</td><td>ALPHA-KETOLEUCINE CALCIUM SALT、L-HISTIDINE、L-LYSINE ACETATE、…</td><td>膜衣錠</td><td>慢性腎不全時氨基酸之補給。</td></tr><tr><td>衛署藥輸字第018273號</td><td>吉多利錠</td><td>L-LYSINE ACETATE、CALCIUM-4-METHYL-2-OXO-VALERATE、L-HISTIDINE…</td><td>膜衣錠</td><td>慢性腎不全時氨基酸之補給</td></tr><tr><td>衛署藥輸字第023218號</td><td>〝百特〞克里密絲輸注液　（N17G35E）</td><td>SODIUM CHLORIDE、L-TYROSINE、L-PHENYLALANINE、L-ARGININE、L-VALI…</td><td>注射劑</td><td>用於非經腸道營養，當腸無法吸收或吸收不良，經判斷為不可經腸道營養時使用。</td></tr><tr><td>衛署藥輸字第023224號</td><td>"百特" 克里密絲輸注液　（Ｎ９Ｇ１５Ｅ）</td><td>L-PHENYLALANINE、SODIUM CHLORIDE、L-TYROSINE、L-ARGININE、L-THRE…</td><td>注射劑</td><td>用於非經腸道營養，當腸無法吸收或吸收不良，經判斷為不可經腸道營養時使用。</td></tr><tr><td>衛署藥輸字第024180號</td><td>安敏芬5%輸注液</td><td>L-ISOLEUCINE、L-ALANINE、L-TRYPTOPHAN、L-ARGININE、PHENYLALANINE…</td><td>注射劑</td><td>腸外營養補充劑。</td></tr><tr><td>衛署藥輸字第024270號</td><td>"百特" 歐諾美N7-1000E輸注乳液</td><td>LYSINE L-、L-METHIONINE、L-SERINE、MAGNESIUM CHLORIDE HEXAHYDRA…</td><td>注射劑</td><td>適用於成人及二歲以上孩童在無法或因有禁忌症而不適宜進食或使用口服腸道營養劑時之靜脈營養。</td></tr><tr><td>衛署藥輸字第024679號</td><td>“百特”歐諾美 N4-550E 輸注乳液</td><td>L-GLYCINE、L-LEUCINE、REFINE SOYA + OLIVE OIL、L-HISTIDINE、SODI…</td><td>注射劑</td><td>適於成人及二歲以上孩童在無法或因有禁忌症而不適宜進食或使用口服腸道營養劑時之靜脈營養。</td></tr><tr><td>衛署藥輸字第025150號</td><td>斯莫克必恩周邊靜脈輸注液</td><td>SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACETATE 3H2O )、GLUCO…</td><td>注射劑</td><td>靜脈營養輸注，適用於無法由口腔進食或經腸道獲取足夠營養，或禁止由口腔及腸道進食之成年患者及2歲以上兒童。</td></tr><tr><td>衛署藥輸字第025179號</td><td>必富力得注射液</td><td>LYSINE L- HCL ( EQ TO L-LYSINE HCL)、ACETYLCYSTEINE、L- GLUTAM…</td><td>注射劑</td><td>經口攝取不足、輕度的低蛋白血症、輕度的營養障礙、手術前後等狀態時的氨基酸、電解質、維生素B1及水分之營養補給。</td></tr><tr><td>衛署藥輸字第025203號</td><td>斯莫克必恩中心靜脈輸注液</td><td>VALINE、VALINE、MAGNESIUM SULFATE、MAGNESIUM SULFATE、THREONINE、…</td><td>注射劑</td><td>靜脈營養輸注，適用於無法由口腔進食或經腸道獲取足夠營養，或禁止由口腔及腸道進食之成年患者及2歲以上兒童。</td></tr><tr><td>衛部藥製字第058130號</td><td>嘉安命-胺5%輸注液</td><td>L-HISTIDINE HYDROCHLORIDE MONOHYDRATE、TAURINE (EQ TO 2-AMINO…</td><td>注射劑</td><td>腸外營養補充劑</td></tr><tr><td>衛部藥輸字第026388號</td><td>斯莫克必恩中心靜脈輸注液493毫升</td><td>L-ARGININE、ZINC SULPHATE HEPTAHYDRATE、CALCIUM CHLORIDE DEHYD…</td><td>注射劑</td><td>靜脈營養輸注，適用於無法由口腔進食或經腸道獲取足夠營養，或禁止由口腔及腸道進食之成年患者及2歲以上兒童。</td></tr><tr><td>衛部藥輸字第026393號</td><td>斯莫克必恩易福中心靜脈輸注液</td><td>TRIGLYCERIDES MEDIUM CHAIN、GLUCOSE MONOHYDRATE、FISH-OIL RICH…</td><td>注射劑</td><td>無法給予口服/腸道營養或口服/腸道營養不足或禁用時，適用於成人及2歲以上兒童病患的靜脈營養劑。</td></tr><tr><td>衛部藥輸字第027125號</td><td>安敏芬 15%輸注液</td><td>L-ALANINE、L-TRYPTOPHAN、L-ISOLEUCINE、L-THREONINE、L-ARGININE、L…</td><td>注射劑</td><td>腸外營養補充劑。</td></tr><tr><td>衛部藥輸字第027257號</td><td>氨補膜衣錠</td><td>CALCIUM-DL-2-HYDROXY-4-(METHYL-THIO)-BUTYRATE、L-TYROSINE、CAL…</td><td>膜衣錠</td><td>慢性腎不全時氨基酸之補給。</td></tr><tr><td>衛部藥輸字第027610號</td><td>新每康G13%E輸注乳液</td><td>L-PHENYLALANINE、TAURINE (EQ TO AMINOETHYL SULFONIC ACID )、L-…</td><td>注射液劑</td><td>適用於早產新生兒在無法、不足或因有禁忌症而不適宜進食或使用腸道營養劑時之靜脈營養。</td></tr><tr><td>衛部藥輸字第027611號</td><td>新每康G16%E輸注乳液</td><td>L-TYROSINE、L-ARGININE、L-VALINE、L-ISOLEUCINE、MAGNESIUM ACETAT…</td><td>注射液劑</td><td>適用於足月新生兒和2歲以下的兒童在無法、不足或因有禁忌症而不適宜進食或使用腸道營養劑時之靜脈營養。</td></tr><tr><td>衛部藥輸字第027612號</td><td>新每康G19%E輸注乳液</td><td>L-VALINE、L-TYROSINE、L-ARGININE、L-ISOLEUCINE、L-THREONINE、L-TR…</td><td>注射液劑</td><td>適用於2歲以上兒童和青少年在無法、不足或因有禁忌症而不適宜進食或使用腸道營養劑時之靜脈營養。</td></tr><tr><td>衛部藥輸字第028121號</td><td>"百特"歐立美N12E輸注乳液</td><td>GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、MAGNESIUM…</td><td>注射液劑</td><td>適用於成人及兩歲以上孩童在無法或因有禁忌症而不適宜進食或使用口服腸道營養劑時之靜脈營養。</td></tr><tr><td>衛部藥輸字第028122號</td><td>"百特"沛立美N4E輸注乳液</td><td>MAGNESIUM CHLORIDE (HEXAHYDRATE)、L-LEUCINE、GLUCOSE MONOHYDRA…</td><td>注射液劑</td><td>適用於成人及兩歲以上孩童在無法或因有禁忌症而不適宜進食或使用口服腸道營養劑時之靜脈營養。</td></tr><tr><td>衛部藥輸字第029001號</td><td>"百特"歐立美N9E輸注乳液</td><td>L-SERINE、L-ALANINE、L-TRYPTOPHAN、L-ISOLEUCINE、L-VALINE、CALCIU…</td><td>注射液劑</td><td>適用於成人及兩歲以上孩童在無法或因有禁忌症而不適宜進食或使用口服腸道營養劑時之靜脈營養。</td></tr></tbody></table></details>

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛部藥輸字第028197號</td><td>斯莫克必恩(升氮)中心靜脈輸注液</td><td>L-METHIONINE、SODIUM GLYCEROPHOSPHATE ANHYDROUS、ZINC SULFATE…</td><td>2026/11/22</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（136 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥製字第002049號</td><td>胺美樂糖衣片</td><td>L-METHIONINE、VITAMIN D、LYSINE L-、NIACINAMIDE (NICOTINAMIDE)、…</td><td>1988/07/19</td></tr><tr><td>內衛藥製字第007750號</td><td>胺美樂口服液</td><td>L-LEUCINE、L-ASPARTIC ACID、PYRIDOXINE HCL、RIBOFLAVIN (VIT B2)…</td><td>1988/07/19</td></tr><tr><td>內衛藥製字第013121號</td><td>安命生膠囊</td><td>SERINE、RIBOFLAVIN (VIT B2)、PHENYLALANINE、THIAMINE HYDROCHLOR…</td><td>1990/09/10</td></tr><tr><td>內衛藥製字第013180號</td><td>安命生糖漿</td><td>METHIONINE DL-、THREONINE、VALINE、ARGININE、ISOLEUCINE、GLUTAMIC…</td><td>1990/09/10</td></tr><tr><td>內衛藥輸字第000612號</td><td>扭立生ＳＡ注射液</td><td>ISOLEUCINE、GLUTAMIC ACID、ARGININE、THREONINE、ASPARTIC ACID、VA…</td><td>1992/03/16</td></tr><tr><td>內衛藥輸字第000944號</td><td>樂力新注射劑</td><td>CHYMOTRYPSIN、TYROSINE</td><td>1988/09/05</td></tr><tr><td>衛署藥製字第006572號</td><td>永安命舒注射液</td><td>GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、ARGININE H…</td><td>2023/10/02</td></tr><tr><td>衛署藥製字第016400號</td><td>能安命注射液</td><td>L-PHENYLALANINE、L-THREONINE、L-TYROSINE、L-ISOLEUCINE、L-VALINE…</td><td>1989/12/31</td></tr><tr><td>衛署藥製字第024557號</td><td>"壽元"西力安命注射液</td><td>XYLITOL、L-LEUCINE、LYSINE L- HCL ( EQ TO L-LYSINE HCL)、ASPART…</td><td>2023/07/21</td></tr><tr><td>衛署藥製字第029297號</td><td>泛安命注射液</td><td>L-LEUCINE、LYSINE L- (HCL)、HISTIDINE L- (HCL)、SODIUM ACETATE…</td><td>2013/10/03</td></tr><tr><td>衛署藥製字第029426號</td><td>能安命注射液</td><td>L-LEUCINE、ASPARTATE (SODIUM L-)、LYSINE HCL、XYLITOL、L-PROLINE…</td><td>1990/07/11</td></tr><tr><td>衛署藥製字第031755號</td><td>安命生糖漿</td><td>VALINE、ARGININE、ISOLEUCINE、THREONINE、GLUTAMIC ACID、METHIONIN…</td><td>2023/06/30</td></tr><tr><td>衛署藥製字第037714號</td><td>泰安命注射液１８％</td><td>GLUTAMIC ACID L-、L-THREONINE、L-TYROSINE、L-PHENYLALANINE、L-AR…</td><td>2013/10/03</td></tr><tr><td>衛署藥輸字第001612號</td><td>固力醣胺注射液</td><td>L-LEUCINE、LYSINE HCL、ASPARTATE SODIUM L-、XYLITOL、CYSTEINE L-…</td><td>1988/03/02</td></tr><tr><td>衛署藥輸字第003698號</td><td>保體安民注射液</td><td>XYLITOL、SODIUM HYDROXIDE、L-PROLINE、LYSINE HCL、L-ASPARTIC ACI…</td><td>1988/04/02</td></tr><tr><td>衛署藥輸字第004172號</td><td>"協和" Ｌ-酪氨酸</td><td>L-TYROSINE</td><td>2023/04/19</td></tr><tr><td>衛署藥輸字第005301號</td><td>保體安民濃氨基酸注射液</td><td>NITROGEN、ELECTROLYTE、L-LEUCINE、L-ASPARTIC ACID、L-PROLINE、L-S…</td><td>1988/03/16</td></tr><tr><td>衛署藥輸字第006340號</td><td>"味之素" 乾酪氨酸</td><td>L-TYROSINE</td><td>2025/04/22</td></tr><tr><td>衛署藥輸字第007503號</td><td>（左）酪氨酸</td><td>L-TYROSINE</td><td>1988/03/16</td></tr><tr><td>衛署藥輸字第008053號</td><td>德泰安命注射液</td><td>L-VALINE、ASPARTATE ZINC-BIS HYDROGEN DL-、L-ISOLEUCINE、L-ARGI…</td><td>1990/02/26</td></tr><tr><td>衛署藥輸字第008101號</td><td>安命諾補樂注射液１０％</td><td>GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、L-METHIONI…</td><td>1989/12/29</td></tr><tr><td>衛署藥輸字第008102號</td><td>安命諾補樂注射液５％</td><td>L-ISOLEUCINE、N-ACETYL TYROSINE L-、L-SERINE、MAGNESIUM ACETATE…</td><td>1989/12/29</td></tr><tr><td>衛署藥輸字第008103號</td><td>安命諾補樂注射液３％</td><td>L-ALANINE、L-TRYPTOPHAN、SODIUM ACETATE TRIHYDRATE (EQ TO SODI…</td><td>1991/09/05</td></tr><tr><td>衛署藥輸字第008362號</td><td>氨基酸電解質糖類點滴注射液</td><td>L-ARGININE、ASPARAGINE L- MONOHYDRATE (EQ TO ASPARAGINE H2O L…</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第008419號</td><td>興得民１３注射液（添加電解質）</td><td>L-ARGININE、L-ALANINE、L-TRYPTOPHAN、L-VALINE、L-ISOLEUCINE、MAGN…</td><td>1988/07/29</td></tr><tr><td>衛署藥輸字第008420號</td><td>興得民１７注射液（未加電解質）</td><td>L-PHENYLALANINE、L-THREONINE、L-TYROSINE、L-VALINE、L-ARGININE、L…</td><td>1988/07/29</td></tr><tr><td>衛署藥輸字第008425號</td><td>興得民９注射液（添加電解質）</td><td>LYSINE L- (HCL)、L-HISTIDINE、L-ALANINE、L-TRYPTOPHAN、L-PROLINE…</td><td>1988/07/29</td></tr><tr><td>衛署藥輸字第008431號</td><td>興得民９注射液（未加電解質）</td><td>LYSINE L- (HCL)、L-HISTIDINE、L-PROLINE、L-LEUCINE、L-TRYPTOPHAN…</td><td>1988/07/29</td></tr><tr><td>衛署藥輸字第008432號</td><td>興得民１７注射液（添加電解質）</td><td>L-THREONINE、L-TYROSINE、L-PHENYLALANINE、MAGNESIUM CHLORIDE、SO…</td><td>1988/07/29</td></tr><tr><td>衛署藥輸字第008477號</td><td>安美若胖得注射液２．５％</td><td>L-THREONINE、L-PHENYLALANINE、MAGNESIUM CHLORIDE、SORBITOL、SODI…</td><td>1997/11/22</td></tr><tr><td>衛署藥輸字第008479號</td><td>安美若胖得注射液</td><td>L-ALANINE、L-TRYPTOPHAN、L-SERINE、L-PROLINE、L-HISTIDINE、LYSINE…</td><td>1997/11/22</td></tr><tr><td>衛署藥輸字第008480號</td><td>諾你健注射液</td><td>SORBITOL、L-PHENYLALANINE、L-ARGININE、L-TYROSINE、GLUTAMIC ACID…</td><td>1997/11/22</td></tr><tr><td>衛署藥輸字第009068號</td><td>能使安寧注射液</td><td>L-ISOLEUCINE、L-ALANINE、L-TRYPTOPHAN、L-ARGININE、SODIUM HYDROS…</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第009868號</td><td>扭立生Ｅ注射液</td><td>HISTIDINE、METHIONINE、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO…</td><td>1992/03/16</td></tr><tr><td>衛署藥輸字第010147號</td><td>氨基樂酸注射液７％</td><td>POTASSIUM METABISULFITE、L-LEUCINE、L-PROLINE、L-HISTIDINE、L-ME…</td><td>1986/02/26</td></tr><tr><td>衛署藥輸字第010178號</td><td>合利胺基注射液</td><td>L-TYROSINE、L-PHENYLALANINE、HISTIDINE L- HCL (EQ TO L-HISTIDI…</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第010402號</td><td>舒補胺基注射液</td><td>L-THREONINE、GLUTAMIC ACID L-、L-TYROSINE、HISTIDINE L- HCL (EQ…</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第010729號</td><td>氨基樂酸注射液５％</td><td>L-PHENYLALANINE、L-THREONINE、L-ALANINE、L-TRYPTOPHAN、L-VALINE、…</td><td>2002/12/20</td></tr><tr><td>衛署藥輸字第010755號</td><td>氨基樂注射液</td><td>L-HISTIDINE、L-SERINE、L-PROLINE、L-LEUCINE、POTASSIUM ACETATE、D…</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第010919號</td><td>汝得利賜－Ｓ注射液５％</td><td>L-TYROSINE、GLUTAMIC ACID L-、SORBITOL D-、L-PHENYLALANINE、CYST…</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第010920號</td><td>１２％喜加力安命－愛克注射液</td><td>L-VALINE、L-TYROSINE、L-ISOLEUCINE、L-THREONINE、CYSTINE L-、GLUT…</td><td>1984/12/31</td></tr><tr><td>衛署藥輸字第010925號</td><td>３％喜加力安命－愛克注射液</td><td>HISTIDINE L- HCL (EQ TO L-HISTIDINE HYDROCHLORIDE)、CYSTINE L…</td><td>1984/12/31</td></tr><tr><td>衛署藥輸字第010936號</td><td>汝得利賜注射液１２％</td><td>L-ALANINE、L-TRYPTOPHAN、L-TYROSINE、L-VALINE、L-ISOLEUCINE、HIST…</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第011060號</td><td>氨基樂欣注射液５％</td><td>L-TYROSINE、L-ARGININE、L-VALINE、L-ISOLEUCINE、L-ALANINE、L-TRYP…</td><td>1988/06/08</td></tr><tr><td>衛署藥輸字第011061號</td><td>氨基樂欣注射液７％</td><td>L-THREONINE、L-PHENYLALANINE、L-ISOLEUCINE、L-VALINE、L-ARGININE…</td><td>1989/05/15</td></tr><tr><td>衛署藥輸字第011062號</td><td>氨基樂欣注射液１０％</td><td>GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、LYSINE L-…</td><td>2013/01/03</td></tr><tr><td>衛署藥輸字第011152號</td><td>喜加力安命注射液１２％</td><td>L-ALANINE、L-TRYPTOPHAN、L-PROLINE、L-ASPARTIC ACID、L-SERINE、LY…</td><td>2004/12/23</td></tr><tr><td>衛署藥輸字第011392號</td><td>多他命福注射液</td><td>SORBITOL、L-PHENYLALANINE、GLUTAMIC ACID L-、L-THREONINE、POTASS…</td><td>1990/01/16</td></tr><tr><td>衛署藥輸字第011399號</td><td>多他命足注射液</td><td>LYSINE L-、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、…</td><td>1990/01/09</td></tr><tr><td>衛署藥輸字第011503號</td><td>阿美諾愛克斯注射液</td><td>L-METHIONINE、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOL…</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第011515號</td><td>阿美諾注射液</td><td>L-SERINE、L-ISOLEUCINE、L-ALANINE、L-TRYPTOPHAN、L-VALINE、L-THRE…</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第011738號</td><td>速利清注射液</td><td>LEUCINE、PROLINE、CYSTINE、TYROSINE、LYSINE、SERINE、ALANINE、PHENY…</td><td>1988/05/04</td></tr><tr><td>衛署藥輸字第011867號</td><td>多他命丙注射液</td><td>L-PHENYLALANINE、L-THREONINE、GLUTAMIC ACID L-、POTASSIUM PHOSP…</td><td>1990/01/24</td></tr><tr><td>衛署藥輸字第011895號</td><td>愛樂定注射液</td><td>ARGININE L- (HCL)、L-LEUCINE、LYSINE L- (HCL)、L-HISTIDINE、SODI…</td><td>1988/01/18</td></tr><tr><td>衛署藥輸字第012002號</td><td>喜加力安命－愛克注射液１２％</td><td>L-VALINE、L-ISOLEUCINE、L-TRYPTOPHAN、L-ALANINE、L-TYROSINE、GLUT…</td><td>1988/04/11</td></tr><tr><td>衛署藥輸字第012004號</td><td>喜加力安命注射液１２％</td><td>L-ALANINE、L-TRYPTOPHAN、L-ISOLEUCINE、L-VALINE、L-TYROSINE、L-TH…</td><td>1988/04/11</td></tr><tr><td>衛署藥輸字第012005號</td><td>喜加力安命－愛克注射液３％</td><td>GLUTAMIC ACID L-、CYSTINE L-、HISTIDINE L- HCL (EQ TO L-HISTID…</td><td>1988/04/11</td></tr><tr><td>衛署藥輸字第012705號</td><td>小兒專用安命諾補樂注射液</td><td>L-LEUCINE、L-HISTIDINE、L-SERINE、L-ASPARTIC ACID、SODIUM HYDROX…</td><td>1991/05/23</td></tr><tr><td>衛署藥輸字第012920號</td><td>氨基樂欣注射液３．５％</td><td>L-ALANINE、L-TRYPTOPHAN、L-ISOLEUCINE、L-THREONINE、L-ARGININE、S…</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第014488號</td><td>舒樂命注射液</td><td>GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、L-METHIONI…</td><td>1999/10/25</td></tr><tr><td>衛署藥輸字第014680號</td><td>保甘注射液</td><td>CYSTINE、PROLINE、LEUCINE、LYSINE、PHENYLALANINE、LIVER HYDROLYSA…</td><td>1999/10/25</td></tr><tr><td>衛署藥輸字第014783號</td><td>氨基樂酸注射液７％</td><td>GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、LYSINE L-…</td><td>2002/12/20</td></tr><tr><td>衛署藥輸字第015075號</td><td>安命納精注射液５％</td><td>LYSINE L- HCL ( EQ TO L-LYSINE HCL)、CALCIUM ACETATE ANHYDRID…</td><td>2005/06/15</td></tr><tr><td>衛署藥輸字第015144號</td><td>郝士曼安命納精注射液３％</td><td>GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、LYSINE L-…</td><td>2005/06/15</td></tr><tr><td>衛署藥輸字第015520號</td><td>氨基樂欣注射液３．５％</td><td>MAGNESIUM ACETATE (TETRAHYDRATE)、NITROGEN、POTASSIUM ACETATE、…</td><td>2002/12/20</td></tr><tr><td>衛署藥輸字第016133號</td><td>愛樂定注射液</td><td>GLUTAMIC ACID L-、L-THREONINE、L-TYROSINE、L-PHENYLALANINE、CYST…</td><td>2004/12/23</td></tr><tr><td>衛署藥輸字第016300號</td><td>固力醣胺注射液</td><td>L-TYROSINE、L-THREONINE、HISTIDINE L- HCL (EQ TO L-HISTIDINE H…</td><td>1992/08/13</td></tr><tr><td>衛署藥輸字第016334號</td><td>（左）酪氨酸</td><td>L-TYROSINE</td><td>2001/09/21</td></tr><tr><td>衛署藥輸字第016337號</td><td>保體安民注射液</td><td>L-THREONINE、L-PHENYLALANINE、SODIUM CITRATE (SODIUM CITRATE T…</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第016342號</td><td>保體安民濃氨基酸注射液</td><td>L-ISOLEUCINE、L-SERINE、L-VALINE、L-ALANINE、L-ALANINE、L-TRYPTOP…</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第016406號</td><td>郝士曼安命酸注射液１０％</td><td>L-METHIONINE、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOL…</td><td>1994/03/24</td></tr><tr><td>衛署藥輸字第016408號</td><td>郝士曼安命酸注射液１５％</td><td>L-TYROSINE、L-ARGININE、ASPARAGINE L- MONOHYDRATE (EQ TO ASPAR…</td><td>1994/03/24</td></tr><tr><td>衛署藥輸字第016433號</td><td>喜加力安命－愛克注射液３％</td><td>L-TYROSINE、GLUTAMIC ACID L-、CYSTINE L-、L-PHENYLALANINE、HISTI…</td><td>1993/08/12</td></tr><tr><td>衛署藥輸字第016435號</td><td>喜加力安命注射液１２％</td><td>L-VALINE、L-THREONINE、L-ISOLEUCINE、L-TRYPTOPHAN、L-ALANINE、HIS…</td><td>1994/07/27</td></tr><tr><td>衛署藥輸字第016437號</td><td>喜加力安命－愛克注射液１２％</td><td>L-ASPARTIC ACID、L-PROLINE、XYLITOL、LYSINE HCL、L-LEUCINE、ARGIN…</td><td>1993/08/12</td></tr><tr><td>衛署藥輸字第016515號</td><td>速利清注射液</td><td>LYSINE、TYROSINE、PROLINE、LEUCINE、CYSTINE、PHENYLALANINE、SERINE…</td><td>1991/11/22</td></tr><tr><td>衛署藥輸字第016594號</td><td>氨基樂欣注射液７％</td><td>TRYPTOPHAN、METHIONINE、HISTIDINE、GLYCINE (EQ TO AMINOACETIC A…</td><td>2013/01/03</td></tr><tr><td>衛署藥輸字第016597號</td><td>興得民１３注射液（添加電解質）</td><td>SODIUM CHLORIDE、L-THREONINE、L-PHENYLALANINE、MAGNESIUM CHLORI…</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第016598號</td><td>興得民９注射液（添加電解質）</td><td>L-ISOLEUCINE、L-VALINE、L-ALANINE、L-TRYPTOPHAN、L-ARGININE、L-TY…</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第016599號</td><td>興得民１７注射液（添加電解質）</td><td>SODIUM METABISULFITE (SOD. PYROSULFITE)、GLYCINE (EQ TO AMINO…</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第016600號</td><td>興得民９注射液（未加電解質）</td><td>L-PHENYLALANINE、L-TYROSINE、L-THREONINE、L-VALINE、L-ARGININE、L…</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第016601號</td><td>興得民１７注射液（未加電解質）</td><td>L-ISOLEUCINE、L-TRYPTOPHAN、L-ALANINE、L-ARGININE、L-VALINE、L-TY…</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第016757號</td><td>氨基樂欣注射液５％</td><td>SERINE、ALANINE、PHENYLALANINE、PROLINE、LEUCINE、LYSINE、TYROSINE…</td><td>2013/01/03</td></tr><tr><td>衛署藥輸字第016877號</td><td>氨基樂欣嬰幼兒配方靜脈注射液７％Ｗ/Ｖ</td><td>GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、METHIONINE…</td><td>2013/01/03</td></tr><tr><td>衛署藥輸字第017174號</td><td>氨基樂欣嬰幼兒配方１０％注射液</td><td>PHENYLALANINE、ALANINE、LYSINE ACETATE、SODIUM HYDROSULFITE (SO…</td><td>2013/11/25</td></tr><tr><td>衛署藥輸字第017439號</td><td>多他命丙注射液</td><td>PYRIDOXINE HCL、L-ALANINE、L-TRYPTOPHAN、L-ISOLEUCINE、L-SERINE、…</td><td>2000/09/20</td></tr><tr><td>衛署藥輸字第017440號</td><td>多他命福注射液</td><td>SODIUM HYDROSULFITE (SODIUM DITHIONITE)、L-ARGININE、L-TYROSIN…</td><td>2006/05/23</td></tr><tr><td>衛署藥輸字第017442號</td><td>多他命足注射液</td><td>L-ARGININE、POTASSIUM ACETATE ANHYDROUS、SODIUM HYDROSULFITE (…</td><td>2006/05/23</td></tr><tr><td>衛署藥輸字第017465號</td><td>安命諾補樂注射液１０％</td><td>L-THREONINE、L-VALINE、L-CYSTEINE HCL MONOHYDRATE、L-ARGININE、A…</td><td>1990/10/11</td></tr><tr><td>衛署藥輸字第017466號</td><td>安命諾補樂注射液５％</td><td>L-ORNITHINE  HCL、SODIUM ACETATE TRIHYDRATE (EQ TO SODIUM ACE…</td><td>1990/10/11</td></tr><tr><td>衛署藥輸字第017726號</td><td>德泰安命注射液</td><td>LYSINE L- HCL ( EQ TO L-LYSINE HCL)、POTASSIUM CARBONATE、L-ME…</td><td>2000/09/04</td></tr><tr><td>衛署藥輸字第017986號</td><td>安命諾補樂－益注射液１０％</td><td>L-PROLINE、SODIUM HYDROXIDE、L-ORNITHINE  HCL、L-ASPARTIC ACID、…</td><td>1991/03/20</td></tr><tr><td>衛署藥輸字第018172號</td><td>小兒專用安命諾補樂注射液</td><td>L-ASPARTIC ACID、POTASSIUM HYDROXIDE、GLYCINE (EQ TO AMINOACET…</td><td>1999/01/29</td></tr><tr><td>衛署藥輸字第018199號</td><td>安命諾補樂注射液１０％</td><td>L-TYROSINE、L-THREONINE、GLUTAMIC ACID L-、SORBITOL、L-PHENYLALA…</td><td>2014/04/28</td></tr><tr><td>衛署藥輸字第018200號</td><td>安命諾補樂注射液５％</td><td>L-VALINE、L-CYSTEINE HCL MONOHYDRATE、L-ARGININE、L-TYROSINE、AS…</td><td>2014/04/28</td></tr><tr><td>衛署藥輸字第018384號</td><td>安命諾補樂含電解質注射液-10％</td><td>L-ARGININE、ASPARAGINE L- MONOHYDRATE (EQ TO ASPARAGINE H2O L…</td><td>2016/09/08</td></tr><tr><td>衛署藥輸字第018501號</td><td>安命保寧注射液１０％Ｗ/Ｖ</td><td>L-TYROSINE、GLUTAMIC ACID L-、L-THREONINE、L-PHENYLALANINE、L-IS…</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第018515號</td><td>安命諾補樂注射液３％</td><td>L-METHIONINE、LYSINE L- HCL ( EQ TO L-LYSINE HCL)、GLYCINE (EQ…</td><td>2014/04/28</td></tr><tr><td>衛署藥輸字第018609號</td><td>安米諾　胖得Ｎ６％</td><td>L-PHENYLALANINE、L-THREONINE、L-ISOLEUCINE、L-VALINE、ACETYLCYST…</td><td>2002/10/08</td></tr><tr><td>衛署藥輸字第020508號</td><td>喜加力安命注射液１２％</td><td>L-ISOLEUCINE、L-ALANINE、L-TRYPTOPHAN、L-VALINE、L-SERINE、L-TYRO…</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第020814號</td><td>喜加力安命－愛克注射液３％</td><td>L-PROLINE、L-ASPARTIC ACID、XYLITOL、L-LEUCINE、LYSINE HCL、GLYCI…</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第020842號</td><td>利壽補樂命靜脈注射液</td><td>GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOLL)、L-METHIONI…</td><td>2004/12/23</td></tr><tr><td>衛署藥輸字第021614號</td><td>乾酪氨酸</td><td>TYROSINE</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第021967號</td><td>胺美卡立克注射液</td><td>L-ISOLEUCINE、L-THREONINE、L-TRYPTOPHAN、L-ALANINE、L-ARGININE、L…</td><td>2015/11/04</td></tr><tr><td>衛署藥輸字第022300號</td><td>安米諾靜脈輸注液％　Ｗ/Ｖ</td><td>L-SERINE、L-LYSINE ACETATE、L-ISOLEUCINE、L-TRYPTOPHAN、L-ALANIN…</td><td>2002/10/08</td></tr><tr><td>衛署藥輸字第022301號</td><td>新安米諾靜脈輸注液１０％　Ｗ/Ｖ</td><td>ARGININE、L-TRYPTOPHAN、L-ALANINE、L-SERINE、L-PROLINE、L-HISTIDI…</td><td>2002/10/08</td></tr><tr><td>衛署藥輸字第022915號</td><td>〝百特〞ＰＤ４　１．１％　胺基酸腹膜透析液</td><td>L-ALANINE、L-TRYPTOPHAN、L-VALINE、CALCIUM CHLORIDE DIHYDRATE、L…</td><td>2022/06/21</td></tr><tr><td>衛署藥輸字第022996號</td><td>安命諾補樂液　１０％</td><td>TRYPTOPHAN、ASPARTIC ACID、GLYCINE (EQ TO AMINOACETIC ACID)(EQ…</td><td>2017/04/14</td></tr><tr><td>衛署藥輸字第022998號</td><td>安命諾補樂液－１５％</td><td>ACETYLCYSTEINE、TRYPTOPHAN、METHIONINE、HISTIDINE、GLYCINE (EQ T…</td><td>2014/04/28</td></tr><tr><td>衛署藥輸字第023116號</td><td>安命諾補樂含電解質注射液５％</td><td>SODIUM PHOSPHATE MONOBASIC (EQ TO MONOSODIUM PHOSPHATE)(EQ T…</td><td>2017/04/14</td></tr><tr><td>衛署藥輸字第023170號</td><td>百源雙利－３號</td><td>L-METHIONINE、GLYCINE (EQ TO AMINOACETIC ACID)(EQ TO GLYCOCOL…</td><td>2004/07/07</td></tr><tr><td>衛署藥輸字第023171號</td><td>百源雙利－１號</td><td>POTASSIUM PHOSPHATE MONOBASIC(EQ TO POTASSIUM BIPHOSPHATE)(E…</td><td>2004/07/07</td></tr><tr><td>衛署藥輸字第023172號</td><td>百源雙利－２號</td><td>SODIUM CHLORIDE、L-PHENYLALANINE、GLUTAMIC ACID L-、L-TYROSINE、…</td><td>2004/07/07</td></tr><tr><td>衛署藥輸字第023210號</td><td>"百特" 克里密絲輸注液　（Ｎ１４Ｇ３０Ｅ）</td><td>GLUCOSE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO MAGNESIUM CHLO…</td><td>2022/06/21</td></tr><tr><td>衛署藥輸字第023217號</td><td>"百特" 克里密絲輸注液　（Ｎ９Ｇ２０Ｅ）</td><td>L-LEUCINE、GLUCOSE、L-PROLINE、L-HISTIDINE、CALCIUM CHLORIDE DIH…</td><td>2012/12/20</td></tr><tr><td>衛署藥輸字第023297號</td><td>安命優欣</td><td>L-LEUCINE、L-ASPARTIC ACID、L-PROLINE、L-HISTIDINE、L-METHIONINE…</td><td>2004/07/07</td></tr><tr><td>衛署藥輸字第023390號</td><td>"百特" 克里密絲輸注液 (N14G30)</td><td>L-PHENYLALANINE、L-THREONINE、L-ARGININE、L-TYROSINE、L-VALINE、L…</td><td>2019/04/02</td></tr><tr><td>衛署藥輸字第023878號</td><td>氨基富液</td><td>Sodium L-Lactate Solution、L-ARGININE、Calcium Gluconate Hydra…</td><td>2021/03/26</td></tr><tr><td>衛署藥輸字第024153號</td><td>"百特" 森他命17不含電解質輸注液</td><td>L-HISTIDINE、L-PROLINE、L-LEUCINE、L-SERINE、LYSINE L-、L-METHION…</td><td>2016/06/01</td></tr><tr><td>衛署藥輸字第024159號</td><td>"百特" 瑞安命(胺基酸)注射劑</td><td>PHENYLALANINE、SERINE、ALANINE、PROLINE、LEUCINE、TYROSINE、LYSINE…</td><td>2012/12/20</td></tr><tr><td>衛署藥輸字第024179號</td><td>安敏芬10%輸注液</td><td>L-HISTIDINE、L-LYSINE ACETATE、L-SERINE、L-LEUCINE、L-PROLINE、GL…</td><td>2026/04/09</td></tr><tr><td>衛署藥輸字第024203號</td><td>"百特" 森他命14不含電解質輸注液</td><td>LYSINE L- HCL ( EQ TO L-LYSINE HCL)、L-METHIONINE、L-LEUCINE、L…</td><td>2016/06/01</td></tr><tr><td>衛署藥輸字第024219號</td><td>"百特"  1.1% 胺基酸腹膜透析液</td><td>L-THREONINE、L-TYROSINE、L-PHENYLALANINE、SODIUM CHLORIDE、L-ALA…</td><td>2026/05/22</td></tr><tr><td>衛署藥輸字第024271號</td><td>"百特" 歐諾美 N6-900 E 輸注乳液</td><td>L-SERINE、L-HISTIDINE、MAGNESIUM CHLORIDE HEXAHYDRATE (EQ TO M…</td><td>2016/06/01</td></tr><tr><td>衛署藥輸字第024313號</td><td>"百特"歐諾美 N5-800E輸注乳液</td><td>L-ARGININE、CALCIUM CHLORIDE DIHYDRATE、POTASSIUM CHLORIDE、L-V…</td><td>2016/06/01</td></tr><tr><td>衛署藥輸字第024319號</td><td>卡比敏安10%輸注液</td><td>L-LEUCINE、L-HISTIDINE、L-LYSINE ACETATE、L-PROLINE、L-SERINE、GL…</td><td>2010/11/22</td></tr><tr><td>衛署藥輸字第024329號</td><td>速立恩中心靜脈輸注液</td><td>PURIFIED STRUCTURED TRIGLYCERIDE、L-LYSINE ACETATE、ISOLEUCINE…</td><td>2022/07/07</td></tr><tr><td>衛署藥輸字第024336號</td><td>卡比敏安5%輸注液</td><td>TAURINE (EQ TO 2-AMINOETHANE SULFONIC ACID)、L-PHENYLALANINE、…</td><td>2010/11/22</td></tr><tr><td>衛署藥輸字第024338號</td><td>速立恩周邊靜脈輸注液</td><td>ZINC SULFATE 7H2O、L-LEUCINE、GLUCOSE MONOHYDRATE、L-PROLINE、L-…</td><td>2022/07/07</td></tr><tr><td>衛署藥輸字第024542號</td><td>速立恩易孚中心靜脈輸注液</td><td>THREONINE、ARGININE、GLUCOSE MONOHYDRATE、ISOLEUCINE、PURIFIED S…</td><td>2022/07/07</td></tr><tr><td>衛署藥輸字第025172號</td><td>安命諾得含電解質輸注液5%</td><td>GLUTAMIC ACID、POTASSIUM ACETATE、LYSINE HCL、THREONINE、ISOLEUC…</td><td>2026/06/09</td></tr><tr><td>衛署藥輸字第025173號</td><td>安命諾得輸注液10%</td><td>PROLINE、LEUCINE、SERINE、LYSINE ACETATE、ALANINE、TYROSINE、PHENY…</td><td>2026/06/09</td></tr><tr><td>衛署藥輸字第025174號</td><td>安命諾得含電解質輸注液10%</td><td>HISTIDINE、ASPARTIC ACID、TRYPTOPHAN、GLYCINE (EQ TO AMINOACETI…</td><td>2026/06/09</td></tr><tr><td>衛署藥輸字第025708號</td><td>新派瑞恩12%糖注射液</td><td>GLUCOSE、L-LEUCINE、Phytonadione、RIBOFLAVIN PHOSPHATE SODIUM、L…</td><td>2021/03/30</td></tr><tr><td>衛署藥輸字第025902號</td><td>新派瑞恩17.5%糖注射液</td><td>NICOTINAMIDE、ASCORBIC ACID、L-TRYPTOPHAN、L-ALANINE、L-VALINE、L…</td><td>2021/03/24</td></tr><tr><td>衛部藥輸字第027780號</td><td>安敏若優周邊靜脈輸注液</td><td>L-PROLINE、MAGNESIUM SULPHATE HEPTAHYDRATE、SODIUM ACETATE (TR…</td><td>2025/10/09</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-tyrosine-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Tyrosine 的資料共有 174 張許可證，其中現行有效 37 張、已註銷 136 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 26 |
| 劑型 | 注射液劑 | 6 |
| 劑型 | 膜衣錠 | 3 |
| 劑型 | 膠囊劑 | 2 |
| 許可證持有藥商 | 百特醫療產品股份有限公司 | 10 |
| 許可證持有藥商 | 台灣費森尤斯卡比股份有限公司 | 7 |
| 許可證持有藥商 | 信東生技股份有限公司 | 4 |
| 許可證持有藥商 | 中國化學製藥股份有限公司新豐工廠 | 4 |
| 許可證持有藥商 | 南光化學製藥股份有限公司 | 3 |
| 許可證持有藥商 | 其餘 8 種 | 9 |
| 單複方 | 複方 | 37 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 37 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-tyrosine-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高（0.9977），但沒有任何臨床試驗或文獻，也找不到合理的機轉，證據等級僅為 L5。
- 馬尾症候群是以手術為主的急症，補充酪胺酸不太可能有治療角色。

**若要推進需要：**
- 補齊酪胺酸的作用機轉資料，釐清它與神經根損傷或神經修復之間是否有生物學連結。
- 進行系統性文獻檢索與前臨床研究，確認是否有任何支持性證據。
- 若要評估其他候選適應症，需優先檢視機轉上是否可能適得其反（如甲狀腺相關疾病），並釐清有效許可證所對應的成分與適應症是否一致。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-25 | 備註裡的許可證張數是舊資料集的數字 | 更正 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-11-24；2026-11-25 程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 37 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 3 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

