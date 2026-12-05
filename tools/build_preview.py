"""Build the draft preview site into preview/.

Run from the repository root:  python3 tools/build_preview.py
Edit GAMES below to change the games; styles live in preview/styles.css.
"""
import hashlib
import re
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'preview'
EMAIL = 'info@kiyaangaming.com'

# The first game in the list is featured on the home page banner.
# Image paths are relative to preview/media/. Games marked 'placeholder' are stand-ins.
NYC = 'new-year-crackers/'
RP = '3-riches-pharaohs/'
LGT = 'lost-gold-train/'
XD = 'x-mas-dolls/'
GAMES = [
    {'slug': 'new-year-crackers', 'title': 'New Year Crackers',
     'thumb': NYC + 'tile.webp',
     # Key art with the game title and headline drawn in (made on the design canvas).
     'banner_art': {'src': NYC + 'banner-title.webp', 'small': NYC + 'banner-title-1200.webp',
                    'alt': 'New Year Crackers. Booming Wins. Year of the Pig.'},
     # Playable demo made by tools/make_demo.py from the 01_New_Year_Crackers prototype (book-style rules).
     'status': 'Playable demo', 'demo': 'demos/new-year-crackers/index.html',
     'demo_poster': NYC + 'demo-poster.webp', 'placeholder': False,
     'tagline': 'Golden pigs, lion dancers and lucky lanterns in a Chinese New Year slot. The Firecracker is '
                'wild and scatter, and in free spins one symbol expands to fill whole reels.',
     'facts': [('Type', 'Video slot'), ('Theme', 'Chinese New Year'),
               ('Layout', '5 reels, 3 rows, 10 lines'),
               ('Features', 'Firecracker wild and scatter, 10 free spins with an expanding symbol, retriggers'),
               ('Availability', 'Licensing or acquisition')],
     'screens': [(NYC + 'screen-base.webp', 'New Year Crackers base game'),
                 (NYC + 'screen-free-spins.webp', 'New Year Crackers free spins')],
     'symbols': [(NYC + 'symbol-pig.webp', 'Fortune pig'), (NYC + 'symbol-lion.webp', 'Lion dance mask'),
                 (NYC + 'symbol-drum.webp', 'Drum'), (NYC + 'symbol-lantern.webp', 'Lantern'),
                 (NYC + 'symbol-ingot.webp', 'Gold ingot'), (NYC + 'symbol-coins.webp', 'Lucky coins'),
                 (NYC + 'symbol-scatter.webp', 'Firecracker wild and scatter')]},
    # Art exported by tools/export_3_riches_pharaohs.py.
    {'slug': '3-riches-pharaohs', 'title': '3 Riches Pharaohs', 'thumb': RP + 'tile.webp',
     'banner_art': {'src': RP + 'banner-title.webp', 'small': RP + 'banner-title-1200.webp',
                    'alt': '3 Riches Pharaohs. Three Pharaohs. Four Jackpots.'},
     'status': 'In development', 'demo': False, 'placeholder': False,
     'tagline': 'Three pharaohs stand over the reels, each with its own power: Expand, Multi and Collect. '
                'Gold coins feed a bonus round with four jackpots.',
     'facts': [('Type', 'Video slot'), ('Theme', 'Ancient Egypt'), ('Layout', '5 reels, 3 rows'),
               ('Features', 'Expand, Multi and Collect pharaohs, coin bonus round, '
                            'Grand, Major, Minor and Mini jackpots'),
               ('Availability', 'Licensing or acquisition')],
     'screens': [(RP + 'screen-base.webp', '3 Riches Pharaohs base game'),
                 (RP + 'screen-bonus.webp', '3 Riches Pharaohs bonus round')],
     'symbols': [(f'{RP}symbol-{n}.webp', l) for n, l in (
         ('wild', 'Queen wild'), ('horus', 'Horus mask'), ('anubis', 'Anubis mask'), ('bastet', 'Bastet mask'),
         ('cobra', 'Cobra mask'), ('expand', 'Expand pharaoh'), ('multi', 'Multi pharaoh'),
         ('collect', 'Collect pharaoh'))]},
    # Art exported by tools/export_lost_gold_train.py from the playable prototype.
    # Playable demo made by tools/make_lost_gold_train_demo.py into preview/demos/lost-gold-train/.
    {'slug': 'lost-gold-train', 'title': 'The Lost Gold Train', 'thumb': LGT + 'tile.webp',
     'banner_art': {'src': LGT + 'banner-title.webp', 'small': LGT + 'banner-title-1200.webp',
                    'alt': 'The Lost Gold Train. All Aboard. Rob the Gold Train.'},
     'status': 'Playable demo', 'demo': 'demos/lost-gold-train/index.html',
     'demo_poster': LGT + 'demo-poster.webp', 'placeholder': False,
     'tagline': 'A Wild West hold-up on a gold train. Power Dynamite wilds carry multipliers up to ×10, '
                'and in free spins one symbol expands to fill whole reels.',
     'facts': [('Type', 'Video slot'), ('Theme', 'Wild West'), ('Layout', '5 reels, 3 rows, 10 lines'),
               ('Features', 'Power Dynamite wilds (×2 to ×10), 10 free spins with an expanding symbol, '
                            'feature buy'),
               ('Availability', 'Licensing or acquisition')],
     'screens': [(LGT + 'screen-base.webp', 'The Lost Gold Train base game'),
                 (LGT + 'screen-free-spins.webp', 'The Lost Gold Train free spins, the Outlaw expanded')],
     'symbols': [(f'{LGT}symbol-{n}.webp', l) for n, l in (
         ('outlaw', 'The Outlaw'), ('train', 'Steam train'), ('gold', 'Gold bars'), ('star', "Sheriff's star"),
         ('wanted', 'Wanted poster'), ('wild', 'Wild'), ('scatter', 'Scatter'), ('power', 'Power Dynamite'))]},
    # Playable demo made by tools/make_demo.py; art exported by tools/export_x_mas_dolls.py.
    {'slug': 'x-mas-dolls', 'title': 'X-mas Dolls', 'thumb': XD + 'tile.webp',
     'banner_art': {'src': XD + 'banner-title.webp', 'small': XD + 'banner-title-1200.webp',
                    'alt': 'X-mas Dolls. Festive Wins. Dolls That Upgrade.'},
     'status': 'Playable demo', 'demo': 'demos/x-mas-dolls/index.html',
     'demo_poster': XD + 'demo-poster.webp', 'placeholder': False,
     'tagline': 'Christmas nesting dolls whose winning symbols upgrade into bigger wins. A Wild doll on the '
                'middle reel can wake one of three reindeer features, including free spins with a Wild on every spin.',
     'facts': [('Type', 'Video slot'), ('Theme', 'Christmas'), ('Layout', '5 reels, 3 rows, 17 lines'),
               ('Features', 'Winning symbol upgrades, Wild on the middle reel with three reindeer features, '
                            '7 free spins with a Wild on every spin'),
               ('Availability', 'Licensing or acquisition')],
     'screens': [(XD + 'screen-base.webp', 'X-mas Dolls base game'),
                 (XD + 'screen-free-spins.webp', 'X-mas Dolls free spins')],
     'symbols': [(f'{XD}symbol-{n}.webp', l) for n, l in (
         ('santa', 'Santa'), ('mrs-claus', 'Mrs Claus'), ('elf', 'Elf'), ('nutcracker', 'Nutcracker'),
         ('snowman', 'Snowman'), ('wild', 'Wild doll'), ('reindeer', 'Reindeer feature'), ('angel', 'Angel doll'))]},
    # Made-up games that reuse New Year Crackers art, to show the lobby layout. Replace with real games.
    {'slug': 'lion-dance-fortune', 'title': 'Lion Dance Fortune', 'thumb': 'lion-dance-fortune/tile.webp',
     'status': 'Concept', 'demo': False, 'placeholder': True},
    {'slug': 'thunder-drums', 'title': 'Thunder Drums', 'thumb': 'thunder-drums/tile.webp',
     'status': 'Concept', 'demo': False, 'placeholder': True},
    {'slug': 'golden-ingots', 'title': 'Golden Ingots', 'thumb': 'golden-ingots/tile.webp',
     'status': 'Concept', 'demo': False, 'placeholder': True},
    {'slug': 'lucky-coins', 'title': 'Lucky Coins', 'thumb': 'lucky-coins/tile.webp',
     'status': 'Concept', 'demo': False, 'placeholder': True},
]
TAGLINE = '[One line on the theme and the main feature of this game.]'
DEFAULT_FACTS = [('Type', 'Video slot'), ('Layout', '[Reels and rows]'),
                 ('Main feature', '[Feature name]'), ('Availability', 'Licensing or acquisition')]


def demo_mb(game):
    return round((OUT / game['demo']).stat().st_size / 1e6)


def art_alt(game):
    return f"{game['title']} (placeholder game)" if game['placeholder'] else game['title']

PLAY = ('<svg aria-hidden="true" width="14" height="14" viewBox="0 0 14 14" fill="currentColor">'
        '<path d="M2 1.2v11.6L12.4 7z"/></svg>')
UPRIGHT = ('<svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" '
           'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M3 9l6-6M4 3h5v5"/></svg>')
DOWN = ('<svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12" fill="none" stroke="currentColor" '
        'stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2v8M2.5 6.5L6 10l3.5-3.5"/></svg>')
CHEV = ('<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="{}"/></svg>')
LEFT, RIGHT = CHEV.format('M15 5l-7 7 7 7'), CHEV.format('M9 5l7 7-7 7')
SEARCH = ('<svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
          'stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-3.5-3.5"/></svg>')
ICONS = {
    'reels': '<path d="M3 5h18v14H3zM9 5v14M15 5v14"/>',
    'theme': '<circle cx="12" cy="12" r="8"/><path d="M4 12h16M12 4c2.5 2.6 2.5 13.4 0 16M12 4c-2.5 2.6-2.5 13.4 0 16"/>',
    'star': '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/>',
    'play': '<circle cx="12" cy="12" r="9"/><path d="M10 8.5v7l6-3.5z"/>',
    'tag': '<path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="7.5" r="1.3"/>',
    'brush': '<path d="M14 4l6 6-8 8H6v-6z"/><path d="M11 7l6 6"/>',
    'film': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M7 5v14M17 5v14M3 9.5h4M3 14.5h4M17 9.5h4M17 14.5h4"/>',
    'box': '<path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M4 7.5l8 4.5 8-4.5M12 12v9"/>',
    'team': '<circle cx="9" cy="8" r="3"/><circle cx="17" cy="9" r="2.4"/><path d="M3 19c.5-3.4 3-5 6-5s5.5 1.6 6 5M15 14.5c2.6 0 4.6 1.4 5 4.5"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
    'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6l8.5 7 8.5-7"/>',
    'pin': '<path d="M12 21s-7-6.2-7-11.5a7 7 0 0114 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/>',
    'layers': '<path d="M12 3l9 5-9 5-9-5z"/><path d="M3 13l9 5 9-5"/>',
    'clock': '<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/>',
}


def icon(name, size=18):
    return (f'<svg aria-hidden="true" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>')


def grad(text):
    return f'<span class="grad">{text}</span>'


def fact(game, key, default=''):
    return dict(game.get('facts', [])).get(key, default)


def grid_size(game):
    m = re.match(r'(\d+) reels, (\d+) rows', fact(game, 'Layout'))
    return f'{m[1]}×{m[2]}' if m else ''


REAL = [g for g in GAMES if not g['placeholder']]
DEMOS = [g for g in GAMES if g['demo']]
CONCEPTS = [g for g in GAMES if g['placeholder']]
FIRST_DEMO = DEMOS[0]
BY_SLUG = {g['slug']: g for g in GAMES}

# Game features, each taken from the facts of the games that use it.
FEATURES = [
    ('expanding-symbols', 'Expanding symbols', LGT + 'symbol-outlaw.webp',
     'In free spins one symbol is chosen to expand and fill whole reels, so a single symbol can cover the screen.',
     ['new-year-crackers', 'lost-gold-train']),
    ('multiplier-wilds', 'Multiplier wilds', LGT + 'symbol-power.webp',
     'Power Dynamite wilds land with multipliers from ×2 to ×10 and multiply the wins they complete.',
     ['lost-gold-train']),
    ('wild-scatter', 'Wild and scatter in one', NYC + 'symbol-scatter.webp',
     'The Firecracker substitutes as the wild and also triggers free spins as the scatter.',
     ['new-year-crackers']),
    ('symbol-upgrades', 'Symbol upgrades', XD + 'symbol-nutcracker.webp',
     'Winning nesting dolls open up into bigger symbols, turning small wins into larger ones.',
     ['x-mas-dolls']),
    ('feature-triggers', 'Reel-triggered features', XD + 'symbol-reindeer.webp',
     'A Wild doll on the middle reel can wake one of three reindeer features.',
     ['x-mas-dolls']),
    ('wild-every-spin', 'A Wild on every spin', XD + 'symbol-wild.webp',
     'Seven free spins, each one guaranteed to land a Wild.',
     ['x-mas-dolls']),
    ('symbol-powers', 'Symbols with powers', RP + 'symbol-expand.webp',
     'Three pharaohs stand over the reels, each with its own power: Expand, Multi and Collect.',
     ['3-riches-pharaohs']),
    ('coin-collect', 'Coin collect bonus', RP + 'symbol-collect.webp',
     'Gold coins are collected into a bonus round where every coin can add to the win.',
     ['3-riches-pharaohs']),
    ('jackpots', 'Four fixed jackpots', RP + 'symbol-wild.webp',
     'Grand, Major, Minor and Mini jackpots sit above the reels in the bonus round.',
     ['3-riches-pharaohs']),
    ('feature-buy', 'Feature buy', LGT + 'symbol-scatter.webp',
     'Players can buy straight into free spins instead of waiting for the scatters.',
     ['lost-gold-train']),
    ('retriggers', 'Free spin retriggers', NYC + 'symbol-pig.webp',
     'More scatters during free spins add more spins to the round.',
     ['new-year-crackers']),
]

UPDATES = [
    ('new-year-crackers', 'Playable demo', 'New Year Crackers is now playable in the browser',
     'Golden pigs and lion dancers, with an expanding symbol in free spins. Try the full demo on its game page.'),
    ('lost-gold-train', 'Playable demo', 'All aboard The Lost Gold Train',
     'Our Wild West slot, with Power Dynamite wilds and a night-time free spins round, is ready to play.'),
    ('x-mas-dolls', 'Playable demo', 'X-mas Dolls brings the festive season to the reels',
     'Nesting dolls that upgrade into bigger wins, and three reindeer features. Play the demo now.'),
    ('3-riches-pharaohs', 'In development', '3 Riches Pharaohs is in development',
     'Three pharaohs, three powers and four jackpots. See the art and the first screens.'),
    ('concepts', 'Concept art', 'Four new game concepts',
     'Lion Dance Fortune, Thunder Drums, Golden Ingots and Lucky Coins are taking shape in the studio.'),
]

NAV = [('Games', 'games.html', 'games'), ('Features', 'features.html', 'features'), ('Studio', 'studio.html', 'studio'),
       ('For partners', 'partners.html', 'partners'), ('Updates', 'updates.html', 'updates'), ('Contact us', 'contact.html', 'contact')]


def layout(title, body, root='', active='', body_class=''):
    links = '\n'.join(f'<a href="{root}{href}"{" aria-current=\"page\"" if key == active else ""}>{label}{UPRIGHT}</a>'
                      for label, href, key in NAV)
    foot = '\n'.join(f'<a href="{root}{href}">{label}{UPRIGHT}</a>' for label, href, key in NAV)
    cls = f' class="{body_class}"' if body_class else ''
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title} | Kiyaan Gaming (draft preview)</title>
<script>(function(d){{d.classList.add('js');try{{if(sessionStorage.getItem('kg-loaded'))d.classList.add('quick')}}catch(e){{}}}})(document.documentElement)</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}styles.css">
<link rel="icon" type="image/png" href="{root}favicon-64.png">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
</head>
<body{cls}>
<div class="loader" aria-hidden="true">
<img class="loader-logo" src="{root}media/brand/kiyaan-gaming-logo-320.webp" alt="" width="160" height="168">
<div class="loader-bar"><span class="loader-fill"></span><span class="loader-text">Loading…</span><span class="loader-pct">0%</span></div>
</div>
<header class="site-header">
<a class="brand" href="{root}index.html"><img src="{root}media/brand/kiyaan-gaming-logo-160.webp" srcset="{root}media/brand/kiyaan-gaming-logo-160.webp 1x, {root}media/brand/kiyaan-gaming-logo-320.webp 2x" alt="Kiyaan Gaming home" width="62" height="65"></a>
<div class="header-actions">
<a class="btn sm glass" href="{root}games/{FIRST_DEMO['slug']}.html#demo"><span class="hide-xs">Play a demo</span>{PLAY}</a>
<button type="button" class="btn sm menu-btn" aria-expanded="false" aria-controls="site-menu"><span class="menu-label">Menu</span><span class="menu-x" aria-hidden="true"></span></button>
</div>
<div class="menu-panel" id="site-menu" hidden>
<p class="menu-title">Navigation</p>
<nav class="menu-links" aria-label="Main">
{links}
</nav>
<div class="menu-foot"><a href="mailto:{EMAIL}">{icon('mail', 16)}{EMAIL}</a><a href="{root}privacy.html">Privacy Policy</a></div>
</div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
<div class="wrap footer-grid">
<div class="footer-brand">
<img class="footer-logo" src="{root}media/brand/kiyaan-gaming-logo-320.webp" alt="Kiyaan Gaming" width="99" height="104" loading="lazy">
<p class="footer-claim">{grad('Original slot games,')}<br>art and animation</p>
<p class="small">Kiyaan Gaming creates slot games, art and animation. We do not operate gambling services.</p>
</div>
<div>
<p class="footer-title">Navigation</p>
<nav class="footer-links" aria-label="Footer">
{foot}
</nav>
</div>
<div>
<p class="footer-title">Contact</p>
<div class="footer-links one">
<a href="mailto:{EMAIL}">{EMAIL}{UPRIGHT}</a>
<a href="{root}contact.html">Send an enquiry{UPRIGHT}</a>
</div>
</div>
</div>
<div class="wrap footer-base">
<p>© 2026 Kiyaan Gaming. All rights reserved. Draft preview: game titles, artwork and some text are placeholders.</p>
<a href="{root}privacy.html">Privacy Policy</a>
</div>
</footer>
<script src="{root}site.js"></script>
</body>
</html>
"""


def gcard(game, root='', i=0, big=False):
    """A game card: art, name, reel layout, type and theme, then Play demo (or Enquire) and Explore."""
    page = f"{root}games/{game['slug']}.html"
    size = grid_size(game)
    theme = fact(game, 'Theme') if not game['placeholder'] else 'Concept'
    meta = f'<span>{icon("reels", 14)}{fact(game, "Type", "Video slot")}</span><span>{icon("theme", 14)}{theme}</span>'
    if game['demo']:
        first = f'<a class="btn sm" href="{page}#demo">Play demo{PLAY}</a>'
    else:
        first = f'<a class="btn sm" href="{root}contact.html?game={game["slug"]}">Enquire</a>'
    badge = f'<span class="badge{" live" if game["demo"] else ""}">{game["status"]}</span>'
    return f"""<article class="gcard{' big' if big else ''} reveal" style="--i:{i % 4}" data-name="{game['title'].lower()}" data-theme="{theme}" data-status="{game['status']}">
<a class="gcard-art" href="{page}" tabindex="-1" aria-hidden="true">{badge}<img src="{root}media/{game['thumb']}" alt="" width="600" height="800" loading="lazy"></a>
<div class="gcard-body">
<div class="gcard-top"><h3><a href="{page}">{game['title']}</a></h3>{f'<span class="size">{size}</span>' if size else ''}</div>
<div class="gcard-meta">{meta}</div>
<div class="gcard-actions">{first}<a class="btn sm line" href="{page}">Explore{UPRIGHT}</a></div>
</div>
</article>"""


def sec_head(title, text='', button=None, cls='center'):
    btn = f'<a class="btn" href="{button[1]}">{button[0]}{UPRIGHT}</a>' if button else ''
    para = f'<p>{text}</p>' if text else ''
    return f'<div class="sec-head {cls} reveal"><h2>{title}</h2>{para}{btn}</div>'


def crumbs(items, root=''):
    parts = [f'<a href="{root}index.html">Home</a>'] + [f'<a href="{root}{h}">{t}</a>' if h else f'<span>{t}</span>' for t, h in items]
    return f'<nav class="crumbs" aria-label="Breadcrumb">{" / ".join(parts)}</nav>'


def hero_wall(root=''):
    """Rows of game art drifting sideways behind the home hero (stills for reduced motion)."""
    order = [g for g in GAMES]
    rows = []
    for r in range(3):
        seq = order[r * 3 % len(order):] + order[:r * 3 % len(order)]
        imgs = ''.join(f'<img src="{root}media/{g["thumb"]}" alt="" width="600" height="800">' for g in seq + seq)
        rows.append(f'<div class="wall-row r{r}">{imgs}</div>')
    return f'<div class="hero-wall" aria-hidden="true"><div class="wall-tilt">{"".join(rows)}</div></div>'


def now_card():
    items = []
    for i, g in enumerate(DEMOS):
        items.append(f"""<a class="now-item{' on' if i == 0 else ''}" href="games/{g['slug']}.html#demo"{'' if i == 0 else ' hidden'}>
<img src="media/{g['thumb']}" alt="" width="600" height="800">
<span><strong>{g['title']}</strong><small>{grid_size(g)} · {fact(g, 'Theme')}</small><em>Play demo {PLAY}</em></span>
</a>""")
    return f"""<aside class="now-card glass" aria-label="Now playable">
<div class="now-head"><p>Now playable</p><span class="now-count" aria-live="polite">1 / {len(DEMOS)}</span></div>
{''.join(items)}
<div class="now-nav"><button type="button" class="round" data-now="-1" aria-label="Previous demo">{LEFT}</button><button type="button" class="round" data-now="1" aria-label="Next demo">{RIGHT}</button></div>
</aside>"""


def feature_tile(f, root=''):
    slug, name, img, text, games = f
    return f'<a class="ftile glass" href="{root}features.html#{slug}"><img src="{root}media/{img}" alt=""><span>{name}</span></a>'


def update_card(u, root='', i=0):
    slug, cat, title, text = u
    if slug == 'concepts':
        href, img = f'{root}games.html', f'{root}media/{CONCEPTS[0]["thumb"]}'
        imgs = ''.join(f'<img src="{root}media/{g["thumb"]}" alt="" loading="lazy">' for g in CONCEPTS)
        art = f'<div class="ucard-art quad">{imgs}</div>'
    else:
        g = BY_SLUG[slug]
        href = f'{root}games/{slug}.html' + ('#demo' if g['demo'] else '')
        art = f'<div class="ucard-art"><img src="{root}media/{g["screens"][0][0]}" alt="" loading="lazy"></div>'
    return f"""<a class="ucard reveal" href="{href}" style="--i:{i % 4}">
{art}
<div class="ucard-body"><span class="ucat">{cat}</span><h3>{title}</h3><p>{text}</p><span class="uread">Read more {UPRIGHT}</span></div>
</a>"""


def home():
    spotlight = '\n'.join(gcard(g, i=i) for i, g in enumerate(REAL))
    tiles = ''.join(feature_tile(f) for f in FEATURES)
    fan = ''.join(f'<img src="media/{g["thumb"]}" alt="" loading="lazy" style="--n:{i}">' for i, g in enumerate(REAL + CONCEPTS[:1]))
    updates = '\n'.join(update_card(u, i=i) for i, u in enumerate(UPDATES))
    return layout('Home', f"""<section class="hero">
{hero_wall()}
<div class="hero-shade"></div>
<div class="hero-inner wrap">
<div class="hero-copy">
<h1>{grad('Original slot games,')}<br>art and animation</h1>
<p>For casino operators, aggregators and game studios</p>
<div class="hero-actions"><a class="btn big" href="games/{FIRST_DEMO['slug']}.html#demo">Play a demo{PLAY}</a><a class="btn big line" href="games.html">Explore games{UPRIGHT}</a></div>
</div>
{now_card()}
</div>
<a class="scroll-cue" href="#spotlight"><span class="sr-only">Scroll to the games</span><i></i></a>
</section>

<section class="sec wrap" id="spotlight">
{sec_head('Games in the ' + grad('spotlight'), 'Original slot games built by our own team, from the first sketch to a playable demo. Every title is available for licensing or acquisition.', ('View all games', 'games.html'))}
<div class="card-grid">
{spotlight}
</div>
</section>

<section class="sec wrap">
<div class="why">
<div class="why-head reveal">
<h2>Why partners choose<br>{grad('to work with us')}</h2>
<p>Kiyaan Gaming is led by senior specialists in slot art direction and animation. We focus on slot games only, so the whole team understands how a slot is designed, animated and built.</p>
</div>
<div class="why-panel reveal">
<div class="why-list">
<div><span>{icon('layers')}Original games</span><strong>{len(REAL)} titles</strong></div>
<div><span>{icon('play')}Playable demos</span><strong>{len(DEMOS)} in the browser</strong></div>
<div><span>{icon('brush')}New concepts</span><strong>{len(CONCEPTS)} in the studio</strong></div>
</div>
<div class="why-card">
<p class="why-card-title">Kiyaan Gaming</p>
<ul>
<li>{icon('check', 16)}Senior slot art direction</li>
<li>{icon('check', 16)}Spine 2D animation, ready for development</li>
<li>{icon('check', 16)}Games for licensing or acquisition</li>
</ul>
<a class="btn white" href="contact.html">Become a partner{UPRIGHT}</a>
</div>
</div>
<div class="why-points">
<div class="glass reveal" style="--i:0"><span class="ico">{icon('clock')}</span><h3>From brief to handoff</h3><p>We learn your theme, audience, market and technical requirements, then take the game all the way to files your team can use.</p></div>
<div class="glass reveal" style="--i:1"><span class="ico">{icon('film')}</span><h3>Reviewed in stages</h3><p>We agree the look of the game with you before animation begins, then bring the approved art to life and review it with you in stages.</p></div>
<div class="glass reveal" style="--i:2"><span class="ico">{icon('box')}</span><h3>Ready for your developers</h3><p>We deliver game art and Spine 2D animation in organised files, and stay available while your developers integrate them.</p></div>
</div>
</div>
</section>

<section class="sec features-band">
<div class="wrap">{sec_head('Game features that<br>' + grad('keep players spinning'), 'Expanding symbols, multiplier wilds, symbol upgrades and jackpots. Each one is built into our games, not added as an afterthought.', ('View all features', 'features.html'))}</div>
<div class="marquee reveal"><div class="marquee-track">{tiles}{tiles.replace('class="ftile glass"', 'class="ftile glass" aria-hidden="true" tabindex="-1"')}</div></div>
</section>

<section class="sec partners-band">
<div class="partners-bg" aria-hidden="true"><img src="media/{LGT}screen-free-spins.webp" alt="" loading="lazy"></div>
<div class="wrap">
<div class="partners-top">
<div class="partners-copy reveal">
<h2>Made for your lobby<br>{grad('and your studio')}</h2>
<p>Operators and aggregators can license or acquire our games. Studios can bring us in to produce a complete game package, or to add art and animation capacity to their own team.</p>
<a class="btn" href="partners.html">Become a partner{UPRIGHT}</a>
</div>
<div class="fan reveal" aria-hidden="true">{fan}</div>
</div>
<div class="partners-points glass reveal">
<div><span class="ico">{icon('layers')}</span><strong>Games to license</strong><small>Licensing or acquisition</small></div>
<div><span class="ico">{icon('box')}</span><strong>Complete game packages</strong><small>Art, animation and files</small></div>
<div><span class="ico">{icon('film')}</span><strong>Spine 2D animation</strong><small>Symbols, wins and features</small></div>
<div><span class="ico">{icon('team')}</span><strong>Extra team capacity</strong><small>Working inside your schedule</small></div>
</div>
</div>
</section>

<section class="sec wrap">
<div class="updates-head reveal">
<div><h2>{grad('Latest updates')} from<br>the studio</h2><p>New demos, games in development and concept art. <a class="text-link" href="updates.html">See all updates {UPRIGHT}</a></p></div>
<div class="row-nav"><button type="button" class="round" data-row="-1" aria-label="Scroll updates back">{LEFT}</button><button type="button" class="round" data-row="1" aria-label="Scroll updates forward">{RIGHT}</button></div>
</div>
<div class="ucard-row">
{updates}
</div>
</section>""", body_class='home')


def games():
    themes = sorted({fact(g, 'Theme') for g in REAL})
    theme_opts = ''.join(f'<option>{t}</option>' for t in themes + ['Concept'])
    status_opts = ''.join(f'<option>{s}</option>' for s in dict.fromkeys(g['status'] for g in GAMES))
    cards = '\n'.join(gcard(g, i=i, big=(i == 0)) for i, g in enumerate(GAMES))
    return layout('Games', f"""<section class="page-top wrap">
{crumbs([('Games', '')])}
<h1>Games at {grad('Kiyaan')}</h1>
<p class="lede">Original slot games from our studio, each one available for licensing or acquisition. Play the demos in your browser, or explore the art behind each game.</p>
<div class="filters">
<label class="select"><span class="sr-only">Theme</span><select id="f-theme"><option value="">All themes</option>{theme_opts}</select></label>
<label class="select"><span class="sr-only">Status</span><select id="f-status"><option value="">All games</option>{status_opts}</select></label>
<label class="find">{SEARCH}<span class="sr-only">Search games</span><input type="search" id="f-search" placeholder="Search games" autocomplete="off"></label>
</div>
</section>
<section class="wrap sec-tight">
<div class="card-grid lobby">
{cards}
</div>
<p class="empty" hidden>No games match. Try another theme or search.</p>
</section>""", active='games')


def game_page(game):
    root = '../'
    g = game
    similar = [x for x in REAL if x is not g] + [x for x in CONCEPTS if x is not g]
    sim = '\n'.join(gcard(x, root, i) for i, x in enumerate(similar[:4]))
    art = g.get('banner_art')
    if art:
        hero = f"""<section class="game-hero">
<img src="{root}media/{art['src']}" srcset="{root}media/{art['small']} 1200w, {root}media/{art['src']} 2400w" sizes="100vw" alt="{art['alt']}" width="2400" height="1029">
<div class="game-hero-text"><h1 class="sr-only">{g['title']}</h1><p>{g['status']} · {fact(g, 'Theme')}</p>"""
    else:
        hero = f"""<section class="game-hero plain">
<div class="game-hero-bg" style="background-image:url('{root}media/{g['thumb']}')"></div>
<img class="game-hero-tile" src="{root}media/{g['thumb']}" alt="{art_alt(g)}" width="600" height="800">
<div class="game-hero-text"><h1>{g['title']}</h1><p>{g['status']}</p>"""
    if g['demo']:
        actions = f'<a class="btn big" href="#demo" data-demo-start>Play demo{PLAY}</a><a class="btn big line" href="#about">Explore{DOWN}</a>'
    else:
        actions = f'<a class="btn big" href="{root}contact.html?game={g["slug"]}">Enquire{UPRIGHT}</a><a class="btn big line" href="#about">Explore{DOWN}</a>'
    hero += f'<div class="hero-actions center">{actions}</div></div>\n</section>'

    rows = [('Category', fact(g, 'Type', 'Video slot'), 'tag'), ('Layout', fact(g, 'Layout', '[Reels and rows]'), 'reels'),
            ('Theme', fact(g, 'Theme', '[Theme]'), 'theme'), ('Features', fact(g, 'Features', '[Main features]'), 'star'),
            ('Availability', fact(g, 'Availability', 'Licensing or acquisition'), 'layers'),
            ('Demo', f'Playable, about {demo_mb(g)} MB' if g['demo'] else ('In development' if not g['placeholder'] else 'Not yet'), 'play')]
    spec = '\n'.join(f'<div><dt>{icon(ic, 15)}{k}</dt><dd>{v}</dd></div>' for k, v, ic in rows)
    if g['demo']:
        media = f"""<div class="demo-frame" id="demo" data-src="{root}{g['demo']}" data-title="{g['title']} demo">
<img src="{root}media/{g['demo_poster']}" alt="" loading="lazy">
<div class="demo-start">
<button class="btn" type="button" data-demo-start>Play demo{PLAY}</button>
<span>Free demo. No real money, no wagering. About {demo_mb(g)} MB.</span>
</div>
</div>
<a class="text-link" href="{root}{g['demo']}" target="_blank" rel="noopener">Open the demo full screen {UPRIGHT}</a>"""
        side_btn = f'<a class="btn" href="#demo" data-demo-start>Play demo{PLAY}</a><a class="btn line" href="{root}contact.html?game={g["slug"]}">Enquire about this game{UPRIGHT}</a>'
    elif g.get('screens'):
        media = f'<div class="media-frame"><img src="{root}media/{g["screens"][0][0]}" alt="{g["screens"][0][1]}" loading="lazy"></div>'
        side_btn = f'<a class="btn" href="{root}contact.html?game={g["slug"]}">Enquire about this game{UPRIGHT}</a>'
    else:
        media = f'<div class="media-frame tile-frame"><img src="{root}media/{g["thumb"]}" alt="{art_alt(g)}" loading="lazy"></div>'
        side_btn = f'<a class="btn" href="{root}contact.html?game={g["slug"]}">Enquire about this game{UPRIGHT}</a>'
    note = '<p class="note">Placeholder title and artwork.</p>' if g['placeholder'] else ''
    game_feats = [f for f in FEATURES if g['slug'] in f[4]]
    feats = ''
    if game_feats:
        fl = '\n'.join(f'<a class="fcard glass reveal" href="{root}features.html#{f[0]}" style="--i:{i % 4}"><img src="{root}media/{f[2]}" alt="" loading="lazy"><h3>{f[1]}</h3><p>{f[3]}</p></a>'
                       for i, f in enumerate(game_feats))
        feats = f"""<section class="sec wrap">
{sec_head('Game ' + grad('features'), 'What makes ' + g['title'] + ' play the way it does.')}
<div class="fcard-grid">
{fl}
</div>
</section>"""
    gallery = ''
    if g.get('screens') or g.get('symbols'):
        screens = '\n'.join(f'<img src="{root}media/{f}" alt="{a}" loading="lazy">' for f, a in g.get('screens', []))
        symbols = '\n'.join(f'<figure><img src="{root}media/{f}" alt="" loading="lazy"><figcaption>{a}</figcaption></figure>'
                            for f, a in g.get('symbols', []))
        gallery = f"""<section class="sec wrap">
{sec_head('Game ' + grad('art'), 'Screens and symbols from ' + g['title'] + '.')}
<div class="screens reveal">
{screens}
</div>
<div class="symbols reveal">
{symbols}
</div>
</section>"""
    return layout(g['title'], f"""{hero}
<div class="wrap">{crumbs([('Games', 'games.html'), (g['title'], '')], root)}</div>
<section class="sec wrap" id="about">
<div class="describe">
<div class="describe-media reveal">
{media}
</div>
<div class="describe-text reveal">
<h2>Game {grad('description')}</h2>
<p class="lede">{g.get('tagline', TAGLINE)}</p>
<dl class="spec">
{spec}
</dl>
<div class="hero-actions">{side_btn}</div>
{note}
</div>
</div>
</section>
{feats}
{gallery}
<section class="sec wrap">
<div class="row-head reveal"><h2>Similar {grad('games')}</h2><a class="text-link" href="{root}games.html">View all games {UPRIGHT}</a></div>
<div class="card-grid">
{sim}
</div>
</section>""", root=root, active='games')


def features_page():
    float_tiles = ''.join(f'<a class="float-tile glass" href="#{f[0]}" style="--n:{i}"><img src="media/{f[2]}" alt="" loading="lazy"><span>{f[1]}</span></a>'
                          for i, f in enumerate(FEATURES[:8]))
    rows = []
    for i, (slug, name, img, text, games) in enumerate(FEATURES):
        used = ''.join(f'<a href="games/{s}.html"><img src="media/{BY_SLUG[s]["thumb"]}" alt="" loading="lazy">{BY_SLUG[s]["title"]}</a>' for s in games)
        rows.append(f"""<article class="feature-row glass reveal" id="{slug}" style="--i:{i % 2}">
<div class="feature-art"><img src="media/{img}" alt="" loading="lazy"></div>
<div class="feature-copy"><span class="num">{i + 1:02d}</span><h3>{name}</h3><p>{text}</p>
<div class="used"><small>Seen in</small>{used}</div></div>
</article>""")
    return layout('Features', f"""<section class="features-hero">
<div class="wrap">
{crumbs([('Features', '')])}
<div class="features-hero-copy">
<h1>Features &amp; {grad('mechanics')}</h1>
<p class="lede">A familiar feature can feel completely different from one game to the next. Here is how our games put features together, and where you can play them.</p>
<a class="btn" href="#list">Explore the features{DOWN}</a>
</div>
</div>
<div class="float-field" aria-hidden="true">
<img class="float-center" src="media/brand/kiyaan-gaming-logo-320.webp" alt="" width="320" height="336">
{float_tiles}
</div>
</section>
<section class="sec wrap" id="list">
{sec_head('Every feature, ' + grad('in play'), str(len(FEATURES)) + ' features across our games. Each one links to the games where you can see it working.')}
<div class="feature-list">
{chr(10).join(rows)}
</div>
</section>""", active='features')


def studio():
    orbit = ''.join(f'<img src="media/{g["thumb"]}" alt="" loading="lazy" style="--n:{i}">' for i, g in enumerate(REAL))
    steps = [('Brief', 'We learn your theme, audience, market and technical requirements.'),
             ('Concept and art', 'We develop the look of the game and agree it with you before animation begins.'),
             ('Animation', 'We bring the approved art to life and review it with you in stages.'),
             ('Handoff', 'We deliver files your developers can use straight away, and stay available while they integrate them.')]
    step_html = '\n'.join(f'<li class="glass reveal" style="--i:{i}"><span class="num">{i + 1:02d}</span><h3>{t}</h3><p>{p}</p></li>' for i, (t, p) in enumerate(steps))
    stats = [(len(REAL), 'Original games', 'layers'), (len(DEMOS), 'Playable demos', 'play'),
             (len(CONCEPTS), 'Concepts in the studio', 'brush'), (len(FEATURES), 'Game features', 'star')]
    stat_html = '\n'.join(f'<div class="stat glass reveal" style="--i:{i}"><span class="ico">{icon(ic)}</span><strong data-count="{n}">{n}</strong><span>{t}</span></div>' for i, (n, t, ic) in enumerate(stats))
    return layout('Studio', f"""<section class="studio-hero wrap">
{crumbs([('Studio', '')])}
<div class="studio-hero-grid">
<div class="reveal">
<h1>Every symbol drawn.<br>{grad('Every win animated.')}</h1>
<p class="lede">Kiyaan Gaming is a slot game studio based in India. We create original slot games, and we offer our team to game studios around the world as a production partner.</p>
</div>
<div class="studio-art reveal" aria-hidden="true">
<div class="studio-card glass"><img src="media/brand/kiyaan-gaming-logo-320.webp" alt=""></div>
<img class="s1" src="media/{NYC}symbol-pig.webp" alt="">
<img class="s2" src="media/{XD}symbol-santa.webp" alt="">
<img class="s3" src="media/{LGT}symbol-outlaw.webp" alt="">
<img class="s4" src="media/{RP}symbol-collect.webp" alt="">
</div>
</div>
</section>

<section class="sec wrap">
{sec_head('Kiyaan ' + grad('overview'), 'We focus on slot games only, so the whole team understands how a slot is designed, animated and built.')}
<div class="overview">
<div class="orbit reveal" aria-hidden="true"><div class="orbit-ring"></div><img class="orbit-logo" src="media/brand/kiyaan-gaming-logo-320.webp" alt="">{orbit}</div>
<div class="overview-cards">
<div class="glass reveal"><h3>Original games</h3><p>We design and build our own slot games, from the first idea to a playable prototype. Each game on this site is available for licensing or acquisition.</p></div>
<div class="glass reveal" style="--i:1"><h3>Production partner</h3><p>Studios can bring us in to produce a complete game package or to add capacity to their own team. We deliver game art and Spine 2D animation in organised files that are ready for development.</p></div>
<div class="glass reveal" style="--i:2"><h3>Leadership</h3><p>Kiyaan Gaming is led by senior specialists in slot art direction and animation. Experienced leadership oversees every project, from the first brief to the final delivery.</p></div>
</div>
</div>
</section>

<section class="sec wrap">
{sec_head('How we ' + grad('work'), 'Four steps from your brief to files your developers can use.')}
<ol class="flow">
{step_html}
</ol>
</section>

<section class="sec wrap">
<div class="row-head reveal"><h2>Kiyaan {grad('in numbers')}</h2></div>
<div class="stats">
{stat_html}
</div>
</section>

<section class="sec wrap">
<div class="vision glass reveal">
<h2>Where we are {grad('going')}</h2>
<ol class="timeline">
<li><span class="num">Today</span><h3>Games and production</h3><p>Original slot games, and art and animation production for partner studios.</p></li>
<li><span class="num">Next</span><h3>Co-development</h3><p>Building slot games together with partner studios.</p></li>
<li><span class="num">Later</span><h3>Our own library</h3><p>A growing library of Kiyaan slot games and brands.</p></li>
</ol>
<a class="btn" href="contact.html">Talk to the studio{UPRIGHT}</a>
</div>
</section>""", active='studio')


def partners():
    showcase = '\n'.join(gcard(g, i=i) for i, g in enumerate(REAL))
    return layout('For partners', f"""<section class="page-top wrap">
{crumbs([('For partners', '')])}
<h1>A place in your lobby.<br>{grad('A team in your studio.')}</h1>
<p class="lede">License or acquire our original slot games, or bring our team into your next production. Either way, you work with senior slot specialists from the first brief.</p>
</section>

<section class="sec-tight wrap">
<div class="two-cards">
<article class="pcard glass reveal">
<span class="ico">{icon('layers')}</span>
<h2>For operators and aggregators</h2>
<p>Every game on this site is available for licensing or acquisition. Play the demos, then tell us which games fit your lobby.</p>
<ul><li>{icon('check', 16)}{len(REAL)} original games, {len(DEMOS)} playable now</li><li>{icon('check', 16)}Licensing or acquisition</li><li>{icon('check', 16)}Art and screens for every title</li></ul>
<div class="hero-actions"><a class="btn" href="games.html">See the games{UPRIGHT}</a><a class="btn line" href="contact.html">Ask about a game</a></div>
</article>
<article class="pcard glass reveal" style="--i:1">
<span class="ico">{icon('team')}</span>
<h2>For game studios</h2>
<p>Bring us in to produce a complete game package, or to add capacity to your own team.</p>
<ul><li>{icon('check', 16)}Game art and Spine 2D animation</li><li>{icon('check', 16)}Organised files, ready for development</li><li>{icon('check', 16)}Reviewed with you in stages</li></ul>
<div class="hero-actions"><a class="btn" href="contact.html">Start a project{UPRIGHT}</a><a class="btn line" href="studio.html">About the studio</a></div>
</article>
</div>
</section>

<section class="sec wrap">
{sec_head('Games ready for ' + grad('your lobby'), 'Start with the titles that are playable today.')}
<div class="card-grid">
{showcase}
</div>
</section>

<section class="sec wrap">
<div class="fit glass reveal">
<div><h2>Find your {grad('next fit.')}</h2><p>Get a feel for the gameplay, look closely at the art and the features, then let us know what you need.</p></div>
<div class="hero-actions"><a class="btn" href="games.html">Explore all games{UPRIGHT}</a><a class="btn line" href="contact.html">Become a partner</a></div>
</div>
</section>""", active='partners')


def updates_page():
    focus = UPDATES[0]
    g = BY_SLUG[focus[0]]
    rest = '\n'.join(update_card(u, i=i) for i, u in enumerate(UPDATES[1:]))
    return layout('Updates', f"""<section class="page-top wrap">
{crumbs([('Updates', '')])}
<h1>Updates &amp; {grad('releases')}</h1>
<p class="lede">New demos, games in development and a closer look at what the studio is working on.</p>
</section>
<section class="sec-tight wrap">
<a class="focus glass reveal" href="games/{g['slug']}.html#demo">
<img src="media/{g['banner_art']['small']}" alt="" loading="lazy">
<div><span class="ucat">In focus · {focus[1]}</span><h2>{focus[2]}</h2><p>{focus[3]}</p><span class="btn sm">Play the demo{PLAY}</span></div>
</a>
<div class="ucard-grid">
{rest}
</div>
</section>""", active='updates')


def contact():
    options = '\n'.join(f'<option value="{g["slug"]}">{g["title"]}</option>' for g in GAMES)
    return layout('Contact', f"""<section class="wrap contact-page">
{crumbs([('Contact us', '')])}
<div class="contact-box glass">
<div class="contact-copy">
<h1>{grad('Good games')} start with the right brief.</h1>
<p class="lede">Which game caught your eye? What does your next project need? Tell us, and we will get into the details.</p>
<p class="fit-line">Let's find the right fit.</p>
<div class="contact-info">
<p class="small">Write to the studio</p>
<a href="mailto:{EMAIL}">{icon('mail', 16)}{EMAIL}</a>
<p class="small">Studio</p>
<p>{icon('pin', 16)}Kiyaan Gaming Studio Team, [City], India</p>
</div>
</div>
<form id="enquiry-form" class="contact-form" novalidate>
<div class="field"><label for="interest">What's your next move?</label>
<select id="interest" name="interest">
<option value="game">License or buy one of your games</option>
<option value="production">Art and animation production</option>
<option value="partnership">Partnership or investment</option>
<option value="other">Something else</option>
</select></div>
<div class="row">
<div class="field"><label for="name">Full name</label><input id="name" name="name" type="text" autocomplete="name" required placeholder="Your name"></div>
<div class="field"><label for="email">Work email</label><input id="email" name="email" type="email" autocomplete="email" required placeholder="you@company.com"></div>
</div>
<div class="row">
<div class="field"><label for="company">Company</label><input id="company" name="company" type="text" autocomplete="organization" placeholder="Company name"></div>
<div class="field"><label for="game">Game (optional)</label>
<select id="game" name="game">
<option value="">No specific game</option>
{options}
</select></div>
</div>
<div class="field"><label for="message">A little context</label><textarea id="message" name="message" required placeholder="What are you looking for?"></textarea></div>
<button class="btn wide" type="submit">Send enquiry{UPRIGHT}</button>
<p class="form-status" id="form-status" role="status" tabindex="-1" hidden>This is a draft preview, so the form is not connected yet and nothing was sent. Please email <a href="mailto:{EMAIL}">{EMAIL}</a> instead.</p>
</form>
</div>
</section>""", active='contact')


def privacy():
    return layout('Privacy Policy', f"""<section class="page-top wrap">
{crumbs([('Privacy Policy', '')])}
<h1>Privacy {grad('Policy')}</h1>
<p class="lede">The full privacy policy will be added here before the site launches.</p>
</section>
<section class="sec-tight wrap">
<div class="prose glass">
<p>This draft preview does not collect or store any personal information. The contact form is not connected and does not send anything.</p>
<p>Questions: <a class="text-link" href="mailto:{EMAIL}">{EMAIL}</a></p>
</div>
</section>""")


def main():
    (OUT / 'games').mkdir(parents=True, exist_ok=True)
    pages = {'index.html': home(), 'games.html': games(), 'features.html': features_page(), 'studio.html': studio(),
             'partners.html': partners(), 'updates.html': updates_page(), 'contact.html': contact(), 'privacy.html': privacy()}
    for game in GAMES:
        pages[f"games/{game['slug']}.html"] = game_page(game)
    # Each page links styles.css and site.js with ?v=<content hash>, so a browser never
    # pairs a new page with an old cached copy of them after an update.
    ver = {f: hashlib.sha1((OUT / f).read_bytes()).hexdigest()[:8] for f in ('styles.css', 'site.js')}
    for name, html in pages.items():
        html = re.sub(r'(href|src)="((?:\.\./)*)(styles\.css|site\.js)"',
                      lambda m: f'{m[1]}="{m[2]}{m[3]}?v={ver[m[3]]}"', html)
        (OUT / name).write_text(html, encoding='utf-8')
    print('built', len(pages), 'pages in', OUT)


if __name__ == '__main__':
    main()
