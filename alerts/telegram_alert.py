import requests
from config import TELEGRAM_BOT_TOKEN, TELEGRAM_CHAT_ID

def send_telegram(image_path):
    try:
        url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendPhoto"

        with open(image_path, 'rb') as photo:
            requests.post(url, data={"chat_id": TELEGRAM_CHAT_ID}, files={"photo": photo})

        print("✅ Telegram sent")

    except Exception as e:
        print("❌ Telegram error:", e)