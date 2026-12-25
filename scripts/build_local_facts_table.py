#!/usr/bin/env python3
"""藥物頁「## 台灣許可證事實摘要」（程式產生的在地事實表）的薄殼（TwTxGNN，2026-12-25 建）。

共用程式在母 repo .claude/local_facts_table_lib.py（由 sync_site_tools.py 同步到 tools/txgnn/.claude/）。
不需要任何新來源：資料全部來自 snapshots/tfda_licenses.json.gz 的 drugs[<頁>].local。

**本站的快照跟別站不同**（所以這支多一個 --snapshot-local）：別站的 snapshots/<碼>_licenses.json.gz 是
scripts/build_license_snapshot.py 依證據包（data/bundles）產生的；本站沒有這支，快照由
scripts/regenerate_tfda_tables.py 依 TFDA 開放資料集 36（data/raw/tw_fda_drugs.json）產生，
而且 drugs[<頁>]["licenses"] 本來就是**逐張許可證的結構化欄位**（id、name_zh、form、applicant、kind、status…），
不是別站那種預先排好的表格列。所以本站的 local 區塊直接從快照自己的 licenses 算，不需要 data/bundles：
  - 平常：scripts/regenerate_tfda_tables.py 寫完快照後會自動跑本支的 --snapshot-local，把 local 寫進快照
    （每週 TFDA 排程 scripts/tfda_regen_weekly.sh 走的就是那條路，資料一變事實表就跟著變）；
  - 手動補寫（不重產頁面、不需要資料集）：python3 scripts/build_local_facts_table.py --snapshot-local

本站放哪些欄（2026-12-25 對全部 302 個快照頁、5,416 張現行有效許可證逐欄量測，只放快照真的有、而且是分類的欄）：
  form       劑型（TFDA 原文，全站 124 種：錠劑、注射劑、乳膏劑…）
  applicant  許可證持有藥商（TFDA 原文，全站 431 家）
  kind       單複方（single／combo，tfda_licenses.py 依主成分數判定，跟程式許可證表同一套）
沒有放的欄：id／name_zh（逐筆識別資料，已逐筆列在「台灣上市資訊」的程式許可證表）、
  indication（適應症全文，不是分類；每張都不同）、expiry／cancel_date（日期不是分類）。

用法：python3 scripts/build_local_facts_table.py [--dry-run] [--refresh] [--check] [--snapshot-local]
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
for _p in (ROOT / "tools" / "txgnn" / ".claude", Path("/home/user/txgnn/.claude")):
    if (_p / "local_facts_table_lib.py").exists():
        sys.path.insert(0, str(_p))
        break
import local_facts_table_lib as L  # noqa: E402

HEADING = "## 台灣許可證事實摘要"
BEFORE = [r"^## 安全性考量\b", r"^## 結論與下一步\b", r"^## 查核紀錄\b", r"^## 免責聲明\b"]
FIELDS = [("form", "劑型", 8), ("applicant", "許可證持有藥商", 5), ("kind", "單複方", 2)]

TEXT = {
    "country": "台灣",
    "cols": ["類別", "項目（TFDA 原文）", "現行有效許可證數"],
    "lead": ("這張表由程式依本報告所用的食藥署「全部藥品許可證資料集」統計。"
             "{drug} 的資料共有 {total} 張許可證，其中現行有效 {valid} 張、已註銷 {cancelled} 張。"
             "表中的數字只數現行有效的許可證，項目欄的文字照 TFDA 原文，未翻譯。"),
    "other": "其餘 {n} 種",
    "names": {"single": "單方", "combo": "複方"},
    "tail": ("資料來源：衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36），依本報告所用的資料，"
             "就現行有效的 {valid} 張許可證統計；許可證資料一變，程式會重新統計。查詢日期 {accessed}。"),
    "summary": "{country}許可證事實摘要（就現行有效的 {valid} 張許可證統計）",
    "finding": ("在地差異化（2026-12-25 用戶決定）：把頁面上 AI 寫的在地敘述換成程式產生、可重算的在地事實表；"
                "資料全部來自本站許可證快照（劑型、持有藥商、單複方的分布，只數現行有效的許可證），不需要新來源。"
                "模型預測、證據等級與其他正文不動。"),
    "note": "表中的數字由程式依本報告所用的許可證資料統計，資料一變就重新計算。",
    "source": {"title": "衛福部食藥署開放資料「全部藥品許可證資料集」（資料集 36）",
               "url": "https://data.fda.gov.tw/data/opendata/export/36/json"},
}

CFG = L.Cfg(ROOT, "tfda", HEADING, BEFORE, TEXT, FIELDS, prefix="tw-lf")


def local_from(lics):
    """快照 drugs[<頁>]['licenses']（逐張許可證）→ local 區塊。狀態照快照既有的 status（valid／cancelled／expired）。"""
    recs = [dict(x, license_id=str(x.get("id") or "").strip(), license_status=str(x.get("status") or "unknown"))
            for x in (lics or []) if str(x.get("id") or "").strip()]
    return L.local_block(recs, [f[0] for f in FIELDS])


def write_snapshot_local():
    """把 local 區塊寫進現有快照（不重產頁面、不需要資料集）。regenerate_tfda_tables.py 結尾會跑這支。"""
    sys.path.insert(0, str(ROOT / "src"))
    from twtxgnn.regulatory import tfda_licenses as T
    snap = T.load_snapshot()
    drugs = snap.get("drugs") or {}
    if not drugs:
        sys.exit("找不到 snapshots/tfda_licenses.json.gz（先跑 scripts/regenerate_tfda_tables.py）")
    n = 0
    for _stem, e in drugs.items():
        loc = local_from(e.get("licenses"))
        if e.get("local") != loc:
            e["local"] = loc
            n += 1
    T.write_snapshot(drugs, (snap.get("meta") or {}).get("data_date", ""))
    print(f"許可證快照的在地事實（local）：{len(drugs)} 頁，{n} 頁有變")
    return 0


if __name__ == "__main__":
    if "--snapshot-local" in sys.argv:
        sys.exit(write_snapshot_local())
    sys.exit(L.run(CFG))
