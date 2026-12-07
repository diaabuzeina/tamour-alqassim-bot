"""منطق بوت خدمة العملاء - دالة respond واحدة يستخدمها Telegram وصفحة الويب والـ API."""
import json
import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

STORE_NAME = "تمور القصيم"
TIMEZONE = ZoneInfo("Asia/Hebron")

# أيام العمل: 0=الاثنين ... 4=الجمعة 5=السبت 6=الأحد
BUSINESS_HOURS = {
    5: (9, 17), 6: (9, 17), 0: (9, 17), 1: (9, 17), 2: (9, 17), 3: (9, 14), 4: (18, 20),
}
HOURS_TEXT = (
    "🕘 ساعات العمل:\n"
    "• السبت – الأربعاء: 9:00 صباحًا – 5:00 مساءً\n"
    "• الخميس: 9:00 صباحًا – 2:00 ظهرًا\n"
    "• الجمعة: 6:00 – 8:00 مساءً"
)

# بيانات تجريبية للطلبات (استبدلها لاحقًا بقاعدة بيانات)
ORDERS = {
    "1001": "⏳ علبة عجوة 1 كغ – قيد التغليف.",
    "1002": "🚚 تمر مجدول فاخر 3 كغ – تم الشحن، ويصل خلال يومين.",
    "1003": "✅ صندوق هدايا (برحي وزهدي عراقي) – تم التسليم.",
    "1004": "❌ دقلة نور 2 كغ – تم إلغاء الطلب بناءً على طلبك.",
}

# أنواع التمور المعروضة (أضف أو احذف من هنا)
DATE_TYPES = [
    "عجوة – طرية وغنية بالطعم",
    "مجدول – ملك التمور حجمًا",
    "برحي – حلاوة خفيفة ناعمة",
    "زهدي – مثالي للطبخ والمعمول",
    "دقلة نور – ذهبية شفافة",
]

COMPLAINTS_FILE = Path(__file__).parent / "complaints.json"

MENU = (
    f"أهلًا بك في خدمة عملاء {STORE_NAME} 👋\n"
    "أستطيع مساعدتك في:\n"
    "1️⃣ حالة الطلب – اكتب مثلًا: طلب 1001\n"
    "2️⃣ تقديم شكوى – اكتب: شكوى\n"
    "3️⃣ ساعات العمل – اكتب: ساعات العمل\n"
    "4️⃣ أنواع التمور – اكتب: الأنواع\n"
    "اكتب «قائمة» في أي وقت لعرض هذه الخيارات."
)

# حالة كل محادثة (مفتاحها chat_id في تليجرام أو session في الويب)
_sessions: dict[str, str] = {}

_TASHKEEL = re.compile(r"[ً-ْـ]")
_ARABIC_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


def normalize(text: str) -> str:
    text = _TASHKEEL.sub("", text.strip().lower())
    text = text.translate(_ARABIC_DIGITS)
    text = re.sub("[أإآ]", "ا", text)
    return text.replace("ة", "ه").replace("ى", "ي")


def has_any(text: str, words) -> bool:
    return any(w in text for w in words)


def is_open_now(now: datetime | None = None) -> bool:
    now = now or datetime.now(TIMEZONE)
    hours = BUSINESS_HOURS.get(now.weekday())
    return bool(hours) and hours[0] <= now.hour < hours[1]


def save_complaint(session_id: str, text: str) -> int:
    data = json.loads(COMPLAINTS_FILE.read_text("utf-8")) if COMPLAINTS_FILE.exists() else []
    ticket = 5000 + len(data) + 1
    data.append({
        "ticket": ticket,
        "session": session_id,
        "text": text,
        "time": datetime.now(TIMEZONE).isoformat(timespec="seconds"),
    })
    COMPLAINTS_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), "utf-8")
    return ticket


def load_complaints() -> list:
    return json.loads(COMPLAINTS_FILE.read_text("utf-8")) if COMPLAINTS_FILE.exists() else []


def respond(text: str, session_id: str = "default") -> str:
    raw = (text or "").strip()
    t = normalize(raw)
    state = _sessions.get(session_id)

    if t in ("/start", "قائمه", "مساعده", "/help", "menu"):
        _sessions.pop(session_id, None)
        return MENU

    if has_any(t, ("الغاء", "رجوع", "cancel")) and state:
        _sessions.pop(session_id, None)
        return "تم الإلغاء. اكتب «قائمة» لعرض الخيارات."

    # ---- انتظار تفاصيل الشكوى ----
    if state == "awaiting_complaint":
        if len(raw) < 5:
            return "يرجى كتابة تفاصيل أوضح للشكوى (أو اكتب «إلغاء»)."
        _sessions.pop(session_id, None)
        ticket = save_complaint(session_id, raw)
        return (f"📝 تم تسجيل شكواك برقم #{ticket}.\n"
                "سيتواصل معك فريقنا خلال 24 ساعة عمل. نعتذر عن أي إزعاج.")

    # ---- انتظار رقم الطلب ----
    number = re.search(r"\d{3,}", t)
    if state == "awaiting_order":
        if not number:
            return "من فضلك أرسل رقم الطلب بالأرقام، مثل: 1001 (أو اكتب «إلغاء»)."
        _sessions.pop(session_id, None)
        return order_status(number.group())

    # ---- حالة الطلب ----
    if has_any(t, ("طلب", "شحن", "توصيل", "اوردر", "order")) or (number and len(t) <= 10):
        if number:
            return order_status(number.group())
        _sessions[session_id] = "awaiting_order"
        return "📦 أرسل رقم طلبك وسأخبرك بحالته."

    # ---- شكوى ----
    if has_any(t, ("شكوي", "شكوى", "مشكله", "اشتكي", "سيء", "متضايق", "زعلان", "complaint")):
        _sessions[session_id] = "awaiting_complaint"
        return "نأسف لسماع ذلك 🙏\nاكتب تفاصيل شكواك (ويُفضّل ذكر رقم الطلب إن وُجد) وسنسجلها فورًا."

    # ---- أنواع التمور ----
    if has_any(t, ("انواع", "نوع", "اصناف", "منتجات", "شو عندكم", "ايش عندكم", "قائمه التمور")):
        lines = "\n".join(f"🌴 {d}" for d in DATE_TYPES)
        return f"أنواع التمور المتوفرة لدينا:\n{lines}"

    # ---- ساعات العمل ----
    if has_any(t, ("ساعات", "دوام", "مفتوح", "تفتح", "تسكر", "تغلق", "اوقات", "وقت العمل", "hours")):
        status = "🟢 نحن مفتوحون الآن." if is_open_now() else "🔴 نحن مغلقون الآن."
        return f"{HOURS_TEXT}\n\n{status}"

    # ---- تحية وشكر ----
    if has_any(t, ("شكرا", "مشكور", "يعطيك العافيه", "thanks")):
        return "العفو! 😊 هل هناك شيء آخر أساعدك فيه؟"
    if has_any(t, ("مرحبا", "السلام", "اهلا", "هلا", "صباح", "مساء", "hi", "hello")):
        return MENU

    return "عذرًا، لم أفهم طلبك 🤔\n\n" + MENU


def order_status(order_id: str) -> str:
    status = ORDERS.get(order_id)
    if status:
        return f"حالة الطلب #{order_id}:\n{status}"
    return f"لم أجد طلبًا بالرقم #{order_id}. تأكد من الرقم وحاول مجددًا."
