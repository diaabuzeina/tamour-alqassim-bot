"""يربط البوت برابط ngrok. الاستخدام:  python set_webhook.py https://xxxx.ngrok-free.app"""
import os
import sys

import requests
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")
SECRET = os.getenv("WEBHOOK_SECRET", "")

if not TOKEN:
    sys.exit("ضع TELEGRAM_TOKEN في ملف .env أولًا")
if len(sys.argv) != 2 or not sys.argv[1].startswith("https://"):
    sys.exit("الاستخدام: python set_webhook.py https://xxxx.ngrok-free.app")

url = sys.argv[1].rstrip("/") + "/webhook"
payload = {"url": url, "drop_pending_updates": True}
if SECRET:
    payload["secret_token"] = SECRET

r = requests.post(f"https://api.telegram.org/bot{TOKEN}/setWebhook", json=payload, timeout=15)
print(r.json())
info = requests.get(f"https://api.telegram.org/bot{TOKEN}/getWebhookInfo", timeout=15).json()
print("Webhook الحالي:", info.get("result", {}).get("url"))
