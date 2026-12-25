---
layout: default
title: Pravastatin
parent: 高證據等級 (L1-L2)
nav_order: 229
evidence_level: L2
indication_count: 6
monitor_inn: "Pravastatin"
predicted_indications: ["HIV infectious disease", "neurodevelopmental disorder with ataxic gait, absent speech, and decreased cortical white matter", "simian immunodeficiency virus infection", "feline acquired immunodeficiency syndrome", "hypoalphalipoproteinemia", "cholesterol-ester transfer protein deficiency"]
last_modified_at: 2026-11-20
description: "Pravastatin：預測新適應症為HIV 感染 (HIV infectious disease)（證據等級 L2）。原適應症：高脂血症、家族性高膽固醇血症"
---

# Pravastatin
{: .fs-9 }

證據等級: **L2** | 預測適應症: **6** 個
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

## Pravastatin：HMG-CoA 還原酶抑制劑（史他汀類降血脂藥） → HIV 感染 (HIV infectious disease)
{: .text-alpha }

## 一句話總結

Pravastatin 是史他汀類降血脂藥，在台灣已有多張許可證。
TxGNN 模型預測它可能對 **HIV 感染 (HIV infectious disease)** 相關族群有幫助，
目前有 **12 個臨床試驗**和 **20 篇文獻**與此方向相關，但證據主要支持「HIV 相關血脂異常與心血管風險管理」，而非抗病毒作用。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 高脂血症、家族性高膽固醇血症。; 1.高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充分降低膽固醇之情況下，可併用PRAVASTATIN SODIUM 以降低血中升高之總膽固醇與低密度脂蛋白質。2.初發性預防：對於患有高膽固醇血症但無明顯冠狀動脈心臟病之病人，可降低心肌梗塞之初次發作及因冠狀動脈心臟疾病致死之風險。3.再發性預防：對於曾患有明顯冠狀動脈心臟疾病之病人，可降低心肌梗塞之重複發生、因冠狀動脈心臟疾病致死、需要心臟血管重建心術、及發生中風或暫時性缺血發作之風險。4.可降低因接受心臟移 |
| 預測新適應症 | HIV 感染 (HIV infectious disease) |
| TxGNN 預測分數 | 0.9974 |
| 證據等級 | L2 |
| 台灣上市 | 上市中（有效許可證 25 張／共 36 張） |
| 許可證數 | 36 張（有效單方 24／有效複方 1／已註銷 11） |
| 建議決策 | Proceed with Guardrails |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Pravastatin 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Pravastatin 是 HMG-CoA 還原酶的可逆性抑制劑，此酶為將 HMG-CoA 轉化為 mevalonate（膽固醇的前驅物）的速率限制酶。」英文原文："Pravastatin is a reversible inhibitor of HMG-CoA reductase, the rate-limiting enzyme that converts HMG-CoA to mevalonate, a precursor of cholesterol."（[DailyMed: pravastatin sodium prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=be592e98-8a17-4c18-99b8-0f3a67000e2d)，版本日期 2026-10-23；查閱日期 2026-11-19）。根據已知資訊，Pravastatin 屬於 HMG-CoA 還原酶抑制劑（史他汀類），可降低低密度脂蛋白膽固醇，並具有抗發炎與改善血管內皮功能的作用。

HIV 感染者在接受蛋白酶抑制劑等抗病毒治療後，常出現血脂異常並增加心血管疾病風險。因此 Pravastatin 在機轉上可用於處理 HIV 相關的血脂異常與心血管風險。需要特別說明的是，目前沒有證據顯示它對 HIV 病毒本身具有抗病毒活性，實際可支持的用途是 HIV 相關血脂異常，而非 HIV 感染的直接治療。

在藥物動力學上，Pravastatin 不依賴 CYP3A4 代謝，與部分其他史他汀相比，和抗病毒藥物的交互作用較少；但 darunavir/ritonavir 仍可能提高其血中濃度，需要監測。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00006412](https://clinicaltrials.gov/study/NCT00006412) | Phase 3 | 完成 | 630 | 比較 fenofibrate 與 pravastatin 用於 HIV 感染者血脂異常的安全性與療效 |
| [NCT00227500](https://clinicaltrials.gov/study/NCT00227500) | Phase 4 | 完成 | 40 | 隨機、安慰劑對照，評估 pravastatin 用於接受蛋白酶抑制劑治療之 HIV 高血脂患者 |
| [NCT00221754](https://clinicaltrials.gov/study/NCT00221754) | Phase 2 | 完成 | 21 | 隨機雙盲，評估 pravastatin 用於接受 HAART 且高膽固醇的 HIV 患者 |
| [NCT00117494](https://clinicaltrials.gov/study/NCT00117494) | Phase 4 | 完成 | 86 | 比較 rosuvastatin 與 pravastatin 用於接受抗反轉錄病毒治療的血脂異常患者 |
| [NCT00843661](https://clinicaltrials.gov/study/NCT00843661) | Phase 4 | 未知 | 60 | ezetimibe 加 fenofibrate 對比 pravastatin 單方，用於接受蛋白酶抑制劑的 HIV 患者 |
| [NCT02841774](https://clinicaltrials.gov/study/NCT02841774) | Phase 2 | 完成 | 10 | 中劑量 pravastatin 對比高劑量 rosuvastatin，用於合併冠心病的 HIV 感染者 |
| [NCT00630734](https://clinicaltrials.gov/study/NCT00630734) | Phase 4 | 完成 | 32 | darunavir/ritonavir 與 pravastatin 交互作用的藥物基因學研究（SLCO1B1） |
| [NCT00665717](https://clinicaltrials.gov/study/NCT00665717) | Phase 1 | 完成 | 24 | raltegravir 對 pravastatin 藥物動力學的影響（健康受試者） |
| [NCT00017758](https://clinicaltrials.gov/study/NCT00017758) | Phase 1 | 完成 | 56 | efavirenz 與 nelfinavir 對史他汀類藥物動力學的影響 |
| [NCT00000941](https://clinicaltrials.gov/study/NCT00000941) | Phase 1 | 完成 | 56 | 蛋白酶抑制劑與降血脂藥物的藥物動力學交互作用 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [26148680](https://pubmed.ncbi.nlm.nih.gov/26148680/) | 2015 | RCT | BMC Res Notes | 比較 pravastatin 40 mg、植物固醇及合併治療對 HIV 感染者血脂的影響 |
| [16603852](https://pubmed.ncbi.nlm.nih.gov/16603852/) | 2006 | RCT | AIDS | 隨機安慰劑對照，評估 pravastatin 對接受蛋白酶抑制劑之 HIV 男性的身體組成與心血管標記 |
| [25907504](https://pubmed.ncbi.nlm.nih.gov/25907504/) | 2015 | 統合分析 | Am J Cardiol | 系統性回顧史他汀用於 HIV 感染者的效用 |
| [26851703](https://pubmed.ncbi.nlm.nih.gov/26851703/) | 2016 | 統合分析 | Eur Heart J | 比較各史他汀用於 HIV 陽性者初級預防的安全性與療效 |
| [22770622](https://pubmed.ncbi.nlm.nih.gov/22770622/) | 2012 | Review | Expert Opin Pharmacother | 史他汀治療 HIV 相關血脂異常的安全性與效果 |
| [28364370](https://pubmed.ncbi.nlm.nih.gov/28364370/) | 2017 | 建議文件 | Am J Cardiovasc Drugs | 史他汀與 HIV 藥物交互作用的處置建議 |
| [23703578](https://pubmed.ncbi.nlm.nih.gov/23703578/) | 2013 | Review | Clin Pharmacokinet | 史他汀與抗病毒蛋白酶抑制劑的交互作用 |
| [32240298](https://pubmed.ncbi.nlm.nih.gov/32240298/) | 2020 | 實務研究 | J Antimicrob Chemother | 抗反轉錄病毒藥物與史他汀交互作用的真實世界處置 |
| [28252528](https://pubmed.ncbi.nlm.nih.gov/28252528/) | 2017 | 臨床研究 | AIDS | 比較 pitavastatin 與 pravastatin 對 HIV 免疫活化與動脈發炎標記的影響 |
| [14727985](https://pubmed.ncbi.nlm.nih.gov/14727985/) | 2002 | Review | Am J Cardiovasc Drugs | 蛋白酶抑制劑相關高血脂症的處置 |

<!-- review:begin tw-lt-20261225-pravastatin-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Pravastatin 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01816997](https://clinicaltrials.gov/study/NCT01816997) | The Statins on Glucose Homeostasis in Subjects With Impaired Fasting Glucose | Phase 4 | Unknown | 160 | Taipei Veterans General Hospital | 2012-01 – 2022-12 |
| [NCT03510884](https://clinicaltrials.gov/study/NCT03510884) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Heterozygous Familial Hypercholesterolemia | Phase 3 | Completed | 153 | Investigational Site Number :1580001 | 2018-05-31 – 2022-08-05 |
| [NCT03510715](https://clinicaltrials.gov/study/NCT03510715) | An Efficacy and Safety Study of Alirocumab in Children and Adolescents With Homozygous Familial Hypercholesterolemia | Phase 3 | Completed | 18 | Investigational Site Number 1580001 | 2018-08-31 – 2020-02-17 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 3 筆，表上列出 3 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-pravastatin-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Pravastatin 的不重複許可證共 **36 張**：有效單方 24 張、有效複方 1 張、已註銷 11 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（24 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第046022號 | "優良"優宛錠10毫克 | 錠劑 | 優良化學製藥股份有限公司 | 2028/12/30 | 高脂血症、家族性高膽固醇血症。 |
| 衛署藥製字第046029號 | "信東" 脂樂潔錠10毫克 | 錠劑 | 信東生技股份有限公司 | 2029/01/02 | 高脂血症、家族性高膽固醇血症。 |
| 衛署藥製字第047193號 | "信東" 脂樂潔錠5毫克 | 錠劑 | 信東生技股份有限公司 | 2030/04/26 | 高脂血症、家族性高膽固醇血症。 |
| 衛署藥製字第047341號 | 美脂利錠20毫克 | 錠劑 | 瑩碩生技醫藥股份有限公司 | 2030/06/09 | 1.高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充分降低膽固醇之情況下，可併… |
| 衛署藥製字第048469號 | 勝脂錠10毫克 | 錠劑 | 永信藥品工業股份有限公司 | 2031/12/22 | 高脂血症、家族性高膽固醇血症。 |
| 衛署藥製字第048513號 | 美脂利錠40毫克 | 錠劑 | 瑩碩生技醫藥股份有限公司 | 2027/01/12 | 1.高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充分降低膽固醇之情況下，可併… |
| 衛署藥製字第048586號 | "生達" 順脂錠20毫克 | 錠劑 | 生達化學製藥股份有限公司 | 2027/02/16 | 1.高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充分降低膽固醇之情況下，可併… |
| 衛署藥製字第048644號 | 勝脂錠20毫克 | 錠劑 | 永信藥品工業股份有限公司 | 2032/03/28 | 1. 高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法（如運動）後，仍不能充分降低膽固醇之情況下，可… |
| 衛署藥製字第048681號 | 〝五洲〞降脂汀錠20毫克 | 錠劑 | 五洲製藥股份有限公司 | 2027/04/23 | 1.高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充分降低膽固醇之情況下，可併… |
| 衛署藥製字第048684號 | 勝脂 錠40毫克 | 錠劑 | 永信藥品工業股份有限公司 | 2027/04/23 | 高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法（如運動）後，仍不能充分降低膽固醇之情況下，可併用P… |
| 衛署藥製字第049021號 | “信東”脂樂潔錠20 毫克 | 錠劑 | 信東生技股份有限公司 | 2027/09/12 | 1.高血脂症： 對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充分降低膽固醇之情況下，可… |
| 衛署藥製字第049143號 | 安樂脂錠 40 毫克 | 錠劑 | 南光化學製藥股份有限公司 | 2027/11/05 | 1.高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充分降低膽固醇情況下，可並用… |
| 衛署藥製字第049454號 | “信東”脂樂潔錠 40 毫克 | 錠劑 | 信東生技股份有限公司 | 2028/05/23 | 1.高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充份降低膽固醇之情況下，可併… |
| 衛署藥製字第049503號 | 安樂脂錠 20 毫克 | 錠劑 | 南光化學製藥股份有限公司 | 2028/06/16 | 1.高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充份降低膽固醇之情況下，可併… |
| 衛署藥製字第051523號 | 抹脂錠 40 毫克 | 錠劑 | 恆振企業有限公司 | 2029/10/07 | 1.高血脂症:對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充份降低膽固醇之情況下，可並… |
| 衛署藥製字第052581號 | “永勝”降樂脂錠 40 毫克 | 錠劑 | 永勝藥品工業股份有限公司 | 2030/03/30 | 1.高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充份降低膽固醇之情況下，可並… |
| 衛署藥製字第057126號 | "生達"順脂錠40毫克 | 錠劑 | 生達化學製藥股份有限公司 | 2027/03/08 | (1)高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法（如運動）後，仍不能充分降低膽固醇之情況下，可… |
| 衛署藥製字第057741號 | "永勝"降樂脂錠20毫克 | 錠劑 | 永勝藥品工業股份有限公司 | 2027/11/19 | 1.高血脂症：對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法（如運動）後，仍不能充份降低膽固醇之情況下，可併… |
| 衛署藥輸字第023596號 | 美百樂鎮錠４０毫克 | 錠劑 | 台灣第一三共股份有限公司 | 2027/11/27 | 1.高血脂症:對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充份降低膽固醇之情況下，可並… |
| 衛署藥輸字第023597號 | 美百樂鎮錠20毫克 | 錠劑 | 台灣第一三共股份有限公司 | 2027/11/27 | 1.高血脂症:對於原發性高膽固醇血症及合併高膽固醇血症與高三酸甘油脂血症之病人，在使用低脂低膽固醇及低卡路里食物療法與其他非藥物療法(如運動)後，仍不能充份降低膽固醇之情況下，可並… |
| 衛署藥輸字第024064號 | 帕瓦斯德定鈉鹽 | （粉） | 川聖貿易股份有限公司 | 2029/09/08 | 降血脂劑。 |
| 衛署藥陸輸字第000550號 | 普伐他丁鈉 | （粉） | 日名國際藥品有限公司 | 2028/02/01 | 血脂調節劑 |
| 衛部藥陸輸字第000666號 | 普伐他丁鈉 | （粉） | 誠品貿易股份有限公司 | 2029/12/18 | 降血脂劑。 |
| 衛部藥陸輸字第000973號 | 普伐他丁鈉 | 原料藥結晶性粉末 | 宇直泰貿易股份有限公司 | 2030/12/18 | 血脂調節劑 |

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（1 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛部藥輸字第026169號 | 普脂芬膠囊40毫克/160毫克 | PRAVASTATIN SODIUM、FENOFIBRATE | 膠囊劑 | 適用於伴隨飲食和其他非藥物治療(例如運動、減重)作為輔助治療，用於具高心血管風險的混合性高血脂症成人病人，當其在使用pravastatin 40mg單一療法可充分控制LDL-C下，… |

<details><summary><strong>已註銷</strong>（11 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第043324號</td><td>"中化合成" 荼維太定鈉</td><td>PRAVASTATIN SODIUM</td><td></td></tr><tr><td>衛署藥製字第043887號</td><td>"優良" 優宛錠５毫克</td><td>PRAVASTATIN SODIUM</td><td>2023/07/24</td></tr><tr><td>衛署藥製字第044133號</td><td>美百樂鎮錠　５公絲</td><td>PRAVASTATIN SODIUM</td><td>2007/03/27</td></tr><tr><td>衛署藥製字第044139號</td><td>美百樂鎮錠１０公絲</td><td>PRAVASTATIN SODIUM</td><td>2013/10/01</td></tr><tr><td>衛署藥製字第046645號</td><td>"台灣第一三共"美百樂鎮錠20公絲</td><td>PRAVASTATIN SODIUM</td><td>2013/12/05</td></tr><tr><td>衛署藥輸字第018096號</td><td>美百樂鎮錠</td><td>PRAVASTATIN SODIUM</td><td>2004/05/11</td></tr><tr><td>衛署藥輸字第020250號</td><td>"日本第一三共" 美百樂鎮錠10公絲</td><td>PRAVASTATIN SODIUM</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第023256號</td><td>帕瓦斯德定鈉</td><td>PRAVASTATIN SODIUM</td><td>2010/08/16</td></tr><tr><td>衛署藥輸字第024297號</td><td>脂達淨錠</td><td>PRAVASTATIN SODIUM</td><td>2021/08/03</td></tr><tr><td>衛署藥陸輸字第000281號</td><td>帕瓦斯德定鈉鹽</td><td>Pravastatin Sodium</td><td>2024/05/06</td></tr><tr><td>衛部藥陸輸字第000632號</td><td>帕瓦斯德定鈉</td><td>Pravastatin Sodium</td><td>2025/03/21</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-pravastatin-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Pravastatin 的資料共有 36 張許可證，其中現行有效 25 張、已註銷 11 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 20 |
| 劑型 | （粉） | 3 |
| 劑型 | 原料藥結晶性粉末 | 1 |
| 劑型 | 膠囊劑 | 1 |
| 許可證持有藥商 | 信東生技股份有限公司 | 4 |
| 許可證持有藥商 | 永信藥品工業股份有限公司 | 3 |
| 許可證持有藥商 | 瑩碩生技醫藥股份有限公司 | 2 |
| 許可證持有藥商 | 生達化學製藥股份有限公司 | 2 |
| 許可證持有藥商 | 南光化學製藥股份有限公司 | 2 |
| 許可證持有藥商 | 其餘 10 種 | 12 |
| 單複方 | 單方 | 24 |
| 單複方 | 複方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 25 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-pravastatin-1 -->

## 安全性考量

- **藥物交互作用**：共有 239 筆交互作用紀錄，中度者包括 Metronidazole、Clarithromycin、Eluxadoline、Naltrexone、Pectin、Rosuvastatin、Simvastatin、Tinidazole。與 HIV 蛋白酶抑制劑（如 darunavir/ritonavir）併用時，Pravastatin 的暴露量可能上升，臨床試驗亦針對此交互作用進行研究。
- 其他警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
有 Phase 3 與多個 Phase 2/4 的隨機試驗，以及 RCT 與統合分析，直接研究 Pravastatin 用於 HIV 感染者的血脂異常。不過這些證據支持的是「HIV 相關血脂異常與心血管風險管理」，並非抗病毒作用，因此需設定明確的使用範圍。

**若要推進需要：**
- 明確界定目標族群為 HIV 相關血脂異常或心血管風險，而非 HIV 感染本身
- 與抗病毒藥物（特別是蛋白酶抑制劑）併用的交互作用監測計畫
- 補充詳細的作用機轉資料與完整的安全性（警語、禁忌症）資訊
- 針對 HIV 感染者的長期心血管結果與肌肉、肝臟安全性追蹤資料

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-04 | 頁首證據等級 | 報告重生後已無此錯誤（2026-10-16：報告重生後頁首依新報告為 L4，此筆記的是舊版報告的重算；原為頁首等級依總覽表重算（原 L5→L2）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: pravastatin sodium prescribing information, A-S Medication Solutions](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=be592e98-8a17-4c18-99b8-0f3a67000e2d) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 25 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 3 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

