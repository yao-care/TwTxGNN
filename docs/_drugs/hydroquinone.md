---
layout: default
title: Hydroquinone
parent: 僅模型預測 (L5)
nav_order: 137
evidence_level: L5
indication_count: 4
monitor_inn: "Hydroquinone"
predicted_indications: ["seborrheic keratosis", "vulvar inverted follicular keratosis", "exanthem (disease)", "lichen disease"]
last_modified_at: 2026-11-20
description: "Hydroquinone：預測新適應症為脂漏性角化症 (Seborrheic Keratosis)（證據等級 L5）。原適應症：黑斑、雀斑"
---

# Hydroquinone
{: .fs-9 }

證據等級: **L5** | 預測適應症: **4** 個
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

## Hydroquinone（氫醌）：從黑斑、雀斑到脂漏性角化症
{: .text-alpha }

## 一句話總結

Hydroquinone（氫醌）是外用美白類藥物，原本用於減輕黑斑、雀斑及其他色素沉著。
TxGNN 模型預測它可能對**脂漏性角化症 (Seborrheic Keratosis)** 有效，
目前**沒有相關臨床試驗**，僅有 **1 篇觀察性文獻**支持這個方向，證據仍屬早期。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 黑斑、雀斑 |
| 預測新適應症 | 脂漏性角化症 (Seborrheic Keratosis) |
| TxGNN 預測分數 | 0.9973 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 71 張／共 103 張） |
| 許可證數 | 103 張（有效單方 54／有效複方 17／已過期 2／已註銷 30） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Hydroquinone 仿單（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「局部塗抹hydroquinone可抑制酪胺酸經酵素氧化為3,4-二羥基苯丙胺酸（dopa）的過程（Denton, C. et al., 1952）1，並抑制黑色素細胞的其他代謝過程（Jimbow, K. et al., 1974）2，從而使皮膚產生可逆性色素脫失。暴露於陽光或紫外線下會使已漂白的區域重新產生色素沉著（Parrish, L.A. et al., 1978）3。」英文原文："Topical application of hydroquinone produces a reversible depigmentation of the skin by inhibition of the enzymatic oxidation of tyrosine to 3,4-dihydroxyphenylalanine (dopa) (Denton, C. et al., 1952)1 and suppression of other melanocyte metabolic processes (Jimbow, K. et al., 1974)2. Exposure to sunlight or ultraviolet light will cause repigmentation of bleached areas (Parrish, L.A. et al., 1978)3."（[DailyMed: Hydroquinone 4% (hydroquinone) prescribing information, Acella Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595dfc50-ee6f-41b5-ab5b-4c293aee342b)，版本日期 2026-07-10；查閱日期 2026-11-19）。根據已知資訊，氫醌可抑制酪胺酸酶（tyrosinase），減少黑色素合成，這也是它用於黑斑、雀斑的基礎。

脂漏性角化症常呈現褐色至黑色的色素性病灶，因此氫醌理論上可能淡化這類病灶的顏色。

不過需要留意，氫醌並不處理脂漏性角化症背後的表皮增生問題，所以最多只能改善顏色，無法讓病灶消退。這個預測目前應視為待驗證的研究問題。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [33046430](https://pubmed.ncbi.nlm.nih.gov/33046430/) | 2021 | 世代研究 | J Plast Reconstr Aesthet Surg | 針對亞洲患者的臉部色素性疾患，提出多種治療合併使用的流程；多數患者同時有多種色素疾患，目前尚無能同時改善各類色素問題的標準流程。摘要未提供脂漏性角化症的具體療效數據 |

<!-- review:begin tw-lt-20261225-hydroquinone-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Hydroquinone 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT05969587](https://clinicaltrials.gov/study/NCT05969587) | Cysteamine Compared to Hydroquinone in Melasma | Phase 3 | Completed | 28 | China Medical University Hospital | 2019-11-28 – 2020-11-11 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-hydroquinone-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Hydroquinone 的不重複許可證共 **103 張**：有效單方 54 張、有效複方 17 張、已過期 2 張（未註銷但有效日期早於資料集日期）、已註銷 30 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

<details><summary><strong>有效・單方（截至資料集日期 2026-12-22）</strong>（54 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>劑型</th><th>申請商</th><th>有效日期</th><th>核准適應症</th></tr></thead><tbody><tr><td>衛署藥製字第013812號</td><td>"寧疤寧"袪斑軟膏</td><td>軟膏劑</td><td>澳斯麗國際股份有限公司淡水廠</td><td>2030/09/30</td><td>減輕黑斑、雀斑或其他色素沉著。</td></tr><tr><td>衛署藥製字第017807號</td><td>優膚淨水溶性軟膏４％（斑潔）</td><td>軟膏劑</td><td>政德製藥股份有限公司</td><td>2029/06/09</td><td>漂白皮膚的色素沈著、及各種皮膚斑點（如雀斑、黑斑、老化形成的老斑）</td></tr><tr><td>衛署藥製字第021570號</td><td>"杏輝"美白軟膏４０毫克（氫醌）</td><td>軟膏劑</td><td>杏輝藥品工業股份有限公司</td><td>2028/05/25</td><td>黑斑、雀斑</td></tr><tr><td>衛署藥製字第032855號</td><td>潔淨能乳膏４％（氫/）</td><td>乳膏劑</td><td>中美兄弟製藥股份有限公司</td><td>2030/07/31</td><td>黑斑、雀斑</td></tr><tr><td>衛署藥製字第032921號</td><td>"井田"井妍詩白乳膏４０公絲/公克（氫醌）</td><td>乳膏劑</td><td>井田國際醫藥廠股份有限公司</td><td>2030/08/20</td><td>黑斑、雀斑</td></tr><tr><td>衛署藥製字第034093號</td><td>歐若登乳膏</td><td>乳膏劑</td><td>美西製藥有限公司</td><td>2031/06/21</td><td>減輕黑斑，雀斑、或其它色素沈著。</td></tr><tr><td>衛署藥製字第034094號</td><td>芙蓉美白乳霜2%(氫醌)</td><td>乳膏劑</td><td>美西製藥有限公司</td><td>2031/06/21</td><td>減輕黑斑、雀斑，或其它色素沈著。</td></tr><tr><td>衛署藥製字第035186號</td><td>"瑞安"麗顏軟膏４０公絲/公克（氫醌）</td><td>軟膏劑</td><td>瑞安大藥廠股份有限公司</td><td>2027/04/29</td><td>減輕黑斑、雀斑或其他色素沉著</td></tr><tr><td>衛署藥製字第035510號</td><td>"華盛頓"華齡霜２％（氫醌）</td><td>乳膏劑</td><td>華盛頓製藥廠股份有限公司</td><td>2027/08/04</td><td>減輕黑斑、雀斑或其它色素沈著。</td></tr><tr><td>衛署藥製字第035704號</td><td>〝長安〞袪斑凝膠4%(氫醌)</td><td>外用凝膠劑</td><td>長安化學工業股份有限公司</td><td>2027/09/23</td><td>漂白皮膚的色素沈著、及各種皮膚斑點（如雀斑、黑斑、老化形成 的老斑）。</td></tr><tr><td>衛署藥製字第036078號</td><td>寶爾潔白祛斑霜20毫克/公克（氫醌)</td><td>乳膏劑</td><td>寶齡富錦生技股份有限公司</td><td>2028/01/12</td><td>減輕黑斑、雀斑、或其他色素沉著。</td></tr><tr><td>衛署藥製字第036081號</td><td>寶爾潔白祛斑霜４０毫克/公克（氫醌）</td><td>乳膏劑</td><td>寶齡富錦生技股份有限公司</td><td>2028/01/13</td><td>黑斑、雀斑。</td></tr><tr><td>衛署藥製字第036436號</td><td>雪麗美白乳膏２％（氫醌）</td><td>乳膏劑</td><td>黃氏製藥股份有限公司</td><td>2028/06/09</td><td>減輕黑斑、雀斑、或其它色素沉著。</td></tr><tr><td>衛署藥製字第036546號</td><td>"生達"斑麗白乳膏２％（氫酉昆）</td><td>乳膏劑</td><td>生達化學製藥股份有限公司二廠</td><td>2028/07/07</td><td>減輕黑斑、雀斑、或其它色素沈著。</td></tr><tr><td>衛署藥製字第036737號</td><td>“溫士頓”玉白乳膏4% (氫醌)</td><td>乳膏劑</td><td>溫士頓醫藥股份有限公司</td><td>2028/09/13</td><td>黑斑、雀斑。</td></tr><tr><td>衛署藥製字第036856號</td><td>"生達" 斑麗白乳膏４％（氫醌）</td><td>乳膏劑</td><td>生達化學製藥股份有限公司</td><td>2028/10/22</td><td>雀斑、黑斑。</td></tr><tr><td>衛署藥製字第037094號</td><td>嘉芙康軟膏40毫克/公克</td><td>軟膏劑</td><td>健喬信元醫藥生技股份有限公司</td><td>2028/12/22</td><td>減輕黑斑、雀斑或其他色素沉著。</td></tr><tr><td>衛署藥製字第037209號</td><td>"正和" 愛愛美白斑潔乳膏４％（氫醌）</td><td>乳膏劑</td><td>正和製藥股份有限公司新營廠</td><td>2028/05/25</td><td>雀斑、黑斑。</td></tr><tr><td>衛署藥製字第037538號</td><td>"永吉"明膚乳膏４０毫克/公克（氫醌）</td><td>乳膏劑</td><td>永吉製藥股份有限公司</td><td>2029/04/21</td><td>黑斑、雀斑。</td></tr><tr><td>衛署藥製字第037657號</td><td>"壽元" 易麗白乳膏４％（氫醌）</td><td>乳膏劑</td><td>壽元化學工業股份有限公司</td><td>2029/06/07</td><td>減輕黑斑、雀斑或其它色素沉著。</td></tr><tr><td>衛署藥製字第037716號</td><td>"永勝"寶麗芙乳膏4％（氫酉昆）</td><td>乳膏劑</td><td>永勝藥品工業股份有限公司</td><td>2029/06/29</td><td>漂白皮膚的色素沈蓍、及各種皮膚斑點（如雀斑、黑斑、老化形成的老斑）</td></tr><tr><td>衛署藥製字第039051號</td><td>"明德" 傑米娜乳膏４０公絲/公克（氫醌）</td><td>乳膏劑</td><td>明德製藥股份有限公司</td><td>2030/07/17</td><td>黑班、雀班</td></tr><tr><td>衛署藥製字第039068號</td><td>"派頓"海娜除斑凝膠4%(氫醌)</td><td>外用凝膠劑</td><td>臺灣派頓化學製藥股份有限公司</td><td>2030/07/22</td><td>雀斑、黑斑</td></tr><tr><td>衛署藥製字第039726號</td><td>思麗美白乳膏</td><td>乳膏劑</td><td>德聯藥品有限公司</td><td>2031/01/16</td><td>減輕黑斑、雀斑或其它色素沉著</td></tr><tr><td>衛署藥製字第040401號</td><td>"派頓"漢氏美白乳膏４％（氫醌）</td><td>乳膏劑</td><td>臺灣派頓化學製藥股份有限公司</td><td>2031/10/04</td><td>黑斑、雀斑</td></tr><tr><td>衛署藥製字第040980號</td><td>"正和"愛愛美白斑潔乳膏１％（氫醌）</td><td>乳膏劑</td><td>正和製藥股份有限公司新營廠</td><td>2027/03/27</td><td>減少黑斑、雀斑、或其它色素沈著。</td></tr><tr><td>衛署藥製字第041506號</td><td>佐媚朵爾除斑霜</td><td>乳膏劑</td><td>溫士頓醫藥股份有限公司</td><td>2027/08/13</td><td>減輕黑斑、雀斑、或其它色素沈著。</td></tr><tr><td>衛署藥製字第041630號</td><td>"派頓"漢氏美白乳膏１％（氫醌）</td><td>乳膏劑</td><td>臺灣派頓化學製藥股份有限公司</td><td>2027/10/18</td><td>減輕黑斑、雀斑或其他色素沈著。</td></tr><tr><td>衛署藥製字第041799號</td><td>"美西"芙麗美白凝膠１０公絲/公克（氫醌）</td><td>外用凝膠劑</td><td>美西製藥有限公司</td><td>2027/12/23</td><td>減輕黑斑、雀斑、或其它色素沉著。</td></tr><tr><td>衛署藥製字第042172號</td><td>"派頓"海娜除斑凝膠1%(氫醌)</td><td>外用凝膠劑</td><td>臺灣派頓化學製藥股份有限公司</td><td>2028/04/20</td><td>減輕黑斑、雀斑或其他色素沈著。</td></tr><tr><td>衛署藥製字第042195號</td><td>"長安"淨膚美白軟膏</td><td>軟膏劑</td><td>長安化學工業股份有限公司</td><td>2028/04/23</td><td>減輕黑斑、雀斑或其它色素沉著。</td></tr><tr><td>衛署藥製字第042460號</td><td>海琴倫軟膏4%(氫醌)</td><td>軟膏劑</td><td>中生生技製藥股份有限公司淡水廠</td><td>2028/07/30</td><td>黑斑、雀斑。</td></tr><tr><td>衛署藥製字第042515號</td><td>"派頓"海娜除斑凝膠2%(氫醌)</td><td>外用凝膠劑</td><td>臺灣派頓化學製藥股份有限公司</td><td>2028/08/10</td><td>減輕黑斑、雀斑或其它色素沉著。</td></tr><tr><td>衛署藥製字第042845號</td><td>"井田" 膚麗白凝膠４０公絲/公克（氫酉昆）</td><td>外用凝膠劑</td><td>井田國際醫藥廠股份有限公司</td><td>2029/03/12</td><td>黑斑、雀斑。</td></tr><tr><td>衛署藥製字第043384號</td><td>歐婷淨白乳膏</td><td>乳膏劑</td><td>永信藥品工業股份有限公司</td><td>2029/11/15</td><td>減輕黑斑、雀斑、或其他色素沉著。</td></tr><tr><td>衛署藥製字第043468號</td><td>〝中美〞潔斑凝膠１％</td><td>外用凝膠劑</td><td>中美兄弟製藥股份有限公司</td><td>2030/01/11</td><td>減輕黑斑、雀斑、或其他色素沉著。</td></tr><tr><td>衛署藥製字第043686號</td><td>聖卡禔亞除斑凝膠</td><td>外用凝膠劑</td><td>美西製藥有限公司</td><td>2030/04/21</td><td>減輕黑斑、雀斑、或其他色素沉著。</td></tr><tr><td>衛署藥製字第043787號</td><td>佳之麗美晰乳膏</td><td>乳膏劑</td><td>合成藥品股份有限公司</td><td>2030/05/30</td><td>減輕黑斑、雀斑或其它色素沉著。</td></tr><tr><td>衛署藥製字第044068號</td><td>芙蓉美白凝膠４％（氫醌）</td><td>外用凝膠劑</td><td>美西製藥有限公司</td><td>2030/10/27</td><td>黑斑、雀斑。</td></tr><tr><td>衛署藥製字第044126號</td><td>"永勝"柔芙白美白凝膠２０公絲/公克（氫酉昆）</td><td>外用凝膠劑</td><td>永勝藥品工業股份有限公司</td><td>2030/12/01</td><td>減輕黑斑、雀斑或其它色素沉著。</td></tr><tr><td>衛署藥製字第044423號</td><td>白美乳膏２０公絲/公克〝新喜〞</td><td>乳膏劑</td><td>新喜國際企業股份有限公司</td><td>2031/04/18</td><td>減輕黑斑、雀斑或其他色素沉著。</td></tr><tr><td>衛署藥製字第046106號</td><td>"絲丹蔻" 美白抗斑無痕凝膠</td><td>外用凝膠劑</td><td>天良生物科技企業股份有限公司</td><td>2029/02/11</td><td>減輕黑斑、雀斑或其他色素沉著。</td></tr><tr><td>衛署藥製字第046128號</td><td>"諾得" 美白抗斑精華凝膠</td><td>外用凝膠劑</td><td>合成藥品股份有限公司</td><td>2029/02/23</td><td>減輕黑斑、雀斑或其他色素沉著。</td></tr><tr><td>衛署藥製字第046422號</td><td>麗碧雅美白除斑霜</td><td>乳膏劑</td><td>正峰化學製藥股份有限公司</td><td>2029/07/20</td><td>減輕黑斑、雀斑或其他色素沉著。</td></tr><tr><td>衛署藥製字第046482號</td><td>理膚淨軟膏</td><td>軟膏劑</td><td>健康化學製藥股份有限公司</td><td>2029/09/03</td><td>減輕黑斑、雀斑或其他色素沉著</td></tr><tr><td>衛署藥製字第047032號</td><td>歐婷去斑乳膏</td><td>乳膏劑</td><td>永信藥品工業股份有限公司</td><td>2030/02/17</td><td>褐斑、黑皮病、雀斑、老人斑和其它黑色素過度沉積之皮膚漂白。</td></tr><tr><td>衛署藥製字第047154號</td><td>"黃氏" 雅妍乳膏</td><td>乳膏劑</td><td>黃氏製藥股份有限公司</td><td>2030/04/06</td><td>減輕黑斑、雀斑或其它色素沉著。</td></tr><tr><td>衛署藥製字第048346號</td><td>西露乳膏</td><td>乳膏劑</td><td>健康化學製藥股份有限公司</td><td>2031/11/01</td><td>減輕黑斑、雀斑或其他色素沉著。</td></tr><tr><td>衛署藥製字第049222號</td><td>華妍乳膏 4%</td><td>乳膏劑</td><td>華盛頓製藥廠股份有限公司</td><td>2028/01/02</td><td>減輕黑斑、雀斑或其它色素沉著。</td></tr><tr><td>衛署藥製字第050162號</td><td>“福元”除斑凝膠 4%</td><td>外用凝膠劑</td><td>福元化學製藥股份有限公司</td><td>2029/05/27</td><td>黑斑、雀斑。</td></tr><tr><td>衛署藥製字第050184號</td><td>袪斑利乳膏 4%</td><td>乳膏劑</td><td>福元化學製藥股份有限公司</td><td>2029/06/17</td><td>褐斑、黑皮病、雀斑、老人斑及其它黑色素過度沉積之皮膚漂白。</td></tr><tr><td>衛署藥製字第051194號</td><td>“福元”除斑乳膏 2%</td><td>乳膏劑</td><td>福元化學製藥股份有限公司</td><td>2029/09/28</td><td>減輕黑斑、雀斑或其他黑色素沉著。</td></tr><tr><td>衛署藥製字第055261號</td><td>靚顏凝膠 2%</td><td>外用凝膠劑</td><td>榮民製藥股份有限公司</td><td>2030/08/24</td><td>減輕黑斑、雀斑或其他色素沉著。</td></tr><tr><td>衛署藥製字第057833號</td><td>"井田"井妍嫩白乳膏20毫克/公克(氫酉昆)</td><td>乳膏劑</td><td>井田國際醫藥廠股份有限公司</td><td>2028/02/18</td><td>減輕黑斑、雀斑或其他色素沉著。</td></tr></tbody></table></details>

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（17 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛署藥製字第035825號 | "杏輝"雅若美白擦劑 | HYDROCORTISONE、RETINOIC ACID (EQ TO TRETINOIN)(EQ TO VITAMIN… | 外用液劑 | 黑色素引起的色素過度沈著，例如伯洛克皮膚炎(BERLOQUE DERMATITIS)-接觸性皮膚炎，過敏性皮膚炎，雀斑，老人斑，職業病帶來的色素過度沈著，里耳氏黑色素沈著症(RIE… |
| 衛署藥製字第035826號 | 快樂乳膏 | DEXAMETHASONE、RETINOIC ACID (EQ TO TRETINOIN)(EQ TO VITAMIN… | 軟膏劑 | 黑色素引起的色素過度沈著，例如伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）－接觸性皮膚炎，過敏性皮膚炎，雀斑，老 人斑職業病帶來的色素過度沈著，里耳氏黑色素沈著症（ＲＩＥ… |
| 衛署藥製字第036275號 | 喜袪斑凝膠 | DEXAMETHASONE、RETINOIC ACID (EQ TO TRETINOIN)(EQ TO VITAMIN… | 外用凝膠劑 | 黑色素引起的色素過度沈著，例如伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）－接觸性皮膚炎、過敏性皮膚炎、雀斑、老人斑、職業病帶來的色素過度沈著、里耳氏黑色素沈著症（ＲＩＥ… |
| 衛署藥製字第037039號 | 思爾媚乳膏 | HYDROQUINONE、RETINOIC ACID (EQ TO TRETINOIN)(EQ TO VITAMIN A… | 乳膏劑 | 黑色素引起的色素過度沈著，例如伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）－接觸性皮膚炎、過敏性皮膚炎、雀斑、老人斑、職業病帶來色素過度沈著、里耳氏黑色素沈著症（ＲＩＥＨ… |
| 衛署藥製字第037068號 | "應元"美膚寧乳膏 | DEXAMETHASONE、RETINOIC ACID (EQ TO TRETINOIN)(EQ TO VITAMIN… | 乳膏劑 | 黑色素引起的色素過度沈著，例如伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）－接觸性皮膚炎、過敏性皮膚炎、雀斑、老人斑職業病帶來的色素過度沈著、里耳氏黑色素沈著症（ＲＩＥＨ… |
| 衛署藥製字第037690號 | "永勝"麗芙乳膏 | HYDROQUINONE、RETINOIC ACID (EQ TO TRETINOIN)(EQ TO VITAMIN A… | 乳膏劑 | 黑色素引起之色素過度沈著，例如伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）接觸性皮膚炎，過敏性皮膚炎，雀斑、老人斑，職業病帶來的色素過度 沈著，里耳氏黑色素沈著症（ＲＩＥ… |
| 衛署藥製字第038010號 | 美膚樂乳膏 | DEXAMETHASONE、HYDROQUINONE、RETINOIC ACID (EQ TO TRETINOIN)(E… | 乳膏劑 | 黑色素引起的色素過度沈著，例如伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）、接觸性皮膚炎、雀斑、老人斑、職業病帶來的色素過度沈著、里耳氏黑色素沈著症（ＲＩＥＨＬ？Ｓ ＭＥ… |
| 衛署藥製字第043249號 | 玉采乳膏〝溫士頓〞 | DEXAMETHASONE、TRETINOIN、HYDROQUINONE | 乳膏劑 | 黑色素引起的色素過度沉著，例如：伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）－接觸性皮膚炎、過敏性皮膚炎、雀斑、老人斑、職業病帶來的色素過度沉著、里耳氏黑色素沉著症（ＲＩ… |
| 衛署藥製字第043266號 | 慕白淡斑乳膏 | HYDROQUINONE、DEXAMETHASONE、RETINOIC ACID (EQ TO TRETINOIN)(E… | 乳膏劑 | 黑色素引起的色素過度沉著，例如伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）、接觸性皮膚炎、過敏性皮膚炎、雀斑、老人斑、職業病帶來色素過度沉著、里耳氏黑色素沉著症（ＲＩＥＨ… |
| 衛署藥製字第043628號 | 芙蓉霜乳膏 | DEXAMETHASONE、TRETINOIN、HYDROQUINONE | 乳膏劑 | 黑色素引起的色素過度沉著，例如伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）、接觸性皮膚炎、過敏性皮膚炎、雀斑、老人斑、職業病帶來色素過度沉著、里耳氏黑色素沉著症（ＲＩＥＨ… |
| 衛署藥製字第044260號 | “寧疤寧”袪斑乳膏(複方) | TRETINOIN、HYDROQUINONE、DEXAMETHASONE | 乳膏劑 | 黑色素引起的色素過度沉著，例如：伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）－接觸性皮膚炎、過敏性皮膚炎、雀斑、老人斑、職業病帶來的色素過度沉著、里耳氏黑色素沉著症（ＲＩ… |
| 衛署藥製字第044413號 | 活力白乳膏 | DEXAMETHASONE、DEXAMETHASONE、DEXAMETHASONE、HYDROQUINONE、HYDRO… | 乳膏劑 | 黑色素引起的色素過度沉著，例如：伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）、接觸性皮膚炎、雀斑、老人斑、職業病帶來的色素過度沉著、里耳氏黑色素沉著症（ＲＩＥＨＬ’Ｓ Ｍ… |
| 衛署藥製字第044504號 | "明德" 康力媚美白凝膠 | TRETINOIN、HYDROQUINONE、DEXAMETHASONE | 外用凝膠劑 | 黑色素引起的色素過敏沉著，例如伯洛克皮膚炎（ＢＥＲＬＯＱＵＥ ＤＥＲＭＡＴＩＴＩＳ）接觸性皮膚炎、過敏性皮膚炎、雀斑、老人斑、職業病帶來的色素過敏沉著、里耳氏黑色素沉著症（ＲＩＥＨ… |
| 衛署藥製字第046323號 | "派頓"海奇娜乳膏 | HYDROCORTISONE、HYDROQUINONE、TRETINOIN | 乳膏劑 | 黑色素引起的色素過度沉著，例如伯洛克皮膚炎(BER LOQUE DERMATITIS)，接觸性皮膚炎，過敏性皮膚炎、雀斑、老人斑、職業病帶來的色素過度沉著、里耳氏黑色素沉著症(RI… |
| 衛署藥製字第047520號 | "汎生" 海葵諾美白凝膠 | DEXAMETHASONE、TRETINOIN、HYDROQUINONE | 外用凝膠劑 | 黑色素引起的色素過度沉著，例如：伯洛克皮膚炎（Berloque Dermatitis）、接觸性皮膚炎、過敏性皮膚炎、雀斑、老人斑、職業病帶來的色素過度沉著、里耳氏黑色素沉著症（Ri… |
| 衛署藥製字第052536號 | “派頓”海娜凝膠 | HYDROQUINONE、TRETINOIN、DEXAMETHASONE | 外用凝膠劑 | 黑色素引起的色素過敏沉著，例如伯洛克皮膚炎（Berloque Dermatitis）接觸性皮膚炎、過敏性皮膚炎、雀斑、老人斑、職業病帶來的色素過度沉著、里耳氏黑色素沉著症（Rieh… |
| 衛署藥製字第055983號 | “培力”宜斑淨乳膏 | TRETINOIN、HYDROQUINONE、FLUOCINOLONE ACETONIDE | 乳膏劑 | 臉部中度至重度肝斑之短期治療，合併各項防曬措施，包括使用防曬劑。 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（2 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛署藥製字第043307號</td><td>"恆安"蘿雅蒂詩潔白４０霜公絲/公克〝恆安〞</td><td>HYDROQUINONE</td><td>2024/10/14</td></tr><tr><td>衛署藥製字第043846號</td><td>"恆安" 蘿雅蒂詩潔白乳膏２０毫克/公克</td><td>HYDROQUINONE</td><td>2025/07/07</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（30 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥輸字第003930號</td><td>夜達必明</td><td>HYDROQUINONE、XANTHOPHYLL DIPALMITATE (HELENIEN)</td><td>1990/09/10</td></tr><tr><td>衛署藥製字第019530號</td><td>美白軟膏（斑潔）</td><td>HYDROQUINONE</td><td>1988/07/19</td></tr><tr><td>衛署藥製字第020223號</td><td>愛愛漂白乳膏（斑潔）</td><td>HYDROQUINONE、WHITE SOFT PARAFFIN (EQ TO WHITE PETROLATUM)(EQ…</td><td>1994/04/25</td></tr><tr><td>衛署藥製字第024162號</td><td>維新軟膏（斑潔）</td><td>HYDROQUINONE</td><td></td></tr><tr><td>衛署藥製字第029169號</td><td>"大豐" 維新軟膏（斑潔）</td><td>HYDROQUINONE</td><td>2023/07/03</td></tr><tr><td>衛署藥製字第030807號</td><td>驅斑親水軟膏５０公絲/公克（氫/）</td><td>HYDROQUINONE</td><td>1990/07/31</td></tr><tr><td>衛署藥製字第032484號</td><td>驅斑親水軟膏５０公絲/公克（氫/）</td><td>HYDROQUINONE</td><td>1998/08/18</td></tr><tr><td>衛署藥製字第032515號</td><td>美白凝膠４０公絲/公克（斑潔）</td><td>HYDROQUINONE</td><td>2023/07/07</td></tr><tr><td>衛署藥製字第035884號</td><td>美白乳膏４０公絲/公克（氫/）</td><td>HYDROQUINONE</td><td>2023/07/07</td></tr><tr><td>衛署藥製字第039356號</td><td>佳儷膚乳膏４０公絲/公克（氫昆）</td><td>HYDROQUINONE</td><td>2011/02/22</td></tr><tr><td>衛署藥製字第040374號</td><td>"長安"美白寧軟膏</td><td>DEXAMETHASONE、RETINOIC ACID (EQ TO TRETINOIN)(EQ TO VITAMIN…</td><td>2025/01/09</td></tr><tr><td>衛署藥製字第042025號</td><td>樂膚美白軟膏４０公絲/公撮（氫昆）</td><td>HYDROQUINONE</td><td>2023/07/12</td></tr><tr><td>衛署藥製字第044258號</td><td>皙膚美乳膏</td><td>HYDROQUINONE、TRETINOIN、DEXAMETHASONE</td><td>2024/04/25</td></tr><tr><td>衛署藥製字第044336號</td><td>易皙袪斑乳膏</td><td>DEXAMETHASONE、HYDROQUINONE、TRETINOIN</td><td>2025/01/09</td></tr><tr><td>衛署藥製字第045488號</td><td>雅聞除斑凝膠４% (氫酉昆)</td><td>HYDROQUINONE</td><td>2023/07/07</td></tr><tr><td>衛署藥製字第045734號</td><td>"雅聞" 除斑凝膠２％</td><td>HYDROQUINONE</td><td>2023/07/07</td></tr><tr><td>衛署藥製字第045749號</td><td>歐婷嫩白乳膏</td><td>DEXAMETHASONE、HYDROQUINONE、TRETINOIN</td><td>2015/05/29</td></tr><tr><td>衛署藥製字第046543號</td><td>想美 乳膏</td><td>HYDROQUINONE</td><td>2019/10/17</td></tr><tr><td>衛署藥製字第046685號</td><td>喜顏除斑霜</td><td>HYDROQUINONE</td><td>2019/12/05</td></tr><tr><td>衛署藥製字第046932號</td><td>恆可美 乳膏</td><td>HYDROQUINONE</td><td>2019/10/17</td></tr><tr><td>衛署藥製字第048400號</td><td>佳妙去斑乳膏</td><td>HYDROQUINONE</td><td>2016/12/20</td></tr><tr><td>衛署藥製字第048434號</td><td>蜜娜思去斑乳膏</td><td>HYDROQUINONE</td><td>2016/12/20</td></tr><tr><td>衛署藥製字第049732號</td><td>麗膚美乳膏</td><td>HYDROQUINONE、TRETINOIN、DEXAMETHASONE</td><td>2015/08/24</td></tr><tr><td>衛署藥製字第052118號</td><td>“大豐”愛蜜麗乳膏</td><td>HYDROQUINONE、TRETINOIN、DEXAMETHASONE</td><td>2023/07/03</td></tr><tr><td>衛署藥輸字第020222號</td><td>淨膚斑乳膏４％</td><td>HYDROQUINONE</td><td>2016/05/24</td></tr><tr><td>衛署藥輸字第022933號</td><td>蜜兒莎雪-白乳膏</td><td>HYDROQUINONE</td><td>2011/08/24</td></tr><tr><td>衛署藥輸字第022942號</td><td>蜜兒莎雪-更乳膏</td><td>HYDROQUINONE</td><td>2011/08/24</td></tr><tr><td>衛署藥輸字第022994號</td><td>蜜兒莎雪-隔乳膏５％</td><td>HYDROQUINONE</td><td>2006/06/13</td></tr><tr><td>衛署藥輸字第024125號</td><td>"果蕾" 淨膚斑美白霜4%</td><td>HYDROQUINONE</td><td>2013/12/16</td></tr><tr><td>衛署藥輸字第024360號</td><td>汰膚斑乳膏</td><td>FLUOCINOLONE ACETONIDE、HYDROQUINONE、TRETINOIN</td><td>2025/06/16</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-hydroquinone-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Hydroquinone 的資料共有 103 張許可證，其中現行有效 71 張、已註銷 30 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 乳膏劑 | 43 |
| 劑型 | 外用凝膠劑 | 18 |
| 劑型 | 軟膏劑 | 9 |
| 劑型 | 外用液劑 | 1 |
| 許可證持有藥商 | 臺灣派頓化學製藥股份有限公司 | 7 |
| 許可證持有藥商 | 美西製藥有限公司 | 6 |
| 許可證持有藥商 | 井田國際醫藥廠股份有限公司 | 4 |
| 許可證持有藥商 | 溫士頓醫藥股份有限公司 | 3 |
| 許可證持有藥商 | 永勝藥品工業股份有限公司 | 3 |
| 許可證持有藥商 | 其餘 31 種 | 48 |
| 單複方 | 單方 | 54 |
| 單複方 | 複方 | 17 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 71 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-hydroquinone-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**（來自 TxGNN 知識圖譜的藥物-疾病禁忌關聯，並非仿單內容）：曬傷、腎上腺皮質功能不全、愛迪生氏症、皮膚萎縮、微血管擴張、微血管疾病、遺傳性出血性微血管擴張症、周邊血管疾病、間歇性跛行、周邊動脈疾病、異位性皮膚炎、皮膚炎。

其他警語、禁忌與藥物交互作用資料請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 雖然模型分數很高，但目前沒有任何臨床試驗，只有 1 篇觀察性研究且未直接提供脂漏性角化症的療效數據。
- 氫醌只可能改善病灶顏色，無法處理表皮增生，臨床意義有限。

**若要推進需要：**
- 補充氫醌的作用機轉資料。
- 進行小規模對照研究，評估氫醌對脂漏性角化症病灶顏色的改善，並與現有治療（如冷凍治療）比較。
- 確認各類製劑（濃度、劑型）的適用性，並對照知識圖譜所列的潛在禁忌疾病（如皮膚炎、皮膚萎縮）進行安全性評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L4」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Hydroquinone 4% (hydroquinone) prescribing information, Acella Pharmaceuticals, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=595dfc50-ee6f-41b5-ab5b-4c293aee342b) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 71 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

