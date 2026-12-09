
import os
import time
import requests
from bs4 import BeautifulSoup

URL = "https://bilet.mos.ru/event/749321257/"
BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

def send_message(message):
    requests.post(
        f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage",
        json={"chat_id": CHAT_ID, "text": message},
        timeout=20
    ).raise_for_status()

notified = False

while True:
    try:
        response = requests.get(
            URL,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=30
        )
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        text = soup.get_text(" ", strip=True).lower()

        if "31 декабря" in text and not notified:
            send_message(
                "🎟 На странице Мосбилета обнаружена дата 31 декабря!\n"
                + URL
            )
            notified = True

        print("Проверка завершена. Дата найдена:", "31 декабря" in text)

    except Exception as error:
        print("Ошибка:", error)

    time.sleep(300)
