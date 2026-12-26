#!/usr/bin/env python3
"""快速總覽的「許可證數」「台灣上市」列照許可證快照同步（2026-12-25）。

為什麼要有這一支：這兩列本來只有 scripts/regenerate_tfda_tables.py 會更新，而那一支需要
data/raw/tw_fda_drugs.json（TFDA 資料集 36）。資料集下載不到、或列名寫法原本就對不上時
（2026-12-25 pentoxifylline 寫成「台灣許可證數」，twtxgnn.regulatory.page_postprocess 的
COUNT_ROW_RE 當時只認「許可證數」），這一列就會停在舊張數、母目錄 checker 的 M1 擋整頁。

這裡只用站上的 snapshots/tfda_licenses.json.gz（＝gate 與 checker 比對的同一份事實）與站上既有的
page_postprocess._count_row，不碰許可證表、不碰正文，可重複執行。

用法：python3 scripts/sync_count_rows.py [--check]
"""
import gzip
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from twtxgnn.regulatory import page_postprocess as P  # noqa: E402
from twtxgnn.regulatory import tfda_licenses as T  # noqa: E402

SNAP = ROOT / "snapshots" / "tfda_licenses.json.gz"
DRUGS = ROOT / "docs" / "_drugs"


def run(check: bool = False) -> list:
    """回傳有變（或該變）的頁名清單；check=False 時直接寫回頁面。"""
    if not SNAP.exists():
        return []
    snap = json.loads(gzip.open(SNAP, "rt", encoding="utf-8").read())
    changed = []
    for stem, ent in sorted(snap.get("drugs", {}).items()):
        f = DRUGS / f"{stem}.md"
        if not f.is_file():
            continue
        txt = f.read_text(encoding="utf-8")
        new = P._count_row(txt, T.summarize(ent["licenses"]))
        if new != txt:
            changed.append(stem)
            if not check:
                f.write_text(new, encoding="utf-8")
    return changed


def check_errors() -> list:
    """給 check_seo_docs.py 用：概覽表的張數／上市列跟快照不一致就擋。"""
    bad = run(check=True)
    if not bad:
        return []
    return [f"快速總覽的許可證數／台灣上市列跟 snapshots/tfda_licenses.json.gz 不一致 {len(bad)} 頁："
            f"{'、'.join(bad[:8])}（跑 python3 scripts/sync_count_rows.py）"]


if __name__ == "__main__":
    chk = "--check" in sys.argv
    out = run(check=chk)
    print(f"概覽表張數／上市列：{'待同步' if chk else '已同步'} {len(out)} 頁" + (f"（{'、'.join(out[:8])}）" if out else ""))
    sys.exit(1 if (chk and out) else 0)
