---
layout: default
title: Gemcitabine
parent: 僅模型預測 (L5)
nav_order: 123
evidence_level: L5
indication_count: 8
monitor_inn: "Gemcitabine"
predicted_indications: ["rectum mucinous adenocarcinoma", "colon mucinous adenocarcinoma", "villoglandular endometrial endometrioid adenocarcinoma", "endometrial mixed adenocarcinoma", "endometrial mucinous adenocarcinoma", "cervical mucinous adenocarcinoma", "gallbladder mucinous adenocarcinoma", "secretory uterine corpus endometrioid adenocarcinoma"]
last_modified_at: 2026-11-20
description: "Gemcitabine：預測新適應症為直腸黏液腺癌 (rectum mucinous adenocarcinoma)（證據等級 L5）。原適應症：1.非小細胞肺癌2.胰臟癌3.膀胱癌4.Gemcitabine與paclitaxel併用…"
---

# Gemcitabine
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

## Gemcitabine：核苷類似物抗代謝藥物 → 直腸黏液腺癌 (rectum mucinous adenocarcinoma)
{: .text-alpha }

## 一句話總結

Gemcitabine 是核苷類似物類的抗代謝型化療藥物，已在台灣上市。
TxGNN 模型預測它可能對**直腸黏液腺癌 (rectum mucinous adenocarcinoma)** 有效。
目前**沒有任何臨床試驗或文獻**直接支持這個方向，僅有模型預測。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 1.非小細胞肺癌2.胰臟癌3.膀胱癌4.Gemcitabine與paclitaxel併用，可使用於曾經使用過anthracycline之局部復發且無法手術切除或轉移性之乳癌患者。5.用於曾經使用含鉑類藥物(PLATINUM-BASED)治療後復發且間隔至少6個月之卵巢癌，作為第二線治療。膽道癌。; 抗癌藥。; 非小細胞肺癌、胰臟癌、膀胱癌。Gemcitabine與paclitaxel併用，可使用於曾經使用過anthracycline之局部復發且無法手術切除或轉移性之乳癌病患。用於曾經使用含鉑類藥物(platinum-based)治療後復發且間隔至少6個月之卵巢癌，作為第二線治療。膽道癌。; 非 |
| 預測新適應症 | 直腸黏液腺癌 (rectum mucinous adenocarcinoma) |
| TxGNN 預測分數 | 0.9977 |
| 證據等級 | L5 |
| 台灣上市 | 上市中（有效許可證 9 張／共 20 張） |
| 許可證數 | 20 張（有效單方 9／有效複方 0／已過期 1／已註銷 10） |
| 建議決策 | Hold |

## 為什麼這個預測合理？

根據美國 FDA 核准的 Gemcitabine 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Gemcitabine 可殺死正在進行 DNA 合成的細胞，並阻斷細胞通過 G1/S 期交界的進程。Gemcitabine 經核苷激酶代謝為二磷酸（dFdCDP）及三磷酸（dFdCTP）核苷。」英文原文："Gemcitabine kills cells undergoing DNA synthesis and blocks the progression of cells through the G1/S-phase boundary. Gemcitabine is metabolized by nucleoside kinases to diphosphate (dFdCDP) and triphosphate (dFdCTP) nucleosides."（[DailyMed: Avgemsi (gemcitabine) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e11eeff7-bcaf-4bf1-8da8-88138e01af84)，版本日期 2026-07-27；查閱日期 2026-11-19）。依藥物類別判斷，Gemcitabine 屬於核苷類似物抗代謝藥物。它進入細胞後可摻入 DNA 並抑制核糖核苷酸還原酶，因此能阻斷增生中細胞的 DNA 合成。

直腸黏液腺癌是增生活躍的腺癌，理論上可能受到這種 DNA 合成抑制作用影響。不過，目前沒有試驗或文獻證實這點。Gemcitabine 也不是大腸直腸癌的標準用藥。因此這個預測目前只能視為機轉上的假說，需要進一步驗證。

## 臨床試驗證據

目前無相關臨床試驗登記。

## 文獻證據

目前無相關文獻。

<!-- review:begin tw-lt-20261225-gemcitabine-1 -->

## 在台灣登記的臨床試驗

這張表列出 ClinicalTrials.gov 上以 Gemcitabine 為試驗介入、而且至少有一個試驗機構在台灣的介入性臨床試驗。它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，這張表回答的是本藥在台灣有沒有登記試驗。試驗名稱與試驗機構名照登錄原文，未翻譯。試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。

| 登錄號 | 試驗名稱 | 試驗階段 | 狀態 | 收案人數 | 台灣試驗機構 | 起訖 |
|------|------|------|------|------|------|------|
| [NCT02477826](https://clinicaltrials.gov/study/NCT02477826) | An Investigational Immuno-therapy Trial of Nivolumab, or Nivolumab Plus Ipilimumab, or Nivolumab Plus Platinum-doublet Chemotherapy, Compared to Plati… | Phase 3 | Completed | 2747 | Local Institution - 0139 · Local Institution - 0138 · Local Institution - 0140 等 2 家 | 2015-08-05 – 2024-10-25 |
| [NCT00087711](https://clinicaltrials.gov/study/NCT00087711) | A Randomized Phase 3 Trial of Pemetrexed and Cisplatin Versus Gemcitabine and Cisplatin in Patients With Locally Advanced or Metastatic Non Small Cell… | Phase 3 | Completed | 1713 | For additional information regarding investigative sites for this trial, contact 1-877-CTLILLY (1-877-285-4559, 1-317-615-4559) Monday-Friday from 9:00 AM to 5:00 PM Eastern Time (UTC/GMT - 5 hours, EST), or speak with your personal physician | 2004-07 – 2008-03 |
| [NCT07213804](https://clinicaltrials.gov/study/NCT07213804) | A Three-Part Phase 3 Study of Sofetabart Mipitecan in Participants With Platinum-Resistant (Part A) and Platinum-Sensitive (Parts B and C) Ovarian Can… | Phase 3 | Recruiting | 1630 | Chang Gung Memorial Hospital at Kaohsiung · China Medical University Hospital · Taichung Veterans General Hospital 等 5 家 | 2025-10-22 – 2031-08 |
| [NCT03036098](https://clinicaltrials.gov/study/NCT03036098) | Study of Nivolumab in Combination With Ipilimumab or Standard of Care Chemotherapy Compared to the Standard of Care Chemotherapy Alone in Treatment of… | Phase 3 | Completed | 1314 | Local Institution - 0156 · Local Institution - 0159 · Local Institution - 0158 等 2 家 | 2017-03-24 – 2026-10-20 |
| [NCT02486718](https://clinicaltrials.gov/study/NCT02486718) | Study to Assess Safety and Efficacy of Atezolizumab (MPDL3280A) Compared to Best Supportive Care Following Chemotherapy in Patients With Lung Cancer [… | Phase 3 | Completed | 1280 | Changhua Christian Hospital · Kaohsiung Medical University Hospital · Chang Gung Memorial Hospital Chiayi 等 6 家 | 2015-10-31 – 2026-08-26 |
| [NCT03682068](https://clinicaltrials.gov/study/NCT03682068) | Study of Durvalumab Given With Chemotherapy, Durvalumab in Combination With Tremelimumab Given With Chemotherapy, or Chemotherapy in Patients With Unr… | Phase 3 | Active Not Recruiting | 1246 | Research Site | 2018-09-27 – 2027-06-01 |
| [NCT02576574](https://clinicaltrials.gov/study/NCT02576574) | Avelumab in First-line NSCLC (JAVELIN Lung 100) | Phase 3 | Completed | 1214 | Kaohsiung Chang Gung Memorial Hospital · China Medical University Hospital · Taichung Veterans General Hospital 等 4 家 | 2015-10-29 – 2024-01-29 |
| [NCT02807636](https://clinicaltrials.gov/study/NCT02807636) | Study of Atezolizumab as Monotherapy and in Combination With Platinum-Based Chemotherapy in Participants With Untreated Locally Advanced or Metastatic… | Phase 3 | Completed | 1213 | Chang Gung Medical Foundation - Kaohsiung · China Medical University Hospital · Taichung Veterans General Hospital 等 3 家 | 2016-06-30 – 2024-02-12 |
| [NCT03164616](https://clinicaltrials.gov/study/NCT03164616) | Study of Durvalumab + Tremelimumab With Chemotherapy or Durvalumab With Chemotherapy or Chemotherapy Alone for Patients With Lung Cancer (POSEIDON). | Phase 3 | Active Not Recruiting | 1186 | Research Site | 2017-06-01 – 2027-11-15 |
| [NCT02993731](https://clinicaltrials.gov/study/NCT02993731) | A Study of Napabucasin Plus Nab-Paclitaxel With Gemcitabine in Adult Patients With Metastatic Pancreatic Adenocarcinoma | Phase 3 | Completed | 1134 | Kaohsiung Chang Gung Memorial Hospital · China Medical University Hospital · Taipei Veterans General Hospital 等 1 家 | 2016-12 – 2020-03 |
| [NCT02516241](https://clinicaltrials.gov/study/NCT02516241) | Study of MEDI4736 (Durvalumab) With or Without Tremelimumab Versus Standard of Care Chemotherapy in Urothelial Cancer | Phase 3 | Active Not Recruiting | 1126 | Research Site | 2015-11-02 – 2026-12-31 |
| [NCT02453282](https://clinicaltrials.gov/study/NCT02453282) | Phase III Open Label First Line Therapy Study of MEDI 4736 (Durvalumab) With or Without Tremelimumab Versus SOC in Non Small-Cell Lung Cancer (NSCLC) | Phase 3 | Active Not Recruiting | 1118 | Research Site | 2015-07-21 – 2026-12-31 |

來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），共 148 筆，表上列出 12 筆，依試驗階段與收案人數排序。查詢日期 2026-12-25。

<!-- review:end tw-lt-20261225-gemcitabine-1 -->

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Gemcitabine 的不重複許可證共 **20 張**：有效單方 9 張、有效複方 0 張、已過期 1 張（未註銷但有效日期早於資料集日期）、已註銷 10 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（9 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥製字第047872號 | 健仕注射液38毫克/毫升 | 注射劑 | 台灣東洋藥品工業股份有限公司 | 2031/03/06 | 1.非小細胞肺癌2.胰臟癌3.膀胱癌4.Gemcitabine與paclitaxel併用，可使用於曾經使用過anthracycline之局部復發且無法手術切除或轉移性之乳癌患者。5… |
| 衛署藥製字第048311號 | "台灣神隆" 健喜得平 | （粉） | 台灣神隆股份有限公司 | 2031/10/14 | 抗癌藥。 |
| 衛署藥輸字第025681號 | "卡比"健彌達靜脈凍晶注射劑 | 凍晶注射劑 | 台灣費森尤斯卡比股份有限公司 | 2027/04/24 | 非小細胞肺癌、胰臟癌、膀胱癌。Gemcitabine與paclitaxel併用，可使用於曾經使用過anthracycline之局部復發且無法手術切除或轉移性之乳癌病患。用於曾經使用… |
| 衛署藥輸字第025899號 | 健仕平"山德士"40毫克/毫升注射劑 | 注射劑 | 台灣山德士藥業股份有限公司 | 2028/03/18 | 非小細胞肺癌、胰臟癌、膀胱癌。GEMCITABINE與PACLITAXEL併用，可使用於曾經使用過ANTHRACYCLINE之局部復發且無法手術切除或轉移性之乳癌病患。用於曾經使用… |
| 衛部藥製字第058646號 | 安佑得凍晶注射劑 | 凍晶注射劑 | 南光化學製藥股份有限公司 | 2030/03/25 | 非小細胞肺癌、胰臟癌、膀胱癌。GEMCITABINE與PACLITAXEL併用，可使用於曾經使用過ANTHRACYCLINE之局部復發且無法手術切除或轉移性之乳癌病患。用於曾經使用… |
| 衛部藥製字第059784號 | "永信"健法凍晶注射劑 | 凍晶注射劑 | 永信藥品工業股份有限公司 | 2027/10/03 | 非小細胞肺癌、胰臟癌、膀胱癌。GEMCITABINE與PACLITAXEL併用，可使用於曾經使用過ANTHRACYCLINE之局部復發且無法手術切除或轉移性之乳癌病人。用於曾經使用… |
| 衛部藥製字第061175號 | "霖揚"吉西他濱凍晶注射劑200毫克 | 凍晶注射劑 | 霖揚生技製藥股份有限公司 | 2027/10/26 | 非小細胞肺癌、胰臟癌、膀胱癌。GEMCITABINE與PACLITAXEL併用，可使用於曾經使用過ANTHRACYCLINE之局部復發且無法手術切除或轉移性之乳癌病患。用於曾經使用… |
| 衛部藥輸字第026977號 | 健喜得平鹽酸鹽 | （粉） | 中大藥品股份有限公司 | 2031/10/28 | 抗癌藥。 |
| 衛部藥輸字第027468號 | 健特瑞凍晶注射劑 | 凍晶注射劑 | 凱沛爾藥品有限公司 | 2028/07/09 | 非小細胞肺癌、胰臟癌、膀胱癌。GEMCITABINE與PACLITAXEL併用，可使用於曾經使用過ANTHRACYCLINE之局部復發且無法手術切除或轉移性之乳癌病患。用於曾經使用… |

<details><summary><strong>已過期（未註銷但有效日期早於資料集日期 2026-12-22）</strong>（1 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>有效日期</th></tr></thead><tbody><tr><td>衛部藥輸字第028196號</td><td>鹽酸吉西他濱</td><td>Gemcitabine Hydrochloride</td><td>2026/11/10</td></tr></tbody></table></details>

<details><summary><strong>已註銷</strong>（10 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥製字第048080號</td><td>雙福全靜脈注射劑</td><td>GEMCITABINE HYDROCHLORIDE</td><td>2017/02/06</td></tr><tr><td>衛署藥製字第055548號</td><td>吉西他濱鹽酸鹽</td><td>Gemcitabine Hydrochloride</td><td>2023/06/30</td></tr><tr><td>衛署藥輸字第021841號</td><td>健擇注射劑</td><td>GEMCITABINE HYDROCHLORIDE、GEMCITABINE HYDROCHLORIDE</td><td>2011/03/28</td></tr><tr><td>衛署藥輸字第023298號</td><td>健擇注射劑</td><td>GEMCITABINE HYDROCHLORIDE、GEMCITABINE HYDROCHLORIDE</td><td>2024/10/17</td></tr><tr><td>衛署藥輸字第024846號</td><td>健彌達靜脈凍晶注射劑</td><td>GEMCITABINE HYDROCHLORIDE、GEMCITABINE HYDROCHLORIDE</td><td>2024/06/18</td></tr><tr><td>衛署藥輸字第025183號</td><td>健達必凍晶注射劑</td><td>GEMCITABINE HYDROCHLORIDE、GEMCITABINE HYDROCHLORIDE、GEMCITAB…</td><td>2022/06/30</td></tr><tr><td>衛署藥輸字第026065號</td><td>健米喜凍晶注射劑</td><td>GEMCITABINE HYDROCHLORIDE、GEMCITABINE HYDROCHLORIDE、GEMCITAB…</td><td>2019/04/15</td></tr><tr><td>衛部藥輸字第026627號</td><td>健達必注射劑</td><td>GEMCITABINE HYDROCHLORIDE、GEMCITABINE HYDROCHLORIDE</td><td>2022/09/12</td></tr><tr><td>衛部藥輸字第027106號</td><td>珍喜得平凍晶注射劑</td><td>GEMCITABINE HYDROCHLORIDE、GEMCITABINE HYDROCHLORIDE</td><td>2026/02/10</td></tr><tr><td>衛部藥輸字第027808號</td><td>健賽特平"泰和碩"注射劑</td><td>GEMCITABINE HYDROCHLORIDE</td><td>2021/10/12</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（核苷類似物抗代謝藥） |
| 骨髓抑制風險 | 中至高（本次資料未含毒性描述，依藥物類別判斷，常見嗜中性白血球、血小板減少與貧血） |
| 致吐性分級 | 低至中度 |
| 監測項目 | CBC（含分類）、肝腎功能 |
| 處置防護 | 需依細胞毒性藥物處置規範操作 |

詳細警語請參考原廠仿單。

<!-- review:begin tw-lf-20261225-gemcitabine-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Gemcitabine 的資料共有 20 張許可證，其中現行有效 9 張、已註銷 10 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 凍晶注射劑 | 5 |
| 劑型 | 注射劑 | 2 |
| 劑型 | （粉） | 2 |
| 許可證持有藥商 | 台灣東洋藥品工業股份有限公司 | 1 |
| 許可證持有藥商 | 台灣神隆股份有限公司 | 1 |
| 許可證持有藥商 | 台灣費森尤斯卡比股份有限公司 | 1 |
| 許可證持有藥商 | 台灣山德士藥業股份有限公司 | 1 |
| 許可證持有藥商 | 南光化學製藥股份有限公司 | 1 |
| 許可證持有藥商 | 其餘 4 種 | 4 |
| 單複方 | 單方 | 9 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 9 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-gemcitabine-1 -->

## 安全性考量

- **藥物交互作用**：資料庫共記錄 339 筆交互作用。其中較明確分級者包括 Naltrexone（中度）與 Levofloxacin（輕度）。Calcitriol、Doxycycline、Pantoprazole、Metformin、Morphine 等多筆交互作用的分級為未知。

其餘警語與禁忌資訊請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 這個預測只有模型分數（0.9977），沒有任何直接針對直腸黏液腺癌的臨床試驗或文獻，證據等級為 L5。
- Gemcitabine 並非大腸直腸癌的標準用藥，目前不足以支持推進。

**若要推進需要：**
- 系統性檢索直腸或大腸黏液腺癌使用 Gemcitabine 的文獻與臨床試驗
- 取得詳細的作用機轉資料，評估與黏液型腺癌生物特性的關聯
- 建立前臨床（細胞株或動物模型）證據，再考慮早期臨床試驗
- 規劃骨髓抑制與肝腎功能的監測方案

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測、證據等級與結論未改寫。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 「原本用於…包括轉移性大腸直腸癌」 | 報告重生後已無此錯誤（2026-10-15：新報告一句話總結為非小細胞肺癌、胰臟癌、膀胱癌與膽道癌，未再寫大腸直腸癌；原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 原適應症取自 bevacizumab 許可證 | 報告重生後已無此錯誤（2026-10-15：新報告「原適應症」列為 gemcitabine 許可證原文；原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 許可證表列 bevacizumab 製劑「艾法施注射液」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 預測理由「在轉移性大腸直腸癌中的療效已被證實」 | 報告重生後已無此錯誤（2026-10-15：新報告預測理由改以台灣已核准併用 paclitaxel 治療乳癌為依據，未再引用大腸直腸癌；原為加註） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 女性乳腺癌預測標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-10-03 | 女性乳腺癌預測重審結果 | 報告重生後已無此錯誤（2026-10-16：2026-10-15 重生的報告依已完成的第三期試驗評為 L1（重審時已註明達 L1 門檻），並寫明乳癌（併用 paclitaxel）已列入台灣核准適應症，重審意見兩點都已反映；原為重審：維持，證據等級 L2 不變（2026-10-16 修訂，前版保留於紀錄）） | [PubMed：Gemcitabine plus Paclitaxel versus Paclitaxel monotherapy in patients with metastatic breast cancer and prior anthracycline treatment（PMID 18711184）](https://pubmed.ncbi.nlm.nih.gov/18711184/)；[PubMed：Biomarker assessment of the CBCSG006 trial: a randomized phase III trial of cisplatin plus gemcitabine compared with paclitaxel plus gemcitabine as first-line therapy for patients with metastatic triple-negative breast cancer（PMID 29905759）](https://pubmed.ncbi.nlm.nih.gov/29905759/)；[PubMed：Addition of gemcitabine to paclitaxel, epirubicin, and cyclophosphamide adjuvant chemotherapy for women with early-stage breast cancer (tAnGo): final 10-year follow-up of an open-label, randomised, phase 3 trial（PMID 28479233）](https://pubmed.ncbi.nlm.nih.gov/28479233/)；[ClinicalTrials.gov：Paclitaxel With or Without Gemcitabine in Treating Women With Advanced Breast Cancer（NCT00006459）](https://clinicaltrials.gov/study/NCT00006459) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: Avgemsi (gemcitabine) prescribing information, Avyxa Pharma, LLC](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e11eeff7-bcaf-4bf1-8da8-88138e01af84) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 9 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-12-25 | 在台灣登記的臨床試驗 12 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選） | 新增附來源段落 | [ClinicalTrials.gov](https://clinicaltrials.gov/) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

