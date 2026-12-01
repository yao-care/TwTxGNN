---
layout: default
title: Prucalopride
parent: 僅模型預測 (L5)
nav_order: 237
evidence_level: L5
indication_count: 10
monitor_inn: "Prucalopride"
predicted_indications: ["hypoalphalipoproteinemia", "homozygous familial hypercholesterolemia", "duodenal ulcer (disease)", "oral candidiasis", "obsolete familial combined hyperlipidemia", "amyloidosis (disease)", "strongyloidiasis", "HIV infectious disease", "primary amyloidosis", "acquired amyloid peripheral neuropathy"]
last_modified_at: 2026-11-20
description: "Prucalopride：預測新適應症為低 α 脂蛋白血症 (Hypoalphalipoproteinemia)（證據等級 L5）。原適應症：適用於使用瀉劑(laxatives)仍無法達到適當緩解效果之成人慢性便祕患者的症狀治療"
---

# Prucalopride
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

## Prucalopride：從慢性便祕到低 α 脂蛋白血症
{: .text-alpha }

## 一句話總結

Prucalopride 是選擇性 5-HT4 受體促效劑，原本用於使用瀉劑仍無法達到適當緩解效果之成人慢性便祕患者的症狀治療。
TxGNN 模型預測它可能對**低 α 脂蛋白血症 (Hypoalphalipoproteinemia)** 有效，但目前**沒有任何臨床試驗或文獻**支持，僅為模型預測，機轉上也缺乏合理連結。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 適用於使用瀉劑(laxatives)仍無法達到適當緩解效果之成人慢性便祕患者的症狀治療 |
| 預測新適應症 | 低 α 脂蛋白血症 (Hypoalphalipoproteinemia) |
| TxGNN 預測分數 | 0.9982 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 5 張） |
| 許可證數 | 5 張（有效單方 3／有效複方 0／已註銷 2） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Prucalopride 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Prucalopride 為一種選擇性血清素第 4 型（5-HT 4 ）受體促效劑，屬胃腸道（GI）促動力藥，可刺激結腸蠕動（高振幅推進性收縮 [HAPCs]），從而增加腸道蠕動。在體外試驗中，於濃度超過 5-HT 4 受體親和力 150 倍或以上時，prucalopride 並未產生經由 5-HT 2A、5-HT 2B、5-HT 3、胃動素（motilin）或 CCK-A 受體所介導的作用。」英文原文："Prucalopride, a selective serotonin type 4 (5-HT 4 ) receptor agonist, is a gastrointestinal (GI) prokinetic agent that stimulates colonic peristalsis (high-amplitude propagating contractions [HAPCs]), which increases bowel motility. Prucalopride was devoid of effects mediated via 5-HT 2A, 5-HT 2B, 5-HT 3, motilin or CCK-A receptors in vitro at concentrations exceeding 5-HT 4 receptor affinity by 150-fold or greater."（[DailyMed: Motegrity (prucalopride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bca1e4c6-4b2b-4876-8ab3-654629c4ff1b)，版本日期 2025-07-17；查閱日期 2026-11-19）。根據已知資訊，Prucalopride 是選擇性 5-HT4 受體促效劑，作用於腸道神經以增強胃腸蠕動，用於改善慢性便祕。

原適應症（慢性便祕）與預測的新適應症（低 α 脂蛋白血症，即 HDL 偏低的脂質代謝異常）在疾病性質上差異很大。5-HT4 促效作用與 HDL 代謝或脂蛋白調節之間，目前沒有已知的機轉連結。

因此，這個預測的合理性偏低，分數來自 TxGNN 模型（深度學習），可能只反映模型學到的相關疾病之間的相似性，並非生物學證據，不宜視為有生物學依據的再利用線索。

此外，排名前 10 的預測中，有幾項與胃腸動力較相關：
- **類澱粉變性 (Amyloidosis)** 與**原發性類澱粉變性 (Primary amyloidosis)**：Prucalopride 無法改變類澱粉病變本身，但作為促腸蠕動藥物，理論上可能緩解類澱粉相關的腸道動力異常（如慢性假性腸阻塞）症狀。目前僅有一篇個案報告與一篇腸胃動力疾病綜述，皆屬間接證據（證據等級 L4，屬研究性問題）。
- **十二指腸潰瘍**：促動力作用不抑制胃酸，也不促進黏膜癒合，機轉依據薄弱。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

針對首位預測（低 α 脂蛋白血症），目前無相關文獻。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-11-24），主成分含 Prucalopride 的不重複許可證共 **5 張**：有效單方 3 張、有效複方 0 張、已註銷 2 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-11-24）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥製字第061868號 | 譜排膜衣錠2毫克 | 膜衣錠 | 基能國際有限公司 | 2029/08/20 | 適用於使用瀉劑(laxatives)仍無法達到適當緩解效果之成人慢性便祕患者的症狀治療。 |
| 衛部藥輸字第028273號 | 呋喃甲祕利琥珀酸鹽 | （粉） | 中大藥品股份有限公司 | 2027/03/11 | 瀉藥。 |
| 衛部藥輸字第028708號 | 呋喃甲秘利琥珀酸鹽 | （粉） | 漢旭股份有限公司 | 2029/05/07 | 瀉藥 |

<details><summary><strong>已註銷</strong>（2 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛部藥輸字第026207號</td><td>力洛膜衣錠 1毫克</td><td>Prucalopride succinate</td><td>2025/07/08</td></tr><tr><td>衛部藥輸字第026208號</td><td>力洛膜衣錠 2毫克</td><td>Prucalopride succinate</td><td>2025/07/08</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 安全性考量

- **知識圖譜標示之潛在禁忌疾病**（來自知識圖譜的藥物－疾病禁忌關聯，非仿單內容）：潰瘍性結腸炎、發炎性腸道疾病、腸穿孔。
- **藥物交互作用**：共查詢到 98 筆交互作用，以下為部分範例：
  - 中度：Aclidinium、Levonorgestrel、Norethisterone、Hyoscyamine、Ethinylestradiol、Atropine、Benzatropine、Biperiden、Glycopyrronium、Clidinium
  - 輕度：Nifedipine、Afatinib、Alpelisib、Amiodarone、Cobicistat、Captopril、Diltiazem、Spironolactone、Carvedilol、Conivaptan

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數雖高，但沒有臨床試驗與文獻佐證，機轉上也找不到 5-HT4 促效與 HDL 代謝的合理關聯，證據僅為 L5 的模型預測。
- 相較之下，類澱粉變性相關腸道動力異常的症狀緩解有較貼近藥理的假設，可作為後續研究問題，但目前證據仍屬間接。

**若要推進需要：**
- 補齊 Prucalopride 的作用機轉資料，並評估與脂質代謝是否有任何生物學連結。
- 進行系統性文獻回顧與前臨床研究，確認是否存在 HDL 或脂蛋白調節訊號。
- 若有意探索類澱粉相關腸道動力異常，應另行設計針對該族群的安全性與療效評估。
- 評估知識圖譜標示的潛在禁忌疾病（發炎性腸道疾病、腸穿孔等）在目標族群中的風險。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證數寫 7 張 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Motegrity (prucalopride) prescribing information, Takeda Pharmaceuticals America, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=bca1e4c6-4b2b-4876-8ab3-654629c4ff1b) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

