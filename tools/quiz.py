# Quiz page: "Which language should you be speaking?" -> one of the 14 books.
# Imported by build_pages.py after L, head and FOOT exist. Writes quiz/index.html.
import json

# Each answer adds points to book slugs. Highest total wins.
QUESTIONS = [
  ("Be honest. Why do you want to learn?", [
    ("To finally answer back to my family", {"urdu":3,"hindi":3,"punjabi-shahmukhi":3,"punjabi-gurmukhi":3,"persian":2,"arabic-egyptian":1,"arabic-levantine":1,"turkish":1}),
    ("A holiday I actually want to enjoy", {"spanish":3,"italian":3,"french":2,"turkish":2,"arabic-egyptian":1}),
    ("Faith, Umrah or understanding the Quran better", {"arabic-saudi":4,"arabic-egyptian":2,"arabic-levantine":2,"urdu":1}),
    ("Work, career or a big move abroad", {"mandarin":3,"german":3,"french":2,"arabic-saudi":2,"spanish":1}),
    ("Love. Their family. Need I say more", {"urdu":2,"punjabi-gurmukhi":2,"punjabi-shahmukhi":2,"arabic-levantine":2,"turkish":2,"italian":1,"spanish":1,"persian":1}),
  ]),
  ("Where do your people (or your future in-laws) come from?", [
    ("Pakistan", {"urdu":4,"punjabi-shahmukhi":3}),
    ("India", {"hindi":4,"punjabi-gurmukhi":3}),
    ("Punjab, either side", {"punjabi-shahmukhi":3,"punjabi-gurmukhi":3}),
    ("The Arab world", {"arabic-egyptian":2,"arabic-saudi":2,"arabic-levantine":2}),
    ("Iran, Afghanistan or Turkey", {"persian":3,"turkish":3}),
    ("Nowhere in particular, I just want a new language", {"spanish":2,"french":2,"italian":2,"german":2,"mandarin":2}),
  ]),
  ("Pick your perfect weekend.", [
    ("A loud family wedding that goes on for 3 days", {"punjabi-gurmukhi":2,"punjabi-shahmukhi":2,"urdu":2,"hindi":2,"arabic-egyptian":1}),
    ("Beach, sun and a cold drink", {"spanish":2,"italian":1,"turkish":2,"arabic-egyptian":1}),
    ("Old cities, museums and good coffee", {"french":2,"italian":2,"german":2,"persian":1,"arabic-levantine":1}),
    ("A long Arabic drama on Netflix", {"arabic-levantine":3,"arabic-egyptian":3,"turkish":1}),
    ("Planning my next big career move", {"mandarin":2,"german":2,"arabic-saudi":1}),
  ]),
  ("Which snack wins?", [
    ("Chai and a samosa", {"urdu":2,"hindi":2,"punjabi-gurmukhi":1,"punjabi-shahmukhi":1}),
    ("Hummus, falafel, the full spread", {"arabic-levantine":3,"arabic-egyptian":1}),
    ("Dates and Arabic coffee", {"arabic-saudi":3}),
    ("Baklava and Turkish tea", {"turkish":3,"persian":1}),
    ("Croissant, gelato or churros", {"french":1,"italian":1,"spanish":1}),
    ("Dumplings", {"mandarin":3}),
  ]),
  ("How do you want to feel 3 months from now?", [
    ("Finally part of the family chat, not just smiling and nodding", {"urdu":2,"hindi":2,"punjabi-gurmukhi":2,"punjabi-shahmukhi":2,"persian":1}),
    ("Ordering food abroad without pointing at the menu", {"spanish":2,"italian":2,"french":2,"turkish":1}),
    ("Understanding what's actually being said around me", {"arabic-saudi":2,"arabic-egyptian":2,"arabic-levantine":2}),
    ("Like I've got a skill that sets me apart", {"mandarin":2,"german":2,"french":1}),
  ]),
]

BLURB = {
 "urdu":"Your nani has been waiting for this. Time to reply in Urdu, not English.",
 "hindi":"Bollywood without subtitles, and family calls where you actually join in.",
 "punjabi-shahmukhi":"The wedding banter, the aunties, the jokes. You're ready to answer back in Punjabi.",
 "punjabi-gurmukhi":"Sat sri akaal to fluent family chats. Punjabi is calling you.",
 "arabic-egyptian":"The Arabic of films, songs and half the Arab world's jokes. Egyptian it is.",
 "arabic-saudi":"For Umrah, the Gulf and real conversations. Saudi Arabic is your one.",
 "arabic-levantine":"Those dramas you watch? Time to understand them without subtitles.",
 "persian":"Poetry, tea and family from Iran or Afghanistan. Persian suits you.",
 "turkish":"Merhaba! Holidays, dramas and in-laws: Turkish is your language.",
 "spanish":"Sun, food and 500 million speakers. You were made for Spanish.",
 "french":"Bonjour. Big-city energy and a language that opens doors.",
 "german":"Practical, sharp and great for your career. German fits you.",
 "italian":"Ciao! Food, beaches and talking with your hands. Pure Italian.",
 "mandarin":"Ambitious. One billion speakers. Mandarin is your power move.",
}

def quiz(L, head, FOOT, SITE):
    books = {r[0]: {"name": r[1], "buy": f"https://payhip.com/b/{r[4]}", "free": (f"https://payhip.com/b/{r[5]}" if r[5] else None), "blurb": BLURB[r[0]]} for r in L}
    data = json.dumps({"q": [[q, [[a, s] for a, s in opts]] for q, opts in QUESTIONS], "b": books}, ensure_ascii=False)
    title = "Which language should you be speaking? | 5-question quiz"
    desc = "Five quick questions and we'll tell you which language you're meant to speak, with chapter 1 free to start tonight."
    extra = """<style>
.quiz{max-width:720px;margin:0 auto}.qcard{background:#fff;border:var(--line);border-radius:18px;box-shadow:8px 8px 0 var(--ink);padding:clamp(20px,4vw,36px)}
.qnum{font:400 .9rem/1 var(--head);text-transform:uppercase;letter-spacing:.06em;color:var(--coral);margin-bottom:10px}
.qcard h2{font-size:clamp(1.5rem,3.6vw,2.2rem);margin-bottom:20px}
.opts{display:grid;gap:12px}.opts button{font:600 1.05rem/1.3 var(--body);color:var(--ink);text-align:left;background:var(--paper);border:var(--line);border-radius:14px;padding:16px 18px;cursor:pointer;box-shadow:4px 4px 0 var(--ink);transition:transform .1s}
.opts button:hover{transform:translate(-2px,-2px);background:var(--yellow)}
.bar{height:10px;border:2px solid var(--ink);border-radius:999px;margin-bottom:18px;overflow:hidden;background:#fff}.bar i{display:block;height:100%;background:var(--orange);transition:width .3s}
.res{display:grid;grid-template-columns:minmax(0,200px) 1fr;gap:24px;align-items:center}.res img{border:var(--line);border-radius:8px;box-shadow:6px 6px 0 var(--ink)}
.res h2{margin-bottom:10px}.res .go{display:flex;flex-wrap:wrap;gap:12px;margin-top:16px}
.share{margin-top:22px;display:flex;flex-wrap:wrap;gap:10px;align-items:center}.share a,.share button{font:700 .95rem/1 var(--body);color:var(--ink);background:#fff;border:2px solid var(--ink);border-radius:999px;padding:10px 16px;cursor:pointer;text-decoration:none}
.share .wa{background:#25d366;color:#fff;border-color:#128c4a}
@media(max-width:560px){.res{grid-template-columns:1fr}.res img{max-width:180px}}
</style>"""
    return head(title, desc, f"{SITE}/quiz/", "bundle-14", extra) + f"""<main>
<section class="band"><div class="wrap">
<div class="quiz">
<p class="kicker">5 questions &middot; 30 seconds</p>
<h1 style="margin-bottom:26px">Which language should you be speaking?</h1>
<div class="bar" aria-hidden="true"><i id="bar" style="width:0%"></i></div>
<div class="qcard" id="card" aria-live="polite"></div>
</div>
</div></section>
</main>
<script>
var D={data};
var i=0,score={{}},card=document.getElementById('card'),bar=document.getElementById('bar');
function esc(s){{return String(s).replace(/[&<>"']/g,function(c){{return{{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}}[c]}})}}
function ask(){{
  var q=D.q[i];bar.style.width=(i/D.q.length*100)+'%';
  card.innerHTML='<p class="qnum">Question '+(i+1)+' of '+D.q.length+'</p><h2>'+esc(q[0])+'</h2><div class="opts">'+q[1].map(function(o,k){{return '<button type="button" data-k="'+k+'">'+esc(o[0])+'</button>'}}).join('')+'</div>';
  [].forEach.call(card.querySelectorAll('button'),function(b){{b.onclick=function(){{var s=q[1][+b.dataset.k][1];for(var k in s)score[k]=(score[k]||0)+s[k];i++;i<D.q.length?ask():done()}}}});
  var f=card.querySelector('button');if(f&&i>0)f.focus();
}}
function show(slug){{
  var b=D.b[slug];if(!b)return ask();bar.style.width='100%';
  var url=location.origin+'/quiz/';
  var msg='I just found out I\\'m meant to be speaking '+b.name+' \\ud83d\\ude02 Which language are you meant to speak? '+url;
  card.innerHTML='<div class="res"><img src="/img/'+slug+'.jpg" alt="Speak '+esc(b.name)+' in 1,000 Words cover" width="200" height="282"><div><p class="qnum">Your language is</p><h2>'+esc(b.name)+'</h2><p>'+esc(b.blurb)+'</p><p class="small">One 30-minute chapter a night. Real sentences from night one.</p><div class="go">'+(b.free?'<a class="btn light" data-t="quizfree:'+slug+'" href="'+b.free+'">Read chapter 1 free</a>':'')+'<a class="btn" data-t="quizbuy:'+slug+'" href="'+b.buy+'">Get the book, &pound;10</a></div></div></div>'+
    '<div class="share"><b>Make your friends do it:</b><a class="wa" target="_blank" rel="noopener" href="https://wa.me/?text='+encodeURIComponent(msg)+'">Share on WhatsApp</a><button type="button" id="copy">Copy link</button><button type="button" id="again">Take it again</button></div>';
  document.getElementById('again').onclick=function(){{i=0;score={{}};history.replaceState(null,'','/quiz/');ask()}};
  document.getElementById('copy').onclick=function(){{var t=this;function ok(){{t.textContent='Copied'}};if(navigator.share){{navigator.share({{text:msg}}).catch(function(){{}})}}else if(navigator.clipboard){{navigator.clipboard.writeText(msg).then(ok,function(){{}})}}}};
}}
function done(){{
  var best=null,top=-1;for(var k in score)if(score[k]>top){{top=score[k];best=k}}
  history.replaceState(null,'','/quiz/?r='+best);show(best);
}}
var m=/[?&]r=([a-z-]+)/.exec(location.search);m&&D.b[m[1]]?show(m[1]):ask();
</script>
""" + FOOT
