---
layout: default
title: Acebutolol
parent: 僅模型預測 (L5)
nav_order: 11
evidence_level: L5
indication_count: 1
last_modified_at: 2026-11-20
description: "Acebutolol：預測新適應症為惡性高血壓性腎病變 (Malignant Hypertensive Renal Disease)（證據等級 L5）。原適應症：高血壓、狹心症、心律不整（心室性心律不整、上心室性心律不整）"
monitor_inn: "Acebutolol"
predicted_indications: ["malignant hypertensive renal disease"]
---

# Acebutolol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **1** 個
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

## Acebutolol：從高血壓、狹心症、心律不整到惡性高血壓性腎病變
{: .text-alpha }

## 一句話總結

Acebutolol（鹽酸阿西布特洛）是一種 Beta 交感神經遮斷劑，原本用於高血壓、狹心症與心律不整（心室性及上心室性）。
TxGNN 模型預測它可能對**惡性高血壓性腎病變 (Malignant Hypertensive Renal Disease)** 有效，但目前**沒有臨床試驗與文獻**直接支持，僅有模型預測。

---

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 高血壓、狹心症、心律不整（心室性心律不整、上心室性心律不整） |
| 預測新適應症 | 惡性高血壓性腎病變 (Malignant Hypertensive Renal Disease) |
| TxGNN 預測分數 | 0.9910 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 27 張） |
| 許可證數 | 27 張（有效單方 3／有效複方 0／已過期 1／已註銷 23） |
| 建議決策 | Hold |

---

## 為什麼這個預測合理？

根據美國 FDA 核准的 Acebutolol 仿單（Prescribing Information）「Clinical Pharmacology」段（非官方翻譯）：「Acebutolol 為一種心臟選擇性 β-腎上腺素受體阻斷劑，在其治療有效劑量範圍內具有輕微的內在擬交感神經活性（ISA）。」英文原文："Acebutolol is a cardioselective, β-adrenoreceptor blocking agent, which possesses mild intrinsic sympathomimetic activity (ISA) in its therapeutically effective dose range."（[DailyMed: acebutolol hydrochloride prescribing information, AvKARE](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fa40a564-a579-15c1-e053-6294a90ad8e9)，版本日期 2026-01-13；查閱日期 2026-11-19）。根據已知資訊，Acebutolol 是具有內在擬交感活性的心臟選擇性 Beta-1 阻斷劑，能降低血壓、減慢心跳並減少腎素釋放。

原適應症「高血壓」與預測的「惡性高血壓性腎病變」在病理上密切相關：長期、嚴重的血壓升高會造成腎臟小血管損傷。控制血壓與抑制腎素—血管張力素系統的活化，理論上有助於減緩腎臟傷害。

不過，這僅屬機轉上的推論。作用機轉已連同出處引用於上文（[DailyMed](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fa40a564-a579-15c1-e053-6294a90ad8e9)）。

另有一個相關的次要預測是**惡性腎血管性高血壓 (Malignant Renovascular Hypertension)**（分數同為 0.9910）。其機轉較為合理，因為腎血管性高血壓由腎素驅動，而 Beta 阻斷劑可減少腎素釋放。此預測有一篇 1975 年的病例系列（證據等級 L4），屬間接證據。

---

## 臨床試驗證據

目前無相關臨床試驗登記。

---

## 文獻證據

針對主要預測（惡性高血壓性腎病變），目前無相關文獻。

針對次要預測（惡性腎血管性高血壓），僅有下列一篇間接證據：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [768911](https://pubmed.ncbi.nlm.nih.gov/768911/) | 1975 | 病例系列 | La Nouvelle presse medicale | 50 位高血壓患者使用 Acebutolol（單用或併用其他降壓藥）進行為期一年的開放性試驗，74% 療效良好或中等，26% 治療失敗，耐受性佳；內容亦涉及腎血管性高血壓，但並非針對惡性型態 |

---

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Acebutolol 的不重複許可證共 **27 張**：有效單方 3 張、有效複方 0 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 23 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第041669號 | "生達" 舒爾心膜衣錠４００公絲（艾思布妥） | 膜衣錠 | 生達化學製藥股份有限公司 | 2027/10/28 | 高血壓、狹心症、心律不整、（心室性心律不整、上心室性心律不整）。 |
| 衛署藥製字第042967號 | 心適錠４００公絲（艾思布妥）〝應元〞 | 錠劑 | 應元化學製藥股份有限公司 | 2029/05/20 | 高血壓、狹心症、心律不整（心室性心律不整、上心室性心律不整）。 |
| 衛部藥輸字第026664號 | 鹽酸阿西布特洛 | （粉） | 新雙隆生技股份有限公司 | 2030/11/02 | Beta交感神經遮斷劑 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛署藥製字第047472號</td><td>順律膜衣錠400毫克</td><td>ACEBUTOLOL HCL</td><td>2025/08/08</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（23 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第041627號</td><td>內外安賜妥錠４００公絲（艾思布妥）</td><td>ACEBUTOLOL HCL</td><td>2019/01/03</td></tr><tr><td>衛署藥製字第042342號</td><td>"壽元"心普膜衣錠４００公絲（艾思布妥）</td><td>ACEBUTOLOL HCL</td><td>2025/04/29</td></tr><tr><td>衛署藥製字第042343號</td><td>艾心樂錠４００公絲（艾思布妥）</td><td>ACEBUTOLOL HCL</td><td>2011/02/22</td></tr><tr><td>衛署藥製字第042909號</td><td>壓心平錠４００公絲（艾思布妥）〝永昌〞</td><td>ACEBUTOLOL HCL</td><td>2020/10/05</td></tr><tr><td>衛署藥製字第042947號</td><td>"健亞"健特樂膜衣錠400毫克(艾思布妥)</td><td>ACEBUTOLOL HCL</td><td>2014/12/19</td></tr><tr><td>衛署藥製字第042999號</td><td>康心寧膜衣錠４００公絲（艾思布妥）〝溫士頓〞</td><td>ACEBUTOLOL HCL</td><td>2019/05/15</td></tr><tr><td>衛署藥製字第044081號</td><td>順舒德膠囊200毫克</td><td>ACEBUTOLOL HCL</td><td>2023/07/07</td></tr><tr><td>衛署藥輸字第005720號</td><td>心施德注射液</td><td>ACEBUTOLOL HCL</td><td>1999/07/19</td></tr><tr><td>衛署藥輸字第005721號</td><td>心施德膠囊１００公絲</td><td>ACEBUTOLOL (HCL)</td><td>2010/06/01</td></tr><tr><td>衛署藥輸字第006049號</td><td>心施德膜衣錠400毫克</td><td>ACEBUTOLOL HCL</td><td>2020/11/03</td></tr><tr><td>衛署藥輸字第010292號</td><td>普定心注射液</td><td>ACEBUTOLOL (HCL)</td><td>1989/10/05</td></tr><tr><td>衛署藥輸字第010304號</td><td>普定心膜衣錠２００公絲</td><td>ACEBUTOLOL (HCL)</td><td>1989/10/05</td></tr><tr><td>衛署藥輸字第010309號</td><td>普定心膜衣錠４００公絲</td><td>ACEBUTOLOL (HCL)</td><td>1989/10/05</td></tr><tr><td>衛署藥輸字第012673號</td><td>血平定錠</td><td>HYDROCHLOROTHIAZIDE (EQ TO 3,4-DIHYDROCHLOROTHIAZIDE)、ACEBUT…</td><td>1994/04/28</td></tr><tr><td>衛署藥輸字第017325號</td><td>普定心膜衣錠４００公絲</td><td>ACEBUTOLOL (HCL)</td><td>1990/07/07</td></tr><tr><td>衛署藥輸字第017326號</td><td>普定心注射液</td><td>ACEBUTOLOL (HCL)</td><td>1990/07/07</td></tr><tr><td>衛署藥輸字第017327號</td><td>普定心膜衣錠２００公絲</td><td>ACEBUTOLOL (HCL)</td><td>1990/07/07</td></tr><tr><td>衛署藥輸字第018296號</td><td>鹽酸阿西布特諾兒</td><td>ACEBUTOLOL HCL</td><td>2013/12/16</td></tr><tr><td>衛署藥輸字第021462號</td><td>鹽酸阿西布特諾</td><td>ACEBUTOLOL HCL</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第021552號</td><td>安心定膠囊１００公絲</td><td>ACEBUTOLOL (HCL)</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第022103號</td><td>舒心膜衣錠４００公絲</td><td>ACEBUTOLOL HCL</td><td>2010/08/24</td></tr><tr><td>衛署藥輸字第023148號</td><td>"莫伊士" 鹽酸阿西布特諾</td><td>ACEBUTOLOL HCL</td><td>2017/05/10</td></tr><tr><td>衛署藥輸字第023718號</td><td>艾思布妥鹽酸鹽</td><td>ACEBUTOLOL HCL</td><td>2011/11/29</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

---

<!-- review:begin tw-lf-20261225-acebutolol-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Acebutolol 的資料共有 27 張許可證，其中現行有效 3 張、已註銷 23 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膜衣錠 | 1 |
| 劑型 | 錠劑 | 1 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 生達化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 應元化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 新雙隆生技股份有限公司 | 1 |
| 單複方 | 單方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-acebutolol-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**（來自 TxGNN 知識圖譜的藥物—疾病禁忌關聯，並非仿單內容）：
  - 心血管：房室傳導阻滯、病竇症候群、周邊血管疾病（含間歇性跛行、周邊動脈疾病）
  - 呼吸：氣喘（內因性、過敏性）、肺氣腫
  - 代謝：糖尿病、糖尿病酮酸中毒
  - 腎、肝、膽：腎臟疾病、肝臟疾病、膽囊疾病
  - 神經肌肉：重症肌無力、神經肌肉接合部疾病
  - 腎上腺腫瘤：嗜鉻細胞瘤、交感神經副神經節瘤
  - 精神：焦慮症、官能症、輕鬱症
  - 其他：乾癬、類乾癬等

  特別提醒：預測的目標族群為腎病變患者，而「腎臟疾病」本身即出現在上述禁忌清單中，需審慎評估。

- **藥物交互作用**：共查得 228 筆，以下為部分範例：
  - 中度：Acetohexamide、Chlorpropamide（降血糖藥）、Canagliflozin、Dapagliflozin、Atropine、Betamethasone、Budesonide、Bupropion、Cimetidine、Clidinium、多種鈣鹽（碳酸鈣、乳酸鈣、葡萄糖酸鈣等）
  - 輕微：Aluminum hydroxide、Acetylsalicylic acid、Attapulgite

詳細警語與禁忌請參考原廠仿單。

---

## 結論與下一步

**決策：Hold**

**理由：**
- 主要預測（惡性高血壓性腎病變）僅有模型分數，沒有臨床試驗與文獻支持，證據等級為 L5。
- 作用機轉資料缺漏，且腎臟疾病出現在知識圖譜的禁忌清單中，在釐清安全性之前不宜推進。

**若要推進需要：**
- 補齊 Acebutolol 的作用機轉資料（DrugBank）。
- 針對惡性高血壓與腎臟保護進行系統性文獻回顧，確認是否有直接證據。
- 評估腎功能不全患者的藥物動力學與劑量調整（Acebutolol 及其活性代謝物主要經腎排除），並釐清腎臟疾病禁忌的實際依據。
- 若機轉較合理的次要預測（惡性腎血管性高血壓）值得優先探索，可先設計小型探索性研究。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: acebutolol hydrochloride prescribing information, AvKARE](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fa40a564-a579-15c1-e053-6294a90ad8e9) |
| 2026-11-20 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [DailyMed: acebutolol hydrochloride prescribing information, AvKARE](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=fa40a564-a579-15c1-e053-6294a90ad8e9) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

