import json
import os
from datetime import datetime, timedelta, timezone

CHANNELS = [
    # דוגמאות מתוך הרשימה שלך — אפשר להוסיף בהמשך את שאר ה-212
    "kan11", "14", "16", "keshet12", "reshet13", "economy", "channel-9",
    "i24news-hebrew", "i24news-arabic", "i24news-french", "i24news-english-world",
    "makan-33", "ma-an-tv",
    "1", "2", "3", "4", "5", "5l", "5m", "54k", "5s", "5p", "5g",
    "one1", "one2", "fifa", "eurosport-1", "eurosport-2",
    "bein-sports-xtra", "cbs-sports-hq", "espn-2", "fox-sports-1", "fox-sports-2", "espnu",
    "kids", "junior", "ak", "keshet-12", "now-14", "glglz", "radio103fm",
]

def main():
    now = datetime.now(timezone.utc)
    today_str = now.strftime("%Y-%m-%d")
    tomorrow_str = (now + timedelta(days=1)).strftime("%Y-%m-%d")

    channels_data = {}
    for cid in CHANNELS:
        # כאן מחברים בהמשך מקורות/פידים אמיתיים לכל ערוץ (RSS/לוח שידורים/רדיו)
        channels_data[cid] = [
            {
                "time": "12:00",
                "title": "עדכון יומי ממתין למקור שידורים",
                "subtitle": cid,
                "date": today_str,
            },
            {
                "time": "12:00",
                "title": "לוח מחר ממתין למקור שידורים",
                "subtitle": cid,
                "date": tomorrow_str,
            },
        ]

    payload = {
        "updatedAt": now.isoformat(),
        "channels": channels_data,
    }

    os.makedirs("docs", exist_ok=True)
    with open("docs/schedule.json", "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    main()
