#!/usr/bin/env python3
"""新聞關鍵字的藥物連結（2026-12-02 起）。

data/news/keywords.json 每個適應症關鍵字掛著哪些藥物，由這支依現行藥物資料重算：
- related_drugs：預測適應症（docs/data/search-index.json 的 indications，已排除撤回的預測）跟此關鍵字對得上的藥。
  related_basis 記每個藥是哪幾個預測適應症（名稱、證據等級）對上的。
- original_drugs：原適應症（docs/data/drugs.json 的 original_indication，＝藥物頁的原適應症）裡有此關鍵字的藥。
  這不是預測，頁面要分開寫。

以前（generate_news_keywords.py）兩種混在 related_drugs，適應症新聞頁卻一律寫成「預測適應症可能相關」；
通用關鍵字（癌症等）又用子字串比對，「malignant hypertensive renal disease」「malignant hyperthermia」
「benign neoplasm」被當成癌症、「human herpesvirus 8-related tumor」被當成帶狀皰疹。
這裡改成整詞比對加排除字樣（GENERIC_RULES，每條附理由）。

關鍵字清單本身（在地同義詞、商品名）不動；只重算藥物連結，沒有任何藥物的關鍵字拿掉。
news-monitor 排程每小時在 process_news.py 前跑（藥物頁改了等級、撤回預測也會跟上）；
check_seo_docs.py 用 check() 擋「keywords.json 跟重算結果不一致」。

用法：
  python3 scripts/news_links.py            # 重算並寫回 data/news/keywords.json（與 docs/data/keywords.json）
  python3 scripts/news_links.py --check    # 只比對，不一致就 exit 1
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KW_FILES = [ROOT / "data" / "news" / "keywords.json", ROOT / "docs" / "data" / "keywords.json"]
SYN_FILE = ROOT / "data" / "news" / "synonyms.json"
AUTO_FILE = ROOT / "data" / "news" / "synonyms_auto.json"  # 預測適應症在地同義詞（scripts/build_news_synonyms.py）
INDEX_FILE = ROOT / "docs" / "data" / "search-index.json"
DRUGS_FILE = ROOT / "docs" / "data" / "drugs.json"  # original_indication 全文（search-index 的 original 截 50 字）

# 通用關鍵字：鍵＝synonyms.json 的鍵（去掉開頭底線、小寫），預測適應症英文名「整詞」含 include 任一、且不含 exclude 任一才算。
GENERIC_RULES = {
    "generic_cancer": {
        "include": ["cancer", "carcinoma", "adenocarcinoma", "tumor", "tumour", "neoplasm", "leukemia", "leukaemia",
                    "lymphoma", "melanoma", "sarcoma", "myeloma", "mesothelioma", "blastoma", "neuroblastoma",
                    "glioblastoma", "glioma", "malignancy", "malignant neoplasm", "malignant tumor"],
        # benign／premalignant 不是癌；malignant hypertension／hyperthermia／catarrh 的 malignant 不是癌症的意思
        "exclude": ["benign", "premalignant", "pre-malignant", "tumor lysis", "tumor necrosis", "myofibroblastoma"],
        # 醫學複合字（rhabdomyosarcoma、liposarcoma、adenocarcinoma、neuroblastoma）：字根前面可以接字母，只要求右邊是字尾
        "suffix": True,
    },
    "cardiovascular": {
        "include": ["cardiovascular", "atherosclerosis", "arteriosclerosis", "coronary", "vascular disease"],
        "exclude": [],
    },
    "heart_disease": {
        "include": ["heart disease", "heart failure", "cardiac", "myocardial", "arrhythmia", "angina", "cardiomyopathy"],
        "exclude": [],
    },
    "stroke": {"include": ["stroke", "ischemic stroke", "cerebrovascular"], "exclude": []},
    # 只寫 herpes 會把 human herpesvirus 8-related tumor（Kaposi 肉瘤）當成帶狀皰疹
    "herpes zoster": {"include": ["herpes zoster", "zoster", "varicella"], "exclude": []},
    "dementia": {"include": ["dementia", "alzheimer", "cognitive impairment"], "exclude": []},
    "pancreatic cancer": {"include": ["pancreatic cancer", "pancreatic carcinoma", "pancreatic neoplasm",
                                      "pancreatic adenocarcinoma"], "exclude": ["benign"]},
    # 以前另有 estrogen-receptor、hormone-resistant：那是乳癌分型，不是更年期
    "menopause": {"include": ["menopause", "menopausal", "postmenopausal", "perimenopausal"], "exclude": []},
}

def _word(pat: str, text: str, suffix: bool = False) -> bool:
    left = "" if suffix else r"(?<![a-z0-9])"
    return re.search(left + re.escape(pat) + r"(?![a-z0-9])", text) is not None


def generic_hit(rule: dict, en_name: str) -> bool:
    n = en_name.lower()
    if any(_word(x, n) for x in rule["exclude"]):
        return False
    return any(_word(p, n, rule.get("suffix", False)) for p in rule["include"])


def canon(en: str) -> str:
    """同一個病的英文寫法對齊：拿掉結尾的「 (disease)」（MONDO 名稱慣例），小寫。"""
    return re.sub(r"\s*\(disease\)\s*$", "", (en or "").strip().lower())


def pred_en(name: str) -> str:
    """search-index 的預測名常寫成「中文 (english)」，取括號裡的英文；沒有括號就整串。"""
    m = re.search(r"\(([^()]*(?:\([^()]*\)[^()]*)*)\)\s*$", name)
    return (m.group(1) if m else name).strip().lower()


_CJK = re.compile(r"[\u0e00-\u0e7f\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af\uf900-\ufaff]")


def in_original(word: str, text: str) -> bool:
    """關鍵字出現在原適應症全文裡：中日韓泰文照子字串（至少 2 字），拼音文字整詞、不分大小寫、至少 4 字（同 process_news.local_hit）。
    以前只認原適應症以頓號切開後完全相同的詞，「轉移性黑色素瘤」這類句子裡的病名對不到。"""
    w = (word or "").strip()
    if not w or not text:
        return False
    if _CJK.search(w):
        return len(w) >= 2 and w in text
    return len(w) >= 4 and re.search(r"(?<![A-Za-z0-9])" + re.escape(w) + r"(?![A-Za-z0-9])", text, re.I) is not None


def _load(p: Path):
    return json.loads(p.read_text(encoding="utf-8"))


def _merge_auto(entries: list[dict], auto: dict[str, list[str]]) -> list[dict]:
    """把預測適應症在地同義詞（synonyms_auto.json）併進關鍵字：已有同一個病（英文名對齊後相同）或已有同一個在地詞的條目就併進去，
    否則新增一個條目。回傳新的 entries（不改原物件）。"""
    # 先還原成沒併同義詞前的樣子（上次併進去的記在 auto_terms／auto_en，新增的條目標 auto_created），
    # 同義詞表刪掉的詞才會真的拿掉
    base = []
    for e in entries:
        if e.get("auto_created"):
            continue
        e = json.loads(json.dumps(e))
        kw = e.get("keywords") if isinstance(e.get("keywords"), dict) else {}
        drop_t, drop_e = set(e.pop("auto_terms", [])), set(e.pop("auto_en", []))
        for k in list(kw):
            kw[k] = [w for w in kw[k] if not (w in drop_t if k != "en" else w in drop_e)]
        base.append(e)
    entries = base
    lk = "zh"
    for e in entries:
        kw = e.get("keywords")
        if isinstance(kw, dict):
            ks = [k for k in kw if k != "en"]
            if ks:
                lk = ks[0]
                break
    for en, terms in sorted(auto.items()):
        en = canon(en)
        target = None
        for e in entries:
            kw = e.get("keywords") if isinstance(e.get("keywords"), dict) else {}
            if canon(e.get("name", "")) == en or en in {canon(w) for w in kw.get("en", [])}:
                target = e
                break
        if target is None:
            for e in entries:
                kw = e.get("keywords") if isinstance(e.get("keywords"), dict) else {}
                loc = {w for k, v in kw.items() if k != "en" for w in (v or [])}
                if e.get("name") in terms or loc & set(terms):
                    target = e
                    kw.setdefault("en", [])
                    if en not in [canon(w) for w in kw["en"]]:
                        kw["en"].append(en)
                        e.setdefault("auto_en", []).append(en)
                    break
        if target is None:
            target = {"name": en, "keywords": {"en": [en], lk: []}, "auto_created": True}
            entries.append(target)
        kw = target.setdefault("keywords", {})
        lst = kw.setdefault(lk, [])
        for t in terms:
            if t not in lst:
                lst.append(t)
                if not target.get("auto_created"):
                    target.setdefault("auto_terms", []).append(t)
    return entries


def compute(keywords: dict, index: dict, synonyms: dict, originals: dict | None = None,
            auto: dict[str, list[str]] | None = None) -> dict:
    """回傳新的 keywords dict（重算 indications 的藥物欄位、併入預測適應症同義詞、拿掉沒有藥物的關鍵字）。"""
    syn = synonyms.get("indication_synonyms", {})
    local2keys: dict[str, set[str]] = {}
    for key, locs in syn.items():
        for w in locs:
            local2keys.setdefault(w, set()).add(canon(key.lstrip("_")))

    drugs = []
    for d in index.get("drugs", []):
        preds = [(canon(pred_en(i.get("name", ""))), i.get("name", ""), i.get("level", "")) for i in d.get("indications", [])]
        orig = (originals or {}).get(d["slug"]) or d.get("original", "")
        drugs.append((d["slug"], preds, orig))

    out = []
    for ent in _merge_auto(keywords.get("indications", []), auto or {}):
        kw = ent.get("keywords", {})
        en_words = {canon(w) for w in kw.get("en", []) if isinstance(w, str)} if isinstance(kw, dict) else set()
        local = [w for lang, v in kw.items() if lang != "en" for w in (v or []) if isinstance(w, str)] if isinstance(kw, dict) else []
        name = ent.get("name", "")
        keys = {canon(name.lstrip("_"))} | en_words
        for w in [name] + local:
            keys |= local2keys.get(w, set())
        rules = [GENERIC_RULES[k] for k in keys if k in GENERIC_RULES]
        exact = {k for k in keys if k not in GENERIC_RULES}

        related, basis, original = [], {}, []
        for slug, preds, otext in drugs:
            hits = [(disp, lvl) for en, disp, lvl in preds
                    if en in exact or any(generic_hit(r, en) for r in rules)]
            if hits:
                related.append(slug)
                basis[slug] = [{"name": disp, "level": lvl} for disp, lvl in hits]
            # 通用大類（癌症、腫瘤、心臟病…）不比原適應症：原適應症常順帶提到（如「癌症化療引起之高尿酸血症」），
            # 會把所有癌症新聞連到 allopurinol 這類藥
            if not rules and any(in_original(w, otext) for w in [name] + local):
                original.append(slug)
        if not related and not original:
            continue
        e = {k: v for k, v in ent.items() if k not in ("related_drugs", "related_basis", "original_drugs")}
        e["related_drugs"] = related
        e["related_basis"] = basis
        e["original_drugs"] = original
        out.append(e)

    new = dict(keywords)
    new["indications"] = out
    new["indication_count"] = len(out)
    new["links_note"] = ("related_drugs＝預測適應症對上（related_basis 記是哪個預測）；original_drugs＝原適應症含此詞，"
                         "不是預測。由 scripts/news_links.py 依 search-index.json 重算。")
    return new


def build() -> dict:
    originals = {}
    if DRUGS_FILE.exists():
        for d in _load(DRUGS_FILE).get("drugs", []):
            if d.get("slug"):
                originals[d["slug"]] = d.get("original_indication") or ""
    auto = {}
    if AUTO_FILE.exists():
        auto = {en: v.get("terms", []) for en, v in _load(AUTO_FILE).get("synonyms", {}).items()}
    return compute(_load(KW_FILES[0]), _load(INDEX_FILE),
                   _load(SYN_FILE) if SYN_FILE.exists() else {}, originals, auto)


def _links(k: dict) -> dict:
    return {e["name"]: (e.get("keywords"), e.get("related_drugs"), e.get("related_basis"), e.get("original_drugs"),
                        e.get("auto_terms"), e.get("auto_en"), e.get("auto_created"))
            for e in k.get("indications", [])}


# 規則自我測試：以前出過的誤連不能回來（benign／premalignant／惡性高血壓／惡性高熱／HHV-8 腫瘤／乳癌分型），
# 複合字癌名（rhabdomyosarcoma 等）要對得到
_SELFTEST = [
    ("generic_cancer", "malignant hypertensive renal disease", False),
    ("generic_cancer", "exercise-induced malignant hyperthermia", False),
    ("generic_cancer", "malignant catarrh", False),
    ("generic_cancer", "benign neoplasm of tongue", False),
    ("generic_cancer", "premalignant hematological system disease", False),
    ("generic_cancer", "multiple endocrine neoplasia", False),
    ("generic_cancer", "parameningeal embryonal rhabdomyosarcoma", True),
    ("generic_cancer", "colon mucinous adenocarcinoma", True),
    ("generic_cancer", "plasma cell myeloma", True),
    ("herpes zoster", "human herpesvirus 8-related tumor", False),
    ("menopause", "estrogen-receptor positive breast cancer", False),
]


def check() -> list[str]:
    """gate 用：規則自我測試沒過、或 keywords.json（兩份）跟重算結果不一致，就回傳問題。"""
    errs = [f"news_links 規則自我測試失敗：{g}「{n}」應{'對得到' if want else '對不到'}"
            for g, n, want in _SELFTEST if generic_hit(GENERIC_RULES[g], n) != want]
    if not KW_FILES[0].exists():
        return errs
    want = _links(build())
    for p in KW_FILES:
        if not p.exists():
            continue
        have = _links(_load(p))
        diff = sorted(set(want) ^ set(have)) + sorted(n for n in set(want) & set(have) if want[n] != have[n])
        if diff:
            errs.append(f"{p.relative_to(ROOT)} 的新聞關鍵字藥物連結跟重算不一致 {len(diff)} 項（例：{diff[:3]}），"
                        f"請跑 python3 scripts/news_links.py")
    return errs


def main(argv: list[str]) -> int:
    if "--check" in argv:
        errs = check()
        for e in errs:
            print("✗", e)
        print("✓ 新聞關鍵字藥物連結一致" if not errs else "")
        return 1 if errs else 0
    new = build()
    for p in KW_FILES:
        if p.exists() or p == KW_FILES[0]:
            p.write_text(json.dumps(new, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    n_rel = sum(1 for e in new["indications"] if e["related_drugs"])
    n_org = sum(1 for e in new["indications"] if e["original_drugs"])
    print(f"✓ 新聞關鍵字 {len(new['indications'])} 個（有預測藥物 {n_rel}、有原適應症藥物 {n_org}）")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
