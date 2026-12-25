---
layout: default
title: Dorzolamide
parent: 僅模型預測 (L5)
nav_order: 92
evidence_level: L5
indication_count: 7
monitor_inn: "Dorzolamide"
predicted_indications: ["hypotrichosis simplex of the scalp", "congenital hypotrichosis milia", "alopecia", "diffuse alopecia areata", "congestive heart failure", "acute pulmonary heart disease", "respiratory failure"]
last_modified_at: 2026-11-20
description: "Dorzolamide：預測新適應症為頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp)（證據等級 L5）。原適應症：碳酸酐脢抑制劑，用於高眼壓和開角型青光眼患者，以降低眼內壓"
---

# Dorzolamide
{: .fs-9 }

證據等級: **L5** | 預測適應症: **7** 個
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

## 鹽酸多佐胺 (Dorzolamide)：碳酸酐酶抑制劑 → 頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp)
{: .text-alpha }

## 一句話總結

Dorzolamide（鹽酸多佐胺）是一種碳酸酐酶抑制劑，台灣已有多張許可證。
TxGNN 模型預測它可能對**頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp)** 有效，
但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 碳酸酐脢抑制劑，用於高眼壓和開角型青光眼患者，以降低眼內壓; 高眼壓症，廣角性青光眼。; 高眼壓症、廣角性青光眼。; 高眼壓症、開放性青光眼、假性剝離性青光眼所造成之眼內壓升高。; 降眼壓用藥。 |
| 預測新適應症 | 頭皮單純性毛髮稀少症 (hypotrichosis simplex of the scalp) |
| TxGNN 預測分數 | 0.9995 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 10 張／共 12 張） |
| 許可證數 | 12 張（有效單方 6／有效複方 4／已註銷 2） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Dorzolamide 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「碳酸酐酶（CA）是一種存在於人體多種組織（包括眼睛）中的酵素。其催化涉及二氧化碳水合及碳酸脫水的可逆反應。[…] Dorzolamide鹽酸鹽眼用溶液含有dorzolamide鹽酸鹽，為一種人類碳酸酐酶II抑制劑。」英文原文："Carbonic anhydrase (CA) is an enzyme found in many tissues of the body including the eye. It catalyzes the reversible reaction involving the hydration of carbon dioxide and the dehydration of carbonic acid. […] Dorzolamide hydrochloride ophthalmic solution contains dorzolamide hydrochloride, an inhibitor of human carbonic anhydrase II."（[DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea)，版本日期 2026-11-14；查閱日期 2026-11-19）。已知 Dorzolamide 作用於碳酸酐酶（包括 CA1、CA7、CA12、CA14），主要以眼用製劑形式使用，局部給藥的全身暴露量低。

頭皮單純性毛髮稀少症是一種遺傳性毛囊疾病。目前看不出碳酸酐酶抑制與毛囊發育或毛髮生長之間有合理的機轉關聯。這項預測較可能是模型從資料關聯中推得的結果，缺乏生物學上的支持。

此外，目前也沒有任何針對這個疾病的臨床試驗或文獻。在有進一步機轉或實驗證據之前，這項預測只能視為假說。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Dorzolamide 的不重複許可證共 **12 張**：有效單方 6 張、有效複方 4 張、已註銷 2 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（6 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第048554號 | 多舒明點眼液2% | 點眼液劑 | 麥迪森醫藥股份有限公司 | 2027/01/25 | 高眼壓症，廣角性青光眼。 |
| 衛署藥輸字第022107號 | 舒露瞳點眼液劑２％ | 點眼液劑 | 台灣參天製藥股份有限公司 | 2028/03/25 | 高眼壓症、廣角性青光眼。 |
| 衛部藥製字第058555號 | 得舒適點眼液劑2% | 點眼液劑 | 健亞生物科技股份有限公司 | 2029/12/11 | 高眼壓症，廣角性青光眼。 |
| 衛部藥輸字第026845號 | 鹽酸多佐胺 | 原料藥結晶性粉末 | 裕元興業股份有限公司 | 2031/05/31 | 降眼壓用藥。 |
| 衛部藥輸字第027237號 | 鹽酸多佐胺 | （粉） | 新雙隆生技股份有限公司 | 2027/08/15 | 碳酸酐脢抑制劑，用於高眼壓和開角型青光眼患者，以降低眼內壓 |
| 衛部藥輸字第027552號 | 鹽酸多佐胺 | （粉） | 新雙隆生技股份有限公司 | 2028/12/06 | 碳酸酐脢抑制劑，用於高眼壓和開角型青光眼患者，以降低眼內壓 |

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（4 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛署藥製字第048925號 | 可多舒明點眼液 | DORZOLAMIDE HYDROCHLORIDE、TIMOLOL MALEATE | 點眼液劑 | 高眼壓症、開放性青光眼、假性剝離性青光眼所造成之眼內壓升高。 |
| 衛署藥輸字第023337號 | 康舒目點眼液劑 | TIMOLOL MALEATE、DORZOLAMIDE HYDROCHLORIDE | 點眼液劑 | 高眼壓症、開放性青光眼、假性剝離性青光眼所造成之眼內壓升高。 |
| 衛署藥輸字第025410號 | 康舒目(單支裝) 點眼液劑 | DORZOLAMIDE HYDROCHLORIDE、TIMOLOL MALEATE | 點眼液劑 | 高眼壓症、開放性青光眼、假性剝離性青光眼所造成之眼內壓升高。 |
| 衛部藥製字第060271號 | 安視眼藥水 | DORZOLAMIDE HYDROCHLORIDE、TIMOLOL MALEATE | 點眼液劑 | 高眼壓症、開放性青光眼、假性剝離性青光眼所造成之眼內壓升高。 |

<details><summary><strong>已註銷</strong>（2 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第026002號</td><td>瞳適得點眼液劑2%</td><td>DORZOLAMIDE HYDROCHLORIDE</td><td>2024/07/01</td></tr><tr><td>衛部藥製字第060252號</td><td>"景德"景舒瞳點眼液劑2%</td><td>DORZOLAMIDE HYDROCHLORIDE</td><td>2026/01/22</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-dorzolamide-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Dorzolamide 的資料共有 12 張許可證，其中現行有效 10 張、已註銷 2 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 點眼液劑 | 7 |
| 劑型 | （粉） | 2 |
| 劑型 | 原料藥結晶性粉末 | 1 |
| 許可證持有藥商 | 台灣參天製藥股份有限公司 | 3 |
| 許可證持有藥商 | 麥迪森醫藥股份有限公司 | 2 |
| 許可證持有藥商 | 新雙隆生技股份有限公司 | 2 |
| 許可證持有藥商 | 健亞生物科技股份有限公司 | 1 |
| 許可證持有藥商 | 裕元興業股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 1 種 | 1 |
| 單複方 | 單方 | 6 |
| 單複方 | 複方 | 4 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 10 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-dorzolamide-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這項預測只有模型分數，沒有任何臨床試驗或文獻直接研究此疾病，證據等級為 L5。
- 碳酸酐酶抑制與毛囊疾病之間缺乏合理的機轉關聯，局部給藥的全身暴露量也低。

**若要推進需要：**
- 補充 Dorzolamide 與毛囊生物學之間的機轉證據，例如細胞或動物模型研究。
- 確認碳酸酐酶在毛囊發育中是否扮演角色。
- 評估眼用劑型是否適合頭皮給藥，包括劑型與給藥途徑的可行性。
- 取得任何針對此疾病的臨床或文獻證據後，再重新評估。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Dorzolamide Hydrochloride Ophthalmic Solution (dorzolamide hydrochloride) prescribing information, Micro Labs Limited](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=4698e4e1-c5f6-4db1-9328-74464a85afea) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 10 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

