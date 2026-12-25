---
layout: default
title: Raloxifene
parent: 僅模型預測 (L5)
nav_order: 238
evidence_level: L5
indication_count: 4
monitor_inn: "Raloxifene"
predicted_indications: ["duodenal ulcer (disease)", "hypoalphalipoproteinemia", "duodenal obstruction", "duodenogastric reflux"]
last_modified_at: 2026-11-20
description: "Raloxifene：預測新適應症為十二指腸潰瘍 (Duodenal Ulcer)（證據等級 L5）。原適應症：預防及治療停經後婦女骨質疏鬆症"
---

# Raloxifene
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

## Raloxifene：從停經後婦女骨質疏鬆症到十二指腸潰瘍 (Duodenal Ulcer)
{: .text-alpha }

## 一句話總結

Raloxifene（雷洛昔芬）是一種非固醇性抗雌激素藥，原本用於預防及治療停經後婦女骨質疏鬆症。
TxGNN 模型預測它可能對**十二指腸潰瘍 (Duodenal Ulcer)** 有效，
但目前**沒有任何臨床試驗或文獻**支持這個方向，僅屬模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 預防及治療停經後婦女骨質疏鬆症 |
| 預測新適應症 | 十二指腸潰瘍 (Duodenal Ulcer) |
| TxGNN 預測分數 | 0.9972 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 4 張／共 7 張） |
| 許可證數 | 7 張（有效單方 4／有效複方 0／已註銷 3） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Raloxifene 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Raloxifene 為一種雌激素促效劑／拮抗劑，通常稱為選擇性雌激素受體調節劑（SERM）。Raloxifene 的生物作用主要經由與雌激素受體結合而介導。此結合可在某些組織中活化雌激素路徑（促效作用），而在其他組織中阻斷雌激素路徑（拮抗作用）。」英文原文："Raloxifene is an estrogen agonist/antagonist, commonly referred to as a selective estrogen receptor modulator (SERM). The biological actions of raloxifene are largely mediated through binding to estrogen receptors. This binding results in activation of estrogenic pathways in some tissues (agonism) and blockade of estrogenic pathways in others (antagonism)."（[DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9)，版本日期 2026-02-11；查閱日期 2026-11-19）。根據已知資訊，Raloxifene 是選擇性雌激素受體調節劑（SERM），
在骨質疏鬆症中的療效已被證實。但它並沒有已知的抑制胃酸或保護黏膜作用，
因此機轉上是否適用於十二指腸潰瘍，目前無法證實。

原適應症（停經後骨質疏鬆）屬於骨代謝與荷爾蒙相關疾病，與消化道潰瘍在病理上沒有明顯關聯。
TxGNN 模型（深度學習）的高分預測可能反映模型從相關疾病間學到的相似性，並非生物學證據，缺乏任何臨床或文獻佐證，應視為待驗證的假說。

同一份預測清單中的其他候選（低 HDL 血症、十二指腸阻塞、十二指腸胃逆流）同樣只有模型預測，沒有臨床證據。
其中十二指腸阻塞主要是結構性或機械性問題，SERM 在藥理上並無合理的作用途徑。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-raloxifene-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Raloxifene 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT03006003](https://clinicaltrials.gov/study/NCT03006003) | Osteoporosis Treatment in Post-menopausal Women | Phase 4 | Unknown | 500 | outpatient clinic of the Division of Endocrinology and Metabolism in Taichung Veterans General Hospital · Taichung Veterans General Hospital | 2017-01-01 – 2021-12 |
| [NCT00383422](https://clinicaltrials.gov/study/NCT00383422) | Study Comparing Arzoxifene With Raloxifene in Women After Menopause With Osteoporosis | Phase 3 | Completed | 320 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Mon - Fri from 9 AM to 5 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician. | 2006-10 – 2008-07 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 2 筆，表上列出 2 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-raloxifene-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Raloxifene 的不重複許可證共 **7 張**：有效單方 4 張、有效複方 0 張、已註銷 3 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（4 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第024023號 | 鈣穩膜衣錠60毫克 | 膜衣錠 | 美時化學製藥股份有限公司 | 2029/06/28 | 預防及治療停經後婦女骨質疏鬆症。 |
| 衛署藥輸字第025807號 | 希鈣膜衣錠60毫克 | 膜衣錠 | 西海生技股份有限公司 | 2027/08/30 | 預防及治療停經後婦女骨質疏鬆症。 |
| 衛部藥製字第059410號 | "五洲"骨鬆膜衣錠60毫克 | 膜衣錠 | 五洲製藥股份有限公司 | 2027/01/09 | 預防及治療停經後婦女骨質疏鬆症。 |
| 衛部藥製字第059774號 | 樂骨康膜衣錠60毫克 | 膜衣錠 | 健喬信元醫藥生技股份有限公司 | 2027/09/14 | 預防及治療停經後婦女骨質疏鬆症。 |

<details><summary><strong>已註銷</strong>（3 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第022717號</td><td>鈣穩膜衣錠６０公絲</td><td>RALOXIFENE HYDROCHLORIDE</td><td>2016/06/03</td></tr><tr><td>衛部藥輸字第026236號</td><td>力骨實膜衣錠60毫克</td><td>RALOXIFENE HYDROCHLORIDE</td><td>2016/04/06</td></tr><tr><td>衛部藥輸字第027694號</td><td>鹽酸雷洛昔芬</td><td>RALOXIFENE HYDROCHLORIDE</td><td>2025/06/09</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-raloxifene-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Raloxifene 的資料共有 7 張許可證，其中現行有效 4 張、已註銷 3 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 4 |
| 許可證持有藥商 | 美時化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 西海生技股份有限公司 | 1 |
| 許可證持有藥商 | 五洲製藥股份有限公司 | 1 |
| 許可證持有藥商 | 健喬信元醫藥生技股份有限公司 | 1 |
| 單複方 | 單方 | 4 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 4 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-raloxifene-1 -->

## 安全性考量

- **知識圖譜標示的禁忌相關疾病**（來自 TxGNN 知識圖譜的藥物-疾病禁忌關聯，並非仿單原文）：
  - 心血管與血栓類：高血壓、心房顫動、血栓性靜脈炎、冠狀動脈疾病、中風、腦血管疾病、腦梗塞、肺栓塞、視網膜動脈阻塞、血栓形成傾向、短暫性腦缺血發作、椎基底動脈循環不全、抗磷脂症候群
  - 肝膽與代謝類：肝臟疾病、膽囊疾病、高三酸甘油酯血症
  - 腎臟：腎功能不全
- **藥物交互作用**：已查得 129 筆潛在交互作用，但資料中的風險等級皆為未知。部分列出的藥物包括 Calcitriol、Pantoprazole、Glimepiride、Metformin、Doxycycline、Simvastatin、Morphine 等。

其他警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有任何臨床試驗或文獻支持，證據等級僅為 L5。
- Raloxifene 的 SERM 機轉與十二指腸潰瘍的病理沒有可說明的關聯，且已知有血栓與心血管相關的安全性顧慮。

**若要推進需要：**
- 取得完整的作用機轉資料（MOA），評估與潰瘍病理的可能連結
- 進行文獻與臨床試驗的系統性檢索，確認是否有任何支持或反對的證據
- 若有機轉假說，先做前臨床研究（如動物潰瘤模型）驗證
- 評估目標族群的血栓、心血管風險，並確認可接受的安全性範圍

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Evista (raloxifene hydrochloride) prescribing information, Eli Lilly and Company](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fcaaa6dc-74e8-4fb8-800c-5574bf0f8de9) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 4 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 2 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

