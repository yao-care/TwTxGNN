---
layout: default
title: Fluorouracil
parent: 僅模型預測 (L5)
nav_order: 115
evidence_level: L5
indication_count: 10
monitor_inn: "Fluorouracil"
predicted_indications: ["botryoid-type embryonal rhabdomyosarcoma of the vagina", "rhabdomyosarcoma (disease)", "parameningeal embryonal rhabdomyosarcoma", "embryonal extrahepatic bile duct rhabdomyosarcoma", "prostate embryonal rhabdomyosarcoma", "extrahepatic bile duct rhabdomyosarcoma", "liver sarcoma", "hereditary persistence of fetal hemoglobin-sickle cell disease syndrome", "sickle cell-hemoglobin E disease syndrome", "sickle cell-beta-thalassemia disease syndrome"]
last_modified_at: 2026-11-20
description: "Fluorouracil：預測新適應症為陰道葡萄狀胚胎型橫紋肌肉瘤 (botryoid-type embryonal rhabdomyosarcoma of the vagina)（證據等級 L5）。原適應症：結腸癌、直腸癌、乳癌、胃癌、胰臟癌、不可以手術之胃腸道乳部惡性腫瘤的姑息療法"
---

# Fluorouracil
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

## Fluorouracil：抗代謝藥物（胸苷酸合成酶抑制劑） → 陰道葡萄狀胚胎型橫紋肌肉瘤 (botryoid-type embryonal rhabdomyosarcoma of the vagina)
{: .text-alpha }

## 一句話總結

Fluorouracil 是一種抗代謝類的細胞毒性抗腫瘤藥物，台灣已有多張注射劑許可證。
TxGNN 模型預測它可能對**陰道葡萄狀胚胎型橫紋肌肉瘤 (botryoid-type embryonal rhabdomyosarcoma of the vagina)** 有效，
但目前**沒有臨床試驗與文獻**直接支持這個預測，僅有模型預測分數。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 結腸癌、直腸癌、乳癌、胃癌、胰臟癌、不可以手術之胃腸道乳部惡性腫瘤的姑息療法; 消化器癌(如胃癌、直腸癌、結腸癌)、肺癌、乳癌病狀之緩解。; 抗腫瘤藥; 不能開刀之胃腸道、乳部惡性腫瘤的姑息療法; 消化系統癌症（胃癌、結腸癌、直腸癌）乳癌、肺癌症狀之緩解; 消化系統之癌症（胃癌、膽道癌、脾臟癌、結腸癌、直腸癌）乳癌、肺癌、頭頸部癌（食道癌、頸部癌）等症狀之緩解; 消化器癌（胃癌、膽道癌、肝臟癌、結腸癌、直腸癌）肺癌、頭頸部癌（食道癌、頸部癌）; 消化器癌（胃癌、結腸癌、直腸癌）乳癌、肺癌; 皮膚癌; 大腸癌、乳癌、結腸癌; 抗惡性腫瘍; 惡性腫瘤、直腸癌、結腸癌及乳癌; 消化器癌（胃癌、直腸癌 |
| 預測新適應症 | 陰道葡萄狀胚胎型橫紋肌肉瘤 (botryoid-type embryonal rhabdomyosarcoma of the vagina) |
| TxGNN 預測分數 | 0.9975 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 40 張） |
| 許可證數 | 40 張（有效單方 3／有效複方 0／已過期 1／已註銷 36） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fluorouracil 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Fluorouracil 為一種核苷代謝抑制劑，會干擾去氧核糖核酸（DNA）的合成，並在較小程度上抑制核糖核酸（RNA）的形成；這些作用會影響快速生長的細胞，並可能導致細胞死亡。Fluorouracil 會轉換為三種主要活性代謝物：5-fluoro-2′-deoxyuridine-5′-monophosphate（FdUMP）、5-fluorouridine-5′triphosphate（FUTP）及 5-fluoro-2′-deoxyuridine-5′-triphosphate（FdUTP）。」英文原文："Fluorouracil is a nucleoside metabolic inhibitor that interferes with the synthesis of deoxyribonucleic acid (DNA) and to a lesser extent inhibits the formation of ribonucleic acid (RNA); these affect rapidly growing cells and may lead to cell death. Fluorouracil is converted to three main active metabolites: 5-fluoro-2′-deoxyuridine-5′-monophosphate (FdUMP), 5-fluorouridine-5′triphosphate (FUTP) and 5-fluoro-2′-deoxyuridine-5′-triphosphate (FdUTP)."（[DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b)，版本日期 2026-10-23；查閱日期 2026-11-19）。就藥理上而言，Fluorouracil 會抑制胸苷酸合成酶，並以代謝物形式嵌入 RNA 與 DNA，因此可能影響快速增殖的腫瘤細胞。

橫紋肌肉瘤是增殖活躍的軟組織惡性腫瘤，理論上可能受到抗代謝藥物影響。不過，針對這個特定亞型，本報告所整理的資料中沒有任何臨床試驗或文獻，因此這個連結目前僅建立在模型預測上，屬於假說層級。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

<!-- review:begin tw-lt-20261225-fluorouracil-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Fluorouracil 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02582970](https://clinicaltrials.gov/study/NCT02582970) | A Study of Bevacizumab (Avastin) in Combination With Chemotherapy in Participants With Metastatic Cancer of the Colon or Rectum | Phase 4 | Completed | 40 | Chai Yi · Kaohsiung City · Taichung 等 2 家 | 2005-05 – 2008-04 |
| [NCT01358877](https://clinicaltrials.gov/study/NCT01358877) | A Study of Pertuzumab in Addition to Chemotherapy and Trastuzumab as Adjuvant Therapy in Participants With Human Epidermal Growth Receptor 2 (HER2)-Po… | Phase 3 | Completed | 4804 | Changhua Christian Hospital · Kaohsiung Medical Uni Chung-Ho Hospital · Taichung Veterans General Hospital 等 4 家 | 2011-11-08 – 2024-11-28 |
| [NCT00625898](https://clinicaltrials.gov/study/NCT00625898) | BETH Study: Treatment of HER2 Positive Breast Cancer With Chemotherapy Plus Trastuzumab vs Chemotherapy Plus Trastuzumab Plus Bevacizumab | Phase 3 | Terminated | 3509 | Changhua Christian Hospital · Kaohsiung Medical University Chung · National Cheng Kung University 等 3 家 | 2008-04 – 2014-07 |
| [NCT07431281](https://clinicaltrials.gov/study/NCT07431281) | Sonesitatug Vedotin in Combination With Capecitabine With or Without Rilvegostomig in Participants With Advanced or Metastatic Gastric, Gastroesophage… | Phase 3 | Recruiting | 2130 | Research Site | 2026-02-03 – 2031-10-27 |
| [NCT00069095](https://clinicaltrials.gov/study/NCT00069095) | A Study of Capecitabine (Xeloda) and Bevacizumab as a First-line Therapy in Patients With Metastatic Colorectal Cancer | Phase 3 | Completed | 2035 | Kueishan · Taipei | 2003-07 – 2009-04 |
| [NCT02872116](https://clinicaltrials.gov/study/NCT02872116) | Efficacy Study of Nivolumab Plus Ipilimumab or Nivolumab Plus Chemotherapy Against Chemotherapy in Stomach Cancer or Stomach/Esophagus Junction Cancer | Phase 3 | Completed | 2031 | Local Institution - 0148 · Local Institution - 0133 · Local Institution - 0134 | 2016-10-12 – 2024-06-06 |
| [NCT00069121](https://clinicaltrials.gov/study/NCT00069121) | A Study of Xeloda (Capecitabine) Plus Oxaliplatin in Patients With Colon Cancer | Phase 3 | Completed | 1886 | Koo Foundation Sun Yat-Sen Cancer Center; Hemato-Oncology · Mackay Memorial Hospital; Department of Surgery, Division of Colon and Rectal Surgery · Chang Gung Medical Foundation - Linkou; Colo-rectal Surgery | 2003-04-18 – 2011-04-21 |
| [NCT01966471](https://clinicaltrials.gov/study/NCT01966471) | A Study of Trastuzumab Emtansine (Kadcyla) Plus Pertuzumab (Perjeta) Following Anthracyclines in Comparison With Trastuzumab (Herceptin) Plus Pertuzum… | Phase 3 | Completed | 1846 | Changhua Christian Hospital; Dept of Surgery · Kaohsiung Medical Uni Chung-Ho Hospital; Dept of Surgery · Taichung Veterans General Hospital; Dept of Surgery 等 3 家 | 2014-01-31 – 2021-06-04 |
| [NCT00384176](https://clinicaltrials.gov/study/NCT00384176) | First Line Metastatic Colorectal Cancer Therapy in Combination With FOLFOX | Phase 2/3 | Completed | 1814 | Research Site | 2006-08-30 – 2015-08-19 |
| [NCT03675737](https://clinicaltrials.gov/study/NCT03675737) | Pembrolizumab (MK-3475) Plus Chemotherapy Versus Placebo Plus Chemotherapy in Participants Gastric or Gastroesophageal Junction (GEJ) Adenocarcinoma (… | Phase 3 | Completed | 1579 | Chang Gung Medical Foundation. Kaohsiung Branch ( Site 2902) · National Cheng Kung University Hospital ( Site 2901) · National Taiwan University Hospital ( Site 2900) 等 1 家 | 2018-11-08 – 2025-03-03 |
| [NCT00399035](https://clinicaltrials.gov/study/NCT00399035) | Cediranib (AZD2171, RECENTIN™) in Addition to Chemotherapy in Patients With Untreated Metastatic Colorectal Cancer | Phase 3 | Completed | 1254 | Research Site | 2006-11 – 2016-08 |
| [NCT00154102](https://clinicaltrials.gov/study/NCT00154102) | Cetuximab Combined With Irinotecan in First-line Therapy for Metastatic Colorectal Cancer (CRYSTAL) | Phase 3 | Completed | 1221 | Research Site | 2004-05 – 2011-03 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 99 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-fluorouracil-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Fluorouracil 的不重複許可證共 **40 張**：有效單方 3 張、有效複方 0 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 36 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第022587號 | 清淨癌注射液 | 注射劑 | 育新企業股份有限公司 | 2028/12/08 | 結腸癌、直腸癌、乳癌、胃癌、胰臟癌、不可以手術之胃腸道乳部惡性腫瘤的姑息療法 |
| 衛部藥製字第058033號 | 好復注射液50毫克/毫升 | 注射劑 | 南光化學製藥股份有限公司 | 2028/07/31 | 消化器癌(如胃癌、直腸癌、結腸癌)、肺癌、乳癌病狀之緩解。 |
| 衛部藥製字第058842號 | 癒復達注射液50毫克/毫升 | 注射劑 | 台灣東洋藥品工業股份有限公司 | 2030/10/01 | 消化器癌(如胃癌、直腸癌、結腸癌)、肺癌、乳癌病狀之緩解。 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛部藥陸輸字第001022號</td><td>氟嘧啶二酮</td><td>Fluorouracil</td><td>2026/10/15</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（36 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第009964號</td><td>福爾壽注射液</td><td>FLUOROURACIL 5-</td><td>2000/08/04</td></tr><tr><td>衛署藥製字第014158號</td><td>"居禮" 特復拉西膠囊</td><td>FLUOROURACIL 5-</td><td>2009/04/17</td></tr><tr><td>衛署藥製字第017920號</td><td>富多樂富膠囊（特復拉西）”人生”　　　　　　　　　　　　　　 F</td><td>FLUOROURACIL 5-</td><td>1989/08/17</td></tr><tr><td>衛署藥製字第024978號</td><td>特復拉西注射液４０公絲/公撮</td><td>TEFURACI INJECTION 40MG/ML (FLUOROURACIL)</td><td>2002/04/18</td></tr><tr><td>衛署藥製字第024996號</td><td>特復拉西膠囊２００公絲</td><td>FLUOROURACIL 5-</td><td>1992/05/15</td></tr><tr><td>衛署藥輸字第000533號</td><td>癌膚治軟膏</td><td>FLUOROURACIL 5-</td><td>1989/12/26</td></tr><tr><td>衛署藥輸字第003688號</td><td>有利癌內服液</td><td>FLUOROURACIL 5-</td><td>1984/12/31</td></tr><tr><td>衛署藥輸字第003908號</td><td>氟嘧啶二酮</td><td>FLUOROURACIL 5-</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第004447號</td><td>氟嘧啶二酮</td><td>FLUOROURACIL 5-</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第005413號</td><td>有利癌２５０公絲膠囊</td><td>FLUOROURACIL 5-</td><td>1990/04/11</td></tr><tr><td>衛署藥輸字第006263號</td><td>康福治糖漿用散劑</td><td>FLUOROURACIL 5-</td><td>1993/06/19</td></tr><tr><td>衛署藥輸字第006337號</td><td>康福治注射液</td><td>FLUOROURACIL 5-</td><td>1993/08/12</td></tr><tr><td>衛署藥輸字第006956號</td><td>５－氟尿嘧啶</td><td>FLUOROURACIL 5-</td><td>1994/03/11</td></tr><tr><td>衛署藥輸字第007574號</td><td>優樂明糖漿用粉</td><td>FLUOROURACIL 5-</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第008249號</td><td>有福注射液</td><td>TROMETHAMINE ( EQ TO TROMETAMOL)( EQ TO TROMETHAMOL)、FLUOROU…</td><td>1997/05/31</td></tr><tr><td>衛署藥輸字第011095號</td><td>有利癌注射液２５０公絲/１０公撮</td><td>FLUOROURACIL</td><td>1990/04/11</td></tr><tr><td>衛署藥輸字第011924號</td><td>佛羅西注射液</td><td>FLUOROURACIL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第013291號</td><td>氟尿嘧啶注射液</td><td>FLUOROURACIL 5-</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第013603號</td><td>有利癌注射液２５０公絲/５公撮</td><td>FLUOROURACIL 5- (SODIUM)</td><td>1996/02/12</td></tr><tr><td>衛署藥輸字第014869號</td><td>富優癌注射液</td><td>FLUOROURACIL 5-</td><td>1988/04/14</td></tr><tr><td>衛署藥輸字第015637號</td><td>氟洛拉西</td><td>FLUOROURACIL</td><td>1993/03/17</td></tr><tr><td>衛署藥輸字第016423號</td><td>富優癌注射液</td><td>FLUOROURACIL 5-</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第017460號</td><td>宜膚滌</td><td>FLUOROURACIL 5-</td><td>2010/09/13</td></tr><tr><td>衛署藥輸字第019186號</td><td>佛羅西注射液小瓶</td><td>FLUOROURACIL</td><td>1997/09/01</td></tr><tr><td>衛署藥輸字第020406號</td><td>弗洛瑞斯注射液</td><td>FLUOROURACIL</td><td>1997/06/30</td></tr><tr><td>衛署藥輸字第020793號</td><td>服樂癌注射劑２５公絲/公撮</td><td>FLUOROURACIL</td><td>2003/01/03</td></tr><tr><td>衛署藥輸字第020807號</td><td>服樂癌注射液５０公絲／公撮</td><td>FLUOROURACIL</td><td>2016/06/03</td></tr><tr><td>衛署藥輸字第021121號</td><td>有利癌注射液２５０公絲/５公撮</td><td>FLUOROURACIL</td><td>2002/09/12</td></tr><tr><td>衛署藥輸字第021689號</td><td>佛羅西注射液小瓶</td><td>FLUOROURACIL</td><td>2021/12/17</td></tr><tr><td>衛署藥輸字第021720號</td><td>弗洛瑞斯注射液</td><td>FLUOROURACIL</td><td>2021/12/17</td></tr><tr><td>衛署藥輸字第023404號</td><td>有利癌</td><td>FLUOROURACIL</td><td>2019/03/28</td></tr><tr><td>衛署藥輸字第023514號</td><td>"瑞士舒克" 艾欣宜膚滌軟膏</td><td>FLUOROURACIL</td><td>2016/05/31</td></tr><tr><td>衛部藥輸字第026372號</td><td>菲芙抗癌注射劑50毫克/毫升</td><td>FLUOROURACIL</td><td>2022/07/06</td></tr><tr><td>衛部藥輸字第026676號</td><td>愛福癌注射液50毫克/毫升</td><td>FLUOROURACIL</td><td>2022/06/21</td></tr><tr><td>衛部藥輸字第027435號</td><td>"山德士"伏樂癌注射劑50毫克/毫升</td><td>FLUOROURACIL</td><td>2021/05/13</td></tr><tr><td>衛部藥輸字第028040號</td><td>福佑瑞欣注射液</td><td>FLUOROURACIL</td><td>2024/08/12</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（氟嘧啶類抗代謝藥物） |
| 骨髓抑制風險 | 中至高。資料中記錄的相關風險包括血小板減少、嗜中性球減少、白血球減少與顆粒球缺乏 |
| 致吐性分級 | 低至中度 |
| 監測項目 | 全血球計數（CBC，含分類）、肝腎功能、電解質 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

<!-- review:begin tw-lf-20261225-fluorouracil-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Fluorouracil 的資料共有 40 張許可證，其中現行有效 3 張、已註銷 36 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 3 |
| 許可證持有藥商 | 育新企業股份有限公司 | 1 |
| 許可證持有藥商 | 南光化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 台灣東洋藥品工業股份有限公司 | 1 |
| 單複方 | 單方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-fluorouracil-1 -->

## 安全性考量

- **禁忌／需特別留意的疾病**：腎臟疾病、肝臟疾病、膽囊疾病、血小板減少、嗜中性球減少、顆粒球缺乏、白血球減少、腹瀉性疾病、活動性消化性潰瘍、咽炎、口腔炎、二氫嘧啶去氫酶（DPD）缺乏。以上為模型資料庫的藥物－疾病關聯，並非仿單文字，實際請以原廠仿單為準。
- **藥物交互作用**：資料中共記錄 361 筆交互作用，其中中度者包括 Metronidazole、Tinidazole；輕度者包括 Cimetidine、Levofloxacin。其餘多數等級未明。

主要警語與正式禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 此預測只有模型分數，沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5。
- Fluorouracil 具有明顯的骨髓抑制等毒性，在缺乏療效證據下不宜直接推進。

**若要推進需要：**
- 取得 Fluorouracil 的詳細作用機轉資料。
- 搜尋並評估橫紋肌肉瘤（含陰道葡萄狀亞型）使用 Fluorouracil 的臨床與前臨床證據。
- 與現行橫紋肌肉瘤標準化療方案比較，確認是否有合理的定位。
- 釐清 DPD 缺乏等高風險族群的篩檢與監測計畫。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 原適應症取自 trastuzumab 類許可證 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為更正（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 許可證數「20 張」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 正確資訊提示「許可證總數約 20 張」 | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 標題以 trastuzumab 許可證的適應症為原用途 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為更正（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 一句話總結以 trastuzumab 許可證的適應症為原用途 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為更正（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 資料提醒稱許可證都屬 trastuzumab 類 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為更正（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 結論稱許可證資料與 fluorouracil 不對應 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為加註（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 下一步建議另行核對 fluorouracil 許可證 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為加註（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Favlyxa (fluorouracil) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1daf714b-704c-4bcc-b6e0-6f0eb2bfe66b) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

