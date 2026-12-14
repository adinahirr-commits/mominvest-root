#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
הכתבה "איך פותחים תיק השקעות" בלשונית משלה: /patichat-tik/
משתמש בכרום של build.py (HEAD/FOOT/page), בלי להריץ את בניית כל האתר.

  python3 build/patichat_tik.py
"""
import os, sys, html
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

URL = B.SITE + "/patichat-tik/"
TITLE = "איך פותחים תיק השקעות? המדריך המלא, צעד אחרי צעד | אמא משקיעה"
H1 = "איך פותחים תיק השקעות על השם שלך"
DESC = ("איך פותחים תיק השקעות בבית השקעות בישראל: מה צריך להכין, איך נראה התהליך, "
        "מאיזה סכום אפשר להתחיל, ולינקים לפתיחת חשבון בפייר, אלטשולר שחם, מיטב, פסגות, אקסלנס ו-IBI.")
LEAD = "פתיחת תיק השקעות נשמעת כמו משהו גדול ומסובך. בפועל זה טופס אונליין של כחצי שעה. הנה כל מה שצריך לדעת, ולאן נכנסים."
UPDATED = "2026-12-14"

# (key, name, logo, logo-class, min, text, url, btn) — לפי הסכום שאפשר להתחיל ממנו, כמו בדף האני מאמין
BROKERS = [
    ("fair", "פייר (FAIR)", "fair.svg", "lg-fair", "כל סכום, גם 250 ₪",
     "למי שמתחילה מסכום קטן. מושך מהבנק וקונה לבד כל חודש. רק קרנות נאמנות, כולל קרנות שמחקות מדד.",
     "https://go.fair.co.il/mominvest", "לפתיחת חשבון בפייר ↗"),
    ("altshuler", "אלטשולר שחם טרייד", "altshuler.png", "lg-altshuler", "5,000 ₪ ומעלה",
     "למי שמתחילה מ-5,000 ₪ ורוצה ליווי בצעדים הראשונים: הדרכה על המערכת, והשקעה חודשית קבועה בהוראת קבע.",
     "https://digitalsolutions.as-invest.co.il/trade_OnBoarding/?utm_source=Mominvest&amp;utm_medium=Link", "לפתיחת חשבון באלטשולר ↗"),
    ("meitav", "מיטב טרייד", "meitav.png", "lg-meitav", "5,000 ₪ ומעלה",
     "חבר הבורסה החוץ-בנקאי הגדול בישראל. מסחר בארץ ובארה״ב באפליקציה אחת. אזרחיות ארה״ב שגרות בישראל יכולות לפתוח (עם טופס W9).",
     "https://landing.meitav.co.il/he-IL/landing/trade/tradeleads?utm_source=%D7%90%D7%9E%D7%90%20%D7%9E%D7%A9%D7%A7%D7%99%D7%A2%D7%94&amp;utm_medium=%D7%A2%D7%93%D7%99%20%D7%A1%D7%95%D7%9E%D7%9A",
     "לפתיחת חשבון במיטב ↗"),
    ("psagot", "פסגות טרייד", "psagot.png", "lg-psagot", "10,000 ₪ ומעלה",
     "למי שמחפשת עמלות נמוכות. מניות וקרנות בישראל ובארה״ב, והוראת קבע אוטומטית לקרנות נאמנות.",
     "https://www.psagotrade.com/en/mominvest/", "לפתיחת חשבון בפסגות ↗"),
    ("excellence", "אקסלנס טרייד", "excellence.png", "lg-excellence", "10,000 ₪ ומעלה",
     "למי שרוצה שהקנייה החודשית תקרה לבד: קנייה אוטומטית כל חודש, גם קרנות סל וגם קרנות נאמנות. מבית הפניקס.",
     "https://xnestrade.xnes.co.il/page/101?customerCode=a93dbb97", "לפתיחת חשבון באקסלנס ↗"),
    ("ibi", "IBI טרייד", "ibi.svg", "lg-ibi", "15,000 ₪ ומעלה",
     "למי שמתחילה עם סכום גדול יותר. מניות וקרנות בישראל ובארה״ב.",
     "https://cloud.mc.ibi.co.il/rc?c=C00014018&amp;k=E25", "לפתיחת חשבון ב-IBI ↗"),
]

FAQ = [
    ("כמה זמן לוקח לפתוח תיק השקעות?",
     "הטופס עצמו לוקח בדרך כלל כחצי שעה, אונליין מהטלפון או מהמחשב. אחרי השליחה בית ההשקעות בודק את הפרטים, ובדרך כלל תוך כמה ימי עסקים החשבון פתוח ואפשר להעביר אליו כסף."),
    ("אילו מסמכים צריך כדי לפתוח תיק השקעות?",
     "תעודת זהות או רישיון נהיגה (לא צריך את הספח), ופרטי חשבון בנק על השם שלך. אזרחית ארה״ב צריכה גם טופס W9, ובמיטב טרייד זה מתאפשר למי שגרה בישראל. כל בית השקעות מבקש קצת אחרת, ולכן כדאי להסתכל ברשימה שמופיעה אצלם בטופס."),
    ("כמה כסף צריך כדי להתחיל?",
     "תלוי בבית ההשקעות. בפייר אפשר להתחיל מ-250 ₪, באלטשולר ובמיטב מ-5,000 ₪, בפסגות ובאקסלנס מ-10,000 ₪, וב-IBI מ-15,000 ₪."),
    ("הכסף בתיק רשום על השם שלי?",
     "כן. הניירות שאת קונה רשומים על שמך, ובית ההשקעות הוא גוף מפוקח שמחזיק אותם בשבילך. את יכולה למכור ולמשוך את הכסף לחשבון הבנק שלך מתי שתחליטי."),
    ("יש לי כבר תיק באחד מבתי ההשקעות. צריך לפתוח חדש?",
     "לא. אם כבר יש לך חשבון שעובד, ממשיכות איתו. הלינקים כאן מיועדים למי שעוד לא פתחה."),
]

# צבע עליון לכל כרטיס (פלטת האתר, לא צבעי המותגים, כדי שלא ייראה כדירוג)
TOPS = ["var(--pink)", "var(--vista)", "var(--lime)", "var(--sky)", "var(--pink)", "var(--vista)"]

cards = "\n".join(
    '<li class="bcard" style="--top:%s"><div class="logo"><img class="%s" src="/assets/brokers/%s" alt="" loading="lazy"></div>'
    '<h3>%s</h3><span class="min"><span aria-hidden="true">💰 </span>להתחלה: %s</span><p>%s</p>'
    '<a class="btn" data-b="%s" href="%s" target="_blank" rel="sponsored noopener" aria-label="%s (נפתח בחלון חדש)">%s</a></li>'
    % (TOPS[i], cls, logo, name, mn.replace("ומעלה", "").strip(), txt, k, url,
       btn.replace(" ↗", ""), btn)
    for i, (k, name, logo, cls, mn, txt, url, btn) in enumerate(BROKERS))

faq_html = "\n".join("<details><summary>%s</summary>\n<p>%s</p>\n</details>" % (q, a) for q, a in FAQ)

PREP = [
    ("🪪", "תעודת זהות או רישיון נהיגה", "לא צריך את הספח.", "pk"),
    ("🏦", "חשבון בנק על השם שלך", "משם יעבור הכסף לתיק, ולשם הוא יחזור כשתמכרי.", "sk"),
    ("📱", "טלפון ומייל", "לקבלת קוד אימות במהלך הטופס.", "lm"),
    ("🇺🇸", "אזרחית ארה״ב?", "צריך גם טופס W9. במיטב טרייד אזרחיות ארה״ב שגרות בישראל יכולות לפתוח חשבון.", "vs"),
]
prep = "\n".join('<li class="prep %s"><span class="ic" aria-hidden="true">%s</span><h3>%s</h3><p>%s</p></li>' % (c, i, t, d)
                 for i, t, d, c in PREP)

STEPS = [
    ("🧭", "בוחרות בית השקעות", "הכי פשוט לבחור לפי הסכום שאת רוצה להתחיל ממנו. בתי ההשקעות למטה מסודרים בדיוק לפי זה."),
    ("🖱️", "נכנסות לטופס פתיחת החשבון", "דרך הלינק של בית ההשקעות, מהטלפון או מהמחשב."),
    ("📸", "ממלאות פרטים ומצלמות תעודה", "תעודת זהות או רישיון נהיגה, ולפעמים גם צילום פנים לאימות."),
    ("📝", "עונות על שאלון קצר", "שאלות על הניסיון שלך בהשקעות ומאיפה הכסף מגיע. זו חובה לפי החוק, ואין תשובה \"נכונה\". עונות בכנות."),
    ("🔗", "מחברות חשבון בנק", "חשבון על השם שלך שממנו תעבירי כסף."),
    ("⏳", "מחכות לאישור", "בדרך כלל כמה ימי עסקים. מקבלות מייל או הודעה שהחשבון פתוח."),
    ("🌱", "מעבירות כסף ומגדירות קנייה חודשית", "העברה בנקאית לחשבון החדש, ואז בוחרות במה להשקיע. בחלק מבתי ההשקעות אפשר להגדיר שהקנייה תקרה לבד כל חודש. ככה זה הופך להרגל ולא למשימה."),
]
steps = "\n".join('<li><span class="num" aria-hidden="true">%d</span><div><h3><span aria-hidden="true">%s </span>%s</h3><p>%s</p></div></li>' % (n + 1, i, t, d)
                  for n, (i, t, d) in enumerate(STEPS))

STYLE = """<style>
.pt{--pks:#FCE1EF;--sks:#E3F2FA;--lms:#F4F6D2;--vss:#E8ECFF}
.pt-hero{background:radial-gradient(circle at 85% 15%,#fff 0,transparent 40%),linear-gradient(135deg,var(--pks) 0%,var(--sks) 55%,var(--lms) 100%);padding:clamp(40px,7vw,80px) 0 clamp(36px,6vw,64px);text-align:center}
.pt-hero h1{max-width:18ch;margin:0 auto}
.pt-hero .lead{color:#3F3D52;max-width:46ch;margin:16px auto 0;font-size:1.2rem}
.pt-hero .meta{color:#4F4E60;font-size:.95rem;margin-top:14px}
.pt-hero .meta a{font-weight:700}
.chips{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:22px 0 0;padding:0;list-style:none}
.chips li{background:#fff;border-radius:100px;padding:8px 16px;font-weight:700;font-size:1rem;box-shadow:var(--shadow)}
.hero-btns{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:26px}
.hero-btns .btn.ghost{background:#fff;border-color:var(--ink)}
.toc{background:#fff;border:2px solid var(--line);border-radius:20px;padding:16px 20px;margin:28px 0}
.toc h2{font-size:1.05rem;margin:0 0 8px!important}
.toc ol{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0!important;margin:0!important}
.toc li{margin:0!important}
.toc a{display:inline-flex;align-items:center;min-height:44px;padding:6px 14px;border-radius:100px;background:var(--pks);font-weight:700;font-size:1rem;text-decoration:none}
.toc a:hover{background:var(--pink)}
.pt .article>.wrap{padding-top:clamp(28px,5vw,44px)}
.pt .article p,.pt .article li{font-size:1.15rem;line-height:1.8}
.pt .sum{background:var(--lms);border:0;border-radius:22px;padding:22px 24px;margin:26px 0}
.pt .sum h2{font-size:1.25rem;margin:0 0 8px}
.pt .sum p{margin:0}
.what{display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:start;background:var(--sks);border-radius:22px;padding:20px 22px;margin:14px 0}
.what .ic{font-size:2.2rem;line-height:1}
.what p{margin:0 0 .6em}.what p:last-child{margin:0}
.preps{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;list-style:none;padding:0!important;margin:16px 0 0!important}
.prep{border-radius:22px;padding:20px;margin:0!important}
.prep.pk{background:var(--pks)}.prep.sk{background:var(--sks)}.prep.lm{background:var(--lms)}.prep.vs{background:var(--vss)}
.prep .ic{display:grid;place-items:center;width:52px;height:52px;border-radius:16px;background:#fff;font-size:1.6rem;margin-bottom:10px}
.pt .prep h3{margin:0 0 4px;font-size:1.15rem}
.pt .prep p{margin:0;font-size:1.05rem;line-height:1.6}
.steps{list-style:none;padding:0!important;margin:20px 0 0!important;position:relative}
.steps::before{content:"";position:absolute;inset-inline-start:23px;top:10px;bottom:10px;width:4px;border-radius:4px;background:linear-gradient(var(--pink),var(--vista),var(--lime))}
.steps li{display:grid;grid-template-columns:50px 1fr;gap:14px;align-items:start;margin:0 0 14px!important;position:relative}
.steps .num{width:50px;height:50px;border-radius:50%;display:grid;place-items:center;font-weight:900;font-size:1.2rem;background:var(--pink);border:4px solid var(--canvas)}
.steps li:nth-child(3n+2) .num{background:var(--vista)}
.steps li:nth-child(3n) .num{background:var(--lime)}
.steps li>div{background:#fff;border:1px solid var(--line);border-radius:18px;padding:14px 18px;box-shadow:var(--shadow)}
.pt .steps h3{margin:0 0 4px;font-size:1.15rem}
.pt .steps p{margin:0;font-size:1.05rem;line-height:1.65}
.brk-sec{background:linear-gradient(180deg,var(--pks),#FFF5FA);padding:clamp(44px,7vw,76px) 0;scroll-margin-top:70px}
.brk-sec .head{text-align:center;max-width:50ch;margin:0 auto}
.brk-sec .head p{color:#3F3D52;font-size:1.12rem;margin:12px 0 0}
.bgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px;margin:28px 0 0;padding:0;list-style:none}
.bcard{background:#fff;border-radius:24px;padding:0 20px 22px;display:flex;flex-direction:column;gap:10px;box-shadow:0 18px 40px -24px rgba(25,26,46,.3);border-top:8px solid var(--top);overflow:hidden}
.bcard .logo{height:72px;display:flex;align-items:center;border-bottom:1px dashed var(--line)}
.bcard .logo img{max-height:40px;max-width:160px;width:auto}
.bcard .logo img.lg-ibi{max-height:44px}.bcard .logo img.lg-fair{max-height:30px}.bcard .logo img.lg-meitav{max-height:34px}
.bcard h3{font-size:1.25rem;margin:4px 0 0}
.bcard .min{display:inline-block;width:fit-content;font-size:.98rem;font-weight:800;background:var(--lms);color:#3D430C;border-radius:100px;padding:5px 14px}
.bcard p{margin:0;font-size:1.05rem;line-height:1.6;color:#3F3D52}
.bcard .btn{margin-top:auto;min-height:52px;font-size:1.05rem;padding:11px 20px}
.transp{background:#fff;border:2px dashed #E4C9D8;border-radius:18px;padding:14px 18px;font-size:1rem;line-height:1.65;color:#3F3D52;margin:22px auto 0;max-width:760px}
.next{display:grid;grid-template-columns:auto 1fr;gap:16px;align-items:start;background:var(--vss);border-radius:22px;padding:20px 22px;margin:14px 0}
.next .ic{font-size:2.2rem;line-height:1}
.next p{margin:0}
.pt .faq details{background:#fff;border:2px solid var(--line);border-radius:18px;padding:0;margin-bottom:12px;overflow:hidden}
.pt .faq details[open]{border-color:var(--pink)}
.pt .faq summary{list-style:none;display:flex;justify-content:space-between;align-items:center;gap:12px;min-height:56px;padding:12px 18px;font-weight:800;font-size:1.1rem;cursor:pointer}
.pt .faq summary::-webkit-details-marker{display:none}
.pt .faq summary::after{content:"+";flex:none;display:grid;place-items:center;width:32px;height:32px;border-radius:50%;background:var(--pks);font-size:1.3rem;font-weight:900}
.pt .faq details[open] summary::after{content:"−";background:var(--pink)}
.pt .faq details p{margin:0;padding:0 18px 16px;font-size:1.08rem}
.pt .disc{font-size:.98rem;color:#4F4E60;margin-top:22px}
@media(max-width:560px){.steps::before{inset-inline-start:21px}.steps li{grid-template-columns:44px 1fr;gap:10px}.steps .num{width:44px;height:44px}.chips li{font-size:.95rem}}
</style>"""

body = """
<p>
הרבה אמהות כותבות לי שהן יודעות כבר שנים שהן צריכות לפתוח תיק השקעות.<br>
ושהן פשוט לא יודעות מאיפה מתחילים.<br>
איזה בית השקעות, כמה כסף צריך, ומה אם אני לוחצת על משהו לא נכון.<br>
אז הנה הכל במקום אחד. בלי ז'רגון. 💛
</p>

<nav class="toc" aria-labelledby="toc-h">
<h2 id="toc-h">בכתבה הזו</h2>
<ol>
<li><a href="#ma-ze">מה זה תיק השקעות</a></li>
<li><a href="#lehachin">מה להכין</a></li>
<li><a href="#tsaadim">7 הצעדים</a></li>
<li><a href="#batey-hashkaot">איפה פותחות</a></li>
<li><a href="#shealot">שאלות נפוצות</a></li>
</ol>
</nav>

<div class="box sum">
<h2>בקצרה: איך פותחים תיק השקעות?</h2>
<p>
בוחרות בית השקעות (חבר בורסה) לפי הסכום שאת רוצה להתחיל ממנו, נכנסות לטופס פתיחת החשבון באתר שלו, ממלאות פרטים אישיים, מצלמות תעודת זהות או רישיון נהיגה, עונות על שאלון קצר ומחברות חשבון בנק על השם שלך. אחרי שהחשבון נפתח מעבירות אליו כסף בהעברה בנקאית, ואפשר להגדיר קנייה חודשית קבועה. התהליך כולו אונליין ולוקח בדרך כלל כחצי שעה.
</p>
</div>

<h2 id="ma-ze">מה זה בעצם תיק השקעות?</h2>
<div class="what"><span class="ic" aria-hidden="true">💼</span><div>
<p>תיק השקעות (קוראים לו גם חשבון מסחר עצמאי) הוא חשבון על השם שלך בבית השקעות. דרכו את קונה קרנות, מניות ואגרות חוב, והם נשמרים שם בשבילך. זה דומה לחשבון בנק, רק שבמקום שהכסף ישכב בעובר ושב, הוא מושקע.</p>
<p>בית ההשקעות הוא גוף מפוקח. הניירות שאת קונה רשומים על השם שלך, ואת מחליטה מתי לקנות, מתי למכור ומתי להחזיר את הכסף לבנק.</p>
</div></div>

<h2 id="lehachin">מה צריך להכין לפני שמתחילות</h2>
<ul class="preps">
%s
</ul>

<h2 id="tsaadim">איך נראה התהליך, צעד אחרי צעד</h2>
<ol class="steps">
%s
</ol>
""" % (prep, steps)

brokers_sec = """
<section class="brk-sec" id="batey-hashkaot" aria-labelledby="bh-h">
<div class="wrap wide">
<div class="head">
<span class="eyebrow">הצעד הבא שלך</span>
<h2 id="bh-h">איפה פותחות: בתי ההשקעות שאמא משקיעה עובדת איתם</h2>
<p>כולם גופים מפוקחים, והכסף נשאר על השם שלך. הם מסודרים לפי הסכום שאפשר להתחיל ממנו.</p>
</div>
<ul class="bgrid">
%s
</ul>
<p class="transp">💛 <b>שקיפות:</b> אלה קישורי שותפות. אם תפתחי חשבון דרכם, בית ההשקעות משלם לי עמלה, בלי שום עלות נוספת עבורך. הסדר הוא לפי הסכום להתחלה, ואינו דירוג או המלצה. ההטבות לחשבון חדש משתנות מזמן לזמן, והתנאים המעודכנים מופיעים אצלם בדף. אם כבר יש לך חשבון באחד מהם, אין צורך לפתוח חדש.</p>
</div>
</section>
""" % cards

body2 = """
<h2>ואחרי שהתיק פתוח?</h2>
<div class="next"><span class="ic" aria-hidden="true">🌷</span>
<p>פתיחת התיק היא רק הכלי. השאלה האמיתית היא כמה כסף נכנס אליו, לאיזו מטרה ובמה הוא מושקע. לכסף שתצטרכי בקרוב כדאי להכיר את <a class="textlink" href="/blog/keren-kaspit/">הקרן הכספית</a>, ועל ההשקעה לטווח ארוך כתבתי ב<a class="textlink" href="/blog/snp-500/">מאמר על מדד S&amp;P 500</a>.</p>
</div>

<h2 id="shealot">שאלות שאמהות שואלות על פתיחת תיק</h2>
<div class="faq">
%s
</div>

<p class="disc">המידע כאן כללי ואינו ייעוץ השקעות או המלצה לפעולה. התנאים, הסכומים המינימליים וההטבות נקבעים על ידי בתי ההשקעות ועשויים להשתנות, ולכן כדאי לבדוק אותם אצלם לפני הפתיחה.</p>
""" % faq_html
author = """
<div class="author">
  <img src="/assets/adi.webp" alt="עדי סומך">
  <p><strong>עדי סומך, אמא משקיעה</strong>אמא לשתי בנות, בעלת עסק, ומלווה אמהות בישראל להפוך כמה מאות שקלים בחודש להון משפחתי. בלי ז'רגון, בלי פחד, צעד אחרי צעד. <a class="textlink" href="/">עוד עליי »</a></p>
</div>"""

cta = """
<div class="cta-block">
  <h2>רוצה שמישהי תעשה איתך את זה, צעד אחרי צעד?</h2>
  <p>הליווי של אמא משקיעה: 28 יום שבסופם הכסף שלך מסודר ועובד בשבילך. עם עדי, בקבוצה קטנה.</p>
  <a class="btn" href="%s?utm_source=site&utm_medium=patichat-tik">לכל הפרטים על הליווי »</a>
</div>""" % B.LIVUI


page_body = STYLE + """
<div class="pt">
<div class="pt-hero"><div class="wrap">
  <span class="eyebrow">פתיחת תיק השקעות</span>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <ul class="chips" aria-label="בקצרה">
    <li><span aria-hidden="true">⏱️ </span>כחצי שעה</li>
    <li><span aria-hidden="true">📱 </span>הכל אונליין</li>
    <li><span aria-hidden="true">💛 </span>הכסף על השם שלך</li>
  </ul>
  <div class="hero-btns">
    <a class="btn" href="#batey-hashkaot">לבתי ההשקעות ↓</a>
    <a class="btn ghost" href="#tsaadim">איך זה עובד ↓</a>
  </div>
  <p class="meta">מאת <a href="/">עדי סומך</a> · עודכן %s</p>
</div></div>
<article class="article" aria-label="איך פותחים תיק השקעות"><div class="wrap">
%s
</div></article>
%s
<article class="article" aria-label="אחרי שהתיק פתוח"><div class="wrap">
%s
%s
%s
</div></article>
</div>
<script>
document.querySelectorAll('.bcard .btn[data-b]').forEach(function(a){a.addEventListener('click',function(){try{window.miHit&&miHit('patichat-tik-'+a.dataset.b)}catch(e){}})});
</script>
""" % (H1, html.escape(LEAD), B.heb_date(UPDATED), body, brokers_sec, body2, cta, author)

graph = [B.ORG, B.ADI, B.WEBSITE,
         {"@type": "Article", "@id": URL + "#article", "headline": H1, "description": DESC,
          "url": URL, "inLanguage": "he", "datePublished": UPDATED, "dateModified": UPDATED,
          "author": {"@id": B.ADI["@id"]}, "publisher": {"@id": B.ORG["@id"]}, "mainEntityOfPage": URL},
         {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "דף הבית", "item": B.SITE + "/"},
             {"@type": "ListItem", "position": 2, "name": "פתיחת תיק השקעות", "item": URL}]}]
faq = B.faq_ld(body2)
if faq: graph.append(faq)

out = B.page(TITLE, DESC, URL, page_body, "patichat-tik", graph, ogtype="article")
B.write(os.path.join(B.ROOT, "patichat-tik", "index.html"), out)
print("built: /patichat-tik/")
