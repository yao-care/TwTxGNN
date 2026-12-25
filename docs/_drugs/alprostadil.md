---
layout: default
title: Alprostadil
parent: 僅模型預測 (L5)
nav_order: 22
evidence_level: L5
indication_count: 10
last_modified_at: 2026-11-20
description: "Alprostadil：預測新適應症為主動脈畸形 (Aortic Malformation)（證據等級 L5）。原適應症：末梢血管擴張劑"
monitor_inn: "Alprostadil"
predicted_indications: ["aortic malformation", "congenital tricuspid stenosis", "congenital valvular dysplasia", "tricuspid valve agenesis", "straddling or overriding tricuspid valve", "tricuspid valve prolapse (disease)", "anomaly of the tricuspid subvalvular apparatus", "double outlet right ventricle with atrioventricular septal defect, pulmonary stenosis, heterotaxy", "heart septal defect", "endemic goiter"]
---

# Alprostadil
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

## Alprostadil：從週邊動脈阻塞疾病到主動脈畸形
{: .text-alpha }

## 一句話總結

Alprostadil（前列腺素 E1）原本用於改善週邊動脈阻塞疾病症狀，以及在先天性心臟缺損新生兒中暫時維持動脈導管開放。
TxGNN 模型預測它可能對**主動脈畸形 (Aortic Malformation)** 有效，
目前**無臨床試驗登記**，但有 **8 篇文獻**支持這個方向，多為世代研究、病例報告與回顧。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 末梢血管擴張劑 |
| 預測新適應症 | 主動脈畸形 (Aortic Malformation) |
| TxGNN 預測分數 | 0.9998 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 7 張／共 12 張） |
| 許可證數 | 12 張（有效單方 7／有效複方 0／已註銷 5） |
| 建議決策 | Proceed with Guardrails |

<!-- review:begin alprostadil-tricuspid-valve-agenesis-known-use-rereview-result-2026-11-03 -->

> **重審結果（2026-11-03）**：**撤回**（證據等級 本頁未列等級（僅在預測清單）→撤回（已核准用途，不列新適應症等級））。tricuspid valve agenesis（三尖瓣閉鎖）是本頁預測清單中的預測（正文未展開），但它是已核准用途，不是新適應症：alprostadil 核准用於維持動脈導管開放的先天性心臟缺損新生兒，仿單列舉的缺損就包括三尖瓣閉鎖（tricuspid atresia）；台灣 2 張有效許可證的適應症原文同樣寫明「三尖瓣閉鎖」。依站方 2026-11-03 的已核准用途排除原則（任一國官方仿單或許可證核准的用途即視為已知用途，不列為老藥新用預測），撤回這筆預測；模型預測原文保留不改寫。依據：[US FDA label (DailyMed)：PROSTIN VR PEDIATRIC (ALPROSTADIL) INJECTION, SOLUTION [PHARMACIA & UPJOHN COMPANY LLC]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=930f8c02-46a8-4cff-a484-660468ab23c3)；[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json)。

<!-- review:end alprostadil-tricuspid-valve-agenesis-known-use-rereview-result-2026-11-03 -->

## 為什麼這個預測合理？

根據美國 FDA 核准的 Alprostadil 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Alprostadil（PGE1）為一種前列腺素，具有多種藥理作用，包括血管擴張及抑制血小板凝集。Alprostadil 與其受體結合，並經由調節腺苷酸環化酶而增加細胞內環單磷酸腺苷（cAMP）濃度，使海綿體小樑平滑肌鬆弛及海綿體動脈擴張，從而誘發勃起。」英文原文："Alprostadil (PGE1) is a prostaglandin with a wide variety of pharmacological actions including vasodilation and inhibition of platelet aggregation. Alprostadil induces erection by relaxation of trabecular smooth muscle and by dilation of cavernosal arteries by binding to its receptors and increasing intracellular cyclic adenosine monophosphate (cAMP) levels via modulation of adenylate cyclase."（[DailyMed: Caverject (alprostadil) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a295fc1e-d82c-4f44-bc2d-a552bf594c98)，版本日期 2024-05-13；查閱日期 2026-11-19）。依一般藥理學，Alprostadil（PGE1）活化 EP 受體並提高 cAMP，使動脈導管平滑肌鬆弛，讓導管維持開放。

主動脈畸形（如主動脈弓中斷、主動脈狹窄）常屬於「依賴動脈導管」的病變，體循環血流需靠導管維持。現行台灣仿單已涵蓋主動脈弓中斷與主動脈狹窄等先天性心臟缺損，因此這項預測與既有用途高度重疊，較像是把既有適應症的範圍以疾病名稱重新歸類，而非全新的療效方向。

文獻中也有實際案例：主動脈弓中斷（type B）新生兒使用 alprostadil 及 alprostadil alfadex 維持導管開放後接受一期修復，另有大血管轉位的治療回顧，說明術前維持導管通暢的角色。

## 臨床試驗證據

目前無相關臨床試驗登記

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [19080093](https://pubmed.ncbi.nlm.nih.gov/19080093/) | 2008 | 世代研究 | Zhonghua Yi Xue Za Zhi | 探討 alprostadil 與 ulinastatin 對先天性心臟病兒童體外循環後發炎反應與肺損傷的影響 |
| [41167776](https://pubmed.ncbi.nlm.nih.gov/41167776/) | 2025 | 世代研究 | Zhonghua Fu Chan Ke Za Zhi | 回顧 123 例複雜胎兒先天性心臟病的分娩方式與時機 |
| [42469655](https://pubmed.ncbi.nlm.nih.gov/42469655/) | 2026 | 世代研究 | BMC Pregnancy Childbirth | 複雜胎兒先天性心臟病的孕產期整合處置之初步回溯研究 |
| [15362549](https://pubmed.ncbi.nlm.nih.gov/15362549/) | 2004 | Review | Kyobu Geka | 大血管轉位的治療策略，說明以 alprostadil alfadex 維持動脈導管通暢可避免左心室功能惡化 |
| [6763200](https://pubmed.ncbi.nlm.nih.gov/6763200/) | 1982 | 病例系列 | Pharmacotherapy | 評估 alprostadil 用於嬰兒先天性心臟病，可擴張導管並增加肺血流 |
| [19068708](https://pubmed.ncbi.nlm.nih.gov/19068708/) | 2008 | 病例報告 | Kyobu Geka | 主動脈弓中斷 type B 新生兒，使用 alprostadil 維持導管後接受一期修復並存活 |
| [30184041](https://pubmed.ncbi.nlm.nih.gov/30184041/) | 2018 | 病例報告 | Braz J Cardiovasc Surg | 複雜主肺動脈窗手術前以 milrinone 與 alprostadil 降低肺高壓 |
| [20029353](https://pubmed.ncbi.nlm.nih.gov/20029353/) | 2009 | 動物研究 | Minerva Chirurgica | alprostadil 可減輕大鼠骨骼肌缺血再灌注損傷（與主動脈畸形關聯較間接） |

<!-- review:begin tw-lt-20261225-alprostadil-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Alprostadil 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT00733434](https://clinicaltrials.gov/study/NCT00733434) | The Use of Prostaglandin E1 in Head and Neck Microsurgery | Phase 4 | Unknown | 242 | National taiwan University Hospital | 2008-07 – 2010-07 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 1 筆，表上列出 1 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-alprostadil-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Alprostadil 的不重複許可證共 **12 張**：有效單方 7 張、有效複方 0 張、已註銷 5 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（7 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第042206號 | "生達"速暢注射劑５００微公絲/公撮（前列腺素Ｅ） | 注射劑 | 生達化學製藥股份有限公司 | 2028/04/27 | 用於先天性心臟缺損之新生兒緩解但非最終的治療，此療法可暫時維持動脈導管之開放至嬌正手術施行為止。（先天性心臟缺損包括肺閉症、肺狹窄、三尖瓣閉鎖、法祿氏四疊症、主動脈弓中斷、主動脈狹… |
| 衛署藥製字第042574號 | 前列地爾（前列腺素Ｅ１） | （粉） | 臺灣永光化學工業股份有限公司第二廠 | 2028/09/15 | 類前列腺素。 |
| 衛署藥輸字第017057號 | 普洛舒定ＶＲ小兒用５００微克／亳升 | 注射劑 | 輝瑞大藥廠股份有限公司 | 2029/02/14 | 用於先天性心臟缺損之新生兒緩解但非最終的治療，此療法可幾暫時維持動脈導管之開放至矯正手術施行為止，（先天性心臟缺損包括肺閉鎖，肺狹窄，三尖瓣閉鎖，法祿氏四疊症，主動脈弓中斷，主動脈… |
| 衛署藥輸字第018720號 | 保脈暢注射劑 | 凍晶注射劑 | 中化裕民健康事業股份有限公司 | 2028/07/26 | 動脈內或大靜脈內點滴注射：周邊動脈阻塞疾病症狀改善 靜脈內投與：血行再建術後之血流維持 |
| 衛署藥輸字第020936號 | 卡維傑特注射劑 | 凍晶注射劑 | 輝瑞大藥廠股份有限公司 | 2030/06/08 | 勃起機能障礙診斷及治療 |
| 衛部藥製字第060202號 | 愛博第凍晶注射劑 | 凍晶注射劑 | 東生華製藥股份有限公司 | 2028/11/20 | 一、動脈內或大靜脈內點滴注射：周邊動脈阻塞疾病症狀改善。二、靜脈內投與：血行再建術後之血流維持。 |
| 衛部藥輸字第027597號 | 亞普列腺素阿法環糊精 | 原料藥粉末 | 宣泓貿易有限公司 | 2029/02/12 | 末梢血管擴張劑 |

<details><summary><strong>已註銷</strong>（5 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第041317號</td><td>愛普錠注射劑５００微公絲/公撮</td><td>ALPROSTADIL (PGE1)</td><td>2003/09/24</td></tr><tr><td>衛署藥製字第055887號</td><td>普絡易注射液 5 微克/毫升</td><td>ALPROSTADIL (PGE1)</td><td>2023/07/27</td></tr><tr><td>衛署藥輸字第010041號</td><td>保脈暢注射劑</td><td>ALPROSTADIL (PGE1)</td><td>1984/12/31</td></tr><tr><td>衛署藥輸字第013401號</td><td>保脈暢注射劑</td><td>ALPROSTADIL ALPHA-CYCLODEXTRIN CLATHRATE</td><td>1991/09/19</td></tr><tr><td>衛署藥輸字第021317號</td><td>卡維傑特注射劑１０微克</td><td>ALPROSTADIL (PGE1)、ALPROSTADIL (PGE1)</td><td>2022/06/16</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

<!-- review:begin tw-lf-20261225-alprostadil-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Alprostadil 的資料共有 12 張許可證，其中現行有效 7 張、已註銷 5 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 凍晶注射劑 | 3 |
| 劑型 | 注射劑 | 2 |
| 劑型 | （粉） | 1 |
| 劑型 | 原料藥粉末 | 1 |
| 許可證持有藥商 | 輝瑞大藥廠股份有限公司 | 2 |
| 許可證持有藥商 | 生達化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 臺灣永光化學工業股份有限公司第二廠 | 1 |
| 許可證持有藥商 | 中化裕民健康事業股份有限公司 | 1 |
| 許可證持有藥商 | 東生華製藥股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 1 種 | 1 |
| 單複方 | 單方 | 7 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 7 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-alprostadil-1 -->

## 安全性考量

- **知識圖譜標示的禁忌疾病**：新生兒呼吸窘迫症候群、急性呼吸窘迫症候群、低血壓、血液凝固疾病、鐮刀型貧血、肺部疾病、多發性骨髓瘤、幽門狹窄、陰莖異常勃起、佩洛尼氏症、白血病、血小板增多症、真性紅血球增多症等（此為知識圖譜關聯，非仿單原文）。
- **文獻中的安全訊號**：長期輸注前列腺素 E1 的新生兒曾有胃出口阻塞（幽門肥厚性狹窄）與偽性巴特氏症候群的病例報告，使用時需留意。
- **藥物交互作用**：共查得 59 筆，其中中度等級包括 Canagliflozin、Dapagliflozin、Empagliflozin、Ertugliflozin、Lorcaserin、Sapropterin；其餘如 Morphine、Metformin、Omeprazole、Prednisone 等等級未明。

其餘警語與禁忌請參考原廠仿單。

## 結論與下一步

**決策：Proceed with Guardrails**

**理由：**
此預測與台灣現有仿單（主動脈弓中斷、主動脈狹窄等依賴導管的先天性心臟缺損）高度吻合，且有病例報告與臨床回顧支持，證據等級為 L3。但缺乏臨床試驗與 MOA 資料，且新生兒長期輸注有明確安全疑慮，故需設定防護條件。

**若要推進需要：**
- 補充 DrugBank 作用機轉資料
- 釐清「主動脈畸形」與現有仿單適應症的範圍差異，確認是否屬新適應症
- 建立新生兒輸注的監測計畫（呼吸暫停、血壓、胃出口阻塞、電解質）
- 以較高品質的比較性研究補強證據

**其他預測的備註：** 其餘預測（如先天性三尖瓣狹窄、三尖瓣發育不全等）僅有模型預測而無臨床證據，建議為 Hold；「心臟中隔缺損」為 Research Question（L4）；「三尖瓣脫垂」與「地方性甲狀腺腫」缺乏合理機轉，其分數來自 TxGNN 模型（深度學習），可能反映模型學到的相關疾病間相似性，而非生物學證據。

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-04 | 頁首證據等級 | 報告重生後已無此錯誤（2026-10-16：報告重生後頁首依新報告為 L3，此筆記的是舊版報告的重算；原為頁首等級依總覽表重算（原 L5→L1）） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-03 | tricuspid valve agenesis（三尖瓣閉鎖）：疑為已核准用途，標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [US FDA label (DailyMed)：PROSTIN VR PEDIATRIC (ALPROSTADIL) INJECTION, SOLUTION [PHARMACIA & UPJOHN COMPANY LLC]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=930f8c02-46a8-4cff-a484-660468ab23c3)；[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-03 | tricuspid valve agenesis（三尖瓣閉鎖）預測重審結果（已核准用途，撤回） | 重審：撤回，證據等級 本頁未列等級（僅在預測清單）→撤回（已核准用途，不列新適應症等級） | [US FDA label (DailyMed)：PROSTIN VR PEDIATRIC (ALPROSTADIL) INJECTION, SOLUTION [PHARMACIA & UPJOHN COMPANY LLC]](https://dailymed.nlm.nih.gov/dailymed/drugInfo.cfm?setid=930f8c02-46a8-4cff-a484-660468ab23c3)；[衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-03 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L3」改為「證據等級 L5」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Caverject (alprostadil) prescribing information, Pharmacia & Upjohn Company LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=a295fc1e-d82c-4f44-bc2d-a552bf594c98) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 7 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 1 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

