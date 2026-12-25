---
layout: default
title: Vinorelbine
parent: 中證據等級 (L3-L4)
nav_order: 301
evidence_level: L3
indication_count: 8
monitor_inn: "Vinorelbine"
predicted_indications: ["Ewing sarcoma", "fibromatosis, gingival", "fibroma of lung", "lung germ cell tumor", "pulmonary sulcus neoplasm", "hamartoma of lung", "lung benign neoplasm", "pulmonary blastoma"]
last_modified_at: 2026-11-20
description: "Vinorelbine：預測新適應症為尤文氏肉瘤 (Ewing sarcoma)（證據等級 L3）。原適應症：非小細胞肺癌，移轉性乳癌"
---

# Vinorelbine
{: .fs-9 }

證據等級: **L3** | 預測適應症: **8** 個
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

## Vinorelbine：長春花生物鹼類抗微管藥物 → 尤文氏肉瘤 (Ewing sarcoma)
{: .text-alpha }

## 一句話總結

Vinorelbine 是一種半合成長春花生物鹼，透過抑制微管組裝發揮抗腫瘤作用。
TxGNN 模型預測它可能對**尤文氏肉瘤 (Ewing sarcoma)** 有效，
目前有 **3 個臨床試驗**和 **6 篇文獻**與此方向相關，但多為混合腫瘤族群或機轉層級的證據。

## 快速總覽

| 項目 | 內容 |
|------|------|
| 原適應症 | 非小細胞肺癌，移轉性乳癌。; 1.非小細胞肺癌。2.轉移性乳癌。; 非小細胞肺癌、轉移性乳癌; 非小細胞肺癌，移轉性乳癌; 1.非小細胞肺癌  2.轉移性乳癌。; 非小細胞肺癌、移轉性乳癌。; 非小細胞肺癌，轉移性乳癌。 |
| 預測新適應症 | 尤文氏肉瘤 (Ewing sarcoma) |
| TxGNN 預測分數 | 1.0000 |
| 證據等級 | L3 |
| 台灣上市 | 上市中（有效許可證 7 張／共 10 張） |
| 許可證數 | 10 張（有效單方 7／有效複方 0／已註銷 3） |
| 建議決策 | Hold |

<!-- review:begin vinorelbine-ewing-level-rereview-result-2026-11-04 -->

> **重審結果（2026-11-04）**：**升級**（證據等級 L5→L3）。本頁引用的 Phase 2 試驗含尤文氏肉瘤分層：15 名病人接受 vinorelbine 加低劑量環磷醯胺，最佳整體反應率 13%（[PMID 22633624](https://pubmed.ncbi.nlm.nih.gov/22633624/)），屬 L3；沒有隨機對照試驗。依用戶 2026-11-04 決定（等級不符頁逐組重審），證據等級改為 L3，建議決策維持 Hold；原文與文獻保留不動。本頁證據等級已依重審結果更新，原值列在下方查核紀錄。依據：[TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/)；[PubMed：Phase II study of vinorelbine and continuous low doses cyclophosphamide in children and young adults with a relapsed or refractory malignant solid tumour（PMID 22633624）](https://pubmed.ncbi.nlm.nih.gov/22633624/)。

<!-- review:end vinorelbine-ewing-level-rereview-result-2026-11-04 -->

> 註：TxGNN 原始分數為 0.99999022，四捨五入至小數點後四位為 1.0000。

## 為什麼這個預測合理？

根據美國 FDA 核准的 Vinorelbine 仿單（Prescribing Information）「Mechanism of Action」段（非官方翻譯）：「Vinorelbine 為一種長春花生物鹼，可干擾微管組裝。一般認為 vinorelbine 的抗腫瘤活性主要源於其與微管蛋白（tubulin）交互作用，從而在分裂中期抑制有絲分裂。Vinorelbine 亦可能干擾：1) 胺基酸、環磷酸腺苷（cyclic AMP）及穀胱甘肽代謝，2) 鈣調蛋白依賴性 Ca++ 轉運 ATPase 活性，3) 細胞呼吸作用，以及 4) 核酸及脂質生物合成。」英文原文："Vinorelbine is a vinca alkaloid that interferes with microtubule assembly. The antitumor activity of vinorelbine is thought to be due primarily to inhibition of mitosis at metaphase through its interaction with tubulin. Vinorelbine may also interfere with: 1) amino acid, cyclic AMP and glutathione metabolism, 2) calmodulin-dependent Ca++-transport ATPase activity, 3) cellular respiration, and 4) nucleic acid and lipid biosynthesis."（[DailyMed: vinorelbine prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10a70995-e04d-4044-b1dc-c9aa27460397)，版本日期 2024-08-16；查閱日期 2026-11-19）。根據已知藥理，Vinorelbine 屬於長春花生物鹼，會結合微管蛋白、阻止微管組裝，造成細胞有絲分裂停滯並誘發凋亡，對快速增殖的腫瘤細胞特別有影響。

在尤文氏肉瘤方面，Vinorelbine 與低劑量環磷醯胺（節拍式或維持性療法）合併使用，已出現在復發或難治性肉瘤的研究中。2026 年的一篇系統性回顧即在討論此組合作為尤文氏肉瘤維持療法的理論基礎，並作為國際 INTER-EWING-1 試驗的依據。另有體外研究顯示，微管干擾藥物（含 vinorelbine）與 PLK1 抑制劑在尤文氏肉瘤細胞中有協同誘導凋亡的作用。

不過，現有證據多來自混合實體瘤或兒童難治性腫瘤的研究，並非專門針對尤文氏肉瘤的對照試驗，因此仍屬於合理但尚待驗證的推論。

## 臨床試驗證據

| 試驗編號 | 階段 | 狀態 | 人數 | 主要發現 |
|---------|------|------|------|---------|
| [NCT00003234](https://clinicaltrials.gov/study/NCT00003234) | Phase 2 | 完成 | 50 | 以 vinorelbine 治療兒童復發或難治性惡性腫瘤；族群為混合實體瘤，非僅尤文氏肉瘤 |
| [NCT00180947](https://clinicaltrials.gov/study/NCT00180947) | Phase 2 | 未知 | 210 | Vinorelbine 合併環磷醯胺用於難治或復發腫瘤，涵蓋橫紋肌肉瘤、尤文氏腫瘤、骨肉瘤、神經母細胞瘤等 |
| [NCT06451302](https://clinicaltrials.gov/study/NCT06451302) | 不適用 | 進行中（不招募） | 100 | 中國兒童尤文氏肉瘤風險分層治療的前瞻性世代研究；vinorelbine 所扮演角色不明確 |

## 文獻證據

| PMID | 年份 | 類型 | 期刊 | 主要發現 |
|------|-----|------|------|---------|
| [42561548](https://pubmed.ncbi.nlm.nih.gov/42561548/) | 2026 | 世代／回顧 | Cancer Treat Rev | 系統性回顧維持療法在尤文氏肉瘤的可行性，作為 vinorelbine 加低劑量環磷醯胺進入 INTER-EWING-1 試驗的理論基礎 |
| [22633624](https://pubmed.ncbi.nlm.nih.gov/22633624/) | 2012 | 世代（Phase 2） | Eur J Cancer | Vinorelbine 加持續低劑量環磷醯胺用於兒童與年輕成人復發或難治實體瘤，耐受性良好，橫紋肌肉瘤中療效較明確 |
| [12115359](https://pubmed.ncbi.nlm.nih.gov/12115359/) | 2002 | 世代 | Cancer | Vinorelbine 用於曾接受治療的晚期兒童肉瘤，於橫紋肌肉瘤中顯示活性 |
| [37637411](https://pubmed.ncbi.nlm.nih.gov/37637411/) | 2023 | 回顧 | Front Pharmacol | 軟組織肉瘤化療藥物回顧 |
| [26260582](https://pubmed.ncbi.nlm.nih.gov/26260582/) | 2016 | 體外研究 | Int J Cancer | PLK1 抑制劑與含 vinorelbine 的微管干擾藥物在尤文氏肉瘤細胞中協同誘導凋亡 |
| [36451163](https://pubmed.ncbi.nlm.nih.gov/36451163/) | 2022 | 病例報告 | BMC Urol | 腎臟骨外尤文氏肉瘤病例與文獻回顧，與 vinorelbine 療效關聯有限 |

## 台灣上市資訊

<!-- tfda-licenses:begin（程式產生，勿手改；scripts/regenerate_tfda_tables.py） -->

### 台灣許可證（依 TFDA 資料集自動產生）

依衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）（檔案日期 2026-12-22），主成分含 Vinorelbine 的不重複許可證共 **10 張**：有效單方 7 張、有效複方 0 張、已註銷 3 張。本表由程式依主成分比對產生，適應症為許可證原文（過長者截斷）。資料來源：[TFDA 開放資料](https://data.fda.gov.tw/data/opendata/export/36/json)。

**有效・單方（截至資料集日期 2026-12-22）**（7 張）

| 許可證字號 | 品名 | 劑型 | 申請商 | 有效日期 | 核准適應症 |
|------|------|------|------|------|------|
| 衛署藥輸字第022215號 | 溫諾平注射液１０公絲/公撮 | 注射劑 | 友華生技醫藥股份有限公司 | 2028/06/29 | 非小細胞肺癌，移轉性乳癌 |
| 衛署藥輸字第024268號 | 溫諾平30毫克軟膠囊 | 軟膠囊劑 | 友華生技醫藥股份有限公司 | 2030/07/21 | 1.非小細胞肺癌 2.轉移性乳癌。 |
| 衛署藥輸字第024269號 | 溫諾平20毫克軟膠囊 | 軟膠囊劑 | 友華生技醫藥股份有限公司 | 2030/07/21 | 1.非小細胞肺癌 2.轉移性乳癌。 |
| 衛署藥輸字第025489號 | 維諾拜注射液 | 注射劑 | 台灣費森尤斯卡比股份有限公司 | 2031/08/02 | 非小細胞肺癌、移轉性乳癌。 |
| 衛部藥製字第060608號 | 威若賓30毫克軟膠囊 | 軟膠囊劑 | 美時化學製藥股份有限公司 | 2030/12/30 | 1.非小細胞肺癌。2.轉移性乳癌。 |
| 衛部藥製字第060841號 | 威若賓20毫克軟膠囊 | 軟膠囊劑 | 美時化學製藥股份有限公司 | 2031/03/17 | 1.非小細胞肺癌。2.轉移性乳癌。 |
| 衛部藥製字第060849號 | 威若賓80毫克軟膠囊 | 軟膠囊劑 | 美時化學製藥股份有限公司 | 2031/04/29 | 非小細胞肺癌、轉移性乳癌 |

<details><summary><strong>已註銷</strong>（3 張，展開）</summary>
<table><thead><tr><th>許可證字號</th><th>品名</th><th>主成分</th><th>註銷日期</th></tr></thead><tbody><tr><td>衛署藥輸字第024472號</td><td>必諾賓濃縮注射液</td><td>VINORELBINE TARTRATE</td><td>2022/06/16</td></tr><tr><td>衛署藥輸字第025898號</td><td>畢諾彬"山德士"10毫克/毫升注射液</td><td>VINORELBINE TARTRATE</td><td>2020/09/01</td></tr><tr><td>衛部藥輸字第028046號</td><td>凡瑞賓注射劑</td><td>VINORELBINE TARTRATE</td><td>2025/08/25</td></tr></tbody></table></details>

<!-- tfda-licenses:end -->

<!-- TFDA_LICENSE_TABLE -->

## 細胞毒性

| 項目 | 內容 |
|------|------|
| 細胞毒性分類 | 傳統細胞毒性藥物（長春花生物鹼類，抗微管） |
| 骨髓抑制風險 | 高（嗜中性白血球低下為常見劑量限制毒性） |
| 致吐性分級 | 低至中度 |
| 監測項目 | CBC（含分類）、肝功能、注射部位反應 |
| 處置防護 | 需依細胞毒性藥物處置規範操作；注射劑外滲可造成組織刺激，須謹慎給藥 |

<!-- review:begin tw-lf-20261225-vinorelbine-1 -->

## 台灣許可證事實摘要

這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。Vinorelbine 的資料共有 10 張許可證，其中現行有效 7 張、已註銷 3 張。表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。

| 類別 | 項目（TFDA 原文） | 現行有效許可證數 |
|------|------|------|
| 劑型 | 軟膠囊劑 | 5 |
| 劑型 | 注射劑 | 2 |
| 許可證持有藥商 | 友華生技醫藥股份有限公司 | 3 |
| 許可證持有藥商 | 美時化學製藥股份有限公司 | 3 |
| 許可證持有藥商 | 台灣費森尤斯卡比股份有限公司 | 1 |
| 單複方 | 單方 | 7 |

資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，就現行有效的 7 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 2026-12-25。

<!-- review:end tw-lf-20261225-vinorelbine-1 -->

## 安全性考量

- **相關疾病警示**：現有資料顯示，下列情況與此藥存在禁忌或需審慎評估的關聯：肝衰竭、感染性疾病、腸阻塞（ileus、腸道阻塞）、間質性肺病／肺部疾病、白血球低下。
- **藥物交互作用**：共記錄 465 筆。較重要者包括與 Clarithromycin（Major）併用；中度交互作用包括 Aprepitant、Dexamethasone、Metronidazole、Eliglustat、Miconazole、Rolapitant、Rosuvastatin、Simvastatin、Tinidazole 等。

其餘警語與禁忌症請參考原廠仿單。

## 結論與下一步

**決策：Hold**

**理由：**
- 目前所列試驗與文獻均未直接以尤文氏肉瘤為對象驗證 vinorelbine 的療效（多為混合實體瘤族群、機轉或體外研究），依規則證據等級僅能判定為 L5。
- 雖然 vinorelbine 加低劑量環磷醯胺的方案在肉瘤領域有合理性，仍需更直接的證據才能推進。

**若要推進需要：**
- 取得 INTER-EWING-1 等尤文氏肉瘤專屬試驗的結果，確認維持療法的療效與安全性
- 補充詳細的作用機轉資料
- 針對兒童與年輕族群的劑量、骨髓抑制與感染風險監測計畫
- 評估口服劑型（軟膠囊）與注射劑型在節拍式給藥情境下的適用性

<!-- review:begin log -->

## 查核紀錄

以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；更正只限基本藥理事實，模型預測原文未改寫；證據等級與決策只依重審結果（降級、升級或撤回）更新，原值列在下表。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。

| 查核日期 | 項目 | 處理 | 依據 |
|---------|------|------|------|
| 2026-10-03 | 快速總覽「許可證數：19 張」 | 已由程式化許可證表取代（原為更正） | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36，檔案 36_5.json，2026-09-29）](https://data.fda.gov.tw/data/opendata/export/36/json) |
| 2026-11-04 | 主預測證據等級與研究設計不符，標記待重審 | 標記待重審 → 已重審（見下列重審結果） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-04 | 尤文氏肉瘤 (Ewing sarcoma)（主預測）證據等級重審結果 | 重審：升級，證據等級 L5→L3；證據等級：原「證據等級／L5」→「證據等級／L3」 | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/)；[PubMed：Phase II study of vinorelbine and continuous low doses cyclophosphamide in children and young adults with a relapsed or refractory malignant solid tumour（PMID 22633624）](https://pubmed.ncbi.nlm.nih.gov/22633624/) |
| 2026-11-04 | 頁首證據等級 | 頁首等級依總覽表重算（原 L5→L3） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-04 | 頁面描述（description）的證據等級 | 頁面描述（description）的「證據等級 L5」改為「證據等級 L3」（依頁首等級；其他文字未改，原文留在紀錄） | [TwTxGNN 研究方法：證據等級判定](https://twtxgnn.yao.care/methodology/) |
| 2026-11-19 | 「目前缺乏詳細的作用機轉資料」改為美國仿單節錄 | 「缺乏作用機轉資料」句改為附出處的節錄 | [DailyMed: vinorelbine prescribing information, Sagent Pharmaceuticals](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=10a70995-e04d-4044-b1dc-c9aa27460397) |
| 2026-12-25 | 台灣許可證事實摘要（就現行有效的 7 張許可證統計） | 新增附來源段落 | [衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）](https://data.fda.gov.tw/data/opendata/export/36/json) |

<!-- review:end log -->

## 免責聲明

本內容僅供研究參考，不構成醫療建議。
所有老藥新用預測結果需經過臨床驗證才能應用。

---

