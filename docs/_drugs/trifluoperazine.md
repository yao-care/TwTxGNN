---
layout: default
title: Trifluoperazine
parent: 僅模型預測 (L5)
nav_order: 292
evidence_level: L5
indication_count: 1
monitor_inn: "Trifluoperazine"
predicted_indications: ["manic bipolar affective disorder"]
last_modified_at: 2026-11-03
description: "Trifluoperazine：預測新適應症為躁期雙相情感障礙 (Manic Bipolar Affective Disorder)（證據等級 L5）。原適應症：精神病狀態、噁心、嘔吐、攻擊性與破壞性之行為障礙"
---

# Trifluoperazine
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

## Trifluoperazine：從精神病狀態到躁期雙相情感障礙
{: .text-alpha }

## 一句話總結

Trifluoperazine 是吩噻嗪（phenothiazine）類抗精神病藥，原本用於精神病狀態、噁心、嘔吐，以及攻擊性與破壞性行為障礙。
TxGNN 模型預測它可能對**躁期雙相情感障礙 (Manic Bipolar Affective Disorder)** 有效，
目前**沒有登記的臨床試驗**，僅有 **20 篇文獻**與此方向間接相關，證據偏弱。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 精神病狀態、噁心、嘔吐、攻擊性與破壞性之行為障礙 |
| 預測新適應症 | 躁期雙相情感障礙 (Manic Bipolar Affective Disorder) |
| TxGNN 預測分數 | 0.9951 |
| 證據等級 | L5（僅有間接的機轉與類別層級文獻，無臨床試驗；L5 為純模型預測） |
| 台灣上市 | 上市中（有效許可證 6 張／共 44 張） |
| 許可證數 | 44 張（有效單方 6／有效複方 0／已註銷 38） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

ChEMBL（EMBL-EBI）收錄的 Trifluoperazine 作用機轉（非官方翻譯）：「血清素 2a（5-HT2a）受體拮抗劑；血清素 2c（5-HT2c）受體拮抗劑；類 D2 多巴胺受體拮抗劑」。英文原文："Serotonin 2a (5-HT2a) receptor antagonist; Serotonin 2c (5-HT2c) receptor antagonist; D2-like dopamine receptor antagonist"（[ChEMBL CHEMBL1257040 (trifluoperazine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257040)，CC BY-SA 3.0；查閱日期 2026-12-01）。根據已知資訊，Trifluoperazine 屬於吩噻嗪類抗精神病藥，主要作用被認為是阻斷多巴胺 D2 受體，這與臨床上用於急性躁症的抗精神病藥機轉有重疊。此外，它也可能抑制鈣調蛋白（calmodulin），但此途徑與躁症的關聯尚不確定。以上機轉連結是依藥物類別推論，並非來自已確認的藥物機轉資料。

原適應症（精神病狀態、攻擊性與破壞性行為）與躁期雙相情感障礙在臨床表現上有部分重疊，例如激動、攻擊行為與精神病症狀，因此模型的預測在臨床上有一定合理性。

不過，目前所列文獻多為抗精神病藥的一般性回顧、副作用個案報告或早期（1960 年代）的描述性研究，並非直接針對 Trifluoperazine 治療躁症的對照試驗。預測分數高，不等於已有直接療效證據。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

以下列出較相關的文獻，多為類別層級或間接證據：

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [11279762](https://pubmed.ncbi.nlm.nih.gov/11279762/) | 2001 | Meta-analysis | Cochrane Database Syst Rev | 探討 Clotiapine 用於急性精神病發作（含激動與暴力行為）的鎮靜效果；針對其他藥物，非 Trifluoperazine |
| [17017818](https://pubmed.ncbi.nlm.nih.gov/17017818/) | 2006 | Meta-analysis | J Clin Psychiatry | 回顧典型與非典型抗精神病藥對焦慮症狀（含雙相情感障礙）的療效 |
| [39202628](https://pubmed.ncbi.nlm.nih.gov/39202628/) | 2024 | Review | Medicina (Kaunas) | 系統性回顧口部垂直運動障礙（「兔症候群」），為抗精神病藥相關副作用 |
| [40926568](https://pubmed.ncbi.nlm.nih.gov/40926568/) | 2026 | Review | J Appl Toxicol | 回顧吩噻嗪類衍生物對細胞凋亡的影響，提及其用於雙相情感障礙躁症 |
| [19461391](https://pubmed.ncbi.nlm.nih.gov/19461391/) | 2009 | Review | J Psychiatr Pract | 回顧抗精神病藥在孕期的使用與安全性 |
| [30601177](https://pubmed.ncbi.nlm.nih.gov/30601177/) | 2021 | Review | Am J Ther | 提出精神科藥物哺乳期安全性評分系統 |
| [24943390](https://pubmed.ncbi.nlm.nih.gov/24943390/) | 2014 | Cohort | J Clin Psychopharmacol | 烏干達精神科住院病人的精神科藥物處方型態調查 |
| [14084030](https://pubmed.ncbi.nlm.nih.gov/14084030/) | 1963 | 雙盲研究 | Curr Ther Res | 停用 Trifluoperazine 對 tranylcypromine 合併 Trifluoperazine 維持治療患者的影響（無摘要） |
| [13761179](https://pubmed.ncbi.nlm.nih.gov/13761179/) | 1961 | 臨床報告 | Am J Psychiatry | tranylcypromine 合併 Trifluoperazine 治療激動型憂鬱（無摘要） |
| [20851282](https://pubmed.ncbi.nlm.nih.gov/20851282/) | 2010 | Case series | Gen Hosp Psychiatry | Risperidone 引起口吃的個案；提及 Trifluoperazine 亦有類似個案報告 |

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Trifluoperazine 的不重複許可證共 **44 張**：有效單方 6 張、有效複方 0 張、已註銷 38 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（6 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第021490號 | "健康" 使特靜錠（塩酸三氟陪拉辛） | 錠劑 | 健康化學製藥股份有限公司 | 2028/05/25 | 精神病狀態、噁心、嘔吐、攻擊性與破壞性之行為障礙 |
| 衛署藥製字第024509號 | 福樂生膜衣錠５公絲（鹽酸三氟陪拉辛） | 膜衣錠 | 榮民製藥股份有限公司 | 2029/12/10 | 精神病狀態、噁心、嘔吐、攻擊性與破壞性之行為障礙 |
| 衛署藥製字第024833號 | 福樂生糖衣錠２公絲（鹽酸三氟陪拉辛） | 糖衣錠 | 榮民製藥股份有限公司 | 2030/02/12 | 精神病狀態、噁心、嘔吐、攻擊性與破壞性之行為障礙 |
| 衛署藥製字第027297號 | 樂利靜錠１０毫克（三氟陪拉辛） | 錠劑 | 臺灣汎生製藥廠股份有限公司 | 2029/07/22 | 精神病狀態、噁心、嘔吐、攻擊性與破壞性之行為障礙 |
| 衛署藥製字第032029號 | “強生”富祿靜膜衣錠５毫克（三氟苯口塞口井） | 膜衣錠 | 強生化學製藥廠股份有限公司 | 2029/12/23 | 精神病狀態、噁心、嘔吐、攻擊性與破壞性之行為障礙 |
| 衛署藥製字第035165號 | 福樂靜膠囊２公絲（三氟陪拉辛） | 膠囊劑 | 新喜國際企業股份有限公司 | 2031/04/30 | 精神病狀態、噁心、嘔吐、攻擊性與破壞性行為之障礙。 |

<details><summary><strong>已註銷</strong>（38 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>內衛藥輸字第001740號</td><td>福路新糖衣錠二公絲</td><td>TRIFLUOPERAZINE</td><td>1986/04/23</td></tr><tr><td>內衛藥輸字第002368號</td><td>福路新１公絲</td><td>TRIFLUOPERAZINE</td><td>1986/04/23</td></tr><tr><td>內衛藥輸字第003127號</td><td>福路新５公絲</td><td>TRIFLUOPERAZINE HCL</td><td>1986/04/23</td></tr><tr><td>內衛藥輸字第004476號</td><td>靜得唯安Ｓ</td><td>BELLADONNA LEAF ALKALOID TOTAL、FLUPHENAZINE、MEPHOBARBITAL (M…</td><td>1999/09/22</td></tr><tr><td>內衛藥輸字第004776號</td><td>靜得唯安Ｎ</td><td>MEPHOBARBITAL (METHYL PHENOBARBITAL)、PEMOLINE (PHENYLPSEUDOH…</td><td>1999/09/22</td></tr><tr><td>衛署藥製字第002601號</td><td>賜靜錠</td><td>TRIFLUOPERAZINE (2HCL)</td><td>1991/04/26</td></tr><tr><td>衛署藥製字第002672號</td><td>惠鎮寧糖衣錠</td><td>TRIFLUOPERAZINE HCL</td><td>2013/02/23</td></tr><tr><td>衛署藥製字第003173號</td><td>惠鎮寧糖衣錠１０公絲</td><td>TRIFLUOPERAZINE HCL</td><td>2013/02/23</td></tr><tr><td>衛署藥製字第003174號</td><td>惠鎮寧糖衣錠５公絲</td><td>TRIFLUOPERAZINE HCL</td><td>2013/02/23</td></tr><tr><td>衛署藥製字第021201號</td><td>服靜糖衣錠（鹽酸三氟陪拉辛）</td><td>TRIFLUOPERAZINE (2HCL)</td><td>2020/11/25</td></tr><tr><td>衛署藥製字第023466號</td><td>"十全"得安錠（鹽酸三氟陪拉辛）</td><td>TRIFLUOPERAZINE HCL</td><td>2025/05/14</td></tr><tr><td>衛署藥製字第023640號</td><td>福樂靜膠囊（鹽酸三氟陪拉辛）</td><td>TRIFLUOPERAZINE HCL</td><td>1992/10/01</td></tr><tr><td>衛署藥製字第024005號</td><td>得平靜膜衣錠２公絲（鹽酸三氟陪拉辛）</td><td>TRIFLUOPERAZINE (2HCL)</td><td>2023/07/03</td></tr><tr><td>衛署藥製字第025144號</td><td>使得寧糖衣錠１公絲（鹽酸三氟陪拉辛）</td><td>TRIFLUOPERAZINE HCL</td><td>1997/02/27</td></tr><tr><td>衛署藥製字第026648號</td><td>協得寧錠５公絲（鹽酸三氟陪拉辛）</td><td>TRIFLUOPERAZINE (2HCL)</td><td>2013/10/01</td></tr><tr><td>衛署藥製字第031186號</td><td>"十全"得安錠１０公絲（三氟陪拉辛）</td><td>TRIFLUOPERAZINE</td><td>2025/05/14</td></tr><tr><td>衛署藥製字第040467號</td><td>使得寧糖衣錠１公絲（鹽酸三氟苯塞井）</td><td>TRIFLUOPERAZINE HCL</td><td>1998/10/08</td></tr><tr><td>衛署藥輸字第002262號</td><td>鹽酸三氟陪拉辛</td><td>TRIFLUOPERAZINE HCL</td><td>2014/01/28</td></tr><tr><td>衛署藥輸字第002681號</td><td>鹽酸三氟陪拉辛</td><td>TRIFLUOPERAZINE HCL</td><td>1999/10/25</td></tr><tr><td>衛署藥輸字第006529號</td><td>鹽酸三氟陪拉辛</td><td>TRIFLUOPERAZINE HCL</td><td>2000/10/18</td></tr><tr><td>衛署藥輸字第012459號</td><td>使得安靜膜衣錠１公絲</td><td>TRIFLUOPERAZINE (2HCL)</td><td>1995/05/18</td></tr><tr><td>衛署藥輸字第012460號</td><td>使得安靜持續性膠囊１５公絲</td><td>TRIFLUOPERAZINE (2HCL)</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第012461號</td><td>使得安靜膜衣錠５公絲</td><td>TRIFLUOPERAZINE (2HCL)</td><td>1994/08/03</td></tr><tr><td>衛署藥輸字第012462號</td><td>使得安靜注射劑１公絲/１公撮</td><td>TRIFLUOPERAZINE (2HCL)</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第012463號</td><td>使得安靜膜衣錠２公絲</td><td>TRIFLUOPERAZINE (2HCL)</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第012464號</td><td>使得安靜膜衣錠１０公絲</td><td>TRIFLUOPERAZINE (2HCL)</td><td>2000/10/16</td></tr><tr><td>衛署藥輸字第012701號</td><td>使得安靜持續性藥效膠囊２公絲</td><td>TRIFLUOPERAZINE (2HCL)</td><td>1999/11/25</td></tr><tr><td>衛署藥輸字第012887號</td><td>使胃寧得錠</td><td>TRIFLUOPERAZINE (2HCL)、ISOPROPAMIDE (IODIDE)、CALCIUM SULFATE…</td><td>1995/05/18</td></tr><tr><td>衛署藥輸字第015896號</td><td>三氟陪拉辛</td><td>TRIFLUOPERAZINE HCL</td><td>1999/07/02</td></tr><tr><td>衛署藥輸字第016868號</td><td>福心糖衣錠１０公絲</td><td>TRIFLUOPERAZINE HCL</td><td>1991/08/13</td></tr><tr><td>衛署藥輸字第016912號</td><td>福心糖衣錠５公絲</td><td>TRIFLUOPERAZINE HCL</td><td>1991/08/13</td></tr><tr><td>衛署藥輸字第016922號</td><td>福心糖衣錠２公絲</td><td>TRIFLUOPERAZINE HCL</td><td>1991/08/13</td></tr><tr><td>衛署藥輸字第016927號</td><td>福心糖衣錠１公絲</td><td>TRIFLUOPERAZINE HCL</td><td>1991/08/13</td></tr><tr><td>衛署藥輸字第018702號</td><td>福心糖衣錠</td><td>TRIFLUOPERAZINE HCL</td><td>2003/11/26</td></tr><tr><td>衛署藥輸字第018703號</td><td>福心糖衣錠</td><td>TRIFLUOPERAZINE HCL</td><td>2003/11/26</td></tr><tr><td>衛署藥輸字第018704號</td><td>福心糖衣錠</td><td>TRIFLUOPERAZINE HCL</td><td>2003/11/26</td></tr><tr><td>衛署藥輸字第018705號</td><td>福心糖衣錠</td><td>TRIFLUOPERAZINE HCL</td><td>1994/03/11</td></tr><tr><td>衛署藥輸字第020487號</td><td>使得安靜膜衣錠５公絲</td><td>TRIFLUOPERAZINE (2HCL)</td><td>2010/05/31</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-trifluoperazine-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Trifluoperazine 的資料共有 44 張許可證，其中現行有效 6 張、已註銷 38 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 錠劑 | 2 |
| 劑型 | 膜衣錠 | 2 |
| 劑型 | 糖衣錠 | 1 |
| 劑型 | 膠囊劑 | 1 |
| 許可證持有藥商 | 榮民製藥股份有限公司 | 2 |
| 許可證持有藥商 | 健康化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 臺灣汎生製藥廠股份有限公司 | 1 |
| 許可證持有藥商 | 強生化學製藥廠股份有限公司 | 1 |
| 許可證持有藥商 | 新喜國際企業股份有限公司 | 1 |
| 單複方 | 單方 | 6 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 6 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-trifluoperazine-1 -->

## 安全性考量

- **禁忌症／需謹慎的相關疾病**（來自知識圖譜的藥物—疾病禁忌關聯，非仿單文字）：
  - 神經系統：癲癇、神經阻斷劑惡性症候群、遲發性運動障礙、阿茲海默症、多系統萎縮
  - 心血管：姿勢性低血壓、姿勢性直立心搏過速症候群、低血壓
  - 血液：嗜中性白血球低下、顆粒球缺乏症、血小板低下、貧血
  - 肝膽：肝病、肝硬化、脂肪肝、肝炎、膽囊疾病
  - 眼部：青光眼、視覺障礙、視網膜疾病
  - 其他：良性前列腺肥大、女性乳癌
- **藥物交互作用**：資料庫共收錄 267 筆。其中屬於**重大（Major）**等級者包括 Bupropion、Morphine；中度（Moderate）等級者包括血糖相關藥物（Acarbose、Metformin、Pioglitazone、Alogliptin、Canagliflozin、Chlorpropamide、Albiglutide）、抗膽鹼藥物（Atropine、Hyoscyamine、Glycopyrronium）、Epinephrine、Hydrocortisone、Famotidine、Loperamide、Amphotericin B 等。

其餘警語與詳細禁忌請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
TxGNN 預測分數雖高，但沒有任何針對躁期雙相情感障礙的臨床試驗登記，現有文獻多為類別層級的回顧、副作用個案或早期描述性報告，缺乏直接證據。機轉連結也只能依藥物類別推論。此外，同類藥物已有證據更充分的替代選擇，且知識圖譜顯示多項需留意的安全性關聯（如遲發性運動障礙、神經阻斷劑惡性症候群、血液異常）。

**若要推進需要：**
- 補齊作用機轉資料（MOA），釐清 D2 阻斷與 calmodulin 抑制各自的角色
- 系統性搜尋 Trifluoperazine 用於躁症的對照研究（包括早期文獻的全文審閱）
- 與現行標準躁症治療藥物比較療效與安全性
- 評估是否需要設計小規模探索性臨床試驗
- 針對遲發性運動障礙、血液學異常與重大藥物交互作用，擬定安全性監測計畫

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-04 | 頁首證據等級 | 報告重生後已無此錯誤（2026-10-16：報告重生後頁首依新報告為 L4，此筆記的是舊版報告的重算；原為頁首等級依總覽表重算（原 L5→L3）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L4」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-12-01 | 「目前缺乏詳細的作用機轉資料」改為 ChEMBL 資料庫節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [ChEMBL CHEMBL1257040 (trifluoperazine hydrochloride): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL1257040) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 6 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

