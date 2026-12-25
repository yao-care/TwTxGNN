---
layout: default
title: Mexiletine
parent: 僅模型預測 (L5)
nav_order: 180
evidence_level: L5
indication_count: 10
monitor_inn: "Mexiletine"
predicted_indications: ["hypertrichosis (disease)", "nephrogenic syndrome of inappropriate antidiuresis", "Ambras type hypertrichosis universalis congenita", "malformation syndrome with odontal and/or periodontal component", "syndrome with a Dandy-Walker malformation as major feature", "migraine disorder", "isolated genetic hair shaft abnormality", "pulmonary hypertension", "migraine with brainstem aura", "headache disorder"]
last_modified_at: 2026-11-20
description: "Mexiletine：預測新適應症為毛髮過多症 (Hypertrichosis)（證據等級 L5）。原適應症：抗心律不整藥（心室性不整律）"
---

# Mexiletine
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

## Mexiletine：從心室性心律不整到毛髮過多症 (Hypertrichosis)
{: .text-alpha }

## 一句話總結

Mexiletine（鹽酸美克律定）是一種抗心律不整藥，原本用於治療心室性心律不整。
TxGNN 模型預測分數最高的是毛髮過多症，但該預測完全沒有證據支持。
證據相對最多的方向是**頭痛疾患 (Headache Disorder)**，目前有 **5 篇文獻**（皆為觀察性研究、病例系列或綜論，無 RCT），**無臨床試驗登記**。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 抗心律不整藥（心室性不整律） |
| 預測新適應症 | 毛髮過多症 (Hypertrichosis)（排名第 1，無證據）；證據最多者為頭痛疾患 (Headache Disorder)（排名第 10） |
| TxGNN 預測分數 | 毛髮過多症 0.9978；頭痛疾患 0.9948 |
| 證據等級 | 毛髮過多症 L5（主預測；頭痛疾患為排名第 10 的另一筆預測，不計入本頁等級） |
| 台灣上市 | 上市中（有效許可證 4 張／共 11 張） |
| 許可證數 | 11 張（有效單方 4／有效複方 0／已過期 1／已註銷 6） |
| 建議決策 | Hold（頭痛疾患方向可列為 Research Question） |

<!-- review:begin mexiletine-hypertrichosis-level-rereview-result-2026-11-03 -->

> **重審結果（2026-11-03）**：**降級**（證據等級 L3→L5）。本頁主預測是毛髮過多症（模型排名第 1），沒有任何研究支持，屬 L5；原本頁首的 L3 取自排名第 10 的頭痛疾患（mexiletine 有病例系列，[PMID 18793209](https://pubmed.ncbi.nlm.nih.gov/18793209/)）。依用戶 2026-11-03 決定（重審後降級），快速總覽的證據等級格只列主預測的等級；頭痛疾患的文獻與說明原文保留不動。本頁證據等級已依重審結果更新，原值列在下方查核紀錄。依據：[TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/)；[PubMed：Mexiletine for refractory chronic daily headache: a report of nine cases（PMID 18793209）](https://pubmed.ncbi.nlm.nih.gov/18793209/)。

<!-- review:end mexiletine-hypertrichosis-level-rereview-result-2026-11-03 -->

## 為什麼這個預測合理？

根據美國 FDA 核准的 Mexiletine 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Mexiletine hydrochloride 為一種局部麻醉劑、抗心律不整藥物，結構與 lidocaine 相似，但具口服活性。動物研究顯示，mexiletine 可有效抑制誘發性心室心律不整，包括由配醣體毒性及冠狀動脈結紮所誘發者。」英文原文："Mexiletine hydrochloride is a local anesthetic, antiarrhythmic agent, structurally similar to lidocaine, but orally active. In animal studies, mexiletine has been shown to be effective in the suppression of induced ventricular arrhythmias, including those induced by glycoside toxicity and coronary artery ligation."（[DailyMed: mexiletine hydrochloride prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c09f68fa-759e-4772-9f6b-11005d8f83d5)，版本日期 2026-03-31；查閱日期 2026-11-19）。已知 Mexiletine 是一種 Class 1B 鈉離子通道阻斷劑，在心室性心律不整中的療效已被證實。

**排名第 1 的毛髮過多症**：鈉離子通道阻斷與毛髮生長之間沒有已知關聯，這個分數來自 TxGNN 模型（深度學習），較可能反映模型學到的相近疾病之間的相似性，而非生物學證據，不具機轉支持。排名第 2 至 5 的預測（抗利尿不適當症候群、牙周畸形症候群、Dandy-Walker 畸形等）同樣缺乏機轉與臨床證據。

**頭痛疾患（排名第 10）及偏頭痛（排名第 6）**：鈉離子通道阻斷可能抑制神經元的異常放電與三叉神經血管系統的痛覺傳遞，因此在三叉自律神經頭痛及難治性慢性每日頭痛中有合理的生物學基礎。已有前瞻性開放標籤研究、小型病例系列與較早期報告，但沒有隨機對照試驗。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下為頭痛疾患（排名第 10）相關文獻：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [33361408](https://pubmed.ncbi.nlm.nih.gov/33361408/) | 2021 | 世代研究（前瞻性開放標籤，含單臂統合分析） | J Neurol Neurosurg Psychiatry | 探討 SUNCT／SUNA 的藥物治療；此類頭痛缺乏證據型治療建議 |
| [40197813](https://pubmed.ncbi.nlm.nih.gov/40197813/) | 2025 | Review（Cochrane） | Cochrane Database Syst Rev | 肌強直症的藥物治療系統性回顧（與頭痛適應症的關聯較間接） |
| [20425204](https://pubmed.ncbi.nlm.nih.gov/20425204/) | 2010 | 病例系列／綜論 | Curr Pain Headache Rep | 靜脈注射 lidocaine 與口服 mexiletine 用於三叉自律神經頭痛，在神經病變性疼痛中似乎有效 |
| [18793209](https://pubmed.ncbi.nlm.nih.gov/18793209/) | 2008 | 病例系列 | Headache | 9 例難治性慢性每日頭痛使用 mexiletine 的經驗 |
| [6938859](https://pubmed.ncbi.nlm.nih.gov/6938859/) | 1981 | 病例系列 | N Z Med J | Mexiletine 用於血管性頭痛（無摘要可供摘錄） |

**其他預測的文獻**：肺高壓（排名第 8）僅有一篇 lidocaine 的體外研究（[41518899](https://pubmed.ncbi.nlm.nih.gov/41518899/)，2026）提供間接的前臨床線索，另一篇為心室性心律不整研究，與該適應症無關，證據等級為 L5。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Mexiletine 的不重複許可證共 **11 張**：有效單方 4 張、有效複方 0 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 6 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（4 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第042966號 | 心凱定膠囊１００公絲（每息禮延鹽酸鹽） | 膠囊劑 | 永信藥品工業股份有限公司 | 2029/05/19 | 心室性不整律。 |
| 衛署藥製字第043632號 | 脈律循膠囊１００公絲〝信東〞 | 膠囊劑 | 信東生技股份有限公司 | 2030/04/05 | 心室性不整律。 |
| 衛署藥輸字第023085號 | 鹽酸美克律定 | （粉） | 新雙隆生技股份有限公司 | 2030/12/18 | 心室性心律不整。 |
| 衛部藥製字第059376號 | 美正率膠囊100毫克 | 膠囊劑 | 健喬信元醫藥生技股份有限公司 | 2031/11/15 | 心室性不整律。 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛部藥輸字第028186號</td><td>鹽酸美克律定</td><td>Mexiletine Hydrochloride</td><td>2026/10/20</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（6 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第028614號</td><td>脈序律膠囊１００毫克（每息禮延鹽酸鹽）</td><td>MEXILETINE HCL</td><td>2017/02/09</td></tr><tr><td>衛署藥輸字第005677號</td><td>脈序律膠囊２００公絲</td><td>MEXILETINE HCL</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第005678號</td><td>脈序律膠囊１００公絲</td><td>MEXILETINE HCL</td><td>1986/07/21</td></tr><tr><td>衛署藥輸字第005679號</td><td>脈序律膠囊５０公絲</td><td>MEXILETINE HCL</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第005680號</td><td>脈序律注射液２５０公絲</td><td>MEXILETINE HCL</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第017370號</td><td>脈序律長效膠囊３６０公絲</td><td>MEXILETINE HCL</td><td>2005/06/15</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-mexiletine-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Mexiletine 的資料共有 11 張許可證，其中現行有效 4 張、已註銷 6 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 膠囊劑 | 3 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 永信藥品工業股份有限公司 | 1 |
| 許可證持有藥商 | 信東生技股份有限公司 | 1 |
| 許可證持有藥商 | 新雙隆生技股份有限公司 | 1 |
| 許可證持有藥商 | 健喬信元醫藥生技股份有限公司 | 1 |
| 單複方 | 單方 | 4 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 4 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-mexiletine-1 -->

## 安全性考量

- **知識圖譜標示的禁忌相關疾病**（來自 TxGNN 知識圖譜的藥物—疾病禁忌關聯，並非仿單原文）：癲癇、肝臟疾病、膽囊疾病、低血壓、心肌梗塞、冠狀動脈血栓、血紅素病變、房室傳導阻滯、病竇症候群、家族性病竇症候群。
- **藥物交互作用**：共 106 筆紀錄，已列示的重要項目如下：
  - **Major**：Bupropion
  - **Moderate**：Alosetron、Morphine、Lorcaserin、Potassium citrate、Picosulfuric acid、Polyethylene glycol (3350 with electrolytes)、Eliglustat、Obeticholic acid、Sodium sulfate、Glycerol phenylbutyrate、Rolapitant
  - 另有 Minor 與等級未明的交互作用，詳見完整 DDI 資料。

主要警語與正式禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- TxGNN 排名最高的預測（毛髮過多症等）沒有任何臨床或文獻證據，機轉上也無合理連結，不建議推進。
- 頭痛疾患方向有生物學合理性與少量觀察性證據（L3），但皆為小型開放標籤研究或病例系列，可列為研究問題，尚不足以支持臨床推進。

**若要推進需要：**
- 補充詳細的作用機轉（MOA）資料
- 針對 SUNCT／SUNA 或難治性慢性每日頭痛設計前瞻性對照試驗
- 針對本藥的心臟傳導與心肌梗塞相關禁忌，建立篩選與監測計畫
- 評估非心臟適應症的劑量、耐受性與藥物交互作用管理
- 確認台灣仿單是否需要新增適應症，並評估與現有許可證劑型的相容性

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測原文未改寫；證據等級與決策只依重審結果（降級、升級或撤回）更新，原值列在下表。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-03 | 頁首證據等級 L3 來自非主預測，標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-03 | 毛髮過多症（主預測）證據等級重審結果 | 重審：降級，證據等級 L3→L5；證據等級：原「證據等級／毛髮過多症 L5；頭痛疾患 L3」→「證據等級／毛髮過多症 L5（主預測；頭痛疾患為排名第 10 的另一筆預測，不計入本頁等級）」 | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/)；[PubMed：Mexiletine for refractory chronic daily headache: a report of nine cases（PMID 18793209）](https://pubmed.ncbi.nlm.nih.gov/18793209/) |
| 2026-11-03 | 頁首證據等級 | 頁首等級依總覽表重算（原 L3→L5） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L3」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: mexiletine hydrochloride prescribing information, Bryant Ranch Prepack](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=c09f68fa-759e-4772-9f6b-11005d8f83d5) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 4 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

