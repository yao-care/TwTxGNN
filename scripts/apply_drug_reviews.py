#!/usr/bin/env python3
"""把人工查核紀錄（docs/_data/drug_reviews.json）套用到 docs/_drugs/*.md。

為什麼要有這支（2026-10-03 建）：
  藥物頁是產線生成的（data/notes/ → sync_notes_to_docs.py 或 build_docs.py 覆寫整頁）。
  人工查核後的更正、加註、待重審標記、附來源的作用機轉段，如果只改在頁面上，
  下次重產就會被蓋掉。所以查核結果一律記在 docs/_data/drug_reviews.json（機器可讀、
  之後補的藥沿用同一份），再由這支套到頁面上；產線兩支生成腳本結尾都會呼叫它，
  scripts/check_seo_docs.py 也會檢查每筆紀錄都還在頁面上（被蓋掉＝gate 不過）。

紀錄的 action：
  correct   基本藥理事實照仿單／許可證更正：頁面上的 claim 換成 replacement，
            並在該段落後加「查核更正」說明（原句、依據、日期）。
  annotate  原文不動，在 claim 所在段落（或表格）後加「查核加註」。
  rereview  在 anchor 所在段落後加「待重審」標記（預測本身與證據等級不改）。
  section   在 before 指定的標題前插入一整段 markdown（附來源的作用機轉段）。
  rereview_result  重審結論（2026-10-03 起）：用 resolves 指回一筆 rereview 紀錄。被指到的
            rereview 不再顯示「待重審」框，同一位置改顯示「重審結果」框（維持／降級／撤回、
            原等級→新等級、理由與文獻）；rereview 紀錄本身保留，查核紀錄表兩筆都列。
            table_updates（[{label, claim, replacement}]）把頁面上該適應症的證據等級／決策
            儲存格換成重審後的值（降級、撤回時才用）；原值留在紀錄的 claim，查核紀錄表列出變更。
  header_level  頁首等級重算的留存紀錄（2026-10-04 起）：頁首等級依快速總覽重算（全站規則，
            見 src/twtxgnn/regulatory/page_format.py）後與原值不同的頁，各記一筆 original_level／
            new_level／original_parent／new_parent。不顯示框，只在查核紀錄表列「頁首等級依總覽表重算（原 Lx→Ly）」。
            頁首重算本身每頁都做（有沒有紀錄都一樣），產線寫頁前也做。
            2026-11-03 起：主預測重審撤回（總覽「證據等級」格經 table_updates 換成「撤回…」）的頁，頁首改取
            其他預測表保留的最高等級，沒有就是 N/A（歸 known-uses「僅已知用途／主預測已撤回」）；這類紀錄帶 trigger=withdraw、
            based_on（撤回的 rereview_result id），查核紀錄表列「主預測重審撤回，頁首等級重算（原 Lx→N/A）」。
  correct＋field: "description"（2026-11-25 起）：只更正 front matter description 那一行（claim→replacement），
            不顯示框，只列在查核紀錄表（例：原適應症照抄了另一個藥的許可證適應症）。
  description_level  front matter description 的等級跟著頁首（2026-11-03 起，用戶決定）：記 original_description／
            original_level，套用時只把 description 裡「證據等級 Lx」換成目前頁首等級（N/A 頁換成「僅已知用途」），
            其他文字不動（page_format.sync_description_level）。不顯示框，只列在查核紀錄表。
紀錄可帶 history：同 id 重發時的前版（整筆前版內容＋retired 日期＋reason）。correct 紀錄
在頁面上找不到 claim 時，會改找 history 裡前版的 replacement 換成新版（頁面停在前版時用）。
紀錄的 status 為 superseded（錨點落在已改由程式產生的許可證表或張數上）時：紀錄保留、
頁面不再顯示它的框，查核紀錄表仍列出並註明「已由程式化許可證表取代」。
每頁另在「免責聲明」前產生「查核紀錄」表，列出該頁全部紀錄。

用法：
  python3 scripts/apply_drug_reviews.py           # 套用（可重複執行，結果相同）
  python3 scripts/apply_drug_reviews.py --check   # 只檢查，有未套用的紀錄就 exit 1
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from twtxgnn.regulatory import page_format as F  # noqa: E402
DOCS = ROOT / "docs"
DATA = DOCS / "_data" / "drug_reviews.json"
DRUGS = DOCS / "_drugs"

LABEL = {"correct": "查核更正", "annotate": "查核加註", "rereview": "待重審", "rereview_result": "重審結果"}
ACTION_ZH = {"correct": "更正", "annotate": "加註", "rereview": "標記待重審", "section": "新增附來源段落",
             "rereview_result": "重審完成", "header_level": "頁首等級依總覽表重算",
             "description_level": "頁面描述的證據等級改為頁首等級"}
VERDICT_ZH = {"maintain": "維持", "downgrade": "降級", "upgrade": "升級", "withdraw": "撤回"}
# 2026-10-15 起：報告整份重生後原句消失、且新報告已沒有那個錯誤的紀錄，標 status=resolved_by_regeneration
# （附 resolved_on、resolved_note＝新報告的對應寫法）。紀錄保留、頁面不顯示框，只在查核紀錄表註明。
# 與 superseded 不同：superseded 只用於錨點落在被程式化許可證表取代的區塊。
RESOLVED = "resolved_by_regeneration"
# 2026-10-16 起：查核本身判斷有誤或與另一筆重複，標 status=withdrawn（附 withdrawn_on、withdrawn_note＝撤回理由）。
# 紀錄保留、頁面不顯示框，只在查核紀錄表註明撤回。
WITHDRAWN = "withdrawn"
# 許可證表程式改版（比對規則、exclude）後頁面已無此錯誤：status=resolved_by_program（附 resolved_on、resolved_note）
RESOLVED_PROGRAM = "resolved_by_program"


# 附出處的作用機轉（mechanism，2026-11-19）：「目前缺乏詳細的作用機轉資料」那句換成美國 FDA 仿單節錄（附非官方翻譯與英文原文）
MOA_INTRO_ONLY = "以下是本頁的查核紀錄。「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）；模型預測、證據等級與結論都沒有改寫。"
MOA_INTRO_ADD = "「缺乏作用機轉資料」的句子已改為所列官方仿單或資料庫的節錄（附非官方翻譯與英文原文）。"
ACTION_ZH = dict(ACTION_ZH, mechanism="「缺乏作用機轉資料」句改為附出處的節錄")


def load():
    return json.loads(DATA.read_text(encoding="utf-8"))["records"]


def begin(rid):
    return f"<!-- review:begin {rid} -->"


def end(rid):
    return f"<!-- review:end {rid} -->"


def strip_block(text, rid):
    """移除先前產生的同 id 區塊（連同前後空行），讓套用可重複執行。"""
    pat = re.compile(r"\n*" + re.escape(begin(rid)) + r".*?" + re.escape(end(rid)) + r"\n*", re.S)
    return pat.sub("\n\n", text)


def sources_md(rec):
    """同一筆紀錄裡重複的來源網址只顯示一次（紀錄本身不動，逐字摘錄仍全部留在 JSON）。"""
    seen, out = set(), []
    for s in rec["sources"]:
        if s["url"] in seen:
            continue
        seen.add(s["url"])
        out.append(f"[{s['title']}]({s['url']})")
    return "；".join(out)


BLOCK_RE = re.compile(r"<!-- review:begin (\S+) -->.*?<!-- review:end \1 -->", re.S)


def find_outside(text, needle):
    """找 needle 在頁面原文中的位置，跳過已插入的查核框（框裡會引用原句，不能當定位點）。"""
    spans = [m.span() for m in BLOCK_RE.finditer(text)]
    start = 0
    while True:
        i = text.find(needle, start)
        if i < 0:
            return -1
        hit = next((s for s in spans if s[0] <= i < s[1]), None)
        if not hit:
            return i
        start = hit[1]


def display(s):
    """表格列原句改成「格／格」顯示，避免引言框裡的 | 被當成表格。"""
    s = s.strip()
    if s.startswith("|"):
        s = "／".join(c.strip() for c in s.strip("|").split("|"))
    return s.replace("|", "&#124;")


def level_text(lv):
    """new_level 可以是字串或 {適應症: 等級}；後者顯示成「頭痛疾患 L4；A、B L5」（同等級併列）。"""
    if isinstance(lv, str):
        return lv
    groups = {}
    for k, v in lv.items():
        groups.setdefault(v, []).append(k)
    return "；".join(f"{'、'.join(ks)} {v}" for v, ks in groups.items())


def level_change(rec):
    o, n = rec["original_level"], level_text(rec["new_level"])
    return f"證據等級 {o} 不變" if n == o else f"證據等級 {o}→{n}"


def note_md(rec):
    label = LABEL[rec["action"]]
    head = f"> **{label}（{rec['checked']}）**："
    if rec["action"] == "correct":
        body = f"原寫「{display(rec['claim'])}」。{rec['note']}"
    elif rec["action"] == "rereview_result":
        body = f"**{VERDICT_ZH[rec['verdict']]}**（{level_change(rec)}）。{rec['note']}"
        ups = rec.get("table_updates") or []
        if ups:
            body += f"本頁{'、'.join(u['label'] for u in ups)}已依重審結果更新，原值列在下方查核紀錄。"
    else:
        body = rec["note"]
    tail = ""
    if rec["action"] == "rereview_result" and rec.get("decision_note"):
        tail = f"\n>\n> 決策建議另議：{rec['decision_note']}"
    return f"{begin(rec['id'])}\n\n{head}{body}依據：{sources_md(rec)}。{tail}\n\n{end(rec['id'])}"


def block_end(text, pos):
    """pos 所在段落／表格／清單的結尾（下一個空行的位置）。"""
    m = re.compile(r"\n[ \t]*\n").search(text, pos)
    return m.start() if m else len(text)


def apply_record(text, rec, problems):
    rid = rec["id"]
    text = strip_block(text, rid)
    act = rec["action"]
    if act == "section":
        m = re.search(rec["before"], text, re.M)
        if not m:
            problems.append(f"{rid}：找不到插入位置 {rec['before']}")
            return text
        block = f"{begin(rid)}\n\n{rec['markdown'].strip()}\n\n{end(rid)}\n\n"
        return text[:m.start()] + block + text[m.start():]
    if act == "mechanism":
        j = find_outside(text, rec["claim"])
        if j < 0 and find_outside(text, rec["replacement"]) < 0:
            # 同 id 重發（2026-12-01）：頁面停在前版節錄時換成新版（前版在 history）
            for h in reversed(rec.get("history") or []):
                old = h.get("replacement")
                k = find_outside(text, old) if old and old != rec["replacement"] else -1
                if k >= 0:
                    return text[:k] + rec["replacement"] + text[k + len(old):]
        if j >= 0:
            text = text[:j] + rec["replacement"] + text[j + len(rec["claim"]):]
        elif find_outside(text, rec["replacement"]) < 0:
            problems.append(f"{rid}：頁面上找不到「缺乏作用機轉資料」原句或附出處的作用機轉（頁面可能被重產改寫，需人工重查）")
        return text
    if act == "correct" and rec.get("field") == "description":
        # 2026-11-25（第六輪，用戶決定）：front matter description 裡的事實（例：原適應症照抄了別的藥的許可證）。
        # 只在 description 那一行把 claim 換成 replacement，不插查核框、只列在查核紀錄表；可重複執行。
        fm_end = text.find("\n---", 3)
        m = re.search(r"^description:.*$", text[:fm_end if fm_end > 0 else 0], re.M)
        if not m:
            problems.append(f"{rid}：頁面沒有 front matter description")
            return text
        line = m.group(0)
        if rec["claim"] in line and rec["replacement"] not in line:
            text = text[:m.start()] + line.replace(rec["claim"], rec["replacement"], 1) + text[m.end():]
        elif rec["replacement"] not in line:
            problems.append(f"{rid}：description 裡找不到原句或更正後文字（頁面可能被重產改寫，需人工重查）")
        return text
    if act == "correct":
        # 頁面上是原句就換；頁面停在前版更正（同 id 重發）就把前版換成新版
        # 重新定錨（reanchored）的前版是舊報告的句子，不會留在新頁面上，不參與替換；
        # 被新版更正文字包含的舊字串也排除，否則每次重套都會在新版裡再替換一次（2026-10-15 deoxycholic 疊字）
        olds = [rec["claim"]] + [h["replacement"] for h in rec.get("history") or []
                                 if h.get("replacement") and h["replacement"] != rec["replacement"]
                                 and not h.get("reanchored") and h["replacement"] not in rec["replacement"]]
        for old in olds:
            j = find_outside(text, old)
            if j >= 0:
                text = text[:j] + rec["replacement"] + text[j + len(old):]
                break
        anchor = rec["replacement"]
    else:
        anchor = rec.get("anchor") or rec["claim"]
    i = find_outside(text, anchor)
    if i < 0:
        problems.append(f"{rid}：頁面上找不到 {'replacement' if act == 'correct' else 'anchor'}「{anchor[:40]}…」（頁面可能被重產改寫，需人工重查）")
        return text
    e = block_end(text, i)
    # 同一段後面已有別筆紀錄的框，就接在它們後面，讓顯示順序跟紀錄順序一致
    nxt = re.compile(r"\s*<!-- review:begin (\S+) -->.*?<!-- review:end \1 -->", re.S)
    while True:
        m = nxt.match(text, e)
        # 附來源的段落（section，自帶 ## 標題）不跳過，否則框會落到別的章節標題下（2026-10-16 pm 第六輪）
        if not m or m.group(1) == "log" or re.search(r"^#{1,6} ", m.group(0), re.M):
            break
        e = m.end()
    return text[:e] + "\n\n" + note_md(rec) + text[e:]


def log_md(recs):
    rows = ["| 查核日期 | 項目 | 處理 | 依據 |", "|---------|------|------|------|"]
    resolved = {r["resolves"] for r in recs if r["action"] == "rereview_result"}
    for r in recs:
        item = r.get("summary") or display(r["claim"])
        act = ACTION_ZH[r["action"]]
        if r["action"] == "rereview" and r["id"] in resolved:
            act = "標記待重審 → 已重審（見下列重審結果）"
        if r["action"] == "header_level":
            act = f"頁首等級依總覽表重算（原 {r['original_level']}→{r['new_level']}）"
            if r.get("trigger") == "withdraw":
                act = f"主預測重審撤回，頁首等級重算（原 {r['original_level']}→{r['new_level']}）"
                if r["new_level"] == F.NA:
                    act += f"，改列「{F.parent_titles().get(F.NA, 'N/A')}」"
        if r["action"] == "rereview_result":
            act = f"重審：{VERDICT_ZH[r['verdict']]}，{level_change(r)}"
            for u in r.get("table_updates") or []:
                act += f"；{u['label']}：原「{display(u['claim'])}」→「{display(u['replacement'])}」"
        if r["action"] == "description_level":
            act = (f"頁面描述（description）的「證據等級 {r['original_level']}」改為"
                   f"「{F.description_level_text(r['new_level'])}」（依頁首等級；其他文字未改，原文留在紀錄）")
        if r["action"] == "correct" and r.get("field") == "description":
            act = f"頁面描述（description）更正：原「{display(r['claim'])}」→「{display(r['replacement'])}」"
        if r.get("history"):
            act += f"（{r['history'][-1]['retired']} 修訂，前版保留於紀錄）"
        if r.get("status") == "superseded":
            act = f"已由程式化許可證表取代（原為{act}）"
        elif r.get("status") == RESOLVED:
            act = f"報告重生後已無此錯誤（{r['resolved_on']}：{r['resolved_note']}；原為{act}）"
        elif r.get("status") == RESOLVED_PROGRAM:
            act = f"許可證表程式修正後已無此錯誤（{r['resolved_on']}：{r['resolved_note']}；原為{act}）"
        elif r.get("status") == WITHDRAWN:
            act = f"查核撤回（{r['withdrawn_on']}：{r['withdrawn_note']}；原為{act}）"
        rows.append(f"| {r['checked']} | {item} | {act} | {sources_md(r)} |")
    intro = ("以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；"
             "更正只限基本藥理事實，模型預測、證據等級與結論未改寫。")
    if all(r["action"] in ("header_level", "description_level") for r in recs):
        intro = ("以下是本頁的查核紀錄；頁首證據等級依本頁「快速總覽」的證據等級列重算，"
                 "模型預測、總覽表與結論未改寫。")
        if all(r["action"] == "description_level" for r in recs):
            intro = ("以下是本頁的查核紀錄；頁面描述（description）裡的證據等級依頁首等級更新，"
                     "其他文字、模型預測、總覽表與結論未改寫。")
    elif any(r["action"] == "rereview_result" and r.get("table_updates") for r in recs):
        intro = ("以下是本頁經人工對照官方仿單或衛福部食藥署許可證的查核紀錄；"
                 "更正只限基本藥理事實，模型預測原文未改寫；證據等級與決策只依重審結果（降級、升級或撤回）更新，原值列在下表。")
    if recs and all(r["action"] in ("mechanism", "header_level", "description_level") for r in recs) and any(r["action"] == "mechanism" for r in recs):
        intro = MOA_INTRO_ONLY
    elif any(r["action"] == "mechanism" for r in recs):
        intro += MOA_INTRO_ADD
    return f"{begin('log')}\n\n## 查核紀錄\n\n{intro}\n\n" + "\n".join(rows) + f"\n\n{end('log')}\n\n"


def apply_text(text, fname):
    """記憶體內套用某頁的紀錄（產線寫頁前用）。回傳 (新內容, 問題清單)。"""
    recs = [r for r in load() if r["file"] == fname]
    if not recs:
        return text, []
    problems = []
    for _ in range(4):
        local = []
        nxt = render_page(text, recs, local)
        if nxt == text:
            break
        text = nxt
    problems.extend(local)
    return text, problems


def apply_page(path, recs, problems):
    """套到不再變動為止（空行正規化在第一次套用時可能多收斂一輪），確保重跑結果相同。"""
    orig = path.read_text(encoding="utf-8")
    text = orig
    for _ in range(4):
        local = []
        nxt = render_page(text, recs, local)
        if nxt == text:
            break
        text = nxt
    problems.extend(local)
    return text, text != orig


def apply_result(text, rereview, res, problems):
    """重審結果：先把該適應症的等級／決策儲存格換成重審後的值，再在原「待重審」框的位置放結果框。"""
    for u in res.get("table_updates") or []:
        j = find_outside(text, u["claim"])
        if j >= 0:
            text = text[:j] + u["replacement"] + text[j + len(u["claim"]):]
        elif find_outside(text, u["replacement"]) < 0:
            problems.append(f"{res['id']}：頁面上找不到要更新的「{u['claim'][:40]}…」（頁面可能被重產改寫，需人工重查）")
    rec = dict(res, anchor=res.get("anchor") or rereview.get("anchor") or rereview["claim"])
    return apply_record(text, rec, problems)


def validate(recs):
    """rereview_result 的結構檢查：resolves 要指到同頁的 rereview、一筆 rereview 最多一筆結果、
    verdict 合法、降級時新等級要低於原等級。"""
    errs, by_id, seen = [], {r["id"]: r for r in recs}, {}
    if len(by_id) != len(recs):
        errs.append("drug_reviews.json 有重複的 id")
    for r in recs:
        if r.get("action") == "mechanism":
            if not (r.get("claim") and r.get("replacement")):
                errs.append(f"{r.get('id')}：mechanism 要有 claim 與 replacement")
            for sx in r.get("sources") or []:
                if not (sx.get("url") and sx.get("accessed") and sx.get("excerpt")):
                    errs.append(f"{r.get('id')}：mechanism 的來源要有 url、accessed、excerpt（原文節錄）")
                elif sx["url"] not in (r.get("replacement") or ""):
                    errs.append(f"{r.get('id')}：mechanism 的 replacement 要附來源連結 {sx['url']}")
            continue
        if r["action"] != "rereview_result":
            continue
        tgt = by_id.get(r.get("resolves"))
        if not tgt or tgt["action"] != "rereview" or tgt["file"] != r["file"]:
            errs.append(f"{r['id']}：resolves 指向不存在或不是同頁 rereview 的紀錄 {r.get('resolves')}")
        if r.get("resolves") in seen:
            errs.append(f"{r['id']}：{r['resolves']} 已有重審結果 {seen[r['resolves']]}")
        seen[r.get("resolves")] = r["id"]
        if r.get("verdict") not in VERDICT_ZH:
            errs.append(f"{r['id']}：verdict 必須是 {sorted(VERDICT_ZH)}")
        if r.get("verdict") == "downgrade":
            o = [int(x) for x in re.findall(r"L([1-5])", r["original_level"])]
            n = [int(x) for x in re.findall(r"L([1-5])", level_text(r["new_level"]))]
            if not (o and n and min(n) > min(o)):
                errs.append(f"{r['id']}：verdict=downgrade 但新等級沒有低於原等級")
        if r.get("verdict") == "upgrade":
            o = [int(x) for x in re.findall(r"L([1-5])", r["original_level"])]
            n = [int(x) for x in re.findall(r"L([1-5])", level_text(r["new_level"]))]
            if not (o and n and min(n) < min(o)):
                errs.append(f"{r['id']}：verdict=upgrade 但新等級沒有高於原等級")
            if not r.get("table_updates") or not re.search(r"PMID|NCT", json.dumps(r.get("sources"), ensure_ascii=False)):
                errs.append(f"{r['id']}：verdict=upgrade 需要 table_updates 與可查證的 PMID／NCT 來源")
    return errs


def undo_retired(text, recs):
    """前版做過、現行版本不再做的頁面改寫，先還原成原句（2026-10-16 補）：
    - 前版是 correct、現行改成 annotate／其他 → 把前版 replacement 換回前版 claim
    - 前版 rereview_result 有 table_updates、現行拿掉 → 把該儲存格換回原值
    頁面若是在那次改寫之前的版本（從舊 commit 重套），這裡找不到 replacement，不動。"""
    for r in recs:
        # 現行仍是 correct 但 claim 換了（例如擴大成整句）：前版 replacement 只佔新 claim 的一部分，
        # 也要先還原，否則會被當成「頁面停在前版」直接換成新版 replacement（ergometrine 標題事件）。
        # 只看頁面上實際出現的最新一版前版，更早的前版（例如重產前的錨點）不能拿來還原。
        if r["action"] == "correct" and find_outside(text, r["claim"]) < 0 and find_outside(text, r["replacement"]) < 0:
            for h in reversed(r.get("history") or []):
                if h.get("action") == "correct" and h.get("replacement") and find_outside(text, h["replacement"]) >= 0:
                    # claim 相同但 replacement 不同（前版更正、中間改過加註、又改回更正）也要還原
                    if (h["claim"] != r["claim"] or h["replacement"] != r["replacement"]) and find_outside(text, h["claim"]) < 0:
                        j = find_outside(text, h["replacement"])
                        text = text[:j] + h["claim"] + text[j + len(h["replacement"]):]
                    break
        for h in r.get("history") or []:
            if h.get("action") == "correct" and r["action"] != "correct" and h.get("replacement"):
                j = find_outside(text, h["replacement"])
                if j >= 0 and find_outside(text, h["claim"]) < 0:
                    text = text[:j] + h["claim"] + text[j + len(h["replacement"]):]
            keep = {u["replacement"] for u in r.get("table_updates") or []}
            for u in h.get("table_updates") or []:
                if u["replacement"] in keep:
                    continue
                j = find_outside(text, u["replacement"])
                if j >= 0:
                    text = text[:j] + u["claim"] + text[j + len(u["replacement"]):]
    return text


def render_page(text, recs, problems):
    # 先清掉本頁所有先前產生的區塊，再依序重套；否則 A 紀錄的說明文字裡引用的原句
    # 會被 B 紀錄誤認成頁面原文。
    text = re.sub(r"\n*<!-- review:begin (\S+) -->.*?<!-- review:end \1 -->\n*", "\n\n", text, flags=re.S)
    text = F.fix_table_spacing(text)  # 先補表格前後空行，查核框的插入位置才與產線一致
    text = undo_retired(text, recs)
    # 重審結果標了 resolved_by_regeneration（重審對象是舊版報告、新報告已反映重審意見）就不再顯示框
    results = {r["resolves"]: r for r in recs if r["action"] == "rereview_result" and r.get("status") != RESOLVED}
    retired = {r["resolves"] for r in recs if r["action"] == "rereview_result" and r.get("status") == RESOLVED}
    for r in recs:
        if r.get("status") in ("superseded", RESOLVED, WITHDRAWN, RESOLVED_PROGRAM):
            continue  # 撤回的紀錄同樣不顯示框； 錨點所在的許可證表／張數已由程式化區塊取代，或報告重生後已無此錯誤：紀錄保留、頁面不再顯示框
        if r["action"] in ("rereview_result", "header_level", "description_level"):
            continue  # rereview_result 在它 resolves 的那筆 rereview 位置渲染；header_level／description_level 只進查核紀錄表
        if r["action"] == "rereview" and r["id"] in retired:
            continue
        if r["action"] == "rereview" and r["id"] in results:
            text = apply_result(text, r, results[r["id"]], problems)
            continue
        text = apply_record(text, r, problems)
    text = F.sync_header_level(text)  # 頁首等級依快速總覽重算（全站規則，見 page_format）
    if any(r["action"] == "description_level" and r.get("status") not in ("superseded", RESOLVED, WITHDRAWN, RESOLVED_PROGRAM)
           for r in recs):
        before = text
        text = F.sync_description_level(text)  # description 的等級跟頁首（只改「證據等級 Lx」字樣）
        if not re.search(r"^description:", before.split("\n---", 1)[0], re.M):
            problems.append(f"{recs[0]['file']}：有 description_level 紀錄但頁面沒有 description")
    m = re.search(r"^## 免責聲明", text, re.M)
    log = log_md(recs)
    text = text[:m.start()] + log + text[m.start():] if m else text.rstrip() + "\n\n" + log
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text


def run(check=False):
    recs = load()
    by_file = {}
    for r in recs:
        by_file.setdefault(r["file"], []).append(r)
    problems, changed = validate(recs), []
    for fname, rs in sorted(by_file.items()):
        path = DRUGS / fname
        if not path.exists():
            problems.append(f"{fname}：藥物頁不存在")
            continue
        if 'http-equiv="refresh"' in path.read_text(encoding="utf-8", errors="replace"):
            continue  # 2026-10-17：已改成轉址頁（併到其他頁），查核紀錄保留為歷史，不再套用
        new, diff = apply_page(path, rs, problems)
        if diff:
            changed.append(fname)
            if not check:
                path.write_text(new, encoding="utf-8")
    return problems, changed


def check_errors():
    """給 check_seo_docs.py 用：回傳錯誤字串清單（空＝全部紀錄都已套用在頁面上）。"""
    if not DATA.exists():
        return []
    problems, changed = run(check=True)
    errs = [f"藥物頁查核紀錄：{p}" for p in problems]
    errs += [f"藥物頁查核紀錄未套用（或被重產蓋掉）：{f}，請跑 python3 scripts/apply_drug_reviews.py" for f in changed]
    return errs


if __name__ == "__main__":
    # 2026-11-19：說明頁／證據等級頁的資料檔跟著重算（scripts/local_facts.py；--check 時不跑）
    import atexit as _lf_ax, os as _lf_os, subprocess as _lf_sp, sys as _lf_sys
    _lf_here = _lf_os.path.dirname(_lf_os.path.abspath(__file__))  # 先算好：atexit 時 __main__ 的 __file__ 已不在（NameError，2026-11-19 修）
    _lf_fail = []  # 2026-11-20：結尾自動重算的回傳值以前被丟掉，失敗不會被發現；現在失敗會印 ✗ 並讓整支 exit 1
    def _lf_chk(r, what):
        if r.returncode:
            print(f"  ✗ 結尾自動重算失敗：{what}（exit {r.returncode}）", file=_lf_sys.stderr)
            _lf_fail.append(what)
        return r
    _lf_ax.register(lambda: _lf_fail and (_lf_sys.stdout.flush(), _lf_os._exit(1)))  # 最先註冊＝最後執行
    _lf_ax.register(lambda: "--check" in _lf_sys.argv or _lf_chk(_lf_sp.run([_lf_sys.executable, _lf_os.path.join(_lf_here, "local_facts.py"), "--write"]), "local_facts.py --write"))
    # 2026-12-25：概覽表的許可證數／台灣上市列照快照同步（說明見 scripts/sync_count_rows.py）
    _lf_ax.register(lambda: "--check" in _lf_sys.argv or _lf_chk(_lf_sp.run([_lf_sys.executable, _lf_os.path.join(_lf_here, "sync_count_rows.py")]), "sync_count_rows.py"))
    check = "--check" in sys.argv
    problems, changed = run(check=check)
    for p in problems:
        print("  ✗", p)
    if check:
        print(f"查核紀錄：{'✗' if (problems or changed) else '✓'} 待套用 {len(changed)} 頁、問題 {len(problems)} 項")
        sys.exit(1 if (problems or changed) else 0)
    print(f"查核紀錄：已套用 {len(changed)} 頁、問題 {len(problems)} 項")
    sys.exit(1 if problems else 0)
