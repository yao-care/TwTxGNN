#!/usr/bin/env python3
"""藥物頁「## 在台灣登記的臨床試驗」（在地試驗表）的薄殼（TwTxGNN，2026-12-25 建；照 ThTxGNN 試點）。

共用程式在母 repo .claude/local_trials_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/），
為什麼要有這個區塊、跟既有「臨床試驗證據」有什麼不同，都寫在那支的檔頭。
本檔只放本站差異：國別代碼（CTG 的 LocationCountry）、繁體中文字樣、插入位置、紀錄 id 前綴。

試驗標題與試驗機構名**照 ClinicalTrials.gov 原文（英文），不翻譯**；「台灣試驗機構」是這張表 30 站不會相同的在地欄。
機構名分隔符用「 · 」：2026-12-25 對台灣的 229 個試驗機構名實測，「; 」4 次（例「National Taiwan Uni Hospital;
Dept of Oncology」），「 · 」0 次。

用法（repo 根目錄）：
  python3 scripts/build_local_trials.py                 # 查 CTG、寫索引與查核紀錄（接著跑 scripts/apply_drug_reviews.py）
  python3 scripts/build_local_trials.py --dry-run / --check / --check-online / --refresh
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_trials_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_trials_lib as L  # noqa: E402

COUNTRY = "Taiwan"             # CTG AREA[LocationCountry] 與回傳 locations[].country 都是這個字串（2026-12-25 實測）
HEADING = "## 在台灣登記的臨床試驗"
BEFORE = [r"^## 台灣上市資訊\b", r"^## 安全性考量\b", r"^## 結論與下一步\b",
          r"^## 查核紀錄\b", r"^## 免責聲明\b"]

TEXT = {
    "country": "台灣",
    "cols": ["登錄號", "試驗名稱", "試驗階段", "狀態", "收案人數", "台灣試驗機構", "起訖"],
    "lead": ("這張表列出 ClinicalTrials.gov 上以 {drug} 為試驗介入、而且至少有一個試驗機構在{country}的介入性臨床試驗。"
             "它跟本頁的「臨床試驗證據」不同：那一節講的是模型預測適應症的試驗、不分國別，"
             "這張表回答的是本藥在{country}有沒有登記試驗。"
             "試驗名稱與試驗機構名照登錄原文，未翻譯。"
             "試驗登記不等於本藥對該適應症有效，也不改變本頁的證據等級與建議。"),
    "fac_sep": " · ",
    "fac_more": " 等 {n} 家",
    "tail": ("來源：ClinicalTrials.gov（篩選 AREA[LocationCountry]Taiwan AND AREA[StudyType]INTERVENTIONAL），"
             "共 {total} 筆，表上列出 {shown} 筆，依試驗階段與收案人數排序。查詢日期 {accessed}。"),
    "summary": "在{country}登記的臨床試驗 {n} 筆（依試驗機構所在國從 ClinicalTrials.gov 篩選）",
    "finding": ("在地差異化（2026-12-25 用戶決定）：本站沒有可程式取得的在地仿單，差異化靠 CTG 國別篩選的在地試驗表。"
                "只收本藥是介入、而且至少一個試驗機構在台灣的登記試驗；欄位照登錄原文、不翻譯，不寫 AI 的結論。"
                "模型預測、證據等級與其他正文不動。"),
    "note": "這張表只呈現登錄資料；試驗登記不是療效證據，本頁的證據等級沒有因此改變。",
}

CFG = L.Cfg(ROOT, "tw", COUNTRY, HEADING, BEFORE, TEXT)

if __name__ == "__main__":
    sys.exit(L.run(CFG))
