import json, os, sys, html, shutil
sys.path.insert(0, os.path.dirname(__file__))
from content import *

HERE = os.path.dirname(os.path.abspath(__file__))
SITE_URL = os.environ.get("SITE_URL", "https://ramidassen-pixel.github.io/RockStone")
SHARE_URL = os.environ.get("SHARE_URL", "")  # artifact link, filled after first publish

CSS = r"""
/* Layout: limestone page, charcoal header like the shop shutters, grout-line grid motif from tile joints */
:root{
  --bg:#F1F0EC; --surface:#FFFFFF; --ink:#1F1E1B; --muted:#5E5B54; --line:#D8D5CC;
  --charcoal:#2D2C29; --on-charcoal:#F3F1EA; --sand:#EBD877; --sand-ink:#7A6410; --grout:rgba(31,30,27,.06);
  --display:"Barlow Condensed","Arial Narrow",Arial,sans-serif; --body:"Barlow",system-ui,-apple-system,"Segoe UI",sans-serif;
}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){
  --bg:#1A1917; --surface:#24231F; --ink:#EEEBE3; --muted:#AAA69B; --line:#3A3833;
  --charcoal:#111110; --on-charcoal:#F3F1EA; --sand:#EBD877; --sand-ink:#EBD877; --grout:rgba(238,235,227,.05); color-scheme:dark}}
:root[data-theme="dark"]{
  --bg:#1A1917; --surface:#24231F; --ink:#EEEBE3; --muted:#AAA69B; --line:#3A3833;
  --charcoal:#111110; --on-charcoal:#F3F1EA; --sand:#EBD877; --sand-ink:#EBD877; --grout:rgba(238,235,227,.05); color-scheme:dark}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
@media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}*{transition:none!important}}
body{background:var(--bg);color:var(--ink);font-family:var(--body);font-size:17px;line-height:1.65;margin:0}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--charcoal)}
a{color:inherit}
img{max-width:100%;height:auto;display:block}
.wrap{max-width:1140px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
h1,h2,h3{font-family:var(--display);line-height:1.08;text-wrap:balance;letter-spacing:.005em;margin:0}
h1{font-size:clamp(2.3rem,5.5vw,4rem);font-weight:700;text-transform:uppercase}
h2{font-size:clamp(1.6rem,3vw,2.1rem);font-weight:700}
h3{font-size:1.35rem;font-weight:600}
.eyebrow{font-family:var(--display);font-weight:600;font-size:.95rem;letter-spacing:.12em;text-transform:uppercase;color:var(--sand-ink)}
:focus-visible{outline:3px solid var(--sand);outline-offset:2px}

/* header */
.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:9;background:var(--charcoal);color:var(--on-charcoal)}
.top .wrap{display:flex;align-items:center;gap:20px;padding-block:10px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none}
.brand img{width:44px;height:44px;border-radius:8px;object-fit:cover}
.brand b{font-family:var(--display);font-size:1.5rem;letter-spacing:.04em;text-transform:uppercase;line-height:1}
.brand small{display:block;font-size:.7rem;letter-spacing:.1em;text-transform:uppercase;opacity:.75}
.nav{display:flex;gap:18px;margin-left:auto;flex-wrap:wrap;align-items:center}
.nav a{text-decoration:none;font-weight:500;font-size:.95rem;opacity:.9}
.nav a:hover,.nav a[aria-current="page"]{opacity:1;color:var(--sand)}
.btn{display:inline-flex;align-items:center;gap:8px;font-family:var(--body);font-weight:600;font-size:1rem;text-decoration:none;border-radius:6px;padding:12px 18px;border:2px solid transparent;cursor:pointer;line-height:1.2}
.btn-wa{background:#1FA855;color:#fff}
.btn-wa:hover{background:#178E47}
.btn-sand{background:var(--sand);color:#1F1E1B}
.btn-ghost{border-color:currentColor;background:transparent;color:inherit}
.nav .btn{padding:8px 14px;font-size:.9rem;opacity:1}
.nav .btn:hover{color:#fff}
.wa-ico{width:18px;height:18px;flex:none}

/* hero */
.hero{background:var(--charcoal);color:var(--on-charcoal);position:relative;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:1.05fr 1fr;gap:40px;align-items:center;padding-block:56px}
.hero p.sub{font-size:1.15rem;max-width:34em;opacity:.88;margin:18px 0 26px}
.hero .eyebrow{color:var(--sand)}
.hero h1 em{font-style:normal;color:var(--sand)}
.hero-ctas{display:flex;gap:12px;flex-wrap:wrap}
.hero figure{margin:0;position:relative}
.hero figure img{border-radius:6px;aspect-ratio:16/10;object-fit:cover;width:100%}
.hero figcaption{font-size:.8rem;opacity:.7;margin-top:8px}
.phones{display:flex;gap:18px;flex-wrap:wrap;margin-top:22px;font-family:var(--display);font-size:1.35rem;letter-spacing:.04em}
.phones span{user-select:all}
@media (max-width:820px){.hero .wrap{grid-template-columns:1fr;padding-block:36px;gap:28px}}

/* grout grid band */
.grid-band{background-color:var(--bg);background-image:linear-gradient(var(--grout) 2px,transparent 2px),linear-gradient(90deg,var(--grout) 2px,transparent 2px);background-size:60px 60px}
section.block{padding-block:56px}
.section-head{display:flex;justify-content:space-between;align-items:end;gap:16px;flex-wrap:wrap;margin-bottom:26px}
.section-head p{margin:6px 0 0;color:var(--muted);max-width:40em}

/* categories */
.cats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px;background:var(--line);border:2px solid var(--line)}
.cat{background:var(--surface);padding:22px;text-decoration:none;display:flex;flex-direction:column;gap:6px;min-height:150px}
.cat:hover{background:var(--bg)}
.cat .size{font-family:var(--display);font-size:.85rem;letter-spacing:.1em;text-transform:uppercase;color:var(--sand-ink)}
.cat p{margin:0;color:var(--muted);font-size:.95rem}
.cat .go{margin-top:auto;font-weight:600;font-size:.92rem}
@media (max-width:820px){.cats{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:480px){.cats{grid-template-columns:1fr}}

/* post cards */
.feature{display:grid;grid-template-columns:1.2fr 1fr;gap:0;background:var(--surface);border:1px solid var(--line);border-radius:6px;overflow:hidden;text-decoration:none;margin-bottom:28px}
.feature img{width:100%;height:100%;object-fit:cover;min-height:280px}
.feature .txt{padding:30px;display:flex;flex-direction:column;gap:12px;justify-content:center}
.feature p{margin:0;color:var(--muted)}
@media (max-width:820px){.feature{grid-template-columns:1fr}.feature img{min-height:0;aspect-ratio:16/10}}
.posts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
@media (max-width:700px){.posts{grid-template-columns:1fr}}
.card{text-decoration:none;display:flex;flex-direction:column;gap:10px}
.card img{aspect-ratio:16/10;object-fit:cover;width:100%;border-radius:6px}
.card p{margin:0;color:var(--muted);font-size:.97rem}
.meta{font-size:.85rem;color:var(--muted)}
.card:hover h3,.feature:hover h2{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px;text-decoration-color:var(--sand)}

/* promo strips */
.strip{background:var(--charcoal);color:var(--on-charcoal)}
.strip .wrap{display:grid;grid-template-columns:1.4fr 1fr;gap:32px;align-items:center;padding-block:44px}
.strip p{opacity:.85;margin:10px 0 0}
.strip .eyebrow{color:var(--sand)}
.strip .actions{display:flex;gap:12px;flex-wrap:wrap;justify-content:flex-end}
@media (max-width:820px){.strip .wrap{grid-template-columns:1fr}.strip .actions{justify-content:flex-start}}

/* author */
.author{display:flex;gap:20px;align-items:flex-start;background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:24px}
.author .mono{flex:none;width:64px;height:64px;border-radius:50%;background:var(--sand);color:#1F1E1B;display:grid;place-items:center;font-family:var(--display);font-weight:700;font-size:1.6rem}
.author p{margin:6px 0 0;color:var(--muted)}

/* article */
.crumbs{font-size:.88rem;color:var(--muted);padding-block:22px 0}
.crumbs a{text-decoration:none}
.crumbs a:hover{text-decoration:underline}
article.post{max-width:740px;margin:0 auto}
article.post header{padding-block:18px 26px;display:flex;flex-direction:column;gap:14px}
article.post h1{font-size:clamp(2rem,4.6vw,3.1rem);text-transform:none}
.byline{display:flex;gap:10px;align-items:center;flex-wrap:wrap;font-size:.92rem;color:var(--muted)}
.byline b{color:var(--ink)}
.post-hero{margin:0 0 30px}
.post-hero img{border-radius:6px;width:100%;aspect-ratio:16/10;object-fit:cover}
.post-hero figcaption{font-size:.82rem;color:var(--muted);margin-top:8px}
.prose{min-width:0}
.prose p,.prose li{max-width:65ch}
.prose h2{margin:40px 0 12px}
.prose .lede{font-size:1.2rem;line-height:1.6}
.prose ul.checks{padding-left:0;list-style:none;display:grid;gap:12px}
.prose ul.checks li{padding-left:28px;position:relative}
.prose ul.checks li::before{content:"";position:absolute;left:0;top:.5em;width:14px;height:14px;background:var(--sand);border:2px solid var(--ink)}
.prose a{text-decoration-color:var(--sand);text-decoration-thickness:2px;text-underline-offset:3px}
.table-wrap{overflow-x:auto;margin:20px 0;border:1px solid var(--line);border-radius:6px}
table{border-collapse:collapse;width:100%;min-width:520px;font-size:.95rem;background:var(--surface)}
th,td{padding:11px 14px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
thead th{font-family:var(--display);font-size:1rem;letter-spacing:.06em;text-transform:uppercase;background:var(--bg)}
tbody th{font-weight:600}
.callout{border-left:6px solid var(--sand);background:var(--surface);padding:18px 22px;margin:28px 0;border-radius:0 6px 6px 0}
.callout p{margin:0}
.callout .callout-title{font-family:var(--display);font-weight:700;font-size:1.25rem;margin-bottom:6px}
.faq{margin-top:44px}
.faq details{border-top:1px solid var(--line);padding:14px 0}
.faq details:last-child{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;font-weight:600;font-size:1.05rem}
.faq details p{margin:10px 0 0;color:var(--muted)}
.cta-box{margin:40px 0;background:var(--charcoal);color:var(--on-charcoal);border-radius:6px;padding:28px;display:flex;flex-direction:column;gap:12px}
.cta-box h3{color:var(--sand);font-size:1.6rem}
.cta-box p{margin:0;opacity:.88}
.cta-box .row{display:flex;gap:12px;flex-wrap:wrap;margin-top:6px}
.share{display:flex;gap:10px;flex-wrap:wrap;align-items:center;margin:28px 0;font-size:.92rem}
.share a,.share button{font:inherit;font-weight:600;text-decoration:none;padding:8px 14px;border:1.5px solid var(--line);border-radius:6px;background:var(--surface);color:var(--ink);cursor:pointer}
.related{border-top:2px solid var(--line);margin-top:48px;padding-top:30px}

/* calculator */
.calc{background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:24px;display:grid;gap:22px;margin:24px 0}
.calc-inputs{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
@media (max-width:560px){.calc-inputs{grid-template-columns:1fr}}
.field{display:flex;flex-direction:column;gap:6px;min-width:0}
.field label{font-weight:600;font-size:.92rem}
.field small{color:var(--muted);font-size:.82rem}
.field input,.field select{font:inherit;font-size:1rem;padding:10px 12px;border:1.5px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink);width:100%}
.seg{display:flex;gap:0;border:1.5px solid var(--line);border-radius:6px;overflow:hidden}
.seg button{flex:1;font:inherit;font-weight:600;font-size:.92rem;padding:10px;border:0;background:var(--bg);color:var(--ink);cursor:pointer}
.seg button[aria-pressed="true"]{background:var(--charcoal);color:var(--sand)}
.results{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2px;background:var(--line);border:2px solid var(--line);border-radius:6px;overflow:hidden}
.results div{background:var(--bg);padding:16px;display:flex;flex-direction:column;gap:2px;min-width:0}
.results b{font-family:var(--display);font-size:2.1rem;line-height:1;font-variant-numeric:tabular-nums}
.results span{font-size:.85rem;color:var(--muted)}
@media (max-width:560px){.results{grid-template-columns:repeat(2,minmax(0,1fr))}}
.calc-note{font-size:.85rem;color:var(--muted);margin:0}

/* partner */
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px;counter-reset:s}
.steps li{list-style:none;background:var(--surface);border:1px solid var(--line);border-radius:6px;padding:22px;counter-increment:s}
.steps li::before{content:"Step " counter(s);display:block;font-family:var(--display);letter-spacing:.1em;text-transform:uppercase;color:var(--sand-ink);font-weight:700;margin-bottom:6px}
.steps{padding:0;margin:0}
@media (max-width:760px){.steps{grid-template-columns:1fr}}
.who{display:flex;gap:10px;flex-wrap:wrap;padding:0;margin:18px 0 0}
.who li{list-style:none;border:1.5px solid var(--line);border-radius:999px;padding:6px 14px;font-weight:600;font-size:.92rem;background:var(--surface)}

/* footer */
footer.site{background:var(--charcoal);color:var(--on-charcoal);margin-top:64px}
footer.site .wrap{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:28px;padding-block:44px}
footer.site h4{font-family:var(--display);text-transform:uppercase;letter-spacing:.1em;color:var(--sand);margin:0 0 10px;font-size:1rem}
footer.site p,footer.site li{opacity:.85;margin:0;font-size:.95rem}
footer.site ul{list-style:none;padding:0;margin:0;display:grid;gap:6px}
footer.site a{text-decoration:none}
footer.site a:hover{text-decoration:underline}
.motto{font-family:var(--display);font-size:1.4rem;letter-spacing:.02em;margin-top:12px!important;opacity:1!important}
.legal{border-top:1px solid rgba(255,255,255,.12)}
.legal .wrap{display:block;padding-block:16px;font-size:.82rem;opacity:.7}
@media (max-width:760px){footer.site .wrap{grid-template-columns:1fr}}
.wa-float{position:fixed;right:calc(16px + env(safe-area-inset-right,0px));bottom:calc(16px + env(safe-area-inset-bottom,0px));z-index:8;border-radius:999px;box-shadow:0 6px 18px rgba(0,0,0,.25)}
"""

WA_SVG = '<svg class="wa-ico" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3Z"/></svg>'

CATS = [
 ("Porcelain tiles", "60×60 · 60×120 cm", "Floors, verandahs and bathrooms. Hard, almost waterproof."),
 ("Ceramic tiles", "Walls & dry rooms", "Kitchen and bathroom walls, bedrooms. Great value."),
 ("Marble & marble look", "Natural & porcelain", "The hotel look for sitting rooms, stairs and feature walls."),
 ("Tile glue & grout", "C1 · C2 adhesives", "The right adhesive for every tile, plus grout in matching colours."),
 ("Face basins & bathroom", "Basins · fittings", "Countertop and pedestal basins to match your tiles."),
 ("Other house materials", "Ask our team", "Everything else you need to finish the house. Ask what is in stock."),
]

def href(slug, mode):
    if mode == "artifact":
        return f"#{slug}"
    return "index.html" if slug == "home" else f"{slug}.html"

def esc(s): return html.escape(s, quote=True)

AC=' aria-current="page"'
def header(mode, current):
    items = [("home","Home"),("porcelain-vs-ceramic-tiles-liberia","Buying guide"),("tile-calculator","Tile calculator"),("bathroom-tile-ideas","Bathroom ideas"),("partners","Partners")]
    links = "".join(f'<a href="{href(s,mode)}" data-nav="{s}"{AC if s==current else ""}>{t}</a>' for s,t in items)
    img = "img/rock-stone-logo.jpg"
    return f'''<header class="top"><div class="wrap">
<a class="brand" href="{href("home",mode)}"><img src="{img}" alt="Rock Stone logo" width="44" height="44"><span><b>Rock Stone</b><small>Tile &amp; building materials blog</small></span></a>
<nav class="nav" aria-label="Main">{links}<a class="btn btn-wa" href="{wa("Hello Rock Stone, I saw your blog and I need tiles.")}" target="_blank" rel="noopener">{WA_SVG}WhatsApp us</a></nav>
</div></header>'''

def footer(mode):
    return f'''<footer class="site"><div class="wrap">
<div><h4>Rock Stone</h4><p>Construction &amp; building materials. Porcelain, ceramic and marble tiles, tile glue, face basins and everything to finish your house.</p><p class="motto">“You just dream, and keep it for RS.”</p></div>
<div><h4>Call or WhatsApp</h4><ul><li><span style="user-select:all">{PHONE_1}</span> (WhatsApp)</li><li><span style="user-select:all">{PHONE_2}</span></li><li><a href="{wa("Hello Rock Stone, please send me your location and opening hours.")}" target="_blank" rel="noopener">Ask for directions to the showroom</a></li></ul></div>
<div><h4>Read</h4><ul>{"".join(f'<li><a href="{href(p["slug"],mode)}">{esc(p["short"])}</a></li>' for p in POSTS)}<li><a href="{href("partners",mode)}">Partner program</a></li></ul></div>
</div><div class="legal"><div class="wrap">© 2026 Rock Stone · Blog by {AUTHOR}. Some photos are design inspiration and may show products from our suppliers' collections.</div></div></footer>
<a class="btn btn-wa wa-float" href="{wa("Hello Rock Stone, I need a price for tiles.")}" target="_blank" rel="noopener" aria-label="Chat with Rock Stone on WhatsApp">{WA_SVG}Get a price</a>'''

def home(mode):
    f = POSTS[0]
    cats = "".join(f'''<a class="cat" href="{wa(f"Hello Rock Stone, I am interested in {n.lower()}. What do you have in stock?")}" target="_blank" rel="noopener"><span class="size">{s}</span><h3>{n}</h3><p>{d}</p><span class="go">Ask what's in stock →</span></a>''' for n,s,d in CATS)
    cards = "".join(f'''<a class="card" href="{href(p["slug"],mode)}"><img src="img/{p["img"]}" alt="{esc(p["img_alt"])}" loading="lazy" width="1000" height="625"><span class="eyebrow">{p["category"]}</span><h3>{esc(p["title"])}</h3><p>{esc(p["excerpt"])}</p><span class="meta">{p["read"]}</span></a>''' for p in POSTS[1:])
    return f'''
<section class="hero"><div class="wrap">
<div><p class="eyebrow">The Rock Stone blog · Tiles &amp; building materials in Liberia</p>
<h1>Floors and walls built for <em>the rainy season</em></h1>
<p class="sub">Straight advice on porcelain, ceramic and marble tiles, tile glue and bathroom fittings, from the team at Rock Stone. Read the guide, work out your quantities, then get a price on WhatsApp.</p>
<div class="hero-ctas"><a class="btn btn-sand" href="{href("tile-calculator",mode)}">Calculate my tiles</a><a class="btn btn-wa" href="{wa("Hello Rock Stone, I would like a price for tiles.")}" target="_blank" rel="noopener">{WA_SVG}Get a price on WhatsApp</a></div>
<div class="phones"><span>{PHONE_1}</span><span>{PHONE_2}</span></div></div>
<figure><img src="img/rock-stone-showroom-liberia.jpg" alt="Rock Stone construction and building materials store front with the Rock Stone mountain logo on the shutters" width="1400" height="787"><figcaption>The Rock Stone store. Call or WhatsApp for directions.</figcaption></figure>
</div></section>

<section class="block grid-band"><div class="wrap">
<div class="section-head"><div><p class="eyebrow">What we sell</p><h2>Shop by category</h2><p>Tap a category to ask our team what is in stock today. We reply on WhatsApp.</p></div></div>
<div class="cats">{cats}</div>
</div></section>

<section class="block"><div class="wrap">
<div class="section-head"><div><p class="eyebrow">Latest from the blog</p><h2>Guides that save you money</h2></div></div>
<a class="feature" href="{href(f["slug"],mode)}"><img src="img/{f["img"]}" alt="{esc(f["img_alt"])}" width="1000" height="995"><div class="txt"><span class="eyebrow">{f["category"]} · {f["read"]}</span><h2>{esc(f["title"])}</h2><p>{esc(f["excerpt"])}</p><span class="meta">By {AUTHOR}</span></div></a>
<div class="posts">{cards}</div>
</div></section>

<section class="strip"><div class="wrap">
<div><p class="eyebrow">For masons, tilers and contractors</p><h2>Bring clients to Rock Stone and get rewarded</h2><p>Our partner program rewards the people who recommend us. Join in one WhatsApp message.</p></div>
<div class="actions"><a class="btn btn-sand" href="{href("partners",mode)}">How the program works</a></div>
</div></section>

<section class="block"><div class="wrap">
<div class="author"><div class="mono" aria-hidden="true">RD</div><div><p class="eyebrow">About the writer</p><h3>{AUTHOR}</h3><p>Rami writes the Rock Stone blog to help families, builders and businesses in Liberia choose tiles and materials that last. Every guide answers a question our customers ask in the store. Got a question? Send it on WhatsApp and it may become the next post.</p></div></div>
</div></section>'''

def calculator():
    return f'''
<p class="lede">Buying too few tiles means a second trip and a shade that may not match. Buying too many wastes money. Enter your room below and we will work out the boxes, tile glue, grout and leveling clips. Then send the list to Rock Stone on WhatsApp for a price.</p>
<form class="calc" id="calc" onsubmit="return false">
<div class="calc-inputs">
<div class="field"><label for="c-len">Room length (m)</label><input id="c-len" type="number" min="0" step="0.1" value="4" inputmode="decimal"></div>
<div class="field"><label for="c-wid">Room width (m)</label><input id="c-wid" type="number" min="0" step="0.1" value="3.5" inputmode="decimal"></div>
<div class="field"><label for="c-size">Tile size</label><select id="c-size">
<option value="0.6x0.6|4" selected>60 × 60 cm (porcelain floor)</option>
<option value="0.6x1.2|2">60 × 120 cm (large slab)</option>
<option value="0.3x0.6|6">30 × 60 cm (wall or floor)</option>
<option value="0.4x0.4|10">40 × 40 cm</option>
<option value="0.3x0.3|11">30 × 30 cm</option>
<option value="0.25x0.4|10">25 × 40 cm (ceramic wall)</option>
</select></div>
<div class="field"><label for="c-box">Pieces per box</label><input id="c-box" type="number" min="1" step="1" value="4"><small>Check the box label. This changes by factory.</small></div>
<div class="field"><label for="c-where">Where is it going?</label><select id="c-where"><option value="floor">Floor</option><option value="wall">Wall</option></select></div>
<div class="field"><span id="c-lay-l" style="font-weight:600;font-size:.92rem">Layout</span><div class="seg" role="group" aria-labelledby="c-lay-l"><button type="button" id="c-straight" aria-pressed="true">Straight (+10%)</button><button type="button" id="c-diag" aria-pressed="false">Diagonal (+15%)</button></div></div>
</div>
<div class="results" aria-live="polite">
<div><b id="r-area">14.0</b><span>m² of tile area</span></div>
<div><b id="r-boxes">0</b><span>boxes of tiles</span></div>
<div><b id="r-pcs">0</b><span>tiles incl. extra</span></div>
<div><b id="r-glue">0</b><span>bags of tile glue (20 kg)</span></div>
<div><b id="r-grout">0</b><span>kg of grout</span></div>
<div><b id="r-clips">0</b><span>leveling clips</span></div>
</div>
<p class="calc-note">Estimates only. Glue is about 4.5 kg per m² on floors and 3.5 kg per m² on walls. Uneven surfaces and very large tiles need more. Our team will confirm before you buy.</p>
<div><a class="btn btn-wa" id="c-send" href="{wa("Hello Rock Stone")}" target="_blank" rel="noopener">{WA_SVG}Send this list to Rock Stone</a></div>
</form>

<h2 id="how">How the numbers are worked out</h2>
<ul class="checks">
<li><strong>Area:</strong> length × width. For walls, use wall width × height and take away doors and windows.</li>
<li><strong>Extra tiles:</strong> 10% for straight layouts, 15% for diagonal. This covers cuts, breaks and spares for future repairs. Tiles from a later batch can have a slightly different shade.</li>
<li><strong>Tile glue:</strong> about 4.5 kg per m² on floors with a 10 mm notched trowel, about 3.5 kg per m² on walls. Large porcelain needs an improved C2 adhesive.</li>
<li><strong>Grout:</strong> roughly 0.5 kg per m² for 2 to 3 mm joints.</li>
<li><strong>Leveling clips:</strong> about four per tile. They stop the edges of big tiles from sitting at different heights. You can see them as the red clips on many new floors.</li>
</ul>
'''

CALC_JS = r"""
(function(){
  var $=function(id){return document.getElementById(id)}; if(!$('calc'))return;
  var diag=false, WA='""" + WA_NUMBER + r"""';
  function fmt(n,d){return (Math.round(n*Math.pow(10,d))/Math.pow(10,d)).toLocaleString('en-US',{minimumFractionDigits:d,maximumFractionDigits:d})}
  function calc(){
    var L=parseFloat($('c-len').value)||0, W=parseFloat($('c-wid').value)||0;
    var opt=$('c-size').value.split('|'), dims=opt[0].split('x'), tA=parseFloat(dims[0])*parseFloat(dims[1]);
    var per=parseInt($('c-box').value,10)||1, wall=$('c-where').value==='wall';
    var area=L*W, extra=diag?1.15:1.10, pcs=Math.ceil(area*extra/tA), boxes=Math.ceil(pcs/per); pcs=boxes*per;
    var glue=Math.ceil(area*(wall?3.5:4.5)/20), grout=Math.ceil(area*0.5), clips=Math.ceil(pcs*4/100)*100;
    $('r-area').textContent=fmt(area,1); $('r-boxes').textContent=boxes; $('r-pcs').textContent=pcs;
    $('r-glue').textContent=glue; $('r-grout').textContent=grout; $('r-clips').textContent=area>0?clips:0;
    var sizeTxt=$('c-size').options[$('c-size').selectedIndex].text;
    var msg='Hello Rock Stone, I used your tile calculator. Please send me a price for:\n'+
      '- Tiles: '+sizeTxt+', '+boxes+' boxes ('+pcs+' pieces) for '+fmt(area,1)+' m2 '+(wall?'wall':'floor')+(diag?', diagonal':'')+'\n'+
      '- Tile glue: '+glue+' bags (20 kg)\n- Grout: '+grout+' kg\n- Leveling clips: '+(area>0?clips:0)+'\nThank you.';
    $('c-send').href='https://wa.me/'+WA+'?text='+encodeURIComponent(msg);
  }
  $('c-size').addEventListener('change',function(){$('c-box').value=this.value.split('|')[1];calc()});
  ['c-len','c-wid','c-box','c-where'].forEach(function(id){$(id).addEventListener('input',calc);$(id).addEventListener('change',calc)});
  $('c-straight').addEventListener('click',function(){diag=false;this.setAttribute('aria-pressed','true');$('c-diag').setAttribute('aria-pressed','false');calc()});
  $('c-diag').addEventListener('click',function(){diag=true;this.setAttribute('aria-pressed','true');$('c-straight').setAttribute('aria-pressed','false');calc()});
  calc();
})();
"""

def post_view(p, mode):
    body = calculator() if p["body"] == "__CALCULATOR__" else p["body"]
    if mode == "static":
        body = body.replace('href="#tile-calculator" data-view="tile-calculator"', 'href="tile-calculator.html"')
    faq = "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in p["faq"])
    others = [o for o in POSTS if o is not p]
    rel = "".join(f'''<a class="card" href="{href(o["slug"],mode)}"><img src="img/{o["img"]}" alt="{esc(o["img_alt"])}" loading="lazy" width="1000" height="625"><span class="eyebrow">{o["category"]}</span><h3>{esc(o["title"])}</h3></a>''' for o in others)
    url = (SHARE_URL + "#" + p["slug"]) if mode == "artifact" and SHARE_URL else f'{SITE_URL}/{p["slug"]}.html'
    from urllib.parse import quote
    share_wa = "https://wa.me/?text=" + quote(p["title"] + " " + url)
    share_fb = "https://www.facebook.com/sharer/sharer.php?u=" + quote(url)
    cap = "Design inspiration" if p["img"] != "rock-stone-showroom-liberia.jpg" else "The Rock Stone store"
    return f'''
<div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="{href("home",mode)}">Blog</a> / {p["category"]}</nav>
<article class="post">
<header><span class="eyebrow">{p["category"]}</span><h1>{esc(p["title"])}</h1>
<div class="byline"><b>By {AUTHOR}</b><span>·</span><time datetime="{p["date"]}">1 December 2026</time><span>·</span><span>{p["read"]}</span></div></header>
<figure class="post-hero"><img src="img/{p["img"]}" alt="{esc(p["img_alt"])}" width="1000" height="625"><figcaption>{cap}</figcaption></figure>
<div class="prose">{body}
<section class="faq" aria-labelledby="faq-{p["slug"]}"><h2 id="faq-{p["slug"]}">Questions customers ask</h2>{faq}</section>
</div>
<div class="cta-box"><h3>Get a price today</h3><p>Send us your room size or a photo of the space. We reply on WhatsApp with tiles, glue and fittings in one list.</p>
<div class="row"><a class="btn btn-wa" href="{wa("Hello Rock Stone, I read: " + p["title"] + ". I would like a price.")}" target="_blank" rel="noopener">{WA_SVG}WhatsApp {PHONE_1}</a><span class="phones" style="margin:0;font-size:1.2rem;align-self:center"><span>{PHONE_2}</span></span></div></div>
<div class="share"><b>Share this guide:</b><a href="{share_wa}" target="_blank" rel="noopener">WhatsApp</a><a href="{share_fb}" target="_blank" rel="noopener">Facebook</a><button type="button" class="copy" data-url="{esc(url)}">Copy link</button></div>
<div class="author"><div class="mono" aria-hidden="true">RD</div><div><p class="eyebrow">Written by</p><h3>{AUTHOR}</h3><p>Rami writes the Rock Stone blog to help customers choose tiles and building materials that last in Liberia's climate.</p></div></div>
</article>
<section class="related"><div class="section-head"><h2>Keep reading</h2></div><div class="posts">{rel}</div></section>
</div>'''

def partner_view(mode):
    return f'''
<section class="hero"><div class="wrap" style="grid-template-columns:1fr">
<div><p class="eyebrow">Rock Stone Partner Program</p><h1>Your clients trust you. <em>We reward that.</em></h1>
<p class="sub">If you are a mason, tiler, contractor, engineer, interior designer or estate agent, you already tell people where to buy materials. Send them to Rock Stone and earn a reward on every completed order.</p>
<div class="hero-ctas"><a class="btn btn-wa" href="{wa("Hello Rock Stone, I want to join the Partner Program. My name is ___ and I work as a ___.")}" target="_blank" rel="noopener">{WA_SVG}Join on WhatsApp</a></div>
<ul class="who"><li>Masons</li><li>Tilers</li><li>Contractors</li><li>Engineers</li><li>Interior designers</li><li>Estate agents</li></ul></div>
</div></section>
<section class="block"><div class="wrap">
<div class="section-head"><div><p class="eyebrow">How it works</p><h2>Three steps</h2></div></div>
<ol class="steps">
<li><h3>Register</h3><p>Send “PARTNER” with your name and trade on WhatsApp to {PHONE_1}. We give you a personal partner code.</p></li>
<li><h3>Refer</h3><p>Your client mentions your code when they order in the store or on WhatsApp.</p></li>
<li><h3>Get rewarded</h3><p>When the order is paid and delivered, you receive your reward. Ask our team for the current reward terms.</p></li>
</ol>
<div class="callout" style="margin-top:32px"><p class="callout-title">Why partners choose Rock Stone</p><p>Your client gets the right tile, the right glue and matching fittings in one place, so the job goes smoothly and you look good. Fewer hollow tiles and fewer callbacks.</p></div>
</div></section>'''

def jsonld_org():
    return {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","name":"Rock Stone","description":"Construction and building materials store selling porcelain, ceramic and marble tiles, tile glue, face basins and house materials.","telephone":["+231770116115","+231555508000"],"logo":f"{SITE_URL}/img/rock-stone-logo.jpg","image":f"{SITE_URL}/img/rock-stone-showroom-liberia.jpg","url":SITE_URL,"address":{"@type":"PostalAddress","addressCountry":"LR"},"slogan":"You just dream, and keep it for RS"}

def jsonld_post(p):
    return [{"@context":"https://schema.org","@type":"BlogPosting","headline":p["title"],"description":p["meta"],"image":f'{SITE_URL}/img/{p["img"]}',"datePublished":p["date"],"dateModified":p["date"],"author":{"@type":"Person","name":AUTHOR},"publisher":{"@type":"Organization","name":"Rock Stone","logo":{"@type":"ImageObject","url":f"{SITE_URL}/img/rock-stone-logo.jpg"}},"mainEntityOfPage":f'{SITE_URL}/{p["slug"]}.html',"keywords":p["keywords"]},
     {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p["faq"]]},
     {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Blog","item":f"{SITE_URL}/"},{"@type":"ListItem","position":2,"name":p["title"],"item":f'{SITE_URL}/{p["slug"]}.html'}]}]

def ld(obj): return f'<script type="application/ld+json">{json.dumps(obj, ensure_ascii=False)}</script>'

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700&family=Barlow:ital,wght@0,400;0,500;0,600;1,400&display=swap">'

COPY_JS = r"""
document.addEventListener('click',function(e){var b=e.target.closest('.copy');if(!b)return;var u=b.getAttribute('data-url');
 var done=function(){b.textContent='Link copied';setTimeout(function(){b.textContent='Copy link'},2000)};
 try{navigator.clipboard.writeText(u).then(done,function(){b.textContent=u})}catch(err){b.textContent=u}});
"""

def build_artifact(out):
    views = {"home": home("artifact"), "partners": partner_view("artifact")}
    for p in POSTS: views[p["slug"]] = post_view(p, "artifact")
    titles = {"home":"Rock Stone Blog · Tiles & building materials in Liberia","partners":PARTNER["title"]+" | Rock Stone"}
    for p in POSTS: titles[p["slug"]] = p["title"] + " | Rock Stone"
    sections = "".join(f'<section class="view" data-view="{k}"{"" if k=="home" else " hidden"}>{v}</section>' for k,v in views.items())
    router = r"""
(function(){var T=""" + json.dumps(titles) + r""";
 function show(){var h=(location.hash||'').slice(1);if(!T[h])h='home';
  document.querySelectorAll('.view').forEach(function(s){s.hidden=s.getAttribute('data-view')!==h});
  document.querySelectorAll('[data-nav]').forEach(function(a){if(a.getAttribute('data-nav')===h)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')});
  document.title=T[h];window.scrollTo(0,0);}
 window.addEventListener('hashchange',show);show();})();"""
    doc = f'''<title>Rock Stone Blog</title>
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="Tile and building material advice from Rock Stone, Liberia: porcelain vs ceramic, tile calculator, bathroom ideas. Get a price on WhatsApp.">
{FONTS}
<style>{CSS}</style>
{header("artifact","home")}
<main>{sections}</main>
{footer("artifact")}
{ld(jsonld_org())}
<script>{router}{CALC_JS}{COPY_JS}</script>'''
    open(out,"w").write(doc)

def static_page(title, desc, canon, body, current, ldobjs, ogimg, keywords=""):
    lds = "".join(ld(o) for o in ldobjs)
    return f'''<!doctype html>
<html lang="en-LR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{f'<meta name="keywords" content="{esc(keywords)}">' if keywords else ''}
<link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow">
<meta name="google-site-verification" content="GGfX1EdMkaSLwSB5aiyg3Xqo6Mi_f28EDbet8G5wcgo" />
<meta property="og:type" content="article"><meta property="og:site_name" content="Rock Stone">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE_URL}/img/{ogimg}">
<meta name="twitter:card" content="summary_large_image">
<meta name="geo.region" content="LR">
<link rel="icon" href="img/rock-stone-logo.jpg">
{FONTS}
<style>{CSS}</style>
{lds}
</head><body>
{header("static", current)}
<main>{body}</main>
{footer("static")}
<script>{CALC_JS}{COPY_JS}</script>
</body></html>'''

def build_static(outdir):
    os.makedirs(outdir, exist_ok=True)
    pages = [("index.html", "Rock Stone Blog | Tiles & Building Materials in Liberia",
              "Tile and building material advice from Rock Stone in Liberia: porcelain vs ceramic, free tile calculator, bathroom ideas. Get a price on WhatsApp 0770 116 115.",
              f"{SITE_URL}/", home("static"), "home", [jsonld_org()], "rock-stone-showroom-liberia.jpg", "tiles Liberia, porcelain tiles Monrovia, ceramic tiles, tile glue, face basin, building materials Liberia")]
    for p in POSTS:
        pages.append((f'{p["slug"]}.html', p["title"] + " | Rock Stone", p["meta"], f'{SITE_URL}/{p["slug"]}.html', post_view(p,"static"), p["slug"], jsonld_post(p), p["img"], p["keywords"]))
    pages.append(("partners.html", PARTNER["title"] + " | Rock Stone", PARTNER["meta"], f"{SITE_URL}/partners.html", partner_view("static"), "partners", [jsonld_org()], "rock-stone-showroom-liberia.jpg", "tile referral program Liberia, masons, contractors"))
    for fn, t, d, c, b, cur, lds, og, kw in pages:
        open(os.path.join(outdir, fn), "w").write(static_page(t, d, c, b, cur, lds, og, kw))
    sm = "\n".join(f'  <url><loc>{SITE_URL}/{"" if fn=="index.html" else fn}</loc><lastmod>2026-12-01</lastmod></url>' for fn,*_ in pages)
    open(os.path.join(outdir,"sitemap.xml"),"w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{sm}\n</urlset>\n')
    open(os.path.join(outdir,"robots.txt"),"w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
    if os.path.isdir(os.path.join(HERE,"img")):
        shutil.copytree(os.path.join(HERE,"img"), os.path.join(outdir,"img"), dirs_exist_ok=True)

if __name__ == "__main__":
    if len(sys.argv) == 1: build_artifact(os.path.join(HERE, "index.html"))
    build_static(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "site"))
    print("ok")
