---
layout: default
title: Flunitrazepam
parent: 僅模型預測 (L5)
nav_order: 113
evidence_level: L5
indication_count: 8
monitor_inn: "Flunitrazepam"
predicted_indications: ["migraine disorder", "migraine with brainstem aura", "anxiety", "anxiety disorder", "alcohol withdrawal delirium", "agoraphobia", "benign paroxysmal torticollis of infancy", "atrophoderma vermiculata"]
last_modified_at: 2026-11-20
description: "Flunitrazepam：預測新適應症為偏頭痛 (migraine disorder)（證據等級 L5）。原適應症：失眠"
---

# Flunitrazepam
{: .fs-9 }

證據等級: **L5** | 預測適應症: **8** 個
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

## Flunitrazepam：GABA-A 受體正向調節劑（苯二氮平類）→ 偏頭痛 (migraine disorder)
{: .text-alpha }

## 一句話總結

Flunitrazepam 是苯二氮平類藥物，作用於 GABA-A 受體。
TxGNN 模型預測它可能對**偏頭痛 (migraine disorder)** 有效，但目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅為模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 失眠; 失眠。; 寧神藥; 寧神藥。; 鎮靜、安眠; 安眠、鎮靜; 失眠症 |
| 預測新適應症 | 偏頭痛 (migraine disorder) |
| TxGNN 預測分數 | 0.9971 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 13 張／共 36 張） |
| 許可證數 | 36 張（有效單方 13／有效複方 0／已註銷 23） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Flunitrazepam 作用機轉（非官方翻譯）：「GABA-A受體；陰離子通道正向異位調節劑」。英文原文："GABA-A receptor; anion channel positive allosteric modulator"（[ChEMBL CHEMBL13280 (flunitrazepam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL13280)，CC BY-SA 3.0；查閱日期 2026-11-19）。根據藥理資料，flunitrazepam 與 GABA-A 受體的 α1、α2、α3、α5 亞單位有交互作用，屬於苯二氮平類藥物。

理論上，增強 GABA-A 介導的抑制作用，可能減弱皮質過度興奮，而皮質過度興奮被認為與偏頭痛有關。不過這只是推測性的機轉連結。目前沒有任何臨床或文獻證據顯示 flunitrazepam 對偏頭痛有效，此訊號僅來自 TxGNN 模型預測。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Flunitrazepam 的不重複許可證共 **36 張**：有效單方 13 張、有效複方 0 張、已註銷 23 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（13 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第032265號 | "汎生" 福寧片錠２毫克（氟耐妥眠） | 錠劑 | 臺灣汎生製藥廠股份有限公司 | 2030/03/06 | 失眠 |
| 衛署藥製字第037705號 | "汎生" 福寧片注射液２毫克/毫升（氟耐妥眠） | 注射劑 | 臺灣汎生製藥廠股份有限公司 | 2029/06/27 | 失眠。 |
| 衛署藥製字第037997號 | 〝瑞士〞美得眠錠２毫克（氟耐妥眠） | 錠劑 | 瑞士藥廠股份有限公司 | 2029/08/23 | 失眠。 |
| 衛署藥製字第038510號 | 舒眠錠２毫克 | 錠劑 | 福元醫藥生技股份有限公司 | 2030/01/23 | 失眠 |
| 衛署藥製字第038612號 | "明大" 安寧錠２毫克（氟耐妥眠） | 錠劑 | 明大化學製藥股份有限公司 | 2030/02/24 | 失眠 |
| 衛署藥製字第040148號 | "政德" 復爾靜錠２公絲（氟耐妥眠） | 錠劑 | 政德製藥股份有限公司 | 2031/07/24 | 失眠 |
| 衛署藥製字第042869號 | "汎生" 福寧片錠1毫克(氟耐妥眠) | 錠劑 | 臺灣汎生製藥廠股份有限公司 | 2029/03/26 | 失眠。 |
| 衛署藥製字第043806號 | "瑞士"美得眠錠1毫克 | 錠劑 | 瑞士藥廠股份有限公司 | 2030/06/09 | 失眠。 |
| 衛署藥製字第045779號 | "瑞士" 美得眠膜衣錠１毫克 | 膜衣錠 | 瑞士藥廠股份有限公司 | 2028/09/23 | 失眠。 |
| 衛署藥製字第048472號 | 服爾眠錠2毫克 | 錠劑 | 新瑞生物科技股份有限公司 | 2031/12/25 | 失眠。 |
| 衛部藥製字第060235號 | 欣福寧錠2毫克 | 錠劑 | 鼎泰藥品股份有限公司 | 2029/01/31 | 失眠。 |
| 衛部藥輸字第027296號 | 氟耐妥眠 | （粉） | 宇昌國際股份有限公司 | 2027/10/27 | 寧神藥 |
| 衛部藥輸字第028278號 | 氟耐妥眠 | （粉） | 恒亞貿易股份有限公司 | 2027/03/18 | 寧神藥。 |

<details><summary><strong>已註銷</strong>（23 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第030706號</td><td>心和錠２公絲（氟耐妥眠）</td><td>FLUNITRAZEPAM</td><td>1990/09/25</td></tr><tr><td>衛署藥製字第032022號</td><td>羅眠靜錠２公絲（氟耐妥眠）</td><td>FLUNITRAZEPAM</td><td>1992/11/30</td></tr><tr><td>衛署藥製字第032460號</td><td>心和錠２公絲（氟耐妥眠）</td><td>FLUNITRAZEPAM</td><td>2013/10/09</td></tr><tr><td>衛署藥製字第035681號</td><td>羅眠靜錠２公絲（氟耐妥眠）</td><td>FLUNITRAZEPAM</td><td>1999/09/23</td></tr><tr><td>衛署藥製字第041422號</td><td>羅眠靜錠１公絲（氟耐妥眠）</td><td>FLUNITRAZEPAM</td><td>1999/10/11</td></tr><tr><td>衛署藥製字第049855號</td><td>“安星”福眠錠 2 毫克</td><td>FLUNITRAZEPAM</td><td>2016/09/19</td></tr><tr><td>衛署藥輸字第004191號</td><td>"羅氏" 羅眠樂２公絲錠</td><td>FLUNITRAZEPAM</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第004192號</td><td>"羅氏" 羅眠樂２公絲注射劑</td><td>FLUNITRAZEPAM</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第007523號</td><td>羅眠樂錠１公絲</td><td>FLUNITRAZEPAM</td><td>2012/11/08</td></tr><tr><td>衛署藥輸字第010426號</td><td>保施寧錠</td><td>FLUNITRAZEPAM</td><td>1988/10/20</td></tr><tr><td>衛署藥輸字第011293號</td><td>安舒膠囊</td><td>FLUNITRAZEPAM</td><td>2009/11/10</td></tr><tr><td>衛署藥輸字第016553號</td><td>美得眠錠２公絲</td><td>FLUNITRAZEPAM</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第016566號</td><td>美得眠錠１公絲</td><td>FLUNITRAZEPAM</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第016827號</td><td>保施寧錠</td><td>FLUNITRAZEPAM</td><td>2004/05/19</td></tr><tr><td>衛署藥輸字第017036號</td><td>喜眠樂錠</td><td>FLUNITRAZEPAM</td><td>2010/08/16</td></tr><tr><td>衛署藥輸字第018577號</td><td>樂安眠錠</td><td>FLUNITRAZEPAM</td><td>2004/12/23</td></tr><tr><td>衛署藥輸字第018921號</td><td>氟耐妥眠</td><td>FLUNITRAZEPAM</td><td>1996/12/07</td></tr><tr><td>衛署藥輸字第019666號</td><td>嬉眠樂錠２公絲</td><td>FLUNITRAZEPAM</td><td>2005/06/03</td></tr><tr><td>衛署藥輸字第021075號</td><td>安施眠錠２公絲</td><td>FLUNITRAZEPAM</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第021392號</td><td>樂安眠錠</td><td>FLUNITRAZEPAM</td><td>2005/01/17</td></tr><tr><td>衛署藥輸字第021408號</td><td>安施眠錠１公絲</td><td>FLUNITRAZEPAM</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第022182號</td><td>樂入眠錠２公絲</td><td>FLUNITRAZEPAM</td><td>2010/05/31</td></tr><tr><td>衛署藥輸字第023099號</td><td>伴舒眠錠２公絲</td><td>FLUNITRAZEPAM</td><td>2004/05/19</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-flunitrazepam-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Flunitrazepam 的資料共有 36 張許可證，其中現行有效 13 張、已註銷 23 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 9 |
| 劑型 | （粉） | 2 |
| 劑型 | 注射劑 | 1 |
| 劑型 | 膜衣錠 | 1 |
| 許可證持有藥商 | 臺灣汎生製藥廠股份有限公司 | 3 |
| 許可證持有藥商 | 瑞士藥廠股份有限公司 | 3 |
| 許可證持有藥商 | 福元醫藥生技股份有限公司 | 1 |
| 許可證持有藥商 | 明大化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 政德製藥股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 4 種 | 4 |
| 單複方 | 單方 | 13 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 13 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-flunitrazepam-1 -->

## 安全性考量

- **藥物交互作用**：藥理資料顯示 flunitrazepam 作用於 GABA-A 受體 α1、α2、α3、α5 亞單位。與其他中樞神經抑制劑併用時，應特別留意鎮靜作用相加。

其他安全性資訊（警語、禁忌症）請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 偏頭痛的預測僅來自模型分數，沒有臨床試驗或文獻佐證，證據等級為 L5。
- 苯二氮平類藥物有依賴性與濫用風險，且會造成鎮靜與記憶損害，用於偏頭痛這類需長期管理的疾病時，風險效益比不明。

**若要推進需要：**
- 取得 flunitrazepam 在偏頭痛的前臨床或臨床研究證據
- 補充完整的作用機轉資料
- 與現有偏頭痛標準治療比較風險效益，並制定依賴性與濫用風險管控計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL13280 (flunitrazepam): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL13280) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 13 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

