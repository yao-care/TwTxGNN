#!/usr/bin/env python3
"""
Generate unified search index for drug lookup feature.

This script creates a JSON index file that supports:
1. Drug name search (English INN + Chinese brand names)
2. Indication/disease search
3. Bidirectional lookup (drug → indications, indication → drugs)
"""

import json
import re
from pathlib import Path
from collections import defaultdict
from datetime import date

# Paths
SCRIPT_DIR = Path(__file__).parent
PROJECT_ROOT = SCRIPT_DIR.parent
import sys as _sys  # noqa: E402
_sys.path.insert(0, str(PROJECT_ROOT / "src"))
from twtxgnn.regulatory import withdrawn as _W  # noqa: E402  重審撤回的預測（2026-11-03）
BUNDLES_DIR = PROJECT_ROOT / "data" / "bundles"
OUTPUT_FILE = PROJECT_ROOT / "docs" / "data" / "search-index.json"


def calculate_evidence_level(indication: dict) -> str:
    """Calculate evidence level based on clinical trials and papers."""
    trials = indication.get("clinical_trials", [])
    articles = indication.get("pubmed_articles", [])

    phase3_4_count = 0
    phase2_count = 0
    phase1_count = 0

    for trial in trials:
        phase = trial.get("phase", "").upper()
        if "PHASE3" in phase or "PHASE4" in phase or "PHASE 3" in phase or "PHASE 4" in phase:
            phase3_4_count += 1
        elif "PHASE2" in phase or "PHASE 2" in phase:
            phase2_count += 1
        elif "PHASE1" in phase or "PHASE 1" in phase:
            phase1_count += 1

    total_articles = len(articles)

    if phase3_4_count >= 2:
        return "L1"
    elif phase3_4_count >= 1 or phase2_count >= 2:
        return "L2"
    elif phase2_count >= 1 or phase1_count >= 1 or len(trials) >= 1:
        return "L3"
    elif total_articles >= 1:
        return "L4"
    else:
        return "L5"


def extract_brand_names(bundle: dict) -> list:
    """Extract Chinese brand names from TFDA data."""
    brand_names = set()

    tfda = bundle.get("tfda", {})
    licenses = tfda.get("licenses", [])

    for license_info in licenses:
        name = license_info.get("name", "")
        if name:
            # Extract Chinese characters only
            chinese_name = re.sub(r'[^\u4e00-\u9fff]', '', name)
            if chinese_name and len(chinese_name) >= 2:
                brand_names.add(chinese_name)

    return list(brand_names)[:5]  # Limit to 5 brand names


def get_original_indication(bundle: dict) -> str:
    """Get original indication from bundle."""
    drug = bundle.get("drug", {})
    original = drug.get("original_indications", [])
    if original:
        return original[0][:50] + "..." if len(original[0]) > 50 else original[0]
    return ""


def load_all_bundles() -> list:
    """Load all drug bundles."""
    bundles = []

    if not BUNDLES_DIR.exists():
        print(f"  Bundles directory not found: {BUNDLES_DIR}")
        return bundles

    for drug_dir in BUNDLES_DIR.iterdir():
        if not drug_dir.is_dir():
            continue

        bundle_file = drug_dir / "drug_bundle.json"
        if not bundle_file.exists():
            continue

        try:
            with open(bundle_file, "r", encoding="utf-8") as f:
                bundle = json.load(f)
                bundle["_slug"] = drug_dir.name
                bundles.append(bundle)
        except Exception as e:
            print(f"Error loading {bundle_file}: {e}")

    return bundles


def build_search_index(bundles: list) -> dict:
    """Build the search index from all bundles."""
    drugs = []
    indication_map = defaultdict(list)  # indication -> list of drugs

    level_order = {"L1": 1, "L2": 2, "L3": 3, "L4": 4, "L5": 5}
    withdrawn = _W.load()

    for bundle in bundles:
        drug_data = bundle.get("drug", {})
        slug = bundle.get("_slug", "")
        name = drug_data.get("inn", slug.replace("_", " ").title())

        # Get brand names
        brand_names = extract_brand_names(bundle)

        # Get original indication
        original_indication = get_original_indication(bundle)

        # Get predicted indications
        predicted = drug_data.get("predicted_indications", [])
        indications = []
        best_level = "L5"

        for ind in predicted:
            ind_name = ind.get("disease_name", "")
            if _W.is_withdrawn(withdrawn, slug, ind_name):
                continue  # 重審撤回的預測不進索引（頁面原文不動，2026-11-03 用戶決定）
            score = ind.get("txgnn_score", 0)
            level = calculate_evidence_level(ind)

            indications.append({
                "name": ind_name,
                "score": round(score * 100, 2),
                "level": level
            })

            # Track best evidence level
            if level_order.get(level, 5) < level_order.get(best_level, 5):
                best_level = level

            # Add to indication map for reverse lookup
            indication_map[ind_name].append({
                "name": name,
                "slug": slug,
                "url": f"/drugs/{re.sub(r"[\W_]+", "-", slug).strip("-").lower()}/",  # Jekyll :name 會把 _ 轉成 -（2026-10-16）
                "score": round(score * 100, 2),
                "level": level,
                "original": original_indication
            })

        drugs.append({
            "name": name,
            "slug": slug,
            "url": f"/drugs/{re.sub(r"[\W_]+", "-", slug).strip("-").lower()}/",  # Jekyll :name 會把 _ 轉成 -（2026-10-16）
            "brands": brand_names,
            "original": original_indication,
            "level": best_level,
            "indications": indications
        })

    # Build indication index
    indications = []
    for ind_name, ind_drugs in indication_map.items():
        # Sort drugs by evidence level, then by score
        sorted_drugs = sorted(
            ind_drugs,
            key=lambda x: (level_order.get(x["level"], 5), -x["score"])
        )

        best_level = sorted_drugs[0]["level"] if sorted_drugs else "L5"

        indications.append({
            "name": ind_name,
            "count": len(sorted_drugs),
            "level": best_level,
            "drugs": sorted_drugs
        })

    # Sort indications by drug count (descending)
    indications.sort(key=lambda x: -x["count"])

    return {
        "generated": date.today().isoformat(),
        "drug_count": len(drugs),
        "indication_count": len(indications),
        "drugs": drugs,
        "indications": indications
    }


def main():
    print("=" * 60)
    print("Generating Search Index")
    print("=" * 60)

    # Load all bundles
    bundles = load_all_bundles()
    print(f"Loaded {len(bundles)} drug bundles")

    # Build search index
    index = build_search_index(bundles)
    print(f"Built index with {index['drug_count']} drugs and {index['indication_count']} indications")

    # Ensure output directory exists
    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Write output
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=2)

    print(f"Output written to: {OUTPUT_FILE}")

    # Show sample data
    print("\nSample drugs:")
    for drug in index["drugs"][:3]:
        print(f"  - {drug['name']} ({drug['level']}): {len(drug['indications'])} indications")
        if drug['brands']:
            print(f"    Brands: {', '.join(drug['brands'])}")

    print("\nSample indications:")
    for ind in index["indications"][:3]:
        print(f"  - {ind['name']} ({ind['level']}): {ind['count']} drugs")


def _prune_search_index():
    """把 docs/_drugs 裡不存在、或自己標了 search_exclude 的頁面，從搜尋索引移除。

    索引是由 data/processed 的預測檔生成的，跟頁面是否存在無關，所以會出現
    指向不存在頁面的 entry（死連結），以及薄內容頁佔據搜尋結果。這裡在寫檔後
    以頁面為準做一次收斂。
    """
    import json as _json
    import re as _re
    from pathlib import Path as _Path

    idx_path = _Path("docs/data/search-index.json")
    drugs_dir = _Path("docs/_drugs")
    if not idx_path.exists() or not drugs_dir.is_dir():
        return

    try:
        idx = _json.loads(idx_path.read_text(encoding="utf-8"))
    except Exception:
        return
    if not isinstance(idx, dict) or not isinstance(idx.get("drugs"), list):
        return

    _cache = {}

    def _visible(slug):
        if not slug:
            return False
        if slug in _cache:
            return _cache[slug]
        page = drugs_dir / f"{slug}.md"
        ok = page.exists()
        if ok:
            head = page.read_text(encoding="utf-8", errors="replace")[:2000]
            if _re.search(r"^(search_exclude|noindex):\s*true", head, _re.M | _re.I):  # 2026-10-17：noindex 頁也不進索引
                ok = False
        _cache[slug] = ok
        return ok

    before = len(idx["drugs"])
    idx["drugs"] = [d for d in idx["drugs"] if _visible(d.get("slug"))]

    inds = idx.get("indications")
    if isinstance(inds, list):
        kept = []
        for ind in inds:
            refs = ind.get("drugs")
            if isinstance(refs, list):
                refs = [r for r in refs if _visible(r.get("slug"))]
                if not refs:
                    continue
                ind["drugs"] = refs
                ind["drug_count"] = len(refs)
            kept.append(ind)
        idx["indications"] = kept
        idx["indication_count"] = len(kept)

    idx["drug_count"] = len(idx["drugs"])
    idx_path.write_text(_json.dumps(idx, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"  Pruned search index: {before} -> {len(idx['drugs'])} drugs")


def _sync_levels_from_pages():
    """藥物層的 level 以藥物頁頁首（front matter evidence_level）為準（2026-10-04 補）。

    頁首等級由產線依「快速總覽」證據等級列確定性重算（src/twtxgnn/regulatory/page_format.py），
    是全站顯示的等級；bundle 算的是各適應症自己的等級，留在 indications[].level 不動。
    沒有 bundle 也能單獨跑：python3 scripts/generate_search_index.py --levels-from-pages
    """
    import json as _json
    import re as _re
    from pathlib import Path as _Path

    idx_path = _Path("docs/data/search-index.json")
    drugs_dir = _Path("docs/_drugs")
    if not idx_path.exists():
        return
    raw = idx_path.read_text(encoding="utf-8")
    idx = _json.loads(raw)
    compact = "\n" not in raw.strip()  # 已被壓成一行的索引維持一行，避免整檔改格式
    changed = 0
    for d in idx.get("drugs", []):
        page = drugs_dir / f"{d.get('slug')}.md"
        if not page.exists():
            continue
        # 2026-11-03：主預測重審撤回的頁頁首是 N/A（page_format.target_level），也要同步
        m = _re.search(r"^evidence_level:[ \t]*(L[1-5]|N/A)", page.read_text(encoding="utf-8")[:2000], _re.M)
        if m and d.get("level") != m.group(1):
            d["level"] = m.group(1)
            changed += 1
    out = (_json.dumps(idx, ensure_ascii=False, separators=(",", ":")) if compact
           else _json.dumps(idx, ensure_ascii=False, indent=2))
    idx_path.write_text(out, encoding="utf-8")
    print(f"  Synced drug levels from pages: {changed} changed")


def _drop_withdrawn():
    """重審撤回的預測（docs/_data/drug_reviews.json verdict=withdraw）從索引拿掉（2026-11-03 用戶決定）。

    drugs[].indications 刪掉該筆；indications 反查表刪掉該藥，沒有藥的適應症整筆刪除並更新計數。
    其他欄位與格式（一行或縮排）不動。沒有 bundle 也能跑（--levels-from-pages 時同樣執行）。
    """
    import json as _json
    from pathlib import Path as _Path

    idx_path = _Path("docs/data/search-index.json")
    if not idx_path.exists():
        return
    table = _W.load()
    raw = idx_path.read_text(encoding="utf-8")
    idx = _json.loads(raw)
    gone = set()
    for d in idx.get("drugs", []):
        keep = []
        for ind in d.get("indications") or []:
            if _W.is_withdrawn(table, d.get("slug"), ind.get("name")):
                gone.add((d.get("slug"), ind.get("name")))
            else:
                keep.append(ind)
        if "indications" in d:
            d["indications"] = keep
    inds = idx.get("indications")
    if isinstance(inds, list):
        kept = []
        for ind in inds:
            refs = ind.get("drugs")
            if isinstance(refs, list):
                new = [r for r in refs if (r.get("slug"), ind.get("name")) not in gone
                       and not _W.is_withdrawn(table, r.get("slug"), ind.get("name"))]
                if len(new) != len(refs):
                    if not new:
                        continue
                    ind["drugs"] = new
                    for k in ("drug_count", "count"):
                        if k in ind:
                            ind[k] = len(new)
            kept.append(ind)
        idx["indications"] = kept
        if "indication_count" in idx:
            idx["indication_count"] = len(kept)
    compact = "\n" not in raw.strip()
    out = (_json.dumps(idx, ensure_ascii=False, separators=(",", ":")) if compact
           else _json.dumps(idx, ensure_ascii=False, indent=2))
    idx_path.write_text(out, encoding="utf-8")
    print(f"  Dropped withdrawn predictions: {len(gone)}")


def _page_original(text: str) -> str:
    """藥物頁上的原適應症（2026-11-25 第七輪，用戶決定）：快速總覽「原適應症」格；沒有這格時用 front matter
    description 的「原適應症：…」；都沒有（已知用途頁）就是空字串。查核紀錄更正過的原適應症在頁面上已套用，
    所以讀頁面就跟頁面一致；以前取自證據包 drug.original_indications（10-03 前的舊收錄，常是別的藥的適應症）。"""
    import re as _re
    m = _re.search(r"^\|\s*原適應症\s*\|(.*)\|\s*$", text, _re.M)
    if m:
        val = m.group(1)
    else:
        fm = text.split("\n---", 1)[0] if text.startswith("---") else ""
        m = _re.search(r'^description:\s*"?(.*?)"?\s*$', fm, _re.M)
        m2 = _re.search(r"原適應症[：:]\s*(.+)$", m.group(1)) if m else None
        val = m2.group(1) if m2 else ""
    val = _re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", val)
    val = _re.sub(r"</?[A-Za-z][^>]*>", " ", val).replace("**", "")
    val = _re.sub(r"\s+", " ", val).strip()
    return val[:50] + "..." if len(val) > 50 else val


def _sync_originals_from_pages():
    """drugs[].original 與 indications[].drugs[].original 一律改成藥物頁上的原適應症（見 _page_original）。
    沒有 bundle 也能跑（--levels-from-pages 時同樣執行）；頁面不存在的藥不動。"""
    import json as _json
    from pathlib import Path as _Path

    idx_path = _Path("docs/data/search-index.json")
    drugs_dir = _Path("docs/_drugs")
    if not idx_path.exists():
        return
    raw = idx_path.read_text(encoding="utf-8")
    idx = _json.loads(raw)
    cache = {}

    def orig(slug):
        if slug not in cache:
            page = drugs_dir / f"{slug}.md"
            cache[slug] = _page_original(page.read_text(encoding="utf-8")) if page.exists() else None
        return cache[slug]

    changed = 0
    for d in idx.get("drugs", []):
        o = orig(d.get("slug"))
        if o is not None and d.get("original") != o:
            d["original"] = o
            changed += 1
    for ind in idx.get("indications") or []:
        for r in ind.get("drugs") or []:
            o = orig(r.get("slug"))
            if o is not None and "original" in r and r["original"] != o:
                r["original"] = o
                changed += 1
    compact = "\n" not in raw.strip()
    out = (_json.dumps(idx, ensure_ascii=False, separators=(",", ":")) if compact
           else _json.dumps(idx, ensure_ascii=False, indent=2))
    idx_path.write_text(out, encoding="utf-8")
    print(f"  Synced original indications from pages: {changed} changed")


_main_before_prune = main


def main():
    import sys as _sys
    if "--levels-from-pages" not in _sys.argv:
        _main_before_prune()
        _prune_search_index()
    _drop_withdrawn()
    _sync_levels_from_pages()
    _sync_originals_from_pages()
    _news_after_index()


def _news_after_index():
    """2026-12-02：搜尋索引的預測變了，新聞比對跟著更新——新的預測病名用 claude CLI 補在地同義詞（只問沒處理過的，
    scripts/build_news_synonyms.py），再重算新聞關鍵字的藥物連結（scripts/news_links.py）。
    claude CLI 不能用時印 ✗，check_seo_docs.py 會擋「有預測病名還沒處理」，不會靜默略過。"""
    import sys as _sys
    _sys.path.insert(0, str(Path(__file__).resolve().parent))
    try:
        import build_news_synonyms as _bns
        _bns.main([])
    except Exception as _e:  # noqa: BLE001
        print(f"  ✗ 新聞同義詞自動步驟失敗：{_e}")
    try:
        import news_links as _nl
        _nl.main([])
    except Exception as _e:  # noqa: BLE001
        print(f"  ✗ 新聞關鍵字藥物連結重算失敗：{_e}")


if __name__ == "__main__":
    main()
