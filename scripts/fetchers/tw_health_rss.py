#!/usr/bin/env python3
"""台灣健康新聞 RSS fetcher（2026-12-03 起，取代嘉義慈濟醫院健康衛教頁）。

嘉義慈濟醫院網站擋海外 IP（GitHub Actions runner 回「Your IP not allow access this page」），
2026-11 起每次排程都收 0 則，改用兩個從雲端讀得到、有公開 RSS 的來源，各寫一個檔，
新聞排程健康檢查（scripts/news_health.py）才能分別追蹤：
- data/news/heho.json：Heho健康（健康新聞媒體）https://heho.com.tw/feed
- data/news/mohw.json：衛生福利部焦點新聞（含疾管署、國健署新聞稿）https://www.mohw.gov.tw/rss-16-1.html
只存標題、連結、發布時間與 RSS 摘要；頁面只顯示標題與連結。
讀不到（HTTP 錯誤、回錯誤頁）照實存 0 則並印 ✗，不中斷排程；連續 0 則由 news_health.py 開 issue。
"""

import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

import feedparser

DATA_DIR = Path(__file__).resolve().parent.parent.parent / "data" / "news"
AGENT = "Mozilla/5.0 (compatible; TwTxGNN News Monitor; +https://twtxgnn.yao.care/)"
SOURCES = [
    ("heho", "Heho健康", "https://heho.com.tw/feed"),
    ("mohw", "衛生福利部", "https://www.mohw.gov.tw/rss-16-1.html"),
]


def clean(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", text or "")).strip()


def published(entry) -> str:
    t = entry.get("published_parsed") or entry.get("updated_parsed")
    if t:
        return datetime(*t[:6], tzinfo=timezone.utc).isoformat()
    return datetime.now(timezone.utc).isoformat()


def fetch(name: str, url: str) -> list[dict]:
    feed = feedparser.parse(url, agent=AGENT)
    status = feed.get("status")
    if (status and status >= 400) or (feed.get("bozo") and not feed.entries):
        print(f"  ✗ 讀不到 {url}（status {status}，{feed.get('bozo_exception', '')}）")
        return []
    items = []
    for e in feed.entries:
        title, link = clean(e.get("title")), (e.get("link") or "").strip()
        if not title or not link:
            continue
        items.append({
            "id": hashlib.sha256(f"{title}:{link}".encode()).hexdigest()[:12],
            "title": title,
            "published": published(e),
            "summary": clean(e.get("summary"))[:300],
            "sources": [{"name": name, "link": link}],
        })
    return items


def main():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for key, name, url in SOURCES:
        print(f"抓取 {name}：{url}")
        items = fetch(name, url)
        out = {"source": key, "fetched_at": datetime.now(timezone.utc).isoformat(),
               "count": len(items), "news": items}
        path = DATA_DIR / f"{key}.json"
        path.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"  {len(items)} 則 → {path.name}")


if __name__ == "__main__":
    main()
