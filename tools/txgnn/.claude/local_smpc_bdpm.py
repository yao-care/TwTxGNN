"""在地仿單 adapter：`bdpm`（法國 ANSM Base de données publique des médicaments）—— FRTxGNN 用（2026-12-25）。

為什麼單獨一個檔：共用流程在 `.claude/local_smpc_lib.py`，adapter 各寫一支、用 `@L.register` 掛進去，
這樣各條線（ES／FR、Ca／NZ、EMA）同時加 adapter 不會互相改到同一個檔。

來源與鍵：
  索引   https://base-donnees-publique.medicaments.gouv.fr/download/file/CIS_bdpm.txt（tab 分隔、latin-1；
         0 CIS、1 dénomination、2 forme、3 voies、4 statut AMM、6 état de commercialisation、7 date AMM、10 titulaire）
         ＋ CIS_COMPO_bdpm.txt（0 CIS、3 nom substance、6 nature FT／SA、7 numéro de liaison）判單方／複方。
  內文   https://base-donnees-publique.medicaments.gouv.fr/medicament/<CIS>/extrait
         整份 RCP 是 server-rendered HTML（`extrait.php?specid=` 會 301 到這個網址），所以要先 HTML→文字，
         再用共用程式的 split_section 依「4.1. Indications thérapeutiques」「4.2.」切段。
  鍵     snapshots/fr_licenses.json.gz 的 own（CIS，例「61876780」）→ 索引完全比對。
         對不到就列待查，不做名稱比對（母 CLAUDE.md「讀不到資料就停」）。

只用單一活性主體的產品：CIS_COMPO 的「numéro de liaison」＝一組成分（同一成分的 FT 與 SA 兩列同一組），
不同組數 > 1 就是複方、不用——複方的 4.1 講的是複方的適應症。
"""
import hashlib
import os
import html as _html
import re
import time
from pathlib import Path

import local_smpc_lib as L

# 同一個容器可能有好幾條線在抓外部來源：請求之間的間隔由 SMPC_SLEEP 控（秒，預設 1.5）。
SLEEP = float(os.environ.get("SMPC_SLEEP", "1.5"))

_TAG = re.compile(r"<[^>]+>")
_TOOLTIP = re.compile(r"(?is)<span[^>]*class=['\"][^'\"]*fr-tooltip[^'\"]*['\"][^>]*>.*?</span>")
_TOPLINK = re.compile(r"(?is)<a[^>]*class=['\"][^'\"]*fr-link[^'\"]*['\"][^>]*>.*?</a>")
_BLOCK_END = re.compile(r"</(?:p|div|li|tr|h[1-6]|td|th)\s*>", re.I)
_BR = re.compile(r"<br\s*/?>", re.I)
_LI = re.compile(r"<li[^>]*>", re.I)
_BODY = re.compile(r"(?is)<p class=\"DateNotif\"")
# EMA 的 PDF 用 Wingdings 當項目符號，pdftotext 取出來是私用區的字（\uf0a7 等），貼進頁面是看不懂的方塊：
# 行首那一個換成「-」（只換符號本身，字一個都不改）。
_PUA_BULLET = re.compile(r"(?m)^([ \t]*)[\uE000-\uF8FF][ \t]*")


def html_to_text(raw):
    """BDPM 的 RCP 頁 → 純文字：每個段落各自成段、段間空一行（共用程式的 unwrap() 不會把兩段接起來）。
    導覽用的 tooltip 與「回到頁首」連結先拿掉，它們不是仿單內容。原文一字不改。"""
    m = _BODY.search(raw)
    s = raw[m.start():] if m else raw
    s = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", s)
    s = _TOOLTIP.sub(" ", s)
    s = _TOPLINK.sub(" ", s)
    s = _LI.sub("\n\n", s)
    s = _BR.sub("\n", s)
    s = _BLOCK_END.sub("\n\n", s)
    s = _TAG.sub("", s)
    s = _html.unescape(s).replace("\u00a0", " ").replace("\u200b", "")
    out = []
    for para in s.split("\n\n"):
        t = re.sub(r"[ \t]+", " ", para.replace("\n", " ")).strip()
        if t:
            out.append(t)
    return "\n\n".join(out)


@L.register
class BDPM(L.Adapter):
    name = "bdpm"
    regulator = "ANSM (Base de données publique des médicaments)"
    short = "ANSM — BDPM"
    HOST = "https://base-donnees-publique.medicaments.gouv.fr"
    CIS_URL = HOST + "/download/file/CIS_bdpm.txt"
    COMPO_URL = HOST + "/download/file/CIS_COMPO_bdpm.txt"
    PAGE_URL = HOST + "/medicament/{cis}/extrait"
    MIN_ROWS = 10000

    def _dl(self, url, p):
        if not p.exists():
            code = L._curl(url, p)
            if code != "200":
                raise RuntimeError(f"{url} 下載失敗（HTTP {code}）")
        return p.read_text(encoding="latin-1", errors="replace")

    def load_index(self, cache):
        cache = Path(cache)
        cache.mkdir(parents=True, exist_ok=True)
        rows = [l.split("\t") for l in self._dl(self.CIS_URL, cache / "CIS_bdpm.txt").splitlines() if l.strip()]
        rows = [r for r in rows if r and r[0].strip().isdigit()]
        if len(rows) < self.MIN_ROWS:   # 讀不到資料就停，不要當成「沒有仿單」
            raise RuntimeError(f"CIS_bdpm.txt 只有 {len(rows)} 列（少於 {self.MIN_ROWS}），不判定")
        self.idx = {r[0].strip(): r for r in rows}
        self.compo = {}
        for l in self._dl(self.COMPO_URL, cache / "CIS_COMPO_bdpm.txt").splitlines():
            c = l.split("\t")
            if len(c) > 7 and c[0].strip().isdigit():
                self.compo.setdefault(c[0].strip(), {}).setdefault(c[7].strip(), set()).add(c[3].strip())
        if len(self.compo) < self.MIN_ROWS:
            raise RuntimeError(f"CIS_COMPO_bdpm.txt 只有 {len(self.compo)} 個 CIS（少於 {self.MIN_ROWS}），不判定")
        return len(rows)

    def candidates(self, licence_ids, status_by_id):
        out = []
        for lid in licence_ids:
            cis = str(lid).strip()
            r = self.idx.get(cis)
            groups = self.compo.get(cis)
            if not r or not groups or len(groups) != 1:
                continue                      # 索引沒有、或複方（不同 numéro de liaison > 1 組）
            subs = sorted({x for g in groups.values() for x in g if x})
            def _f(i):
                return (r[i].strip() if len(r) > i else "")
            date = _f(7)
            iso = f"{date[6:10]}-{date[3:5]}-{date[0:2]}" if re.match(r"^\d{2}/\d{2}/\d{4}$", date) else date
            out.append({
                "licence_id": cis,
                "url": self.PAGE_URL.format(cis=cis),
                "product": _f(1),
                "holder": _f(10),
                "doc_date": iso,
                "substances": " / ".join(subs),
                "atc": "",
                "form": _f(2),
                "marketed": _f(6).lower().startswith("commercialis"),
                "active": _f(4).lower().startswith("autorisation active"),
                "valid": status_by_id.get(cis) == "valid",
            })
        # 有效在前 → AMM active 在前 → 已上市在前 → CIS（確定性的排序，gate 重算才會一致）
        return sorted(out, key=lambda c: (0 if c["valid"] else 1, 0 if c["active"] else 1,
                                          0 if c["marketed"] else 1, c["licence_id"]))

    # BDPM 的 `/extrait` 頁對**歐盟集中許可**的藥品不放 RCP 全文，只寫「Vous trouverez les indications
    # thérapeutiques … dans le paragraphe 4.1 du RCP … disponibles en cliquant ici」，連到 EMA 的法文
    # product information PDF（2026-12-25 實測：FR 公開頁有 186 頁的 CIS 全是這一類）。
    # 跟著 BDPM 自己指的那份文件走（鍵仍然是 CIS，不做名稱比對）；來源欄位改記 EMA，頁面上才不會把
    # EMA 的文件說成 ANSM 發布的。荷蘭試點站也是這樣做的（CBG 索引裡集中許可的列直接指向 EMA 的荷蘭文 PDF）。
    EMA_LINK = re.compile(r'id="lien_indication_thera"[^>]*href="(https://www\.ema\.europa\.eu/[^"]+_fr\.pdf)"', re.I)

    def _pdf_text(self, url, cache):
        h = hashlib.sha1(url.encode("utf-8")).hexdigest()[:16]
        pdf, txt = cache / f"{h}.pdf", cache / f"{h}.txt"
        if not txt.exists():
            if not pdf.exists() or pdf.stat().st_size == 0:
                code = L._curl(url, pdf)
                if code != "200":
                    pdf.unlink(missing_ok=True)
                    return "", f"HTTP {code}"
                time.sleep(SLEEP)
            L._pdf_text(pdf, txt)
        if not txt.exists() or not txt.read_text(encoding="utf-8", errors="replace").strip():
            for f in (pdf, txt):
                f.unlink(missing_ok=True)
            return "", "PDF sans couche de texte (fichier supprimé du cache)"
        s = _PUA_BULLET.sub(r"\1- ", txt.read_text(encoding="utf-8", errors="replace"))
        return s, hashlib.sha256(s.encode("utf-8")).hexdigest()

    def fetch_text(self, cand, cache):
        cache = Path(cache) / "docs"
        cache.mkdir(parents=True, exist_ok=True)
        if cand["url"].lower().endswith(".pdf"):
            return self._pdf_text(cand["url"], cache)   # --verify 會直接拿紀錄裡的 EMA 網址再來一次
        h = hashlib.sha1(cand["url"].encode("utf-8")).hexdigest()[:16]
        raw, txt = cache / f"{h}.html", cache / f"{h}.txt"
        if not raw.exists() or raw.stat().st_size == 0:
            code = L._curl(cand["url"], raw)
            if code != "200":
                raw.unlink(missing_ok=True)
                return "", f"HTTP {code}"
            time.sleep(SLEEP)
        html = raw.read_text(encoding="utf-8", errors="replace")
        m = self.EMA_LINK.search(html)
        if m:
            text, sha = self._pdf_text(m.group(1), cache)
            if not text:
                return "", f"RCP non inclus dans la BDPM (AMM centralisée) ; {sha} pour {m.group(1)}"
            # 來源換成 BDPM 指的那份文件（lib 在迴圈後才讀 chosen["url"]／src_extra，所以就地改得到）
            cand["url"] = m.group(1)
            cand["src_extra"] = {
                "regulator": "Agence européenne des médicaments (EMA) — document lié depuis la BDPM de l'ANSM",
                "title": f"{cand.get('product', '')} — information produit en français (EMA)",
                "via": "ANSM BDPM (code CIS) → information produit EMA en français",
                "bdpm_page": self.PAGE_URL.format(cis=cand["licence_id"]),
            }
            return text, sha
        if not txt.exists():
            txt.write_text(html_to_text(html), encoding="utf-8")
        t = txt.read_text(encoding="utf-8")
        if not t.strip():
            for f in (raw, txt):
                f.unlink(missing_ok=True)
            return "", "page sans texte (fichier supprimé du cache)"
        return t, hashlib.sha256(t.encode("utf-8")).hexdigest()
