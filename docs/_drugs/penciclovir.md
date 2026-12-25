---
layout: default
title: Penciclovir
parent: 僅模型預測 (L5)
nav_order: 210
evidence_level: L5
indication_count: 1
monitor_inn: "Penciclovir"
predicted_indications: ["fascioliasis"]
last_modified_at: 2026-11-20
description: "Penciclovir：預測新適應症為肝吸蟲症 (Fascioliasis)（證據等級 L5）。原適應症：治療由單純皰疹病毒引起之後發性唇皰疹"
---

# Penciclovir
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

## Penciclovir：從唇皰疹到肝吸蟲症（Fascioliasis）
{: .text-alpha }

## 一句話總結

Penciclovir 是一種鳥嘌呤核苷類似物抗病毒藥，原本用於治療由單純皰疹病毒引起的復發性唇皰疹。
TxGNN 模型預測它可能對**肝吸蟲症 (Fascioliasis)** 有效，但目前**沒有任何臨床試驗與文獻**支持，僅有模型預測，且機轉上缺乏合理連結。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 治療由單純皰疹病毒引起之後發性唇皰疹 |
| 預測新適應症 | 肝吸蟲症 (Fascioliasis) |
| TxGNN 預測分數 | 0.9906 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 3 張／共 4 張） |
| 許可證數 | 4 張（有效單方 3／有效複方 0／已註銷 1） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Penciclovir 仿單（Prescribing Information）「Mechanism of Action」與「Microbiology」段（非官方翻譯）：「Penciclovir 是一種對 α 疱疹病毒具活性的抗病毒藥物。[…] Penciclovir 對第 1 型（HSV-1）及第 2 型（HSV-2）單純疱疹病毒具有抑制活性。於受 HSV-1 或 HSV-2 感染的細胞中，病毒的胸苷激酶會將 penciclovir 磷酸化為單磷酸形式，再由細胞激酶轉化為活性形式 penciclovir 三磷酸。」英文原文："Penciclovir is an antiviral agent active against alpha herpes viruses. […] Penciclovir has inhibitory activity against herpes simplex virus types 1 (HSV-1) and 2 (HSV-2). In cells infected with HSV-1 or HSV-2, the viral thymidine kinase phosphorylates penciclovir to a monophosphate form that, in turn, is converted by cellular kinases to the active form penciclovir triphosphate."（[DailyMed: Denavir (penciclovir) prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61229829-55a0-4d6f-a423-4b48a2b4d8e5)，版本日期 2018-11-26；查閱日期 2026-11-19）。根據已知資訊，Penciclovir 是鳥嘌呤核苷類似物，經皰疹病毒的胸苷激酶選擇性磷酸化後，抑制病毒 DNA 聚合酶，因而在唇皰疹中具有療效。

然而，肝吸蟲症是由吸蟲引起的寄生蟲感染，沒有病毒胸苷激酶這個活化標的，因此機轉上找不到合理的連結。這個預測目前只建立在 TxGNN 的模型分數上，應視為需要審慎看待的訊號，而非有依據的假說。

另外值得注意的是，同一份預測清單中的其他項目（如囊蟲症、腸道蠕蟲症、各型間皮瘤等）同樣缺乏機轉支持，顯示這類高分預測可能是模型的假象。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Penciclovir 的不重複許可證共 **4 張**：有效單方 3 張、有效複方 0 張、已註銷 1 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（3 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛部藥製字第060568號 | 寶療皰疹乳膏 | 乳膏劑 | 寶齡富錦生技股份有限公司 | 2030/10/21 | 治療由單純皰疹病毒引起之復發性唇皰疹。 |
| 衛部藥製字第061581號 | 淨得寧皰疹乳膏 | 乳膏劑 | 壽元化學工業股份有限公司 | 2029/01/19 | 治療由單純皰疹病毒引起之復發性唇皰疹。 |
| 衛部藥陸輸字第000829號 | 噴昔洛韋 | 原料藥粉末 | 宇直泰貿易股份有限公司 | 2028/03/27 | 治療由單純皰疹病毒引起之後發性唇皰疹 |

<details><summary><strong>已註銷</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第025730號</td><td>膚淨婷唇皰疹乳膏</td><td>PENCICLOVIR</td><td>2023/07/03</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-penciclovir-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Penciclovir 的資料共有 4 張許可證，其中現行有效 3 張、已註銷 1 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 乳膏劑 | 2 |
| 劑型 | 原料藥粉末 | 1 |
| 許可證持有藥商 | 寶齡富錦生技股份有限公司 | 1 |
| 許可證持有藥商 | 壽元化學工業股份有限公司 | 1 |
| 許可證持有藥商 | 宇直泰貿易股份有限公司 | 1 |
| 單複方 | 單方 | 3 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 3 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-penciclovir-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測僅來自模型分數，沒有臨床試驗或文獻佐證（證據等級 L5）。
- Penciclovir 的活化依賴病毒胸苷激酶，吸蟲無此標的，且台灣上市劑型以外用乳膏為主，全身暴露有限，機轉與給藥途徑均不支持此新適應症。

**若要推進需要：**
- 補充詳細的藥物作用機轉資料（MOA）
- 進行體外抗寄生蟲活性試驗，確認是否有任何直接作用
- 釐清是否存在非病毒胸苷激酶依賴的潛在機轉
- 評估給藥途徑的可行性（外用乳膏無法有效作用於肝膽寄生蟲感染）
- 在上述基礎研究未提供正向證據前，不建議投入臨床開發資源

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證數寫 6 張 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Denavir (penciclovir) prescribing information, Mylan Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=61229829-55a0-4d6f-a423-4b48a2b4d8e5) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 3 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

