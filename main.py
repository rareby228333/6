# -*- coding: utf-8 -*-
import sqlite3
import re
from datetime import datetime
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

weather_db = "weather.db"
url = "https://rp5.ru/%D0%9F%D0%BE%D0%B3%D0%BE%D0%B4%D0%B0_%D0%B2_%D0%90%D1%82%D1%8B%D1%80%D0%B0%D1%83"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"}


def create_db():
    conn = sqlite3.connect(weather_db)
    conn.execute("""CREATE TABLE IF NOT EXISTS weather (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        datetime TEXT NOT NULL,
        temperature REAL NOT NULL
    )""")
    conn.commit()
    conn.close()


def get_page():
    req = Request(url, headers=headers)
    try:
        with urlopen(req, timeout=15) as r:
            return r.read().decode("utf-8", errors="replace")
    except (URLError, HTTPError) as e:
        raise RuntimeError("не загрузилось: %s" % e)


def parse_temp(html):
    m = re.search(r"([+-]?\d+)\s*°C", html)
    if not m:
        raise ValueError("температура не нашел")
    return float(m.group(1))


def main():
    create_db()
    html = get_page()
    temp = parse_temp(html)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    conn = sqlite3.connect(weather_db)
    conn.execute("INSERT INTO weather (datetime, temperature) VALUES (?, ?)", (now, temp))
    conn.commit()
    rows = conn.execute("SELECT datetime, temperature FROM weather ORDER BY id").fetchall()
    conn.close()

    print("в база: %s — %s °C" % (now, temp))
    for row in rows:
        print("  %s | %s °C" % (row[0], row[1]))


if __name__ == "__main__":
    main()
