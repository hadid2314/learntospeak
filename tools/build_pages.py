#!/usr/bin/env python3
"""Builds one landing page per language (/<slug>/) and the partner page (/partners/).
Run from the repo root: python3 tools/build_pages.py"""
import json, os, html
SITE='https://learntospeak.courses'
PRICE, FULL = 10, 35
AFFILIATE='https://payhip.com/auth/register/af6afc781923d98'
PACKS={
 'south-asian':('South Asian Pack','Urdu, Hindi and both Punjabi books',25,40,'https://payhip.com/b/CIteU','pack-south-asian'),
 'arabic':('Arabic Pack','Egyptian, Saudi and Levantine',20,30,'https://payhip.com/b/rJ7Ij','pack-arabic'),
 'holiday':('Holiday Pack','Spanish, French, Italian and Turkish',25,40,'https://payhip.com/b/DMkfB','pack-holiday'),
 'all':('All 14 books','Every language in the series',50,140,'https://payhip.com/b/80nIG','bundle-14'),
}
H='heritage'; A='arabic'; T='travel'
L=[ # slug, display, lang word, chapters, buy, free, bubbles, audience, pack, note
 ('spanish','Spanish','Spanish',82,'mY0Jy','uyzhQ',['¡Hola!','¿Qué tal?','¡Gracias!'],T,'holiday',''),
 ('french','French','French',82,'7aVQh','NSr8t',['Bonjour !','Ça va ?','Merci !'],T,'holiday',''),
 ('german','German','German',82,'sbxgM','Choa1',['Hallo!',"Wie geht's?",'Danke!'],T,None,''),
 ('italian','Italian','Italian',80,'Qd43A','Htov9',['Ciao!','Caffè?','Grazie!'],T,'holiday',''),
 ('turkish','Turkish','Turkish',80,'JDFar','wia4S',['Merhaba!','Çay?','Teşekkürler!'],T,'holiday',''),
 ('urdu','Urdu','Urdu',79,'oi4pe','Mz49P',['Salaam!','Chai?','Shukriya!'],H,'south-asian','Spoken Urdu first, with the formal word in brackets, and a SAY IT guide for every word.'),
 ('hindi','Hindi','Hindi',80,'9K5cw','Z0uWa',['Namaste!','Chai?','Shukriya!'],H,'south-asian','Everyday spoken Hindi, written in easy English letters with a SAY IT guide for every word.'),
 ('punjabi-shahmukhi','Punjabi (Shahmukhi)','Punjabi',80,'ai9hk','29ojN',['Salaam!','Chaa?','Shukriya!'],H,'south-asian','This edition shows every word in Shahmukhi, the script used in Pakistan, next to easy English-letter spellings. Prefer Gurmukhi? <a href="/punjabi-gurmukhi/">See the Gurmukhi edition</a>.'),
 ('punjabi-gurmukhi','Punjabi (Gurmukhi)','Punjabi',80,'UZDGW','0KN7S',['Sat sri akaal!','Chaa?','Dhanvaad!'],H,'south-asian','This edition shows every word in Gurmukhi, the script used in Indian Punjab, next to easy English-letter spellings. Prefer Shahmukhi? <a href="/punjabi-shahmukhi/">See the Shahmukhi edition</a>.'),
 ('arabic-egyptian','Arabic (Egyptian)','Egyptian Arabic',83,'EsUxo','cNhGD',['Ahlan!','Izzayyak?','Shukran!'],A,'arabic','The spoken Arabic of Egypt, the dialect of most Arabic films and TV. Every word in English letters and Arabic script.'),
 ('arabic-saudi','Arabic (Saudi)','Saudi Arabic',83,'VCUcG','Sk8m2',['MarHaba!','Keef Haalak?','Shukran!'],A,'arabic','The spoken Arabic of Saudi Arabia and the Gulf, handy for Umrah, Hajj and work. Every word in English letters and Arabic script.'),
 ('arabic-levantine','Arabic (Levantine)','Levantine Arabic',80,'ZzJ9l','gnvoZ',['Marhaba!','Kifak?','Shukran!'],A,'arabic','The spoken Arabic of Syria, Lebanon, Jordan and Palestine. Every word in English letters and Arabic script.'),
 ('persian','Persian','Persian',80,'Ybo2h','UtPWE',['Salaam!','Chai?','Mersi!'],'persian',None,'Everyday spoken Persian (Farsi), in easy English letters with a SAY IT guide for every word.'),
 ('mandarin','Mandarin','Mandarin',80,'wYV1K','k0SAc',['Nǐ hǎo!','Chá?','Xièxie!'],'mandarin',None,'Pinyin with tone marks for every word, plus a SAY IT guide so the tones come out right.'),
]
AUD={
 H:("You understand your family's {w}, but you answer in English.","This book gets you talking back: to your nani or dadi, at weddings, and on the phone to family abroad. It starts from the words you half-know and turns them into sentences you can actually say."),
 A:("You can read the Quran, but you can't hold a conversation.","Or you're travelling, working abroad, or marrying into an Arabic-speaking family. This book teaches the Arabic people actually speak, a night at a time."),
 T:("A holiday, a move, a partner's family, or a New Year goal you want to keep.","Apps give you streaks; this book gives you sentences. By the end you can order, ask, chat and get by on your own."),
 'persian':("Family from Iran or Afghanistan, a partner's family, or a love of Persian film and poetry.","This book gets you from hello to real conversations, one short chapter a night."),
 'mandarin':("For work, travel or family, or because apps never got you to a full sentence.","This book builds sentences from night one, with the tones marked on every word."),
}
CSS=open('tools/page.css').read()
def esc(s): return html.escape(s, quote=True)
# Same head block as the hand-written pages: CSP, referrer policy, shared polish.css (loaded last).
SECURITY_HEAD = (
    "<!-- security-head -->\n"
    "<meta http-equiv=\"Content-Security-Policy\" content=\"default-src 'self'; "
    "script-src 'self' 'unsafe-inline' https://cdn.jsdelivr.net; "
    "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com; "
    "font-src 'self' https://fonts.gstatic.com; "
    "img-src 'self' data: blob: https:; "
    "connect-src 'self' https://eilldlbssclhcooapxmt.supabase.co; "
    "frame-src 'none'; object-src 'none'; base-uri 'self'; "
    "form-action 'self' https://payhip.com\">\n"
    "<meta name=\"referrer\" content=\"strict-origin-when-cross-origin\">\n"
)
def head(title, desc, canon, img, extra=''):
    return f'''<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{SECURITY_HEAD}
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}/img/{img}.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/{img}.jpg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Montserrat:wght@500;600;700;800&family=Pacifico&display=swap" rel="stylesheet">
<style>{CSS}</style>
{extra}
<link rel="stylesheet" href="/polish.css">
</head>
<body>
<div class="strip"><div class="track">{"".join(f"<span{' aria-hidden=\"true\"' if i else ''}>Limited time only, the price goes back up when it ends &#9733; Every book &pound;{PRICE}, was &pound;{FULL} &#9733; All 14 books for &pound;50 &#9733;</span>" for i in range(4))}</div></div>
<header><div class="wrap"><a class="logo" href="/"><i aria-hidden="true"><span></span><span></span><span></span></i>The Stack Method</a><a class="btn sm" href="/#books">All 14 books</a></div></header>
'''
FOOT=f'''<footer><div class="wrap"><span>The Stack Method &middot; PDF language books</span><span class="links"><a href="/">Home</a><a href="/quiz/">Which language? Quiz</a><a rel="noopener" href="https://www.instagram.com/learntospeak.courses/">Instagram</a><a href="/partners/">Earn &pound;4 a book</a><a href="/terms.html">Terms and privacy</a></span><span>&copy; 2026 The Stack Method</span></div></footer>
</body></html>'''
def page(r):
    slug,name,word,ch,buy,free,bub,aud,pack,note=r
    buyurl=f'https://payhip.com/b/{buy}'; freeurl=f'https://payhip.com/b/{free}' if free else None
    lang=name.split(' (')[0]
    a1,a2=AUD[aud]; a1=a1.format(w=lang)
    title=f'Learn to speak {word} in 1,000 words | The Stack Method'
    desc=f'Speak {word} one 30-minute chapter a night: {ch} chapters, about 1,000 everyday words, sentences from night one. PDF book, £{PRICE} for a limited time.'
    ld={"@context":"https://schema.org","@type":"Product","name":f"Speak {name.replace(' (',': ').replace(')','')} in 1,000 Words".replace(': Shahmukhi',' (Shahmukhi)').replace(': Gurmukhi',' (Gurmukhi)'),
        "image":f"{SITE}/img/{slug}.jpg","description":desc,"brand":{"@type":"Brand","name":"The Stack Method"},
        "offers":{"@type":"Offer","price":str(PRICE),"priceCurrency":"GBP","availability":"https://schema.org/InStock","url":buyurl}}
    extra='<script type="application/ld+json">'+json.dumps(ld,ensure_ascii=False)+'</script>'
    bubbles=''.join(f'<span class="b b{i}">{esc(b)}</span>' for i,b in enumerate(bub))
    freebtn=f'<a class="btn light" rel="noopener" href="{freeurl}">Read chapter 1 free</a>' if freeurl else ''
    packhtml=''
    if pack:
        pn,pd,pp,pf,pu,pi=PACKS[pack]
        packhtml=f'''<section class="band packband"><div class="wrap two"><img src="/img/{pi}.jpg" width="800" height="800" loading="lazy" alt="{esc(pn)} covers"><div><span class="stamp">Save more</span><h2>{esc(pn)}</h2><p class="lead">{esc(pd)}: &pound;{pp} for the lot, instead of &pound;{pf} one by one.</p><a class="btn" rel="noopener" href="{pu}">Get the {esc(pn)}</a></div></div></section>'''
    allp=PACKS['all']
    return head(title,desc,f'{SITE}/{slug}/',slug,extra)+f'''<main>
<section class="hero"><div class="wrap two">
<div>
<p class="kicker">{esc(name)} &middot; {ch} chapters</p>
<h1>Learn to speak {esc(lang)}</h1>
<div class="pill">in 1,000 words</div>
<p class="lead">One chapter a night. About 30 minutes. About 12 new words, and you use them to speak that same night.</p>
<div class="price">&pound;{PRICE} <s>&pound;{FULL}</s> <em>Limited time</em></div>
<div class="go"><a class="btn" rel="noopener" href="{buyurl}">Grab the {esc(lang)} book now</a>{freebtn}</div>
<p class="small">PDF, yours as soon as you pay. Checkout by Payhip. Want it free? <a href="/#challenge">Join the 14-day challenge</a> from the main shop.</p>
</div>
<div class="cover"><img src="/img/{slug}.jpg" width="640" height="903" alt="Cover of Speak {esc(name)} in 1,000 Words"><div class="bubbles" aria-hidden="true">{bubbles}</div></div>
</div></section>
<section class="band who"><div class="wrap"><h2>{esc(a1)}</h2><p class="lead">{esc(a2)}</p>{f'<p>{note}</p>' if note else ''}</div></section>
<section class="band what"><div class="wrap"><h2>What you get</h2><ul class="ticks">
<li><b>{ch} short chapters</b><span>One a night, about 30 minutes each.</span></li>
<li><b>About 1,000 everyday words</b><span>Chosen for {esc(lang)} itself, not a list translated from English.</span></li>
<li><b>Sentences from night one</b><span>Each new word stacks onto the ones you know, so you are speaking from the first chapter.</span></li>
<li><b>A SAY IT guide for every word</b><span>Plus a sound guide at the start, so you say it right from day one.</span></li>
<li><b>Four exercises a chapter</b><span>Recall, fill the gap, throwback and build your own, then say it all out loud.</span></li>
<li><b>A PDF for any device</b><span>Read it on your phone, tablet or laptop, or print it.</span></li>
</ul>
<div class="go">{f'<a class="btn" rel="noopener" href="{buyurl}">Grab it for &pound;{PRICE} now</a>'}{freebtn}</div></div></section>
{packhtml}
<section class="band faq"><div class="wrap"><h2>Questions</h2>
<details><summary>Do I need to know any {esc(lang)} already?</summary><p>No. The book starts from zero. If you already understand some {esc(lang)}, the first nights go quickly and you get to the useful bits sooner.</p></details>
<details><summary>Is there audio?</summary><p>No. Every word has a SAY IT guide written for English speakers, and there is a sound guide at the front.</p></details>
<details><summary>How do I get the book?</summary><p>You pay on Payhip and download the PDF straight away. You also get it by email.</p></details>
<details><summary>Can I get all the languages?</summary><p>Yes. <a href="{allp[4]}">All 14 books are &pound;{allp[2]}</a> for a limited time.</p></details>
</div></section>
</main>
'''+FOOT
def partners():
    title='Earn £4 for every book you share | The Stack Method'
    desc='Share The Stack Method language books with your society, students or followers and earn £4 for every £10 book sold through your link.'
    return head(title,desc,f'{SITE}/partners/','bundle-14')+f'''<main>
<section class="hero"><div class="wrap">
<p class="kicker">Partners</p>
<h1>Earn &pound;4 a book</h1>
<p class="lead">Share The Stack Method with people who want to speak their family's language, or any of our 14 languages. Every &pound;10 book bought through your link pays you &pound;4.</p>
<div class="go"><a class="btn" rel="noopener" href="{AFFILIATE}">Get your link</a><a class="plain" href="/#books">See the books</a></div>
</div></section>
<section class="band what"><div class="wrap"><h2>Who it's for</h2><ul class="ticks">
<li><b>Uni societies</b><span>ISoc, Sikh Soc, Hindu Soc, Pakistani Soc, Arab Soc and more. Run it as a fundraiser: your society or charity keeps &pound;4 a book.</span></li>
<li><b>Tutors</b><span>Urdu, Punjabi, Hindi, Arabic or any other language. Use the book with your students and earn on every copy.</span></li>
<li><b>Creators</b><span>If your followers keep asking how to learn their family's language, this is the answer.</span></li>
</ul></div></section>
<section class="band faq"><div class="wrap"><h2>How it works</h2>
<ol class="steps">
<li><b>Sign up</b>Create your free Payhip partner account with the button above.</li>
<li><b>We approve you</b>Usually within a day. We set your commission at 40% on every book.</li>
<li><b>Share your link</b>Anyone who buys within 30 days of clicking it counts as your sale.</li>
<li><b>Get paid</b>We pay you by PayPal at the start of each month for the month before.</li>
</ol>
<p class="small">Payhip tracks the sales. We pay commissions ourselves through PayPal.</p>
</div></section>
</main>
'''+FOOT
for r in L:
    os.makedirs(r[0],exist_ok=True); open(f'{r[0]}/index.html','w').write(page(r))
os.makedirs('partners',exist_ok=True); open('partners/index.html','w').write(partners())
import sys; sys.path.insert(0,'tools'); from quiz import quiz
os.makedirs('quiz',exist_ok=True); open('quiz/index.html','w').write(quiz(L,head,FOOT,SITE))
urls=['','terms.html','partners/','quiz/']+[r[0]+'/' for r in L]
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{SITE}/{u}</loc><lastmod>2026-12-01</lastmod></url>\n' for u in urls)+'</urlset>\n'
open('sitemap.xml','w').write(sm)
print('built',len(L),'language pages + partners')
