"""تمور القصيم: سيرفر FastAPI واحد على جهازك يخدم Telegram (webhook) وصفحة ويب وواجهة API.
التشغيل:  python app.py   (أو: uvicorn app:app --port 8000)
"""
import os

import requests
from dotenv import load_dotenv
from fastapi import FastAPI, Header, Request
from fastapi.responses import HTMLResponse, JSONResponse
from jinja2 import Environment
from pydantic import BaseModel

from bot_logic import STORE_NAME, load_complaints, respond
from home_page import HOME_PAGE

load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN", "")
SECRET = os.getenv("WEBHOOK_SECRET", "")
ADMIN_KEY = os.getenv("ADMIN_KEY", "")
PORT = int(os.getenv("PORT", "8000"))
API = f"https://api.telegram.org/bot{TOKEN}"

app = FastAPI(title=f"{STORE_NAME} – خدمة العملاء")

# مكافئ render_template_string في Flask: قالب Jinja من نص، مع حماية HTML تلقائية
jinja = Environment(autoescape=True)


def render_template_string(source: str, **context) -> str:
    return jinja.from_string(source).render(**context)


def send_telegram(chat_id: int, text: str) -> None:
    try:
        requests.post(f"{API}/sendMessage", json={"chat_id": chat_id, "text": text}, timeout=10)
    except requests.RequestException as e:
        print("Telegram send failed:", e)


# ------------------------------------------------------------------
# 1) Telegram webhook
# ------------------------------------------------------------------
@app.post("/webhook")
def telegram_webhook(update: dict,
                     x_telegram_bot_api_secret_token: str | None = Header(default=None)):
    if SECRET and x_telegram_bot_api_secret_token != SECRET:
        return JSONResponse({"ok": False}, status_code=403)

    message = update.get("message") or update.get("edited_message") or {}
    chat_id = message.get("chat", {}).get("id")
    text = message.get("text")

    if chat_id and text:
        send_telegram(chat_id, respond(text, session_id=f"tg:{chat_id}"))
    elif chat_id:
        send_telegram(chat_id, "أرسل رسالة نصية من فضلك ✍️")
    return {"ok": True}


# ------------------------------------------------------------------
# 2) API (JSON) – توثيق تلقائي على /docs
# ------------------------------------------------------------------
class ChatIn(BaseModel):
    message: str
    session_id: str | None = None


@app.post("/api/chat")
def api_chat(body: ChatIn, request: Request):
    message = body.message.strip()
    if not message:
        return JSONResponse({"error": "الحقل message مطلوب"}, status_code=400)
    session = body.session_id or request.client.host
    return {"reply": respond(message, session_id=f"web:{session}")}


@app.get("/api/complaints")
def api_complaints(key: str = ""):
    if not ADMIN_KEY or key != ADMIN_KEY:
        return JSONResponse({"error": "غير مصرح"}, status_code=401)
    return load_complaints()


@app.get("/api/health")
def health():
    return {"status": "ok", "bot": STORE_NAME}


# ------------------------------------------------------------------
# 3) Rendering a Web Frontend (القسم 6 من الكتاب)
# ------------------------------------------------------------------
STATUS_PAGE = """<!doctype html>
<html lang="ar" dir="rtl"><meta charset="utf-8">
<title>حالة البوت</title>
<p>البوت: {{ reply }}</p>
</html>
"""


@app.get("/status", response_class=HTMLResponse)
def status_page():
    reply = respond("مرحبا", session_id="status-check")
    return render_template_string(STATUS_PAGE, reply=reply)


@app.get("/", response_class=HTMLResponse)
def home_page():
    return render_template_string(HOME_PAGE, store=STORE_NAME,
                                  welcome=respond("/start", session_id="welcome"))


if __name__ == "__main__":
    import uvicorn
    if not TOKEN:
        print("⚠️  TELEGRAM_TOKEN غير موجود في ملف .env – صفحة الويب ستعمل، لكن Telegram لن يعمل.")
    uvicorn.run(app, host="0.0.0.0", port=PORT)
