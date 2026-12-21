#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Generate the Gujarati FoodViva static website from recipes_data.py.
Run:  python3 build.py   (works from the build folder or from source/ inside the site)"""
import html, os, shutil, sys

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
if os.path.basename(SCRIPT_DIR) == "source":
    SITE = os.path.dirname(SCRIPT_DIR)
    IMG_SRC = os.path.join(SITE, "images")
    sys.path.insert(0, SCRIPT_DIR)
else:
    SITE = os.path.join(SCRIPT_DIR, "gujarati-foodviva")
    IMG_SRC = os.path.join(SCRIPT_DIR, "images")
    sys.path.insert(0, SCRIPT_DIR)
from recipes_data import CATEGORIES, HOME_ORDER, RECIPES

CAT = {c[0]: c for c in CATEGORIES}
BY_SLUG = {r[0]: r for r in RECIPES}
e = html.escape

LOGO_SVG = """<svg class="logo-svg" viewBox="0 0 120 120" role="img" aria-label="ગુજરાતી સ્વાદ લોગો">
<circle cx="60" cy="60" r="57" fill="#fff8ec" stroke="#0B4F6C" stroke-width="3"/>
<circle cx="60" cy="60" r="48" fill="none" stroke="#e08a1e" stroke-width="2" stroke-dasharray="4 4"/>
<ellipse cx="60" cy="66" rx="34" ry="12" fill="#c98a2d"/>
<ellipse cx="60" cy="62" rx="34" ry="12" fill="#f4c95d"/>
<circle cx="42" cy="58" r="9" fill="#b3392e"/><circle cx="60" cy="54" r="10" fill="#fff3d6"/>
<circle cx="78" cy="58" r="9" fill="#2e7d32"/>
<path d="M50 42 q4-8 0-14 M62 42 q4-8 0-14 M74 42 q4-8 0-14" stroke="#006699" stroke-width="3" fill="none" stroke-linecap="round"/>
<rect x="78" y="78" width="30" height="7" rx="3.5" transform="rotate(35 78 78)" fill="#a9713a"/>
<path d="M22 88 q10-12 20-4 q-8 12-20 4z" fill="#43a047"/><path d="M30 96 q12-8 20 0 q-10 8-20 0z" fill="#66bb6a"/>
</svg>"""

def header(prefix, active=""):
    nav = [("index.html", "હોમ", "home")] + [(f"{c[0]}.html", c[1], c[0]) for c in CATEGORIES]
    links = "".join(
        f'<a href="{prefix}{href}" class="{"active" if active==key else ""}">{e(label)}</a>'
        for href, label, key in nav)
    return f"""<header class="site-header">
  <div class="header-top wrap">
    <a class="brand" href="{prefix}index.html">
      <span class="logo-box">{LOGO_SVG}<span class="logo-text">ગુજરાતી સ્વાદ<small>Gujarati FoodViva</small></span></span>
      <span class="brand-text"><span class="brand-name">ગુજરાતી ફૂડવિવા <span class="brand-en">(Gujarati FoodViva)</span></span>
      <span class="tagline">✿ સ્વાદિષ્ટ ગુજરાતી વાનગીઓ ✿</span></span>
    </a>
    <form class="search-form" action="{prefix}index.html" method="get" role="search">
      <input type="search" name="q" id="header-search" placeholder="વાનગી શોધો... (Search recipes)" aria-label="વાનગી શોધો">
      <button type="submit" aria-label="શોધો">🔍 શોધો</button>
    </form>
    <div class="header-icons">
      <a class="icon-btn" href="{prefix}index.html?fav=1" title="મારી મનપસંદ વાનગીઓ" aria-label="મનપસંદ વાનગીઓ">♡</a>
      <a class="icon-btn" href="{prefix}about.html" title="અમારા વિશે" aria-label="અમારા વિશે">👤</a>
    </div>
  </div>
  <nav class="main-nav" aria-label="મુખ્ય મેનુ"><div class="wrap nav-inner">{links}</div></nav>
</header>"""

def footer(prefix):
    cat_links = "".join(f'<li><a href="{prefix}{c[0]}.html">{e(c[1])}</a></li>' for c in CATEGORIES)
    return f"""<footer class="site-footer"><div class="wrap footer-grid">
  <div><h3>ગુજરાતી ફૂડવિવા</h3><p>દરરોજ નવી રેસિપી, ઘરનો સ્વાદ. અસલ ગુજરાતી વાનગીઓ સરળ ભાષામાં, ઘર બેઠા બનાવો.</p></div>
  <div><h3>વાનગીઓના પ્રકાર</h3><ul>{cat_links}</ul></div>
  <div><h3>ઝડપી લિંક</h3><ul>
    <li><a href="{prefix}index.html">હોમ</a></li><li><a href="{prefix}about.html">અમારા વિશે</a></li>
    <li><a href="{prefix}contact.html">સંપર્ક કરો</a></li><li><a href="{prefix}index.html?fav=1">મનપસંદ વાનગીઓ</a></li>
    <li><a href="{prefix}about.html#privacy">Privacy Policy</a></li></ul></div>
  <div><h3>સંપર્ક</h3><p>📧 hello@gujaratifoodviva.example<br>📍 અમદાવાદ, ગુજરાત<br>🕙 સવારે 10 – સાંજે 7</p></div>
</div><div class="footer-bottom">© <span class="year">2026</span> ગુજરાતી ફૂડવિવા | દરરોજ નવી રેસિપી, ઘરનો સ્વાદ</div></footer>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="{prefix}script.js"></script>"""

def page(prefix, title, active, body, desc="સ્વાદિષ્ટ ગુજરાતી વાનગીઓ — Gujarati FoodViva"):
    return f"""<!DOCTYPE html>
<html lang="gu"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} | ગુજરાતી ફૂડવિવા - Recipe Website</title>
<meta name="description" content="{e(desc)}">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🍽️</text></svg>">
<link rel="stylesheet" href="{prefix}style.css"></head>
<body>{header(prefix, active)}<main>{body}</main>{footer(prefix)}</body></html>"""

def stars(rating):
    full = int(round(rating))
    return "★" * full + "☆" * (5 - full)

def card(r, prefix=""):
    slug, gu, en, cat, rating, reviews, prep, cook, servings = r[:9]
    search = e(f"{gu} {en} {CAT[cat][1]} {CAT[cat][2]}".lower())
    return f"""<article class="recipe-card" data-slug="{slug}" data-search="{search}">
  <a class="card-img" href="{prefix}recipes/{slug}.html"><img src="{prefix}images/{slug}.svg" alt="{e(gu)} ({e(en)})" loading="lazy"></a>
  <button class="fav-btn" data-fav="{slug}" aria-label="મનપસંદમાં ઉમેરો" title="મનપસંદ">♡</button>
  <div class="card-body"><h3><a href="{prefix}recipes/{slug}.html">{e(gu)}</a></h3>
  <p class="card-en">{e(en)}</p>
  <p class="card-meta"><span class="stars">{stars(rating)}</span> <strong>{rating}</strong> ({reviews}) &nbsp;🕐 {prep+cook} મિનિટ</p>
  <a class="btn" href="{prefix}recipes/{slug}.html">વાનગી જુઓ →</a></div></article>"""

def grid(recipes, prefix=""):
    return '<div class="recipe-grid">' + "".join(card(r, prefix) for r in recipes) + "</div>"

# ---------- pages ----------
def home_page():
    home = [BY_SLUG[s] for s in HOME_ORDER]
    cats = "".join(
        f'<a class="cat-tile" href="{c[0]}.html"><span>{e(c[1])}</span><small>{c[2]} • {sum(1 for r in RECIPES if r[3]==c[0])} વાનગીઓ</small></a>'
        for c in CATEGORIES)
    body = f"""<section class="hero"><div class="wrap hero-inner">
  <img class="hero-side" src="images/undhiyu.svg" alt="ઉંધિયું">
  <div class="hero-text"><h1>અસલ ગુજરાતી સ્વાદ અને રસોઈની કળા</h1>
  <p class="hero-sub">ઘર બેઠા બનાવો <span class="hl">સ્વાદિષ્ટ, હેલ્ધી</span> અને પરંપરાગત ગુજરાતી વાનગીઓ</p>
  <div class="hero-badges"><span>🌿 100% શાકાહારી</span><span>🕐 સરળ રેસિપી</span><span>❤️ ઘર જેવો સ્વાદ</span></div></div>
  <img class="hero-side" src="images/gujarati-thali.svg" alt="ગુજરાતી થાળી">
</div></section>
<section class="wrap section" id="search-section" hidden>
  <h2 class="section-title" id="search-title">શોધ પરિણામો</h2>
  <p class="section-sub" id="search-count"></p>
  <div id="search-grid">{grid(RECIPES)}</div>
  <p class="no-results" id="no-results" hidden>😔 કોઈ વાનગી મળી નહીં. બીજું નામ અજમાવો — જેમ કે “ઢોકળા”, “paneer” કે “મીઠાઈ”.</p>
  <p class="center"><a class="btn btn-light" href="index.html">બધી લોકપ્રિય વાનગીઓ જુઓ</a></p>
</section>
<section class="wrap section" id="popular-section">
  <h2 class="section-title">લોકપ્રિય વાનગીઓ</h2>
  <p class="section-sub">અમારી સૌથી વધુ પસંદ કરાતી 12 ગુજરાતી વાનગીઓ</p>
  {grid(home)}
</section>
<section class="wrap section"><h2 class="section-title">પ્રકાર પ્રમાણે વાનગીઓ</h2>
<p class="section-sub">નાસ્તાથી મીઠાઈ સુધી — દરેક પ્રકારમાં સ્વાદનો ખજાનો</p>
<div class="cat-grid">{cats}</div></section>
<section class="wrap section about-teaser"><h2>ગુજરાતી રસોઈ, ઘરના સ્વાદ સાથે</h2>
<p>ખમણ ઢોકળાથી ઉંધિયા સુધી અને જલેબીથી શ્રીખંડ સુધી — અહીં દરેક વાનગી સરળ ગુજરાતી ભાષામાં, માપ સાથેની સામગ્રી અને પગલાં-દર-પગલાં રીત સાથે આપી છે. પીરસવાની સંખ્યા બદલો એટલે સામગ્રીનું માપ આપોઆપ બદલાઈ જશે!</p>
<a class="btn" href="about.html">અમારા વિશે વધુ જાણો →</a></section>"""
    return page("", "હોમ", "home", body)

def category_page(c):
    recipes = [r for r in RECIPES if r[3] == c[0]]
    body = f"""<section class="page-hero"><div class="wrap">
<p class="breadcrumb"><a href="index.html">હોમ</a> › {e(c[1])}</p>
<h1>{e(c[1])} <span class="title-en">({c[2]})</span></h1><p>{c[3]}</p>
<p class="count-pill">{len(recipes)} વાનગીઓ</p></div></section>
<section class="wrap section">{grid(recipes)}</section>"""
    return page("", c[1], c[0], body, c[3])

def recipe_page(r):
    slug, gu, en, cat, rating, reviews, prep, cook, servings, desc, ings, steps, tip = r
    c = CAT[cat]
    ing_rows = ""
    for qty, unit, name_gu, name_en in ings:
        if qty is None:
            qty_html = '<span class="qty qty-none">—</span>'
        else:
            q = ("%g" % qty)
            qty_html = f'<span class="qty" data-base="{qty}">{q}</span> <span class="unit">{e(unit)}</span>'
        ing_rows += f'<li><span class="ing-qty">{qty_html}</span><span class="ing-name">{e(name_gu)} <small>({e(name_en)})</small></span></li>'
    step_rows = "".join(f'<li><span class="step-num">{i+1}</span><p>{e(s)}</p></li>' for i, s in enumerate(steps))
    related = [x for x in RECIPES if x[3] == cat and x[0] != slug]
    if len(related) < 4:
        related += [x for x in RECIPES if x[3] != cat and x[0] != slug][:4 - len(related)]
    related = related[:4]
    body = f"""<section class="wrap section recipe-page">
<p class="breadcrumb"><a href="../index.html">હોમ</a> › <a href="../{cat}.html">{e(c[1])}</a> › {e(gu)}</p>
<div class="recipe-head">
  <div class="recipe-photo"><img src="../images/{slug}.svg" alt="{e(gu)} ({e(en)})"></div>
  <div class="recipe-info">
    <h1>{e(gu)}</h1><p class="title-en-big">{e(en)}</p>
    <p class="card-meta big"><span class="stars">{stars(rating)}</span> <strong>{rating}</strong> ({reviews} અભિપ્રાય)</p>
    <p class="recipe-desc">{e(desc)}</p>
    <div class="meta-grid">
      <div><span>તૈયારી</span><strong>{prep} મિનિટ</strong></div>
      <div><span>રાંધવાનો સમય</span><strong>{cook} મિનિટ</strong></div>
      <div><span>કુલ સમય</span><strong>{prep+cook} મિનિટ</strong></div>
      <div><span>પ્રકાર</span><strong><a href="../{cat}.html">{e(c[1])}</a></strong></div>
    </div>
    <div class="servings-box">
      <span>🍽️ પીરસવાની સંખ્યા:</span>
      <button type="button" class="scale-btn" id="serv-minus" aria-label="ઓછું કરો">−</button>
      <strong id="servings" data-base="{servings}">{servings}</strong>
      <button type="button" class="scale-btn" id="serv-plus" aria-label="વધારો">+</button>
      <small>(સામગ્રીનું માપ આપોઆપ બદલાશે)</small>
    </div>
    <div class="recipe-actions">
      <button type="button" class="btn fav-action" data-fav="{slug}">♡ મનપસંદમાં ઉમેરો</button>
      <button type="button" class="btn btn-light" id="print-btn">🖨️ રેસિપી છાપો</button>
    </div>
  </div>
</div>
<div class="recipe-columns">
  <section class="panel"><h2>🧺 સામગ્રી <small>(Ingredients)</small></h2><ul class="ingredients">{ing_rows}</ul></section>
  <section class="panel"><h2>👩‍🍳 બનાવવાની રીત <small>(Method)</small></h2><ol class="steps">{step_rows}</ol>
  <div class="tip-box"><strong>💡 ખાસ ટિપ:</strong> {e(tip)}</div></section>
</div>
<section class="section"><h2 class="section-title">તમને આ પણ ગમશે</h2>{grid(related, "../")}</section>
</section>"""
    return page("../", gu, cat, body, desc)

def about_page():
    body = """<section class="page-hero"><div class="wrap">
<p class="breadcrumb"><a href="index.html">હોમ</a> › અમારા વિશે</p>
<h1>અમારા વિશે <span class="title-en">(About Us)</span></h1>
<p>ગુજરાતી ફૂડવિવા — ઘરના સ્વાદને દરેક રસોડા સુધી પહોંચાડવાનો પ્રયાસ.</p></div></section>
<section class="wrap section prose">
<h2>અમારી વાર્તા</h2>
<p>ગુજરાતી રસોઈ એટલે ખાટા-મીઠા-તીખા સ્વાદનું સુંદર સંતુલન. અમદાવાદના ખમણ, સુરતનું ઉંધિયું, કાઠિયાવાડનો રોટલો અને તહેવારોની મોહનથાળ-જલેબી — આ બધી વાનગીઓ પેઢી દર પેઢી ઘરમાં બનતી આવી છે. ગુજરાતી ફૂડવિવા પર અમે આ પરંપરાગત વાનગીઓને સરળ ગુજરાતી ભાષામાં, ચોક્કસ માપ અને પગલાં-દર-પગલાં રીત સાથે રજૂ કરીએ છીએ, જેથી નવા શીખનાર પણ આત્મવિશ્વાસથી રસોઈ બનાવી શકે.</p>
<h2>અહીં શું મળશે?</h2>
<ul><li><strong>33 ચકાસેલી વાનગીઓ</strong> — નાસ્તો, પનીર, શાક, મીઠાઈ, થાળી, દાળ-કઢી અને અથાણાં-ચટણી એમ 7 પ્રકારમાં.</li>
<li><strong>પીરસવાની સંખ્યા પ્રમાણે માપ</strong> — સંખ્યા વધારો-ઘટાડો એટલે સામગ્રીનું માપ આપોઆપ બદલાય.</li>
<li><strong>ગુજરાતી + English શોધ</strong> — “ઢોકળા” લખો કે “dhokla”, વાનગી તરત મળશે.</li>
<li><strong>મનપસંદ વાનગીઓ</strong> — હૃદયના બટનથી તમારી પસંદ સાચવો, તે તમારા બ્રાઉઝરમાં જ રહેશે.</li>
<li><strong>છાપવા લાયક રેસિપી</strong> — એક ક્લિકમાં રેસિપી પ્રિન્ટ કરો.</li></ul>
<h2 id="privacy">Privacy Policy</h2>
<p>આ વેબસાઇટ કોઈ વ્યક્તિગત માહિતી સર્વર પર મોકલતી નથી. મનપસંદ વાનગીઓની યાદી ફક્ત તમારા બ્રાઉઝરના localStorage માં સચવાય છે. સંપર્ક ફોર્મ પણ ફક્ત તમારા બ્રાઉઝરમાં જ ચકાસાય છે — કોઈ માહિતી બહાર જતી નથી.</p>
<p class="center"><a class="btn" href="index.html">વાનગીઓ જોવા જાઓ →</a></p></section>"""
    return page("", "અમારા વિશે", "", body)

def contact_page():
    body = """<section class="page-hero"><div class="wrap">
<p class="breadcrumb"><a href="index.html">હોમ</a> › સંપર્ક કરો</p>
<h1>સંપર્ક કરો <span class="title-en">(Contact Us)</span></h1>
<p>તમારી વાનગી, સૂચન કે પ્રશ્ન — અમને લખો, અમને સાંભળવું ગમશે!</p></div></section>
<section class="wrap section contact-grid">
<div class="panel"><h2>સંપર્ક માહિતી</h2>
<p>📧 <strong>ઈમેઈલ:</strong> hello@gujaratifoodviva.example</p>
<p>📍 <strong>સરનામું:</strong> અમદાવાદ, ગુજરાત</p>
<p>🕙 <strong>સમય:</strong> સવારે 10 – સાંજે 7 (સોમ–શનિ)</p>
<p>તમારી પોતાની કુટુંબની ખાસ વાનગી અહીં મૂકવી છે? ફોર્મમાં વાનગીનું નામ અને ટૂંકી રીત લખી મોકલો.</p></div>
<form class="panel" id="contact-form" novalidate>
<h2>સંદેશ મોકલો</h2>
<label>તમારું નામ *<input type="text" id="cf-name" placeholder="દા.ત. પ્રિયા પટેલ"><span class="field-error" id="err-name"></span></label>
<label>ઈમેઈલ *<input type="email" id="cf-email" placeholder="you@example.com"><span class="field-error" id="err-email"></span></label>
<label>વિષય *<input type="text" id="cf-subject" placeholder="દા.ત. નવી વાનગીનું સૂચન"><span class="field-error" id="err-subject"></span></label>
<label>સંદેશ *<textarea id="cf-message" rows="5" placeholder="તમારો સંદેશ અહીં લખો..."></textarea><span class="field-error" id="err-message"></span></label>
<button type="submit" class="btn btn-wide">સંદેશ મોકલો ✉️</button>
<p class="form-success" id="form-success" hidden>✅ આભાર! તમારો સંદેશ મળી ગયો છે. અમે જલ્દી જવાબ આપીશું.</p>
</form></section>"""
    return page("", "સંપર્ક કરો", "", body)

CSS = r"""
:root{--cyan:#E0F7FA;--ocean:#006699;--ocean-dark:#0B4F6C;--saffron:#e08a1e;--terracotta:#c1552b;--ink:#173a4a;--card:#fff;--shadow:0 4px 18px rgba(11,79,108,.14)}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:"Hind Vadodara","Noto Sans Gujarati","Shruti",system-ui,-apple-system,"Segoe UI",sans-serif;background:var(--cyan);color:var(--ink)}
a{color:var(--ocean);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:1240px;margin:0 auto;padding:0 18px}
.site-header{background:linear-gradient(180deg,#eafcff,var(--cyan));box-shadow:0 2px 10px rgba(11,79,108,.12);position:sticky;top:0;z-index:50}
.header-top{display:flex;align-items:center;gap:22px;padding-top:10px;padding-bottom:10px;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:16px;color:var(--ink)}.brand:hover{text-decoration:none}
.logo-box{display:flex;flex-direction:column;align-items:center;background:#fff;border-radius:0 0 60px 60px;padding:2px 14px 8px;box-shadow:var(--shadow);margin-top:-10px}
.logo-svg{width:74px;height:74px}
.logo-text{font-weight:700;color:var(--ocean-dark);font-size:15px;text-align:center;line-height:1.15}
.logo-text small{display:block;font-size:10px;color:var(--terracotta);font-weight:600}
.brand-name{display:block;font-size:34px;font-weight:800;color:var(--ocean-dark);line-height:1.1}
.brand-en{font-size:20px;color:var(--ocean)}
.tagline{display:block;color:var(--terracotta);font-weight:700;font-size:17px;margin-top:2px}
.search-form{margin-left:auto;display:flex;background:#fff;border:2px solid #bfe6f2;border-radius:999px;overflow:hidden;min-width:min(420px,100%)}
.search-form input{flex:1;border:0;padding:11px 18px;font-size:16px;font-family:inherit;outline:none;min-width:0}
.search-form button{border:0;background:var(--ocean);color:#fff;padding:0 24px;font-size:16px;font-family:inherit;font-weight:700;cursor:pointer}
.search-form button:hover{background:var(--ocean-dark)}
.header-icons{display:flex;gap:10px}
.icon-btn{width:44px;height:44px;border-radius:50%;background:#fff;display:grid;place-items:center;font-size:20px;box-shadow:var(--shadow);color:var(--ocean)}
.icon-btn:hover{text-decoration:none;transform:translateY(-2px)}
.main-nav{background:linear-gradient(90deg,var(--ocean-dark),var(--ocean),var(--ocean-dark))}
.nav-inner{display:flex;flex-wrap:wrap;justify-content:center}
.main-nav a{color:#fff;padding:12px 20px;font-size:17px;font-weight:600;border-right:1px solid rgba(255,255,255,.18)}
.main-nav a:first-child{border-left:1px solid rgba(255,255,255,.18)}
.main-nav a:hover{background:rgba(255,255,255,.14);text-decoration:none}
.main-nav a.active{background:rgba(255,255,255,.22);box-shadow:inset 0 -3px 0 var(--saffron)}
.hero{background:radial-gradient(ellipse at center,#f2fdff 0%,var(--cyan) 70%);padding:26px 0 8px}
.hero-inner{display:flex;align-items:center;gap:26px}
.hero-side{width:270px;height:190px;object-fit:cover;border-radius:18px;box-shadow:var(--shadow)}
.hero-text{flex:1;text-align:center}
.hero h1{font-size:42px;color:var(--ocean-dark);margin:0 0 10px;line-height:1.25}
.hero-sub{font-size:20px;margin:0 0 16px}.hero-sub .hl{color:var(--terracotta);font-weight:700}
.hero-badges{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.hero-badges span{background:#fff;border-radius:999px;padding:7px 18px;font-weight:600;box-shadow:var(--shadow)}
.section{padding-top:30px;padding-bottom:34px}
.section-title{text-align:center;font-size:30px;color:var(--ocean-dark);margin:0 0 4px}
.section-sub{text-align:center;color:#4a6b7a;margin:0 0 22px;font-size:17px}
.recipe-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.recipe-card{background:var(--card);border-radius:14px;overflow:hidden;box-shadow:var(--shadow);position:relative;transition:transform .2s,box-shadow .2s;display:flex;flex-direction:column}
.recipe-card:hover{transform:translateY(-5px);box-shadow:0 12px 28px rgba(11,79,108,.22)}
.card-img img{width:100%;height:170px;object-fit:cover;display:block}
.card-body{padding:12px 16px 16px;display:flex;flex-direction:column;flex:1}
.card-body h3{margin:0;font-size:20px}.card-body h3 a{color:var(--ocean-dark)}
.card-en{margin:1px 0 6px;color:#6b8794;font-size:14px}
.card-meta{margin:0 0 12px;font-size:15px}
.stars{color:#f5a623;letter-spacing:1px}
.btn{display:inline-block;background:linear-gradient(180deg,#0a7ab5,var(--ocean));color:#fff!important;border:0;border-radius:9px;padding:10px 20px;font-size:16px;font-weight:700;font-family:inherit;cursor:pointer;text-align:center;transition:filter .15s,transform .15s}
.btn:hover{filter:brightness(1.1);text-decoration:none;transform:translateY(-1px)}
.card-body .btn{margin-top:auto}
.btn-light{background:#fff;color:var(--ocean)!important;border:2px solid var(--ocean)}
.btn-wide{width:100%}
.fav-btn{position:absolute;top:10px;right:10px;width:38px;height:38px;border-radius:50%;border:0;background:rgba(255,255,255,.92);font-size:20px;color:#c0392b;cursor:pointer;box-shadow:var(--shadow);line-height:1}
.fav-btn.is-fav{background:#c0392b;color:#fff}
.cat-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}
.cat-tile{background:linear-gradient(135deg,var(--ocean),var(--ocean-dark));color:#fff;border-radius:14px;padding:20px;text-align:center;box-shadow:var(--shadow);transition:transform .2s}
.cat-tile:hover{transform:translateY(-4px);text-decoration:none}
.cat-tile span{display:block;font-size:21px;font-weight:800}
.cat-tile small{opacity:.85}
.about-teaser{background:#fff;border-radius:18px;box-shadow:var(--shadow);text-align:center;padding-left:34px;padding-right:34px;margin-bottom:40px}
.about-teaser h2{color:var(--ocean-dark)}
.page-hero{background:linear-gradient(135deg,var(--ocean-dark),var(--ocean));color:#fff;padding:30px 0 34px}
.page-hero h1{margin:4px 0 6px;font-size:36px}.page-hero p{margin:0;font-size:18px;opacity:.95}
.title-en{font-size:22px;opacity:.85;font-weight:600}
.breadcrumb{font-size:15px;margin:0 0 8px}.breadcrumb a{color:inherit;font-weight:600}
.recipe-page .breadcrumb a{color:var(--ocean)}
.count-pill{display:inline-block;background:rgba(255,255,255,.2);border-radius:999px;padding:3px 16px;margin-top:12px!important;font-weight:700}
.recipe-head{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:start}
.recipe-photo img{width:100%;border-radius:18px;box-shadow:var(--shadow);aspect-ratio:4/3;object-fit:cover}
.recipe-info h1{margin:0;font-size:38px;color:var(--ocean-dark)}
.title-en-big{margin:2px 0 8px;color:#6b8794;font-size:19px}
.card-meta.big{font-size:17px}
.recipe-desc{font-size:18px;line-height:1.55}
.meta-grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:18px 0}
.meta-grid div{background:#fff;border-radius:12px;box-shadow:var(--shadow);padding:10px;text-align:center}
.meta-grid span{display:block;color:#6b8794;font-size:13px}
.meta-grid strong{color:var(--ocean-dark);font-size:16px}
.servings-box{display:flex;align-items:center;gap:12px;background:#fff;border-radius:12px;box-shadow:var(--shadow);padding:12px 16px;flex-wrap:wrap;font-size:17px}
.scale-btn{width:36px;height:36px;border-radius:50%;border:2px solid var(--ocean);background:#fff;color:var(--ocean);font-size:20px;font-weight:800;cursor:pointer}
.scale-btn:hover{background:var(--ocean);color:#fff}
#servings{font-size:22px;min-width:28px;text-align:center}
.recipe-actions{display:flex;gap:12px;margin-top:16px;flex-wrap:wrap}
.fav-action.is-fav{background:linear-gradient(180deg,#d64541,#b3392e)}
.recipe-columns{display:grid;grid-template-columns:1fr 1.5fr;gap:26px;margin-top:30px;align-items:start}
.panel{background:#fff;border-radius:16px;box-shadow:var(--shadow);padding:22px 26px}
.panel h2{color:var(--ocean-dark);margin-top:0}.panel h2 small{color:#6b8794;font-size:15px}
.ingredients{list-style:none;margin:0;padding:0}
.ingredients li{display:flex;gap:14px;padding:8px 0;border-bottom:1px dashed #cfe8f0;font-size:17px}
.ing-qty{min-width:108px;font-weight:700;color:var(--terracotta)}
.ing-name small{color:#6b8794}
.steps{list-style:none;margin:0;padding:0}
.steps li{display:flex;gap:14px;margin-bottom:16px}
.step-num{flex:0 0 34px;height:34px;border-radius:50%;background:var(--ocean);color:#fff;display:grid;place-items:center;font-weight:800}
.steps p{margin:4px 0 0;font-size:17px;line-height:1.6}
.tip-box{background:#fff6e5;border-left:5px solid var(--saffron);border-radius:10px;padding:14px 18px;font-size:16px;line-height:1.55}
.prose{max-width:860px;font-size:18px;line-height:1.7}
.prose h2{color:var(--ocean-dark)}
.center{text-align:center}
.contact-grid{display:grid;grid-template-columns:1fr 1.4fr;gap:26px;align-items:start}
#contact-form label{display:block;font-weight:700;margin-bottom:16px;color:var(--ocean-dark)}
#contact-form input,#contact-form textarea{width:100%;margin-top:6px;padding:11px 14px;border:2px solid #bfe6f2;border-radius:10px;font-family:inherit;font-size:16px;background:#fbfeff}
#contact-form input:focus,#contact-form textarea:focus{outline:none;border-color:var(--ocean)}
.field-error{display:block;color:#c0392b;font-size:14px;font-weight:600;min-height:18px;margin-top:3px}
.form-success{background:#e6f7e9;border:1px solid #7bc98a;border-radius:10px;padding:12px 16px;font-weight:700;color:#1e6b30}
.no-results{text-align:center;font-size:18px;background:#fff;border-radius:14px;padding:26px;box-shadow:var(--shadow)}
.site-footer{background:linear-gradient(180deg,var(--ocean),var(--ocean-dark));color:#eaf7fc;margin-top:10px}
.footer-grid{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:28px;padding-top:34px;padding-bottom:26px}
.site-footer h3{color:#fff;margin-top:0}
.site-footer ul{list-style:none;margin:0;padding:0}.site-footer li{margin:7px 0}
.site-footer a{color:#cfeef8}
.footer-bottom{background:rgba(0,0,0,.22);text-align:center;padding:13px;font-weight:600}
.toast{position:fixed;bottom:24px;left:50%;transform:translate(-50%,80px);background:var(--ocean-dark);color:#fff;padding:13px 26px;border-radius:999px;font-weight:700;box-shadow:0 10px 30px rgba(0,0,0,.3);transition:transform .3s;z-index:100;opacity:0}
.toast.show{transform:translate(-50%,0);opacity:1}
@media(max-width:1024px){.recipe-grid{grid-template-columns:repeat(3,1fr)}.cat-grid{grid-template-columns:repeat(3,1fr)}.hero-side{display:none}.footer-grid{grid-template-columns:1fr 1fr}}
@media(max-width:760px){.recipe-grid{grid-template-columns:repeat(2,1fr)}.cat-grid{grid-template-columns:repeat(2,1fr)}
.recipe-head,.recipe-columns,.contact-grid{grid-template-columns:1fr}.brand-name{font-size:25px}.brand-en{font-size:15px}
.hero h1{font-size:30px}.search-form{order:3;flex-basis:100%}.meta-grid{grid-template-columns:repeat(2,1fr)}
.main-nav a{padding:10px 12px;font-size:15px}}
@media(max-width:460px){.recipe-grid{grid-template-columns:1fr}.logo-svg{width:56px;height:56px}}
@media print{.site-header,.site-footer,.recipe-actions,.fav-btn,.servings-box .scale-btn,.toast{display:none!important}
body{background:#fff}.panel,.meta-grid div{box-shadow:none;border:1px solid #ddd}}
"""

JS = r"""
(function(){
"use strict";
var FAV_KEY="gujarati-foodviva-favourites";
function getFavs(){try{return JSON.parse(localStorage.getItem(FAV_KEY))||[]}catch(e){return[]}}
function setFavs(f){try{localStorage.setItem(FAV_KEY,JSON.stringify(f))}catch(e){}}
var toastTimer=null;
function toast(msg){var t=document.getElementById("toast");if(!t)return;t.textContent=msg;t.classList.add("show");
  clearTimeout(toastTimer);toastTimer=setTimeout(function(){t.classList.remove("show")},2600);}
function paintFavs(){var favs=getFavs();
  document.querySelectorAll("[data-fav]").forEach(function(btn){
    var on=favs.indexOf(btn.getAttribute("data-fav"))>-1;
    btn.classList.toggle("is-fav",on);
    if(btn.classList.contains("fav-btn"))btn.textContent=on?"♥":"♡";
    if(btn.classList.contains("fav-action"))btn.textContent=on?"♥ મનપસંદમાં છે":"♡ મનપસંદમાં ઉમેરો";
  });}
document.querySelectorAll("[data-fav]").forEach(function(btn){
  btn.addEventListener("click",function(ev){ev.preventDefault();
    var slug=btn.getAttribute("data-fav"),favs=getFavs(),i=favs.indexOf(slug);
    if(i>-1){favs.splice(i,1);toast("મનપસંદમાંથી દૂર કર્યું");}else{favs.push(slug);toast("❤️ મનપસંદમાં ઉમેર્યું!");}
    setFavs(favs);paintFavs();
    if(document.getElementById("search-section")&&!document.getElementById("search-section").hidden&&window.__fvMode==="fav")showFavs();
  });});
paintFavs();

/* ---- search / favourites on home ---- */
var searchSection=document.getElementById("search-section");
function filterCards(test){
  var cards=document.querySelectorAll("#search-grid .recipe-card"),shown=0;
  cards.forEach(function(card){var ok=test(card);card.style.display=ok?"":"none";if(ok)shown++;});
  document.getElementById("no-results").hidden=shown>0;
  document.getElementById("search-count").textContent=shown+" વાનગી મળી";
  return shown;}
function openSearch(title){searchSection.hidden=false;
  document.getElementById("popular-section").style.display="none";
  document.getElementById("search-title").textContent=title;}
function doSearch(q){window.__fvMode="search";q=(q||"").trim().toLowerCase();
  openSearch("“"+q+"” માટે શોધ પરિણામો");
  filterCards(function(card){return card.getAttribute("data-search").indexOf(q)>-1;});}
function showFavs(){window.__fvMode="fav";var favs=getFavs();
  openSearch("❤️ મારી મનપસંદ વાનગીઓ");
  var shown=filterCards(function(card){return favs.indexOf(card.getAttribute("data-slug"))>-1;});
  if(shown===0)document.getElementById("no-results").textContent="હજી કોઈ મનપસંદ વાનગી નથી. કોઈ વાનગી પર ♡ દબાવો એટલે તે અહીં દેખાશે.";}
if(searchSection){
  var params=new URLSearchParams(window.location.search);
  if(params.get("fav")==="1")showFavs();
  else if(params.get("q")){document.getElementById("header-search").value=params.get("q");doSearch(params.get("q"));}
  var form=document.querySelector(".search-form");
  form.addEventListener("submit",function(ev){ev.preventDefault();
    var q=document.getElementById("header-search").value;
    if(q.trim()){doSearch(q);searchSection.scrollIntoView({behavior:"smooth"});}});
  document.getElementById("header-search").addEventListener("input",function(ev){
    if(ev.target.value.trim().length>=2)doSearch(ev.target.value);});
}

/* ---- servings scaler ---- */
var servEl=document.getElementById("servings");
if(servEl){
  var base=parseFloat(servEl.getAttribute("data-base")),current=base;
  function fmt(v){var frac={0.25:"¼",0.5:"½",0.75:"¾",0.33:"⅓",0.67:"⅔"};
    var whole=Math.floor(v),rest=Math.round((v-whole)*100)/100;
    if(frac[rest])return (whole?whole+" ":"")+frac[rest];
    return String(Math.round(v*100)/100);}
  function render(){servEl.textContent=current;
    document.querySelectorAll(".qty[data-base]").forEach(function(el){
      el.textContent=fmt(parseFloat(el.getAttribute("data-base"))*current/base);});}
  document.getElementById("serv-plus").addEventListener("click",function(){if(current<24){current++;render();}});
  document.getElementById("serv-minus").addEventListener("click",function(){if(current>1){current--;render();}});
  render();
}
var printBtn=document.getElementById("print-btn");
if(printBtn)printBtn.addEventListener("click",function(){window.print();});

/* ---- contact form ---- */
var cform=document.getElementById("contact-form");
if(cform){cform.addEventListener("submit",function(ev){ev.preventDefault();
  var name=document.getElementById("cf-name").value.trim(),
      email=document.getElementById("cf-email").value.trim(),
      subject=document.getElementById("cf-subject").value.trim(),
      message=document.getElementById("cf-message").value.trim(),ok=true;
  function err(id,msg){document.getElementById(id).textContent=msg;if(msg)ok=false;}
  err("err-name",name.length>=2?"":"કૃપા કરી તમારું નામ લખો.");
  err("err-email",/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)?"":"સાચું ઈમેઈલ સરનામું લખો.");
  err("err-subject",subject.length>=3?"":"વિષય લખો.");
  err("err-message",message.length>=10?"":"સંદેશ ઓછામાં ઓછો 10 અક્ષરનો લખો.");
  var success=document.getElementById("form-success");
  if(ok){success.hidden=false;cform.reset();toast("✅ સંદેશ મોકલાઈ ગયો!");}
  else{success.hidden=true;toast("કૃપા કરી ભૂલો સુધારો.");}
});}
document.querySelectorAll(".year").forEach(function(el){el.textContent=new Date().getFullYear();});
})();
"""

def main():
    os.makedirs(os.path.join(SITE, "recipes"), exist_ok=True)
    os.makedirs(os.path.join(SITE, "images"), exist_ok=True)
    os.makedirs(os.path.join(SITE, "source"), exist_ok=True)
    # images
    for r in RECIPES:
        src = os.path.join(IMG_SRC, r[0] + ".svg")
        dst = os.path.join(SITE, "images", r[0] + ".svg")
        if os.path.abspath(src) != os.path.abspath(dst):
            if not os.path.exists(src):
                raise SystemExit(f"Missing image: {src}")
            shutil.copyfile(src, dst)
    # source copies (data + builder) for students to edit/regenerate
    for name in ("recipes_data.py", "build.py"):
        src = os.path.join(SCRIPT_DIR, name)
        dst = os.path.join(SITE, "source", name)
        if os.path.exists(src) and os.path.abspath(src) != os.path.abspath(dst):
            shutil.copyfile(src, dst)
    with open(os.path.join(SITE, "style.css"), "w", encoding="utf-8") as f: f.write(CSS)
    with open(os.path.join(SITE, "script.js"), "w", encoding="utf-8") as f: f.write(JS)
    pages = {"index.html": home_page(), "about.html": about_page(), "contact.html": contact_page()}
    for c in CATEGORIES:
        pages[f"{c[0]}.html"] = category_page(c)
    for r in RECIPES:
        pages[os.path.join("recipes", r[0] + ".html")] = recipe_page(r)
    for rel, content in pages.items():
        with open(os.path.join(SITE, rel), "w", encoding="utf-8") as f: f.write(content)
    print(f"Generated {len(pages)} HTML pages in {SITE}")

if __name__ == "__main__":
    main()
