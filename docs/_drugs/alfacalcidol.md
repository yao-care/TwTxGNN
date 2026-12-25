---
layout: default
title: Alfacalcidol
parent: 僅模型預測 (L5)
nav_order: 15
evidence_level: L5
indication_count: 3
monitor_inn: "Alfacalcidol"
predicted_indications: ["craniofacial conodysplasia", "acromesomelic dysplasia, Campailla Martinelli type", "renal tubular acidosis"]
last_modified_at: 2026-11-20
description: "Alfacalcidol：預測新適應症為顱顏錐形發育不良 (craniofacial conodysplasia)（證據等級 L5）。原適應症：骨質疏鬆症、慢性腎不全引起之低血鈣症、副甲狀腺機能低下症、維生素 D 抵抗性佝僂病、骨軟化症"
---

# Alfacalcidol
{: .fs-9 }

證據等級: **L5** | 預測適應症: **3** 個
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

## Alfacalcidol：從骨質疏鬆症與慢性腎不全相關低血鈣症到顱顏錐形發育不良
{: .text-alpha }

## 一句話總結

Alfacalcidol 是活性維生素 D 的前驅藥物，在台灣核准用於骨質疏鬆症、慢性腎不全引起之低血鈣症、副甲狀腺機能低下症、維生素 D 抵抗性佝僂病與骨軟化症。
TxGNN 模型預測分數最高的新適應症是**顱顏錐形發育不良 (craniofacial conodysplasia)**，但目前**沒有任何臨床試驗或文獻**直接支持。
在後續候選中，**腎小管酸中毒 (renal tubular acidosis)** 有 **5 篇個案報告**，內容多為腎小管酸中毒合併骨軟化症的治療，屬間接證據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 骨質疏鬆症、慢性腎不全引起之低血鈣症、副甲狀腺機能低下症、維生素 D 抵抗性佝僂病、骨軟化症 |
| 預測新適應症 | 顱顏錐形發育不良 (craniofacial conodysplasia) |
| TxGNN 預測分數 | 0.9955 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 4 張／共 51 張） |
| 許可證數 | 51 張（有效單方 4／有效複方 0／已註銷 47） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Alfacalcidol 作用機轉（非官方翻譯）：「維生素 D 受體致效劑」。英文原文："Vitamin D receptor agonist"（[ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669)，CC BY-SA 3.0；查閱日期 2026-11-19）。已知 Alfacalcidol 在肝臟經羥化後轉變為活性的 calcitriol，參與鈣磷恆定與骨礦化，並可繞過腎臟的 1-α 羥化步驟。

顱顏錐形發育不良是罕見的骨骼發育異常。它與 Alfacalcidol 原有的骨代謝適應症之間，目前僅有 TxGNN 的計算預測，沒有臨床或文獻佐證，機轉上的連結只能視為假說。

作為參考，排名第 2 的預測疾病為 Campailla-Martinelli 型肢中部發育不良 (acromesomelic dysplasia)。該病由訊號傳遞缺陷所致，並非維生素 D 活性所能處理，同樣沒有證據支持。排名第 3 的腎小管酸中毒則較有臨床脈絡：此病可因磷、鈣代謝異常及維生素 D 缺乏或抵抗而造成骨軟化症，Alfacalcidol 可協助改善骨礦化，但這是處理骨病變，並非治療腎小管本身的缺陷。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下為排名第 3 的預測疾病（腎小管酸中毒）的文獻，排名第 1 的顱顏錐形發育不良並無文獻。

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [36412607](https://pubmed.ncbi.nlm.nih.gov/36412607/) | 2023 | Case report | Kidney & Blood Pressure Research | 與 zoledronic acid 相關的腎范可尼症候群與遠端腎小管酸中毒，以嚴重低磷血症表現（未涉及 Alfacalcidol 療效） |
| [33398781](https://pubmed.ncbi.nlm.nih.gov/33398781/) | 2021 | Case report | CEN Case Reports | 非典型腎小管酸中毒合併維生素 D 缺乏而造成骨軟化症，病人曾接受活性維生素 D 治療 |
| [22740247](https://pubmed.ncbi.nlm.nih.gov/22740247/) | 2013 | Case report | Modern Rheumatology | 休格倫症候群相關腎小管酸中毒所致骨軟化症，以碳酸氫鈉、risedronate、alfacalcidol 與 prednisolone 治療，24 個月後腎小管酸中毒改善、骨密度恢復正常 |
| [28509074](https://pubmed.ncbi.nlm.nih.gov/28509074/) | 2012 | Case report | CEN Case Reports | 休格倫症候群相關腎小管酸中毒引起骨軟化症的個案與文獻回顧 |
| [11518137](https://pubmed.ncbi.nlm.nih.gov/11518137/) | 2001 | Case report | Internal Medicine | 休格倫症候群、類風濕性關節炎合併第 1 型腎小管酸中毒與骨軟化症，經治療後快速改善 |

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Alfacalcidol 的不重複許可證共 **51 張**：有效單方 4 張、有效複方 0 張、已註銷 47 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（4 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第040333號 | "漁人"腎骨全軟膠囊０．２５微克（維生素Ｄ３） | 軟膠囊劑 | 漁人製藥股份有限公司 | 2032/04/30 | 骨質疏鬆症、慢性腎不全引起低血鈣症、副甲狀腺機能低下症維生素Ｄ抵抗性佝僂病、骨軟化症。 |
| 衛署藥製字第044609號 | 阿法鈣斯多〝台耀〞 | （粉） | 台耀化學股份有限公司 | 2031/08/31 | 維他命Ｄ缺乏症。 |
| 衛署藥輸字第021174號 | 愛康鈣軟膠囊０．２５微公克 | 軟膠囊劑 | 一成藥品股份有限公司 | 2031/03/08 | 慢性腎衰竭引起之低血鈣症、副甲狀腺機能低下症、維生素Ｄ抵抗性佝僂病、骨軟化症、骨質疏鬆症。 |
| 衛署藥輸字第021175號 | 愛康鈣軟膠囊０．５微公克 | 軟膠囊劑 | 一成藥品股份有限公司 | 2031/03/08 | 慢性腎衰竭引起之低血鈣症、副甲狀腺機能低下症、維生素Ｄ抵抗性佝僂病、骨軟化症、骨質疏鬆症。 |

<details><summary><strong>已註銷</strong>（47 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第035809號</td><td>腎活醇錠０．５微公絲（α－維生素Ｄ３）</td><td>ALFACALCIDOL</td><td>2023/06/30</td></tr><tr><td>衛署藥製字第041388號</td><td>"葡萄王"優骨軟膠囊０．２５微公克（α－維生素Ｄ３）</td><td>ALFACALCIDOL</td><td>2015/12/23</td></tr><tr><td>衛署藥製字第041516號</td><td>優骨軟膠囊１．０微公克（　－維生素Ｄ３）</td><td>ALFACALCIDOL</td><td>2016/09/19</td></tr><tr><td>衛署藥製字第041517號</td><td>優骨軟膠囊０．５微公克（　－維生素Ｄ３）</td><td>ALFACALCIDOL</td><td>2016/09/19</td></tr><tr><td>衛署藥輸字第008764號</td><td>萬而華軟膠囊０．２５微克</td><td>TOCOPHEROL ALPHA DL- (EQ TO DL-ALPHA TOCOPHEROL)、ALFACALCIDO…</td><td>1992/04/07</td></tr><tr><td>衛署藥輸字第008802號</td><td>萬而華軟膠囊１微克</td><td>ALFACALCIDOL、TOCOPHEROL ALPHA DL- (EQ TO DL-ALPHA TOCOPHEROL…</td><td>1992/04/07</td></tr><tr><td>衛署藥輸字第009206號</td><td>骨腎康軟膠囊０．２５微公克</td><td>ALFACALCIDOL</td><td>1993/05/20</td></tr><tr><td>衛署藥輸字第009207號</td><td>骨腎康軟膠囊１微公克</td><td>ALFACALCIDOL</td><td>1993/05/20</td></tr><tr><td>衛署藥輸字第009208號</td><td>骨腎康軟膠囊３微公克</td><td>ALFACALCIDOL</td><td>1993/06/09</td></tr><tr><td>衛署藥輸字第009267號</td><td>骨腎康液</td><td>ALFACALCIDOL</td><td>1993/05/20</td></tr><tr><td>衛署藥輸字第010455號</td><td>骨腎康軟膠囊０．５微公克</td><td>ALFACALCIDOL</td><td>1993/05/20</td></tr><tr><td>衛署藥輸字第013249號</td><td>旺爾華軟膠囊０．５微公絲</td><td>ALFACALCIDOL</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第013250號</td><td>旺爾華軟膠囊１．０微公絲</td><td>ALFACALCIDOL</td><td>2005/06/16</td></tr><tr><td>衛署藥輸字第013275號</td><td>旺爾華軟膠囊０．２５微公絲</td><td>ALFACALCIDOL</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第018274號</td><td>旺爾華錠０．５微公絲</td><td>ALFACALCIDOL</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第018275號</td><td>旺爾華錠１．０微公絲</td><td>ALFACALCIDOL</td><td>2010/09/21</td></tr><tr><td>衛署藥輸字第018919號</td><td>益骨健１膠囊</td><td>ALFACALCIDOL</td><td>2010/09/29</td></tr><tr><td>衛署藥輸字第018920號</td><td>益骨健０．５膠囊</td><td>ALFACALCIDOL</td><td>2013/01/04</td></tr><tr><td>衛署藥輸字第019096號</td><td>萬而華軟膠囊１微克</td><td>ALFACALCIDOL、TOCOPHEROL ALPHA DL- (EQ TO DL-ALPHA TOCOPHEROL…</td><td>2010/12/06</td></tr><tr><td>衛署藥輸字第019097號</td><td>萬而華軟膠囊０．２５微克</td><td>ALFACALCIDOL、TOCOPHEROL ALPHA DL- (EQ TO DL-ALPHA TOCOPHEROL…</td><td>2005/04/28</td></tr><tr><td>衛署藥輸字第019138號</td><td>濃力膠囊１．０</td><td>ALFACALCIDOL</td><td>2000/10/03</td></tr><tr><td>衛署藥輸字第019140號</td><td>濃力膠囊０．５</td><td>ALFACALCIDOL</td><td>2000/10/03</td></tr><tr><td>衛署藥輸字第019727號</td><td>益骨健軟膠囊０．２５微公克</td><td>ALFACALCIDOL</td><td>2016/05/24</td></tr><tr><td>衛署藥輸字第019768號</td><td>骨腎康軟膠囊０．２５微公克</td><td>ALFACALCIDOL</td><td>2019/09/24</td></tr><tr><td>衛署藥輸字第019769號</td><td>骨腎康軟膠囊０．５微公克</td><td>ALFACALCIDOL</td><td>2015/08/05</td></tr><tr><td>衛署藥輸字第019770號</td><td>骨腎康軟膠囊１微公克</td><td>ALFACALCIDOL</td><td>2015/08/05</td></tr><tr><td>衛署藥輸字第019771號</td><td>骨腎康軟膠囊３微公克</td><td>ALFACALCIDOL</td><td>1999/09/08</td></tr><tr><td>衛署藥輸字第019772號</td><td>骨腎康液</td><td>ALFACALCIDOL</td><td>1999/09/08</td></tr><tr><td>衛署藥輸字第020064號</td><td>樂骨能膠囊０．２５微公絲</td><td>ALFACALCIDOL</td><td>1996/05/06</td></tr><tr><td>衛署藥輸字第020065號</td><td>樂骨能膠囊１．０微公絲</td><td>ALFACALCIDOL</td><td>1996/05/06</td></tr><tr><td>衛署藥輸字第020288號</td><td>護骨疏０．５</td><td>ALFACALCIDOL</td><td>2016/05/30</td></tr><tr><td>衛署藥輸字第020289號</td><td>護骨疏１．０</td><td>ALFACALCIDOL</td><td>2016/05/30</td></tr><tr><td>衛署藥輸字第020294號</td><td>護骨疏０．２５</td><td>ALFACALCIDOL</td><td>2015/02/24</td></tr><tr><td>衛署藥輸字第020350號</td><td>雷蒙得林膠囊０．５微公克</td><td>ALFACALCIDOL</td><td>2003/12/29</td></tr><tr><td>衛署藥輸字第020404號</td><td>速立妥０．５微公絲</td><td>ALFACALCIDOL</td><td>2013/11/26</td></tr><tr><td>衛署藥輸字第020405號</td><td>速立妥１．０微公絲</td><td>ALFACALCIDOL</td><td>2010/12/06</td></tr><tr><td>衛署藥輸字第020419號</td><td>骨必妥膠囊１．０微毫克</td><td>ALFACALCIDOL</td><td>2005/01/25</td></tr><tr><td>衛署藥輸字第020430號</td><td>濃力軟膠囊０．２５微公克</td><td>ALFACALCIDOL</td><td>2000/10/21</td></tr><tr><td>衛署藥輸字第020431號</td><td>雷蒙得林膠囊１．０微公克</td><td>ALFACALCIDOL</td><td>2003/12/29</td></tr><tr><td>衛署藥輸字第020557號</td><td>鈣泛利多軟膠囊１．０微公克</td><td>ALFACALCIDOL</td><td>2000/06/05</td></tr><tr><td>衛署藥輸字第020558號</td><td>鈣泛利多軟膠囊０．２５微公克</td><td>ALFACALCIDOL</td><td>2000/06/07</td></tr><tr><td>衛署藥輸字第020559號</td><td>鈣泛利多軟膠囊０．５微公克</td><td>ALFACALCIDOL</td><td>2000/06/05</td></tr><tr><td>衛署藥輸字第021171號</td><td>樂骨能膠囊１．０微公絲</td><td>ALFACALCIDOL</td><td>2016/06/03</td></tr><tr><td>衛署藥輸字第021172號</td><td>樂骨能膠囊０．２５微公絲</td><td>ALFACALCIDOL</td><td>2016/06/03</td></tr><tr><td>衛署藥輸字第023029號</td><td>旺爾華錠１微公絲</td><td>ALFACALCIDOL</td><td>2022/12/19</td></tr><tr><td>衛署藥輸字第023031號</td><td>旺爾華錠０．５微公絲</td><td>ALFACALCIDOL</td><td>2022/11/08</td></tr><tr><td>衛署藥輸字第023133號</td><td>旺爾華錠０．２５微公絲</td><td>ALFACALCIDOL</td><td>2020/07/30</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-alfacalcidol-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Alfacalcidol 的資料共有 51 張許可證，其中現行有效 4 張、已註銷 47 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 軟膠囊劑 | 3 |
| 劑型 | （粉） | 1 |
| 許可證持有藥商 | 一成藥品股份有限公司 | 2 |
| 許可證持有藥商 | 漁人製藥股份有限公司 | 1 |
| 許可證持有藥商 | 台耀化學股份有限公司 | 1 |
| 單複方 | 單方 | 4 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 4 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-alfacalcidol-1 -->

## 安全性考量

安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 預測分數最高的顱顏錐形發育不良沒有任何臨床試驗或文獻，僅有模型預測，證據等級為 L5。
- 腎小管酸中毒雖有個案報告，但內容屬骨軟化症的輔助處置，且沒有直接以該疾病為對象的對照研究；依本報告的證據等級上限規則，仍應視為 L5，宜列為研究問題而非推進開發。

**若要推進需要：**
- 補充詳細的作用機轉（MOA）資料。
- 針對顱顏錐形發育不良，釐清疾病病理與維生素 D 路徑是否有關聯。
- 針對腎小管酸中毒合併骨軟化症，蒐集較大規模的觀察性研究或對照試驗，確認 Alfacalcidol 的實際效益。
- 建立高血鈣與腎功能的安全性監測計畫，並查閱原廠仿單。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 許可證表「衛署藥輸字第024916號 萬乃補軟膠囊」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 許可證表「衛署藥輸字第023050號 骨精鈣膠囊 1.0ug」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄（2026-11-20 修訂，前版保留於紀錄） | [ChEMBL CHEMBL1601669 (alfacalcidol): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1601669) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 4 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

