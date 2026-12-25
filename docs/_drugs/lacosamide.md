---
layout: default
title: Lacosamide
parent: 僅模型預測 (L5)
nav_order: 160
evidence_level: L5
indication_count: 10
monitor_inn: "Lacosamide"
predicted_indications: ["manic bipolar affective disorder", "Tourette syndrome", "trichotillomania", "nephrogenic syndrome of inappropriate antidiuresis", "migraine disorder", "insomnia (disease)", "migraine with brainstem aura", "myofascial pain syndrome", "obsessive-compulsive disorder", "papillary conjunctivitis"]
last_modified_at: 2026-11-20
description: "Lacosamide：預測新適應症為躁症型雙相情感障礙 (Manic Bipolar Affective Disorder)（證據等級 L5）。原適應症：四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療"
---

# Lacosamide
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

## Lacosamide：從局部癲癇發作到躁症型雙相情感障礙
{: .text-alpha }

## 一句話總結

Lacosamide（立剋癇、維帕特）是一種抗癲癇藥，原本用於局部癲癇發作的單一與輔助治療。
TxGNN 模型預測它可能對**躁症型雙相情感障礙 (Manic Bipolar Affective Disorder)** 有效，
目前**沒有臨床試驗登記**，僅有 **14 篇文獻**，多為觀察性研究、病例報告與回顧，證據偏弱。

> 補充：同一份資料中，**偏頭痛 (Migraine Disorder)** 的證據明顯較強（4 個臨床試驗，含 2 個已完成的 Phase 3），值得優先關注，詳見結論。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療；四歲以上複雜性局部癲癇發作與單純或複雜性局部發作合併次發性全身發作之輔助治療 |
| 預測新適應症 | 躁症型雙相情感障礙 (Manic Bipolar Affective Disorder) |
| TxGNN 預測分數 | 0.9996 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 20 張／共 20 張） |
| 許可證數 | 20 張（有效單方 20／有效複方 0／已註銷 0） |
| 建議決策 | Hold（僅適合作為研究問題） |

<!-- review:begin lacosamide-manic-bipolar-level-rereview-result-2026-11-04 -->

> **重審結果（2026-11-04）**：**維持**（證據等級 L5 不變）。本頁引用的觀察性研究（[PMID 30251375](https://pubmed.ncbi.nlm.nih.gov/30251375/)）收的是急性雙相情感障礙發作的住院病人，不限躁症；雙相情感障礙整體是上層病，依用戶 2026-11-04 決定的重審原則（上層病或病人族群的研究不算），不能算躁症型雙相情感障礙的證據。沒有本藥用於躁症的研究，證據等級維持 L5；原文與文獻保留不動。依據：[TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/)；[PubMed：Lacosamide in bipolar disorder: A 30-day comparison to a retrospective control group treated with other antiepileptics（PMID 30251375）](https://pubmed.ncbi.nlm.nih.gov/30251375/)。

<!-- review:end lacosamide-manic-bipolar-level-rereview-result-2026-11-04 -->

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Lacosamide 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Lacosamide口服溶液在人體中發揮抗癲癇作用的確切機制仍有待完全闡明。體外電生理研究顯示，lacosamide選擇性增強電壓門控鈉通道的緩慢失活，從而穩定過度興奮的神經元膜，並抑制神經元重複放電。」英文原文："The precise mechanism by which Lacosamide oral solution exerts its antiepileptic effects in humans remains to be fully elucidated. In vitro electrophysiological studies have shown that lacosamide selectively enhances slow inactivation of voltage-gated sodium channels, resulting in stabilization of hyperexcitable neuronal membranes and inhibition of repetitive neuronal firing."（[DailyMed: Lacosamide Oral Solution (lacosamide) prescribing information, AvKARE](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5b10986e-0809-b6d1-e063-6394a90a5738)，版本日期 2026-09-09；查閱日期 2026-11-19）。根據文獻與一般藥理知識，Lacosamide 可增強電壓門控鈉離子通道的慢失活，並可能調節 CRMP2 蛋白，進而降低神經元過度興奮。

抗癲癇藥長期以來在精神科被用作情緒穩定劑（如部分鈉離子通道作用藥物），因此癲癇與雙相情感障礙在「神經元興奮性過高」這一點上有共通基礎。這是預測合理性的主要依據，但屬於一般藥理推論，並非本藥的直接證據。

現有文獻中有數項直接相關的研究：一項 30 天回溯性對照研究（雙相患者、無癲癇）、一項 12 週開放標籤先導試驗（雙相憂鬱）、以及少數病例報告。此外也有一則 Lacosamide 誘發雙相患者嗜中性白血球低下的病例，需留意安全性。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

下表僅列出與 Lacosamide 及雙相情感障礙較相關的文獻，以及重要的背景回顧。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [30251375](https://pubmed.ncbi.nlm.nih.gov/30251375/) | 2018 | Cohort | Psychiatry Clin Neurosci | 在無癲癇的雙相患者中，將 Lacosamide 與回溯性對照組（其他抗癲癇藥）做 30 天比較 |
| [29253680](https://pubmed.ncbi.nlm.nih.gov/29253680/) | 2018 | Cohort | Epilepsy Behav | 前瞻性多中心研究，評估 Lacosamide 對局部型難治性癲癇患者憂鬱與焦慮症狀的影響 |
| [33666402](https://pubmed.ncbi.nlm.nih.gov/33666402/) | 2021 | 開放標籤先導試驗 | J Clin Psychopharmacol | 12 週開放標籤試驗，評估 Lacosamide 用於雙相憂鬱的療效與安全性（資料未提供摘要） |
| [28845834](https://pubmed.ncbi.nlm.nih.gov/28845834/) | 2017 | 病例報告 | Acta Biomed | Lacosamide 使合併 PTSD 與額顳葉癲癇的情緒障礙患者臨床穩定 |
| [30275630](https://pubmed.ncbi.nlm.nih.gov/30275630/) | 2018 | 病例報告 | Indian J Psychol Med | 雙相情感障礙合併癲癇患者使用 Lacosamide 後出現嗜中性白血球低下 |
| [29957667](https://pubmed.ncbi.nlm.nih.gov/29957667/) | 2018 | Review | Ther Drug Monit | 抗癲癇藥的治療藥物監測更新；提及部分抗癲癇藥也用於雙相情感障礙 |
| [32693579](https://pubmed.ncbi.nlm.nih.gov/32693579/) | 2020 | Review | ACS Chem Neurosci | CRMP2 在神經退化疾病的可藥物性，與 Lacosamide 可能的作用標靶相關 |
| [22210279](https://pubmed.ncbi.nlm.nih.gov/22210279/) | 2012 | Review | Adv Drug Deliv Rev | 新一代抗癲癇藥的化學與藥動特性回顧 |

---

<!-- review:begin tw-lt-20261225-lacosamide-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Lacosamide 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT01964560](https://clinicaltrials.gov/study/NCT01964560) | A Clinical Study to Investigate the Efficacy and Safety of Lacosamide as an Add on Therapy in Children With Epilepsy With Partial-onset Seizures | Phase 3 | Completed | 540 | Ep0034 220 · Ep0034 222 · Ep0034 224 | 2014-08-13 – 2022-04-13 |
| [NCT01921205](https://clinicaltrials.gov/study/NCT01921205) | Study to Investigate Lacosamide as Add-on Therapy in Subjects ≥4 Years to <17 Years of Age With Partial Onset Seizures | Phase 3 | Completed | 404 | 220 · 222 · 224 | 2013-08-29 – 2017-01-24 |
| [NCT02477839](https://clinicaltrials.gov/study/NCT02477839) | Efficacy and Safety of Lacosamide as Adjunctive Therapy in Subjects ≥1 Month to <4 Years With Partial-onset Seizures | Phase 3 | Completed | 255 | Sp0967 224 | 2015-06-05 – 2020-05-28 |
| [NCT02408523](https://clinicaltrials.gov/study/NCT02408523) | A Study to Assess the Safety and Efficacy of Lacosamide Versus Placebo (a Pill Without Active Medication) in Patients With Idiopathic Generalised Epil… | Phase 3 | Completed | 242 | Sp0982 961 · Sp0982 960 | 2015-04 – 2019-06 |
| [NCT02408549](https://clinicaltrials.gov/study/NCT02408549) | Safety and Efficacy of Lacosamide as Additional Therapy in Patients Suffering From Epileptic Tonic-Clonic Seizures | Phase 3 | Completed | 239 | Ep0012 961 · Ep0012 960 | 2015-08-03 – 2023-03-30 |
| [NCT04627285](https://clinicaltrials.gov/study/NCT04627285) | A Study to Test the Long-term Use of Oral Lacosamide in Pediatric Study Participants Who Completed NCT01964560 (EP0034) or NCT00938912 (SP848) and Rec… | Phase 3 | Completed | 48 | Ep0151 224 | 2020-12-28 – 2025-02-12 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 6 筆，表上列出 6 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-lacosamide-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Lacosamide 的不重複許可證共 **20 張**：有效單方 20 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（20 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥製字第061819號 | 帕平癲 10毫克/毫升注射劑 | 注射液劑 | 友杏生技醫藥股份有限公司中科分公司 | 2029/03/25 | 1. 十六歲以上有或無次發性全身發作的局部癲癇發作患者的單一藥物治療。 2. 十六歲以上之(1)複雜性局部癲癇發作(complex partial seizure)與 (2)單純或… |
| 衛部藥製字第061863號 | “國嘉” 威特糖漿 10毫克/毫升 | 糖漿劑 | 國嘉製藥工業股份有限公司幼獅三廠 | 2029/08/01 | 1.四歲以上有或無次發性全身發作的局部癲癇發作患者的單一藥物治療。 2.四歲以上之(1)複雜性局部癲癇發作(complex partial seizure)與 (2)單純或複雜性局… |
| 衛部藥製字第062402號 | 樂克癲膜衣錠100毫克 | 膜衣錠 | 健喬信元醫藥生技股份有限公司 | 2031/08/07 | 1.四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療。 2.輔助治療以下症狀：四歲以上複雜性局部癲癇發作(complex partial seizure)單純或複雜性局… |
| 衛部藥製字第062417號 | "濟生"樂癲平10毫克/毫升輸液 | 注射劑 | 濟生醫藥生技股份有限公司 | 2031/09/18 | 1.四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療。 2.輔助治療以下症狀： 四歲以上複雜性局部癲癇發作(complex partial seizure)與單純或複雜… |
| 衛部藥輸字第026283號 | 維帕特 10毫克/毫升輸液溶液 | 注射液 | 台灣優時比貿易有限公司 | 2029/03/25 | 1.四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療。 2.輔助治療以下症狀： (1) 四歲以上複雜性局部癲癇發作(complex partial seizure)與單… |
| 衛部藥輸字第026284號 | 維帕特 50毫克膜衣錠 | 膜衣錠 | 台灣優時比貿易有限公司 | 2029/03/25 | 1.四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療。 2.輔助治療以下症狀： (1) 四歲以上複雜性局部癲癇發作(complex partial seizure)與單… |
| 衛部藥輸字第026285號 | 維帕特 100毫克膜衣錠 | 膜衣錠 | 台灣優時比貿易有限公司 | 2029/03/25 | 1.四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療。 2.輔助治療以下症狀： (1) 四歲以上複雜性局部癲癇發作(complex partial seizure)與單… |
| 衛部藥輸字第026286號 | 維帕特 150毫克膜衣錠 | 膜衣錠 | 台灣優時比貿易有限公司 | 2029/03/25 | 1.四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療。 2.輔助治療以下症狀： (1) 四歲以上複雜性局部癲癇發作(complex partial seizure)與單… |
| 衛部藥輸字第026287號 | 維帕特 200毫克膜衣錠 | 膜衣錠 | 台灣優時比貿易有限公司 | 2029/03/25 | 1.四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療。 2.輔助治療以下症狀： (1) 四歲以上複雜性局部癲癇發作(complex partial seizure)與單… |
| 衛部藥輸字第026892號 | 維帕特糖漿 10毫克/毫升 | 糖漿劑 | 台灣優時比貿易有限公司 | 2031/08/17 | 1.四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療。 2.輔助治療以下症狀： (1) 四歲以上複雜性局部癲癇發作(complex partial seizure)與單… |
| 衛部藥輸字第028129號 | L-乙醯絲苄醯胺 | （粉） | 台灣荃新股份有限公司 | 2031/07/08 | 抗癲癇藥 |
| 衛部藥輸字第028244號 | L-乙醯絲苄醯胺 | （粉） | 東譽興業股份有限公司 | 2027/01/11 | 抗癲癇藥 |
| 衛部藥輸字第028245號 | L-乙醯絲苄醯胺 | （粉） | 丞泰企業有限公司 | 2032/01/11 | 抗癲癇藥 |
| 衛部藥輸字第028505號 | 克麥癲膜衣錠150毫克 | 膜衣錠 | 凱沛爾藥品有限公司 | 2028/07/04 | 1. 四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療 2. 四歲以上之 ( 1 )複雜性局部癲癇發作(complex partial seizure)與 ( 2 )單… |
| 衛部藥輸字第028506號 | 克麥癲膜衣錠100毫克 | 膜衣錠 | 凱沛爾藥品有限公司 | 2028/07/04 | 1. 四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療 2. 四歲以上之 ( 1 )複雜性局部癲癇發作(complex partial seizure)與 ( 2 )單… |
| 衛部藥輸字第028507號 | 克麥癲膜衣錠50毫克 | 膜衣錠 | 凱沛爾藥品有限公司 | 2028/07/04 | 1. 四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療 2. 四歲以上之 ( 1 )複雜性局部癲癇發作(complex partial seizure)與 ( 2 )單… |
| 衛部藥輸字第028529號 | 克麥癲膜衣錠200毫克 | 膜衣錠 | 凱沛爾藥品有限公司 | 2028/08/08 | 1. 四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療 2. 四歲以上之 ( 1 )複雜性局部癲癇發作(complex partial seizure)與 ( 2 )單… |
| 衛部藥輸字第028686號 | 立剋癇膜衣錠100毫克 | 膜衣錠 | 毅有生技醫藥股份有限公司 | 2029/03/29 | 1.四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療。 2.四歲以上之(1)複雜性局部癲癇發作(complex partial seizure)與(2)單純或複雜性局部… |
| 衛部藥輸字第028689號 | 立剋癇膜衣錠200毫克 | 膜衣錠 | 毅有生技醫藥股份有限公司 | 2029/03/29 | 1.四歲以上有或無次發性全身發作的局部癲癇發作病人的單一藥物治療。 2.四歲以上之(1)複雜性局部癲癇發作(complex partial seizure)與(2)單純或複雜性局部… |
| 衛部藥陸輸字第001096號 | L-乙醯絲苄醯胺 | （粉） | 漢旭股份有限公司 | 2028/03/23 | 抗癲癇藥 |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-lacosamide-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Lacosamide 的資料共有 20 張許可證，其中現行有效 20 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 11 |
| 劑型 | （粉） | 4 |
| 劑型 | 糖漿劑 | 2 |
| 劑型 | 注射液劑 | 1 |
| 劑型 | 注射劑 | 1 |
| 劑型 | 注射液 | 1 |
| 許可證持有藥商 | 台灣優時比貿易有限公司 | 6 |
| 許可證持有藥商 | 凱沛爾藥品有限公司 | 4 |
| 許可證持有藥商 | 毅有生技醫藥股份有限公司 | 2 |
| 許可證持有藥商 | 友杏生技醫藥股份有限公司中科分公司 | 1 |
| 許可證持有藥商 | 國嘉製藥工業股份有限公司幼獅三廠 | 1 |
| 許可證持有藥商 | 其餘 6 種 | 6 |
| 單複方 | 單方 | 20 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 20 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-lacosamide-1 -->

## 安全性考量

- **藥物交互作用**：共查得 25 筆交互作用，其中列為 **Major** 的有 Dolasetron、Ceritinib、Siponimod；其餘多為 Moderate，例如 Clarithromycin、Ethanol、Cobicistat、Chloroquine、Hydroxychloroquine、Mefloquine、Lidocaine、Ketoconazole、Fingolimod、Imatinib、Sunitinib 等。多數與可能影響心臟傳導（QT 或心律）的藥物有關。
- **知識圖譜標示的疾病關注**：模型的知識圖譜列出與下列疾病相關的禁忌關聯：心房顫動、心房撲動、房室傳導阻滯、病竇症候群、冠狀動脈疾病、心肌缺血、肝臟疾病、膽囊疾病、姿勢性低血壓與姿勢性心搏過速症候群等。此為知識圖譜推論，並非仿單禁忌，需以原廠仿單為準。
- **文獻中的安全訊號**：雙相患者曾出現 Lacosamide 相關嗜中性白血球低下的病例報告。

其他警語與禁忌症請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 對躁症型雙相情感障礙而言，目前沒有臨床試驗，證據僅有小型回溯性研究、開放標籤先導試驗與病例報告，且機轉資料缺漏，只能視為研究問題。
- 另有嗜中性白血球低下的安全訊號，加上心臟傳導相關的交互作用與疾病關注，需要審慎評估。

**若要推進需要：**
- 取得 Lacosamide 作用機轉（MOA）的完整資料。
- 針對躁症急性期設計隨機、安慰劑對照的臨床試驗，並預先規劃血液學與心電圖監測。
- 檢視 2018 年 30 天對照研究與 2021 年先導試驗的完整結果。

**備選方向（偏頭痛）：**
同一份資料中，偏頭痛的評估為 L2、建議 Proceed with Guardrails。已有 2 個已完成的 Phase 3 試驗（NCT05851781 對比 propranolol；NCT05632133 為 CGRP 生物標記先導研究）、1 個已完成的 Phase 2 試驗（NCT00440518），以及一個 Phase 3 狀態未知的對比 topiramate 試驗（NCT06243692）。2026 年另有一篇 Lacosamide 對比 propranolol 的雙盲 RCT（PMID 41863672）。不過這些試驗的療效結果未在本次資料中提供，需先查證再決定是否推進，這個適應症若要優先評估，建議另行撰寫專屬報告。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L3」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-04 | 主預測證據等級與研究設計不符，標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-04 | 躁症型雙相情感障礙（主預測）證據等級重審結果 | 重審：維持，證據等級 L5 不變（2026-11-04 修訂，前版保留於紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/)；[PubMed：Lacosamide in bipolar disorder: A 30-day comparison to a retrospective control group treated with other antiepileptics（PMID 30251375）](https://pubmed.ncbi.nlm.nih.gov/30251375/) |
| 2026-11-04 | 頁首證據等級 | 查核撤回（2026-11-04：同日改判：PMID 30251375 收的是急性雙相情感障礙發作的病人（不限躁症），屬上層病的研究，主預測維持 L5（lacosamide-manic-bipolar-level-rereview-result-2026-11-04 改為 maintain），這筆頁首／描述的 L5→L3 變更撤回。；原為頁首等級依總覽表重算（原 L5→L3）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-04 | 頁面描述（description）的證據等級 | 查核撤回（2026-11-04：同日改判：PMID 30251375 收的是急性雙相情感障礙發作的病人（不限躁症），屬上層病的研究，主預測維持 L5（lacosamide-manic-bipolar-level-rereview-result-2026-11-04 改為 maintain），這筆頁首／描述的 L5→L3 變更撤回。；原為頁面描述（description）的「證據等級 L5」改為「證據等級 L3」（依頁首等級；其他文字未改，原文留在紀錄）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Lacosamide Oral Solution (lacosamide) prescribing information, AvKARE](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=5b10986e-0809-b6d1-e063-6394a90a5738) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 20 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 6 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

