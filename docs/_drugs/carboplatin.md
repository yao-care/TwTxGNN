---
layout: default
title: Carboplatin
parent: 僅模型預測 (L5)
nav_order: 55
evidence_level: L5
indication_count: 9
monitor_inn: "Carboplatin"
predicted_indications: ["rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "adult germ cell tumor", "cervical mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "endometrial mucinous adenocarcinoma", "endometrial mixed adenocarcinoma", "villoglandular endometrial endometrioid adenocarcinoma", "extrahepatic bile duct mucinous adenocarcinoma"]
last_modified_at: 2026-11-20
description: "Carboplatin：預測新適應症為直腸黏液腺癌 (rectum mucinous adenocarcinoma)（證據等級 L5）。原適應症：卵巢癌"
---

# Carboplatin
{: .fs-9 }

證據等級: **L5** | 預測適應症: **9** 個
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

## Carboplatin：鉑類 DNA 交聯細胞毒性藥物 → 直腸黏液腺癌 (rectum mucinous adenocarcinoma)
{: .text-alpha }

## 一句話總結

Carboplatin 是一種鉑類細胞毒性化療藥物。
TxGNN 模型預測它可能對**直腸黏液腺癌 (rectum mucinous adenocarcinoma)** 有效。
本報告彙整的資料中，**沒有直接研究此疾病的臨床試驗或文獻**，目前僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 卵巢癌。; 卵巢癌; 上皮性卵巢癌、肺部小細胞癌及頭頸部麟狀細胞癌、子宮頸癌。; 卯巢癌; 抗腫瘤藥 |
| 預測新適應症 | 直腸黏液腺癌 (rectum mucinous adenocarcinoma) |
| TxGNN 預測分數 | 0.9928 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 16 張） |
| 許可證數 | 16 張（有效單方 3／有效複方 0／已註銷 13） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Carboplatin 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Carboplatin 是一種鉑類藥物，可與 DNA 結合並形成 DNA 交聯。這些交聯會抑制 DNA 複製及轉錄，並引發導致細胞死亡的細胞毒性過程。」英文原文："Carboplatin is a platinum-based drug that binds to DNA and forms DNA cross-links. These crosslinks inhibit DNA replication and transcription and trigger cytotoxic processes that lead to cell death."（[DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b)，版本日期 2026-11-09；查閱日期 2026-11-19）。依鉑類藥物的一般藥理，carboplatin 進入細胞後會與 DNA 形成交聯加成物，阻礙 DNA 複製與轉錄，進而誘發癌細胞凋亡。這種作用不依賴特定癌別，理論上可作用於腸道腺癌細胞，這是模型預測的主要合理性來源。

不過目前沒有任何研究直接評估 carboplatin 對直腸黏液腺癌的療效。黏液型組織學在一般認知上對化療的敏感度偏低，這對預測的可靠度是不利因素。因此，這個預測目前只能視為假說，不能視為已有臨床支持。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

目前無相關文獻

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Carboplatin 的不重複許可證共 **16 張**：有效單方 3 張、有效複方 0 張、已註銷 13 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第057314號 | "杏輝"剋鉑停靜脈注射液10毫克/毫升 | 注射劑 | 杏輝藥品工業股份有限公司 | 2027/07/30 | 卵巢癌。 |
| 衛署藥輸字第024074號 | 佳鉑帝靜脈注射液 | 注射液劑 | 台灣大昌華嘉股份有限公司 | 2029/09/29 | 卵巢癌。 |
| 衛署藥輸字第024804號 | 爾定康靜脈注射液 | 注射劑 | 台灣費森尤斯卡比股份有限公司 | 2028/03/17 | 卵巢癌。 |

<details><summary><strong>已註銷</strong>（13 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第017782號</td><td>佳鉑帝注射液</td><td>CARBOPLATIN、CARBOPLATIN</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第018696號</td><td>佳鉑帝凍晶注射劑</td><td>CARBOPLATIN、CARBOPLATIN、CARBOPLATIN</td><td>2008/12/22</td></tr><tr><td>衛署藥輸字第018768號</td><td>佳鉑帝注射液</td><td>WATER DISTILLED FOR INJECTION、CARBOPLATIN</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第020725號</td><td>卡伯拉丁注射液</td><td>CARBOPLATIN</td><td>1997/09/01</td></tr><tr><td>衛署藥輸字第020966號</td><td>克本瘤注射液</td><td>CARBOPLATIN</td><td>2013/12/31</td></tr><tr><td>衛署藥輸字第021047號</td><td>克本瘤注射液１０公絲/公撮</td><td>CARBOPLATIN</td><td>2016/06/03</td></tr><tr><td>衛署藥輸字第021701號</td><td>卡伯拉丁注射液</td><td>CARBOPLATIN</td><td>2022/09/22</td></tr><tr><td>衛署藥輸字第023368號</td><td>克鉑定 "立可用安全型注射液"</td><td>CARBOPLATIN</td><td>2022/06/30</td></tr><tr><td>衛署藥輸字第024591號</td><td>貝福卡鉑靜脈注射液10毫克/毫升</td><td>CARBOPLATIN</td><td>2014/04/08</td></tr><tr><td>衛署藥輸字第025626號</td><td>卡蒲鉑定"山德士"注射劑10毫克/毫升</td><td>CARBOPLATIN</td><td>2021/07/05</td></tr><tr><td>衛部藥輸字第026387號</td><td>艾鉑霆靜脈注射液10毫克/毫升</td><td>CARBOPLATIN</td><td>2026/08/12</td></tr><tr><td>衛部藥輸字第027083號</td><td>可鉑注射液10毫克/毫升</td><td>CARBOPLATIN</td><td>2026/02/02</td></tr><tr><td>衛部藥陸輸字第000936號</td><td>卡鉑定</td><td>Carboplatin</td><td>2026/06/03</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（鉑類，DNA 交聯） |
| 骨髓抑制風險 | 高（血小板減少、嗜中性白血球減少與貧血為主要劑量限制毒性） |
| 致吐性分級 | 中度（高劑量時可能升高） |
| 監測項目 | CBC（含分類與血小板）、腎功能、肝功能、電解質（鎂、鉀、鈣）、神經與聽力症狀 |
| 處置防護 | 需依細胞毒性藥物處置規範配製、投藥與廢棄物處理 |

細節請參考原廠仿單的警語與注意事項。

<!-- review:begin tw-lf-20261225-carboplatin-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Carboplatin 的資料共有 16 張許可證，其中現行有效 3 張、已註銷 13 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 注射劑 | 2 |
| 劑型 | 注射液劑 | 1 |
| 許可證持有藥商 | 杏輝藥品工業股份有限公司 | 1 |
| 許可證持有藥商 | 台灣大昌華嘉股份有限公司 | 1 |
| 許可證持有藥商 | 台灣費森尤斯卡比股份有限公司 | 1 |
| 單複方 | 單方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-carboplatin-1 -->

## 安全性考量

- **藥物交互作用**：本報告彙整的資料共記錄 488 筆交互作用，其中主要為中度等級，例如：
  - 質子幫浦抑制劑（rabeprazole、omeprazole、esomeprazole、lansoprazole、pantoprazole、dexlansoprazole）
  - 硝基咪唑類抗生素（metronidazole、tinidazole）
  - 胺基糖苷類抗生素（kanamycin、neomycin、streptomycin）
  - vancomycin
  - 史他汀類（rosuvastatin、simvastatin）
- levofloxacin 為輕微等級。
- 其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 模型分數高（0.9928），但沒有任何直接針對直腸黏液腺癌的臨床試驗或文獻支持，證據等級為 L5。
- 黏液型組織學對化療的敏感度一般偏低，目前不宜推進。

**若要推進需要：**
- 檢索並評估 carboplatin 或鉑類在直腸或大腸黏液腺癌的回溯性研究與亞群分析
- 釐清黏液型與非黏液型直腸癌對鉑類的反應差異
- 若有初步訊號，再設計小型探索性試驗（含生物標記或組織學分層）
- 補齊詳細的作用機轉資料與安全性仿單資訊

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 「原適應症」列成 trastuzumab／pembrolizumab 等併用方案的適應症 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為更正（2026-10-15 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 「許可證數」寫成其他藥品適應症中的併用藥物 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 許可證表「衛部藥輸字第027591號」列 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 許可證表「衛署藥輸字第027591號」列 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 許可證表「衛部藥輸字第028264號」列 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 標題以併用藥物許可證的適應症為原用途 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為更正（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 一句話總結以併用藥物許可證的適應症為原用途 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為更正（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 資料提醒稱沒有 carboplatin 單方許可證 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為加註（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 預測理由稱原適應症已含乳癌 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為加註（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 結論稱乳癌原本就在許可證適應症內 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為加註（2026-10-16 修訂，前版保留於紀錄）） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 預測理由稱原適應症與乳癌高度相關 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-16 | 下一步稱目前沒有 carboplatin 單方許可證 | 報告重生後已無此錯誤（2026-10-28：報告重產與事實層改寫後，本紀錄指出的錯誤原文已不在正文（僅見於本頁查核紀錄表或程式產生的許可證表）（2026-10-28 用戶核准的處理方案）；原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案日期 2026-09-29；2026-10-16 逐號程式核對）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Kyxata (carboplatin) prescribing information, AVYXA Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=f91c48da-68d1-4aa7-89b8-d84a3e8b629b) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

