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

cards = "\n".join(
    '<div class="bcard"><div class="logo"><img class="%s" src="/assets/brokers/%s" alt="%s" loading="lazy"></div>'
    '<h3>%s</h3><span class="min">%s</span><p>%s</p>'
    '<a class="btn" data-b="%s" href="%s" target="_blank" rel="sponsored noopener">%s</a></div>'
    % (cls, logo, name, name, mn, txt, k, url, btn)
    for k, name, logo, cls, mn, txt, url, btn in BROKERS)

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
faq_html = "\n".join("<details><summary>%s</summary>\n<p>%s</p>\n</details>" % (q, a) for q, a in FAQ)

STYLE = """<style>
.bgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px;margin:24px 0 8px}
.bcard{background:#fff;border:1px solid var(--line);border-radius:24px;padding:22px 20px;display:flex;flex-direction:column;gap:10px;box-shadow:var(--shadow)}
.bcard .logo{height:56px;display:flex;align-items:center}
.bcard .logo img{max-height:40px;max-width:160px;width:auto}
.bcard .logo img.lg-ibi{max-height:44px}.bcard .logo img.lg-fair{max-height:30px}.bcard .logo img.lg-meitav{max-height:34px}
.article .bcard h3{font-size:1.2rem;margin:0}
.bcard .min{display:inline-block;width:fit-content;font-size:.85rem;font-weight:800;background:#F4F6D2;color:#4D5410;border-radius:100px;padding:3px 12px}
.article .bcard p{margin:0;font-size:1rem;line-height:1.55;color:#4A4462}
.bcard .btn{margin-top:auto;min-height:50px;font-size:1rem;padding:11px 20px}
.transp{background:#fff;border:1px dashed #E4C9D8;border-radius:18px;padding:14px 18px;font-size:.95rem;line-height:1.6;color:#4A4462;margin:14px 0 0}
.steps{counter-reset:s;list-style:none;padding:0!important}
.steps li{counter-increment:s;position:relative;padding-inline-start:46px!important;margin-bottom:18px!important}
.steps li::before{content:counter(s);position:absolute;inset-inline-start:0;top:0;width:32px;height:32px;border-radius:50%;background:var(--pink);font-weight:800;display:grid;place-items:center}
</style>"""

body = """
<p>
הרבה אמהות כותבות לי שהן יודעות כבר שנים שהן צריכות לפתוח תיק השקעות.<br>
ושהן פשוט לא יודעות מאיפה מתחילים.<br>
איזה בית השקעות, כמה כסף צריך, ומה אם אני לוחצת על משהו לא נכון.<br>
אז הנה הכל במקום אחד. בלי ז'רגון.
</p>

<div class="box">
<h3>בקצרה: איך פותחים תיק השקעות?</h3>
<p>
בוחרות בית השקעות (חבר בורסה) לפי הסכום שאת רוצה להתחיל ממנו, נכנסות לטופס פתיחת החשבון באתר שלו, ממלאות פרטים אישיים, מצלמות תעודת זהות או רישיון נהיגה, עונות על שאלון קצר ומחברות חשבון בנק על השם שלך. אחרי שהחשבון נפתח מעבירות אליו כסף בהעברה בנקאית, ואפשר להגדיר קנייה חודשית קבועה. התהליך כולו אונליין ולוקח בדרך כלל כחצי שעה.
</p>
</div>

<h2>מה זה בעצם תיק השקעות?</h2>
<p>
תיק השקעות (קוראים לו גם חשבון מסחר עצמאי) הוא חשבון על השם שלך בבית השקעות. דרכו את קונה קרנות, מניות ואגרות חוב, והם נשמרים שם בשבילך. זה דומה לחשבון בנק, רק שבמקום שהכסף ישכב בעובר ושב, הוא מושקע.
</p>
<p>
בית ההשקעות הוא גוף מפוקח. הניירות שאת קונה רשומים על השם שלך, ואת מחליטה מתי לקנות, מתי למכור ומתי להחזיר את הכסף לבנק.
</p>

<h2>מה צריך להכין לפני שמתחילות</h2>
<ul>
<li><strong>תעודת זהות או רישיון נהיגה.</strong> לא צריך את הספח.</li>
<li><strong>פרטי חשבון בנק על השם שלך.</strong> משם יעבור הכסף לתיק, ולשם הוא יחזור כשתמכרי.</li>
<li><strong>טלפון ומייל</strong> לאימות.</li>
<li><strong>אזרחית ארה״ב?</strong> צריך גם טופס W9. במיטב טרייד אזרחיות ארה״ב שגרות בישראל יכולות לפתוח חשבון.</li>
</ul>

<h2>איך נראה התהליך, צעד אחרי צעד</h2>
<ol class="steps">
<li><strong>בוחרות בית השקעות.</strong> הדבר הכי פשוט הוא לבחור לפי הסכום שאת רוצה להתחיל ממנו. כל בתי ההשקעות שכאן למטה מסודרים בדיוק לפי זה.</li>
<li><strong>נכנסות לטופס פתיחת החשבון.</strong> דרך הלינק של בית ההשקעות, מהטלפון או מהמחשב.</li>
<li><strong>ממלאות פרטים אישיים ומצלמות תעודה.</strong> תעודת זהות או רישיון נהיגה, ולפעמים גם צילום פנים לאימות.</li>
<li><strong>עונות על שאלון.</strong> שאלות על הניסיון שלך בהשקעות ומאיפה הכסף מגיע. זו חובה לפי החוק, ואין פה תשובה "נכונה". עונות בכנות.</li>
<li><strong>מחברות חשבון בנק.</strong> חשבון על השם שלך שממנו תעבירי כסף.</li>
<li><strong>מחכות לאישור.</strong> בדרך כלל כמה ימי עסקים. מקבלות מייל או הודעה שהחשבון פתוח.</li>
<li><strong>מעבירות כסף ומגדירות קנייה חודשית.</strong> העברה בנקאית לחשבון החדש, ואז בוחרות במה להשקיע. בחלק מבתי ההשקעות אפשר להגדיר שהקנייה תקרה לבד כל חודש, וזה בדיוק מה שהופך את זה להרגל ולא למשימה.</li>
</ol>

<h2>איפה פותחות: בתי ההשקעות שאמא משקיעה עובדת איתם</h2>
<p>
כולם גופים מפוקחים, והכסף נשאר על השם שלך. הם מסודרים לפי הסכום שאפשר להתחיל ממנו.
</p>
<div class="bgrid">
%s
</div>
<p class="transp">💛 <b>שקיפות:</b> אלה קישורי שותפות. אם תפתחי חשבון דרכם, בית ההשקעות משלם לי עמלה, בלי שום עלות נוספת עבורך. הסדר הוא לפי הסכום להתחלה, ואינו דירוג או המלצה. ההטבות לחשבון חדש משתנות מזמן לזמן, והתנאים המעודכנים מופיעים אצלם בדף. אם כבר יש לך חשבון באחד מהם, אין צורך לפתוח חדש.</p>

<h2>ואחרי שהתיק פתוח?</h2>
<p>
פתיחת התיק היא רק הכלי. השאלה האמיתית היא כמה כסף נכנס אליו, לאיזו מטרה ובמה הוא מושקע. לכסף שתצטרכי בקרוב כדאי להכיר את <a class="textlink" href="/blog/keren-kaspit/">הקרן הכספית</a>, ועל ההשקעה לטווח ארוך כתבתי ב<a class="textlink" href="/blog/snp-500/">מאמר על מדד S&amp;P 500</a>.
</p>

<h2>שאלות שאמהות שואלות על פתיחת תיק</h2>
%s

<p class="micro">המידע כאן כללי ואינו ייעוץ השקעות או המלצה לפעולה. התנאים, הסכומים המינימליים וההטבות נקבעים על ידי בתי ההשקעות ועשויים להשתנות, ולכן כדאי לבדוק אותם אצלם לפני הפתיחה.</p>
""" % (cards, faq_html)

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
<div class="article-head"><div class="wrap">
  <span class="eyebrow">פתיחת תיק השקעות</span>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <p class="meta">מאת <a href="/">עדי סומך</a> · עודכן %s</p>
</div></div>
<article class="article"><div class="wrap">
%s
%s
%s
</div></article>
<script>
document.querySelectorAll('.bcard .btn[data-b]').forEach(function(a){a.addEventListener('click',function(){try{window.miHit&&miHit('patichat-tik-'+a.dataset.b)}catch(e){}})});
</script>
""" % (H1, html.escape(LEAD), B.heb_date(UPDATED), body, cta, author)

graph = [B.ORG, B.ADI, B.WEBSITE,
         {"@type": "Article", "@id": URL + "#article", "headline": H1, "description": DESC,
          "url": URL, "inLanguage": "he", "datePublished": UPDATED, "dateModified": UPDATED,
          "author": {"@id": B.ADI["@id"]}, "publisher": {"@id": B.ORG["@id"]}, "mainEntityOfPage": URL},
         {"@type": "BreadcrumbList", "itemListElement": [
             {"@type": "ListItem", "position": 1, "name": "דף הבית", "item": B.SITE + "/"},
             {"@type": "ListItem", "position": 2, "name": "פתיחת תיק השקעות", "item": URL}]}]
faq = B.faq_ld(body)
if faq: graph.append(faq)

out = B.page(TITLE, DESC, URL, page_body, "patichat-tik", graph, ogtype="article")
B.write(os.path.join(B.ROOT, "patichat-tik", "index.html"), out)
print("built: /patichat-tik/")
