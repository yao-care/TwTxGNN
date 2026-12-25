---
layout: default
title: Brodalumab
parent: 僅模型預測 (L5)
nav_order: 47
evidence_level: L5
indication_count: 10
monitor_inn: "Brodalumab"
predicted_indications: ["strongyloidiasis", "eye disease", "vitamin deficiency disorder", "von Hippel anomaly", "isolated optic neuritis", "optic perineuritis", "chronic relapsing inflammatory optic neuropathy", "recurrent idiopathic neuroretinitis", "nodular episcleritis", "episcleritis periodica fugax"]
last_modified_at: 2026-11-20
description: "Brodalumab：預測新適應症為類圓線蟲症 (Strongyloidiasis)（證據等級 L5）。原適應症：斑塊性乾癬：治療適合接受全身性治療的中至重度斑塊性乾癬成人病人（另含膿疱性乾癬、乾癬性關節炎、僵直性脊椎炎、掌蹠膿皰症）"
---

# Brodalumab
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

## Brodalumab：從斑塊性乾癬到絛蟲樣線蟲感染（類圓線蟲症）
{: .text-alpha }

## 一句話總結

Brodalumab（立美西膚）是一種 IL-17 受體 A（IL-17RA）阻斷劑，原本用於斑塊性乾癬等免疫相關皮膚與關節疾病。
TxGNN 模型預測它可能對**類圓線蟲症 (Strongyloidiasis)** 有效，但目前**沒有任何臨床試驗或文獻**支持，且機轉方向反而不利。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 斑塊性乾癬：治療適合接受全身性治療的中至重度斑塊性乾癬成人病人（另含膿疱性乾癬、乾癬性關節炎、僵直性脊椎炎、掌蹠膿皰症） |
| 預測新適應症 | 類圓線蟲症 (Strongyloidiasis) |
| TxGNN 預測分數 | 0.9984 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 1 張／共 1 張） |
| 許可證數 | 1 張（有效單方 1／有效複方 0／已註銷 0） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Brodalumab 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Brodalumab 為一種人類單株 IgG2 抗體，可選擇性與人類 IL-17RA 結合，並抑制其與細胞激素 IL-17A、IL-17F、IL-17C、IL-17A/F 異二聚體及 IL-25 的交互作用。IL-17RA 是一種表現於細胞表面的蛋白質，為多種 IL-17 家族細胞激素所使用之受體複合物的必要組成部分。」英文原文："Brodalumab is a human monoclonal IgG2 antibody that selectively binds to human IL-17RA and inhibits its interactions with cytokines IL-17A, IL-17F, IL-17C, IL-17A/F heterodimer, and IL-25. IL-17RA is a protein expressed on the cell surface and is a required component of receptor complexes utilized by multiple IL-17 family cytokines."（[DailyMed: Siliq (brodalumab) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a550c33-456a-4833-814e-8591aea7c688)，版本日期 2026-05-28；查閱日期 2026-11-19）。依已知資訊，Brodalumab 是針對 IL-17RA 的單株抗體，可同時阻斷多種 IL-17 家族細胞激素的訊號。

IL-17 訊號對黏膜免疫與抗寄生蟲（含蠕蟲）的宿主防禦有貢獻。阻斷此路徑預期會**削弱**宿主防禦，而非幫助清除感染。因此，這項預測缺乏臨床證據，機轉方向也不利，較可能只是模型的統計關聯，而非真正可行的治療方向。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

（備註：此預測排名第 2 的「眼部疾病」雖有 3 篇文獻，但皆為動物牙周炎研究、白塞氏病的矛盾反應個案，以及藥物相關葡萄膜炎的藥物警訊分析，提示的是潛在風險而非療效，與本預測的新適應症無關。）

<!-- review:begin tw-lt-20261225-brodalumab-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Brodalumab 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02985983](https://clinicaltrials.gov/study/NCT02985983) | A Study of Brodalumab in Subjects With Axial Spondyloarthritis (axSpA) | Phase 3 | Completed | 159 | Chang Gung Medical Foundation, Kaohsiung Chang Gung Memorial Hospital · Kaohsiung Medical University Chung-Ho Memorial Hospital · Kaohsiung Veterans General Hospital 等 8 家 | 2017-03-07 – 2019-09-23 |
| [NCT01902290](https://clinicaltrials.gov/study/NCT01902290) | Study of Efficacy and Safety of Brodalumab Compared With Placebo in Adults With Inadequately Controlled Asthma With High Bronchodilator Reversibility | Phase 2 | Terminated | 421 | Research Site | 2013-05-22 – 2015-05-15 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 2 筆，表上列出 2 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-brodalumab-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Brodalumab 的不重複許可證共 **1 張**：有效單方 1 張、有效複方 0 張、已註銷 0 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（1 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部菌疫輸字第001076號 | 立美西膚皮下注射劑210毫克 | 注射液劑 | 台灣大昌華嘉股份有限公司 | 2028/06/25 | １、 斑塊性乾癬：治療適合接受全身性治療的中至重度斑塊性乾癬成人病人。 ２、膿疱性乾癬：治療適合接受全身性治療的膿疱性乾癬之成人病人。 ３、乾癬性關節炎：治療對疾病緩解型抗風濕性藥… |

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-brodalumab-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Brodalumab 的資料共有 1 張許可證，其中現行有效 1 張、已註銷 0 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射液劑 | 1 |
| 許可證持有藥商 | 台灣大昌華嘉股份有限公司 | 1 |
| 單複方 | 單方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 1 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-brodalumab-1 -->

## 安全性考量

- **知識圖譜標示的潛在禁忌疾病**：克隆氏症 (Crohn disease)、發炎性腸道疾病 (inflammatory bowel disease)、克隆氏結腸炎 (Crohn's colitis)。此資訊來自知識圖譜的藥物－疾病關聯，並非仿單原文，須對照原廠仿單確認。
- **藥物交互作用**：共查得 68 筆，以下為其中主要項目：
  - **嚴重 (Major)**：Adalimumab、Baricitinib、Certolizumab pegol、卡介苗（BCG, Tice 株活菌）。多與免疫抑制疊加、感染風險或活性疫苗有關。
  - **中度 (Moderate)**：Roflumilast、Alefacept、Alemtuzumab、Anakinra、Canakinumab、破傷風類毒素疫苗、炭疽疫苗、霍亂活疫苗等。
  - **輕微 (Minor)**：各種鋅鹽（醋酸鋅、葡萄糖酸鋅、硫酸鋅、氯化鋅）。
- 其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 該預測只有模型分數支持，沒有臨床試驗與文獻，證據等級為 L5。
- IL-17RA 阻斷可能削弱抗蠕蟲免疫，機轉方向不利，且有感染相關的安全性顧慮。

**若要推進需要：**
- 補充 Brodalumab 的作用機轉資料（MOA）。
- 先做 IL-17 訊號在類圓線蟲感染中角色的前臨床或機轉研究，確認是否有任何潛在益處。
- 在有支持性證據之前，不建議投入臨床開發。
- 另可評估排名第 2 的眼部發炎類適應症，但現有文獻偏向風險訊號，需更多資料才能判斷。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Siliq (brodalumab) prescribing information, Bausch Health US LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=1a550c33-456a-4833-814e-8591aea7c688) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 1 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 2 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

