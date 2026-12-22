import json
import os
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

CHANNELS = [
    "kan11", "14", "16", "keshet12", "reshet13", "economy", "channel-9",
    "i24news-hebrew", "i24news-arabic", "i24news-french", "i24news-english-world",
    "makan-33", "ma-an-tv",
    "1", "2", "3", "4", "5", "5l", "5m", "54k", "5s", "5p", "5g",
    "one1", "one2", "fifa", "eurosport-1", "eurosport-2",
    "bein-sports-xtra", "cbs-sports-hq", "espn-2", "fox-sports-1", "fox-sports-2", "espnu",
    "kids", "junior", "ak", "keshet-12", "now-14", "glglz", "radio103fm",
]

RSS_SOURCES = {
    # הוסף כאן כתובות RSS/XML ציבוריות לערוצים שתרצה לשלוף להם כותרות
}

def fetch_rss_items(url: str, date_str: str, channel_id: str, limit: int = 5):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=10) as resp:
        xml_data = resp.read()
    root = ET.fromstring(xml_data)
    items = []
    for item in root.findall(".//item")[:limit]:
        title = (item.findtext("title") or "").strip()
        pub_date = (item.findtext("pubDate") or "").strip()
        if title:
            items.append({
                "time": pub_date[17:22] if len(pub_date) >= 22 else "12:00",
                "title": title,
                "subtitle": channel_id,
                "date": date_str,
            })
    return items

def main():
    now = datetime.now(timezone.utc)
    today_str = now.strftime("%Y-%m-%d")
    tomorrow_str = (now + timedelta(days=1)).strftime("%Y-%m-%d")

    channels_data = {}
    for cid in CHANNELS:
        today_items = []
        rss_url = RSS_SOURCES.get(cid)
        if rss_url:
            try:
                today_items = fetch_rss_items(rss_url, today_str, cid)
            except Exception:
                today_items = []

        if not today_items:
            today_items = [{
                "time": "12:00",
                "title": "עדכון יומי ממתין למקור שידורים",
                "subtitle": cid,
                "date": today_str,
            }]

        channels_data[cid] = today_items + [{
            "time": "12:00",
            "title": "לוח מחר ממתין למקור שידורים",
            "subtitle": cid,
            "date": tomorrow_str,
        }]

    payload = {
        "updatedAt": now.isoformat(),
        "channels": channels_data,
    }

    os.makedirs("docs", exist_ok=True)
    with open("docs/schedule.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
