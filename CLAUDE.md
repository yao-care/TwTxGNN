# TwTxGNN - Claude CLI 使用指引

本文件用於引導 Claude CLI 自動化執行台灣健保藥品老藥新用預測實驗。

- **GitHub**: https://github.com/yao-care/TwTxGNN
- **網站**: https://twtxgnn.yao.care/

## 專案概述

使用 TxGNN 知識圖譜對台灣健保藥品進行 drug repurposing（老藥新用）預測。

| 方法 | 速度 | 精準度 | 環境需求 |
|------|------|--------|----------|
| 知識圖譜方法 | 快（幾秒） | 較低 | uv（無特殊需求） |
| 深度學習方法 | 慢（數小時） | 較高 | Conda + PyTorch + DGL |

---

## Claude CLI 自動化流程

當使用者要求重現實驗結果時，請依序執行以下步驟：

### 步驟 1：檢查並下載資料

先檢查資料是否存在，若不存在則下載：

```bash
# 建立目錄
mkdir -p data/raw

# 下載 TxGNN 資料（前景執行，確保完成）
[ ! -f data/node.csv ] && curl -L -o data/node.csv "https://dataverse.harvard.edu/api/access/datafile/7144482"
[ ! -f data/kg.csv ] && curl -L -o data/kg.csv "https://dataverse.harvard.edu/api/access/datafile/7144484"

# 下載 FDA 資料（若 JSON 和 ZIP 都不存在）
[ ! -f data/raw/tw_fda_drugs.json ] && [ -z "$(ls data/raw/*.zip 2>/dev/null)" ] && \
  curl -L -o data/raw/fda_36.zip "https://data.fda.gov.tw/data/opendata/export/36/json"

# 驗證下載
ls data/node.csv data/kg.csv
ls data/raw/*.zip 2>/dev/null || ls data/raw/tw_fda_drugs.json
```

### 步驟 2：安裝依賴

```bash
uv sync
```

### 步驟 3：處理 FDA 資料

將下載的 FDA ZIP 檔案解壓縮並轉換為 JSON：

```bash
uv run python scripts/process_fda_data.py

# 驗證
ls data/raw/tw_fda_drugs.json
```

這會產生 `data/raw/tw_fda_drugs.json`。

### 步驟 4：準備詞彙表資料

從 TxGNN 資料提取知識圖譜方法所需的詞彙表：

```bash
uv run python scripts/prepare_external_data.py

# 驗證
ls data/external/drugbank_vocab.csv data/external/disease_vocab.csv data/external/drug_disease_relations.csv
```

這會產生：
- `data/external/drugbank_vocab.csv`
- `data/external/disease_vocab.csv`
- `data/external/drug_disease_relations.csv`

### 步驟 5：執行知識圖譜方法

```bash
uv run python scripts/run_kg_prediction.py

# 驗證
ls data/processed/repurposing_candidates.csv.gz
```

**結果檔案**：`data/processed/repurposing_candidates.csv.gz`

輸出的候選數、涉及藥物數、潛在新適應症數用這行查（2026-11-05 起不在這裡寫死數字；現行 Release 的值見 `docs/_data/prediction_stats.json` 的 kg_candidates、kg_drugs、kg_diseases）：

```bash
python3 -c "import pandas as pd;c=pd.read_csv('data/processed/repurposing_candidates.csv.gz');print(len(c),c['藥物成分'].nunique(),c['潛在新適應症'].nunique())"
```

---

### 步驟 6（選用）：深度學習方法

深度學習方法需要額外環境設定，請告知使用者：

1. 需要手動下載模型檔案：[GitHub Release data-20261016](https://github.com/yao-care/TwTxGNN/releases/tag/data-20261016)（TwTxGNN-model_ckpt.tar.gz.part-*，`cat … | tar xzf -`；原 Google Drive 連結 2026-12 起要登入）
2. 需要設定 Conda 環境（Python 3.11 + PyTorch + DGL）
3. 執行時間較長（數小時）且需要 16GB+ RAM

詳細步驟請參考 README.md「步驟 6、7」。

### 步驟 7：整合 KG 和 DL 預測結果

當 KG 和 DL 預測都完成後，執行整合腳本：

```bash
uv run python scripts/integrate_predictions.py --dl-threshold 0.9

# 驗證
ls data/processed/integrated_predictions.csv.gz data/processed/integration_stats.json
```

**結果檔案**：
- `data/processed/integrated_predictions.csv.gz` - 整合後的預測結果（gzip 壓縮的 CSV；`scripts/integrate_predictions.py` 的 OUTPUT_FILE）
- `data/processed/integration_stats.json` - 統計摘要

**整合統計（2026-03-04）**：下面兩張表是 2026-03-04 執行 `integrate_predictions.py --dl-threshold 0.9` 時的 `integration_stats.json`（commit e4dd734e5 記下），數字照當時紀錄、不更新；之後整合方式改過（現行 Release 的 integration_stats.json 也收 DL 分數低於 0.9 的配對，by_confidence 有 low、medium），現行 Release 的值用這行查（先還原本站 Release 的 data/）：

```bash
python3 -c "import json;print(json.load(open('data/processed/integration_stats.json')))"
```

| 指標 | 數值 |
|------|------|
| 總預測數 | 3,452,680 |
| 唯一藥物 | 1,484 |
| 唯一適應症 | 10,497 |
| 台灣藥品許可證 | 17,842 |

**信心度分布**：

| 信心度 | 來源 | 筆數 | 說明 |
|--------|------|------|------|
| very_high | KG + DL | 87,401 | 兩種方法都支持，DL score ≥ 0.9 |
| high | DL only | 3,310,352 | 僅 DL 支持，score ≥ 0.9 |
| medium | KG only | 54,927 | 僅 KG 支持 |

---

## 常用命令

```bash
# 執行所有測試
uv run pytest tests/ -v

# 處理 FDA 資料
uv run python scripts/process_fda_data.py

# 準備詞彙表資料
uv run python scripts/prepare_external_data.py

# 執行知識圖譜方法
uv run python scripts/run_kg_prediction.py

# 執行深度學習方法（需 conda 環境）
conda activate txgnn
python scripts/run_txgnn_prediction.py

# 整合 KG 和 DL 預測結果
uv run python scripts/integrate_predictions.py --dl-threshold 0.9

# 執行藥品映射發現（提高映射率）
RXNORM_MAX_QUERIES=10000 uv run python scripts/build_rxnorm_synonyms.py
PUBCHEM_MAX_QUERIES=10000 uv run python scripts/build_pubchem_mapping.py
CHEMBL_MAX_QUERIES=10000 uv run python scripts/build_chembl_mapping.py
```

## 藥品映射發現 SOP

當需要提高藥品映射率時，請參考 [映射發現 SOP](docs/sop/mapping-discovery.md)。

**快速流程**：
1. 執行 API 查詢（RxNorm/PubChem/ChEMBL）
2. 驗證映射目標存在於 DrugBank
3. 整合到 `src/twtxgnn/mapping/drugbank_mapper.py` 的 `synonym_map`
4. 重跑 `run_kg_prediction.py` 驗證改善

## 首頁圖表資料維護

當需要更新首頁 D3 圖表資料時，請參考 [圖表資料維護 SOP](docs/sop/chart-data-maintenance.md)。

### 關鍵檔案

| 檔案 | 用途 |
|------|------|
| `docs/_data/drug_stats.json` | D3 圖表資料來源 |
| `docs/_includes/d3-charts.html` | D3 圖表程式碼 |

### 快速更新 NCT 數量

當藥物頁面更新後，需重新計算臨床試驗數量：

```python
import json, re
from pathlib import Path

with open('docs/_data/drug_stats.json') as f:
    stats = json.load(f)

for drug in stats['all_drugs']:
    md = Path(f"docs/_drugs/{drug['slug']}.md")
    if md.exists():
        drug['nct_count'] = len(set(re.findall(r'NCT\d+', md.read_text())))

with open('docs/_data/drug_stats.json', 'w') as f:
    json.dump(stats, f, indent=2, ensure_ascii=False)
```

## 專案結構

```
TwTxGNN/
├── README.md                    # 完整說明文件
├── CLAUDE.md                    # 本文件
├── pyproject.toml               # Python 套件設定
│
├── data/                        # 資料目錄（需下載）
│   ├── node.csv                 # TxGNN 節點資料
│   ├── kg.csv                   # TxGNN 知識圖譜
│   ├── edges.csv                # TxGNN 邊資料（深度學習用）
│   ├── raw/
│   │   └── tw_fda_drugs.json    # 台灣 FDA 藥品資料
│   ├── external/                # 由 prepare_external_data.py 產生
│   │   ├── drugbank_vocab.csv
│   │   ├── disease_vocab.csv
│   │   └── drug_disease_relations.csv
│   └── processed/               # 預測結果
│       ├── repurposing_candidates.csv  # 知識圖譜方法結果
│       └── txgnn_dl_predictions.csv    # 深度學習方法結果
│
├── docs/                        # Jekyll 文件網站
│
├── scripts/                     # 執行腳本
│   ├── process_fda_data.py      # 處理 FDA 資料
│   ├── prepare_external_data.py # 準備詞彙表資料
│   ├── run_kg_prediction.py     # 執行知識圖譜方法
│   └── run_txgnn_prediction.py  # 執行深度學習方法
│
├── src/twtxgnn/                 # 核心程式碼
└── tests/                       # 測試程式
```

## 資料流程

```
FDA ZIP 檔案 (手動下載)         TxGNN 資料 (node.csv, kg.csv)
        ↓                               ↓
   process_fda_data.py           prepare_external_data.py
        ↓                               ↓
   tw_fda_drugs.json             data/external/ (詞彙表)
        ↓                               ↓
        └───────────────────────────────┘
                        ↓
               run_kg_prediction.py
                        ↓
           repurposing_candidates.csv.gz
```

## 疑難排解

### 找不到 tw_fda_drugs.json
1. 先手動下載 FDA ZIP 檔案到 `data/raw/` 目錄：
   https://data.fda.gov.tw/data/opendata/export/36/json
2. 執行 `uv run python scripts/process_fda_data.py` 處理 ZIP 檔案

### 找不到 drugbank_vocab.csv 等檔案
執行 `uv run python scripts/prepare_external_data.py` 產生詞彙表。

### 找不到 node.csv / kg.csv
請先下載 TxGNN 資料：
- node.csv: https://dataverse.harvard.edu/api/access/datafile/7144482
- kg.csv: https://dataverse.harvard.edu/api/access/datafile/7144484

### 測試失敗
確認已執行 `uv sync` 安裝依賴。

## 藥品覆蓋率改善

提升台灣 FDA 藥品成分到 DrugBank 的映射成功率，以增加老藥新用候選數量。

### 改善歷程

| 日期 | 改善方向 | 映射成功率 | 成功映射成分 | DrugBank 藥物 |
|------|----------|-----------|-------------|--------------|
| 2026-03-02 | 基準線 | 46.4% | 1,632 | 1,392 |
| 2026-03-02 | 方向 1：擴充同義詞映射 | 49.3% | 1,731 (+99) | 1,411 (+19) |
| 2026-03-03 | 方向 3：RxNorm API 橋接 | 51.0% | 1,791 (+60) | 1,434 (+23) |

### 三個改善方向

#### 方向 1：擴充同義詞映射 ✅

手動新增常見藥物名稱變體到 `synonym_map`：
- 維生素變體（THIAMINE → VITAMIN B1）
- 鹽類/水合物後綴（MONOHYDRATE、DIHYDRATE 等）
- 藥典標準後綴（USP、BP、JP、EP）

#### 方向 2：分析未映射成分 ✅

執行分析腳本找出改善潛力：
```bash
uv run python scripts/analyze_unmapped_ingredients.py
```

產出：
- `data/processed/unmapped_ingredients.csv` - 未映射成分清單
- `data/processed/potential_mappings.csv` - 潛在可映射清單

#### 方向 3：RxNorm API 橋接 ✅

使用 RxNorm API 自動發現同義詞：
```bash
uv run python scripts/build_rxnorm_synonyms.py
```

產出：
- `data/external/rxnorm_cache.json` - API 查詢快取
- `data/processed/rxnorm_mappings.json` - 新發現的映射

### 未映射成分分析

剩餘 1,723 個未映射成分，主要類型：

| 類型 | 數量 | 說明 |
|------|------|------|
| 中草藥/植物萃取物 | 159 | EXTRACT、RADIX、HERBA 等，DrugBank 不收錄 |
| 疫苗/生物製劑 | ~50 | TOXOID、ANTIGEN、VACCINE 等 |
| 賦形劑/輔料 | ~100 | POWDER、OIL、WATER 等 |

這些成分在 DrugBank 中不存在，無法透過同義詞映射解決。

### 相關檔案

- `src/twtxgnn/mapping/drugbank_mapper.py` - 主要映射邏輯與 synonym_map
- `src/twtxgnn/mapping/rxnorm_bridge.py` - RxNorm API 橋接模組
- `scripts/analyze_unmapped_ingredients.py` - 未映射成分分析
- `scripts/build_rxnorm_synonyms.py` - RxNorm 同義詞發現

---

## 藥物交互作用 (DDI) 資料維護

專案使用兩個公開 DDI 資料來源，**建議每季更新一次**：

### 資料來源

| 來源 | 網址 | 涵蓋範圍 |
|------|------|----------|
| DDInter | https://ddinter2.scbdd.com | 網站統計 302,516 DDI、2,310 藥物（DDInter 2.0 網站自己的數字）；本站用的下載檔 `ddinter_code_*.csv` 的列數、配對數、藥名數見下方查詢指令 |
| Guide to PHARMACOLOGY | https://www.guidetopharmacology.org/download.jsp | 核准藥物的藥物–標靶資料（不是 DDI） |

### 更新 DDI 資料

```bash
# 建立目錄
mkdir -p data/external/ddi/ddinter
mkdir -p data/external/ddi/pharmacology

# 下載 Guide to PHARMACOLOGY（直接下載）
curl -L -o data/external/ddi/pharmacology/approved_drug_detailed_interactions.csv \
  "https://www.guidetopharmacology.org/DATA/approved_drug_detailed_interactions.csv"

# DDInter 需從網站手動下載：
# 1. 訪問 https://ddinter2.scbdd.com/download/（1.0 的 ddinter.scbdd.com/download/ 提供同一組檔案）
# 2. 下載 8 個 ddinter_downloads_code_{A,B,D,H,L,P,R,V}.csv
# 3. 改名為 ddinter_code_{A,...}.csv，放置到 data/external/ddi/ddinter/
```

### 資料檔案結構

```
data/external/ddi/
├── ddinter/                    # DDInter 下載檔
│   └── ddinter_code_*.csv      # DDI 資料集（8 檔，依 ATC 分類）
└── pharmacology/               # Guide to PHARMACOLOGY 資料
    └── approved_drug_detailed_interactions.csv  # 核准藥物的藥物–標靶資料
```

### 上次更新時間

- DDInter 下載檔: 2026-02-08（8 個 `ddinter_code_*.csv`，每檔第一行是標題列）。1.0 與 2.0 下載頁提供的是同一組檔案（2026-11-05 比對位元組一致），檔案本身不標版本，所以不寫版本號
- Guide to PHARMACOLOGY: 檔案第一行是版本註記（版本與發布日），第二行是標題列；2026-11-05 經 replace-gtopdb.yml 換進 Release（哪一版見 site_data 的 gtopdb_release），藥物報告尚未用新版重產
- 現在的筆數、版本（2026-11-05 起不在這裡寫死）記在 `.github/ddi-versions.json` 的 site_data，網站頁面經 `scripts/sync_ddi_sources.py` 讀同一份；查目前記的值：

  ```bash
  python3 -c "import json;sd=json.load(open('.github/ddi-versions.json'))['site_data'];print({k:v for k,v in sd.items() if not k.endswith(('note','files'))})"
  ```

  要從資料檔重算，照 site_data.note 裡每個欄位的指令跑（先還原本站 Release 的 data/）。

> **提醒**：DDI 資料會定期更新，建議每季檢查是否有新版本。

---

## SMART on FHIR 整合維護

### 功能概述

TwTxGNN 提供 SMART on FHIR 整合，包含：

1. **SMART App**：從 EHR 讀取病患用藥，查詢老藥新用候選
2. **FHIR API**：將預測結果以 FHIR 格式提供

### 檔案結構

```
docs/
├── smart/
│   ├── index.md          # 說明頁面
│   ├── launch.html       # OAuth 啟動端點
│   ├── app.html          # 主應用程式
│   └── standalone.html   # 獨立測試模式
├── fhir/
│   ├── metadata          # CapabilityStatement
│   ├── MedicationKnowledge/   # 藥物資源 (189 個)
│   ├── ClinicalUseDefinition/ # 預測適應症 (1267 個)
│   └── Bundle/
│       └── all-predictions.json
└── assets/js/
    ├── smart-app.js          # SMART App 主邏輯
    └── smart-fhir-mapper.js  # 藥物名稱映射
```

### 常用命令

```bash
# 重新生成 FHIR 資源（當 search-index.json 更新後）
uv run python scripts/generate_fhir_resources.py

# 驗證 FHIR 資源數量
ls docs/fhir/MedicationKnowledge/ | wc -l
ls docs/fhir/ClinicalUseDefinition/ | wc -l
```

### 測試 SMART App

1. 前往 [SMART Launcher](https://launch.smarthealthit.org/)
2. 設定：
   - Launch Type: Provider EHR Launch
   - FHIR Version: R4
   - App Launch URL: `https://twtxgnn.yao.care/smart/launch.html`
3. 選擇測試病患並啟動

### 獨立測試模式

不需 EHR 即可測試：`https://twtxgnn.yao.care/smart/standalone.html`

### SMART App 技術規格

| 項目 | 值 |
|------|------|
| FHIR 版本 | R4 |
| Client ID | `twtxgnn-smart-app` |
| 授權方式 | OAuth 2.0 with PKCE |
| 請求權限 | `launch`, `patient/Patient.read`, `patient/MedicationRequest.read`, `patient/MedicationStatement.read`, `openid`, `fhirUser` |

### 藥物映射流程

```
EHR MedicationRequest
    │
    ├─ 提取 RxCUI (RxNorm 代碼)
    │
    ├─ RxNorm API 查詢成分名
    │   GET https://rxnav.nlm.nih.gov/REST/rxcui/{rxcui}/related.json?tty=IN
    │
    ├─ 名稱正規化（移除鹽類後綴、同義詞對照）
    │
    └─ Fuse.js 模糊比對 search-index.json
```

### 疑難排解

#### SMART App 無法啟動

1. 確認從 EHR 系統或 SMART Launcher 啟動
2. 檢查瀏覽器 console 是否有 CORS 錯誤
3. 確認 `search-index.json` 可正常載入

#### 藥物映射失敗

1. 確認藥物名稱為英文
2. 檢查 RxNorm API 是否可用
3. 嘗試在獨立測試模式手動輸入藥物名稱測試

#### FHIR 資源過期

當 `search-index.json` 更新後，需重新生成 FHIR 資源：

```bash
uv run python scripts/generate_fhir_resources.py
```

---

## 健康新聞監測系統維護

### 系統架構

```
synonyms.json (手動維護)     search-index.json (藥物資料庫)
         │                            │
         └────────────┬───────────────┘
                      ▼
       generate_news_keywords.py
       (產生只有藥物連結的關鍵字)
                      │
                      ▼
              keywords.json (自動產生，勿手動編輯)
                      │
                      ▼
              process_news.py
              (匹配新聞、產生頁面)
                      │
                      ▼
        matched_news.json + docs/_news/*.md
```

### 重要原則

1. **`keywords.json` 是自動產生的**，不要手動編輯
2. **只有在資料庫中有相關藥物的關鍵字才會被納入**
3. **在源頭過濾，而非下游補救**

### 維護操作對照表

| 需求 | 編輯檔案 | 執行指令 |
|------|----------|----------|
| 新增疾病中文同義詞 | `data/news/synonyms.json` | `uv run python scripts/generate_news_keywords.py` |
| 新增通用關鍵字模式 | `scripts/generate_news_keywords.py` | `uv run python scripts/generate_news_keywords.py` |
| 新增新聞來源 | `scripts/fetchers/` | 新增 fetcher 腳本 |
| 手動更新新聞 | - | `uv run python scripts/fetchers/google_rss.py && uv run python scripts/process_news.py` |

### 新增疾病同義詞

編輯 `data/news/synonyms.json`：

```json
{
  "indication_synonyms": {
    "diabetes mellitus": ["糖尿病", "血糖高", "糖尿"],
    "hypertension": ["高血壓", "血壓高"],
    // ... 新增其他同義詞
  }
}
```

然後執行：

```bash
uv run python scripts/generate_news_keywords.py
cp data/news/keywords.json docs/data/keywords.json
```

**注意**：如果 `search-index.json` 中沒有藥物預測該適應症，該同義詞不會被納入 `keywords.json`。

### 新增通用關鍵字模式

若需要將多個預測適應症歸類到同一個通用關鍵字（如「癌症」對應所有 cancer/carcinoma/tumor），編輯 `scripts/generate_news_keywords.py` 中的 `GENERIC_KEYWORD_PATTERNS`：

```python
GENERIC_KEYWORD_PATTERNS = {
    "_generic_cancer": [
        "cancer", "carcinoma", "tumor", "tumour", "neoplasm", "malignant",
        "leukemia", "lymphoma", "melanoma", "sarcoma", "myeloma"
    ],
    # ... 新增其他模式
}
```

### 排程工作流程

新聞監測由 GitHub Actions 每小時自動執行：

- 工作流程：`.github/workflows/news-monitor.yml`
- 執行時間：每小時整點
- 注意：排程推送不會自動觸發 Jekyll 部署，需手動執行 `gh workflow run "Deploy Jekyll to GitHub Pages"`

### 疑難排解

#### 新聞匹配到但沒有藥物連結

1. 檢查 `synonyms.json` 中是否有該疾病的同義詞
2. 檢查 `search-index.json` 中是否有藥物預測該適應症
3. 若資料庫中無相關藥物，該新聞會被自動過濾

#### 新聞頁面未更新

排程工作流程使用 GITHUB_TOKEN 推送，不會觸發 Jekyll 部署：

```bash
# 手動觸發部署
gh workflow run "Deploy Jekyll to GitHub Pages"
```

---

## Jekyll 文件撰寫規範

產生 `docs/` 目錄下的 Jekyll 內容時，**必須遵守以下規則**：

### 必須使用
- **標準 Markdown 語法**：表格、粗體、連結、標題等
- **內嵌 HTML/CSS**：需要自訂樣式時，使用完整的 `<style>` 區塊
- **Jekyll Liquid 語法**：`{{ '/path/' | relative_url }}` 等

### 禁止使用
- **Kramdown 特有屬性語法**：`{: .class-name }`, `{: .text-green-300 }` 等
- **主題特定的 CSS 類別**：除非已驗證可正常運作
- **未經測試的複雜格式**

### 原因
Kramdown 屬性語法在某些情況下不會被正確處理，會直接顯示為原始文字（如 `{: .note-title }`），造成頁面呈現異常。

### 範例

**錯誤做法：**
```markdown
這是重點內容
{: .text-green-300 .fw-500 }
```

**正確做法：**
```markdown
**這是重點內容**
```

或使用內嵌 HTML：
```html
<span style="color: green; font-weight: 500;">這是重點內容</span>
```

---

## 任務完成品質關卡

**每當完成任務並說「完成」時，必須先執行以下檢查，全部通過才能回報完成。**

### 任務開始時

接到新任務時，先建立本次檢查清單：

```
## 本次任務檢查清單

- 任務目標：[描述]
- 預計修改檔案：
  - [ ] 檔案1
  - [ ] 檔案2
- 預計新增內容：
  - [ ] 內容1
  - [ ] 內容2
- 適用的條件式檢查：[列出]
- 是否涉及 docs/ 目錄：是/否
- 是否為 YMYL 內容：是（本專案涉及藥物/健康）
```

---

### 1. 連結檢查

- [ ] 所有新增/修改的內部連結正常，無 404
- [ ] 所有新增/修改的外部連結正常
- [ ] 無死連結或斷裂連結

---

### 2. 內容更新確認

- [ ] 列出本次預計修改的所有檔案
- [ ] 逐一確認每個檔案都已正確更新
- [ ] 修改內容與任務要求一致
- [ ] 所有表格正常渲染（HTML/Markdown 表格有邊框、對齊正確）
- [ ] D3.js 圖表呈現正常（若頁面有使用）
- [ ] 無遺漏項目

---

### 3. Git 狀態檢查

- [ ] 所有變更已 commit
- [ ] commit message 清楚描述本次變更
- [ ] 已 push 到 Github（除非另有指示）
- [ ] 遠端分支已更新

---

### 4. SOP 完成度檢查

- [ ] 回顧原始任務需求
- [ ] 原訂 SOP 每個步驟都已執行
- [ ] 無遺漏的待辦項目
- [ ] 無「之後再處理」的項目

---

### 5. YMYL 檢查（本專案必檢）

本專案涉及藥物/健康內容，屬於 YMYL（Your Money Your Life）類型：

- [ ] 內容標註「僅供研究參考，不構成醫療建議」
- [ ] 預測結果需標註「需經臨床驗證」
- [ ] 藥物資訊來源已標註（如 TxGNN、FDA）

---

### 6. docs/ 目錄 SEO 檢查（僅適用於 docs/ 修改）

若本次任務涉及 `docs/` 目錄，需額外執行以下檢查：

#### 6.1 Meta 標籤

- [ ] `<title>` 存在且 ≤ 60 字，含核心關鍵字
- [ ] `<meta name="description">` 存在且 ≤ 155 字
- [ ] `og:title`, `og:description`, `og:image`, `og:url` 存在
- [ ] `og:type` = "article"
- [ ] `article:published_time`, `article:modified_time` 存在（ISO 8601 格式）
- [ ] `twitter:card` = "summary_large_image"

#### 6.2 JSON-LD Schema（依內容判斷）

| Schema | 觸發條件 | 必填欄位 |
|--------|----------|----------|
| Article | 所有文章頁 | author, datePublished, dateModified |
| BreadcrumbList | 所有頁面 | position 從 1 開始連續編號 |
| FAQPage | 有 Q&A 內容 | 3-5 個 Question + Answer |
| HowTo | 有步驟教學 | step, totalTime |

#### 6.3 SGE/AEO 標記（AI 引擎優化）

| 標記 | 要求 |
|------|------|
| `.key-answer` | 每個 H2 必須有，含 `data-question` 屬性 |
| `.key-takeaway` | 文章重點摘要（2-3 個） |
| `.expert-quote` | 專家引言（至少 1 個） |
| `.actionable-steps` | 行動步驟清單 |
| `.comparison-table` | 比較表格（若有） |

#### 6.4 E-E-A-T 信號

- [ ] 作者資訊完整（專業背景、認證）
- [ ] 至少 2 個高權威外部連結（.gov、學術期刊、專業協會）

---

### 檢查報告格式

完成檢查後，輸出以下格式：

```
## 完成檢查報告

| 類別 | 狀態 | 問題（如有） |
|------|------|-------------|
| 連結檢查 | ✅/❌ | |
| 內容更新 | ✅/❌ | |
| Git 狀態 | ✅/❌ | |
| SOP 完成度 | ✅/❌ | |
| YMYL 檢查 | ✅/❌ | |
| SEO 檢查 | ✅/❌/N/A | |

**總結**：X/Y 項通過，狀態：通過/未通過
```

---

### 檢查未通過時

1. **不回報完成**
2. 列出所有未通過項目
3. 立即修正問題
4. 重新執行檢查
5. 全部通過才能說「完成」

---

## docs/ 目錄 SEO/AEO 完整規則

> **適用範圍**：僅適用於 `docs/` 目錄下的 Jekyll 頁面

### JSON-LD Schema 類型定義

#### 必填 Schema（適用於所有 docs/ 頁面）

##### 1. Article

```json
{
  "@type": "Article",
  "@id": "{{CANONICAL_URL}}#article",
  "headline": "{{TITLE}}",
  "description": "{{META_DESCRIPTION}}",
  "author": { "@type": "Person", "name": "{{AUTHOR_NAME}}" },
  "datePublished": "{{PUBLISHED_DATE}}",
  "dateModified": "{{MODIFIED_DATE}}",
  "publisher": {
    "@type": "Organization",
    "name": "TwTxGNN",
    "url": "{{SITE_URL}}"
  },
  "isAccessibleForFree": true
}
```

##### 2. BreadcrumbList

```json
{
  "@type": "BreadcrumbList",
  "itemListElement": [
    { "@type": "ListItem", "position": 1, "name": "首頁", "item": "{{SITE_URL}}" },
    { "@type": "ListItem", "position": 2, "name": "{{SECTION}}", "item": "{{SECTION_URL}}" },
    { "@type": "ListItem", "position": 3, "name": "{{TITLE}}", "item": "{{CANONICAL_URL}}" }
  ]
}
```

#### 條件式 Schema

| Schema | 觸發條件 | 必填欄位 |
|--------|----------|----------|
| FAQPage | 有 Q&A 內容 | mainEntity（3-5 個 Question） |
| HowTo | 有步驟教學 | step, totalTime |
| ItemList | 有排序清單 | itemListElement |
| Table | 有比較表格 | about, description |

---

### Meta 標籤規範

```html
<title>{{TITLE}}（含關鍵字，60字內）</title>
<meta name="description" content="{{DESCRIPTION}}（155字內，含關鍵字）" />
<link rel="canonical" href="{{CANONICAL_URL}}" />

<!-- Open Graph -->
<meta property="og:title" content="{{TITLE}}" />
<meta property="og:description" content="{{DESCRIPTION}}" />
<meta property="og:image" content="{{OG_IMAGE}}" />
<meta property="og:url" content="{{CANONICAL_URL}}" />
<meta property="og:type" content="article" />
<meta property="article:published_time" content="{{PUBLISHED_DATE}}" />
<meta property="article:modified_time" content="{{MODIFIED_DATE}}" />

<!-- Twitter Card -->
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{{TITLE}}" />
<meta name="twitter:description" content="{{DESCRIPTION}}" />
<meta name="twitter:image" content="{{OG_IMAGE}}" />
```

---

### SGE/AEO 標記規範

#### HTML Class 標記

| 標記 | CSS Class | 用途 | 範例 |
|------|-----------|------|------|
| **關鍵答案** | `.key-answer` | 每個 H2 開頭的直接答案 | `<p class="key-answer" data-question="什麼是老藥新用">老藥新用是指...</p>` |
| **重點摘要** | `.key-takeaway` | 文章核心要點 | `<div class="key-takeaway">重點：...</div>` |
| **專家引言** | `.expert-quote` | 帶署名的引用 | `<blockquote class="expert-quote">...</blockquote>` |
| **行動步驟** | `.actionable-steps` | 可執行的步驟清單 | `<ol class="actionable-steps">...</ol>` |
| **比較表格** | `.comparison-table` | 結構化比較資訊 | `<table class="comparison-table">...</table>` |

#### .key-answer 使用規則

```html
<h2>什麼是老藥新用？</h2>
<p class="key-answer" data-question="什麼是老藥新用">
  <strong>老藥新用（Drug Repurposing）</strong>是將已核准的藥物應用於新的適應症。
</p>
```

---

### E-E-A-T 信號要求

#### 作者資訊

- `knowsAbout`：至少 2 個專長領域
- `hasCredential`：至少 1 個認證/資格（若有）
- `sameAs`：至少 1 個社群連結（若有）

#### 權威來源連結

文章必須包含至少 2 個高權威外部連結：

| 優先級 | 來源類型 | 範例 |
|--------|----------|------|
| 1 | 政府機構 | 衛福部、FDA、.gov |
| 2 | 學術期刊 | PubMed、DOI 連結 |
| 3 | 專業資料庫 | DrugBank、TxGNN |

---

### YMYL 免責聲明（本專案必用）

所有涉及藥物/健康內容的頁面必須包含：

```html
<div class="disclaimer">
  <strong>免責聲明</strong>：本網站內容僅供研究參考，不能取代專業醫療建議。
  所有藥物再利用預測結果需經過臨床驗證才能應用。如有健康問題，請諮詢合格醫療人員。
</div>
```

#### YMYL 專屬欄位

| 欄位 | 說明 | 格式 |
|------|------|------|
| `lastReviewed` | 最後審核日期 | ISO 8601（如 2026-02-19） |
| `reviewedBy` | 審核者資訊 | Person 名稱 + 資格 |

---

### SEO 檢查清單

#### 關鍵字優化

- [ ] 標題（H1/title）包含核心關鍵字
- [ ] 第一段（前 100 字）包含關鍵字
- [ ] H2 標題自然融入關鍵字
- [ ] 包含 3-5 個語意相關詞

#### 結構優化

- [ ] H1 唯一且包含關鍵字
- [ ] H2 數量 4-6 個
- [ ] 段落長度 150-300 字

#### 連結優化

- [ ] 內部連結 3+ 個
- [ ] 外部權威連結 2+ 個
- [ ] 無斷裂連結

#### 圖片優化

- [ ] 所有圖片有 alt 文字
- [ ] 首屏圖片 `loading="eager"`
- [ ] 非首屏圖片 `loading="lazy"`

#### URL 優化

- [ ] URL slug 使用英文小寫
- [ ] URL slug 使用連字號（-）分隔
- [ ] URL slug 包含核心關鍵字

---

### 驗證方式

將完成的 JSON-LD 貼入以下工具驗證：
- Google Rich Results Test: https://search.google.com/test/rich-results
- Schema Markup Validator: https://validator.schema.org/

---

## 參考文件

完整 SEO/AEO 規則請參照：
- `/Users/lightman/weiqi.kids/agent.idea/seo/CLAUDE.md` - SEO + AEO 規則庫
- `/Users/lightman/weiqi.kids/agent.idea/seo/writer/CLAUDE.md` - Writer 執行流程
- `/Users/lightman/weiqi.kids/agent.idea/seo/review/CLAUDE.md` - Reviewer 檢查清單

---

## 注意事項

- 本專案結果僅供研究參考，不構成醫療建議
- 老藥新用候選需經過臨床驗證才能應用
- DDI 資料需定期更新以確保準確性
- 所有 docs/ 頁面需包含 YMYL 免責聲明

---

## 藥物頁人工查核紀錄（2026-10-03 起）

藥物頁 `docs/_drugs/*.md` 是產線生成的（`sync_notes_to_docs.py`／`build_docs.py` 會整頁覆寫）。人工對照仿單或 TFDA 許可證所做的更正、加註、待重審標記、附來源的作用機轉段，**一律記在 `docs/_data/drug_reviews.json`**，由 `scripts/apply_drug_reviews.py` 套到頁面（頁面上以「查核更正／查核加註／待重審」引言框與每頁「查核紀錄」表呈現）。

- 兩支生成腳本結尾會自動重套；其他會改寫藥物頁的腳本跑完後，手動跑 `python3 scripts/apply_drug_reviews.py`。
- `python3 scripts/check_seo_docs.py` 會擋下「紀錄沒套在頁面上」的情況。
- 原則：基本藥理事實照仿單或許可證更正；模型預測原文一律不刪不改寫，只加註；證據等級與決策只能經下方重審機制變更。之後補的藥沿用同一份 JSON。
- 重審（2026-10-03 起）：「待重審」的預測依 `docs/methodology.md` 的 L1–L5 定義重審（扣掉錯誤前提看剩餘理由；PubMed、ClinicalTrials.gov 正反證據都查，查無結果的查詢記在 `searches`），結論寫成 `action: rereview_result`，用 `resolves` 指回原 rereview（原紀錄改標 `status: rereviewed` 保留）。頁面上「待重審」框原位換成「重審結果」框（維持／降級／升級／撤回、原等級→新等級、理由、文獻）。只有降級、升級或撤回才用 `table_updates` 改頁面上該適應症的等級／決策儲存格，原值留在紀錄並列在查核紀錄表。升級（2026-10-16 起，用戶核准）只限重審找到符合 methodology 定義、可查證（PMID／NCT）的本藥證據，而頁面等級低於該定義的情形。
- 頁首等級（2026-10-04 起全站）：每頁的 front matter `evidence_level`、`parent` 與頁首「證據等級」列＝快速總覽「證據等級」列的最高等級（同格多個等級取數字最小者；該列沒有 Lx 就不動）。規則在 `src/twtxgnn/regulatory/page_format.py`，產線 `process_for_site()` 與 `apply_drug_reviews.py` 都套；`sync_notes_to_docs.py`／`build_docs.py` 的解析式已改成整格取最高等級（舊式只認純值儲存格，帶說明文字就落到預設 L5）。頁首有變動的頁在 `drug_reviews.json` 各有一筆 `action: header_level`（原值 `original_level`／`original_parent`），查核紀錄表顯示「頁首等級依總覽表重算（原 Lx→Ly）」。
- 主預測撤回→N/A（2026-11-03 用戶決定）：重審撤回把快速總覽「證據等級」格換成「撤回：…」後，頁首改取本頁其他預測表（表頭有「證據等級」欄的表）保留的最高等級，沒有就是 N/A、parent 歸 known-uses 列表頁（標題「僅已知用途／主預測已撤回」，清單依 `header_level` 的 `trigger: withdraw` 用 Liquid 標「主預測已撤回」；改標題時所有 N/A 頁的 parent 要一起改）（不解析敘述文字裡的等級）。規則同在 `page_format.py`（`target_level`），頁首有變動的頁記 `action: header_level`＋`trigger: withdraw`、`based_on`；「結論與下一步」的決策段另加查核加註。front matter description 只能經 `action: description_level` 紀錄改：只把「證據等級 Lx」換成目前頁首等級（N/A 頁換成「僅已知用途」），其他文字不動，原文記在 `original_description`；gate 第 7 項會擋 description 等級與頁首不一致。verdict=withdraw 的預測不進證據監測：`scripts/extract_drug_list.py` 依 `drug_reviews.json` 的 `known_use_exclusion[].predicted`／`withdrawn_predictions` 排除，front matter `predicted_indications` 不動；同一份名單（`src/twtxgnn/regulatory/withdrawn.py`）也讓 `generate_search_index.py`（含 `--levels-from-pages`）與 `generate_fhir_resources.py`（只清撤回預測用 `--prune-withdrawn`）不發布撤回的預測，gate 第 7d 項檢查。
- 表格前空行：表格第一列前面不是空行時，kramdown 會把整張表排成純文字；後處理（`page_format.fix_table_spacing`）自動補。
- 吃等級的衍生檔都從藥物頁頁首重算，頁面重產後要一起跑：`scripts/generate_drug_stats.py`（`docs/_data/drug_stats.json`，首頁圖表）、`scripts/generate_data_exports.py`（`docs/data/drugs*.json/csv`）、`scripts/generate_download_data.py`（`docs/downloads/`）、`scripts/build_lookup_pages.py`（`tw-availability.md`、`nct-lookup.md`）、`scripts/generate_search_index.py --levels-from-pages`（搜尋索引的藥物層等級）；`scripts/generate_fhir_resources.py --sync-from-files`（FHIR MedicationKnowledge 等級對頁首、拿掉 noindex／轉址頁的藥、Bundle 與 metadata 數字對實際檔案，2026-11-03 起，gate 第 7e 項檢查）；新聞頁由新聞排程依 `docs/data/drugs.json` 重產。公開頁面上的藥物總數與等級分布數字一律用 Liquid 讀 `site.data.drug_stats`（`total_drugs`、`level_counts`），不要手寫；不能用 Liquid 的地方（front matter `description`、ld+json `numberOfItems`、`README.md`、`CITATION.cff` 等）列在 `scripts/generate_drug_stats.py` 的 `COUNT_SPOTS`，由該腳本改寫，gate 第 7c 項檢查。新增這類數字時要嘛用 Liquid，要嘛加進 `COUNT_SPOTS`。
- 同 id 重發的紀錄：前版整筆存進該筆的 `history`（`retired`、`reason`），不覆蓋丟棄；頁面停在前版更正文字時，套用會把它換成新版。
- 待查清單 `docs/_data/drug_reviews_uncertain.json` 的項目不刪：查清標 `status: resolved`（附 `record_ids`），查不出定論標 `status: unresolvable`（附 `searched`、`unresolvable_reason`）。
- 2026-11-12 正文張數對 TFDA 快照再掃一次：oxytetracycline 兩句（「有效許可證僅 1 張口服膠囊」，實際 3 張含 1 張皮膚外用軟膏）以 `oxytetracycline-*-2026-11-12` 更正；`urea-dpp4-not-urea-derivative-2026-10-03` 同 id 重發（更正文字的「上表 4 張」在程式化許可證表依主成分比對後已不成立）。其餘「N 張」敘述由 `page_postprocess.rewrite_count_prose` 產生，跟快照一致。

## 藥物頁許可證表與張數：程式產生（2026-10-03 起）

- 「許可證數」與「台灣上市資訊」的許可證表，一律由 `src/twtxgnn/regulatory/tfda_licenses.py` 依 TFDA「全部藥品許可證資料集」（`data/raw/tw_fda_drugs.json`，由 `scripts/process_fda_data.py` 產生）確定性產生：張數＝不重複字號數，分有效單方／有效複方／已註銷，不設上限；比對規則看該檔開頭說明（主成分比對，不用全文子字串）。LLM 只拿結構化結果，prompt 裡許可證表是佔位，不准自行列字號。
- 產線寫頁前一律走 `src/twtxgnn/regulatory/page_postprocess.py` 的 `process_for_site()`：清 LLM 開場白與「Evidence Pack」用語 → 替換許可證表與「許可證數」列 → 套查核紀錄 → 改寫其他「N 張許可證」敘述 → 驗證頁面上每個許可證字號都屬於這個藥；不符就不寫該頁。
- `llm_client.py` 呼叫 `claude -p` 時帶 `--disable-slash-commands --setting-sources ""`（不載技能與設定），回應再過 `clean_response()`。
- 既有頁面重產：`python3 scripts/regenerate_tfda_tables.py --data-date <資料集檔案日期>`（可重複執行）；它同時更新 `snapshots/tfda_licenses.json.gz`（gate 與沒有資料集時的產線用）。
- 每週排程自動重產（2026-11-24 用戶決定）：以前這步要人手動跑，頁面停在 2026-09-29 資料集，check-new-evidence 每次 TFDA 更新都開一批 label=tfda 的「TFDA 許可證變更」issue（11-20 18 個、11-24 12 個）。
  `.github/workflows/license-refresh.yml` 在許可證排程 commit 之後跑 `scripts/tfda_regen_weekly.sh`（下載資料集 36 → process_fda_data → regenerate_tfda_tables，資料集日期取 ZIP 檔案日期 → apply_drug_reviews --check → check_seo_docs；
  資料集少於 60,000 筆、重套後仍有頁面變動、有問題項或 gate 沒過就還原頁面、開 issue），通過才 commit；接著 `scripts/close_reflected_tfda_issues.py` 逐筆確認 tfda issue 列的變更都在頁面上
  （註銷→在已註銷區、展延→有效日期相符（複方表沒有有效日期欄）、新增→字號在頁上；製造廠變更頁面不顯示；字號不屬於任何藥物頁的另註明），全部確認得到才留言關閉，確認不了的留給人看。
  2026-11-24 對當天處理的 30 個 issue 試跑判定與人工結果一致，另以錯的有效日期、頁面仍有效卻寫註銷、空內文三種假 issue 確認不會誤關。
- 查核紀錄的錨點落在被取代的許可證表或張數上時，該筆標 `status: superseded`＋`superseded_by`，紀錄保留、頁面不顯示框，查核紀錄表註明「已由程式化許可證表取代」。
- 比對用的別名（INN 別名、鹽類／酯類、放射性核種寫法、拼字變體）放在 `config/tfda_synonyms.json`，每筆附依據；只收同一個藥的寫法。改完重跑 `scripts/regenerate_tfda_tables.py`。
- gate（`scripts/check_seo_docs.py`）第 6 項會擋：不屬於該藥的許可證字號、許可證表不是程式區塊、張數與快照不符、殘留開場白或「Evidence Pack」；另外被 superseded 的查核紀錄裡確認屬於本藥的字號（`asserted_license_ids`）必須都在程式表裡——比對漏同義名時會在這裡被擋下。
- gate 第 7 項（2026-10-04 起）會擋：頁首等級不等於快速總覽最高等級、表格前面缺空行、上列衍生檔的等級與頁首不一致（或缺藥）、`COUNT_SPOTS` 裡寫死的藥物數或等級分布與 `drug_stats.json` 不符。
- 「原適應症」列的交叉驗證：`python3 scripts/check_original_indications.py`，只把可疑頁寫進 `docs/_data/drug_reviews_uncertain.json`，不改頁面。

## 作用機轉段的資料來源與查核機制（2026-11-19）

用戶 2026-11-19 決定把 NZTxGNN 同日的作法推到各站（seo-ops 轉交：搜「<藥名> mechanism of action」落在藥物頁排名 30–99，因為頁面寫「作用機轉資料不可得」）。
2026-11-19 量測：本站公開藥物頁（排除 noindex、轉址頁）有 285 頁在正文章節寫這種句子（證據包 drugbank.source＝vocab_only、沒有作用機轉文字，AI 照實寫「沒有資料」；本站最常見的寫法：「目前缺乏詳細的作用機轉資料。」）。
作用機轉是藥物本身的基本藥理事實、不是模型預測，所以照查核機制補：每段都節錄官方仿單或資料庫原文、附可點的出處與取用日期，不自己寫。

- 來源（理由同 NZTxGNN/CLAUDE.md 同名一節）：美國 FDA 核准仿單（openFDA drug label，連結到 NLM DailyMed 同一份 SPL setid；FDA 仿單是美國政府公開資料），美國沒有仿單時用 ChEMBL drug mechanism 表（CC BY-SA 3.0）；證據包的 DrugBank 欄位只有 vocab，DrugBank 文字授權也不允許轉載，不用。
  2026-11-19 這次用 openFDA 的 drug label 全量下載檔（download.open.fda.gov，同一批資料，只留 human prescription 仿單；`--fda-bulk <目錄>`），不吃 API 每日 1,000 次配額；之後少量重跑可直接用 API（不給 `--fda-bulk`）。快取目錄各站共用。
- `scripts/build_mechanism_reviews.py --cache <目錄> [--fda-bulk <目錄>]`：掃公開頁正文章節（排除結論／下一步的待辦、安全性、摘要、總覽表、查核紀錄、免責聲明等）裡同時有「作用機轉」「資料」「沒有」字樣的短句（本站語言的字樣在檔內 L 的 KW／DATA／NEG／EXCL）→ 依 front matter monitor_inn（INN 另對 USAN，表在 US_NAME）查 openFDA，選仿單規則同 NZ：只用單一成分、主成分名（去鹽類；酯類要相同）跟本頁相同的處方藥仿單；排序全身給藥→節錄夠長→有 12.1→有品牌名→版本新；美國只有複方仿單的只節錄 12.1 裡講本藥成分的句子並寫明是複方；節錄照原文 2～4 句、不改寫。
  紀錄寫進 `docs/_data/drug_reviews.json`（action＝mechanism，id `<藥>-moa-fda-<日期>（本站 id 慣例）`，sources 附 url、accessed、excerpt、label_version、section、set_id 或 chembl_id）；仿單與 ChEMBL 都沒有的，列進 `docs/_data/drug_reviews_uncertain.json`（source＝mechanism of action，附原因）。已有紀錄或已列待查的頁不重抓。`--list` 只列仍寫「不可得」的頁。
- 替換句格式：本站語言（繁體中文）的出處句＋節錄的忠實翻譯（標明「非官方翻譯」）＋英文原文（照引、為準）＋DailyMed 連結、仿單版本、取用日期（用戶 2026-11-19 決定「當地語言摘要＋英文原文」）。只換「不可得」那一句（英文站句首子句後接 so／but 的後半句是 AI 推論，保留），不加框；查核紀錄表列原句與出處。模型預測與其他正文不動。
- 翻譯：節錄的翻譯是 AI 輔助的忠實翻譯（不增不減，藥名、基因與受體符號、數字、「[…]」照原文），2026-11-19 批次產生，存在紀錄 sources 的 translation（translation_lang、translation_note 註明非官方、英文原文為準）；頁面上同時列英文原文。`--translations <檔>` 讀翻譯、`--need <檔>` 列出還沒翻的節錄（這些頁那次不寫紀錄，gate 會擋，翻好再跑）。
- 2026-11-19 結果：212 頁寫入紀錄（美國仿單 189、ChEMBL 23），72 頁列待查（美國沒有單一成分處方藥仿單、仿單段落不是作用機轉，且 ChEMBL 沒有已核准分子的機轉紀錄；多是胺基酸、維生素、礦物質、賦形劑、生物製劑或只在別國上市的藥）。
- `scripts/apply_drug_reviews.py` 支援 mechanism；gate 第 16 項（`scripts/check_seo_docs.py`，函式在 build_mechanism_reviews.gate_errors）：公開頁仍寫「不可得」、既沒有 mechanism 紀錄也沒列待查的，擋下；有紀錄沒套上的由查核紀錄那一項擋。
- 本站 2026-10-03 起另有 10 頁以 action＝section 加的「附來源的作用機轉段」（用戶拍板例外），照舊保留；這次的 mechanism 紀錄只換「缺乏作用機轉資料」那一句，兩者並存。
- 注意：節錄的是美國仿單，劑型與適應症可能跟本站市場的產品不同（例如取到外用仿單）；文字上已寫明是美國 FDA 核准仿單。`sync_notes_to_docs.py` 整頁重寫後會重套紀錄（claim 是頁面原句）；報告重產、原句改寫後要再跑 build_mechanism_reviews.py。
- 2026-11-20 補做：程式更新：同頁不只一句「不可得」時每句各一筆紀錄（-1、-2…）；同頁別筆紀錄的更正文字、錨點與已套上的節錄不再當成「不可得」句；gate 改成公開頁仍寫「不可得」、又沒列待查就擋（不再只看該頁有沒有紀錄）；同頁第二句起補 2 筆紀錄（id 結尾 -2）；ChEMBL 譯文（詞組清單）後補句號 23 筆；同 id 重發，前版 replacement 存 history。
- 2026-11-20 試跑母目錄「交付前驗證」規則時補做：偵測改成原條件不動、另加新增寫法（L2，比中的再用 NOT 排除以缺資料為前提的模型推論），字樣用獨立、更寬的偵測全量掃出的候選句逐句標註校準（A 沒有漏、B 沒有誤中）；節錄後面接著 AI 說明「上面描述依據」的句子（會讀成美國仿單的出處）1 筆改成那句在節錄前（原文不改，只換順序）；同頁重複引用同一段節錄的 2 筆改成指向上方節錄的一句（附同一個來源連結）；以上同 id 重發，前版存 history。程式另加 reorder_src_tail、同頁已引用同一段節錄時改指向上方（產生器 txgnn/.claude/moa_rollout_20261119/fix_20261120/）。
- 2026-12-01 放寬比對重抓（用戶決定「放寬比對重跑，查不到的結案」）：`scripts/build_mechanism_reviews.py` 原規則不動，另加一組只在原規則找不到時才試的規則（PRODRUG_MOIETIES：前驅藥載體與鹽類字樣，例 olmesartan medoxomil、perindopril erbumine，每筆附理由，不同的活性酯照舊不放寬；US_NAME_EXTRA：INN→USAN 補表，例 calcipotriol→calcipotriene；keep_own_tokens：藥名本身就是鹽類字樣的 arginine、magnesium sulfate 等以前被當成沒有 INN），`--retry-uncertain` 重抓已列待查的頁。結果：作用機轉待查 open 72 項 → 0；找到來源 2 頁（2 筆：美國仿單 2、ChEMBL 0），仍查不到的 70 頁標 unresolvable（searched 列出試過的名稱與來源），頁面已不寫「不可得」的 0 項標 resolved。
- 2026-12-01 補做（用戶要求不留待決事項）：`scripts/apply_drug_reviews.py` 的 mechanism 分支補上「頁面停在前版節錄時換成新版」（以前同 id 重發的 mechanism 紀錄套不上，要手改頁面）；ChEMBL 來源紀錄的查核紀錄表摘要原本照樣板寫成美國仿單節錄，23 筆改成 ChEMBL 資料庫寫法（只改顯示摘要），`scripts/build_mechanism_reviews.py` 之後的 ChEMBL 紀錄用 SUMMARY_CHEMBL；查核紀錄表動作欄與說明句原寫「仿單節錄」，改成「附出處的節錄」「官方仿單或資料庫的節錄」。

## 說明頁與證據等級頁的在地資料（2026-11-19）

用戶 2026-11-19 決定的第一批改版（母目錄 `.claude/gen_local_pages_20261119.py` 產生，不逐站手改）：說明頁（about／guide／sources／downloads／methodology，自有結構站只有證據等級頁與隱私頁）加本站資料區塊（`<!-- local-facts -->`）、證據等級頁的事實段與藥名表（`<!-- tier-facts -->`、`<!-- tier-table -->`）、隱私頁的適用法律／權利／著作權與資料來源段（`<!-- privacy-law -->`）；en／es／de 樣板站的共用長段落縮成一段（`<!-- local-condensed -->`）。
資料檔 `docs/_data/local_facts.json`、`docs/_data/evidence_tier_facts.json` 由 `scripts/local_facts.py`（＝母目錄 `.claude/local_facts_lib.py`）依藥物頁、許可證快照、查核紀錄、FHIR 算；`apply_drug_reviews.py`、許可證快照程式結尾會自動 `--write`，`check_seo_docs.py` 跑 `--check` 擋過期。跨站欄位（cross：本站獨有預測、30 站中位數）與頁面區塊只由母目錄產生器更新；藥物頁改等級、noindex 或預測後要在母目錄重跑。

## 證據包 tfda 區塊收錯的許可證移出（2026-11-25 第五輪）

用戶 2026-11-25 決定（第五輪第 1 條）：Release 的證據包（data/bundles/*/drug_bundle.json）tfda.records 有一部分是 2026-10-03 以前的收集器用全文子字串收的（成分、品名、適應症出現藥名就收）：atracurium_besylate 收到 cisatracurium 7 筆、hydroxyurea 收到適應症提到 hydroxyurea 的 ruxolitinib 8 筆、axitinib 收到 avelumab／pembrolizumab 9 筆等。頁面許可證表與張數由 tfda_licenses.py 依 TFDA 全量資料集產生（atracurium_besylate 頁的程式表本來就只有 atracurium 6 張），不受影響；證據包的 local_regulatory 是從 tfda.records 算的，會跟著錯。
- `scripts/exclude_mismatched_records.py`＋`config/bundle_record_exclusions.json`：字號在 TFDA 資料集、卻不在本藥的主成分比對結果（有頁的用 snapshots/tfda_licenses.json.gz 的該頁許可證＝頁面許可證表，沒頁的用 licenses_for_drug(drug.inn)）裡，就移到 `tfda.excluded_records`（附 excluded、excluded_reason、excluded_basis；total_matches 改成留下的不重複字號數）；config 的 keep 照留（isosorbide_mononitrate 的稀硝酸異山梨酯原料藥、conjugated_estrogens 的 3 張「CONJUGATED ESTROGENS」品名、主成分登載 OESTRONE SODIUM SULPHATE），資料集沒有的字號照留。collectors/tfda.py 10-03 起已用同一套比對；`.github/workflows/license-refresh.yml` 在 license_refresh 之前跑（有移出就照常發新 Release）。
- 套用（Release data-20261124-083842、資料集 2026-11-24）：14 個證據包移出 75 筆（axitinib 9、hydroxyurea 8、atracurium_besylate 7、durvalumab 7、enfortumab_vedotin 7、anastrozole 6、ipilimumab 6、mycophenolate_mofetil 6、palbociclib 6、ravulizumab 4、remdesivir 4、alpha-tocopherol_succinate 2〔tocopherol nicotinate〕、guaiacol 2〔tetracycline guaiacol sulfonate〕、titanium_dioxide 1〔piracetam 膠囊的賦形劑〕）；證據包 local_regulatory 重算 14 個（alpha-tocopherol_succinate 證據包原本只收到這 2 筆，重算後為 0 張；頁面依 TFDA 全量是 49 張，證據包 tfda 區塊整體仍是 10-03 前的舊收錄）。頁面、快照沒有變；checker 前後相同；gate exit 0。
- 另寫的頁面程式表全量偵測（比對到的成分名多出本藥以外的字）找到同類：scopolamine 頁含 butylscopolamine（BROMOBUTYLATE、N-BUTYLBROMIDE 等約 90 張）與 methscopolamine（METHOBROMIDE、METHYLNITRATE 16 張）、guaiacol 頁含 guaifenesin（GLYCERYL ETHER／GLYCOLATE EQ TO GUAIFENESIN 1,088 張）與 potassium guaiacolsulfonate 16 張、thiamine 頁含 bisbentiamine、fursultiamine、sulbutiamine、cocarboxylase、dibenzoylthiamine（約 160 張）、inositol 頁含 inositol nicotinate 38 張、lactic_acid 頁含 zinc lactate 4 張、urea（noindex）含 urea peroxide 8 張。這些頁的原適應症、品名與張數說法是依這些許可證寫的（scopolamine 頁 2026-10-03 已加註、原文保留），換表會連帶改動正文，沒有套用，待用戶決定（做法：config/tfda_synonyms.json 的 exclude 加這些字樣後跑 regenerate_tfda_tables.py）。

## 程式許可證表排除名字相近的別的藥（2026-11-25 第六輪）

用戶 2026-11-25 決定（第六輪第 2 條）：第五輪量到的「比對到的成分名多出本藥以外字樣」的程式表，照 config/tfda_synonyms.json 的 exclude 排除，跟新表矛盾的正文照查核機制寫紀錄更正。
- `config/tfda_synonyms.json` exclude（每筆附 note 依據）：guaiacol（GLYCERYL／GLYCERIN／GLYCOLATE＝guaifenesin、SULPHONATE＝potassium guaiacolsulfonate、CARBONATE＝guaiacol carbonate）、thiamine（DISULFIDE＝thiamine disulfide、fursultiamine、sulbutiamine、bisbentiamine、bisbutiamine；DIBENZOYL、COCARBOXYLASE／PYROPHOSPHATE、PHOSPHORIC＝磷酸酯；HCL、MONONITRATE、DICETYLSULFATE、THIOCYANATE 等鹽照收）、scopolamine（BUTYL、METHYL、METHOBROMIDE、METHONITRATE＝butylscopolamine、methscopolamine）、inositol（NIACINATE／NICOTINATE）、lactic acid（ZINC＝zinc lactate）、urea（PEROXID＝urea peroxide，含試劑盒誤植的 UREA PEROXIDASE；UREA C-13 照收）；
  另寫的全量偵測（每頁程式表比對到的成分名扣掉藥名、鹽類、水合物、劑型字樣後剩下的字，171 組逐組看）找到同類 7 條一併加：vitamin E（NICOTINATE）、salicylic acid（ESTER＝glycol salicylate 等）、theophylline（OXYPROPYL＝proxyphylline）、mannitol（ISND＝以甘露醇稀釋的 isosorbide dinitrate）、glycerin（FATTY ACID ESTER）、polyethylene glycol（STEARATE）、methionine（SULFOX）。其餘是同一分子的鹽、酯、水合物或劑型寫法（steroid 各酯、aluminum hydroxide gel、penicillin G 各鹽等），照收。
- `src/twtxgnn/regulatory/tfda_licenses.py`：exclude 改成「比對到的成分全部是別的藥才排除」（之前只要有一個比對到的成分含 exclude 字樣就整張排除；複方同時含 thiamine 與 thiamine disulfide 會被漏掉），單方判定也只算本藥成分；對既有 7 條 exclude 的結果不變（全站比對 0 頁不同）。
- 快速總覽「台灣上市」列改由程式維護（`page_postprocess._count_row`，同「許可證數」列）：2026-10-20 母目錄統一成「上市中（有效許可證 V 張／共 N 張）」「未上市（已註銷許可證 N 張／共 N 張）」之後沒有程式跟著快照更新（母目錄 sync_market_rows 跳過 Tw），量到 37 頁跟快照差 1～3 張、checker M1 37 項；只改已是這兩種寫法的列。每週 tfda_regen_weekly.sh 重產時一併更新。
- `scripts/apply_drug_reviews.py` 加 correct＋`field: "description"`（只改 front matter description 那一行、不插框、只列在查核紀錄表、可重複執行）。
- 2026-11-25 套用（資料集 36，檔案日期 2026-11-24）：程式表 13 頁改變（guaiacol 1080→11 張、全部已註銷；thiamine 2707→2282；scopolamine 179→82，有效單方只剩衛署藥製字第007944號；inositol 400→362；urea 80→72（noindex）；lactic acid、vitamin E、salicylic acid、theophylline、mannitol、glycerin、PEG、methionine 各少 1～5 張）；「台灣上市」列 48 頁由程式同步。
  查核紀錄 10 筆：guaiacol 一句話總結（清痰片與感冒咳嗽複方是 guaifenesin）、原適應症列、description（括號內適應症取自 guaifenesin 許可證）更正，「為什麼合理」與決策理由所引的鼻部症狀複方加註（決策未改）；scopolamine 原適應症列由 10-03 的加註同 id 重發成更正（改為 scopolamine 本身有效單方許可證的適應症，前版存 history）、description 更正；inositol 原適應症列加註（「末梢血管循環障礙」多見於 inositol nicotinate 許可證，肌醇本身登載的有效單方有血順錠、築野肌醇）；camphor、tyrosine 依舊資料集寫死的有效張數 2 句更正（不寫張數）。
  證據包：`scripts/exclude_mismatched_records.py` 依新快照從 13 個證據包移出 1,616 筆（guaifenesin、thiamine 衍生物等），第二次跑 0 筆；證據包 local_regulatory 重算 12 個（refresh_pack_regulatory），經 data-overlay 推進 Release。
- 驗證：regenerate_tfda_tables.py 再跑 0 頁；apply --check 0；gate exit 0；checker（還原 bundles 後）M1 37→0，P 類前後相同（P1 63、P2 10、P3 18、P6 10、P7 60，跟許可證無關）。
- 沒處理（回報待決定）：calcium lactate（70 張）、sodium lactate 照原規則仍算 lactic acid；inositol 有 2 張已註銷許可證品名「六菸/肌醇」「六菸　肌醇」（inositol hexanicotinate）主成分欄卻登載 INOSITOL，依主成分照收；search-index.json 的 original 取自證據包 drug.original_indications（guaiacol、scopolamine、inositol、PEG 等仍是別的藥的適應症），沒有跟頁面更正，要整份重產或另訂規則。

## 第七輪：乳酸鈉／乳酸鈣排除、search-index 原適應症讀頁面、交叉驗證不覆蓋已查項目（2026-11-25）

用戶 2026-11-25 決定（第七輪第 3 條）：
- (a) `config/tfda_synonyms.json` 的 LACTIC ACID exclude 照排除 zinc lactate 的同一理由加 CALCIUM、SODIUM（乳酸鈣是補鈣劑、乳酸鈉是輸液與透析液的鹼化劑與電解質，作用不是來自乳酸；SOLUTION／ANHYDROUS／L-、S- 寫法一併排除；同一張證另有 LACTIC ACID 成分的照收）。`regenerate_tfda_tables.py --data-date 2026-11-24`：lactic_acid 程式表 264→31 張（有效單方 9 張全為外用洗潔液、有效複方 7 張、已過期 1、已註銷 14），其他頁不變。
  查核紀錄說明寫「有效單方除 1 張乳酸鈉原料藥溶液（衛部藥輸字第027230號）外都是外用液劑」「含乳酸鹽的口服錠只有鈣補充劑（006734、007474）」的 2 筆（`lactic-acid-summary-oral-uses-2026-10-03`、`lactic-acid-why-oral-premise-2026-10-03`）同 id 重發（前版存 history），不再點名已不屬本藥的字號；正文其他句子跟新表一致。證據包 tfda 區塊由每週排程的 exclude_mismatched_records.py 依新快照移出（這次沒還原 bundles）。
- 順帶修 `scripts/regenerate_tfda_tables.py`：重產前「已套用的更正先還原成原句」也還原了 resolved_by_program 的更正（這種更正已寫進本文、apply 不重套），11-23 重產時 sodium_carbonate 的原適應症列與一句話總結被改回 10-28 前的錯句（「取自單方且仍有效的許可證，其適應症為抗生素」）；改成跳過 resolved_by_program，頁面兩句照紀錄還原，再跑重產 0 頁。全站 resolved_by_program 更正只有這 2 句被改回。
- (b) `scripts/generate_search_index.py` 加 `_sync_originals_from_pages()`（`--levels-from-pages` 與完整重產都跑）：drugs[].original 與 indications[].drugs[].original 改成藥物頁上的原適應症（快速總覽「原適應症」格；沒有就 description 的「原適應症：…」；都沒有＝空字串，SMART 顯示「—」），照舊截 50 字。以前取自證據包 drug.original_indications（10-03 前舊收錄，常是別的藥，例 axitinib 寫成 avelumab 的默克細胞癌、guaiacol 寫成 guaifenesin 的鎮咳袪痰、scopolamine 寫成 butylscopolamine 的胃腸痙攣、PEG 寫成 Mircera 的腎性貧血）。292 個藥 270 個改變；已知用途頁沒有原適應症格的 5 頁（aluminum_hydroxide、dl-alpha-tocopherol、emedastine、norethindrone_enanthate、silicon_dioxide）改成空字串。inositol 照頁面是「末梢血管循環障礙」（第六輪已加註，原文保留）。
- (c) `scripts/generate_data_exports.py` 重跑：drugs.json／drugs.csv 原本空白的 5 筆（etanercept、lorcaserin、niraparib、sorafenib、vonoprazan）補上頁面原適應症；第 6 筆 sodium_carbonate 是頁面被 11-23 重產改錯，頁面還原後跟匯出一致。另寫一支比對（search-index original 對 drugs.json 全格）0 筆不符。
- (d) `scripts/check_original_indications.py` 不再整批替換：resolved／unresolvable 原樣保留、同頁同句已查過的不重列、同頁已有 open 就更新、其餘新增（found＝執行日），不刪項目。這次跑出 7 頁：inositol、salicylic_acid 已有加註紀錄，標 resolved 附 record_ids；enfortumab_vedotin、erdafitinib、polyethylene_glycol_400、potassium_iodide、vitamin_e 5 項 open 待人工判讀；第二次跑新增 0。舊版會把既有 15 筆 resolved 換掉。
- 驗證：regenerate 再跑 0 頁、問題 0；apply --check 0；gate exit 0；母目錄 checker M 類 0（本機沒還原 bundles，P1 292 跟許可證無關）。

## 原適應症交叉驗證待查 5 項逐頁對照（2026-11-25 第八輪）

用戶 2026-11-25 決定：`scripts/check_original_indications.py` 第七輪留下的 5 項 open（docs/_data/drug_reviews_uncertain.json），逐頁對照 TFDA 資料集 36（檔案日期 2026-11-24）與 snapshots/tfda_licenses.json.gz，確認快速總覽「原適應症」是不是本藥的。
- 錯的 2 頁，寫 correct 紀錄（更正文字不寫張數）：enfortumab_vedotin 原適應症列混入 pembrolizumab（衛部菌疫輸字第001025號）的「1.黑色素細胞瘤……侵犯至淋巴結」，改成本藥衛部菌疫輸字第001212號、第001213號核准的三項（`enfortumab_vedotin-original-indication-pembrolizumab-2026-11-25`）；
  polyethylene_glycol_400 的「成人和八歲及以上兒童便秘的症狀治療」是聚乙二醇 4000（衛署藥輸字第023462號「腹樂疏」、衛部藥製字第060864號「寶淨」，列在 polyethylene_glycol 頁）的適應症，含 PEG 400 的許可證沒有一張核准便秘、現行有效的都是人工淚液複方：更正原適應症列、description（field: description）、標題、一句話總結，「為什麼合理」段以便秘為前提的推論加註（模型預測原文保留），共 5 筆 `polyethylene_glycol_400-*-2026-11-25`。
- 對的 3 頁標 resolved（附理由）：erdafitinib（本藥 Balversa 適應症的摘要，只是寫法不同）、potassium_iodide（本藥衛部藥輸字第027470號「碘化鉀」適應症「袪痰藥」，祛／袪異體字）；vitamin_e（衛部藥製字第060937號「意施乳膏(維他命E)」，主成分 dl-α-生育醇醋酸酯，是維生素 E 製劑，但主成分欄沒有「VIT E」字樣、程式表列在 alpha-tocopherol_acetate 頁，在原適應症列加註 `vitamin_e-original-indication-060937-2026-11-25`）。
- 衍生檔：generate_search_index.py --levels-from-pages（original 改 1 筆：PEG 400）、generate_data_exports.py（drugs.json／drugs.csv 改 2 筆），跟頁面一致；check_original_indications.py 再跑新增 0、已查過略過 5。
- 驗證：regenerate_tfda_tables.py 再跑 0 頁、問題 0；apply --check 0；gate exit 0；母目錄 checker 前後相同（P1 292，本機沒還原 bundles，跟許可證無關；M 類 0）。正文有變的 3 頁 last_modified_at 改 2026-11-25。

## 作用機轉節錄防重複（2026-12-01）

用戶 2026-12-01 問「未來不會重複發生吧」：ethinylestradiol 那筆是複方仿單講複方療效的句子被當成本藥機轉，原因在程式，所以補程式防線並照同一規則全量更正。
- `scripts/build_mechanism_reviews.py`（另成一組，原規則不動，標記 WEAK_EXCERPT_2026_12_01）：`weak_excerpt` 判定節錄沒有本藥作用機轉內容（講複方「the combination of／fixed-dose combination／consists of」、只寫機轉不明而沒有機轉內容、「X and Y is …」複方當主詞而後文不再提本藥）；複方仿單路徑的句子也過這個判定；選到的美國仿單節錄是 weak 時，ChEMBL 有具體機轉（不是 Unknown）就改用 ChEMBL，沒有就照用仿單。`chembl_source` 在本體編號查不到機轉時依 parent_molecule_chembl_id 查同一成分的鹽類（例 doxylamine succinate、minocycline hydrochloride、abacavir sulfate），來源附 note 寫明鹽類。
- 既有紀錄照同一規則更正：weak 的美國仿單節錄 2 筆同 id 重發改用 ChEMBL（前版存 history；ChEMBL 也沒有具體機轉的 cantharidin、edaravone、pentosan polysulfate、pirfenidone 照留仿單原文）。
- 之前標 unresolvable、ChEMBL 依鹽類查得到的頁：13 頁、新紀錄 13 筆（待查項目標 resolved，resolution 寫明依鹽類補查；仿單不重查，2026-12-01 已查過）。作用機轉待查剩 unresolvable 57 項（美國仿單與 ChEMBL 本體、鹽類都沒有）。
- `scripts/apply_drug_reviews.py` 查核紀錄說明寫明「官方仿單或資料庫」的節錄（ChEMBL 來源不是仿單）。
- 驗證：apply --check 0、gate 通過、逐語言抽頁讀過成品；full_check.sh 通過。
- 2026-12-01 追加（用戶：「不能每次重產後都靠 AI 去驗證」）：改成全部由程式做，不需要人或 AI 讀過才放行。
  - gate（`scripts/check_seo_docs.py` 作用機轉那一項，函式 build_mechanism_reviews.gate_errors＋weak_record_errors）：已套用的作用機轉紀錄，美國仿單節錄沒有本藥機轉內容、又沒有 weak_kept（程式查過 ChEMBL 也沒有具體機轉）就擋。
  - `scripts/build_mechanism_reviews.py --fix-weak`：程式自動把這類節錄同 id 重發改用 ChEMBL（前版存 history），ChEMBL 也沒有就標 weak_kept 並寫明查過的日期；ChEMBL 連不上時不動、回報，gate 照擋。
  - `scripts/sync_notes_to_docs.py` 重寫頁面後自動跑 `auto_after_regen`（補「不可得」句的附出處紀錄＋fix_weak），再重套紀錄；查不到來源的頁照舊列待查。
  - 翻譯記憶：非英文站同語言同一段英文節錄，沿用本站與同層各站紀錄裡已有的翻譯；真的沒有的新節錄才列出待翻（這時頁面維持原句，gate 會擋，不會發布未翻譯的節錄）。
  - 測試：拿掉 riluzole 紀錄、頁面還原「不可得」原句（模擬重產）→ gate 擋 → 只跑 auto_after_regen → 程式自動判定仿單節錄 weak、改用 ChEMBL、沿用翻譯 → gate 通過；把 abacavir 紀錄換回舊的複方節錄 → weak_record_errors 擋下。
- 2026-12-02 補做（用戶：「為什麼又留下一個事情沒做」）：翻譯也改成程式做，不留給人。全新節錄沒有翻譯記憶時，`scripts/build_mechanism_reviews.py` 的 `auto_translate`（標記 AUTO_TRANSLATE_2026_12_02）用 claude CLI 依固定規則翻（不增不減；藥名、基因與受體符號、數字、單位、「[…]」照原文；附本站已核可的譯例），譯文先過 `translation_problems`（空白或沒翻、少數字、少字母數字符號、「[…]」數目、句尾標點跟原文不一致（泰文不比）、沒有本站文字、長度比例），沒過就帶問題重翻一次，再沒過不寫紀錄、頁面維持原句、gate 擋；`auto_after_regen`（sync_notes_to_docs.py 重寫後）與 `--fix-weak` 都會自動翻。claude CLI 不可用時照舊列出、gate 擋。
  - gate（作用機轉那一項，`translation_record_errors`）對所有已存的譯文跑同一支檢查。規則先用 30 站既有 8,037 筆譯文校準（希臘字母名與單一字母可在地化，如 alfa1、bêta2、ดี3；純縮寫可在地化，如 DNA→ADN；中日韓長度下限另訂），全部通過；再以少數字、少 CYP3A4、沒翻、沒有本站文字、空白的假譯文確認會擋。
  - 測試：ES 拿掉 riluzole 紀錄、頁面還原原句、停用翻譯記憶（模擬全新節錄）→ 只跑 auto_after_regen → 自動翻譯通過檢查、補上 ChEMBL 紀錄 → apply、gate 通過；之後還原原紀錄。程式檢查只擋可機械判定的錯，不判斷語意。

## 新聞關鍵字的藥物連結：修誤連、預測與原適應症分開（2026-12-02）

用戶 2026-12-02 決定（新聞擴大曝光的 Tw 試點，先修誤連再擴大來源與同義詞）：試點前量測發現現有新聞比對有誤連，同一份程式 29 站都有。
- 誤連一：通用關鍵字（癌症、腫瘤、惡性腫瘤）用子字串比對，`malignant` 把預測「惡性高血壓腎病」的 acebutolol、metoprolol、irbesartan、felodipine、benazepril、nebivolol，與「惡性高熱」的 acetazolamide、mannitol 連到所有癌症新聞（acebutolol 新聞頁 43 則多半是癌症新聞）；`benign neoplasm`、`premalignant` 也算成癌症；帶狀皰疹的 `herpes` 對到 human herpesvirus 8-related tumor；更年期的 `estrogen-receptor` 對到乳癌分型。
- 誤連二：適應症新聞頁一律寫「以下藥物的預測適應症可能與此疾病相關」，但有一部分藥其實是因「原適應症」連上（例：高血壓頁列的 acebutolol、metoprolol，高血壓是原適應症，不是預測）。
- 另：keywords.json 從產生後就沒依藥物頁更新過，預測撤回或改名後新聞仍連著舊預測。
- `scripts/news_links.py`：依 `docs/data/search-index.json`（預測，已排除撤回）與 `docs/data/drugs.json` 的 original_indication 全文，重算 keywords.json 每個適應症關鍵字的 `related_drugs`（預測對上，`related_basis` 記哪個預測與證據等級）與 `original_drugs`（原適應症文字提到此詞，不是預測；癌症等通用大類不比原適應症，避免「癌症化療引起之高尿酸血症」把所有癌症新聞連到 allopurinol）。預測比對：一般關鍵字要跟預測英文名完全相同（不用子字串，免得高血壓連到肺動脈高壓）；通用大類用 `GENERIC_RULES` 整詞比對加排除字樣，癌名字根允許複合字（rhabdomyosarcoma 等），每條附理由。關鍵字清單本身不動，沒有任何藥的關鍵字拿掉。
- `scripts/process_news.py`：比對結果帶兩種藥；藥物新聞頁每則新聞下加一行「對應：「關鍵字」→ 預測適應症「…」（Lx）／原適應症／新聞提到本藥」（只用現有資料，不寫 AI 文字）；適應症新聞頁分成「預測適應症與此疾病相關的藥物」與「原適應症提及此疾病的藥物」兩張卡；英文關鍵字改整詞比對；沿用上次配對（sticky）時藥物連結依現行 keywords.json 重算，不沿用舊誤連；news-index.json 與 matched_news.json 不存依據欄位（檔案不膨脹）。
- news-monitor 排程每小時在抓新聞前跑 news_links.py（藥物頁改等級、撤回預測後自動跟上），並提交 docs/data/keywords.json；generate_news_keywords.py 結尾也會跑。`scripts/check_seo_docs.py` 擋「keywords.json 跟重算不一致」與規則自我測試（以前出過的誤連不能回來、複合字癌名要對得到）；以舊 keywords.json 與拿掉 benign 排除字樣兩種情況確認會擋。
- 2026-12-02 套用：關鍵字 1,065→847 個（拿掉的是已沒有任何藥的關鍵字），有預測藥物 678 個、有原適應症藥物 205 個；新聞頁 80 藥物＋35 適應症，55 頁新聞數改變（acebutolol 43→3、acetazolamide 49→9、cefmetazole、omalizumab 40→0 等誤連移除；xylometazoline、ipratropium 因原適應症「感冒」新增、各頁都標明是原適應症）。
- 待決：「癌症」通用關鍵字連到 58 個藥，其中 40 個只靠 L5 的罕見癌別預測（例 amylmetacresol 的 ciliary body cancer），每則癌症新聞都會出現在這些藥的新聞頁；頁面照實標出依據，要不要對通用大類設證據等級門檻待用戶決定。

## 新聞試點：擴大來源、預測適應症同義詞、收緊太寬的詞（2026-12-02）

用戶 2026-12-02 決定（新聞擴大曝光，Tw 試點，接上一節修誤連）：1 依預測適應症加查詢詞、2 每則新聞標出對應依據（上一節）、3 claude CLI 產生同義詞＋程式檢查；
試點結果出來後再決定「大類詞只連 L1–L4 預測」「程式找出所有太寬的詞並收緊」。
- 同義詞（`scripts/build_news_synonyms.py`→`data/news/synonyms_auto.json`，不動人工的 synonyms.json）：833 個預測病名原本只有 18 個有中文說法。先收頁面上已有的中文病名，再用 claude CLI 依固定規則產生（只列專指這個病、新聞實際會用的說法；不給上位類別、不給泛稱、罕見病沒有通行說法就不給）；每個詞過 `term_problems()`（要有中文、2～15 字、不是泛稱、同一個詞不能指到兩個預測病名、不能跟人工表衝突）。2026-12-02：833 個全部處理，收 469 個病名、754 個詞（頁面 132、claude 622），不收 42 個。`generate_search_index.py` 結尾自動補新預測病名並重算連結；gate 擋「詞沒過檢查」「有預測病名沒處理過」。
- 來源（`scripts/fetchers/google_search.py`）：用 keywords.json 裡有預測藥物的在地詞查 Google News 搜尋 RSS（近 7 天、每詞最多 10 則），每小時輪替 60 個詞（792 個詞約 13 小時輪一遍），news-monitor 排程跟健康頻道 RSS 一起跑；每頁最多列最新 50 則。
- 大類詞只連 L1–L4（`news_links.CATEGORY_MAX_LEVEL`）：癌症、腫瘤、心臟病、心血管、中風、更年期等 GENERIC_RULES 只連 L1–L4 的預測；更年期規則不再含 postmenopausal（停經後萎縮性陰道炎是另一個病）。
- 太寬的詞（`news_links.broad_words()`，寫進 keywords.json 的 broad_words）：病原體名稱（鏈球菌、葡萄球菌、肺炎雙球菌，及非疾病詞「殺菌」）與截斷的上位詞（同一個病的另一個說法包含它、多出的不只是症／病／腦／性等修飾：關節炎、風濕、乳癌、肺癌、腸癌、腎癌、腎細胞癌、白血病、淋巴瘤、腫瘤）。程式判出 39 個，逐條看過，25 個其實就是該病通稱（痛風、骨髓瘤、過動症…）列在 BROAD_KEEP 附理由，剩 14 個。新聞只命中太寬的詞時只連 L1–L4 預測，病原體名稱不連原適應症。
- 比對（process_news.py）：最長詞優先（新聞的「退化性關節炎」不算命中「關節炎」、「腸躁症」不算「躁症」、「肺高血壓」不算「高血壓」）；詞後面接「科」（風濕免疫科、腫瘤科）不算疾病；沿用上次配對時套同樣規則。原適應症全文切出的非疾病詞（「抗凝血劑」「解熱鎮痛」「局部麻醉」「預防及治療…」等，`news_links.non_disease()`）不當關鍵字。適應症頁標題不顯示內部鍵（generic_cancer、heart_disease），網址不變。
- 量測（模擬抓滿一輪 792 個詞）：修誤連後基準 241 則、對到 193 則、藥物新聞頁 80＋適應症頁 35；試點後 1,115 則、對到 542 則、藥物新聞頁 110＋適應症頁 97。藥物頁對應依據：預測 830 條（大類詞 259 條、L5 只剩 6 條是 GENERIC_RULES 以外寫法）、原適應症 1,192 條；收緊前預測連結 2,296 條、其中 1,333 條只靠 L5 大類連結。
- 異常追蹤（2026-12-03 用戶決定「每個 repo 固定一個 issue」）：news-monitor.yml 最後一步 `scripts/news_health.py`（`if: always()`，不論前面成敗都跑）。異常＝本次有步驟失敗，或某個新聞來源（data/news/*.json 裡有 fetched_at 與筆數的檔，例如 google_rss、google_search、本站 *_news）連續 3 次排程收 0 則或沒更新（google_search 全部查詢失敗也算 0 則；單次 0 則可能剛好沒新聞，不算）。異常時重開本 repo 唯一的 `news-health` issue（標題「新聞排程異常追蹤（自動）」）並留言，同樣的異常不重複留言；恢復時留言並關閉。issue 不另開，歷次重開與留言就是反覆發生的紀錄；各來源連續次數存在 issue 內文的隱藏註解，不寫進 repo。google_search.py 連線失敗或回錯誤頁（feedparser 不丟例外）改算查詢失敗。
- 來源修正（2026-12-03，用戶要求檢查 CH、FR 的 google_rss 0 則與 Tw 的慈濟嘉義來源）：`scripts/process_news.py`（30 站同一份）以前只讀來源檔的 `news` 欄，存在 `articles`／`items`（Ca／Hk／Sg 是 `{"articles": {"all": [...]}}`）的來源（多站的 google_rss.json、Ca／Hk／Sg／Eu／Th 的在地新聞）一直沒被讀到；改由 `source_items()` 轉成統一格式（日期解析不了用來源檔 fetched_at），已是統一格式的不動。`scripts/fetchers/google_rss.py` 加 `parse_with_retry`（Google News 偶爾整次回空或錯誤頁，最多試 3 次、間隔 20 秒）。`scripts/news_health.py` 來源檔從 repo 移除後不再追蹤。
- 嘉義慈濟醫院健康衛教頁擋海外 IP（runner 回「Your IP not allow access this page」，2026-11 起每次 0 則），2026-12-03 換成 `scripts/fetchers/tw_health_rss.py`：Heho健康（heho.com.tw/feed）→ data/news/heho.json、衛福部焦點新聞（mohw.gov.tw/rss-16-1.html，含疾管署、國健署新聞稿）→ data/news/mohw.json，各一個檔讓 news_health 分別追蹤；只存標題、連結、時間與 RSS 摘要。tzuchi_chiayi 程式與資料檔刪除，docs/news.md 資料來源字樣同步。

## 概覽表「許可證數」列照快照同步、程式許可證表的濃度不判分數（2026-12-25）

母目錄 checker 擋住兩頁，兩件都是程式沒跟上、不是頁面寫錯：

- **pentoxifylline（M1）**：快速總覽那一列報告寫成「台灣許可證數」，`src/twtxgnn/regulatory/page_postprocess.py`
  的 regex 只認「許可證數」，這一列就永遠不跟著快照更新（資料集更新後有效 30→29、已過期 2→3）。
  regex 另成一組 `COUNT_ROW_RE`，只多認「台灣」前綴（原本比中的 299 頁一個字都沒變，全站只多這 1 頁）。
  另加 `scripts/sync_count_rows.py`：只用 `snapshots/tfda_licenses.json.gz`（＝gate 與 checker 比對的同一份事實）
  與站上既有的 `_count_row` 同步這兩列，不碰許可證表、不碰正文，可重複執行；
  `scripts/apply_drug_reviews.py`（非 --check）結尾每次跑，`scripts/check_seo_docs.py` 擋不一致。
  以前只有 `scripts/regenerate_tfda_tables.py` 會更新這兩列，而那一支要 `data/raw/tw_fda_drugs.json`（資料集 36）。
- **thiamine（P2／P6）**：程式許可證表（`<!-- tfda-licenses:begin/end -->`）是 HTML、整張表擠在一行，
  行內同時有品名裡的 Wert（命中 checker 的 SCORE_CTX）與品名、成分的濃度（２％、98%、0.1%），
  整行被當成「有分數的句子」。修在母 repo `.claude/check_drug_page.py`（另成一組 LICENSE_TABLE_PCT_2026_12_25，
  原本的 P2／P6 條件不動）：程式許可證表區塊的行跳過這兩條；工具鏈已同步到 `tools/txgnn/`。
- 驗證：獨立偵測全量掃 30 站，落在程式許可證表區塊內的命中只有 thiamine 這 1 筆、區塊外 10,009 筆不受影響；
  30 站重掃改前 M1 1＋P6 1、改後 0；本站 gate exit 0、`full_check.sh TwTxGNN` checker 0／skipped 0／row-status 0。

## 在地試驗表與程式產生的在地事實表（2026-12-25）

用戶 2026-12-25 決定（ThTxGNN 試點後逐站推）：沒有可程式取得的在地仿單全文庫的站，藥物頁差異化做兩樣。
共用程式在母 repo `.claude/local_trials_lib.py`、`.claude/local_facts_table_lib.py`（由 sync_site_tools.py 同步到
`tools/txgnn/.claude/`），本站只放薄殼（國別代碼、中文字樣、快照欄位、插入位置）。兩個區塊都走既有的查核紀錄機制
（`docs/_data/drug_reviews.json` 的 `action: section`，由 `scripts/apply_drug_reviews.py` 套用），不直接改 `docs/_drugs/*.md`。

### A. 在地試驗表「## 在台灣登記的臨床試驗」（`scripts/build_local_trials.py`）

- 來源：ClinicalTrials.gov API v2，`AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL AND AREA[InterventionName]"<藥>"`，逐藥查
  （整國一次撈再本機比對重現不了 CTG 伺服器端的模糊比對，2026-12-25 以 Th 回歸測試確認，不要改成整國撈）。
- 只收「本藥確實是介入」而且「至少一個試驗機構在台灣」的試驗；**「台灣試驗機構」欄是 30 站不會相同的在地文字**
  （台大醫院、台中榮總、Novartis Investigative Site 等，照登錄原文、不翻譯）。每頁最多 12 列，依試驗階段與收案人數排序。
- 索引 `docs/_data/local_trials_index.json`（每頁的查詢藥名、NCT 清單、查詢日）進 git，gate 不連網也驗得了；
  空清單＝台灣沒有登記試驗，這種頁不加區塊、也不列待查。
- 跟既有「臨床試驗證據」兩張都留：那一節是「本藥 × 本頁預測適應症」（不分國別），這張是「本藥在台灣有沒有登記試驗」。
  試驗登記不是療效證據，區塊文字寫明不改本頁證據等級與建議，模型預測與其他正文不動。
- 2026-12-25 全量：公開頁 292 ＝ 有在地試驗 147（表格共 943 列）＋ 台灣沒有登記試驗 145。

### B. 在地事實表「## 台灣許可證事實摘要」（`scripts/build_local_facts_table.py`）

- **不需要新來源**：資料全部來自 `snapshots/tfda_licenses.json.gz`（本站快照 schema 跟其他站不同，薄殼自己轉）的在地分布，
  只數現行有效的許可證；快照一變重跑 `--refresh` 就跟著更新。
- 2026-12-25 全量：公開頁 292 ＝ 有事實表 279 ＋ 沒有可列的在地事實 13。

### gate（`scripts/check_seo_docs.py` 最後兩項）

試驗表：每一列的 country＝台灣且有本國機構、表＝依紀錄重算、索引與表一致（有試驗卻沒有表或相反）、同頁不得兩個同名標題。
事實表：表＝依紀錄重算、紀錄的在地分布＝依快照重算、快照有事實卻沒有表、同頁不得兩個同名標題。沒有索引／快照時只比頁面與紀錄。

資料更新後：`python3 scripts/build_local_trials.py`（重查 CTG；`--resume` 可續跑，`--check-online` 只複查索引）、
`python3 scripts/build_local_facts_table.py --refresh`，最後都要跑 `python3 scripts/apply_drug_reviews.py`。
