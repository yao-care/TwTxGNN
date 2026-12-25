---
layout: default
title: Allopurinol
parent: 僅模型預測 (L5)
nav_order: 18
evidence_level: L5
indication_count: 10
monitor_inn: "Allopurinol"
predicted_indications: ["hepatic porphyria", "early-onset familial noncirrhotic portal hypertension", "idiopathic copper-associated cirrhosis", "hepatopulmonary syndrome", "hepatoportal sclerosis", "primitive portal vein thrombosis", "disorder of phenylalanine metabolism", "immune-mediated necrotizing myopathy", "antisynthetase syndrome", "idiopathic eosinophilic myositis"]
last_modified_at: 2026-11-20
description: "Allopurinol：預測新適應症為肝性紫質症 (Hepatic Porphyria)（證據等級 L5）。原適應症：痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症"
---

# Allopurinol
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

## Allopurinol：從痛風與高尿酸血症到肝性紫質症
{: .text-alpha }

## 一句話總結

Allopurinol（異嘌呤醇）是黃嘌呤氧化酶抑制劑，在台灣核准用於痛風、尿酸結石，以及癌症或化學治療所致的高尿酸血症。
TxGNN 模型預測它可能對**肝性紫質症 (Hepatic Porphyria)** 有效，但目前**沒有臨床試驗**，僅有 **2 篇間接相關文獻**（一篇假說性文章與一篇大鼠研究），證據相當薄弱。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症 |
| 預測新適應症 | 肝性紫質症 (Hepatic Porphyria) |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 42 張／共 124 張） |
| 許可證數 | 124 張（有效單方 42／有效複方 0／已過期 1／已註銷 81） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Allopurinol 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Allopurinol 是天然嘌呤鹼基次黃嘌呤的結構類似物。Allopurinol 及其代謝物 oxypurinol 抑制黃嘌呤氧化酶；該酵素負責將次黃嘌呤轉化為黃嘌呤，以及將黃嘌呤轉化為尿酸，而尿酸是人體嘌呤代謝的最終產物。」英文原文："Allopurinol is a structural analogue of the natural purine base, hypoxanthine. Allopurinol and its oxypurinol metabolite inhibitor xanthine oxidase, the enzyme responsible for the conversion of hypoxanthine to xanthine and of xanthine to uric acid, the end product of purine metabolism in humans."（[DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449)，版本日期 2022-02-18；查閱日期 2026-11-19）。已知 Allopurinol 為黃嘌呤氧化酶抑制劑，可降低尿酸生成，並減少黃嘌呤氧化酶產生的活性氧。有資料提到它可能影響肝臟血基質（heme）代謝，但這一點在本報告所整理的資料中並無直接研究支持。

肝性紫質症的核心問題是血基質合成路徑中 5-胺基乙醯丙酸合成酶（ALAS）被過度誘導。所取得的文獻中，一篇是針對 ALAS 與色胺酸 2,3-雙加氧酶的假說性文章，另一篇是 carbamazepine 對大鼠肝臟血基質代謝的研究。兩篇都沒有測試 Allopurinol 對紫質症的效果。

因此，原適應症（尿酸代謝異常）與預測的新適應症（血基質合成異常）之間的關聯，目前僅是模型預測加上推測性的代謝連結，尚無實證。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [31443750](https://pubmed.ncbi.nlm.nih.gov/31443750/) | 2019 | Review（假說） | Medical Hypotheses | 提出以色胺酸或抑制色胺酸 2,3-雙加氧酶利用血基質，來調控肝臟 ALAS，作為急性肝性紫質症的潛在療法；未測試 Allopurinol |
| [1567472](https://pubmed.ncbi.nlm.nih.gov/1567472/) | 1992 | 動物研究 | Biochemical Pharmacology | 極低劑量 carbamazepine 會加劇大鼠肝臟血基質耗竭，說明藥物誘發紫質症惡化的機轉；與 Allopurinol 無直接關係 |

以上文獻均未直接研究 Allopurinol 用於肝性紫質症。

---

<!-- review:begin tw-lt-20261225-allopurinol-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Allopurinol 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05586971](https://clinicaltrials.gov/study/NCT05586971) | Tigulixostat, Phase 3 Study, Allopurinol Controlled in Gout Patients | Phase 3 | Completed | 2202 | Chang Gung Medical Foundation - Kaohsiung Chang Gung Memorial Hospital · Chung Shan Medical University Hospital · China Medical University Hospital 等 3 家 | 2023-03-30 – 2025-05-06 |
| [NCT05818085](https://clinicaltrials.gov/study/NCT05818085) | Phase 2b/3 Study to Assess ABP-671 a Novel URAT1 Inhibitor in Participants With Gout | Phase 2/3 | Completed | 300 | Buddhist Dalin Tzu Chi General Hospital · Chang Gung Memorial Hospital CGMH · Chung Shan Medical Univ. Hospital 等 2 家 | 2023-08-11 – 2025-03-30 |
| [NCT01736514](https://clinicaltrials.gov/study/NCT01736514) | A Study to Evaluate Safety and Efficacy of Oral Febuxostat in Patients With Gout | Phase 3 | Completed | 109 | Kaohsiung City · Linkou District · Taichung 等 1 家 | 2011-03 – 2012-02 |
| [NCT06276556](https://clinicaltrials.gov/study/NCT06276556) | Extension Study of ABP-671 in Participants With Gout | Phase 2/3 | Terminated | 43 | Buddhist Dalin Tzu Chi General Hospital · Chang Gung Memorial Hospital CGMH · Chung Shan Medical Univ. Hospital 等 2 家 | 2024-04-22 – 2024-09-05 |
| [NCT00819585](https://clinicaltrials.gov/study/NCT00819585) | A Study of the Efficacy of Canakinumab in Prevention of Acute Flares in Chronic Gout Patients Initiating Allopurinol Therapy (Core Study) and a Long-t… | Phase 2 | Completed | 432 | Novartis Investigative site | 2008-12 – 2010-08 |
| [NCT05253833](https://clinicaltrials.gov/study/NCT05253833) | Phase 2 to Assess Efficacy and Safety in AR882 Alone or in Combination With Allopurinol in Patients With Tophaceous Gout | Phase 2 | Completed | 42 | Arthrosi Investigative Site (303) | 2022-08-12 – 2024-10-28 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 6 筆，表上列出 6 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-allopurinol-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Allopurinol 的不重複許可證共 **124 張**：有效單方 42 張、有效複方 0 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 81 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

<details><summary><strong>有效・單方（截至資料集日期 2026-12-22）</strong>（42 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>劑型</th><th>申請商</th><th>有效日期</th><th>核准適應症</th></tr></thead><tbody><tr><td>內衛藥製字第001595號</td><td>亞能朗膠囊</td><td>膠囊劑</td><td>永信藥品工業股份有限公司</td><td>2030/01/15</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第010582號</td><td>"華琳"蓋痛能錠</td><td>錠劑</td><td>華琳實業有限公司</td><td>2028/05/25</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症</td></tr><tr><td>衛署藥製字第012080號</td><td>拔痛酸錠</td><td>錠劑</td><td>國信藥品股份有限公司</td><td>2029/05/25</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第013433號</td><td>"明德" 安樂普利諾錠</td><td>錠劑</td><td>明德製藥股份有限公司</td><td>2029/05/25</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第014154號</td><td>"生達" 安樂普諾錠</td><td>錠劑</td><td>生達化學製藥股份有限公司</td><td>2030/01/10</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第014228號</td><td>"永信"安樂普利諾錠</td><td>錠劑</td><td>永信藥品工業股份有限公司</td><td>2030/01/25</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第016713號</td><td>"優良"痛風走錠（安樂普諾）</td><td>錠劑</td><td>優良化學製藥股份有限公司</td><td>2029/02/15</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第017962號</td><td>亞必可錠（安樂普利諾）</td><td>錠劑</td><td>婦潔藥品有限公司</td><td>2028/02/01</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第019557號</td><td>普利酸錠（安樂普利諾）</td><td>錠劑</td><td>皇佳化學製藥股份有限公司</td><td>2029/11/27</td><td>痛風症、痛風性關節炎、尿酸結石、癌症、或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第020451號</td><td>"強生"抑尿酸能錠（安樂普利諾）</td><td>錠劑</td><td>強生化學製藥廠股份有限公司</td><td>2029/05/25</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第020604號</td><td>"成大"安樂洛錠１００毫克（異嘌呤醇）</td><td>錠劑</td><td>成大藥品股份有限公司</td><td>2028/05/25</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第020894號</td><td>"杏輝" 威寧疼錠（安樂普利諾）</td><td>錠劑</td><td>杏輝藥品工業股份有限公司</td><td>2028/05/25</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第023041號</td><td>阿匹利諾錠（異嘌呤醇錠）</td><td>錠劑</td><td>臺灣汎生製藥廠股份有限公司</td><td>2029/05/25</td><td>痛風、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第036098號</td><td>"正和"治尿酸錠１００公絲（異嘌呤醇）</td><td>錠劑</td><td>正和製藥股份有限公司新營廠</td><td>2029/05/25</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第036653號</td><td>亞羅布利諾（異嘌呤醇）</td><td>（粉）</td><td>旭富製藥科技股份有限公司桃園廠</td><td>2028/08/23</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第038023號</td><td>"大豐"治尿酸痛錠100毫克(異嘌呤醇)</td><td>錠劑</td><td>大豐製藥股份有限公司</td><td>2029/08/29</td><td>痛風症、痛風性關節炎、尿路結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第039055號</td><td>"鎰浩"佑利勝膠囊１００毫克</td><td>膠囊劑</td><td>鎰浩貿易股份有限公司</td><td>2030/07/18</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第039643號</td><td>"人人"高亞德錠１００公絲（異嘌呤醇）</td><td>錠劑</td><td>人人化學製藥股份有限公司</td><td>2030/05/01</td><td>痛風症、痛風性關節炎尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第039652號</td><td>"應元"節樂克錠100毫克（異嘌呤醇）</td><td>錠劑</td><td>應元化學製藥股份有限公司</td><td>2030/12/28</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第040105號</td><td>欣律錠３００毫克</td><td>錠劑</td><td>健喬信元醫藥生技股份有限公司</td><td>2028/07/30</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第040106號</td><td>欣律錠100毫克</td><td>錠劑</td><td>健喬信元醫藥生技股份有限公司</td><td>2028/04/13</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第040370號</td><td>友耐錠１００公絲（異嘌呤醇）</td><td>錠劑</td><td>中國化學製藥股份有限公司新豐工廠</td><td>2031/09/26</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第043074號</td><td>"信東" 痛酸立克１００公絲（異嘌呤醇）</td><td>錠劑</td><td>信東生技股份有限公司</td><td>2029/07/09</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第044031號</td><td>安普林錠１００公絲（異票呤醇）〝華興〞</td><td>錠劑</td><td>華興化學製藥廠股份有限公司</td><td>2030/10/11</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第044127號</td><td>痛風異嘌呤醇錠３００公絲〝五洲〞</td><td>錠劑</td><td>五洲製藥股份有限公司</td><td>2030/12/01</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治寮產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第045956號</td><td>"元宙" 適尿酸錠</td><td>錠劑</td><td>元宙化學製藥股份有限公司</td><td>2028/11/24</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第047480號</td><td>"明德" 安樂利克錠300毫克</td><td>錠劑</td><td>明德製藥股份有限公司</td><td>2030/08/15</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第047572號</td><td>"安星"伊風柔錠100毫克</td><td>錠劑</td><td>安星製藥股份有限公司</td><td>2030/10/11</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第047610號</td><td>"安星"伊風柔錠300毫克</td><td>錠劑</td><td>安星製藥股份有限公司</td><td>2030/10/31</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第047922號</td><td>"信隆" 亞羅普寧錠300毫克</td><td>錠劑</td><td>信隆藥品工業股份有限公司</td><td>2031/04/07</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第048564號</td><td>痛風停錠300毫克</td><td>錠劑</td><td>寶齡富錦生技股份有限公司</td><td>2027/01/30</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第049024號</td><td>〝井田〞安樂可利錠 300 毫克</td><td>錠劑</td><td>井田國際醫藥廠股份有限公司</td><td>2027/09/12</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第049711號</td><td>"利達"歐普痛錠 300 毫克</td><td>錠劑</td><td>利達製藥股份有限公司</td><td>2028/10/13</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第049929號</td><td>“台裕”利痛舒錠 100 毫克 (異嘌呤醇)</td><td>錠劑</td><td>台裕化學製藥廠股份有限公司</td><td>2029/02/02</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第050009號</td><td>“台裕”利普寧錠 300 毫克 (異嘌呤醇)</td><td>錠劑</td><td>台裕化學製藥廠股份有限公司</td><td>2029/03/02</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第051719號</td><td>“皇佳”普利酸錠300毫克</td><td>錠劑</td><td>皇佳化學製藥股份有限公司</td><td>2029/11/04</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥製字第057397號</td><td>"元宙"洛普林錠100毫克</td><td>錠劑</td><td>元宙化學製藥股份有限公司</td><td>2027/10/11</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥輸字第022498號</td><td>痛得寧錠１００公絲〝鶴原〞</td><td>錠劑</td><td>光亨企業有限公司</td><td>2029/06/01</td><td>痛風症、痛風性關節炎、尿酸結石、癌症或經化學治療產生之高尿酸血症。</td></tr><tr><td>衛署藥輸字第023899號</td><td>異嘌呤醇</td><td>（粉）</td><td>新雙隆生技股份有限公司</td><td>2029/05/19</td><td>治痛風藥。</td></tr><tr><td>衛部藥輸字第026629號</td><td>異嘌呤醇</td><td>（粉）</td><td>裕元興業股份有限公司</td><td>2030/09/11</td><td>治痛風藥。</td></tr><tr><td>衛部藥輸字第028591號</td><td>異嘌呤酚</td><td>（粉）</td><td>仁友興業股份有限公司</td><td>2028/10/16</td><td>治痛風藥</td></tr><tr><td>衛部藥輸字第028904號</td><td>異嘌呤酚</td><td>（粉）</td><td>恒亞貿易股份有限公司</td><td>2030/02/13</td><td>治痛風藥</td></tr></tbody></table></details>

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛署藥製字第018705號</td><td>“信隆”亞羅普寧錠100毫克（異嘌呤醇）</td><td>ALLOPURINOL</td><td>2024/05/25</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（81 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥輸字第001957號</td><td>亞樂部里能爾</td><td>ALLOPURINOL</td><td>1985/08/14</td></tr><tr><td>衛署藥製字第009743號</td><td>利痛樂錠</td><td>ALLOPURINOL</td><td>2021/02/25</td></tr><tr><td>衛署藥製字第010839號</td><td>富樂通錠</td><td>ALLOPURINOL</td><td>1988/07/19</td></tr><tr><td>衛署藥製字第011547號</td><td>"濟時" 痛風克錠</td><td>ALLOPURINOL</td><td>2019/08/20</td></tr><tr><td>衛署藥製字第016130號</td><td>撤洛貝錠（安樂普利諾）</td><td>ALLOPURINOL</td><td>2005/01/18</td></tr><tr><td>衛署藥製字第018657號</td><td>樂撲炎錠（安樂普利諾）</td><td>ALLOPURINOL</td><td>2009/12/30</td></tr><tr><td>衛署藥製字第019346號</td><td>高亞德錠（安樂普利諾）</td><td>ALLOPURINOL</td><td>1996/03/14</td></tr><tr><td>衛署藥製字第020063號</td><td>尿清錠（安樂普利諾）</td><td>ALLOPURINOL</td><td>2013/10/15</td></tr><tr><td>衛署藥製字第020630號</td><td>克爾風痛錠（安樂普利諾）</td><td>ALLOPURINOL</td><td>1992/03/18</td></tr><tr><td>衛署藥製字第020746號</td><td>風濕錠（安樂普利諾）</td><td>ALLOPURINOL</td><td>2014/06/11</td></tr><tr><td>衛署藥製字第021282號</td><td>愛樂補風錠（安樂普諾）</td><td>ALLOPURINOL</td><td>2010/11/18</td></tr><tr><td>衛署藥製字第021701號</td><td>得利克膠囊（安樂普諾）</td><td>ALLOPURINOL</td><td>1988/07/19</td></tr><tr><td>衛署藥製字第024268號</td><td>治尿酸錠（異嘌呤醇）</td><td>ALLOPURINOL</td><td>1993/03/22</td></tr><tr><td>衛署藥製字第024531號</td><td>泄酸錠（異嘌呤醇）</td><td>ALLOPURINOL</td><td>1993/06/22</td></tr><tr><td>衛署藥製字第025839號</td><td>歐斯卡膠囊１００公絲（異嘌呤醇）</td><td>ALLOPURINOL</td><td>1990/09/19</td></tr><tr><td>衛署藥製字第026893號</td><td>痛風急錠１００公絲（異嘌呤醇）</td><td>ALLOPURINOL</td><td>2013/10/15</td></tr><tr><td>衛署藥製字第032435號</td><td>歐斯卡膠囊１００公絲（異嘌呤醇）</td><td>ALLOPURINOL</td><td>1999/08/23</td></tr><tr><td>衛署藥製字第033832號</td><td>〝廣泰〞樂普寧錠100毫克（異嘌呤醇）</td><td>ALLOPURINOL</td><td>2013/10/14</td></tr><tr><td>衛署藥製字第036282號</td><td>愷羅律錠１００公絲（異嘌呤醇）</td><td>ALLOPURINOL</td><td>1996/10/14</td></tr><tr><td>衛署藥製字第036301號</td><td>泄酸錠１００公絲（異嘌呤醇）</td><td>ALLOPURINOL</td><td>2009/12/30</td></tr><tr><td>衛署藥製字第036318號</td><td>舒維普利樂錠１００公絲（異嘌呤醇）</td><td>ALLOPURINOL</td><td>1999/04/27</td></tr><tr><td>衛署藥製字第036598號</td><td>愷羅律錠３００公絲（異嘌呤醇）</td><td>ALLOPURINOL</td><td>1996/10/14</td></tr><tr><td>衛署藥製字第037345號</td><td>我立克錠１００公絲（異嘌呤醇）</td><td>ALLOPURINOL</td><td>2013/10/15</td></tr><tr><td>衛署藥製字第039738號</td><td>安普林膠囊１００公絲（異嘌呤醇）</td><td>ALLOPURINOL</td><td>2005/12/28</td></tr><tr><td>衛署藥製字第052112號</td><td>尿酸舒錠300毫克</td><td>ALLOPURINOL</td><td>2015/10/15</td></tr><tr><td>衛署藥製字第055963號</td><td>垵埔寧錠 100 毫克 (異嘌呤醇)</td><td>ALLOPURINOL</td><td>2022/09/22</td></tr><tr><td>衛署藥輸字第000519號</td><td>尿寧錠</td><td>ALLOPURINOL</td><td>1988/08/19</td></tr><tr><td>衛署藥輸字第003459號</td><td>阿樂普利諾爾</td><td>ALLOPURINOL</td><td>1993/02/09</td></tr><tr><td>衛署藥輸字第003607號</td><td>４－羥/唑嘧啶</td><td>ALLOPURINOL</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第003823號</td><td>亞樂普利諾</td><td>ALLOPURINOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第003912號</td><td>４－羥/唑嘧啶</td><td>ALLOPURINOL</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第003922號</td><td>悠樂欣錠</td><td>ALLOPURINOL</td><td>1999/10/25</td></tr><tr><td>衛署藥輸字第004311號</td><td>阿樂部里納兒</td><td>ALLOPURINOL</td><td>2000/10/18</td></tr><tr><td>衛署藥輸字第005392號</td><td>阿羅比林諾</td><td>ALLOPURINOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第005560號</td><td>阿路匹林諾</td><td>ALLOPURINOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第005587號</td><td>ＩＨ－/唑（３，４－ｄ４－嘧啶醇）</td><td>ALLOPURINOL</td><td>2000/03/07</td></tr><tr><td>衛署藥輸字第006167號</td><td>阿路匹林諾</td><td>ALLOPURINOL</td><td>2014/01/28</td></tr><tr><td>衛署藥輸字第006717號</td><td>凱達立福多錠</td><td>ALLOPURINOL</td><td>2012/04/06</td></tr><tr><td>衛署藥輸字第007242號</td><td>愷得律錠</td><td>ALLOPURINOL</td><td>2010/08/24</td></tr><tr><td>衛署藥輸字第007498號</td><td>阿普諾錠</td><td>ALLOPURINOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第007651號</td><td>痛風立克錠３００公絲</td><td>ALLOPURINOL</td><td>1990/07/17</td></tr><tr><td>衛署藥輸字第007824號</td><td>能汎錠</td><td>ALLOPURINOL</td><td>1988/01/18</td></tr><tr><td>衛署藥輸字第007958號</td><td>雅普寧錠１００公絲</td><td>ALLOPURINOL</td><td>2010/09/24</td></tr><tr><td>衛署藥輸字第008541號</td><td>阿魯匹那魯</td><td>ALLOPURINOL</td><td>1987/04/09</td></tr><tr><td>衛署藥輸字第008674號</td><td>阿羅庚錠</td><td>ALLOPURINOL</td><td>2009/01/06</td></tr><tr><td>衛署藥輸字第008808號</td><td>益排能持續錠３００公絲</td><td>ALLOPURINOL</td><td>1993/06/21</td></tr><tr><td>衛署藥輸字第009008號</td><td>克利特錠</td><td>ALLOPURINOL</td><td>2016/06/03</td></tr><tr><td>衛署藥輸字第009344號</td><td>悠樂欣錠３００公絲</td><td>ALLOPURINOL</td><td>1999/10/25</td></tr><tr><td>衛署藥輸字第009452號</td><td>阿落普利諾</td><td>ALLOPURINOL</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第009557號</td><td>痛風立克１００公絲錠</td><td>ALLOPURINOL</td><td>1989/01/10</td></tr><tr><td>衛署藥輸字第009592號</td><td>痛風立克錠３００公絲</td><td>ALLOPURINOL</td><td>1989/01/10</td></tr><tr><td>衛署藥輸字第009770號</td><td>尿酸宜膠囊３００公絲</td><td>ALLOPURINOL</td><td>2008/11/24</td></tr><tr><td>衛署藥輸字第010300號</td><td>泰康納敏錠</td><td>ALLOPURINOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第010480號</td><td>濕毖霖錠３００公絲</td><td>ALLOPURINOL</td><td>1991/04/09</td></tr><tr><td>衛署藥輸字第010481號</td><td>濕毖霖錠１００公絲</td><td>ALLOPURINOL</td><td>1991/04/09</td></tr><tr><td>衛署藥輸字第010810號</td><td>亞痛克錠</td><td>ALLOPURINOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第010988號</td><td>普利寧錠</td><td>ALLOPURINOL</td><td>2009/12/31</td></tr><tr><td>衛署藥輸字第011652號</td><td>安彼痛錠</td><td>ALLOPURINOL</td><td>2010/11/09</td></tr><tr><td>衛署藥輸字第012006號</td><td>亞樂治錠</td><td>ALLOPURINOL</td><td>2005/09/21</td></tr><tr><td>衛署藥輸字第012101號</td><td>有樂錠</td><td>ALLOPURINOL</td><td>2010/01/22</td></tr><tr><td>衛署藥輸字第012770號</td><td>安酸痛錠２００公絲</td><td>ALLOPURINOL</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第013001號</td><td>亞羅部理能膠囊</td><td>ALLOPURINOL</td><td>2010/08/16</td></tr><tr><td>衛署藥輸字第013614號</td><td>１Ｈ－/唑（３，４－ｄ－４－嘧啶醇）粉劑</td><td>ALLOPURINOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第013780號</td><td>異嘌呤醇粉劑</td><td>ALLOPURINOL</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第014339號</td><td>亞樂錠</td><td>ALLOPURINOL</td><td>2022/06/21</td></tr><tr><td>衛署藥輸字第014880號</td><td>莫拿克錠</td><td>ALLOPURINOL、D-MANNITOL</td><td>1999/09/28</td></tr><tr><td>衛署藥輸字第015227號</td><td>舒維普利樂錠１００公絲</td><td>ALLOPURINOL</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第016171號</td><td>能汎錠</td><td>ALLOPURINOL</td><td>2000/10/20</td></tr><tr><td>衛署藥輸字第016554號</td><td>異嘌呤醇錠３００公絲</td><td>ALLOPURINOL</td><td>2010/08/16</td></tr><tr><td>衛署藥輸字第016576號</td><td>異嘌呤醇錠１００公絲</td><td>ALLOPURINOL</td><td>2010/08/16</td></tr><tr><td>衛署藥輸字第016950號</td><td>蕊落立可錠１００公絲</td><td>ALLOPURINOL</td><td>2008/12/22</td></tr><tr><td>衛署藥輸字第016951號</td><td>蕊落立克錠３００公絲</td><td>ALLOPURINOL</td><td>2009/07/10</td></tr><tr><td>衛署藥輸字第017425號</td><td>異嘌呤醇</td><td>ALLOPURINOL</td><td>1999/09/29</td></tr><tr><td>衛署藥輸字第017862號</td><td>異嘌呤醇</td><td>ALLOPURINOL</td><td>2007/01/15</td></tr><tr><td>衛署藥輸字第019559號</td><td>異嘌呤醇</td><td>ALLOPURINOL</td><td>2004/05/14</td></tr><tr><td>衛署藥輸字第022912號</td><td>異嘌呤醇</td><td>ALLOPURINOL</td><td>2014/01/24</td></tr><tr><td>衛署藥輸字第024003號</td><td>異嘌呤醇</td><td>ALLOPURINOL</td><td>2013/12/16</td></tr><tr><td>衛署藥輸字第025372號</td><td>異嘌呤醇</td><td>Allopurinol</td><td>2017/04/14</td></tr><tr><td>衛署藥陸輸字第000234號</td><td>異嘌呤醇</td><td>Allopurinol</td><td>2013/12/31</td></tr><tr><td>衛署藥陸輸字第000300號</td><td>異嘌呤醇</td><td>Allopurinol</td><td>2019/04/02</td></tr><tr><td>衛署藥陸輸字第000515號</td><td>異嘌呤醇</td><td>Allopurinol</td><td>2019/04/16</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-allopurinol-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Allopurinol 的資料共有 124 張許可證，其中現行有效 42 張、已註銷 81 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 35 |
| 劑型 | （粉） | 5 |
| 劑型 | 膠囊劑 | 2 |
| 許可證持有藥商 | 永信藥品工業股份有限公司 | 2 |
| 許可證持有藥商 | 明德製藥股份有限公司 | 2 |
| 許可證持有藥商 | 皇佳化學製藥股份有限公司 | 2 |
| 許可證持有藥商 | 健喬信元醫藥生技股份有限公司 | 2 |
| 許可證持有藥商 | 元宙化學製藥股份有限公司 | 2 |
| 許可證持有藥商 | 其餘 30 種 | 32 |
| 單複方 | 單方 | 42 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 42 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-allopurinol-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（非仿單文字）：肝病、膽囊疾病、腎功能不全、過敏性血管炎（皮膚白血球破裂性血管炎）、抗腎絲球基底膜疾病。
- **藥物交互作用**：共查得 217 筆。中度交互作用包括氫氧化鋁、Attapulgite、高嶺土、Magaldrate、Sucralfate；輕度包括 Amoxicillin、Chlorpropamide。其他多筆分級未明。
- 此外，已知 Allopurinol 可能引起過敏反應。資料中也提到，若用於嗜酸性球性發炎疾病需特別謹慎。
- 其餘安全性資訊請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 本預測僅有模型分數支持，沒有任何直接研究 Allopurinol 於肝性紫質症的臨床試驗或文獻，證據等級為 L5。
- 知識圖譜顯示 Allopurinol 與肝病之間有禁忌關聯，而肝性紫質症屬肝臟代謝疾病，需審慎評估。

**若要推進需要：**
- 補充 Allopurinol 的作用機轉資料，特別是對肝臟血基質代謝的影響。
- 進行前臨床研究（細胞或動物模型），檢驗 Allopurinol 對 ALAS 活性及紫質前驅物的影響。
- 評估肝臟安全性，並確認 Allopurinol 對急性紫質症發作的風險是否可接受。
- 若前臨床結果正面，再設計小型探索性臨床試驗。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-04 | 頁首證據等級 | 報告重生後已無此錯誤（2026-10-16：報告重生後頁首依新報告為 L5，此筆記的是舊版報告的重算；原為頁首等級依總覽表重算（原 L5→L3）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Aloprim (allopurinol) prescribing information, Mylan Institutional LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10cc918f-aa44-415b-932d-2404695ac449) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 42 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 6 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

