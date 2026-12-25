---
layout: default
title: Ipratropium
parent: 僅模型預測 (L5)
nav_order: 154
evidence_level: L5
indication_count: 9
monitor_inn: "Ipratropium"
predicted_indications: ["nasal cavity disease", "pharyngitis", "acute laryngopharyngitis", "respiratory malformation", "papillary conjunctivitis", "Rienhoff syndrome", "tracheal disease", "anaphylaxis", "food-dependent exercise-induced anaphylaxis"]
last_modified_at: 2026-11-20
description: "Ipratropium：預測新適應症為鼻腔疾病 (nasal cavity disease)（證據等級 L5）。原適應症：慢性阻塞性支氣管炎、支氣管氣喘"
---

# Ipratropium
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

## Ipratropium：抗膽鹼支氣管擴張劑 → 鼻腔疾病 (nasal cavity disease)
{: .text-alpha }

## 一句話總結

Ipratropium（溴化伊普托品）是一種抗膽鹼（毒蕈鹼受體拮抗）藥物，主要以吸入或鼻用劑型使用。
TxGNN 模型預測它可能對**鼻腔疾病 (nasal cavity disease)** 有效，
目前**無臨床試驗**，僅有 **2 篇間接文獻**（一篇帕金森氏症鼻內給藥回顧、一篇過敏性鼻炎的動物實驗）。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 慢性阻塞性支氣管炎、支氣管氣喘。; 慢性阻塞性支氣管炎、支氣管氣喘; 慢性阻塞性肺疾、支氣管氣喘; 用於治療阻塞性呼吸道疾病併發的可逆性支氣管痙攣，需要一種以上支氣管擴張劑治療者。; 下列支氣管痙攣疾患之預防和治療:支氣管氣喘、阻塞性支氣管炎、慢性支氣管炎、氣腫和伴支氣管痙攣之肺支氣管障害。; 一般感冒引起的鼻塞、流鼻水症狀之治療。; 下列支氣管痙攣疾患之預防和治療、支氣管氣喘、阻塞性支氣管炎、慢性支氣管炎、氣腫和伴支氣管痙攣之肺支氣管障害; 支氣管痙攣併發中度到重度之慢性阻塞性肺疾病，需一種以上支氣管擴張劑治療者。; 用於治療阻塞性呼吸道疾病併發的可逆性支氣管痙攣需要一種以上支氣管擴張劑治療 |
| 預測新適應症 | 鼻腔疾病 (nasal cavity disease) |
| TxGNN 預測分數 | 0.9986 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 12 張／共 26 張） |
| 許可證數 | 26 張（有效單方 7／有效複方 5／已過期 1／已註銷 13） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Ipratropium 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Ipratropium bromide是一種抗膽鹼（副交感神經阻斷）藥物；根據動物研究，其似乎通過拮抗乙醯膽鹼（肺部神經肌肉接頭釋放的傳遞物質）的作用，抑制迷走神經介導的反射。抗膽鹼藥物可防止因乙醯膽鹼與支氣管平滑肌上的毒蕈鹼受體相互作用而引起的細胞內Ca++濃度升高。」英文原文："Ipratropium bromide is an anticholinergic (parasympatholytic) agent which, based on animal studies, appears to inhibit vagally-mediated reflexes by antagonizing the action of acetylcholine, the transmitter agent released at the neuromuscular junctions in the lung. Anticholinergics prevent the increases in intracellular concentration of Ca++ which is caused by interaction of acetylcholine with the muscarinic receptors on bronchial smooth muscle."（[DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884)，版本日期 2025-11-05；查閱日期 2026-11-19）。根據已知資訊，Ipratropium 為毒蕈鹼受體拮抗劑，可阻斷膽鹼性神經對腺體與平滑肌的刺激。

在鼻腔，鼻黏膜下腺體受膽鹼性神經調控，阻斷毒蕈鹼受體理論上可減少分泌物，緩解流鼻水。這是預測在機轉上的合理之處。

但目前取得的文獻只有間接證據：一篇是帕金森氏症鼻內給藥的回顧，與鼻腔疾病無直接關聯；另一篇是過敏性鼻炎的水凝膠遞送動物研究，屬前臨床。沒有任何研究在人體直接評估 ipratropium 對「鼻腔疾病」這個預測疾病的效果，因此證據等級定為 L5。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [39047643](https://pubmed.ncbi.nlm.nih.gov/39047643/) | 2024 | 動物研究 | Colloids and Surfaces B: Biointerfaces | 以活性氧反應水凝膠遞送 ipratropium，用於過敏性鼻炎，目標是減少鼻噴劑給藥次數與黏膜刺激 |
| [42524014](https://pubmed.ncbi.nlm.nih.gov/42524014/) | 2026 | 回顧 | Advanced Pharmaceutical Bulletin | 帕金森氏症的鼻內給藥臨床研究回顧，與 ipratropium 及鼻腔疾病僅間接相關 |

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Ipratropium 的不重複許可證共 **26 張**：有效單方 7 張、有效複方 5 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 13 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（7 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第043943號 | 〝信東〞益撲喘吸入液0.25毫克/毫升 | 吸入用液劑 | 信東生技股份有限公司 | 2030/09/01 | 慢性阻塞性支氣管炎、支氣管氣喘。 |
| 衛署藥製字第048701號 | “晟德”益喘平吸入液 0.25 毫克/毫升 | 吸入用液劑 | 晟德大藥廠股份有限公司 | 2032/05/01 | 慢性阻塞性支氣管炎、支氣管氣喘。 |
| 衛署藥製字第049595號 | 輔安喘吸入液 0.25 毫克/毫升 | 吸入用液劑 | 瑩碩生技醫藥股份有限公司 | 2028/08/13 | 慢性阻塞性支氣管炎、支氣管氣喘。 |
| 衛署藥輸字第018863號 | 定喘樂單一劑量吸入液０．５毫克/２毫升 | 吸入用液劑 | 台灣百靈佳殷格翰股份有限公司 | 2031/11/05 | 慢性阻塞性支氣管炎、支氣管氣喘。 |
| 衛部藥輸字第026375號 | 溴化伊普托品 | （粉） | 川聖貿易股份有限公司 | 2029/08/19 | 慢性阻塞性支氣管炎、支氣管氣喘 |
| 衛部藥輸字第027316號 | 溴化依普托品 | （粉） | 新雙隆生技股份有限公司 | 2027/11/17 | 慢性阻塞性肺疾、支氣管氣喘 |
| 衛部藥輸字第027346號 | 溴化依普托品 | （粉） | 新雙隆生技股份有限公司 | 2027/12/15 | 慢性阻塞性支氣管炎、支氣管氣喘 |

**有效・複方（截至資料集日期 2026-12-22；適應症屬整個複方，不是本藥單獨的適應症）**（5 張）

| 許可證字號 | 品名 | 主成分 | 劑型 | 核准適應症 |
|------|------|------|------|------|
| 衛署藥製字第049369號 | “信東”倍舒美吸入液 | IPRATROPIUM BROMIDE、SALBUTAMOL (SULFATE) | 口腔吸入劑 | 用於治療阻塞性呼吸道疾病併發的可逆性支氣管痙攣，需要一種以上支氣管擴張劑治療者。 |
| 衛署藥製字第055577號 | 〝晟德〞適氣寧吸入液 | IPRATROPIUM BROMIDE、SALBUTAMOL SULFATE(ALBUTEROL SULFATE) | 口腔吸入劑 | 用於治療阻塞性呼吸道疾病併發的可逆性支氣管痙攣，需要一種以上支氣管擴張劑治療者。 |
| 衛署藥輸字第023357號 | 冠喘衛單一劑量吸入液 | SALBUTAMOL、IPRATROPIUM BROMIDE | 口腔吸入劑 | 用於治療阻塞性呼吸道疾病併發的可逆性支氣管痙攣，需要一種以上支氣管擴張劑治療者。 |
| 衛署藥輸字第023473號 | 備喘全定量噴霧液 "德國廠" | IPRATROPIUM BROMIDE、FENOTEROL HYDROBROMIDE | 噴霧劑 | 下列支氣管痙攣疾患之預防和治療:支氣管氣喘、阻塞性支氣管炎、慢性支氣管炎、氣腫和伴支氣管痙攣之肺支氣管障害。 |
| 衛部藥製字第059891號 | 樂佐寧複方噴鼻液 | XYLOMETAZOLINE HCL、Ipratropium bromide (monohydrate) | 鼻用噴液劑 | 一般感冒引起的鼻塞、流鼻水症狀之治療。 |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛署藥製字第046902號</td><td>宜喘去吸入液 0.25 公絲/公撮</td><td>IPRATROPIUM BROMIDE</td><td>2025/01/13</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（13 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第029201號</td><td>備喘全定量噴霧液</td><td>IPRATROPIUM BROMIDE、FENOTEROL HYDROBROMIDE</td><td>2016/09/19</td></tr><tr><td>衛署藥製字第035504號</td><td>定喘樂定量噴霧液０．４公絲/公撮（溴化伊普托品）</td><td>IPRATROPIUM BROMIDE (ANHYDROUS)</td><td>2016/09/19</td></tr><tr><td>衛署藥製字第036941號</td><td>定喘樂吸入液０．２５公絲/公撮（溴化伊普托品）</td><td>IPRATROPIUM BROMIDE (ANHYDROUS)</td><td>2010/02/08</td></tr><tr><td>衛署藥製字第044074號</td><td>冠喘衛定量噴霧液</td><td>IPRATROPIUM BROMIDE(IPRATROPIUM BROMIDE ANHYDROUS mg)、SALBUT…</td><td>2017/02/09</td></tr><tr><td>衛署藥製字第048365號</td><td>合氣舒 單一劑量吸入液</td><td>SALBUTAMOL (SULFATE)、IPRATROPIUM BROMIDE</td><td>2017/03/28</td></tr><tr><td>衛署藥輸字第009107號</td><td>安喘樂定量噴霧液</td><td>IPRATROPIUM BROMIDE</td><td>2005/06/15</td></tr><tr><td>衛署藥輸字第015291號</td><td>定喘樂吸入液０．０２５％</td><td>IPRATROPIUM BROMIDE</td><td>2005/06/15</td></tr><tr><td>衛署藥輸字第020703號</td><td>益普芬口腔吸入劑</td><td>IPRATROPIUM BROMIDE、FENOTEROL、IPRATROPIUM BROMIDE、FENOTEROL…</td><td>2010/06/03</td></tr><tr><td>衛署藥輸字第022974號</td><td>抑洛喘吸入液〝岱比博〞</td><td>IPRATROPIUM BROMIDE(IPRATROPIUM BROMIDE ANHYDROUS mg)</td><td>2010/08/16</td></tr><tr><td>衛署藥輸字第023512號</td><td>宜克喘吸入液２５０微克／公撮</td><td>IPRATROPIUM BROMIDE</td><td>2021/12/08</td></tr><tr><td>衛署藥輸字第023614號</td><td>定喘樂２０微公克定量噴霧液</td><td>Ipratropium bromide (monohydrate)</td><td>2018/10/22</td></tr><tr><td>衛部藥製字第059642號</td><td>合氣舒單一劑量吸入液</td><td>IPRATROPIUM BROMIDE、SALBUTAMOL SULFATE(ALBUTEROL SULFATE)</td><td>2024/04/27</td></tr><tr><td>衛部藥輸字第026137號</td><td>歐治鼻雙效噴鼻液</td><td>XYLOMETAZOLINE HCL、Ipratropium bromide (monohydrate)</td><td>2025/04/07</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-ipratropium-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Ipratropium 的資料共有 26 張許可證，其中現行有效 12 張、已註銷 13 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 吸入用液劑 | 4 |
| 劑型 | （粉） | 3 |
| 劑型 | 口腔吸入劑 | 3 |
| 劑型 | 噴霧劑 | 1 |
| 劑型 | 鼻用噴液劑 | 1 |
| 許可證持有藥商 | 台灣百靈佳殷格翰股份有限公司 | 3 |
| 許可證持有藥商 | 信東生技股份有限公司 | 2 |
| 許可證持有藥商 | 晟德大藥廠股份有限公司 | 2 |
| 許可證持有藥商 | 新雙隆生技股份有限公司 | 2 |
| 許可證持有藥商 | 瑩碩生技醫藥股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 2 種 | 2 |
| 單複方 | 單方 | 7 |
| 單複方 | 複方 | 5 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 12 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-ipratropium-1 -->

## 安全性考量

- **藥物交互作用**：共 106 筆交互作用紀錄，主要為中度等級，多與其他抗膽鹼藥物併用有關，例如 Atropine、Hyoscyamine、Glycopyrronium、Scopolamine、Dicyclomine，另有 Promethazine、Chlorpheniramine 等。併用可能加重抗膽鹼作用。
- **需留意的相關疾病**：資料顯示下列疾病族群需特別評估，包括閉角型青光眼、良性攝護腺增生、膀胱頸阻塞、長 QT 症候群、心肌缺血與冠狀動脈疾病、甲狀腺機能亢進、癲癇、糖尿病酮酸中毒及高血壓。這些並非仿單禁忌，僅供風險評估參考。
- **過敏風險**：有 ipratropium 吸入後發生嚴重過敏反應的個案報告。

其餘安全性資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 沒有任何研究直接評估 ipratropium 對鼻腔疾病的效果，目前僅有間接文獻與模型預測，證據等級為 L5。
- 缺乏作用機轉資料，且預測疾病範圍過於籠統，不利於設計驗證。

**若要推進需要：**
- 補充詳細的作用機轉資料。
- 將「鼻腔疾病」具體化為明確的臨床適應症（如過敏性或非過敏性鼻炎的流鼻水），並檢視現有鼻用抗膽鹼劑的臨床證據。
- 若要進一步評估，需規劃含鼻黏膜耐受性與抗膽鹼副作用監測的臨床試驗設計。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Atrovent Hfa (ipratropium bromide) prescribing information, Boehringer Ingelheim Pharmaceuticals, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=170e98ef-5560-4068-be7d-e649068eb884) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 12 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

