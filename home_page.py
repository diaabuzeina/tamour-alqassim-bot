"""قالب الصفحة الرئيسية لتمور القصيم: شعار + عنوان + نص + زر دردشة في أسفل يمين الشاشة."""

HOME_PAGE = """<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{{ store }}</title>
<style>
  :root {
    --brown: #5a3417; --brown-2: #7a4a24; --gold: #c99a3b; --cream: #fbf5ea;
    --ink: #2e1d0e; --muted: #7b6550; --green: #3f6b3a;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0; min-height: 100vh; color: var(--ink);
    font-family: "Segoe UI", Tahoma, "Noto Naskh Arabic", sans-serif;
    background: radial-gradient(circle at 50% 0%, #fff 0%, var(--cream) 55%, #f1e4cc 100%);
  }
  main { max-width: 760px; margin: 0 auto; padding: 48px 24px 140px; text-align: center; }
  .logo { width: min(300px, 70vw); height: auto; filter: drop-shadow(0 10px 24px #5a341733); }
  h1 { font-size: clamp(40px, 8vw, 64px); margin: 18px 0 6px; color: var(--brown); letter-spacing: 1px; }
  .tagline { color: var(--gold); font-size: 20px; font-weight: 600; margin: 0 0 28px; }
  .intro { font-size: 18px; line-height: 2; color: var(--muted); margin: 0 auto 36px; max-width: 620px; }
  .types { display: flex; flex-wrap: wrap; justify-content: center; gap: 14px; }
  .type {
    background: #fff; border: 1px solid #ead9b8; border-radius: 16px; padding: 16px 20px; min-width: 140px;
    box-shadow: 0 2px 8px #5a341712;
  }
  .type b { display: block; color: var(--brown); font-size: 18px; margin-bottom: 4px; }
  .type span { color: var(--muted); font-size: 14px; }
  footer { margin-top: 44px; color: var(--muted); font-size: 14px; }

  /* زر الدردشة – أسفل يمين الشاشة */
  #chat-btn {
    position: fixed; bottom: 24px; right: 24px; z-index: 20;
    display: flex; align-items: center; gap: 10px;
    background: var(--brown); color: #fff; border: 0; border-radius: 40px;
    padding: 14px 22px; font-size: 17px; font-family: inherit; cursor: pointer;
    box-shadow: 0 8px 24px #5a341755; transition: transform .15s;
  }
  #chat-btn:hover { transform: translateY(-2px); background: var(--brown-2); }

  /* نافذة الدردشة */
  #chat {
    position: fixed; bottom: 92px; right: 24px; z-index: 30;
    width: min(370px, calc(100vw - 32px)); height: min(520px, calc(100vh - 120px));
    background: #fff; border-radius: 18px; overflow: hidden;
    box-shadow: 0 16px 48px #2e1d0e40; display: none; flex-direction: column;
  }
  #chat.open { display: flex; }
  .chat-head {
    background: var(--brown); color: #fff; padding: 14px 16px;
    display: flex; align-items: center; justify-content: space-between;
  }
  .chat-head b { font-size: 16px; }
  .chat-head small { display: block; opacity: .75; font-size: 12px; }
  .chat-head button { background: none; border: 0; color: #fff; font-size: 22px; cursor: pointer; }
  #log { flex: 1; overflow-y: auto; padding: 14px; display: flex; flex-direction: column; gap: 10px; background: var(--cream); }
  .msg { max-width: 85%; padding: 10px 13px; border-radius: 14px; white-space: pre-wrap; line-height: 1.7; font-size: 15px; }
  .bot { background: #fff; align-self: flex-start; box-shadow: 0 1px 2px #0001; }
  .me { background: var(--gold); color: #fff; align-self: flex-end; }
  .chips { display: flex; gap: 6px; padding: 8px 12px 0; flex-wrap: wrap; background: #fff; }
  .chips button {
    border: 1px solid #ead9b8; background: #fff; color: var(--brown); border-radius: 14px;
    padding: 5px 10px; font-size: 13px; font-family: inherit; cursor: pointer;
  }
  #f { display: flex; gap: 8px; padding: 10px 12px 12px; background: #fff; }
  #q { flex: 1; padding: 10px 12px; border-radius: 10px; border: 1px solid #ead9b8; font-size: 15px; font-family: inherit; }
  #f button { border: 0; border-radius: 10px; background: var(--brown); color: #fff; padding: 0 16px; font-family: inherit; cursor: pointer; }
</style>
</head>
<body>
<main>
  <!-- الشعار -->
  <svg class="logo" viewBox="0 0 300 300" role="img" aria-label="شعار {{ store }}">
    <defs>
      <radialGradient id="bg" cx="50%" cy="40%" r="60%">
        <stop offset="0" stop-color="#fffaf0"/><stop offset="1" stop-color="#f3e2c0"/>
      </radialGradient>
      <linearGradient id="date" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#9a5a2a"/><stop offset="1" stop-color="#4e2a10"/>
      </linearGradient>
    </defs>
    <circle cx="150" cy="150" r="140" fill="url(#bg)" stroke="#c99a3b" stroke-width="6"/>
    <circle cx="150" cy="150" r="126" fill="none" stroke="#c99a3b" stroke-width="1.5" stroke-dasharray="3 6"/>
    <!-- جذع النخلة -->
    <path d="M146 230 C144 200 146 160 150 118 C154 160 156 200 154 230 Z" fill="#7a4a24"/>
    <g stroke="#5a3417" stroke-width="1.4" opacity=".5">
      <line x1="146" y1="215" x2="154" y2="211"/><line x1="146" y1="198" x2="154" y2="194"/>
      <line x1="147" y1="181" x2="154" y2="177"/><line x1="147" y1="164" x2="153" y2="160"/>
      <line x1="148" y1="147" x2="153" y2="143"/>
    </g>
    <!-- السعف -->
    <g fill="#3f6b3a">
      <path d="M150 118 C120 95 88 98 62 118 C92 106 120 108 150 122 Z"/>
      <path d="M150 118 C180 95 212 98 238 118 C208 106 180 108 150 122 Z"/>
      <path d="M150 116 C128 84 100 72 74 76 C104 84 128 98 150 120 Z"/>
      <path d="M150 116 C172 84 200 72 226 76 C196 84 172 98 150 120 Z"/>
      <path d="M150 116 C142 86 134 66 116 52 C134 74 142 92 148 120 Z"/>
      <path d="M150 116 C158 86 166 66 184 52 C166 74 158 92 152 120 Z"/>
    </g>
    <!-- عناقيد التمر -->
    <g fill="url(#date)">
      <ellipse cx="132" cy="134" rx="6" ry="9"/><ellipse cx="124" cy="146" rx="6" ry="9"/>
      <ellipse cx="138" cy="148" rx="6" ry="9"/><ellipse cx="130" cy="160" rx="6" ry="9"/>
      <ellipse cx="168" cy="134" rx="6" ry="9"/><ellipse cx="176" cy="146" rx="6" ry="9"/>
      <ellipse cx="162" cy="148" rx="6" ry="9"/><ellipse cx="170" cy="160" rx="6" ry="9"/>
    </g>
    <!-- الأرض -->
    <path d="M78 232 Q150 214 222 232" fill="none" stroke="#c99a3b" stroke-width="4" stroke-linecap="round"/>
    <text x="150" y="262" text-anchor="middle" font-size="22" font-weight="700" fill="#5a3417"
          font-family="Segoe UI, Tahoma, sans-serif">تمور القصيم</text>
  </svg>

  <h1>{{ store }}</h1>
  <p class="tagline">من النخلة إلى مائدتك… بطعم الأصالة</p>

  <p class="intro">
    التمر رفيق موائدنا منذ القدم، وزاد الصائم عند فطوره، وهدية الكرم في المجالس.
    نختار لكم أجود الأنواع من مزارع موثوقة، ونحفظها ونغلّفها بعناية لتصلكم طازجة كما قُطفت.
    غنيّ بالألياف والمعادن والطاقة الطبيعية، وحبّات قليلة منه تكفي لتمنحك النشاط طوال اليوم.
  </p>

  <div class="types">
    <div class="type"><b>عجوة</b><span>طرية وغنية بالطعم</span></div>
    <div class="type"><b>مجدول</b><span>ملك التمور حجمًا</span></div>
    <div class="type"><b>برحي</b><span>حلاوة خفيفة ناعمة</span></div>
    <div class="type"><b>زهدي</b><span>مثالي للطبخ والمعمول</span></div>
    <div class="type"><b>دقلة نور</b><span>ذهبية شفافة</span></div>
  </div>

  <footer>لديك سؤال عن طلبك أو ساعات العمل؟ اضغط زر المحادثة في أسفل الشاشة.</footer>
</main>

<!-- نافذة الدردشة -->
<section id="chat" aria-label="محادثة خدمة العملاء">
  <div class="chat-head">
    <div><b>🌴 مساعد {{ store }}</b><small>نرد عليك فورًا</small></div>
    <button id="close" aria-label="إغلاق">✕</button>
  </div>
  <div id="log"><div class="msg bot">{{ welcome }}</div></div>
  <div class="chips">
    <button data-q="طلب 1002">📦 حالة طلب</button>
    <button data-q="شكوى">📝 شكوى</button>
    <button data-q="ساعات العمل">🕘 ساعات العمل</button>
  </div>
  <form id="f"><input id="q" placeholder="اكتب رسالتك..." autocomplete="off"><button>إرسال</button></form>
</section>

<button id="chat-btn">💬 ابدأ المحادثة</button>

<script>
  const chat = document.getElementById("chat"), log = document.getElementById("log"), q = document.getElementById("q");
  let sid; try { sid = localStorage.getItem("sid"); } catch (e) {}
  if (!sid) { sid = Math.random().toString(36).slice(2); try { localStorage.setItem("sid", sid); } catch (e) {} }

  document.getElementById("chat-btn").onclick = () => { chat.classList.toggle("open"); if (chat.classList.contains("open")) q.focus(); };
  document.getElementById("close").onclick = () => chat.classList.remove("open");

  function add(text, who) {
    const d = document.createElement("div");
    d.className = "msg " + who; d.textContent = text;
    log.appendChild(d); log.scrollTop = log.scrollHeight;
  }
  async function send(text) {
    if (!text.trim()) return;
    add(text, "me"); q.value = "";
    try {
      const r = await fetch("/api/chat", { method: "POST", headers: { "Content-Type": "application/json" },
                                           body: JSON.stringify({ message: text, session_id: sid }) });
      add((await r.json()).reply || "حدث خطأ", "bot");
    } catch (e) { add("تعذّر الاتصال بالسيرفر.", "bot"); }
  }
  document.getElementById("f").onsubmit = e => { e.preventDefault(); send(q.value); };
  document.querySelectorAll(".chips button").forEach(b => b.onclick = () => send(b.dataset.q));
</script>
</body>
</html>
"""
