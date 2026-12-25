#!/usr/bin/env python3
"""全站藥物頁：清理產線開場白／內部用語、以程式產生的 TFDA 許可證表與張數取代 LLM 寫的版本。

做的事（可重複執行，結果相同）：
  1. 每頁先拿掉查核框（之後由 apply_drug_reviews.py 重套），再跑
     twtxgnn.regulatory.page_postprocess（開場白、Evidence Pack 用語、許可證表、張數）。
  2. 寫出 snapshots/tfda_licenses.json.gz（每頁的許可證清單快照；gate 與沒有資料集時的產線用）。
  3. 查核紀錄裡錨點落在被取代的許可證表或張數上的，標 status=superseded（紀錄保留）。
  4. 跑 apply_drug_reviews 重套其餘紀錄。
頁面上若還有不屬於這個藥的許可證字號（驗證不過），列出來並以 exit 1 結束，不寫該頁。

用法：
  python3 scripts/regenerate_tfda_tables.py --data-date 2026-09-29
  （需要 data/raw/tw_fda_drugs.json；由 scripts/process_fda_data.py 從 TFDA 資料集 36 產生）
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
sys.path.insert(0, str(ROOT / "scripts"))

from twtxgnn.regulatory import tfda_licenses as T  # noqa: E402
from twtxgnn.regulatory.page_postprocess import (  # noqa: E402
    REVIEW_RE, clean_llm_output, postprocess_with_licenses, replace_tfda)
import apply_drug_reviews as A  # noqa: E402

DRUGS = ROOT / "docs" / "_drugs"
COUNT_RE = re.compile(r"\d[\d,，]*\s*張[^。；\n]{0,30}許可證")
SUPERSEDED_BY = "程式化許可證表（scripts/regenerate_tfda_tables.py，2026-10-03 依 TFDA 資料集 36 重產）"


ASSERT_RE = re.compile(r"(本身|本藥|改列)[^。；]{0,40}?((?:(?:衛署|衛部|內衛)[\u4e00-\u9fff]{0,6}字第[A-Z]?\d{5,6}號[、，與及和]?)+)")


def asserted_ids(r: dict) -> list[str]:
    """查核紀錄裡寫明「屬於本藥」的許可證字號：更正後內容裡的字號，以及說明中
    「本身／本藥／改列 … 字號」的字號。被 superseded 時存進 asserted_license_ids，
    gate 要求程式產生的許可證表必須包含它們（防止比對規則漏掉同義名而把已更正的錯寫回去）。"""
    ids = set()
    if r["action"] == "correct":
        ids |= set(T.LICENSE_RE.findall(r["replacement"]))
    for fld in ("note", "finding"):
        for m in ASSERT_RE.finditer(r.get(fld, "")):
            ids |= set(T.LICENSE_RE.findall(m.group(2)))
    return sorted(ids)


def title_of(text: str) -> str:
    m = re.search(r"^title:\s*(.+)$", text, re.M)
    return m.group(1).strip().strip('"').strip("'") if m else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-date", required=True)
    args = ap.parse_args()
    T.set_as_of(args.data_date)  # 過期以資料集日期判斷（2026-10-16 起）
    recs = T.load_records()
    if not recs:
        sys.exit("找不到 data/raw/tw_fda_drugs.json")
    by_id = T.dedupe(recs)
    data = json.loads(A.DATA.read_text(encoding="utf-8"))
    by_file = {}
    for r in data["records"]:
        by_file.setdefault(r["file"], []).append(r)

    pages, snap = {}, {}
    for p in sorted(DRUGS.glob("*.md")):
        text = p.read_text(encoding="utf-8")
        slug, title = p.stem, title_of(text)
        query = T.SLUG_QUERY.get(slug, title)
        lics = [T.compact(x) for x in T.licenses_for_drug(query, by_id)]
        snap[slug] = {"query": query, "licenses": lics}
        pages[p] = (REVIEW_RE.sub("", text), title, lics)

    # 1) 判定 superseded：錨點落在被取代的許可證表／「許可證數」列，或更正內容本身是張數
    sup = 0
    for p, (base, title, lics) in pages.items():
        t1 = replace_tfda(clean_llm_output(base), title, lics, args.data_date)
        body = REVIEW_RE.sub("", t1)
        for r in by_file.get(p.name, []):
            if r["action"] in ("section", "mechanism", "header_level", "description_level") or r.get("status") in ("superseded", "rereviewed", A.RESOLVED, A.WITHDRAWN, A.RESOLVED_PROGRAM):
                continue
            # 2026-10-15：只有「重產前還在頁面上、換成程式化許可證表後消失」才算被許可證表取代。
            # 原本就找不到（例如報告整份重生、原句改寫）不是許可證表造成的，不能自動標 superseded，
            # 否則人工更正會被藏起來（10/15 差點把 135 筆這樣標掉）；只回報，交給人逐筆判斷。
            if r["action"] == "correct":
                olds = [h["replacement"] for h in r.get("history") or [] if h.get("replacement")]
                cands = [r["replacement"], r["claim"], *olds]
                in_base = any(x in base for x in cands)
                gone = in_base and all(x not in body for x in cands)
                owns_count = bool(COUNT_RE.search(r["replacement"]))
            else:
                a = r.get("anchor") or r["claim"]
                in_base = a in base
                gone = in_base and a not in body
                owns_count = bool(COUNT_RE.search(a))  # 加註的對象就是張數
            if not in_base and not owns_count:
                print(f"  {r['id']}：錨點不在頁面上（報告可能被重產改寫），未自動處理，請人工判斷")
                continue
            # 2026-10-16：只有原句確實從頁面消失才標 superseded；句子含「N 張…許可證」但仍在正文
            # （例如 LLM 寫的資料說明）不算被取代，否則加註會被藏起來
            if gone or (owns_count and in_base and not any(x in body for x in ([r["replacement"], r["claim"]] if r["action"] == "correct" else [r.get("anchor") or r["claim"]]))):
                r["status"] = "superseded"
                r["superseded_by"] = SUPERSEDED_BY
                ids = asserted_ids(r)
                if ids:
                    r["asserted_license_ids"] = ids
                    print(f"  {r['id']}：紀錄寫明屬於本藥的字號 {ids}（請審閱；gate 會要求程式表含這些字號）")
                sup += 1
    A.DATA.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    # 2) 重產：superseded 的更正先還原成原句（與從 notes 重產時看到的一樣），再走產線同一套後處理
    failed, changed = {}, 0
    for p, (base, title, lics) in pages.items():
        for r in by_file.get(p.name, []):
            # 2026-10-16：所有已套用的更正都先還原成原句（不只 superseded），後處理只改 LLM 原文，
            # 改寫完再由 apply_drug_reviews 重套；否則張數改寫會改到更正後的句子（ergometrine 事件）
            # 2026-11-25（第七輪）：resolved_by_program 的更正已寫進頁面本文、apply 不再重套，不能還原成原句
            # （11-23 重產時 sodium_carbonate 的原適應症列與一句話總結因此被改回 10-28 前的錯句）
            if r["action"] == "correct" and r.get("status") not in ("resolved_by_regeneration", A.RESOLVED_PROGRAM) \
                    and r["replacement"] in base and r["claim"] not in base:
                base = base.replace(r["replacement"], r["claim"], 1)
        new, bad = postprocess_with_licenses(base, title, lics, args.data_date, slug=p.stem)
        if bad:
            failed[p.name] = bad
            continue
        old = p.read_text(encoding="utf-8")
        if new != old:
            changed += 1
            p.write_text(new, encoding="utf-8")
    T.write_snapshot(snap, args.data_date)
    # 2026-12-25：在地事實表（scripts/build_local_facts_table.py）用的分布寫進快照的 drugs[<頁>].local，
    # 再依新快照重算事實表的紀錄；本站的 local 直接從快照自己的 licenses 算，不需要 data/bundles（說明見那支薄殼的檔頭）。
    import subprocess as _sp
    for _args in (["--snapshot-local"], ["--refresh"]):
        _r = _sp.run([sys.executable, str(ROOT / "scripts" / "build_local_facts_table.py")] + _args)
        if _r.returncode:
            sys.exit(f"✗ scripts/build_local_facts_table.py {' '.join(_args)} 失敗（exit {_r.returncode}）")

    problems, applied = A.run()
    print(f"頁面改動 {changed} 頁；本次新標 superseded {sup} 筆；全站重套後仍變動 {len(applied)} 頁（應為 0）、問題 {len(problems)} 項")
    for f, bad in failed.items():
        print(f"  ✗ {f}：頁面上仍有不屬於本藥的許可證字號 {bad}（未寫入）")
    for x in problems:
        print("  ✗", x)
    sys.exit(1 if (failed or problems or applied) else 0)


if __name__ == "__main__":
    # 2026-11-19：說明頁／證據等級頁的資料檔跟著重算（scripts/local_facts.py；--check 時不跑）
    import atexit as _lf_ax, os as _lf_os, subprocess as _lf_sp, sys as _lf_sys
    _lf_here = _lf_os.path.dirname(_lf_os.path.abspath(__file__))  # 先算好：atexit 時 __main__ 的 __file__ 已不在（NameError；同 apply_drug_reviews.py 2026-11-19 的修正，2026-11-24 補）
    _lf_fail = []  # 結尾自動重算失敗時印 ✗ 並讓整支 exit 1（同 apply_drug_reviews.py 2026-11-20）
    def _lf_chk(r, what):
        if r.returncode != 0:
            print(f"  ✗ 結尾自動重算失敗：{what}（exit {r.returncode}）", file=_lf_sys.stderr)
            _lf_fail.append(what)
    _lf_ax.register(lambda: _lf_fail and (_lf_sys.stdout.flush(), _lf_os._exit(1)))  # 最先註冊＝最後執行
    _lf_ax.register(lambda: "--check" in _lf_sys.argv or _lf_chk(_lf_sp.run([_lf_sys.executable, _lf_os.path.join(_lf_here, "local_facts.py"), "--write"]), "local_facts.py --write"))
    main()
