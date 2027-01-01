#!/usr/bin/env python3
"""docs 的 SEO 結構守門 —— 給 seo-ops 反思／大腦的自動改動當 gate。

為什麼需要這支（2026-09-22 建）：
  本站 docs/ 由 GitHub Pages 建置，主機上沒有 ruby／bundler／jekyll，也沒有 lychee，
  所以沒有任何可在本機執行的建置或連結檢查。而 seo-ops 的紅線是「開了自動改動就必須
  有 gates，且 gate 要與該層的 scope 相關」。這支只查「reflect/brain 的 scope 改壞了
  卻不會有畫面症狀」的那幾件事：

    1. 關鍵 permalink 還在（改掉或刪掉 permalink＝該網址靜默 404，站內連結與 llms.txt
       仍指向舊網址，Google 那邊變成整頁消失）。
    2. llms.txt／llms-full.txt 列的自站網址都對得上實際 permalink（AI 引用的入口清單）。
    3. head_custom.html 的 GA4 評量 ID 還在、script 標籤成對、每個 ld+json 區塊仍是
       合法 JSON（結構化資料壞掉不會影響版面，只會讓 rich result 消失）。
    4. docs/*.md 的站內連結指到存在的 permalink 或實際檔案。
       permalink 含 collection 文件（_drugs/、_news/）：照 _config.yml 的
       `permalink: /drugs/:name/` 樣板＋Jekyll slugify 推導（2026-10-03 補）。
    6. 藥物頁的許可證字號都屬於該藥（TFDA 快照）、許可證表是程式產生的、張數一致、
       沒有產線開場白與「Evidence Pack」用語；被 superseded 的查核紀錄確認屬於本藥的字號
       （asserted_license_ids）必須都在程式表裡（2026-10-03 補）。
    7. 藥物頁頁首等級＝快速總覽證據等級列的最高等級（主預測重審撤回時＝其他預測表保留的最高等級，沒有就 N/A，2026-11-03 補）；
       front matter description 提到的「證據等級 Lx」＝頁首等級（2026-11-03 補）；
       重審撤回的預測不在 search-index 與 FHIR（7d，2026-11-03 補）；FHIR 的 MedicationKnowledge 等級＝頁首、
       Bundle／metadata 數字＝實際檔案（7e，2026-11-03 補）；表格前後不缺空行（表格後 2026-11-03 補）；吃等級的衍生檔與頁首一致；
       不能用 Liquid 的寫死藥物數／等級分布等於 drug_stats.json（2026-10-04 補）。
    5. docs/_data/drug_reviews.json 的人工查核紀錄（更正／加註／待重審／附來源段落）
       都還套在藥物頁上（產線重產會蓋掉；修法：python3 scripts/apply_drug_reviews.py）。
    8. docs/nav-*.md、evidence-*.md、drugs.md 不寫死該由 drug_stats.json 來的藥物總數、等級分布條寬度、等級藥物數（2026-11-03）。
    9. llms.txt／llms-full.txt 範例藥物行「名稱 (Lx): 網址」的標籤＝藥物頁 evidence_level，且不指向轉址／noindex／不存在的頁（2026-11-03）。
    10. llms.txt／llms-full.txt 的本站資料區塊（site-data）剛好一個、等級分布＝drug_stats.json、資料集網址出現在本站 sources 頁（2026-11-04）。
    11. docs/_data/hreflang.json 裡本站自己的頁（說明頁等，藥物頁除外）存在、不是 noindex／轉址頁、組裡有自我參照、沒有 x-default（2026-11-04）。
    13. docs/_data/ddi_sources.json＝.github/ddi-versions.json 的 site_data；頁面的 DDInter／GtoPdb 數字與版本用 Liquid 讀它（scripts/sync_ddi_sources.py，2026-11-05）。
    14. FHIR metadata（docs/fhir/metadata*）的在地欄位：jurisdiction 國碼＝本站 ISO 3166-1 alpha-2、不出現別站國名／代號、網址在本站網域、非中日文站不含漢字（2026-11-06）。
    15. docs/fhir 所有檔的 jurisdiction 國碼＝本站、含 txgnn／github.io 的網址在本站網域；metadata 與 metadata.json 內容相同、只宣稱 read（2026-11-06）。
  16. 公開藥物頁寫「作用機轉資料不可得」的，有附出處的作用機轉紀錄（drug_reviews.json action=mechanism）
      或列在待查清單（source＝mechanism of action，附補不到的原因）（scripts/build_mechanism_reviews.py）（2026-11-19）。

用法：python3 scripts/check_seo_docs.py      # 非零＝不通過
"""
import json
import re
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
GA4_ID = "G-W7ZNBYKJHJ"
SITE = "https://twtxgnn.yao.care"

# 這些網址是 llms.txt 對外宣告的入口與導覽骨架，少一個就是站台結構被改壞。
CRITICAL = ["/", "/drugs/", "/methodology/", "/guide/", "/sources/", "/downloads/",
            "/about/", "/news/", "/nav-drugs/", "/nav-safety/", "/nav-help/", "/nav-resources/"]

errors = []


def redirect_paths(text):
    """front matter 的 redirect_from 清單（jekyll-redirect-from 產的舊網址，實測線上回 200）。"""
    if not text.startswith("---"):
        return []
    end = text.find("\n---", 3)
    if end < 0:
        return []
    out, collecting = [], False
    for line in text[3:end].splitlines():
        if re.match(r"^redirect_from:\s*$", line):
            collecting = True
            continue
        if collecting:
            m = re.match(r"^\s*-\s*(\S+)\s*$", line)
            if m:
                out.append(m.group(1).strip('"').strip("'"))
                continue
            collecting = False
        m = re.match(r"^redirect_from:\s*(\S+)\s*$", line)
        if m:
            out.append(m.group(1).strip('"').strip("'"))
    return out


def front_matter(text):
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end < 0:
        return {}
    out = {}
    for line in text[3:end].splitlines():
        m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if m:
            out[m.group(1)] = m.group(2).strip().strip('"').strip("'")
    return out


# 收集全站 permalink
permalinks = set()
redirects = set()          # jekyll-redirect-from 的舊網址也是有效目標
for md in DOCS.rglob("*.md"):
    text = md.read_text(encoding="utf-8", errors="replace")
    fm = front_matter(text)
    if fm.get("permalink"):
        permalinks.add(fm["permalink"].rstrip("/") + "/" if fm["permalink"] != "/" else "/")
    redirects.update(redirect_paths(text))


def jekyll_slugify(s):
    """Jekyll Utils.slugify 的預設模式：非英數（含底線）連成一個 '-'、去頭尾 '-'、轉小寫。
    實測線上 /drugs/magnesium-sulfate/ 回 200、/drugs/magnesium_sulfate/ 回 404（檔名 magnesium_sulfate.md）。"""
    return re.sub(r"[\W_]+", "-", s).strip("-").lower()


def collection_rules():
    """從 _config.yml 的 collections: 區塊讀 {名稱: permalink 樣板}，只取 output: true 的。
    本機無 PyYAML，用縮排解析；只認得這種兩層結構，讀不到就回空（不影響其他檢查）。"""
    cfg = DOCS / "_config.yml"
    if not cfg.exists():
        return {}
    rules, cur, inside = {}, None, False
    for line in cfg.read_text(encoding="utf-8", errors="replace").splitlines():
        if re.match(r"^collections:\s*$", line):
            inside = True
            continue
        if not inside:
            continue
        if line.strip() == "" or line.lstrip().startswith("#"):
            continue
        if not line.startswith(" "):
            break
        m = re.match(r"^  ([A-Za-z_][\w-]*):\s*$", line)
        if m:
            cur = m.group(1)
            rules[cur] = {}
            continue
        m = re.match(r"^\s{4,}(output|permalink):\s*(\S+)\s*$", line)
        if m and cur:
            rules[cur][m.group(1)] = m.group(2).strip('"').strip("'")
    return {k: v["permalink"] for k, v in rules.items()
            if v.get("output") == "true" and v.get("permalink")}


# collection 文件（_drugs 等）的網址：照 _config.yml 的 permalink 樣板推導，
# 文件自己的 front matter permalink 優先（上面已收）。2026-10-03 補：之前漏掉這塊，
# nct-lookup.md／tw-availability.md 連到 /drugs/* 的 672 條連結全被誤判成斷連結。
for cname, pattern in collection_rules().items():
    if re.search(r":(?!name\b)\w+", pattern):
        errors.append(f"_config.yml collection {cname} 的 permalink {pattern} 含本 gate 不認得的變數（只支援 :name），請擴充 check_seo_docs.py")
        continue
    for f in (DOCS / f"_{cname}").glob("*"):
        if f.suffix not in (".md", ".markdown", ".html"):
            continue
        text = f.read_text(encoding="utf-8", errors="replace")
        if front_matter(text).get("permalink"):
            continue
        url = pattern.replace(":name", jekyll_slugify(f.stem))
        permalinks.add(url if url.endswith("/") else url + "/")

# 1) 關鍵 permalink
for p in CRITICAL:
    if p not in permalinks:
        errors.append(f"關鍵 permalink 消失：{p}（llms.txt 與導覽都指向它）")

# 2) llms.txt 內的自站網址
for name in ("llms.txt", "llms-full.txt"):
    f = DOCS / name
    if not f.exists():
        errors.append(f"{name} 不存在（AI 引用入口清單）")
        continue
    for url in re.findall(r"https?://[^\s)\]]+", f.read_text(encoding="utf-8", errors="replace")):
        if not url.startswith(SITE):
            continue
        path = url[len(SITE):] or "/"
        path = path.split("#")[0].split("?")[0]
        if not path.endswith("/"):
            path += "/"
        if path not in permalinks:
            errors.append(f"{name} 指向不存在的網址：{url}")

# 3) head_custom.html
head = DOCS / "_includes" / "head_custom.html"
if not head.exists():
    errors.append("_includes/head_custom.html 不存在（GA4 與全部結構化資料都在裡面）")
else:
    t = head.read_text(encoding="utf-8", errors="replace")
    if GA4_ID not in t:
        errors.append(f"head_custom.html 不再含 GA4 評量 ID {GA4_ID}（改壞了不會有畫面症狀，數據直接歸零）")
    if t.count("<script") != t.count("</script>"):
        errors.append(f"head_custom.html 的 script 標籤不成對（{t.count('<script')} 開 / {t.count('</script>')} 閉）")
    blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', t, re.S)
    if not blocks:
        errors.append("head_custom.html 找不到任何 ld+json 區塊（結構化資料全失）")
    for i, b in enumerate(blocks, 1):
        try:
            # 未加引號的 {{ … | jsonify }} 會輸出合法 JSON 值，驗證時以字串代入（2026-10-17）
            json.loads(re.sub(r'(:\s*)\{\{[^}]*\}\}', r'\1"x"', b))
        except Exception as e:
            errors.append(f"head_custom.html 第 {i} 個 ld+json 不是合法 JSON：{e}")

# 4) docs/*.md 的站內連結
for md in sorted(DOCS.glob("*.md")):
    text = md.read_text(encoding="utf-8", errors="replace")
    for link in re.findall(r"\]\((/[^)\s]*)\)", text):
        path = link.split("#")[0].split("?")[0]
        if not path or path.startswith("/assets/"):
            continue
        if path in permalinks or (path.rstrip("/") + "/") in permalinks:
            continue
        if path in redirects or path.rstrip("/") in redirects:
            continue
        if (DOCS / path.lstrip("/")).exists():
            continue
        errors.append(f"{md.name} 的站內連結指不到東西：{link}")

# 5) 藥物頁人工查核紀錄（docs/_data/drug_reviews.json）都還套在頁面上（2026-10-03 補）：
#    藥物頁是產線重產的，重產會蓋掉更正與加註；沒重套就擋下。
sys.path.insert(0, str(Path(__file__).resolve().parent))
from apply_drug_reviews import check_errors  # noqa: E402
errors.extend(check_errors())

# 6) 藥物頁的許可證字號與張數（2026-10-03 補）：每個許可證字號都必須是該藥主成分相符的 TFDA
#    許可證（依 snapshots/tfda_licenses.json.gz）；許可證表必須是程式產生的區塊、張數與快照一致；
#    不得殘留產線開場白或「Evidence Pack」內部用語。修法：python3 scripts/regenerate_tfda_tables.py
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from twtxgnn.regulatory import tfda_licenses as _T  # noqa: E402
from twtxgnn.regulatory.page_postprocess import strip_preamble as _strip  # noqa: E402
_snap = (_T.load_snapshot().get("drugs") or {})
for md in sorted((DOCS / "_drugs").glob("*.md")):
    text = md.read_text(encoding="utf-8", errors="replace")
    if 'http-equiv="refresh"' in text:
        continue  # 轉址頁（2026-10-17）
    entry = _snap.get(md.stem)
    if entry is None:
        errors.append(f"{md.name}：TFDA 許可證快照沒有這一頁（跑 scripts/regenerate_tfda_tables.py）")
        continue
    lics = entry["licenses"]
    bad = _T.validate_page(text, {x["id"] for x in lics})
    if bad:
        errors.append(f"{md.name}：頁面上有不屬於本藥（或 TFDA 查無）的許可證字號 {bad[:5]}")
    if _T.BEGIN not in text:
        errors.append(f"{md.name}：許可證表不是程式產生的區塊")
    m = re.search(r"^\|\s*許可證數\s*\|([^|\n]*)\|", text, re.M)
    if m and m.group(1).strip() != _T.count_text(_T.summarize(lics)):
        errors.append(f"{md.name}：「許可證數」與 TFDA 快照不符（{m.group(1).strip()}）")
    if _strip(text) != text:
        errors.append(f"{md.name}：報告開頭殘留產線開場白")
    if "Evidence Pack" in text:
        errors.append(f"{md.name}：殘留「Evidence Pack」內部用語")
# 6b) 被 superseded 的查核紀錄寫明「屬於本藥」的字號，程式表必須包含（防比對漏同義名把錯寫回去）
_rev = DOCS / "_data" / "drug_reviews.json"
if _rev.exists():
    for _r in json.loads(_rev.read_text(encoding="utf-8"))["records"]:
        _ids = set(_r.get("asserted_license_ids") or [])
        _entry = _snap.get(_r["file"][:-3])
        if _ids and _entry is not None:
            _miss = _ids - {x["id"] for x in _entry["licenses"]}
            if _miss:
                errors.append(f"{_r['file']}：查核紀錄 {_r['id']} 確認屬於本藥的字號 {sorted(_miss)} 不在程式產生的許可證表裡"
                              "（比對規則漏了同義名？補 config/tfda_synonyms.json 後重跑 scripts/regenerate_tfda_tables.py）")

# 7) 藥物頁格式（2026-10-04 補）：頁首等級（front matter evidence_level、parent、頁首「證據等級」列）
#    必須等於「快速總覽」證據等級列的最高等級；表格第一列前面、最後一列後面必須是空行（否則 kramdown 排成純文字）。
#    規則與修法都在 src/twtxgnn/regulatory/page_format.py；修法：python3 scripts/regenerate_tfda_tables.py
from twtxgnn.regulatory import page_format as _F  # noqa: E402
for md in sorted((DOCS / "_drugs").glob("*.md")):
    text = md.read_text(encoding="utf-8", errors="replace")
    if 'http-equiv="refresh"' in text:
        continue  # 轉址頁（2026-10-17）
    for e in _F.header_problems(text):
        errors.append(f"{md.name}：頁首等級與快速總覽不一致：{e}")
    for e in _F.description_level_problems(text):  # 2026-11-03：description 的等級＝頁首等級
        errors.append(f"{md.name}：{e}")
    for e in _F.table_spacing_problems(text):
        errors.append(f"{md.name}：{e}")
# 7b) 吃等級的衍生檔要跟頁首一致（重產頁面後忘了重產衍生檔就擋）
_fm_level = {}
for md in (DOCS / "_drugs").glob("*.md"):
    _head = md.read_text(encoding="utf-8", errors="replace")[:2000]
    _m = re.search(r"^evidence_level:[ \t]*(L[1-5]|N/A)", _head, re.M)
    if _m and not re.search(r"^noindex:[ \t]*true", _head, re.M):  # noindex 頁不進衍生檔（2026-10-17）
        _fm_level[md.stem] = _m.group(1)
_DERIVED = [("_data/drug_stats.json", "all_drugs", "level", "scripts/generate_drug_stats.py"),
            ("data/drugs.json", "drugs", "evidence_level", "scripts/generate_data_exports.py"),
            ("downloads/twtxgnn_drugs_summary.json", "drugs", "evidence_level", "scripts/generate_download_data.py"),
            ("data/search-index.json", "drugs", "level", "scripts/generate_search_index.py --levels-from-pages")]
def _slug_of(r):
    if r.get("slug"):
        return r["slug"]
    _u = re.match(r"/drugs/([^/]+)/", r.get("url") or "")
    return _u.group(1) if _u else None


for _rel, _key, _fld, _fix in _DERIVED:
    _f = DOCS / _rel
    if not _f.exists():
        continue
    _rows = {_slug_of(r): r for r in (json.loads(_f.read_text(encoding="utf-8")).get(_key) or [])}
    _bad = sorted(s for s, r in _rows.items() if s in _fm_level and r.get(_fld) != _fm_level[s])
    _missing = sorted(set(_fm_level) - set(_rows))
    if _bad or _missing:
        errors.append(f"{_rel}：等級與藥物頁頁首不一致 {_bad[:5]}、缺 {_missing[:5]}（跑 {_fix}）")

# 7d) 重審撤回的預測（drug_reviews.json verdict=withdraw）不能留在搜尋索引與 FHIR（2026-11-03 用戶決定）
from twtxgnn.regulatory import withdrawn as _Wd  # noqa: E402
_wd = _Wd.load()
_si = DOCS / "data" / "search-index.json"
if _wd and _si.exists():
    _left = sorted((d.get("slug"), i.get("name")) for d in json.loads(_si.read_text(encoding="utf-8")).get("drugs", [])
                   for i in d.get("indications") or [] if _Wd.is_withdrawn(_wd, d.get("slug"), i.get("name")))
    if _left:
        errors.append(f"search-index.json 仍有重審撤回的預測 {_left[:5]}（跑 scripts/generate_search_index.py --levels-from-pages）")
if _wd and (DOCS / "fhir" / "ClinicalUseDefinition").is_dir():
    sys.path.insert(0, str(DOCS.parent / "scripts"))
    from generate_fhir_resources import _cud_key  # noqa: E402
    _left = sorted(f.name for f in (DOCS / "fhir" / "ClinicalUseDefinition").glob("*.json")
                   if _Wd.is_withdrawn(_wd, *_cud_key(json.loads(f.read_text(encoding="utf-8")))))
    _b = DOCS / "fhir" / "Bundle" / "all-predictions.json"
    if _b.exists():
        _left += sorted(e["resource"].get("id", "") for e in json.loads(_b.read_text(encoding="utf-8")).get("entry", [])
                        if e.get("resource", {}).get("resourceType") == "ClinicalUseDefinition"
                        and _Wd.is_withdrawn(_wd, *_cud_key(e["resource"])))
    if _left:
        errors.append(f"FHIR 仍有重審撤回的預測 {_left[:5]}（跑 scripts/generate_fhir_resources.py --prune-withdrawn）")

# 7e) FHIR 不能跟頁面、實際檔案脫節（2026-11-03 用戶決定）：MedicationKnowledge 等級＝藥物頁頁首（含 N/A）、不含 noindex／轉址頁的藥、
#     Bundle 與資源檔一致且 total＝entry 數、metadata 的藥物數／適應症數＝檔案數
if (DOCS / "fhir" / "MedicationKnowledge").is_dir():
    sys.path.insert(0, str(DOCS.parent / "scripts"))
    from generate_fhir_resources import fhir_problems as _fhir_problems  # noqa: E402
    errors.extend(f"FHIR：{e}（跑 scripts/generate_fhir_resources.py --sync-from-files）"
                  for e in _fhir_problems(DOCS / "fhir", DOCS / "_drugs"))

# 7c) 不能用 Liquid 的寫死藥物數／等級分布（front matter description、ld+json numberOfItems、README、CITATION…）
#     必須等於 drug_stats.json（2026-10-04 補）。清單與修法：scripts/generate_drug_stats.py 的 COUNT_SPOTS。
from generate_drug_stats import count_spot_problems as _count_spots  # noqa: E402
_stats_path = DOCS / "_data" / "drug_stats.json"
if _stats_path.exists():
    _stats = json.loads(_stats_path.read_text(encoding="utf-8"))
    # 2026-10-28：已知用途頁（evidence_level N/A）也是公開藥物報告，總數要算進去
    # 2026-11-03：_fm_level 已含 N/A 頁（主預測重審撤回的頁也是 N/A），衍生檔一併比對
    _n_public = len(_fm_level)
    if _stats.get("total_drugs") != _n_public:
        errors.append(f"drug_stats.json total_drugs={_stats.get('total_drugs')}，藥物頁 {_n_public} 頁（跑 scripts/generate_drug_stats.py）")
    errors.extend(f"寫死的藥物數：{e}（跑 scripts/generate_drug_stats.py）" for e in _count_spots(_stats))
# 8) 導覽頁與等級列表頁不得寫死該由 docs/_data/drug_stats.json 來的數字（2026-11-03 補）：
#    docs/nav-*.md 的藥物／報告總數、等級分布條（dist-high／dist-medium／dist-low）的寬度、等級卡片的藥物數，
#    以及 nav-*.md、evidence-*.md、drugs.md 等級表（| L1-L2 | 數字 |）的藥物數。nav-*.md 曾被自動化層寫入
#    寫死的數字後過期（MyTxGNN 2026-11-03：寫 799 份、14%／5%／81%，實際 606 份）。
#    修法：內文改用 Liquid 讀 site.data.drug_stats（total_drugs、level_counts，百分比在 Liquid 裡算）；
#    front matter description 不能用 Liquid，不寫數字（非寫不可就列進 scripts/generate_drug_stats.py 的 COUNT_SPOTS 由它同步）。
import generate_drug_stats as _gds_nav  # noqa: E402
_NAV_W = (r"(?:drugs?|medicines?|medications?|ubat|medicamentos?|fármacos?|farmacos?|arzneimittel\w*|lægemidl\w*|"
          r"geneesmiddel\w*|läkemed\w*|legemid\w*|lääk\w*|médicaments?|farmaci|藥物?|药物?|薬|医薬品|약물|의약품|ยา|أدوية|دواء|"
          r"reports?|relatórios?|informes?|rapports?|berichte\w*|rapporter|rapporten|rapporti|laporan|รายงาน|レポート|報告|报告|보고서)")
_NAV_N = r"(?<![A-Za-z\d.,/#:\-])(\d{1,3}(?:[,.]\d{3})+|\d{2,5})(?![A-Za-z\d%.,/])"
_NAV_HARD = re.compile(_NAV_N + r"[^\d\n]{0,12}?" + _NAV_W + "|" + _NAV_W + r"[^\d\n]{0,40}?" + _NAV_N, re.I)
_NAV_MASK = re.compile(r"\{\{.*?\}\}|\{%.*?%\}|<[^>\n]*>|https?://\S+|&#?\w+;", re.S)
_NAV_BAR = re.compile(r"<[^>]*\bdist-(?:high|medium|low|l[1-5])\b[^>]*>", re.I)
_NAV_CARD = re.compile(r'class="drug-card-count">\s*([\d][\d,.]*)\s*<', re.I)
_NAV_LVROW = re.compile(r"^\|\s*\**L[1-5](?:\s*[-–~]\s*L[1-5])?\**\s*\|\s*\**(\d[\d,.]*)\**\s*\|", re.M)
_nav_spots = {}
for _sp in _gds_nav.COUNT_SPOTS:
    _nav_spots.setdefault(_sp[0], []).append(_sp[1])
for _f in sorted(DOCS.glob("nav-*.md")) + sorted(DOCS.glob("evidence-*.md")) + [DOCS / "drugs.md"]:
    if not _f.exists():
        continue
    _t = _f.read_bytes().decode("utf-8", errors="replace")
    _ln = lambda i: _t.count("\n", 0, i) + 1  # noqa: E731
    _bad = []
    for _m in _NAV_BAR.finditer(_t):
        _w = re.search(r"width:\s*([^;\"']+)", _m.group(0))
        if _w and "{{" not in _w.group(1):
            _bad.append(f"{_ln(_m.start())} 行等級分布條寬度寫死 {_w.group(1).strip()}")
    _bad += [f"{_ln(_m.start())} 行等級卡片寫死 {_m.group(1)}" for _m in _NAV_CARD.finditer(_t)]
    _bad += [f"{_ln(_m.start())} 行等級表寫死 {_m.group(1)}" for _m in _NAV_LVROW.finditer(_t)]
    if _f.name.startswith("nav-") and _f.name != "nav-safety.md":  # nav-safety 的數字是 DDInter 等安全性資料集的規模，不是 drug_stats
        _skip = [(_m.start(), _m.end()) for _p in _nav_spots.get(f"docs/{_f.name}", [])
                 for _m in re.finditer(_p, _t, re.M)]  # COUNT_SPOTS 管的位置（腳本同步）不算
        _masked = _NAV_MASK.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), _t)
        for _m in _NAV_HARD.finditer(_masked):
            _num = (_m.group(1) or _m.group(2)).replace(",", "").replace(".", "")
            if int(_num) < 50 or 1990 <= int(_num) <= 2099 or any(a <= _m.start() < b for a, b in _skip):
                continue  # 個位數／每藥前 N 筆之類的小數字、年份不是藥物總數
            _bad.append(f"{_ln(_m.start())} 行寫死的藥物／報告數「{' '.join(_m.group(0).split())}」")
    errors.extend(f"{_f.name}：{b}（改用 site.data.drug_stats 的 Liquid；description 不寫數字）" for b in _bad)

# 8b) 首頁 index.md 內文不得寫死 drug_stats.json 的藥物總數、預測適應症數（2026-11-04 補）：
#    首頁曾寫死「704 個預測適應症」（實際 1,995）、亮點表寫死已重審過的等級。修法：改用 Liquid 讀 site.data.drug_stats
#    （total_drugs、total_indications、level_counts）；front matter description 的數字列在 scripts/generate_drug_stats.py 的 COUNT_SPOTS。
#    DDI／DDSI 等安全性資料集的筆數不是 drug_stats，不在此列（只擋等於 total_drugs／total_indications 的數字）。
_idx = DOCS / "index.md"
if _idx.exists():
    _ds_now = json.loads((DOCS / "_data" / "drug_stats.json").read_text(encoding="utf-8"))
    _want_n = {str(_ds_now.get("total_drugs")), str(_ds_now.get("total_indications"))}
    _t = _idx.read_bytes().decode("utf-8", errors="replace")
    _fm = re.match(r"\ufeff?---\r?\n.*?\r?\n---\r?\n", _t, re.S)
    _body0 = _fm.end() if _fm else 0
    _masked = _NAV_MASK.sub(lambda m: re.sub(r"[^\n]", " ", m.group(0)), _t)
    for _m in _NAV_HARD.finditer(_masked, _body0):
        _num = (_m.group(1) or _m.group(2)).replace(",", "").replace(".", "")
        if _num in _want_n:
            errors.append(f"index.md：{_t.count(chr(10), 0, _m.start()) + 1} 行寫死的藥物／適應症數「{' '.join(_m.group(0).split())}」（改用 site.data.drug_stats 的 Liquid）")

# 9) llms.txt／llms-full.txt 的範例藥物行「- 名稱 (Lx): 網址」（2026-11-03 補）：標籤＝該藥物頁 front matter 的
#    evidence_level，且網址指到存在的藥物頁、不是 ID 轉址頁、不是 noindex 頁（藥物頁重新評級後標籤會過期，
#    NZTxGNN 等站曾發生）。修法：母目錄 python3 .claude/sync_llms_descriptions.py <站> 會依頁面同步標籤；
#    指到轉址／noindex／不存在頁的行要人工換一個藥。
_LLM_LINE = re.compile(r"^\s*[-*]\s*(.+?)\s*\((L[1-5]|N/A)\)\s*:\s*(https?://\S+?)\s*$", re.M)
_llm_pages, _llm_prefix = {}, []
for _cn, _pat in collection_rules().items():
    if _cn != "drugs":
        continue
    _llm_prefix.append(_pat.split(":")[0])
    for _f in (DOCS / "_drugs").glob("*.md"):
        _t = _f.read_text(encoding="utf-8", errors="replace")
        _fm = front_matter(_t)
        _u = _fm.get("permalink") or re.sub(r":(name|slug|title)\b", jekyll_slugify(_fm.get("slug") or _f.stem), _pat)
        _llm_pages[_u.rstrip("/") + "/"] = (_fm, 'http-equiv="refresh"' in _t)
for _name in ("llms.txt", "llms-full.txt"):
    _f = DOCS / _name
    if not _f.exists():
        continue
    for _m in _LLM_LINE.finditer(_f.read_text(encoding="utf-8", errors="replace")):
        _url, _lv = _m.group(3), _m.group(2)
        if not _url.startswith(SITE):
            continue
        _path = (_url[len(SITE):].split("#")[0].split("?")[0] or "/").rstrip("/") + "/"
        if not any(_path.startswith(p) for p in _llm_prefix):
            continue  # 不是藥物頁（如 /evidence-low/ 的等級說明行）
        if _path not in _llm_pages:
            errors.append(f"{_name}：「{_m.group(1)} ({_lv})」指到不存在的藥物頁 {_url}（換一個藥）")
            continue
        _fm, _refresh = _llm_pages[_path]
        if _fm.get("layout") == "id_redirect" or _refresh or _fm.get("redirect_to"):
            errors.append(f"{_name}：「{_m.group(1)} ({_lv})」指到轉址頁 {_url}（換一個藥）")
        elif _fm.get("noindex", "").lower() == "true":
            errors.append(f"{_name}：「{_m.group(1)} ({_lv})」指到 noindex 頁 {_url}（換一個藥）")
        elif _fm.get("evidence_level", "") != _lv:
            errors.append(f"{_name}：「{_m.group(1)} ({_lv})」標籤與頁面 evidence_level {_fm.get('evidence_level') or '（無）'} 不符"
                          f"（跑母目錄 .claude/sync_llms_descriptions.py）")

# 10) llms.txt／llms-full.txt 的「本站資料」區塊（2026-11-04 補）：<!-- site-data:begin … --> 到 <!-- site-data:end -->，
#    每個 llms 檔剛好一個。等級分布行的 L1–L5、N/A 頁數＝docs/_data/drug_stats.json（N/A＝total_drugs 減 L1–L5 總和），
#    並寫出 total_drugs；資料集行的網址都要出現在本站 sources 頁（資料集要有出處，不在 llms 自創來源）。
#    修法：母目錄 python3 .claude/sync_llms_descriptions.py <站>；資料集行改母目錄 .claude/llms_site_data.tsv（先改 sources 頁）。
_SD_BLOCK = re.compile(r"<!-- site-data:begin\b.*?-->(.*?)<!-- site-data:end -->", re.S)
_sd_stats = json.loads((DOCS / "_data" / "drug_stats.json").read_text(encoding="utf-8"))
_sd_total = int(_sd_stats.get("total_drugs") or 0)
_sd_want = {f"L{_i}": int((_sd_stats.get("level_counts") or {}).get(f"L{_i}", 0)) for _i in range(1, 6)}
_sd_want["N/A"] = _sd_total - sum(_sd_want.values())
_sd_src = "\n".join(_p.read_text(encoding="utf-8", errors="replace")
                    for _p in (DOCS / "sources.md", DOCS / "data-sources.md") if _p.exists())
for _name in ("llms.txt", "llms-full.txt"):
    _f = DOCS / _name
    if not _f.exists():
        continue
    _blocks = _SD_BLOCK.findall(_f.read_text(encoding="utf-8", errors="replace"))
    if len(_blocks) != 1:
        errors.append(f"{_name}：本站資料區塊（site-data）應該剛好 1 個，現在 {len(_blocks)} 個"
                      f"（跑母目錄 .claude/sync_llms_descriptions.py）")
        continue
    _got = {_k: int(_v) for _k, _v in re.findall(r"(?<![\w/])(L[1-5]|N/A) (\d+)\b", _blocks[0])}
    if _got != _sd_want or not re.search(rf"(?<![\d.,]){_sd_total}(?![\d.,])", _blocks[0]):
        errors.append(f"{_name}：本站資料區塊的等級分布 {_got} 與 drug_stats.json {_sd_want}（total_drugs {_sd_total}）"
                      f"不符或沒寫出總數（跑母目錄 .claude/sync_llms_descriptions.py）")
    _urls = re.findall(r"https?://[^\s,;<>()（）]+", _blocks[0])
    if not _urls:
        errors.append(f"{_name}：本站資料區塊沒有資料集下載網址（改母目錄 .claude/llms_site_data.tsv）")
    for _u in _urls:
        if _u not in _sd_src:
            errors.append(f"{_name}：本站資料區塊的資料集網址 {_u} 不在本站 sources 頁"
                          f"（先在 sources 頁寫明出處，再改母目錄 .claude/llms_site_data.tsv）")

# 11) hreflang（2026-11-04 補）：docs/_data/hreflang.json 的 pages 裡本站自己的頁（藥物頁 /drugs/<藥>/ 由母目錄
#    .claude/gen_hreflang_20261029.py 管，這裡不查）要對得上存在的 permalink、不是 noindex／轉址頁，組裡要含本站自己
#    （自我參照），而且不得含 x-default（首頁沒有）。說明頁（privacy／methodology／guide／downloads／about）的組由
#    母目錄 .claude/gen_hreflang_pages.py 產生：頁改成 noindex、刪頁或改 permalink 後，在母目錄重跑它（建表＋--apply）。
_HL_F = DOCS / "_data" / "hreflang.json"
if _HL_F.exists():
    _hl = json.loads(_HL_F.read_text(encoding="utf-8"))
    _hl_base = "https://" + (DOCS / "CNAME").read_text(encoding="utf-8").strip()
    _hl_me = [_i for _i, _s in enumerate(_hl.get("sites", [])) if _s[1].rstrip("/") == _hl_base]
    if len(_hl_me) != 1:
        errors.append(f"_data/hreflang.json 的 sites 表找不到本站 {_hl_base}（在母目錄重跑 .claude/gen_hreflang_pages.py --apply）")
    else:
        _hl_pg = {}  # permalink → (front matter 原文, 內文)
        for _f in DOCS.rglob("*"):
            _rel = _f.relative_to(DOCS).parts
            if _f.suffix not in (".md", ".html") or any(_p.startswith(("_", ".")) or _p in ("vendor", "node_modules", "assets") for _p in _rel[:-1]):
                continue
            _t = _f.read_text(encoding="utf-8", errors="replace")
            _m = re.match(r"\A\ufeff?---\r?\n(.*?)\r?\n---\r?\n", _t, re.S)
            if not _m:
                continue
            _pm = re.search(r'^permalink:\s*"?([^"\s]+)"?\s*$', _m.group(1), re.M)
            if _pm:
                _hl_pg["/" + _pm.group(1).strip("/") + "/" if _pm.group(1).strip("/") else "/"] = (_m.group(1), _t[_m.end():])
            elif _f.name == "index.md" and len(_rel) == 1:
                _hl_pg["/"] = (_m.group(1), _t[_m.end():])
        for _k, _alt in _hl.get("pages", {}).items():
            if _k.startswith("/drugs/") and _k != "/drugs/":
                continue
            if _k not in _hl_pg:
                errors.append(f"_data/hreflang.json 列了 {_k}，本站沒有這個 permalink（在母目錄重跑 .claude/gen_hreflang_pages.py）")
                continue
            _fmt, _body = _hl_pg[_k]
            if (re.search(r"^noindex:\s*true\b", _fmt, re.M) or re.search(r"<meta[^>]+name=[\"']robots[\"'][^>]*noindex", _body, re.I)
                    or re.search(r"^(redirect_to:|layout:\s*id_redirect)", _fmt, re.M) or 'http-equiv="refresh"' in _body[:3000]):
                errors.append(f"_data/hreflang.json 列了 {_k}，但本站這頁是 noindex 或轉址頁，不得列入 hreflang（在母目錄重跑 .claude/gen_hreflang_pages.py）")
            if [_hl_me[0], _k] not in _alt:
                errors.append(f"_data/hreflang.json 的 {_k} 組沒有本站自己（自我參照）")
            if any(str(_hl["sites"][_a[0]][0]).lower() == "x-default" for _a in _alt):
                errors.append(f"_data/hreflang.json 的 {_k} 組有 x-default（首頁沒有，不加）")

# 12) DDInter 筆數（2026-11-05 補）：本站的 DDInter 資料是 ddinter_code_*.csv 8 個下載檔，列數與去重後的藥物配對數記在
#    .github/ddi-versions.json 的 site_data（ddinter_rows、ddinter_unique_pairs；重算方式見 site_data.note）。docs、README.md、CITATION.cff 裡提到 DDInter 或 DDI 的那一行（含後面 3 行，涵蓋 HTML
#    表格分行的 <td>）只能寫這兩個數；DDInter 2.0 網站自己公布的總數（ddi-versions.json 的 ddinter.ddi_total_pairs，該區塊 note 寫明是網站統計、不是本站資料）只在同一行寫明「DDInter 2.0」時放行。
_DDI_NUM = re.compile(r"(?<![\d,.])(\d{3})[,.\u00a0\u202f ](\d{3})(?![\d,.]?\d)")
# 2026-11-05：允許值改讀 .github/ddi-versions.json 的 site_data（ddinter_rows、ddinter_unique_pairs），不在這裡寫死
_ddi_ver = json.loads((DOCS.parent / ".github" / "ddi-versions.json").read_text(encoding="utf-8"))
_ddi_sd = _ddi_ver.get("site_data", {})
_DDI_OK = {_ddi_sd[_k] for _k in ("ddinter_rows", "ddinter_unique_pairs") if isinstance(_ddi_sd.get(_k), int)}
# 2026-11-05：DDInter 2.0 網站統計的放行值也改讀 ddi-versions.json（ddinter.ddi_total_pairs），不寫死；原本一併放行的 200,000（別站頁面「200,000+」的概數）本站頁面沒用到，不放行
_DDI_OK20 = {_x for _x in [_ddi_ver.get("ddinter", {}).get("ddi_total_pairs")] if isinstance(_x, int)}
if len(_DDI_OK) != 2:
    errors.append(".github/ddi-versions.json 的 site_data 缺 ddinter_rows 或 ddinter_unique_pairs（DDInter 筆數檢查要用）")
_ddi_files = [_f for _f in DOCS.rglob("*") if _f.suffix in (".md", ".html", ".txt")
              and not any(_p in ("_site", "vendor", "node_modules", ".jekyll-cache") for _p in _f.relative_to(DOCS).parts)]
_ddi_files += [DOCS.parent / "README.md", DOCS.parent / "CITATION.cff"]
for _f in _ddi_files:
    if not _f.is_file():
        continue
    _ls = _f.read_text(encoding="utf-8", errors="replace").splitlines()
    _bad = set()
    for _i, _ln in enumerate(_ls):
        if not re.search(r"DDInter(?!act)|\bDDI\b", _ln):
            continue
        for _j in range(_i, min(_i + 4, len(_ls))):
            for _m in _DDI_NUM.finditer(_ls[_j]):
                _v = int(_m.group(1) + _m.group(2))
                if _v in _DDI_OK or (_v in _DDI_OK20 and "DDInter 2.0" in _ls[_j]):
                    continue
                _bad.add((_j + 1, _m.group(0)))
    for _ln_no, _num in sorted(_bad):
        errors.append(f"{_f.relative_to(DOCS.parent)}:{_ln_no} 寫了 DDInter／DDI 筆數 {_num}：本站資料只能寫 {_ddi_sd.get('ddinter_rows', 0):,}（列數）或 {_ddi_sd.get('ddinter_unique_pairs', 0):,}（去重配對數，見 site_data）")

# 13) DDI／GtoPdb 資料來源數字（2026-11-05 補）：docs/_data/ddi_sources.json＝.github/ddi-versions.json 的 site_data；
#    頁面正文提到 DDInter／GtoPdb 的地方用 Liquid 讀 site.data.ddi_sources，不手寫 site_data 的數字與 GtoPdb 版本；
#    Liquid 進不去的位置（scripts/sync_ddi_sources.py 的 SPOTS）與 site_data 一致。修法：python3 scripts/sync_ddi_sources.py
try:
    import importlib.util as _ilu
    _spec = _ilu.spec_from_file_location("sync_ddi_sources", Path(__file__).resolve().parent / "sync_ddi_sources.py")
    _sds = _ilu.module_from_spec(_spec)
    _spec.loader.exec_module(_sds)
    errors.extend(_sds.problems())
except SystemExit as _e:
    errors.append(f"scripts/sync_ddi_sources.py：{_e}")


# 14) FHIR metadata 的在地欄位（2026-11-06 補）：docs/fhir/metadata、metadata.json（CapabilityStatement）當初從別站複製，
#    Dk／Nl／Za 的 metadata.json 曾寫「Australia」、國碼寫成「Dk」這種不合 ISO 3166-1 alpha-2 的格式，Ph 的 url 曾是 github.io。
#    jurisdiction（urn:iso:std:iso:3166）國碼＝本站國碼；所有文字欄位不得出現別站國名或別站代號；
#    url、implementation.url、contact 的網址要在本站網域；非中日文站的文字欄位不得有漢字（Kr 的 description 曾是中文）。
#    本站的值寫死在這裡（國碼＝ISO 3166-1 alpha-2，網域＝_config.yml 的 url），不讀別站。
#    修法：只改 docs/fhir/metadata* 錯的欄位，scripts/generate_fhir_resources.py 寫錯的地方一起改，數字欄位不動。
_MD_ISO = "TW"
_MD_HOST = "https://twtxgnn.yao.care"
_MD_HAN_OK = True
_MD_OTHER_NAMES = re.compile(r"\bArgentin|\bAustralia|\bBrazil|\bSwitzerland\b|\bSwiss\b|\bColombia|\bCanad(?:a|ian)\b|\bGermany\b|\bGerman\b|\bDenmark\b|\bDanish\b|\bSpain\b|\bSpanish\b|\bEuropean Union\b|\bFinland\b|\bFinnish\b|\bFrance\b|\bFrench\b|\bHong Kong\b|\bItaly\b|\bItalian\b|\bIndian?\b|\bJapan|\bKorea|\bMalaysia|\bNorway\b|\bNorwegian\b|\bNew Zealand\b|\bNetherlands\b|\bDutch\b|\bPhilippine|\bSaudi\b|\bSweden\b|\bSwedish\b|\bSingapore|\bThailand\b|\bThai\b|\bUnited Kingdom\b|\bUK\b|\bBritish\b|\bUnited States\b|\bUSA\b|\bSouth Africa")
_MD_OTHER_SITES = re.compile(r"\b(?:ARTxGNN|AuTxGNN|BrTxGNN|CHTxGNN|COTxGNN|CaTxGNN|DETxGNN|DkTxGNN|ESTxGNN|EuTxGNN|FITxGNN|FRTxGNN|HkTxGNN|ITTxGNN|InTxGNN|JpTxGNN|KrTxGNN|MyTxGNN|NOTxGNN|NZTxGNN|NlTxGNN|PhTxGNN|SATxGNN|SETxGNN|SgTxGNN|ThTxGNN|UkTxGNN|UsTxGNN|ZaTxGNN|CnTxGNN)\b", re.I)


def _md_strings(_v, _path=""):
    if isinstance(_v, dict):
        for _k, _x in _v.items():
            yield from _md_strings(_x, f"{_path}.{_k}" if _path else _k)
    elif isinstance(_v, list):
        for _i, _x in enumerate(_v):
            yield from _md_strings(_x, f"{_path}[{_i}]")
    elif isinstance(_v, str):
        yield _path, _v


_md_bad = []
for _mn in ("metadata", "metadata.json"):
    _mp = DOCS / "fhir" / _mn
    if not _mp.exists():
        continue
    try:
        _md = json.loads(_mp.read_text(encoding="utf-8"))
    except ValueError as _e:
        _md_bad.append(f"fhir/{_mn} 不是合法 JSON：{_e}")
        continue
    for _j in _md.get("jurisdiction") or []:
        for _c in _j.get("coding") or []:
            if _c.get("system") == "urn:iso:std:iso:3166" and _c.get("code") != _MD_ISO:
                _md_bad.append(f"fhir/{_mn} jurisdiction 國碼 {_c.get('code')!r}，本站是 {_MD_ISO}")
    _urls = [("url", _md.get("url"))] + [("implementation.url", (_md.get("implementation") or {}).get("url"))] + \
            [("contact", _t.get("value")) for _ct in _md.get("contact") or [] for _t in _ct.get("telecom") or []
             if _t.get("system") == "url"]
    for _k, _u in _urls:
        if _u and not (_u == _MD_HOST or _u.startswith(_MD_HOST + "/")):
            _md_bad.append(f"fhir/{_mn} {_k}={_u} 不在本站網域 {_MD_HOST}")
    for _k, _t in _md_strings(_md):
        if _k.startswith("rest") and _k.endswith(("profile", "definition")):
            continue
        for _rx, _what in ((_MD_OTHER_NAMES, "別站國名"), (_MD_OTHER_SITES, "別站代號")):
            _m = _rx.search(_t)
            if _m:
                _md_bad.append(f"fhir/{_mn} {_k} 出現{_what}「{_m.group(0)}」：{_t[:80]}")
        if not _MD_HAN_OK and re.search(r"[\u4e00-\u9fff]", _t):
            _md_bad.append(f"fhir/{_mn} {_k} 有漢字（本站不是中日文站）：{_t[:80]}")
if _md_bad:
    errors.append(f"FHIR metadata 在地欄位錯 {len(_md_bad)} 處：{'；'.join(_md_bad[:6])}"
                  f"（只改 docs/fhir/metadata* 錯的欄位與 scripts/generate_fhir_resources.py，數字欄位不動）")


# 15) 所有 FHIR 檔的在地欄位（2026-11-06 補）：docs/fhir 底下每個檔（MedicationKnowledge、ClinicalUseDefinition、Bundle 等）
#    jurisdiction（urn:iso:std:iso:3166）國碼都＝本站國碼（上一項的 _MD_ISO；Dk／Nl／Za 的 MedicationKnowledge 曾寫 Dk／Nl／Za）；
#    網址的主機名含 txgnn 或是 github.io 的，必須是本站網域（Ph 曾有 2,289 個檔寫 phtxgnn.github.io）；
#    metadata 與 metadata.json 都在時內容要相同（/fhir/metadata 才是實際對外的那份）；metadata* 只宣稱 read（靜態站做不到 search-type）。
_fx_bad, _fx_code, _fx_host = [], {}, {}
_fx_rx_code = re.compile(r'"system":\s*"urn:iso:std:iso:3166",\s*"code":\s*"([^"]*)"')
_fx_rx_host = re.compile(r'https?://([A-Za-z0-9.-]+)')
_fx_own = _MD_HOST.split("://", 1)[1]
for _fp in sorted((DOCS / "fhir").rglob("*")) if (DOCS / "fhir").is_dir() else []:
    if not _fp.is_file():
        continue
    _ft = _fp.read_text(encoding="utf-8", errors="ignore")
    _rel = _fp.relative_to(DOCS).as_posix()
    for _c in _fx_rx_code.findall(_ft):
        if _c != _MD_ISO:
            _fx_code.setdefault(_c, []).append(_rel)
    for _h in set(_fx_rx_host.findall(_ft)):
        _hl = _h.lower()
        if ("txgnn" in _hl or _hl.endswith("github.io")) and _hl != _fx_own:
            _fx_host.setdefault(_h, []).append(_rel)
for _c, _fs in _fx_code.items():
    _fx_bad.append(f"jurisdiction 國碼 {_c!r}（本站 {_MD_ISO}）{len(_fs)} 個檔，例：{_fs[0]}")
for _h, _fs in _fx_host.items():
    _fx_bad.append(f"網址主機 {_h} 不是本站 {_fx_own}，{len(_fs)} 個檔，例：{_fs[0]}")
_fx_md = {}
for _mn in ("metadata", "metadata.json"):
    _mp = DOCS / "fhir" / _mn
    if _mp.exists():
        try:
            _fx_md[_mn] = json.loads(_mp.read_text(encoding="utf-8"))
        except ValueError:
            continue
        _ints = {_i.get("code") for _r in _fx_md[_mn].get("rest") or [] for _x in _r.get("resource") or []
                 for _i in _x.get("interaction") or []}
        if _ints - {"read"}:
            _fx_bad.append(f"fhir/{_mn} 宣稱 {sorted(_ints - {'read'})}，靜態站只支援 read")
if len(_fx_md) == 2 and _fx_md["metadata"] != _fx_md["metadata.json"]:
    _fx_bad.append("fhir/metadata 與 fhir/metadata.json 內容不同（/fhir/metadata 是實際對外的那份，metadata.json 要跟它一樣）")
if _fx_bad:
    errors.append(f"FHIR 檔的在地欄位錯 {len(_fx_bad)} 項：{'；'.join(_fx_bad[:6])}"
                  f"（只改國碼／網域那一處；metadata.json 照 metadata 寫；scripts/generate_fhir_resources.py 寫錯的地方一起改）")

# 快速總覽的許可證數／台灣上市列＝許可證快照（2026-12-25；說明見 scripts/sync_count_rows.py）
from sync_count_rows import check_errors as _cnt_row_errors  # noqa: E402
errors += _cnt_row_errors()
# 證據包漏收 DL 預測（2026-11-16；沒有 data/ 就略過，說明見 scripts/check_dl_coverage.py）
from check_dl_coverage import check_errors as _dl_cov_errors  # noqa: E402
errors += _dl_cov_errors()
# 公開藥物頁的預測要在 search-index.json、有 drugbank_id 的要有 FHIR MedicationKnowledge（2026-11-19；說明見 scripts/check_search_index_coverage.py）
from check_search_index_coverage import check_errors as _si_cov_errors  # noqa: E402
errors += _si_cov_errors()
# 16) 作用機轉（2026-11-19）：公開頁寫「作用機轉資料不可得」的，要嘛有附出處的作用機轉紀錄
#     （drug_reviews.json action=mechanism，由 scripts/build_mechanism_reviews.py 產生），要嘛列在待查清單並寫明補不到的原因。
from build_mechanism_reviews import gate_errors as _moa_errors  # noqa: E402
errors += _moa_errors()
# 新聞關鍵字的藥物連結（2026-12-02；說明見 scripts/news_links.py）：預測與原適應症分開、通用關鍵字不誤連，
# keywords.json 要等於依現行 search-index.json／drugs.json 重算的結果
from news_links import check as _news_links_errors  # noqa: E402
errors += _news_links_errors()
# 新聞比對用的預測適應症在地同義詞（2026-12-02；說明見 scripts/build_news_synonyms.py）：每個詞過程式檢查、每個預測病名都處理過
from build_news_synonyms import check as _news_syn_errors  # noqa: E402
errors += _news_syn_errors()
# 說明頁／證據等級頁的在地資料檔（2026-11-19；docs/_data/local_facts.json、evidence_tier_facts.json，說明見 scripts/local_facts.py）
import subprocess as _lf_sp  # noqa: E402
_lf = _lf_sp.run([sys.executable, str(DOCS.parent / "scripts/local_facts.py"), "--check"], capture_output=True, text=True)
if _lf.returncode:
    errors.append("說明頁／證據等級頁資料檔：" + (_lf.stdout + _lf.stderr).strip()[:400])


# 在地試驗表（2026-12-25；說明見 scripts/build_local_trials.py 與母 repo .claude/local_trials_lib.py）：
# 每一列的試驗機構都要在本站國別、表格＝依紀錄重算、索引說有試驗的頁一定要有表（或相反）、同頁不得兩個同名標題
import build_local_trials as _blt  # noqa: E402
import local_trials_lib as _ltl  # noqa: E402
errors += _ltl.gate_errors(_blt.CFG)
# 在地事實表（2026-12-25；說明見 scripts/build_local_facts_table.py 與母 repo .claude/local_facts_table_lib.py）：
# 表格＝依紀錄重算、紀錄的 local 區塊＝依許可證快照重算、快照有事實的公開頁一定要有表
import build_local_facts_table as _blf  # noqa: E402
import local_facts_table_lib as _lftl  # noqa: E402
errors += _lftl.gate_errors(_blf.CFG)


# 正文語言（2027-01-01）：藥師報告與藥物頁都要用本站 docs/_config.yml 的 lang 書寫。
# 2026-09-17 發生過一次、偵測也寫好了卻沒有任何一站接進 gate，2027-01-01 建站時又發生（UA 產了 320 份捷克文報告），
# 所以改由程式擋；判定規則在母 repo .claude/report_lang.py（同步到各站 tools/txgnn/.claude/）。
from check_report_language import check_errors as _lang_errors  # noqa: E402
errors += _lang_errors()

if errors:
    print(f"docs SEO 守門：✗ {len(errors)} 項")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print(f"docs SEO 守門：✓ {len(permalinks)} 個 permalink、關鍵入口 {len(CRITICAL)} 個齊全、"
      f"llms 清單對得上、head_custom 的 GA4 與 ld+json 完好、"
      f"站內連結無斷點（含 {len(redirects)} 條 redirect_from 舊網址）")
