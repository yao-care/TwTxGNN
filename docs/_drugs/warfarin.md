---
layout: default
title: Warfarin
parent: 僅模型預測 (L5)
nav_order: 306
evidence_level: L5
indication_count: 7
monitor_inn: "warfarin"
predicted_indications: ["heparin cofactor 2 deficiency", "factor 5 excess with spontaneous thrombosis", "antithrombin deficiency type 2", "thrombophilia", "rheumatoid arthritis", "breast fibrocystic disease", "benign mammary dysplasia"]
last_modified_at: 2026-11-20
description: "Warfarin：預測新適應症為肝素輔因子 II 缺乏症 (Heparin Cofactor 2 Deficiency)（證據等級 L5）。原適應症：1.預防及/或治療靜脈栓塞症及其相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症"
---

# Warfarin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## Warfarin：從靜脈栓塞症到肝素輔因子 II 缺乏症
{: .text-alpha }

## 一句話總結

Warfarin 是口服抗凝血劑，在台灣核准用於預防與治療靜脈栓塞症、肺栓塞，以及心房纖維顫動或心臟瓣膜置換相關的血栓性栓塞症。
TxGNN 模型預測它可能對**肝素輔因子 II 缺乏症 (Heparin Cofactor 2 Deficiency)** 有效。
目前**沒有臨床試驗**，僅有 **3 篇個案報告型文獻**，且未直接證明療效。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 1.預防及/或治療靜脈栓塞症及其相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 預測新適應症 | 肝素輔因子 II 缺乏症 (Heparin Cofactor 2 Deficiency) |
| TxGNN 預測分數 | 0.9987 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 14 張／共 37 張） |
| 許可證數 | 37 張（有效單方 14／有效複方 0／已註銷 23） |
| 建議決策 | Hold |

> 證據等級說明：現有 3 篇文獻為肝素輔因子 II 缺乏或其他遺傳性血栓症的個案報告，其中只有部分提及 warfarin 作為病患的治療背景，並未研究 warfarin 對此疾病的療效。依規則，未有直接研究該疾病療效的證據時，等級定為 L5。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Warfarin 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Warfarin 的作用機轉為抑制維生素 K 依賴性凝血因子的合成，包括第 II、VII、IX 及 X 因子，以及抗凝血蛋白 C 和 S。維生素 K 是維生素 K 依賴性凝血因子於核糖體後合成所必需的輔因子。維生素 K 促進蛋白質中 γ-羧基麩胺酸殘基的生物合成，這些殘基為其生物活性所必需。」英文原文："Warfarin acts by inhibiting the synthesis of vitamin K-dependent clotting factors, which include Factors II, VII, IX, and X, and the anticoagulant proteins C and S. Vitamin K is an essential cofactor for the post ribosomal synthesis of the vitamin K-dependent clotting factors. Vitamin K promotes the biosynthesis of γ-carboxyglutamic acid residues in the proteins that are essential for biological activity."（[DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730)，版本日期 2026-10-28；查閱日期 2026-11-19）。Warfarin 為維生素 K 拮抗型口服抗凝血劑，已知會抑制 VKORC1，降低維生素 K 依賴性凝血因子（II、VII、IX、X）的合成。

肝素輔因子 II 缺乏會減弱對凝血酶 (thrombin) 的抑制，使血栓風險升高。從機轉推論，降低凝血因子合成可能抵銷這種抑制不足，這與 warfarin 在靜脈栓塞症的用途方向一致。

不過此關聯目前僅是機轉推論，加上 TxGNN 預測，並無對照研究驗證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [2214444](https://pubmed.ncbi.nlm.nih.gov/2214444/) | 1990 | 個案報告 | Kyobu Geka | 14 歲女性家族性肝素輔因子 II 缺乏，右心室血栓，經手術移除 |
| [2033902](https://pubmed.ncbi.nlm.nih.gov/2033902/) | 1991 | 個案報告 | Nihon Kyobu Shikkan Gakkai Zasshi | 先天性抗凝血酶缺乏、反覆血栓之病患曾以 warfarin 治療 7 年，後改用低劑量肝素 |
| [11570053](https://pubmed.ncbi.nlm.nih.gov/11570053/) | 2001 | 個案報告 | Journal of UOEH | 多發性血栓家族，已知遺傳性血栓症均被排除；一名病童使用 warfarin 後仍再發深部靜脈血栓 |

<!-- review:begin tw-lt-20261225-warfarin-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Warfarin 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00781391](https://clinicaltrials.gov/study/NCT00781391) | Global Study to Assess the Safety and Effectiveness of Edoxaban (DU-176b) vs Standard Practice of Dosing With Warfarin in Patients With Atrial Fibrill… | Phase 3 | Completed | 21105 | Changhua · Hualien City · Kaohsiung City 等 4 家 | 2008-11 – 2013-05 |
| [NCT00412984](https://clinicaltrials.gov/study/NCT00412984) | Apixaban for the Prevention of Stroke in Subjects With Atrial Fibrillation | Phase 3 | Completed | 20976 | Local Institution | 2006-12-31 – 2011-05-25 |
| [NCT00262600](https://clinicaltrials.gov/study/NCT00262600) | Randomized Evaluation of Long Term Anticoagulant Therapy (RE-LY) With Dabigatran Etexilate | Phase 3 | Completed | 18113 | 1160.26.1680 Boehringer Ingelheim Investigational Site · 1160.26.1683 Boehringer Ingelheim Investigational Site · 1160.26.1682 Boehringer Ingelheim Investigational Site 等 10 家 | 2005-12 |
| [NCT00403767](https://clinicaltrials.gov/study/NCT00403767) | An Efficacy and Safety Study of Rivaroxaban With Warfarin for the Prevention of Stroke and Non-Central Nervous System Systemic Embolism in Patients Wi… | Phase 3 | Completed | 14269 | Changhua · Kaohsiung City · Taichung 等 4 家 | 2006-12 – 2010-09 |
| [NCT00986154](https://clinicaltrials.gov/study/NCT00986154) | Comparative Investigation of Low Molecular Weight (LMW) Heparin/Edoxaban Tosylate (DU176b) Versus (LMW) Heparin/Warfarin in the Treatment of Symptomat… | Phase 3 | Completed | 8292 | Hualien City · Investigational Site 5104 · Investigational Site 5105 等 2 家 | 2009-10 – 2013-04 |
| [NCT00580216](https://clinicaltrials.gov/study/NCT00580216) | Evaluation of Weekly Idrabiotaparinux Sodium Versus Oral Adjusted-dose Warfarin to Prevent Stroke and Systemic Thromboembolic Events in Patients With… | Phase 3 | Terminated | 3773 | Sanofi-Aventis Investigational Site Number 158003 · Sanofi-Aventis Investigational Site Number 158002 · Sanofi-Aventis Investigational Site Number 158004 等 2 家 | 2007-12 – 2010-10 |
| [NCT02164864](https://clinicaltrials.gov/study/NCT02164864) | Evaluation of Dual Therapy With Dabigatran vs. Triple Therapy With Warfarin in Patients With AF That Undergo a PCI With Stenting (REDUAL-PCI) | Phase 3 | Completed | 2725 | Chang-Hua Christian Hospital · Kaohsiung Medical University Chung-Ho Memorial Hospital · E-Da Hospital 等 5 家 | 2014-07-22 – 2017-06-05 |
| [NCT00680186](https://clinicaltrials.gov/study/NCT00680186) | Phase III Study Testing Efficacy & Safety of Oral Dabigatran Etexilate vs Warfarin for 6 m Treatment for Acute Symp Venous Thromboembolism (VTE) | Phase 3 | Completed | 2589 | 1160.46.88607 Boehringer Ingelheim Investigational Site · 1160.46.88604 Boehringer Ingelheim Investigational Site · 1160.46.88606 Boehringer Ingelheim Investigational Site 等 2 家 | 2008-04 |
| [NCT02065388](https://clinicaltrials.gov/study/NCT02065388) | Pharmacogenetic Dosing of Warfarin | Phase 3 | Completed | 300 | Kaohsiung Medical University · China Medical University Hospital · Chang Gung Memorial Hospital | 2009-09 – 2013-12 |
| [NCT00448214](https://clinicaltrials.gov/study/NCT00448214) | Direct Factor Xa Inhibitor YM150 for Prevention of Stroke in Subjects With Non-Valvular Atrial Fibrillation | Phase 2 | Completed | 448 | Taipei | 2007-03 – 2008-10 |
| [NCT00806624](https://clinicaltrials.gov/study/NCT00806624) | DU-176b Phase 2 Dose Finding Study in Subjects With Non-valvular Atrial Fibrillation | Phase 2 | Completed | 234 | Taipei | 2007-10 – 2009-11 |
| [NCT00247702](https://clinicaltrials.gov/study/NCT00247702) | The Association of Warfarin Dosage and Plasma Enantiomer Concentration With the Gene Polymorphisms of CYP and VKOR | N/A | Unknown | 120 | National Taiwan University Hospital | 2005-07 – 2006-06 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 12 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-warfarin-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Warfarin 的不重複許可證共 **37 張**：有效單方 14 張、有效複方 0 張、已註銷 23 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（14 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第043862號 | 〝政德〞可化凝錠１毫克 | 錠劑 | 政德製藥股份有限公司 | 2030/07/19 | 靜脈栓塞症。 |
| 衛署藥製字第050068號 | 欣服寧 錠 1 毫克 | 錠劑 | 健喬信元醫藥生技股份有限公司 | 2029/03/26 | 1.預防及/或治療靜脈栓塞症及其相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛署藥製字第050095號 | 脈化寧 錠 5 毫克 | 錠劑 | 恆振企業有限公司 | 2029/04/20 | 1.預防及/或治療靜脈栓塞症及其相關疾病，以及肺栓塞。 2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛署藥製字第050230號 | 欣服寧 錠 3 毫克 | 錠劑 | 健喬信元醫藥生技股份有限公司 | 2029/07/14 | 1.預防及/或治療靜脈栓塞症及其相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛署藥製字第050423號 | 脈化寧 錠 2.5 毫克 | 錠劑 | 恆振企業有限公司 | 2029/08/17 | 1.預防及/或治療靜脈栓塞症及其相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛署藥製字第052458號 | 欣服寧 錠5毫克 | 錠劑 | 健喬信元醫藥生技股份有限公司 | 2030/01/15 | 1.預防及/或治療靜脈栓塞症及相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛署藥製字第052559號 | 脈化寧 錠 1 毫克 | 錠劑 | 恆振企業有限公司 | 2030/03/17 | 1.預防及/或治療靜脈栓塞症及其相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛署藥製字第055237號 | 欣服寧錠 2.5 毫克 | 錠劑 | 健喬信元醫藥生技股份有限公司 | 2030/07/29 | 1.預防及/或治療靜脈栓塞症及相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛署藥製字第055271號 | “政德”可化凝錠 5 毫克 | 錠劑 | 政德製藥股份有限公司 | 2030/08/30 | 1.預防及/或治療靜脈栓塞症及相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛部藥製字第060168號 | 瓦寧錠5毫克 | 錠劑 | 優良化學製藥股份有限公司 | 2028/09/05 | 1.預防及/或治療靜脈栓塞症及其相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛部藥製字第060318號 | 瓦寧錠2.5毫克 | 錠劑 | 優良化學製藥股份有限公司 | 2029/07/10 | 1.預防及/或治療靜脈栓塞症及其相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛部藥製字第060391號 | 瓦寧錠1毫克 | 錠劑 | 優良化學製藥股份有限公司 | 2029/11/21 | 1.預防及/或治療靜脈栓塞症及相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛部藥製字第060563號 | 瓦寧錠3毫克 | 錠劑 | 優良化學製藥股份有限公司 | 2030/10/08 | 1.預防及/或治療靜脈栓塞症及其相關疾病，以及肺栓塞。2.預防或治療因心房纖維顫動及/或更換心臟瓣膜引起之血栓性栓塞症。 |
| 衛部藥輸字第026478號 | 苯甲香豆醇鈉籠晶 | （粉） | 新雙隆生技股份有限公司 | 2029/12/29 | 抗凝血劑 |

<details><summary><strong>已註銷</strong>（23 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥輸字第002493號</td><td>活福寧鈉片</td><td>WARFARIN SODIUM</td><td>1985/09/26</td></tr><tr><td>內衛藥輸字第002494號</td><td>活福寧鈉片</td><td>WARFARIN SODIUM</td><td>1985/09/26</td></tr><tr><td>內衛藥輸字第002938號</td><td>安汝命－Ｋ</td><td>WARFARIN POTASSIUM</td><td>1985/07/01</td></tr><tr><td>內衛藥輸字第003471號</td><td>可邁丁錠１０公絲</td><td>WARFARIN (SODIUM)</td><td>1986/10/15</td></tr><tr><td>內衛藥輸字第003472號</td><td>可邁丁錠５公絲</td><td>WARFARIN (SODIUM)</td><td>1986/10/15</td></tr><tr><td>衛署藥製字第045335號</td><td>"生達" 歐發靈鈉鹽</td><td>WARFARIN SODIUM</td><td>2023/06/30</td></tr><tr><td>衛署藥輸字第006396號</td><td>抗凝血原錠</td><td>WARFARIN POTASSIUM</td><td>2004/12/23</td></tr><tr><td>衛署藥輸字第014066號</td><td>活福寧鈉錠５公絲</td><td>WARFARIN SODIUM</td><td>1990/03/02</td></tr><tr><td>衛署藥輸字第014067號</td><td>活福寧鈉錠３公絲</td><td>WARFARIN SODIUM</td><td>1990/02/22</td></tr><tr><td>衛署藥輸字第015348號</td><td>可邁丁錠５公絲</td><td>WARFARIN SODIUM</td><td>1990/06/30</td></tr><tr><td>衛署藥輸字第015349號</td><td>可邁丁錠１０公絲</td><td>WARFARIN (SODIUM)</td><td>1990/06/30</td></tr><tr><td>衛署藥輸字第017512號</td><td>活福寧鈉錠５公絲</td><td>WARFARIN SODIUM</td><td>2009/06/28</td></tr><tr><td>衛署藥輸字第017514號</td><td>活福寧鈉錠３公絲</td><td>WARFARIN SODIUM</td><td>2009/06/28</td></tr><tr><td>衛署藥輸字第017523號</td><td>苯甲香豆醇鈉</td><td>WARFARIN (SODIUM)</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第017879號</td><td>可邁丁錠１０公絲</td><td>WARFARIN (SODIUM)</td><td>1994/09/07</td></tr><tr><td>衛署藥輸字第017880號</td><td>可邁丁錠５公絲</td><td>WARFARIN SODIUM</td><td>1994/09/07</td></tr><tr><td>衛署藥輸字第020346號</td><td>可邁丁錠２．５公絲</td><td>WARFARIN SODIUM</td><td>2020/04/16</td></tr><tr><td>衛署藥輸字第020354號</td><td>可邁丁錠1毫克</td><td>WARFARIN SODIUM CRYSTALLINE</td><td>2020/04/16</td></tr><tr><td>衛署藥輸字第020515號</td><td>可邁丁錠１０公絲</td><td>WARFARIN SODIUM</td><td>2016/06/03</td></tr><tr><td>衛署藥輸字第020516號</td><td>可邁丁錠５毫克</td><td>WARFARIN SODIUM</td><td>2019/04/25</td></tr><tr><td>衛署藥輸字第023426號</td><td>瓦化寧錠5公絲</td><td>WARFARIN SODIUM</td><td>2016/05/31</td></tr><tr><td>衛署藥輸字第023572號</td><td>歐服寧錠５公絲</td><td>WARFARIN SODIUM</td><td>2026/11/16</td></tr><tr><td>衛署藥輸字第023573號</td><td>歐服寧錠3公絲</td><td>WARFARIN SODIUM</td><td>2026/11/16</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-warfarin-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Warfarin 的資料共有 37 張許可證，其中現行有效 14 張、已註銷 23 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 13 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 健喬信元醫藥生技股份有限公司 | 4 |
| 許可證持有藥商 | 優良化學製藥股份有限公司 | 4 |
| 許可證持有藥商 | 恆振企業有限公司 | 3 |
| 許可證持有藥商 | 政德製藥股份有限公司 | 2 |
| 許可證持有藥商 | 新雙隆生技股份有限公司 | 1 |
| 單複方 | 單方 | 14 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 14 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-warfarin-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（非仿單文字）：高血壓、肝衰竭與肝病、膽囊疾病、充血性心衰竭、甲狀腺功能低下、腎病症候群、精神疾患、結締組織疾病、骨與軟骨疾病、物質濫用或依賴、凝血疾病、高血脂、貧血、腎功能不全、膽汁鬱積、慢性腹瀉等。實際禁忌請以仿單為準。
- **藥物交互作用**：資料庫共收錄 865 筆。重大等級包括 Acetylsalicylic acid（阿斯匹靈）與 Metronidazole；中等等級包括 Ranitidine、Rabeprazole、Doxycycline、Hydrocortisone、Metformin、Amoxicillin、Bupropion、Aprepitant 等。
- **與預測適應症相關的安全訊號**：文獻提及蛋白 C、蛋白 S 缺乏者使用 warfarin 可能發生皮膚壞死，用於遺傳性血栓症時須留意。

主要警語與正式禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 模型分數很高，但現有文獻僅為個案報告，且未直接評估 warfarin 對肝素輔因子 II 缺乏症的療效，也沒有臨床試驗，證據等級為 L5。
- Warfarin 已有多張有效許可證，上市面不是障礙，但本適應症的獲益與風險尚無依據。

**若要推進需要：**
- 取得 warfarin 的詳細作用機轉資料。
- 系統性搜尋 warfarin 用於肝素輔因子 II 缺乏症的病例系列或觀察性研究。
- 評估 INR 監測、出血風險與皮膚壞死風險的安全管理計畫。
- 若證據增加，再考慮臨床專家審查與小規模探索性研究。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 快速總覽「許可證數：20 張」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Jantoven (warfarin sodium) prescribing information, Upsher-Smith Laboratories, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=19a69a72-ac5d-45d5-a94d-a5aaecbe4730) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 14 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

