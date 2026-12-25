---
layout: default
title: Fluticasone
parent: 僅模型預測 (L5)
nav_order: 117
evidence_level: L5
indication_count: 3
monitor_inn: "Fluticasone"
predicted_indications: ["migraine disorder", "Prinzmetal angina", "migraine with brainstem aura"]
last_modified_at: 2026-11-20
description: "Fluticasone：預測新適應症為偏頭痛 (Migraine Disorder)（證據等級 L5）。原適應症：抗炎性皮質固醇（外用）"
---

# Fluticasone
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

## Fluticasone：從抗炎性皮質類固醇到偏頭痛
{: .text-alpha }

## 一句話總結

Fluticasone（丙酸氟替皮質醇）是一種糖皮質素，在台灣已用於過敏性鼻炎、氣喘與慢性阻塞性肺病（複方）及發炎性皮膚病等。
TxGNN 模型預測它可能對**偏頭痛 (Migraine Disorder)** 有效，但目前**沒有臨床試驗**，僅有 **1 篇文獻**，且該文獻是鼻用類固醇神經精神不良反應的回顧，並非療效證據，因此支持度非常薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 抗炎性皮質固醇（外用） |
| 預測新適應症 | 偏頭痛 (Migraine Disorder) |
| TxGNN 預測分數 | 0.9920 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 35 張／共 58 張） |
| 許可證數 | 58 張（有效單方 22／有效複方 13／已過期 1／已註銷 22） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Fluticasone 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Fluticasone propionate 為一種具抗發炎活性的合成三氟化皮質類固醇。體外試驗顯示，fluticasone propionate 對人類糖皮質激素受體的結合親和力為 dexamethasone 的 18 倍，約為 beclomethasone-17-monopropionate（BMP，即 beclomethasone dipropionate 的活性代謝物）的兩倍，並為 budesonide 的 3 倍以上。」英文原文："Fluticasone propionate is a synthetic trifluorinated corticosteroid with anti-inflammatory activity. Fluticasone propionate has been shown in vitro to exhibit a binding affinity for the human glucocorticoid receptor that is 18 times that of dexamethasone, almost twice that of beclomethasone-17-monopropionate (BMP), the active metabolite of beclomethasone dipropionate, and over 3 times that of budesonide."（[DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2)，版本日期 2026-10-23；查閱日期 2026-11-19）。根據已知資訊，Fluticasone 是具有抗發炎活性的糖皮質素，已在過敏性鼻炎、氣喘及發炎性皮膚病中證實療效。

理論上，糖皮質素可能調節神經源性發炎，而神經源性發炎被認為與偏頭痛的病理有關。不過這只是推論，目前沒有臨床前或臨床資料直接支持。

需要特別留意：唯一檢索到的文獻討論的是鼻用類固醇的神經精神副作用，反而提醒此類藥物可能有神經方面的安全疑慮，不能視為支持療效。

此外，同一份預測清單中的其他高分項目（如變異型心絞痛、畸胎瘤、外生骨疣等）多半缺乏合理的機轉連結，顯示 TxGNN 分數高不等於臨床上可行。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [18681087](https://pubmed.ncbi.nlm.nih.gov/18681087/) | 2008 | Review | Annals of Allergy, Asthma & Immunology | 回顧世界衛生組織國際藥物安全監視計畫資料，指出鼻用類固醇使用期間出現一群神經精神異常的通報。此為安全性回顧，非偏頭痛療效證據。 |

---

<!-- review:begin tw-lt-20261225-fluticasone-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Fluticasone 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01475721](https://clinicaltrials.gov/study/NCT01475721) | SAS115359: A 6-month Study to Assess the Safety and Benefit of Inhaled Fluticasone Propionate/Salmeterol Combination Compared With Inhaled Fluticasone… | Phase 4 | Completed | 11751 | GSK Investigational Site | 2011-11-18 – 2015-06-23 |
| [NCT01462344](https://clinicaltrials.gov/study/NCT01462344) | 6-month Safety and Benefit Study of ADVAIR in Children 4-11 Years Old | Phase 4 | Completed | 6250 | GSK Investigational Site | 2011-11-17 – 2015-11-03 |
| [NCT00975195](https://clinicaltrials.gov/study/NCT00975195) | Inhaled Corticosteroid Withdrawal in Patients With Chronic Obstructive Pulmonary Disease | Phase 4 | Completed | 2488 | 352.2046.88607 Boehringer Ingelheim Investigational Site · 352.2046.88608 Boehringer Ingelheim Investigational Site · 352.2046.88606 Boehringer Ingelheim Investigational Site 等 3 家 | 2009-02 – 2013-07 |
| [NCT06372496](https://clinicaltrials.gov/study/NCT06372496) | Pragmatic Open - Label Randomized Clinical Trial of FF/UMEC/VI vs Non-ellipta Usual Care ICS-LABA for Adult Participants With Uncontrolled Asthma | Phase 4 | Active Not Recruiting | 1358 | GSK Investigational Site | 2024-04-16 – 2027-06-14 |
| [NCT02516592](https://clinicaltrials.gov/study/NCT02516592) | Assessment of Switching From Salmeterol/Fluticasone to Indacaterol/Glycopyrronium in a symtomaticCOPD Patient Cohort | Phase 4 | Completed | 500 | Novartis Investigative Site | 2015-10-13 – 2017-05-04 |
| [NCT02546349](https://clinicaltrials.gov/study/NCT02546349) | Exhaled NO Based Treatment of Chronic Obstructive Pulmonary Disease (COPD), ICS/LABA Versus LAMA | Phase 4 | Unknown | 143 | Taipei Veterans General Hospital | 2014-07 – 2016-01 |
| [NCT01131806](https://clinicaltrials.gov/study/NCT01131806) | Comparing Treatment Efficacy With HD/MD Flu Plus Sal in Chronic Obstructive Pulmonary Disease (COPD) Patients | Phase 4 | Unknown | 124 | Chest department, Veteran General Hospital-TAIPEI | 2009-12 – 2011-04 |
| [NCT01657487](https://clinicaltrials.gov/study/NCT01657487) | Comparing Treatment Efficacy With High and Medium Dose of Fluticasone in Combination With Salmeterol in COPD Patients | Phase 4 | Unknown | 120 | Far Eastern Memorial Hospital | 2010-04 – 2012-12 |
| [NCT01313676](https://clinicaltrials.gov/study/NCT01313676) | Study to Evaluate the Effect of Fluticasone Furoate/Vilanterol on Survival in Subjects With Chronic Obstructive Pulmonary Disease | Phase 3 | Completed | 16568 | GSK Investigational Site | 2011-01-25 – 2015-07-15 |
| [NCT00268216](https://clinicaltrials.gov/study/NCT00268216) | Survival Of Subjects With Chronic Obstructive Pulmonary Disease (COPD) | Phase 3 | Completed | 6228 | GSK Investigational Site | 2000-09 – 2005-11 |
| [NCT02105974](https://clinicaltrials.gov/study/NCT02105974) | Study Evaluating the Efficacy and Safety of Fluticasone Furoate/Vilanterol Inhalation Powder (FF/VI) Compared With Vilanterol Inhalation Powder (VI) i… | Phase 3 | Completed | 1621 | GSK Investigational Site | 2014-04-07 – 2015-07-08 |
| [NCT03158311](https://clinicaltrials.gov/study/NCT03158311) | Study to Compare QVM149 and Free Triple Combination of Salmeterol/Fluticasone + Tiotropium | Phase 3 | Completed | 1426 | Novartis Investigative Site | 2018-02-05 – 2019-07-19 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 20 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-fluticasone-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Fluticasone 的不重複許可證共 **58 張**：有效單方 22 張、有效複方 13 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 22 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（22 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第046318號 | 膚益舒軟膏 0.005% | 軟膏劑 | 瑞士藥廠股份有限公司 | 2029/06/15 | 緩解皮膚病之發炎以及搔癢症狀，如:溼疹，包括異位性、初期和盤狀溼疹;牛皮癬(不包括蔓延性之牛皮癬);神經性皮膚病，包括單純苔癬;扁平苔癬、皮脂漏皮膚炎、接觸性過敏反應、盤狀性紅斑性… |
| 衛署藥製字第046321號 | 膚益舒乳膏 0.05% | 乳膏劑 | 瑞士藥廠股份有限公司 | 2029/06/16 | 緩解皮膚病之發炎以及搔癢症狀。如：溼疹，包括異位性、初期和盤狀溼疹；結節性癢疹；乾癬(不包括廣泛性板塊之乾癬)、神經性皮膚病，包括單純苔癬；扁平苔癬、脂漏性皮膚炎、接觸性過敏反應、… |
| 衛署藥製字第047028號 | 悠得爽乳膏 | 乳膏劑 | 瑩碩生技醫藥股份有限公司 | 2030/01/20 | 緩解皮膚病之發炎以及搔癢症狀。如:溼疹、包括異位性、初期和盤狀溼疹;結節性癢疹;乾癬(不包括廣泛性板魂之乾癬)、神經性皮膚炎、包括單純苔癬、扁平苔癬、脂漏性皮膚炎、接觸性過敏反應、… |
| 衛署藥製字第047834號 | 悠得爽軟膏0.005% | 軟膏劑 | 瑩碩生技醫藥股份有限公司 | 2031/02/21 | 緩解皮膚病之發炎以及搔癢症狀，如：溼疹，包括異位性、初期和盤狀溼疹；牛皮癬(不包括蔓延性斑之牛皮癬)；神經性皮膚病，包括單純苔癬；扁平苔癬、皮脂漏皮膚炎、接觸性過敏反應、盤狀性紅斑… |
| 衛署藥製字第047977號 | "羅得" 膚可松乳膏 | 乳膏劑 | 羅得化學製藥股份有限公司 | 2031/05/09 | 緩解皮膚病之發炎以及搔癢症狀。如:溼疹、包括異位性、初期和盤狀溼疹;結節性癢疹;乾癬(不包括廣泛性板塊之乾癬)、神經性皮膚炎、包括單純苔癬、扁平苔癬、脂漏性皮膚炎、接觸性過敏反應、… |
| 衛署藥製字第048505號 | "十全" 全佳膚乳膏 | 乳膏劑 | 十全實業股份有限公司 | 2032/01/09 | 緩解皮膚病之發炎以及搔癢症狀，如：溼疹、包括異位性、初期和盤狀溼疹；結節性癢疹；乾癬(不包括廣泛性板塊之乾癬)；神經性皮膚炎，包括單純苔癬；扁平苔癬、脂漏性皮膚炎、接觸性過敏反應、… |
| 衛署藥製字第048582號 | "羅得"可安軟膏 | 軟膏劑 | 羅得化學製藥股份有限公司 | 2032/02/07 | 緩解皮膚病之發炎以及搔癢症狀，如：濕疹，包括異位性、初期和盤狀濕疹；牛皮癬(不包括蔓延性斑之牛皮癬)；神經性皮膚病，包括單純苔癬；扁平苔癬、皮脂漏皮膚炎、接觸性過敏反應、盤狀性紅斑… |
| 衛署藥製字第049274號 | 益膚敏乳膏 0.05% | 乳膏劑 | 意欣國際有限公司 | 2028/02/01 | 緩解皮膚病之發炎及搔癢症狀，如：溼疹，包括異位性、初期和盤狀溼疹；結節性癢疹；乾癬(不包括廣泛性板塊之乾癬)、神經性皮膚炎，包括單純苔蘚、扁平苔蘚、脂漏性皮膚炎、接觸性過敏反應、圓… |
| 衛署藥製字第049338號 | 德敏妍 乳膏 | 乳膏劑 | 壽元化學工業股份有限公司 | 2028/03/24 | 緩解皮膚病之發炎以及搔癢症狀，如：溼疹，包括異位性、初期和盤狀溼疹；結節性癢疹；乾癬(不包括廣泛性板塊之乾癬)；神經性皮膚炎，包括單純苔癬；扁平苔癬、脂漏性皮膚炎、接觸性過敏反應、… |
| 衛署藥製字第049864號 | 膚敏淨乳膏 0.05% | 乳膏劑 | 明德製藥股份有限公司 | 2028/12/22 | 緩解皮膚病之發炎以及搔癢症狀。如：溼疹、包括異位性、初期和盤狀濕疹；結節性癢疹；乾癬(不包括廣泛性版塊之乾癬)、神經性皮膚病，包括單純苔癬；扁平苔癬、脂漏性皮膚炎、接觸性過敏反應、… |
| 衛署藥輸字第021477號 | 歐治鼻舒敏抗過敏鼻噴劑 | 鼻用噴液懸浮劑 | 英商赫力昂股份有限公司台灣分公司 | 2031/12/23 | 暫時緩解已經醫師診斷之過敏性鼻炎或其他上呼吸道過敏相關症狀：鼻塞、流鼻水、打噴嚏、鼻搔癢、眼睛癢、流眼淚。 |
| 衛署藥輸字第021921號 | 輔舒酮ＴＭ準納ＴＭ乾粉吸入劑２５０微公克／ＤＯＳＥ | 乾粉吸入劑 | 荷商葛蘭素史克藥廠股份有限公司台灣分公司 | 2027/10/15 | 用於預防性治療成人及兒童氣喘。 |
| 衛署藥輸字第023755號 | 輔舒酮 優氟 吸入劑５０微公克／劑量 | 口腔吸入劑 | 荷商葛蘭素史克藥廠股份有限公司台灣分公司 | 2028/06/20 | 用於預防性治療成人及兒童氣喘。 |
| 衛署藥輸字第024877號 | 艾敏釋鼻用噴液懸浮劑 | 鼻用懸液劑 | 荷商葛蘭素史克藥廠股份有限公司台灣分公司 | 2028/09/03 | 治療2歲以上的兒童、青少年與成人的過敏性鼻炎。 |
| 衛署藥輸字第025961號 | 丙酸氟替卡松 | （粉） | 新雙隆生技股份有限公司 | 2028/03/27 | 緩解皮膚病之發炎以及搔癢症狀用藥。 |
| 衛部藥製字第059738號 | 康利舒冒舒敏鼻噴劑 | 鼻用噴液懸浮劑 | 優良生技醫藥股份有限公司 | 2027/07/24 | 暫時緩解已經醫師診斷之過敏性鼻炎或其他上呼吸道過敏相關症狀：鼻塞、流鼻水、打噴嚏、鼻搔癢、眼睛癢、流眼淚。 |
| 衛部藥製字第060471號 | 膚提舒乳膏0.05% | 乳膏劑 | 中生生技製藥股份有限公司淡水廠 | 2030/04/06 | 發炎性皮膚病之治療。Fluticasone Propionate乳膏為一種供成人、兒童以及滿3個月嬰幼童使用的有效外用皮質類固醇，用於對皮質類固醇有反應的皮膚病，緩解皮膚病之發炎以… |
| 衛部藥製字第061525號 | 輔停敏鼻用噴液懸浮劑 27.5微公克/劑量 | 鼻用懸液劑 | 健喬信元醫藥生技股份有限公司 | 2028/11/28 | 治療2歲以上的兒童、青少年與成人的過敏性鼻炎。 |
| 衛部藥輸字第027974號 | 丙酸氟替皮質醇 | （粉） | 東譽興業股份有限公司 | 2030/10/13 | 抗炎性皮質固醇（外用） |
| 衛部藥輸字第028479號 | 氟去氫皮質醇硫酯.糠酸酯 | （粉） | 盛佳國際股份有限公司 | 2028/05/05 | 過敏性鼻炎 |
| 衛部藥輸字第028911號 | 氟替皮質醇丙酸酯 | （粉） | 盛佳國際股份有限公司 | 2030/03/06 | 抗炎皮質固醇 |
| 衛部藥陸輸字第000836號 | 丙酸氟替皮質醇 | （粉） | 菩鏹股份有限公司 | 2028/05/14 | 抗炎性皮質固醇(外用) |

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（13 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛署藥輸字第023202號 | 使肺泰１００準納　乾粉吸入劑 | SALMETEROL XINAFOATE MICRONIZED、FLUTICASONE PROPIONATE MICRO… | 口腔吸入劑 | STRETIDE適用於可逆性呼吸道阻塞疾病(ROAD)之常規治療，包括適合使用支氣管擴張劑及皮質類固醇組合療法之患有氣喘的兒童與成人。這可能包括：正在使用長效乙型作用劑(β-AGO… |
| 衛署藥輸字第023203號 | 使肺泰２５０準納乾粉吸入劑 | SALMETEROL XINAFOATE MICRONIZED、FLUTICASONE PROPIONATE MICRO… | 粉狀吸入劑 | STRETIDE適用於可逆性呼吸道阻塞疾病(ROAD)之常規治療，包括適合使用支氣管擴張劑及皮質類固醇組合療法之患有氣喘的兒童與成人。這可能包括：正在使用長效乙型作用劑(β-AGO… |
| 衛署藥輸字第023480號 | 使肺泰50優氟吸入劑 | FLUTICASONE PROPIONATE MICRONIZED、SALMETEROL XINAFOATE MICRO… | 口腔吸入劑 | SERETIDE適用於可逆性呼吸道阻塞疾病(ROAD)之常規治療，包括適合使用支氣管擴張劑及皮質類固醇組合療法的兒童與成人。這可能包括正在使用長效乙型作用劑(β-AGONIST)及… |
| 衛署藥輸字第023481號 | 使肺泰250優氟吸入劑 | SALMETEROL XINAFOATE MICRONIZED、FLUTICASONE PROPIONATE MICRO… | 口腔吸入劑 | SERETIDE適用於可逆性呼吸道阻塞疾病(ROAD)之常規治療，包括適合使用支氣管擴張劑及皮質類固醇組合療法之患有氣喘的兒童與成人。這可能包括：正在使用長效乙型作用劑(β-AGO… |
| 衛署藥輸字第023482號 | 使肺泰125優氟吸入劑 | SALMETEROL XINAFOATE MICRONIZED、FLUTICASONE PROPIONATE MICRO… | 口腔吸入劑 | SERETIDE適用於可逆性呼吸道阻塞疾病(ROAD)之常規治療，包括適合使用支氣管擴張劑及皮質類固醇組合療法之患有氣喘的兒童與成人。這可能包括：正在使用長效乙型作用劑(β-AGO… |
| 衛署藥輸字第024849號 | 使肺泰 50/500 準納乾粉吸入劑 | FLUTICASONE PROPIONATE MICRONIZED、SALMETEROL XINAFOATE MICRO… | 乾粉吸入劑 | 成人及12歲以上青少年之嚴重氣喘及中至重度(FEV1<60%)慢性阻塞性肺部疾病之維持性治療。 |
| 衛部藥製字第060851號 | "健喬"帝伏寧137/50定量鼻噴懸液劑 | FLUTICASONE PROPIONATE MICRONIZED、AZELASTINE HYDROCHLORIDE | 鼻用懸液劑 | 本品適用於治療6歲以上兒童及成人之中度至重度過敏性鼻炎的相關症狀。 |
| 衛部藥製字第062105號 | 欣輔寧137/50定量鼻用噴霧劑 | AZELASTINE HYDROCHLORIDE、FLUTICASONE PROPIONATE MICRONIZED | 鼻用懸液劑 | 本品適用於治療6歲以上兒童及成人之中度至重度過敏性鼻炎的相關症狀。 |
| 衛部藥輸字第026318號 | 潤娃易利達92/22 mcg乾粉吸入劑 | Fluticasone furoate (micronised)、Vilanterol trifenatate (mic… | 乾粉吸入劑 | 1.慢性阻塞性肺病的維持治療：適用於慢性阻塞性肺病(COPD)病人的維持治療。降低有惡化病史病人之COPD惡化。 2.氣喘的維持治療：適用於適合使用吸入型皮質類固醇及長效β2 作用… |
| 衛部藥輸字第027034號 | 潤娃易利達184/22 mcg 乾粉吸入劑 | Vilanterol trifenatate (micronised)、Fluticasone furoate (mic… | 乾粉吸入劑 | 治療適合使用吸入型皮質類固醇及長效β2作用劑合併治療的18歲及以上氣喘病人。 |
| 衛部藥輸字第027395號 | 肺樂喜易利達92/55/22 mcg乾粉吸入劑 | Vilanterol trifenatate (micronised)、Umeclidinium bromide (mi… | 乾粉吸入劑 | 1. 慢性阻塞性肺病維持治療：適用於已接受吸入性皮質類固醇與長效β2作用劑合併治療，或已定期使用兩種吸入型長效支氣管擴張劑合併治療，而仍控制不佳的慢性阻塞性肺病(COPD)病人，以… |
| 衛部藥輸字第027767號 | 吸洛復250定量噴霧吸入劑 | FLUTICASONE PROPIONATE、SALMETEROL | 口腔吸入劑 | 適用於可逆性呼吸道阻塞疾病(ROAD)之常規治療，包括適合使用支氣管擴張劑及皮質類固醇組合療法之患有氣喘的兒童與成人。這可能包括：正在使用長效乙型作用劑(ß-AGONIST)及吸入… |
| 衛部藥輸字第028240號 | 肺樂喜易利達184/55/22 mcg 乾粉吸入劑 | Umeclidinium bromide (micronised)、Fluticasone furoate (micro… | 乾粉吸入劑 | 適用於併用吸入性長效型β2-腎上腺受體作用劑和吸入性皮質類固醇治療氣喘仍控制不佳的成年病人，做為氣喘維持治療。 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛署藥製字第040259號</td><td>克廷膚乳膏０．０５％（氟梯卡松）</td><td>FLUTICASONE PROPIONATE</td><td>2006/09/06</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（22 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第040364號</td><td>克延膚軟膏０．００５％（氟梯卡松）</td><td>FLUTICASONE PROPIONATE</td><td>2013/04/08</td></tr><tr><td>衛署藥輸字第021475號</td><td>輔舒酮　吸入劑２５０微公克／ＤＯＳＥ</td><td>FLUTICASONE PROPIONATE</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第021476號</td><td>輔舒酮　吸入劑５０微公克／DOSE</td><td>FLUTICASONE PROPIONATE</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第021922號</td><td>輔舒銅ＴＭ準納ＴＭ乾粉吸入劑５０微公克／DOSE</td><td>FLUTICASONE PROPIONATE</td><td>2016/05/30</td></tr><tr><td>衛署藥輸字第021923號</td><td>輔舒銅ＴＭ準納ＴＭ乾粉吸入劑５００微公克／ＤＯＳＥ</td><td>FLUTICASONE PROPIONATE</td><td>2017/02/13</td></tr><tr><td>衛署藥輸字第022792號</td><td>輔舒酮　呼吸溶液劑０．５公絲/２公撮</td><td>FLUTICASONE PROPIONATE</td><td>2017/02/13</td></tr><tr><td>衛署藥輸字第022793號</td><td>輔舒酮　呼吸溶液劑　２毫克/２毫升</td><td>FLUTICASONE PROPIONATE</td><td>2024/06/12</td></tr><tr><td>衛署藥輸字第023273號</td><td>輔舒良　鼻用滴劑４００ＭＣＧ</td><td>FLUTICASONE PROPIONATE</td><td>2017/02/13</td></tr><tr><td>衛署藥輸字第023753號</td><td>輔舒酮優氟吸入劑２５０微公克／劑量</td><td>FLUTICASONE PROPIONATE MICRONIZED</td><td>2016/05/30</td></tr><tr><td>衛署藥輸字第023773號</td><td>克廷膚乳膏 0.05% (氟梯卡松)</td><td>FLUTICASONE PROPIONATE</td><td>2018/12/03</td></tr><tr><td>衛部藥輸字第026253號</td><td>優游50優氟吸入劑</td><td>SALMETEROL XINAFOATE MICRONIZED、FLUTICASONE PROPIONATE MICRO…</td><td>2018/12/03</td></tr><tr><td>衛部藥輸字第026254號</td><td>優游125優氟吸入劑</td><td>FLUTICASONE PROPIONATE MICRONIZED、SALMETEROL XINAFOATE MICRO…</td><td>2018/12/03</td></tr><tr><td>衛部藥輸字第026255號</td><td>優游250優氟吸入劑</td><td>SALMETEROL XINAFOATE MICRONIZED、FLUTICASONE PROPIONATE MICRO…</td><td>2018/12/03</td></tr><tr><td>衛部藥輸字第026343號</td><td>呼特康50/5微克加壓驅動懸浮吸入劑</td><td>FORMOTEROL FUMARATE DIHYDRATE、FLUTICASONE PROPIONATE</td><td>2023/03/24</td></tr><tr><td>衛部藥輸字第026344號</td><td>呼特康250/10微克加壓驅動懸浮吸入劑</td><td>FLUTICASONE PROPIONATE、FORMOTEROL FUMARATE DIHYDRATE</td><td>2023/03/21</td></tr><tr><td>衛部藥輸字第026345號</td><td>呼特康125/5微克加壓驅動懸浮吸入劑</td><td>FLUTICASONE PROPIONATE、FORMOTEROL FUMARATE DIHYDRATE</td><td>2023/03/13</td></tr><tr><td>衛部藥輸字第026650號</td><td>肺服欣乾粉吸入劑50微克/500微克</td><td>FLUTICASONE PROPIONATE、SALMETEROL XINAFOATE</td><td>2020/09/07</td></tr><tr><td>衛部藥輸字第026824號</td><td>肺服欣乾粉吸入劑50微克/250微克</td><td>FLUTICASONE PROPIONATE、SALMETEROL XINAFOATE</td><td>2020/09/07</td></tr><tr><td>衛部藥輸字第027128號</td><td>丙酸氟替皮質醇</td><td>Fluticasone Propionate</td><td>2024/09/27</td></tr><tr><td>衛部藥輸字第027681號</td><td>鼻適暢137/50定量鼻用噴霧劑</td><td>AZELASTINE HYDROCHLORIDE、FLUTICASONE PROPIONATE</td><td>2025/08/15</td></tr><tr><td>衛部藥輸字第028035號</td><td>順肺坦250定量加壓驅動懸浮吸入劑</td><td>FLUTICASONE PROPIONATE、SALMETEROL XINAFOATE</td><td>2025/08/18</td></tr><tr><td>衛部藥輸字第028036號</td><td>順肺坦125定量加壓驅動懸浮吸入劑</td><td>SALMETEROL XINAFOATE、FLUTICASONE PROPIONATE</td><td>2025/08/15</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-fluticasone-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Fluticasone 的資料共有 58 張許可證，其中現行有效 35 張、已註銷 22 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 乳膏劑 | 8 |
| 劑型 | 乾粉吸入劑 | 6 |
| 劑型 | 口腔吸入劑 | 6 |
| 劑型 | （粉） | 5 |
| 劑型 | 鼻用懸液劑 | 4 |
| 劑型 | 軟膏劑 | 3 |
| 劑型 | 鼻用噴液懸浮劑 | 2 |
| 劑型 | 粉狀吸入劑 | 1 |
| 許可證持有藥商 | 荷商葛蘭素史克藥廠股份有限公司台灣分公司 | 13 |
| 許可證持有藥商 | 瑞士藥廠股份有限公司 | 2 |
| 許可證持有藥商 | 瑩碩生技醫藥股份有限公司 | 2 |
| 許可證持有藥商 | 羅得化學製藥股份有限公司 | 2 |
| 許可證持有藥商 | 健喬信元醫藥生技股份有限公司 | 2 |
| 許可證持有藥商 | 其餘 13 種 | 14 |
| 單複方 | 單方 | 22 |
| 單複方 | 複方 | 13 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 35 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-fluticasone-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共收錄 474 筆交互作用，以下為部分主要項目：
  - **Clarithromycin**：嚴重 (Major)
  - **Aprepitant**：中度 (Moderate)
  - **Insulin human（吸入型速效）**：中度 (Moderate)
  - 其餘多項（如 Triamcinolone、Prednisone、Simvastatin 等）等級未明

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 偏頭痛適應症目前僅有模型預測，沒有臨床試驗，唯一文獻是安全性回顧而非療效證據，證據等級為 L5。
- 缺乏作用機轉資料，且鼻用類固醇有神經精神不良反應的通報，不宜貿然推進。

**若要推進需要：**
- 取得完整的作用機轉資料，並建立糖皮質素與偏頭痛神經源性發炎之間的機轉假說
- 進行系統性文獻回顧，確認是否有類固醇用於偏頭痛的既有證據
- 進行前臨床或小規模探索性研究，驗證療效訊號
- 釐清給藥途徑的可行性（目前台灣劑型為吸入、鼻用、外用），並評估神經精神與全身性安全風險

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 「肺服欣乾粉吸入劑」為複方且已註銷 | 已由程式化許可證表取代（原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Xhance (fluticasone propionate) prescribing information, Paratek Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=44fcea33-8cfa-3a5c-e063-6394a90aafb2) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 35 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

