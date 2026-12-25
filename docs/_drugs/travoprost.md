---
layout: default
title: Travoprost
parent: 僅模型預測 (L5)
nav_order: 289
evidence_level: L5
indication_count: 10
monitor_inn: "travoprost"
predicted_indications: ["visceral calciphylaxis", "venous thoracic outlet syndrome", "arterial thoracic outlet syndrome", "neurogenic thoracic outlet syndrome", "vascular disease", "angiodysplasia of stomach", "blue toe syndrome", "lymphangiectasis", "idiopathic spontaneous coronary artery dissection", "hemangioendothelioma"]
last_modified_at: 2026-11-20
description: "Travoprost：預測新適應症為內臟鈣化防禦症 (Visceral Calciphylaxis)（證據等級 L5）。原適應症：降低隅角開放性青光眼、慢性隅角閉鎖性青光眼且曾施行週邊虹膜切開術之病人或高眼壓患者之眼壓"
---

# Travoprost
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

## Travoprost：從青光眼到內臟鈣化防禦症（visceral calciphylaxis）
{: .text-alpha }

## 一句話總結

Travoprost 是前列腺素 F2α 類似物，原本用於降低青光眼與高眼壓患者的眼壓。
TxGNN 模型預測它可能對**內臟鈣化防禦症 (Visceral Calciphylaxis)** 有效，但目前**沒有任何直接相關的臨床試驗或文獻**，僅有模型預測。
本報告的首要預測（rank 1）屬於純模型推論，證據等級為 L5。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 降低隅角開放性青光眼、慢性隅角閉鎖性青光眼且曾施行週邊虹膜切開術之病人或高眼壓患者之眼壓 |
| 預測新適應症 | 內臟鈣化防禦症 (Visceral Calciphylaxis) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 7 張／共 10 張） |
| 許可證數 | 10 張（有效單方 6／有效複方 1／已註銷 3） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Travoprost 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Travoprost 游離酸為一種前列腺素類似物，是選擇性 FP 前列腺素類受體致效劑，咸信其藉由增加葡萄膜鞏膜外流而降低 IOP。確切作用機轉目前尚不明。」英文原文："Travoprost free acid, a prostaglandin analog is a selective FP prostanoid receptor agonist, which is believed to reduce IOP by increasing uveoscleral outflow. The exact mechanism of action is unknown at this time."（[DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5)，版本日期 2026-09-28；查閱日期 2026-11-19）。已知 travoprost 是前列腺素 F2α 類似物，作用為 FP 受體促效劑，臨床上以點眼液形式降低眼壓。

至於它與鈣化防禦症（鈣化性尿毒症小動脈病變）的關聯，目前僅來自 TxGNN 模型預測，沒有臨床試驗或文獻佐證，機轉上的連結屬於推測。

同一份預測清單中的其他疾病（胸廓出口症候群、血管疾病、胃血管發育不良、藍趾症候群、淋巴管擴張、自發性冠狀動脈剝離、血管內皮瘤等），同樣缺乏支持證據。其中「血管疾病」雖有 10 個 travoprost 臨床試驗與多篇文獻，但這些研究都是青光眼或眼部安全性研究，並未直接研究血管疾病的治療。

## 臨床試驗證據

首要預測（內臟鈣化防禦症）目前無相關臨床試驗登記。

## 文獻證據

首要預測（內臟鈣化防禦症）目前無相關文獻。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Travoprost 的不重複許可證共 **10 張**：有效單方 6 張、有效複方 1 張、已註銷 3 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（6 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第055921號 | "佳和桂"曲沃前列素 | 原料藥溶液劑 | 佳和桂科技股份有限公司幼獅廠 | 2031/01/14 | 降低隅角開放性青光眼或高眼壓患者之眼壓。 |
| 衛部藥製字第059687號 | 舒波特眼藥水0.004% | 點眼液劑 | 健喬信元醫藥生技股份有限公司 | 2027/05/15 | 降低隅角開放性青光眼、慢性隅角閉鎖性青光眼且曾施行週邊虹膜切開術之病人或高眼壓患者之眼壓。 |
| 衛部藥製字第059689號 | 全平坦點眼液0.004% | 點眼液劑 | 健亞生物科技股份有限公司 | 2027/05/22 | 降低隅角開放性青光眼、慢性隅角閉鎖性青光眼且曾施行周邊虹膜切開術之病人或高眼壓患者之眼壓。 |
| 衛部藥製字第061426號 | 曲伏前列素(無異構體) | 原料藥溶液劑 | 佳和桂科技股份有限公司幼獅廠 | 2028/03/01 | 青光眼用藥。 |
| 衛部藥輸字第026678號 | 易舒壓點眼液 0.003% | 無菌眼用液劑 | 台灣諾華股份有限公司 | 2031/01/07 | 適用於降低高眼壓或隅角開放性青光眼成年患者之眼壓 |
| 衛部藥輸字第027076號 | 曲伏前列素 | 原料藥溶液劑 | 中大藥品股份有限公司 | 2027/03/02 | 青光眼用藥 |

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（1 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛署藥輸字第024766號 | 複方舒壓坦點眼液 | TIMOLOL、TRAVOPROST | 點眼液劑 | 對乙型阻斷劑或前列腺素類似物眼用製劑治療反應不佳的隅角開放性青光眼或高眼壓患者，用以降低其眼內壓。 |

<details><summary><strong>已註銷</strong>（3 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第054986號</td><td>曲伏前列素"臺灣永光”</td><td>Travoprost“Everlight”</td><td>2023/08/14</td></tr><tr><td>衛署藥輸字第023422號</td><td>愛爾康舒壓坦點眼液0.004%</td><td>TRAVOPROST</td><td>2017/08/04</td></tr><tr><td>衛署藥輸字第024139號</td><td>舒壓坦點眼液0.004%</td><td>TRAVOPROST</td><td>2026/02/02</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-travoprost-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Travoprost 的資料共有 10 張許可證，其中現行有效 7 張、已註銷 3 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 原料藥溶液劑 | 3 |
| 劑型 | 點眼液劑 | 3 |
| 劑型 | 無菌眼用液劑 | 1 |
| 許可證持有藥商 | 佳和桂科技股份有限公司幼獅廠 | 2 |
| 許可證持有藥商 | 台灣諾華股份有限公司 | 2 |
| 許可證持有藥商 | 健喬信元醫藥生技股份有限公司 | 1 |
| 許可證持有藥商 | 健亞生物科技股份有限公司 | 1 |
| 許可證持有藥商 | 中大藥品股份有限公司 | 1 |
| 單複方 | 單方 | 6 |
| 單複方 | 複方 | 1 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 7 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-travoprost-1 -->

## 安全性考量

- **知識圖譜中記錄的禁忌關聯**（來自知識圖譜，非仿單內容）：葡萄膜炎、虹膜疾病、睫狀體疾病、全葡萄膜炎、虹膜炎、囊樣黃斑部水腫、黃斑部視網膜水腫。
- **藥物交互作用**：資料庫共記錄 49 筆，列出的項目（如 calcitriol、pantoprazole、sucralfate、morphine、metformin、omeprazole、prednisone、prednisolone、triamcinolone、acetylsalicylic acid 等）嚴重度均為「未知」，需由臨床藥師另行評估。

其他安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 內臟鈣化防禦症的預測僅來自模型，沒有臨床試驗或文獻直接支持，且 travoprost 為眼用局部製劑，與全身性血管鈣化疾病的給藥途徑與機轉均無明確關聯。
- 缺乏作用機轉資料，也無法確認給藥途徑是否適用。

**若要推進需要：**
- 補充 travoprost 的作用機轉資料（MOA）。
- 進行文獻與前臨床研究，探討 FP 受體促效作用與鈣化防禦症病理的關聯。
- 評估給藥途徑的可行性（目前僅有眼用劑型）。
- 若考慮全身性使用，需另行評估前列腺素類似物的系統性血管與血壓影響。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Travoprost Ophthalmic Soluton (travoprost) prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=498a376e-a74e-48d8-a022-ad15a1ecadb5) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 7 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

