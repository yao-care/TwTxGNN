---
layout: default
title: Dipyridamole
parent: 僅已知用途／主預測已撤回
nav_order: 87
evidence_level: N/A
indication_count: 8
monitor_inn: "Dipyridamole"
predicted_indications: ["thrombotic disease", "sick sinus syndrome 2, autosomal dominant", "transient ischemic attack (disease)", "sarcoglycanopathy", "Wildervanck syndrome", "macrocephaly, dysmorphic facies, and psychomotor retardation", "cavernous sinus thrombosis", "lateral sinus thrombosis"]
last_modified_at: 2026-11-20
description: "Dipyridamole：預測新適應症為血栓性疾病 (thrombotic disease)（僅已知用途）。原適應症：對於慢性狹心症之治療可能有效"
---

# Dipyridamole
{: .fs-9 }

證據等級: **N/A** | 預測適應症: **8** 個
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

## Dipyridamole：從慢性狹心症到血栓性疾病
{: .text-alpha }

## 一句話總結

Dipyridamole（二吡待摩，台灣商品名如百心康）原本在台灣用於慢性狹心症的治療，以及作為心肌造影檢查時取代運動試驗的藥物。
TxGNN 模型預測它可能對**血栓性疾病 (thrombotic disease)** 有效，但目前**沒有相關臨床試驗登記**，僅有 **20 篇文獻**（以綜述為主）。
另一個證據較完整的候選方向是**暫時性腦缺血發作 (TIA)**，有 2 個臨床試驗與多篇統合分析。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 對於慢性狹心症之治療可能有效 |
| 預測新適應症 | 血栓性疾病 (thrombotic disease) |
| TxGNN 預測分數 | 0.9994 |
| 證據等級 | 撤回：血栓性疾病 (thrombotic disease)是已核准用途，不列新適應症證據等級（原值見查核紀錄） |
| 台灣上市 | 上市中（有效許可證 52 張／共 166 張） |
| 許可證數 | 166 張（有效單方 52／有效複方 0／已過期 2／已註銷 112） |
| 建議決策 | 撤回（已核准用途） |

<!-- review:begin dipyridamole-thrombotic-known-use-rereview-result-2026-11-03 -->

> **重審結果（2026-11-03）**：**撤回**（證據等級 L5→撤回（已核准用途，不列新適應症等級））。血栓性疾病 (thrombotic disease)是本頁快速總覽的主預測，但它是已核准用途，不是新適應症：dipyridamole 美國仿單核准作為 coumarin 類抗凝血劑的輔助，預防心臟瓣膜置換術後的血栓栓塞併發症；「血栓性疾病」是這個已核准用途的上位概念。依站方 2026-11-03 的已核准用途排除原則（任一國官方仿單或許可證核准的用途即視為已知用途，不列為老藥新用預測），撤回這筆預測；快速總覽的證據等級與建議決策改為撤回，模型預測原文保留不改寫。本頁快速總覽「證據等級」、快速總覽「建議決策」已依重審結果更新，原值列在下方查核紀錄。依據：[US FDA label (DailyMed)：DIPYRIDAMOLE TABLET, FILM COATED [REMEDYREPACK INC.]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=226099e2-70bb-4b9b-bb52-c20fbca2aec5)。

<!-- review:end dipyridamole-thrombotic-known-use-rereview-result-2026-11-03 -->

註：「血栓性疾病」是範圍很廣的疾病名稱，現有文獻多為綜述或與其他疾病（如血栓性血小板減少性紫斑症、抗磷脂症候群）有關，沒有直接以此疾病為對象的臨床研究，因此依規則將證據等級定為 L5。

<!-- review:begin dipyridamole-moa-2026-10-03 -->

## Dipyridamole 的作用機轉

<!-- moa-sourced: 2026-10-03 用戶拍板例外，只限附來源的作用機轉段 -->

以下只說明這個藥原本怎麼作用，每一點都摘自官方仿單的藥理段落並附連結；與本頁的老藥新用預測無關，也不構成用藥建議。

- Dipyridamole 會抑制血小板、血管內皮細胞與紅血球回收 adenosine，使局部 adenosine 濃度升高。（[仿單](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a18b2af5-7c4a-4b7f-92c7-8a76e34da373)）
- 升高的 adenosine 作用在血小板的 A2 受體，活化 adenylate cyclase、提高血小板內的 cAMP，因而抑制 PAF、膠原、ADP 等刺激引起的血小板凝集。（[仿單](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a18b2af5-7c4a-4b7f-92c7-8a76e34da373)）
- 它也抑制多種組織的磷酸二酯酶（PDE）：對 cAMP-PDE 的抑制很弱，但在治療濃度下會抑制 cGMP-PDE，加強一氧化氮（EDRF）帶來的 cGMP 上升。（[仿單](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a18b2af5-7c4a-4b7f-92c7-8a76e34da373)）
- 狗的試驗中，dipyridamole 會依劑量降低全身與冠狀動脈的血管阻力，使血壓下降、冠狀動脈血流增加。（[仿單](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a18b2af5-7c4a-4b7f-92c7-8a76e34da373)）

**來源**：[DailyMed：Dipyridamole Tablets, USP 仿單（Amneal Pharmaceuticals of New York），Clinical Pharmacology／Mechanism of Action 段](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a18b2af5-7c4a-4b7f-92c7-8a76e34da373)，版本日期 2026-04-15；查閱日期 2026-10-03。

---

<!-- review:end dipyridamole-moa-2026-10-03 -->

## 為什麼這個預測合理？

根據美國 FDA 核准的 Dipyridamole 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Dipyridamole在體外及體內均可抑制血小板、內皮細胞及紅血球對腺苷的攝取；在治療濃度（0.5至1.9 mcg/mL）下，此抑制作用呈劑量依賴性。此抑制作用導致局部腺苷濃度增加，腺苷作用於血小板A 2 受體，從而刺激血小板腺苷酸環化酶，並增加血小板環-3',5'-單磷酸腺苷（cAMP）濃度。」英文原文："Dipyridamole inhibits the uptake of adenosine into platelets, endothelial cells and erythrocytes in vitro and in vivo; the inhibition occurs in a dose-dependent manner at therapeutic concentrations (0.5 to 1.9 mcg/mL). This inhibition results in an increase in local concentrations of adenosine which acts on the platelet A 2 -receptor thereby stimulating platelet adenylate cyclase and increasing platelet cyclic-3',5'-adenosine monophosphate (cAMP) levels."（[DailyMed: dipyridamole prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=226099e2-70bb-4b9b-bb52-c20fbca2aec5)，版本日期 2026-04-29；查閱日期 2026-11-19）。不過根據文獻資料，Dipyridamole 能抑制腺苷再攝取與磷酸二酯酶活性，提高血小板內 cAMP／cGMP 濃度，進而抑制血小板凝集。這與抗血栓用途在生物學上相符。

原適應症為慢性狹心症，屬於冠狀動脈血流不足的疾病，與血栓形成、血小板活化有共同的病理基礎。台灣部分舊許可證也曾載明「血小板集結降低藥」，顯示其抗血小板特性早已被認識。

但需注意，支持文獻多為敘述性綜述，並未提供針對「血栓性疾病」這個廣義疾病名稱的對照試驗，因此目前只能視為研究問題，而非已證實的新用途。

## 臨床試驗證據

目前無相關臨床試驗登記（針對「血栓性疾病」此預測項目）。

## 文獻證據

下表列出與預測相關的代表性文獻（優先 RCT，其次為綜述）。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [26719230](https://pubmed.ncbi.nlm.nih.gov/26719230/) | 2016 | RCT | Lancet | 針對胸膜間皮瘤的貝伐單抗試驗，與 Dipyridamole 及血栓無直接關聯 |
| [18174451](https://pubmed.ncbi.nlm.nih.gov/18174451/) | 2008 | Review | Arterioscler Thromb Vasc Biol | Dipyridamole 抑制磷酸二酯酶，提高 cAMP／cGMP，可抑制血小板凝集及血小板介導的血栓性疾病 |
| [2182246](https://pubmed.ncbi.nlm.nih.gov/2182246/) | 1990 | Review | Clin Cardiol | 回顧阿斯匹靈合併 Dipyridamole 對冠狀動脈血栓的作用與限制 |
| [382146](https://pubmed.ncbi.nlm.nih.gov/382146/) | 1979 | Review | Postgrad Med | 阿斯匹靈、Dipyridamole、sulfinpyrazone 在人體有抗血栓作用 |
| [559478](https://pubmed.ncbi.nlm.nih.gov/559478/) | 1977 | Review（病例報告性質） | Arch Intern Med | 兩例血栓性血小板減少性紫斑症，其中一例在加用 Dipyridamole 後獲得長期緩解 |
| [2440111](https://pubmed.ncbi.nlm.nih.gov/2440111/) | 1987 | 未分類 | Semin Hematol | 抗血小板治療在血栓性血小板減少性紫斑症的角色 |
| [12765506](https://pubmed.ncbi.nlm.nih.gov/12765506/) | 2003 | Review | Med J Aust | 抗血小板藥物可降低心肌梗塞、中風等嚴重血管事件風險 |
| [25697566](https://pubmed.ncbi.nlm.nih.gov/25697566/) | 2015 | 未分類 | Curr Top Med Chem | Dipyridamole 另具抗氧化活性，並有抗血栓與血管擴張作用 |
| [28707198](https://pubmed.ncbi.nlm.nih.gov/28707198/) | 2017 | Review | Cancer Metastasis Rev | 以血小板為標的的藥物作為抗癌治療的可能性 |
| [36696191](https://pubmed.ncbi.nlm.nih.gov/36696191/) | 2023 | Review | J Thromb Haemost | 抗磷脂症候群中的血栓炎症機制 |

### 補充：暫時性腦缺血發作 (TIA) 方向

TIA 是排名第 3 的預測（分數 0.9987），有直接研究該疾病的證據：

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00161070](https://clinicaltrials.gov/study/NCT00161070) | Phase 4 | 完成 | 4500 | ESPRIT：比較阿斯匹靈加 Dipyridamole、輕度抗凝血與單用阿斯匹靈在腦缺血後的療效與安全性 |
| [NCT00738894](https://clinicaltrials.gov/study/NCT00738894) | 不適用 | 完成 | 664 | 卵圓孔未閉合併隱源性中風／TIA，比較 PFO 封堵加抗血小板治療與單用抗血小板治療（Dipyridamole 非研究藥物，關聯較間接） |

相關文獻包括 Cochrane 系統性回顧（[12535415](https://pubmed.ncbi.nlm.nih.gov/12535415/)、[17636684](https://pubmed.ncbi.nlm.nih.gov/17636684/)）、網絡統合分析（[26304937](https://pubmed.ncbi.nlm.nih.gov/26304937/)、[31177983](https://pubmed.ncbi.nlm.nih.gov/31177983/)）及抗血小板治療統合分析（[11786451](https://pubmed.ncbi.nlm.nih.gov/11786451/)）。此方向的整體證據明顯強於「血栓性疾病」，可作為後續優先評估對象。

<!-- review:begin dipyridamole-tia-known-use-rereview-result-2026-11-03 -->

> **重審結果（2026-11-03）**：**撤回**（證據等級 本頁未列等級（「補充：暫時性腦缺血發作 (TIA) 方向」段）→撤回（已核准用途，不列新適應症等級））。暫時性腦缺血發作 (TIA)是本頁正文提到的預測，但它是已核准用途，不是新適應症：dipyridamole 英國 SmPC 的適應症第一項是缺血性中風與暫時性腦缺血發作的次級預防（單用或併用 aspirin）；美國則以 aspirin／dipyridamole 複方（Aggrenox）核准。依站方 2026-11-03 的已核准用途排除原則（任一國官方仿單或許可證核准的用途即視為已知用途，不列為老藥新用預測），撤回這筆預測；模型預測原文保留不改寫。依據：[UK SmPC (emc)：Attia 200 mg Modified-Release Capsules, Hard - Summary of Product Characteristics (SmPC) - (emc) | 3472](https://www.medicines.org.uk/emc/product/3472/smpc)。

<!-- review:end dipyridamole-tia-known-use-rereview-result-2026-11-03 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Dipyridamole 的不重複許可證共 **166 張**：有效單方 52 張、有效複方 0 張、已過期 2 張（未註銷但有效日期早於資料集日期）、已註銷 112 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

<details><summary><strong>有效・單方（截至資料集日期 2026-12-22）</strong>（52 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>劑型</th><th>申請商</th><th>有效日期</th><th>核准適應症</th></tr></thead><tbody><tr><td>內衛藥製字第006489號</td><td>保心丁注射液</td><td>注射劑</td><td>南光化學製藥股份有限公司</td><td>2028/07/25</td><td>取代心肌造影時所需之運動試驗。</td></tr><tr><td>內衛藥製字第015343號</td><td>心妙健注射液</td><td>注射劑</td><td>應元化學製藥股份有限公司</td><td>2028/05/25</td><td>取代心肌造影時所需之運動試驗</td></tr><tr><td>衛署藥製字第001941號</td><td>"優生"滋心膜衣錠</td><td>膜衣錠</td><td>優生製藥廠股份有限公司</td><td>2029/10/04</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第005200號</td><td>平心糖衣錠２５公絲</td><td>糖衣錠</td><td>強生化學製藥廠股份有限公司</td><td>2029/05/25</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第006394號</td><td>沛心寧膜衣錠25毫克</td><td>膜衣錠</td><td>健喬信元醫藥生技股份有限公司</td><td>2029/05/25</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥製字第008380號</td><td>"利達"倍利心糖衣錠</td><td>糖衣錠</td><td>利達製藥股份有限公司</td><td>2028/12/09</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第009983號</td><td>"豐田"即安心糖衣錠</td><td>糖衣錠</td><td>豐田藥品股份有限公司</td><td>2027/08/20</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第013634號</td><td>"永信"待匹力達糖衣錠</td><td>糖衣錠</td><td>永信藥品工業股份有限公司</td><td>2029/10/26</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第013801號</td><td>"生達" 待匹力達糖衣錠</td><td>糖衣錠</td><td>生達化學製藥股份有限公司</td><td>2029/11/11</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第014256號</td><td>待匹力達糖衣錠</td><td>糖衣錠</td><td>信東生技股份有限公司</td><td>2029/02/01</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第014261號</td><td>待匹力達注射液</td><td>注射劑</td><td>信東生技股份有限公司</td><td>2030/02/01</td><td>取代心肌造影時所需之運動試驗</td></tr><tr><td>衛署藥製字第017350號</td><td>"生達"待匹力達注射液</td><td>注射劑</td><td>生達化學製藥股份有限公司</td><td>2029/04/28</td><td>取代心肌造影時所需之運動試驗。</td></tr><tr><td>衛署藥製字第017737號</td><td>"優良"優心寧錠（待匹力達）</td><td>錠劑</td><td>優良化學製藥股份有限公司</td><td>2029/06/05</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第019138號</td><td>"信隆"待匹力達糖衣錠</td><td>糖衣錠</td><td>信隆藥品工業股份有限公司</td><td>2029/05/25</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第019895號</td><td>"榮民"心康寧糖衣錠25毫克(待匹力達)</td><td>糖衣錠</td><td>榮民製藥股份有限公司</td><td>2029/12/21</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第021400號</td><td>心肌正糖衣錠</td><td>糖衣錠</td><td>約克製藥股份有限公司</td><td>2028/05/25</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第021566號</td><td>彼達猛糖衣錠25毫克（待匹力達）</td><td>糖衣錠</td><td>衛肯生技製藥股份有限公司</td><td>2028/05/25</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第021711號</td><td>普多心定糖衣錠（待匹力達）</td><td>糖衣錠</td><td>中美兄弟製藥股份有限公司</td><td>2029/05/25</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第022723號</td><td>舒必緩錠（待匹力達）</td><td>錠劑</td><td>台裕化學製藥廠股份有限公司</td><td>2030/05/25</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第023321號</td><td>彼達猛糖衣錠１２．５毫克（待匹力達）</td><td>糖衣錠</td><td>衛肯生技製藥股份有限公司</td><td>2028/05/25</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第024772號</td><td>"東洲"維心定注射液５公絲/公撮（待匹力達）</td><td>注射劑</td><td>東洲化學製藥廠股份有限公司</td><td>2029/12/31</td><td>取代心肌造影時所需之運動試驗。</td></tr><tr><td>衛署藥製字第025272號</td><td>"正和"得利達蒙糖衣錠２５公絲（待匹力達）</td><td>糖衣錠</td><td>正和製藥股份有限公司新營廠</td><td>2029/05/25</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第025406號</td><td>"正和"保爾心膜衣錠７５公絲</td><td>膜衣錠</td><td>正和製藥股份有限公司新營廠</td><td>2028/05/25</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第025431號</td><td>"東洲"奧力舒心糖衣錠７５公絲（待匹力達）</td><td>糖衣錠</td><td>東洲化學製藥廠股份有限公司</td><td>2028/12/31</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥製字第025686號</td><td>"華興"博心寧膜衣錠25毫克</td><td>膜衣錠</td><td>華興化學製藥廠股份有限公司</td><td>2029/12/31</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第026770號</td><td>血栓淨糖衣錠25毫克(待匹力達)</td><td>糖衣錠</td><td>華樺生技藥品股份有限公司</td><td>2029/12/31</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第027445號</td><td>“衛達”心滴舒糖衣錠５０毫克（待匹力達）</td><td>糖衣錠</td><td>衛達化學製藥股份有限公司</td><td>2029/10/17</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第028592號</td><td>"優生"維諾心膜衣錠75毫克（待匹力達）</td><td>膜衣錠</td><td>優生製藥廠股份有限公司</td><td>2028/04/21</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第031228號</td><td>惠心糖衣錠５０毫克”國嘉”　　　　　　　　　　　　　　　　　 E</td><td>糖衣錠</td><td>國嘉製藥工業股份有限公司幼獅三廠</td><td>2029/01/20</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第031323號</td><td>心耐膜衣錠75公絲（二比待摩）</td><td>膜衣錠</td><td>中國化學製藥股份有限公司新豐工廠</td><td>2029/03/27</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第032046號</td><td>"永信"待匹力達糖衣錠７５公絲</td><td>糖衣錠</td><td>永信藥品工業股份有限公司</td><td>2030/01/04</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第032530號</td><td>心耐糖衣錠25公絲（二比待摩）</td><td>糖衣錠</td><td>中國化學製藥股份有限公司新豐工廠</td><td>2028/12/06</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第034584號</td><td>"羅得"怡心膜衣錠２５公絲（待匹力達）</td><td>膜衣錠</td><td>羅得化學製藥股份有限公司</td><td>2031/11/19</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥製字第037644號</td><td>惠心糖衣錠25毫克 "國嘉"</td><td>糖衣錠</td><td>國嘉製藥工業股份有限公司幼獅三廠</td><td>2029/05/31</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第038495號</td><td>"生達" 待匹力達膜衣錠７５公絲</td><td>膜衣錠</td><td>生達化學製藥股份有限公司</td><td>2030/01/17</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第039042號</td><td>"永勝"心脈順糖衣錠２５毫克</td><td>糖衣錠</td><td>永勝藥品工業股份有限公司</td><td>2030/07/14</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第040976號</td><td>〝應元〞利冠心糖衣錠２５毫克（待匹力達）</td><td>糖衣錠</td><td>應元化學製藥股份有限公司</td><td>2032/03/21</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥製字第041548號</td><td>"瑞安 " 立達脈膜衣錠２５毫克（二吡待摩）</td><td>膜衣錠</td><td>瑞安大藥廠股份有限公司</td><td>2027/09/10</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥製字第041550號</td><td>"瑞安" 立達脈膜衣錠75毫克（二吡待摩）</td><td>膜衣錠</td><td>瑞安大藥廠股份有限公司</td><td>2027/09/10</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥製字第041877號</td><td>普心寧膜衣錠７５公絲（二吡待摩）</td><td>膜衣錠</td><td>世達藥品工業股份有限公司</td><td>2028/01/23</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥製字第041898號</td><td>“新喜”倍心進糖衣錠２５公絲</td><td>糖衣錠</td><td>新喜國際企業股份有限公司</td><td>2028/12/31</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥製字第042535號</td><td>"十全" 暢心膜衣錠５０毫克（二吡待摩）</td><td>膜衣錠</td><td>十全實業股份有限公司</td><td>2028/08/20</td><td>對於慢性狹心症之治療可能有效</td></tr><tr><td>衛署藥製字第043040號</td><td>"十全"沛暢膜衣錠７５公絲（二吡待摩）</td><td>膜衣錠</td><td>十全實業股份有限公司</td><td>2029/06/23</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥製字第043630號</td><td>勇心膜衣錠７５錠</td><td>膜衣錠</td><td>井田國際醫藥廠股份有限公司</td><td>2030/04/01</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥製字第045312號</td><td>"十全" 力心達膜衣錠</td><td>膜衣錠</td><td>十全實業股份有限公司</td><td>2028/01/15</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥製字第057891號</td><td>所雷帝糖衣錠25毫克</td><td>糖衣錠</td><td>中化裕民健康事業股份有限公司</td><td>2028/04/11</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥輸字第023385號</td><td>備鎮心注射液</td><td>注射劑</td><td>裕利股份有限公司</td><td>2027/02/19</td><td>取代心肌造影時所需之運動試驗。</td></tr><tr><td>衛署藥輸字第025628號</td><td>備鎮心®糖衣錠75毫克 (法國廠)</td><td>錠劑</td><td>裕利股份有限公司</td><td>2032/02/20</td><td>對於慢性狹心症之治療可能有效。</td></tr><tr><td>衛署藥陸輸字第000426號</td><td>二吡待摩</td><td>（粉）</td><td>誠品貿易股份有限公司</td><td>2031/03/21</td><td>血小板集結降低藥</td></tr><tr><td>衛部藥輸字第027759號</td><td>二吡待摩</td><td>原料藥結晶性粉末</td><td>宇直泰貿易股份有限公司</td><td>2029/11/12</td><td>血小板集結降低藥</td></tr><tr><td>衛部藥陸輸字第000951號</td><td>二吡待摩</td><td>（粉）</td><td>台灣荃新股份有限公司</td><td>2030/08/25</td><td>血小板集結降低藥。</td></tr><tr><td>衛部藥陸輸字第001036號</td><td>二吡待摩</td><td>（粉）</td><td>漢旭股份有限公司</td><td>2032/01/10</td><td>血小板集結降低藥</td></tr></tbody></table></details>

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（2 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛署藥製字第023644號</td><td>"元宙"弘心寧錠（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2024/05/25</td></tr><tr><td>衛署藥製字第025851號</td><td>"聯邦"優利心糖衣錠２５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2024/05/25</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（112 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥製字第000163號</td><td>平心糖衣錠１２．５公絲</td><td>DIPYRIDAMOLE</td><td>2010/03/05</td></tr><tr><td>內衛藥製字第001036號</td><td>博心定糖衣片</td><td>DIPYRIDAMOLE</td><td>2014/09/04</td></tr><tr><td>內衛藥製字第004907號</td><td>心治寧注射液</td><td>DIPYRIDAMOLE</td><td>2009/12/30</td></tr><tr><td>內衛藥製字第008511號</td><td>保心糖衣錠</td><td>DIPYRIDAMOLE</td><td>1999/07/30</td></tr><tr><td>內衛藥製字第011074號</td><td>"人生"維心寧糖衣錠12.5毫克</td><td>DIPYRIDAMOLE</td><td>2026/08/17</td></tr><tr><td>內衛藥製字第013361號</td><td>培心正糖衣錠</td><td>DIPYRIDAMOLE</td><td>2013/07/11</td></tr><tr><td>內衛藥製字第014866號</td><td>爽爾心錠</td><td>DIPYRIDAMOLE</td><td>1998/03/16</td></tr><tr><td>內衛藥輸字第002575號</td><td>百心康</td><td>DIPYRIDAMOLE</td><td>1986/10/20</td></tr><tr><td>內衛藥輸字第008013號</td><td>百心康</td><td>DIPYRIDAMOLE</td><td>2000/10/20</td></tr><tr><td>衛署藥製字第003853號</td><td>心治寧錠</td><td>DIPYRIDAMOLE</td><td>2009/12/30</td></tr><tr><td>衛署藥製字第004063號</td><td>永舒心平糖衣錠</td><td>DIPYRIDAMOLE</td><td>2016/09/19</td></tr><tr><td>衛署藥製字第004780號</td><td>扶爾心糖衣錠</td><td>DIPYRIDAMOLE</td><td>1991/05/27</td></tr><tr><td>衛署藥製字第005414號</td><td>隱心寧糖衣錠１２．５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2023/07/17</td></tr><tr><td>衛署藥製字第007799號</td><td>心修注射劑</td><td>DIPYRIDAMOLE</td><td>2013/04/08</td></tr><tr><td>衛署藥製字第010802號</td><td>碧克多寧糖衣錠２５毫克</td><td>DIPYRIDAMOLE</td><td></td></tr><tr><td>衛署藥製字第011026號</td><td>暢冠錠</td><td>DIPYRIDAMOLE</td><td>1988/07/19</td></tr><tr><td>衛署藥製字第012383號</td><td>"易陽" 心能糖衣錠25毫克</td><td>DIPYRIDAMOLE</td><td>2019/02/23</td></tr><tr><td>衛署藥製字第013752號</td><td>待匹力達糖衣錠</td><td>DIPYRIDAMOLE</td><td>1999/09/30</td></tr><tr><td>衛署藥製字第014279號</td><td>待匹力達錠</td><td>DIPYRIDAMOLE</td><td>1989/06/20</td></tr><tr><td>衛署藥製字第015092號</td><td>待匹力達糖衣錠</td><td>DIPYRIDAMOLE</td><td>2023/07/07</td></tr><tr><td>衛署藥製字第015351號</td><td>待匹力達注射液</td><td>DIPYRIDAMOLE</td><td>1988/12/31</td></tr><tr><td>衛署藥製字第015511號</td><td>培心正糖衣錠２５公絲</td><td>DIPYRIDAMOLE</td><td>2013/07/11</td></tr><tr><td>衛署藥製字第015734號</td><td>待匹力達糖衣錠１２．５公絲</td><td>DIPYRIDAMOLE</td><td>2005/11/14</td></tr><tr><td>衛署藥製字第015990號</td><td>保心糖衣錠２５公絲</td><td>DIPYRIDAMOLE</td><td>1999/07/30</td></tr><tr><td>衛署藥製字第016124號</td><td>舒爾心糖衣錠（待匹力達）</td><td>DIPYRIDAMOLE</td><td>1990/07/11</td></tr><tr><td>衛署藥製字第017573號</td><td>心冠暢糖衣錠（特匹力達）</td><td>DIPYRIDAMOLE</td><td>2015/04/15</td></tr><tr><td>衛署藥製字第017872號</td><td>"壽元"佑心循注射液（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2023/07/21</td></tr><tr><td>衛署藥製字第018776號</td><td>必賜平糖衣錠（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2009/12/30</td></tr><tr><td>衛署藥製字第018784號</td><td>舒必緩注射液（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2010/03/05</td></tr><tr><td>衛署藥製字第019034號</td><td>代比達脈錠（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2000/09/27</td></tr><tr><td>衛署藥製字第019502號</td><td>"杏輝"派達脈糖衣錠（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2023/07/07</td></tr><tr><td>衛署藥製字第019627號</td><td>培心寧膜衣錠（二吡待摩）</td><td>DIPYRIDAMOLE</td><td></td></tr><tr><td>衛署藥製字第019796號</td><td>心妙健錠（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2005/11/30</td></tr><tr><td>衛署藥製字第019894號</td><td>倍力進糖衣錠（待匹力達）</td><td>DIPYRIDAMOLE</td><td>1998/06/01</td></tr><tr><td>衛署藥製字第020095號</td><td>沛心寧糖衣錠７５公絲（特匹力達）</td><td>DIPYRIDAMOLE</td><td>2010/03/18</td></tr><tr><td>衛署藥製字第022187號</td><td>“成大”冠心糖衣錠（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2023/07/27</td></tr><tr><td>衛署藥製字第022802號</td><td>平心糖衣錠（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2006/04/19</td></tr><tr><td>衛署藥製字第023317號</td><td>待匹力達注射液</td><td>DIPYRIDAMOLE</td><td>2010/02/08</td></tr><tr><td>衛署藥製字第024356號</td><td>康樂待糖衣錠２５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2010/05/24</td></tr><tr><td>衛署藥製字第024512號</td><td>心達平糖衣錠２５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>1991/01/29</td></tr><tr><td>衛署藥製字第025197號</td><td>心脈順糖衣錠２５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2010/03/05</td></tr><tr><td>衛署藥製字第025746號</td><td>配舒心糖衣錠２５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2000/08/04</td></tr><tr><td>衛署藥製字第026008號</td><td>暢心寧糖衣錠２５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2023/12/05</td></tr><tr><td>衛署藥製字第026521號</td><td>順心錠２５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2010/03/05</td></tr><tr><td>衛署藥製字第027511號</td><td>恩福那糖衣錠１２．５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>1997/07/11</td></tr><tr><td>衛署藥製字第027512號</td><td>恩福那糖衣錠２５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2007/06/15</td></tr><tr><td>衛署藥製字第028454號</td><td>備鎮心糖衣錠２５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2017/02/09</td></tr><tr><td>衛署藥製字第028507號</td><td>備鎮心糖衣錠７５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2017/02/09</td></tr><tr><td>衛署藥製字第029432號</td><td>備鎮心糖衣錠５０公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2023/07/12</td></tr><tr><td>衛署藥製字第029765號</td><td>配達膜衣錠２５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2004/05/20</td></tr><tr><td>衛署藥製字第029766號</td><td>"大豐"配達膜衣錠75公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>2023/07/03</td></tr><tr><td>衛署藥製字第030336號</td><td>固心糖衣錠</td><td>DIPYRIDAMOLE</td><td>2010/02/08</td></tr><tr><td>衛署藥製字第033622號</td><td>扶爾心糖衣錠１２．５公絲（待匹力達）</td><td>DIPYRIDAMOLE</td><td>1997/09/23</td></tr><tr><td>衛署藥製字第041288號</td><td>扶爾心糖衣錠１２．５公絲（二比待摩）</td><td>DIPYRIDAMOLE</td><td>2018/03/06</td></tr><tr><td>衛署藥製字第041726號</td><td>心平糖衣錠５０公絲（二比待摩）〝順生〞</td><td>DIPYRIDAMOLE</td><td>2013/11/04</td></tr><tr><td>衛署藥製字第041733號</td><td>心寧糖衣錠７５公絲（二比待摩）〝順生〞</td><td>DIPYRIDAMOLE</td><td>2013/11/04</td></tr><tr><td>衛署藥輸字第000634號</td><td>敵匹利汰毛兒</td><td>DIPYRIDAMOLE</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第004010號</td><td>雙/利摩</td><td>DIPYRIDAMOLE</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第004606號</td><td>備鎮心注射液</td><td>DIPYRIDAMOLE</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第006165號</td><td>敵匹利汰毛兒</td><td>DIPYRIDAMOLE</td><td>2000/10/18</td></tr><tr><td>衛署藥輸字第006401號</td><td>備鎮心糖衣錠７５公絲</td><td>CALCIUM PHOSPHATE DIBASIC、DIPYRIDAMOLE</td><td>1986/05/27</td></tr><tr><td>衛署藥輸字第006405號</td><td>備鎮心糖衣錠２５公絲</td><td>DIPYRIDAMOLE</td><td>1986/04/07</td></tr><tr><td>衛署藥輸字第006595號</td><td>心得寧糖衣錠</td><td>DIPYRIDAMOLE</td><td>1987/11/25</td></tr><tr><td>衛署藥輸字第008134號</td><td>敵匹利汰毛兒</td><td>DIPYRIDAMOLE</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第008232號</td><td>心必利旦錠</td><td>DIPYRIDAMOLE</td><td>1999/09/28</td></tr><tr><td>衛署藥輸字第008358號</td><td>固樂心錠７５公絲</td><td>DIPYRIDAMOLE</td><td>2000/10/18</td></tr><tr><td>衛署藥輸字第008679號</td><td>泰彼心糖衣錠</td><td>DIPYRIDAMOLE</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第008853號</td><td>雙/利摩</td><td>DIPYRIDAMOLE</td><td>1992/12/22</td></tr><tr><td>衛署藥輸字第009073號</td><td>補心寧糖衣錠</td><td>DIPYRIDAMOLE</td><td>2013/01/04</td></tr><tr><td>衛署藥輸字第009510號</td><td>複合備鎮（Ｒ）心膠囊</td><td>DIPYRIDAMOLE</td><td>1991/02/12</td></tr><tr><td>衛署藥輸字第009693號</td><td>路佳斯糖衣錠２５公絲</td><td>DIPYRIDAMOLE</td><td>1995/02/15</td></tr><tr><td>衛署藥輸字第009694號</td><td>路佳斯糖衣錠１２．５公絲</td><td>DIPYRIDAMOLE</td><td>1995/02/15</td></tr><tr><td>衛署藥輸字第010334號</td><td>２，６－雙（二乙醇氨基）－４，８－二呱啶基嘧啶並－〔５，４右</td><td>DIPYRIDAMOLE</td><td>1998/09/15</td></tr><tr><td>衛署藥輸字第010371號</td><td>敵匹利汰毛兒</td><td>DIPYRIDAMOLE</td><td>1995/01/31</td></tr><tr><td>衛署藥輸字第010944號</td><td>德必他糖衣錠２５公絲</td><td>DIPYRIDAMOLE</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第010973號</td><td>冠循舒妥錠</td><td>DIPYRIDAMOLE</td><td>2000/10/18</td></tr><tr><td>衛署藥輸字第010982號</td><td>利心康糖衣錠１２．５公絲</td><td>DIPYRIDAMOLE</td><td>1988/01/18</td></tr><tr><td>衛署藥輸字第010987號</td><td>冠循舒妥愛扶錠</td><td>DIPYRIDAMOLE</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第010997號</td><td>格利心糖衣錠２５公絲</td><td>DIPYRIDAMOLE</td><td>1988/11/10</td></tr><tr><td>衛署藥輸字第011002號</td><td>利心康錠２５公絲</td><td>DIPYRIDAMOLE</td><td>1987/10/30</td></tr><tr><td>衛署藥輸字第011104號</td><td>心脈藥通糖衣錠</td><td>DIPYRIDAMOLE</td><td>2016/05/30</td></tr><tr><td>衛署藥輸字第011365號</td><td>保心吉膠囊</td><td>DIPYRIDAMOLE</td><td>2000/09/04</td></tr><tr><td>衛署藥輸字第013267號</td><td>心必利旦注射液</td><td>DIPYRIDAMOLE</td><td>2004/12/10</td></tr><tr><td>衛署藥輸字第013318號</td><td>心必利旦錠２５公絲</td><td>DIPYRIDAMOLE</td><td>2004/12/10</td></tr><tr><td>衛署藥輸字第013590號</td><td>克絡塞錠７５公絲</td><td>DIPYRIDAMOLE</td><td>2013/12/16</td></tr><tr><td>衛署藥輸字第014345號</td><td>利心諾注射液</td><td>DIPYRIDAMOLE</td><td>2000/09/04</td></tr><tr><td>衛署藥輸字第014346號</td><td>敵匹利達莫</td><td>DIPYRIDAMOLE</td><td>1987/01/10</td></tr><tr><td>衛署藥輸字第014602號</td><td>利心諾糖衣錠２５公絲</td><td>DIPYRIDAMOLE</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第016012號</td><td>達心平糖衣錠７５公絲</td><td>DIPYRIDAMOLE</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第016064號</td><td>利心康錠２５公絲</td><td>DIPYRIDAMOLE</td><td>2009/11/11</td></tr><tr><td>衛署藥輸字第016081號</td><td>利心康糖衣錠１２．５公絲</td><td>DIPYRIDAMOLE</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第016102號</td><td>心惠康糖衣錠</td><td>DIPYRIDAMOLE</td><td>2001/08/02</td></tr><tr><td>衛署藥輸字第016141號</td><td>安吉蒙糖衣錠</td><td>DIPYRIDAMOLE</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第016152號</td><td>待匹力達</td><td>DIPYRIDAMOLE</td><td>1999/12/02</td></tr><tr><td>衛署藥輸字第016505號</td><td>待匹利達</td><td>DIPYRIDAMOLE</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第016646號</td><td>格利奧斯汀注射液</td><td>DIPYRIDAMOLE</td><td>2005/06/15</td></tr><tr><td>衛署藥輸字第017834號</td><td>待匹力達</td><td>DIPYRIDAMOLE</td><td>1999/09/28</td></tr><tr><td>衛署藥輸字第018442號</td><td>可博膜衣錠７５公絲</td><td>DIPYRIDAMOLE</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第018471號</td><td>可博膜衣錠２５公絲</td><td>DIPYRIDAMOLE</td><td>2000/10/20</td></tr><tr><td>衛署藥輸字第018509號</td><td>倍加適糖衣錠</td><td>DIPYRIDAMOLE</td><td>2005/06/15</td></tr><tr><td>衛署藥輸字第018616號</td><td>待匹力達</td><td>DIPYRIDAMOLE</td><td>2005/05/11</td></tr><tr><td>衛署藥輸字第019305號</td><td>待匹力達</td><td>DIPYRIDAMOLE</td><td>1999/06/24</td></tr><tr><td>衛署藥輸字第019603號</td><td>雙/利摩</td><td>DIPYRIDAMOLE</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第019902號</td><td>黛德利那糖衣錠１２．５公絲</td><td>DIPYRIDAMOLE</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第019905號</td><td>黛德劉那糖衣錠２５公絲</td><td>DIPYRIDAMOLE</td><td>1999/09/22</td></tr><tr><td>衛署藥輸字第020244號</td><td>達樂爾錠</td><td>DIPYRIDAMOLE</td><td>2016/06/01</td></tr><tr><td>衛署藥輸字第022742號</td><td>二比待摩</td><td>DIPYRIDAMOLE</td><td>2009/12/31</td></tr><tr><td>衛署藥輸字第023919號</td><td>腦康平持續性藥效膠囊</td><td>DIPYRIDAMOLE、ACETYLSALICYLIC ACID</td><td>2019/10/02</td></tr><tr><td>衛署藥陸輸字第000004號</td><td>二口比待摩</td><td>DIPYRIDAMOLE</td><td>2010/09/21</td></tr><tr><td>衛部藥陸輸字第000919號</td><td>二吡待摩</td><td>Dipyridamole</td><td>2026/06/03</td></tr><tr><td>衛部藥陸輸字第000932號</td><td>二吡待摩</td><td>Dipyridamole</td><td>2026/07/27</td></tr><tr><td>衛部藥陸輸字第000938號</td><td>二吡待摩</td><td>Dipyridamole</td><td>2025/06/12</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-dipyridamole-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Dipyridamole 的資料共有 166 張許可證，其中現行有效 52 張、已註銷 112 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 糖衣錠 | 24 |
| 劑型 | 膜衣錠 | 15 |
| 劑型 | 注射劑 | 6 |
| 劑型 | 錠劑 | 3 |
| 劑型 | （粉） | 3 |
| 劑型 | 原料藥結晶性粉末 | 1 |
| 許可證持有藥商 | 生達化學製藥股份有限公司 | 3 |
| 許可證持有藥商 | 十全實業股份有限公司 | 3 |
| 許可證持有藥商 | 應元化學製藥股份有限公司 | 2 |
| 許可證持有藥商 | 優生製藥廠股份有限公司 | 2 |
| 許可證持有藥商 | 永信藥品工業股份有限公司 | 2 |
| 許可證持有藥商 | 其餘 32 種 | 40 |
| 單複方 | 單方 | 52 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 52 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-dipyridamole-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（來源為知識圖譜的藥物—疾病關係，並非仿單文字）：腎臟疾病、肝臟疾病、血小板減少症、消化性潰瘍、低血壓、痛風、急性冠心症、心肌梗塞、血友病、貧血、胃炎等。
- **藥物交互作用**：共 321 筆，其中中度者包括 Dexfenfluramine、Sibutramine、Fenfluramine；另有與阿斯匹靈、Cimetidine、Omeprazole、Pantoprazole、Metformin、Morphine 等藥物的交互作用紀錄（嚴重程度未分級）。
- 與其他抗血小板藥或抗凝血劑併用時，需特別留意出血風險。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

<!-- review:begin dipyridamole-decision-withdrawn-2026-11-03 -->

> **查核加註（2026-11-03）**：上面的決策與理由是模型報告針對「血栓性疾病 (thrombotic disease)」寫的；這筆預測已於 2026-11-03 重審撤回（已核准用途，不是新適應症），這個決策不再適用，見快速總覽下方的重審結果框。報告原文保留不改寫。依據：[US FDA label (DailyMed)：DIPYRIDAMOLE TABLET, FILM COATED [REMEDYREPACK INC.]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=226099e2-70bb-4b9b-bb52-c20fbca2aec5)。

<!-- review:end dipyridamole-decision-withdrawn-2026-11-03 -->

**理由：**
- 「血栓性疾病」為範圍過廣的疾病名稱，沒有相關臨床試驗，文獻多為綜述或其他疾病，缺乏直接證據，證據等級僅為 L5。
- 機轉上合理（抗血小板），但目前僅能視為研究問題；在 TIA 等具體疾病方向上證據更完整，值得另行評估。

**若要推進需要：**
- 將預測疾病縮小為具體適應症（如 TIA／缺血性中風二級預防、血栓性血小板減少性紫斑症），再蒐集直接研究證據
- 補充詳細的作用機轉資料（MOA）
- 針對 TIA 方向，評估與阿斯匹靈的複方（緩釋劑型）在台灣的可及性與劑型
- 制定出血風險與藥物交互作用的監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測原文未改寫；證據等級與決策只依重審結果（降級、升級或撤回）更新，原值列在下表。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 新增「作用機轉」段（每點附仿單來源） | 新增附來源段落 | [DailyMed：Dipyridamole Tablets, USP 仿單（Amneal）](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=a18b2af5-7c4a-4b7f-92c7-8a76e34da373) |
| 2026-11-03 | 血栓性疾病 (thrombotic disease)：疑為已核准用途，標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [US FDA label (DailyMed)：DIPYRIDAMOLE TABLET, FILM COATED [REMEDYREPACK INC.]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=226099e2-70bb-4b9b-bb52-c20fbca2aec5) |
| 2026-11-03 | 血栓性疾病 (thrombotic disease)預測重審結果（已核准用途，撤回） | 重審：撤回，證據等級 L5→撤回（已核准用途，不列新適應症等級）；快速總覽「證據等級」：原「證據等級／L5」→「證據等級／撤回：血栓性疾病 (thrombotic disease)是已核准用途，不列新適應症證據等級（原值見查核紀錄）」；快速總覽「建議決策」：原「建議決策／Hold」→「建議決策／撤回（已核准用途）」 | [US FDA label (DailyMed)：DIPYRIDAMOLE TABLET, FILM COATED [REMEDYREPACK INC.]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=226099e2-70bb-4b9b-bb52-c20fbca2aec5) |
| 2026-11-03 | 暫時性腦缺血發作 (TIA)：疑為已核准用途，標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [UK SmPC (emc)：Attia 200 mg Modified-Release Capsules, Hard - Summary of Product Characteristics (SmPC) - (emc) | 3472](https://www.medicines.org.uk/emc/product/3472/smpc) |
| 2026-11-03 | 暫時性腦缺血發作 (TIA)預測重審結果（已核准用途，撤回） | 重審：撤回，證據等級 本頁未列等級（「補充：暫時性腦缺血發作 (TIA) 方向」段）→撤回（已核准用途，不列新適應症等級） | [UK SmPC (emc)：Attia 200 mg Modified-Release Capsules, Hard - Summary of Product Characteristics (SmPC) - (emc) | 3472](https://www.medicines.org.uk/emc/product/3472/smpc) |
| 2026-11-03 | 頁首證據等級 | 主預測重審撤回，頁首等級重算（原 L5→N/A），改列「僅已知用途／主預測已撤回」 | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-03 | 「結論與下一步」的決策（主預測「血栓性疾病 (thrombotic disease)」已重審撤回） | 加註 | [US FDA label (DailyMed)：DIPYRIDAMOLE TABLET, FILM COATED [REMEDYREPACK INC.]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=226099e2-70bb-4b9b-bb52-c20fbca2aec5) |
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L5」改為「僅已知用途」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: dipyridamole prescribing information, REMEDYREPACK INC.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=226099e2-70bb-4b9b-bb52-c20fbca2aec5) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 52 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

