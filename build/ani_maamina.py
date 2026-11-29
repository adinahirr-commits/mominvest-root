"""בונה את /ani-maamina/ (האני מאמין של אמא משקיעה) בתוך המסגרת של האתר.
המסגרת (head, תפריט, פוטר, נגישות, מדידה) נלקחת מ-/madrichim/index.html שנבנה ב-build.py,
והתוכן מ-build/ani_maamina_body.html. להריץ אחרי build.py: python3 build/ani_maamina.py
"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://mominvest.co.il"
URL = SITE + "/ani-maamina/"
TITLE = "האני מאמין של אמא משקיעה: חצי מיליון לכל ילד, בלי להשתעבד לעבודה | עדי סומך"
DESC = ("השיטה של עדי סומך, אמא משקיעה: הגנב השקט, כדור השלג, 7,000 ₪ בהתחלה ו-500 ₪ בחודש, חוק הגם וגם, "
        "שיטת הכדים ו-4 המדרגות. עם מחשבון, ובתי ההשקעות שאפשר לפתוח בהם תיק על השם שלך.")

src = open(os.path.join(ROOT, "madrichim", "index.html"), encoding="utf-8").read()
body = open(os.path.join(ROOT, "build", "ani_maamina_body.html"), encoding="utf-8").read()

def sub1(pat, rep, s):
    out, n = re.subn(pat, lambda m: rep, s, count=1, flags=re.S)
    assert n == 1, pat
    return out

esc = DESC.replace('"', "&quot;")
s = src
s = sub1(r"<title>.*?</title>", f"<title>{TITLE}</title>", s)
s = sub1(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{esc}">', s)
s = sub1(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{URL}">', s)
s = sub1(r'<meta property="og:type" content="[^"]*">', '<meta property="og:type" content="article">', s)
s = sub1(r'<meta property="og:title" content="[^"]*">', f'<meta property="og:title" content="{TITLE}">', s)
s = sub1(r'<meta property="og:description" content="[^"]*">', f'<meta property="og:description" content="{esc}">', s)
s = sub1(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{URL}">', s)
page_ld = ('{"@type": "WebPage", "@id": "' + URL + '#page", "url": "' + URL + '", "name": "האני מאמין של אמא משקיעה", '
           '"isPartOf": {"@id": "https://mominvest.co.il/#site"}, "author": {"@id": "https://mominvest.co.il/#adi"}, "inLanguage": "he"}')
s = sub1(r'\{"@type": "CollectionPage".*?"inLanguage": "he"\}', page_ld, s)
s = sub1(r"miHit\('guides'\);", "miHit('ani-maamina');", s)
s = sub1(r'<body data-page="guides">', '<body data-page="ani-maamina">', s)
s = sub1(r"(<main[^>]*>).*?(</main>)", r"\1" + "\n" + body + "\n" + r"\2", s) if False else \
    re.sub(r"(<main[^>]*>).*?(</main>)", lambda m: m.group(1) + "\n" + body + "\n" + m.group(2), s, count=1, flags=re.S)

os.makedirs(os.path.join(ROOT, "ani-maamina"), exist_ok=True)
open(os.path.join(ROOT, "ani-maamina", "index.html"), "w", encoding="utf-8").write(s)
print("ok", len(s))
