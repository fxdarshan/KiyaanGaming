"""Preview styles for the Kiyaan Gaming site: one site, ten looks, picked with the style bar.

Used by tools/build_preview.py. It
- turns each design mockup in art/styles/<key>.dc.html (exported from the design canvas) into a home page
  variant: its styles are scoped to that variant, its ids renamed, its pictures pointed at preview/media,
  and every placeholder link pointed at a real page or demo;
- writes preview/themes.css: the colours, fonts, buttons and cards each style gives every other page,
  plus the scoped styles of the home variants;
- gives the style bar and the small script in each page's head that applies the saved style before the
  page paints (so there is no flash of the wrong style).

The choice is kept in localStorage ('kg-style'); a link with ?style=<key> opens the site in that style.
Once a style is chosen, delete the others here, and the style bar and head script in build_preview.py.
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'art' / 'styles'

G = 'https://fonts.googleapis.com/css2?family='
THEMES = [
    dict(key='original', label='Original (navy)', font=None),
    dict(key='warm', label='1 · Warm Earth', font=G + 'Oswald:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap'),
    dict(key='neon', label='2 · Neon Glass', font=G + 'Inter:wght@400;500;600;700;800&display=swap'),
    dict(key='leaf', label='3 · Leaf & Clay', font=G + 'Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600;700&display=swap'),
    dict(key='softclay', label='4 · Soft Clay', font=G + 'Nunito:wght@500;600;700;800;900&display=swap'),
    dict(key='ultraviolet', label='5 · Ultraviolet', font=G + 'Outfit:wght@400;500;600;700;800&display=swap'),
    dict(key='paper', label='6 · Paper Landscape', font=G + 'Fraunces:opsz,wght@9..144,500;9..144,600&family=Inter:wght@400;500;600;700&display=swap'),
    dict(key='dream', label='7 · Dreamscape', font=G + 'Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Caveat:wght@600&display=swap'),
    dict(key='peach', label='8 · Peach & Steel', font=G + 'Bebas+Neue&family=Raleway:wght@500;600;700&display=swap'),
    dict(key='lavender', label='9 · Lavender Clay', font=G + 'Nunito:wght@500;600;700;800;900&display=swap'),
]
KEYS = [t['key'] for t in THEMES]

# Picture uploads on the design canvas -> files on the site (paths under preview/).
BLOBS = {
    'c269d1557c41b5dbe816d6ff1901cb8f': 'media/brand/kiyaan-gaming-logo-320.webp',
    '021f71202dfc7553454f282b33cdf747': 'media/home/pig.webp',
    '9f2d3dd54c3d9793219ae8b86aeceab9': 'media/home/outlaw.webp',
    '5f39bc9c154bf0622af965e060b15f3a': 'media/home/santa.webp',
    'b63eb588ebc51344c9bfdb836b4852c0': 'media/home/pharaoh.webp',
    'cd5ffb4df2eff9a805b4bcf2ff3d07a6': 'media/home/lgt-keyart.webp',
    '1020248900b39d481b9b430456faa89b': 'media/lost-gold-train/screen-free-spins.webp',
    '46c6adfd5370a6caf21c26dabd779f75': 'media/new-year-crackers/screen-base.webp',
    '0cbd4e1d7a736bf2a294a3030bae7c09': 'media/x-mas-dolls/screen-free-spins.webp',
    '52987c59a727ac5871a45cc47664e631': 'media/3-riches-pharaohs/screen-base.webp',
    'd95d25edf2916a231fb4a4871102d418': 'media/new-year-crackers/tile.webp',
    'df9d528b1a64b3a7af2baccbd60e217d': 'media/lost-gold-train/tile.webp',
    '16b09a85b73f4390ed5675054703da94': 'media/x-mas-dolls/tile.webp',
    '346e0dcd0e8899b4c60bdf8215c50b22': 'media/3-riches-pharaohs/tile.webp',
}

# Game names as they appear in the mockups -> game page slug. Longest names first.
GAME_NAMES = [('3 Riches Pharaohs', '3-riches-pharaohs'), ('The Lost Gold Train', 'lost-gold-train'),
              ('New Year Crackers', 'new-year-crackers'), ('Lost Gold Train', 'lost-gold-train'),
              ('X-mas Dolls', 'x-mas-dolls'), ('Gold Train', 'lost-gold-train'), ('Pharaohs', '3-riches-pharaohs'),
              ('Fortune Pig', 'new-year-crackers'), ('Outlaw', 'lost-gold-train'), ('Santa doll', 'x-mas-dolls'),
              ('Crackers', 'new-year-crackers')]
DEMOS = {'new-year-crackers', 'lost-gold-train', 'x-mas-dolls'}


def find_game(text):
    best = None
    for name, slug in GAME_NAMES:
        i = text.rfind(name)
        if i >= 0 and (best is None or i > best[0]):
            best = (i, slug)
    return best[1] if best else None


def link_for(tag, inner, before):
    """Where a placeholder link in a mockup should go, from its words (and, for Play demo, the nearest game)."""
    words = re.sub(r'<[^>]+>', ' ', inner)
    attrs = ' '.join(re.findall(r'(?:aria-label|alt)="([^"]*)"', tag + inner))
    text = f'{words} {attrs}'
    low = ' '.join(text.lower().split())
    game = find_game(text)
    if re.search(r'\bplay\b(?: [a-z0-9-]+){0,5} demo\b', low) and 'playable demos' not in low:
        slug = game or find_game(re.sub(r'<[^>]+>', ' ', before[-2500:])) or 'new-year-crackers'
        return f'games/{slug}.html#demo' if slug in DEMOS else f'games/{slug}.html'
    if game:
        return f'games/{game}.html'
    for keys, href in ((('enquire', 'contact', 'get in touch', 'interested'), 'contact.html'),
                       (('studio',), 'studio.html'), (('privacy',), 'privacy.html'),
                       (('games', 'see all', 'view all', 'details', 'playable demos', 'release'), 'games.html'),
                       (('home', 'kiyaan gaming'), 'index.html')):
        if any(k in low for k in keys):
            return href
    return 'games.html'


def scope_css(css, key):
    """Prefix every rule of a mockup's <style> with its variant, so the ten looks cannot clash."""
    out = []
    pre = f'.home-variant[data-home="{key}"]'
    for sel, body in re.findall(r'([^{}]+)\{([^{}]*)\}', css):
        sel = sel.strip()
        if sel == 'body':
            continue
        sels = ', '.join(f'{pre} {s.strip()}' for s in sel.split(','))
        out.append(f'{sels}{{{body}}}')
    return '\n'.join(out)



# Fixes on top of the mockups, mostly for phones (the mockups were drawn at desktop width).
# '&' stands for the variant. !important beats the mockups' inline styles.
FIXES = {
    'warm': """
.site-footer p,.site-footer .footer-nav a{color:inherit}
@media (max-width: 760px){
& img[alt^="The Fortune Pig"]{position:relative !important;right:auto !important;display:block;height:300px !important;margin:-30px auto 0}
& h1{font-size:64px !important}
& .swatch{flex-wrap:wrap;padding:22px !important}
& .swatch div[style*="repeat(3"]{grid-template-columns:1fr 1fr !important}
& .swatch img{width:72px !important;height:96px !important}
& .swatch div[style*="font-size: 34px"]{font-size:26px !important}
}""",
    'neon': """
@media (max-width: 760px){
& section[id$="games"]{padding-left:0 !important}
& .slab{transform:none !important}
& .glass[style*="margin-left"]{margin-left:0 !important}
}""",
    'dream': """
& h1 .lav{filter:drop-shadow(0 3px 10px rgba(40,10,80,.6))}
@media (max-width: 760px){
& .cube, & span[style*="Caveat"], & img[alt^="The Fortune Pig"]{display:none !important}
}""",
    'peach': """
@media (max-width: 760px){
& .ps-block{height:auto !important;padding:104px 24px 96px;display:flex;flex-direction:column;gap:18px}
& .ps-text{position:static !important;left:auto !important;right:auto !important;align-items:flex-start !important;text-align:left !important}
& .ps-text h1, & .ps-text h2{font-size:64px !important}
& .ps-art{position:static !important;height:240px !important;align-self:center}
& .ps-card{height:auto !important;min-height:260px;padding:28px 28px 110px}
& .ps-card-title{position:static !important;display:block;font-size:56px !important}
& .ps-card-art{height:150px !important;width:auto !important;right:12px !important;opacity:.95}
}""",
    'softclay': "@media (max-width: 760px){& aside{order:2}}",
    'lavender': "@media (max-width: 760px){& aside{order:2}}",
    'paper': "@media (max-width: 760px){& aside{order:2}}",
}


NEON_GAMES = [
    ('New Year Crackers', 'Chinese New Year · 5 × 3, 10 lines', 'new-year-crackers', '#4C8DFF', True),
    ('The Lost Gold Train', 'Wild West · 5 × 3, 10 lines', 'lost-gold-train', '#FF9A3C', True),
    ('X-mas Dolls', 'Christmas · 5 × 3, 17 lines', 'x-mas-dolls', '#FF4FC8', True),
    ('3 Riches Pharaohs', 'Ancient Egypt · 4 jackpots', '3-riches-pharaohs', '#8E6BFF', False),
]
NEON_CSS = """
.ng-tab{position:relative;font:inherit;font-weight:600;font-size:16px;color:#FFFFFF;cursor:pointer;padding:12px 22px;border-radius:999px;background:rgba(255,255,255,0.08);border:1px solid rgba(255,255,255,0.28)}
.ng-tab[aria-pressed="true"]{background:rgba(20,22,28,0.55);border-color:rgba(255,255,255,0.4);box-shadow:inset 0 1px 0 rgba(255,255,255,0.25)}
.ng-tab .ng-bar{display:none;position:absolute;left:18px;right:18px;bottom:6px;height:3px;border-radius:3px;background:linear-gradient(90deg,#B06BFF,#FF9A3C)}
.ng-tab[aria-pressed="true"] .ng-bar{display:block}
.ng-row[hidden]{display:none !important}
"""


def neon_static(html):
    """Neon Glass's tabs and game rows were canvas templates: write them out as plain HTML (site.js filters)."""
    tabs = ''.join(
        f'<button type="button" class="ng-tab" data-tab="{k}" aria-pressed="{"true" if k == "all" else "false"}">{label}'
        f'<span aria-hidden="true" class="ng-bar"></span></button>'
        for k, label in (('all', 'All'), ('live', 'Playable'), ('dev', 'In development')))
    rows = ''.join(
        f'<a class="ng-row" data-live="{"yes" if live else "no"}" href="games/{slug}.html" style="display: flex; align-items: center; gap: 18px; padding: 16px 4px; border-bottom: 1px solid rgba(255,255,255,0.14); text-decoration: none">'
        f'<span style="position: relative; flex: none; width: 58px; height: 58px; border-radius: 16px; overflow: hidden; border: 2px solid {ring}; box-shadow: 0 6px 14px rgba(0,0,0,0.35), 0 0 16px {ring}66">'
        f'<img src="media/{slug}/tile.webp" alt="" style="width: 100%; height: 100%; object-fit: cover; object-position: top">'
        f'<span aria-hidden="true" style="position: absolute; inset: 0; background: linear-gradient(180deg, rgba(255,255,255,0.45), rgba(255,255,255,0) 45%)"></span></span>'
        f'<span style="flex: 1; min-width: 0; display: flex; flex-direction: column; gap: 4px"><span style="font-weight: 700; font-size: 18px">{name}</span>'
        f'<span style="font-size: 14px; color: #D2D5DC">{info}</span></span>'
        f'<span role="img" aria-label="{"Playable demo" if live else "In development"}" style="flex: none; width: 18px; height: 18px; border-radius: 50%; '
        + ('background: #2BD46B; box-shadow: 0 0 0 4px rgba(43,212,107,0.22), 0 0 14px #2BD46B' if live else 'border: 2px solid rgba(255,255,255,0.4)')
        + '"></span></a>'
        for name, info, slug, ring, live in NEON_GAMES)
    html = re.sub(r'<sc-for list="\{\{ tabs \}\}".*?</sc-for>', tabs, html, flags=re.S)
    html = re.sub(r'<sc-for list="\{\{ games \}\}".*?</sc-for>', rows, html, flags=re.S)
    html = html.replace('role="tablist" aria-label="Filter games"', 'role="group" aria-label="Filter games"')
    assert '{{' not in html and '<sc-' not in html, 'template left in neon'
    return html


def convert(key):
    src = (SRC / f'{key}.dc.html').read_text(encoding='utf-8')
    css = re.search(r'<helmet>.*?<style>(.*?)</style>', src, re.S).group(1)
    body = re.search(r'</helmet>(.*)</x-dc>', src, re.S).group(1).strip()
    if key == 'neon':
        body = neon_static(body)
        css += NEON_CSS
    # Pictures.
    body = re.sub(r'/_blob/([0-9a-f]{32})', lambda m: BLOBS[m.group(1)], body)
    assert '/_blob/' not in body, key
    body = re.sub(r'<img (?![^>]*loading=)', '<img loading="lazy" decoding="async" ', body)
    # Ids, so the variants never clash with each other or the page.
    for i in sorted(set(re.findall(r'\bid="([^"]+)"', body)), key=len, reverse=True):
        body = body.replace(f'id="{i}"', f'id="{key}-{i}"').replace(f'url(#{i})', f'url(#{key}-{i})')
    # Links: every placeholder link gets a real page, found from its words.
    out, pos = [], 0
    for m in re.finditer(r'<a\b([^>]*)>(.*?)</a>', body, re.S):
        tag, inner = m.group(1), m.group(2)
        href = re.search(r'href="([^"]*)"', tag).group(1)
        if href.startswith('#') or href == '':
            tag = tag.replace(f'href="{href}"', f'href="{link_for(tag, inner, body[:m.start()])}"')
        out.append(body[pos:m.start()] + f'<a{tag}>{inner}</a>')
        pos = m.end()
    body = ''.join(out) + body[pos:]
    return body, scope_css(css, key)


def head_script(root):
    fonts = {t['key']: t['font'] for t in THEMES if t['font']}
    return ('<script>(function(){var K=' + json.dumps(KEYS) + ',F=' + json.dumps(fonts) + ',t;'
            'try{var q=new URLSearchParams(location.search).get("style");'
            'if(q&&K.indexOf(q)>-1){localStorage.setItem("kg-style",q);t=q}else{t=localStorage.getItem("kg-style")}}catch(e){}'
            'if(K.indexOf(t)<0)t="original";document.documentElement.setAttribute("data-theme",t);'
            'window.KG_FONTS=F;if(F[t]){var l=document.createElement("link");l.rel="stylesheet";l.id="theme-font";l.href=F[t];'
            'document.head.appendChild(l)}})();</script>\n'
            f'<link rel="stylesheet" href="{root}themes.css">')


def style_bar():
    opts = ''.join(f'<option value="{t["key"]}">{t["label"]}</option>' for t in THEMES)
    arrow = '<svg aria-hidden="true" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="{}"/></svg>'
    return (f'<div class="style-bar" role="region" aria-label="Preview style">'
            f'<span class="sb-label">Preview style</span>'
            f'<button type="button" class="sb-step" data-step="-1" aria-label="Previous style">{arrow.format("M15 6l-6 6 6 6")}</button>'
            f'<label class="sb-pick"><span class="sr-only">Style</span><select class="sb-select">{opts}</select></label>'
            f'<button type="button" class="sb-step" data-step="1" aria-label="Next style">{arrow.format("M9 6l6 6-6 6")}</button>'
            f'</div>')


def home_variants():
    """HTML of the nine home variants (shown one at a time by themes.css), and their scoped CSS."""
    html, css = [], []
    for t in THEMES[1:]:
        body, scoped = convert(t['key'])
        html.append(f'<div class="home-variant" data-home="{t["key"]}">\n{body}\n</div>')
        fix = FIXES.get(t['key'], '').replace('&', f'.home-variant[data-home="{t["key"]}"]')
        css.append(f'/* {t["label"]} home */\n{scoped}\n{fix}')
    return '\n'.join(html), '\n'.join(css)


# Each style for the rest of the site: colours and fonts (the stylesheet's tokens) and a few component rules.
TOKENS = {
    'warm': dict(bg='#F2E6D6', surface='#FBF6EE', surface2='#EFE3D0', line='#E0D2BC', line2='#D5C4AA', line3='#BFAE93', text='#0F3D3A', text2='#2F5652', muted='#4E6B67', accent='#0B6466', accent_hover='#0F7476', on_accent='#F2E6D6', head="Oswald, 'Arial Narrow', sans-serif", body='Inter, system-ui, sans-serif'),
    'neon': dict(bg='#0C0D11', surface='#17191F', surface2='#1F2229', line='#2C3038', line2='#3A3F49', line3='#555B67', text='#F3F4F7', text2='#C9CCD4', muted='#A7ABB6', accent='#FF8A73', accent_hover='#FFA898', on_accent='#FFFFFF', head='Inter, system-ui, sans-serif', body='Inter, system-ui, sans-serif'),
    'leaf': dict(bg='#4E7A56', surface='#2F6B5A', surface2='#24574D', line='#3F7A66', line2='#5A8D78', line3='#79A893', text='#F4E6D2', text2='#DCE8DF', muted='#CFE0D8', accent='#F2D2AE', accent_hover='#FFE6C8', on_accent='#3A2416', head='Fraunces, Georgia, serif', body='Inter, system-ui, sans-serif'),
    'softclay': dict(bg='#AEBCCB', surface='#D5DFE9', surface2='#DCE5EE', line='#C1CEDA', line2='#B3C2D1', line3='#8FA2B5', text='#1F3042', text2='#2F4558', muted='#3C5066', accent='#164A4E', accent_hover='#0E3A3D', on_accent='#FFFFFF', head='Nunito, system-ui, sans-serif', body='Nunito, system-ui, sans-serif'),
    'ultraviolet': dict(bg='#2B1A5E', surface='#3E2690', surface2='#2C1B70', line='#5A3FB0', line2='#6E52C2', line3='#8E74D6', text='#F5F0FF', text2='#E6DDFA', muted='#D8CCF2', accent='#F2C6FF', accent_hover='#FFFFFF', on_accent='#FFFFFF', head='Outfit, system-ui, sans-serif', body='Outfit, system-ui, sans-serif'),
    'paper': dict(bg='#F3E6D3', surface='#FBF7F0', surface2='#F7F1E7', line='#EADFCF', line2='#DCCDB8', line3='#BFAE93', text='#22403C', text2='#3E5A55', muted='#5D716D', accent='#1E4D4A', accent_hover='#2A6A65', on_accent='#FFFFFF', head='Fraunces, Georgia, serif', body='Inter, system-ui, sans-serif'),
    'dream': dict(bg='#1A1230', surface='#2A1F47', surface2='#34285A', line='#463A6C', line2='#584B80', line3='#7465A0', text='#F6F1FF', text2='#D9CDEE', muted='#CDBBEB', accent='#D3B2FF', accent_hover='#E9D6FF', on_accent='#1F1440', head="'Plus Jakarta Sans', system-ui, sans-serif", body="'Plus Jakarta Sans', system-ui, sans-serif"),
    'peach': dict(bg='#EADFC8', surface='#F3EBDA', surface2='#E3D6BA', line='#D3C3A3', line2='#3F5A62', line3='#3F5A62', text='#3F5A62', text2='#2B3E44', muted='#4D6066', accent='#9E4A33', accent_hover='#7E3826', on_accent='#EADFC8', head="'Bebas Neue', Impact, sans-serif", body='Raleway, system-ui, sans-serif'),
    'lavender': dict(bg='#CBBDEB', surface='#FFF9F6', surface2='#F6EDEE', line='#E8DDF0', line2='#D9CBEF', line3='#B7A6E0', text='#2E2A4F', text2='#4A4570', muted='#5A5078', accent='#6A4FD0', accent_hover='#5A3FC0', on_accent='#FFFFFF', head='Nunito, system-ui, sans-serif', body='Nunito, system-ui, sans-serif'),
}

EXTRA = {
    'warm': """
.site-header{background:#0B6466;border-bottom:0;color:#F2E6D6}
.nav a{font-family:var(--font-head);text-transform:uppercase;letter-spacing:.06em;font-size:17px}
.nav a:hover,.nav a[aria-current="page"]{color:#DFAF34}
h1,h2{text-transform:uppercase;letter-spacing:0}
.page-head{background:#0B6466;color:#F2E6D6;max-width:none;padding:56px max(24px,calc(50% - 576px))}
.page-head h1{color:#DFAF34;font-size:clamp(56px,7vw,96px);line-height:.92}
.page-head .lede{color:#F2E6D6}
.btn{background:#DFAF34;color:#0F3D3A;border-radius:999px;font-family:var(--font-head);text-transform:uppercase;letter-spacing:.06em;font-size:18px}
.btn:hover{background:#F4B13B}
.game-card{border-radius:22px;overflow:hidden;box-shadow:0 14px 28px rgba(40,30,20,.18)}
.site-footer{background:#0F3D3A;color:#C9D8D2;border-top:0}
""",
    'neon': """
body{background-color:var(--bg);background:radial-gradient(900px 500px at 0% 30%,rgba(255,61,127,.16),transparent 70%),radial-gradient(800px 600px at 100% 10%,rgba(90,60,180,.22),transparent 70%),#0C0D11}
.site-header{background:rgba(255,255,255,.04);border-bottom:1px solid rgba(255,255,255,.1)}
.btn{background:radial-gradient(120% 140% at 50% 0%,#E8664F,#C9301C 70%);color:#FFFFFF;border-radius:999px;box-shadow:inset 0 2px 0 rgba(255,255,255,.4),0 5px 0 #8E2414,0 10px 24px rgba(255,80,50,.45)}
.btn:hover{background:radial-gradient(120% 140% at 50% 0%,#F07A64,#D33A25 70%)}
.game-card,.demo-panel,.cta-box,.contact-grid aside{border-radius:22px;background:linear-gradient(165deg,rgba(190,196,206,.12),rgba(120,126,138,.06));border:1px solid rgba(255,255,255,.18)}
.game-card{overflow:hidden}
""",
    'leaf': """
.site-footer p,.site-footer .footer-nav a{color:inherit}
.site-footer{color:#CFE0D8}
.site-header{background:#2F6B5A;border-bottom:0}
.btn{background:linear-gradient(180deg,#F2D2AE,#DDB088);color:#3A2416;border-radius:999px;box-shadow:0 8px 16px rgba(0,0,0,.25),inset 0 1px 0 rgba(255,255,255,.6)}
.btn:hover{background:linear-gradient(180deg,#F7DDBE,#E4BC96)}
.game-card{border-radius:24px;overflow:hidden;box-shadow:0 18px 30px rgba(0,0,0,.22)}
.site-footer{background:#1F4A35;border-top:0}
""",
    'softclay': """
.site-footer p,.site-footer .footer-nav a{color:inherit}
body{background-color:var(--bg);background:linear-gradient(160deg,#B4C2D0,#93A6BA)}
.site-header{background:linear-gradient(180deg,#344D68,#2A4058);border-bottom:0;color:#EEF3F8;box-shadow:0 10px 24px rgba(30,48,66,.25)}
.nav a:hover,.nav a[aria-current="page"]{color:#9FE0E2}
.btn{background:linear-gradient(180deg,#4E9CA2,#2F7178);color:#FFFFFF;border-radius:999px;box-shadow:inset 0 2px 0 rgba(255,255,255,.45),inset 0 -3px 0 rgba(0,40,45,.25),0 8px 16px rgba(30,70,80,.35)}
.game-card,.demo-panel,.cta-box,.contact-grid aside,.field input,.field select,.field textarea{border-radius:22px;box-shadow:inset 0 2px 0 rgba(255,255,255,.7),inset 0 -4px 8px rgba(30,50,70,.14),0 10px 20px rgba(30,48,66,.24)}
.game-card{overflow:hidden}
.site-footer{background:#2A4058;color:#D3DEE8;border-top:0}
""",
    'ultraviolet': """
.site-footer p,.site-footer .footer-nav a{color:inherit}
.site-footer{color:#E6DDFA}
body{background-color:var(--bg);background:linear-gradient(135deg,#4B2BB8 0%,#7A2FB8 28%,#3A2A9C 55%,#1F3F9E 75%,#139CA0 100%)}
.site-header{background:linear-gradient(155deg,#6B40C2,#2C1B70);border-bottom:0;box-shadow:0 8px 0 #1B103F,0 24px 40px rgba(10,2,38,.5)}
.btn{background:linear-gradient(90deg,#B23FB8,#6A3FD0);color:#FFFFFF;border-radius:999px;box-shadow:inset 0 1px 0 rgba(255,255,255,.35),0 4px 0 rgba(0,0,0,.38),0 10px 16px rgba(10,2,38,.4)}
.game-card,.demo-panel,.cta-box,.contact-grid aside{border-radius:24px;background:linear-gradient(155deg,#6B40C2,#2C1B70);box-shadow:inset 0 1px 0 rgba(255,255,255,.35),6px 6px 0 #1F1248,24px 30px 44px rgba(10,2,38,.5)}
.game-card{overflow:hidden}
.site-footer{background:rgba(20,10,60,.55);border-top:0}
""",
    'paper': """
.site-footer p,.site-footer .footer-nav a{color:inherit}
body{background-color:var(--bg);background:linear-gradient(180deg,#F3A77C 0,#F8D2A6 260px,#F3E6D3 520px)}
.site-header{background:#1E4D4A;border-bottom:0;color:#EAF1EE}
.nav a:hover,.nav a[aria-current="page"]{color:#FBE29C}
.btn{background:#1E4D4A;color:#FFFFFF;border-radius:999px}
.btn:hover{background:#2A6A65}
.game-card,.demo-panel,.cta-box,.contact-grid aside{border-radius:18px;background:#FBF7F0;border:1px solid #EADFCF;box-shadow:0 18px 36px rgba(60,40,30,.16)}
.game-card{overflow:hidden}
.site-footer{background:#1E4D4A;color:#D6E4DF;border-top:0}
""",
    'dream': """
body{background-color:var(--bg);background:radial-gradient(900px 600px at 80% 0%,#5B3FA8,transparent 70%),linear-gradient(180deg,#24173F,#150F2A 60%,#1C1236)}
.site-header{background:rgba(255,255,255,.06);border-bottom:1px solid rgba(255,255,255,.16)}
.btn{background:#FFFFFF;color:#1F1440;border-radius:999px;box-shadow:0 10px 24px rgba(10,4,40,.35)}
.btn:hover{background:#EDE3FF}
.game-card,.demo-panel,.cta-box,.contact-grid aside{border-radius:22px;background:linear-gradient(160deg,rgba(255,255,255,.14),rgba(255,255,255,.04));border:1px solid rgba(255,255,255,.22);box-shadow:0 20px 40px rgba(8,2,30,.45)}
.game-card{overflow:hidden}
""",
    'peach': """
h1,h2{font-weight:400;letter-spacing:.01em}
.page-head h1{font-size:clamp(64px,8vw,110px);line-height:.9}
.site-header{border-bottom:1.5px solid #3F5A62}
.btn{background:#3F5A62;color:#EADFC8;border-radius:999px}
.btn:hover{background:#2B3E44}
.game-card,.demo-panel,.cta-box,.contact-grid aside{border-radius:28px;border:1.5px solid #3F5A62;background:#F3EBDA}
.game-card{overflow:hidden}
.site-footer{border-top:1.5px solid #3F5A62}
""",
    'lavender': """
.site-footer p,.site-footer .footer-nav a{color:inherit}
body{background-color:var(--bg);background:linear-gradient(160deg,#D8CCF2,#C0AEE8)}
.site-header{background:linear-gradient(180deg,#A897EC,#8C77DD);border-bottom:0;color:#FFFFFF;box-shadow:0 10px 24px rgba(110,80,150,.25)}
.nav a:hover,.nav a[aria-current="page"]{color:#FFF1A8}
.btn{background:linear-gradient(180deg,#9F86F2,#7457D6);color:#FFFFFF;border-radius:999px;box-shadow:inset 0 2px 0 rgba(255,255,255,.45),inset 0 -3px 0 rgba(50,20,120,.25),0 8px 16px rgba(100,70,200,.35)}
.game-card,.demo-panel,.cta-box,.contact-grid aside,.field input,.field select,.field textarea{border-radius:22px;box-shadow:inset 0 2px 0 rgba(255,255,255,.8),inset 0 -4px 8px rgba(110,80,150,.12),0 10px 20px rgba(110,80,150,.2)}
.game-card{overflow:hidden}
.site-footer{background:#8C77DD;color:#FFFFFF;border-top:0}
""",
}

BASE_CSS = """/* Generated by tools/style_themes.py: the preview styles. Do not edit by hand. */

/* Style bar: the same in every style */
.style-bar{position:relative;z-index:50;display:flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:8px;padding:8px 16px;background:#0A0A0C;color:#F2F2F4;font:600 14px/1.2 Inter,system-ui,sans-serif;letter-spacing:0;text-transform:none}
.style-bar .sb-label{opacity:.8;margin-right:4px}
.style-bar .sb-step{width:36px;height:36px;display:inline-grid;place-items:center;border-radius:50%;border:1px solid #3A3A40;background:#1C1C21;color:#FFFFFF;cursor:pointer}
.style-bar .sb-step:hover{background:#2A2A31}
.style-bar .sb-select{height:36px;min-width:200px;border-radius:999px;border:1px solid #3A3A40;background:#1C1C21;color:#FFFFFF;font:inherit;padding:0 14px;cursor:pointer}
.style-bar button:focus-visible,.style-bar select:focus-visible{outline:2px solid #8FBBFF;outline-offset:2px}
@media (max-width: 520px){.style-bar{flex-wrap:nowrap;gap:6px;padding:8px 10px}.style-bar .sb-label{display:none}.style-bar .sb-select{min-width:0;width:100%;max-width:220px}}
.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}

/* Home: the original home, or one of the nine variants */
.home-variant{display:none}
html:not([data-theme="original"]) body.home .home-original,
html:not([data-theme="original"]) body.home > .site-header,
html:not([data-theme="original"]) body.home > .site-footer{display:none}
"""


def theme_block(key, tk):
    return (f'html[data-theme="{key}"]{{--bg:{tk["bg"]};--surface:{tk["surface"]};--surface-2:{tk["surface2"]};'
            f'--line:{tk["line"]};--line-2:{tk["line2"]};--line-3:{tk["line3"]};--text:{tk["text"]};--text-2:{tk["text2"]};'
            f'--muted:{tk["muted"]};--accent:{tk["accent"]};--accent-hover:{tk["accent_hover"]};--on-accent:{tk["on_accent"]};'
            f'--font-head:{tk["head"]};--font-body:{tk["body"]}}}\n'
            f'html[data-theme="{key}"] .home-variant[data-home="{key}"]{{display:block}}\n'
            + '\n'.join(', '.join(f'html[data-theme="{key}"] {s.strip()}' for s in sel.split(',')) + '{' + body + '}'
                        for sel, body in re.findall(r'([^{}]+)\{([^{}]*)\}', EXTRA[key])))


def themes_css(variant_css):
    blocks = [BASE_CSS] + [f'/* {t["label"]} */\n' + theme_block(t['key'], TOKENS[t['key']]) for t in THEMES[1:]]
    return '\n\n'.join(blocks) + '\n\n/* Home variants (each scoped to its own style) */\n' + variant_css + '\n'
