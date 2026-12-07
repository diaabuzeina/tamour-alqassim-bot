# تمور القصيم – بوت خدمة العملاء 🤖

بوت خدمة عملاء بالعربية. سيرفر FastAPI واحد على جهازك يخدم:

| المسار | لمن | الوظيفة |
|---|---|---|
| `POST /webhook` | Telegram | يستقبل رسائل البوت ويرد عليها |
| `GET /` | المتصفح | صفحة دردشة ويب |
| `GET /status` | المتصفح | صفحة الحالة (القسم 6 – قالب Jinja) |
| `POST /api/chat` | أي برنامج | `{"message": "...", "session_id": "..."}` ← `{"reply": "..."}` |
| `GET /api/complaints?key=ADMIN_KEY` | الإدارة | عرض الشكاوى المسجلة |
| `GET /api/health` | فحص | هل السيرفر يعمل |
| `GET /docs` | المطور | توثيق تفاعلي للـ API (من FastAPI) |

البوت يفهم: **حالة الطلب** (طلب 1001)، **الشكاوى** (يسجلها برقم تذكرة في `complaints.json`)، **ساعات العمل** (ويخبرك إن كان المتجر مفتوحًا الآن)، والتحية والشكر.

## التشغيل

```bash
python -m venv venv
venv\Scripts\activate            # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
copy .env.example .env           # Mac/Linux: cp .env.example .env
# عدّل .env وضع توكن البوت من BotFather
python app.py
```

في نافذة طرفية ثانية:
```bash
ngrok http 8000
```

انسخ رابط https من ngrok واربط البوت به (مرة واحدة كلما تغيّر الرابط):
```bash
python set_webhook.py https://xxxx.ngrok-free.app
```

## التجربة
- Telegram: أرسل `/start` للبوت.
- المتصفح: `https://xxxx.ngrok-free.app/` و `/status`
- API:
```bash
curl -X POST https://xxxx.ngrok-free.app/api/chat -H "Content-Type: application/json" -d "{\"message\":\"طلب 1002\"}"
```

## التخصيص
كل البيانات في `bot_logic.py`: اسم المتجر، ساعات العمل، الطلبات التجريبية `ORDERS`، والكلمات المفتاحية.
