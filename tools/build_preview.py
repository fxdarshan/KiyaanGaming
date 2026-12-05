"""Build the draft preview site into preview/.

Run from the repository root:  python3 tools/build_preview.py
Edit GAMES below to change the games; styles live in preview/styles.css.
"""
import hashlib
import re
from pathlib import Path

import style_themes  # preview styles and the style bar; remove once a style is chosen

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
ARROW = ('<svg aria-hidden="true" width="14" height="14" viewBox="0 0 14 14" fill="none" '
         'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">'
         '<path d="M2 7h10M8 3l4 4-4 4"/></svg>')


def layout(title, body, root='', active='', script=True, body_class=''):
    def nav(label, href, key):
        current = ' aria-current="page"' if key == active else ''
        return f'<a href="{root}{href}"{current}>{label}</a>'

    js = f'\n<script src="{root}site.js"></script>' if script else ''
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{title} | Kiyaan Gaming (draft preview)</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@400;600;700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}styles.css">
{style_themes.head_script(root)}
<link rel="icon" type="image/png" href="{root}favicon-64.png">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
</head>
<body{f' class="{body_class}"' if body_class else ''}>
{style_themes.style_bar()}
<header class="site-header">
<div class="wrap">
<a class="brand" href="{root}index.html"><img src="{root}media/brand/kiyaan-gaming-logo-160.webp" srcset="{root}media/brand/kiyaan-gaming-logo-160.webp 1x, {root}media/brand/kiyaan-gaming-logo-320.webp 2x" alt="Kiyaan Gaming home" width="74" height="78"></a>
<nav class="nav" aria-label="Main">
{nav('Games', 'games.html', 'games')}
{nav('Studio', 'studio.html', 'studio')}
{nav('Contact', 'contact.html', 'contact')}
</nav>
</div>
</header>
<main>
{body}
</main>
<footer class="site-footer">
<div class="wrap">
<div class="about">
<img class="footer-logo" src="{root}media/brand/kiyaan-gaming-logo-320.webp" alt="Kiyaan Gaming" width="99" height="104" loading="lazy">
<p>Kiyaan Gaming creates slot games, art and animation. We do not operate gambling services.</p>
<p>Draft preview. Game titles, artwork and some text are placeholders.</p>
<p>© 2026 Kiyaan Gaming. All rights reserved.</p>
</div>
<nav class="footer-nav" aria-label="Footer">
<a href="{root}games.html">Games</a>
<a href="{root}studio.html">Studio</a>
<a href="{root}contact.html">Contact</a>
<a href="{root}privacy.html">Privacy Policy</a>
</nav>
</div>
</footer>{js}
</body>
</html>
"""


def card(game, root='', featured=False):
    cls = 'game-card featured' if featured else 'game-card'
    return f"""<a class="{cls}" href="{root}games/{game['slug']}.html">
<img src="{root}media/{game['thumb']}" alt="{art_alt(game)}" loading="lazy">
<span class="meta"><span class="{'status live' if game['demo'] else 'status'}">{PLAY if game['demo'] else ''}{game['status']}</span></span>
</a>"""


def cta(root=''):
    return f"""<section class="cta wrap">
<div class="cta-box">
<div>
<h2>Interested in a game, or a production partner?</h2>
<p>We reply to every enquiry.</p>
</div>
<a class="btn" href="{root}contact.html">Get in touch</a>
</div>
</section>"""


VARIANT_CSS = ['']


def home():
    top = GAMES[0]
    cards = '\n'.join(card(g, featured=(g is top)) for g in GAMES)
    # Slideshow: every game with banner art, playable demos first. Changes every 10 s (site.js).
    featured = [g for g in GAMES if g.get('banner_art')]
    featured.sort(key=lambda g: not g['demo'])
    slides, dots = [], []
    for i, g in enumerate(featured):
        art = g['banner_art']
        if g['demo']:
            action = f'<a class="btn" href="games/{g["slug"]}.html#demo">{PLAY}Play demo</a>'
        else:
            action = f'<a class="btn" href="games/{g["slug"]}.html">View game</a>'
        first = i == 0
        img_load = 'fetchpriority="high"' if first else 'loading="lazy"'
        slides.append(f"""<div class="hero-banner art-title slide{' is-active' if first else ''}" role="group" aria-roledescription="slide" aria-label="{i + 1} of {len(featured)}: {g['title']}">
<img src="media/{art['src']}" srcset="media/{art['small']} 1200w, media/{art['src']} 2400w" sizes="(max-width: 1200px) 100vw, 1200px" alt="{art['alt']}" width="2400" height="1029" {img_load}>
<h2 class="sr-only">{g['title']}</h2>
{action}
</div>""")
        dots.append(f'<button type="button" class="dot" aria-label="Show {g["title"]}"{" aria-current=\"true\"" if first else ""}></button>')
    slides_html = '\n'.join(slides)
    dots_html = '\n'.join(dots)
    variants, VARIANT_CSS[0] = style_themes.home_variants()
    return layout('Home', f"""<div class="home-original">
<section class="hero wrap">
<h1 class="sr-only">Kiyaan Gaming: original slot games</h1>
<div class="hero-slides" aria-roledescription="carousel" aria-label="Featured games" data-interval="10000">
{slides_html}
</div>
<div class="hero-nav">
{dots_html}
<button type="button" class="hero-pause" aria-label="Pause slideshow"><svg aria-hidden="true" width="12" height="12" viewBox="0 0 12 12" fill="currentColor"><rect x="2" y="1.5" width="2.6" height="9" rx="0.8"/><rect x="7.4" y="1.5" width="2.6" height="9" rx="0.8"/></svg></button>
</div>
</section>

<section class="section wrap" id="games">
<div class="section-head">
<h2>Games</h2>
<a class="arrow-link quiet" href="games.html">All games {ARROW}</a>
</div>
<div class="games-grid five">
{cards}
</div>
</section>

<section class="band">
<div class="split wrap">
<h2>A studio built around slot games.</h2>
<div class="stack">
<p>Kiyaan Gaming creates original slot games. Our games are available for licensing, and our team is available to studios worldwide as a production partner.</p>
<a class="arrow-link" href="studio.html">About the studio {ARROW}</a>
</div>
</div>
</section>

{cta()}
</div>
{variants}""", body_class='home')


def games():
    cards = '\n'.join(card(g, featured=(g is GAMES[0])) for g in GAMES)
    return layout('Games', f"""<section class="page-head wrap">
<h1>Games</h1>
<p class="lede">Original slot games designed and built by Kiyaan Gaming. Every game is available for licensing or acquisition.</p>
</section>

<section class="wrap" style="padding-bottom: clamp(64px, 6.8vw, 96px)">
<div class="games-grid five">
{cards}
</div>
</section>

{cta()}""", active='games')


def game_page(game):
    root = '../'
    others = '\n'.join(card(g, root) for g in GAMES if g is not game)
    tag_cls = 'tag live' if game['demo'] else 'tag'
    demo_btn = f'<a class="btn" href="#demo" data-demo-start>{PLAY}Play demo</a>' if game['demo'] else ''
    enquire_cls = 'arrow-link' if game['demo'] else 'btn'
    enquire_tail = f' {ARROW}' if game['demo'] else ''
    facts = '\n'.join(f'<dt>{k}</dt><dd>{v}</dd>' for k, v in game.get('facts', DEFAULT_FACTS))
    note = '<p class="note">Placeholder title and artwork.</p>' if game['placeholder'] else ''
    gallery = ''
    if game.get('screens') or game.get('symbols'):
        screens = '\n'.join(f'<img src="{root}media/{f}" alt="{a}" loading="lazy">' for f, a in game.get('screens', []))
        symbols = '\n'.join(f'<figure><img src="{root}media/{f}" alt="" loading="lazy"><figcaption>{a}</figcaption></figure>'
                            for f, a in game.get('symbols', []))
        gallery = f"""
<section class="wrap gallery-block">
<div class="section-head"><h2>Game art</h2></div>
<div class="screens">
{screens}
</div>
<div class="symbols">
{symbols}
</div>
</section>
"""
    # The demo loads only when asked, so the game page stays light.
    demo = f"""
<section class="wrap" id="demo" style="padding-bottom: clamp(48px, 5vw, 72px)">
<div class="section-head">
<h2>Demo</h2>
<a class="arrow-link quiet" href="{root}{game['demo']}" target="_blank" rel="noopener">Open full screen {ARROW}</a>
</div>
<div class="demo-frame" data-src="{root}{game['demo']}" data-title="{game['title']} demo">
<img src="{root}media/{game['demo_poster']}" alt="" loading="lazy">
<div class="demo-start">
<button class="btn" type="button" data-demo-start>{PLAY}Play demo</button>
<span>Free demo. No real money, no wagering. About {demo_mb(game)} MB.</span>
</div>
</div>
</section>
""" if game['demo'] else ''
    return layout(game['title'], f"""<div class="wrap">
<p class="crumbs"><a href="{root}games.html">Games</a> / {game['title']}</p>
<section class="game-detail">
<div class="art"><img src="{root}media/{game['thumb']}" alt="{art_alt(game)}"></div>
<div class="info">
<span class="{tag_cls}">{game['status']}</span>
<h1>{game['title']}</h1>
<p class="lede">{game.get('tagline', TAGLINE)}</p>
<dl class="facts">
{facts}
</dl>
<div class="actions">
{demo_btn}
<a class="{enquire_cls}" href="{root}contact.html?game={game['slug']}">Enquire about this game{enquire_tail}</a>
</div>
{note}
</div>
</section>
</div>
{gallery}{demo}
<section class="band">
<div class="section wrap">
<div class="section-head">
<h2>More games</h2>
<a class="arrow-link quiet" href="{root}games.html">All games {ARROW}</a>
</div>
<div class="games-grid">
{others}
</div>
</div>
</section>""", root=root, active='games')


def studio():
    return layout('Studio', f"""<section class="page-head wrap">
<h1>A specialist studio for slot games.</h1>
<p class="lede">Kiyaan Gaming is a slot game studio based in India. We create original slot games, and we offer our team to game studios around the world as a production partner.</p>
</section>

<section class="band">
<div class="block wrap">
<h2>What we do</h2>
<div class="cols">
<div>
<h3>Original games</h3>
<p>We design and build our own slot games, from the first idea to a playable prototype. Each game on this site is available for licensing or acquisition.</p>
</div>
<div>
<h3>Production partner</h3>
<p>Studios can bring us in to produce a complete game package or to add capacity to their own team. We deliver game art and Spine 2D animation in organised files that are ready for development.</p>
</div>
</div>
</div>
</section>

<section class="band">
<div class="block wrap">
<h2>How we work</h2>
<ol class="steps">
<li><span class="num">01</span><h3>Brief</h3><p>We learn your theme, audience, market and technical requirements.</p></li>
<li><span class="num">02</span><h3>Concept and art</h3><p>We develop the look of the game and agree it with you before animation begins.</p></li>
<li><span class="num">03</span><h3>Animation</h3><p>We bring the approved art to life and review it with you in stages.</p></li>
<li><span class="num">04</span><h3>Handoff</h3><p>We deliver files your developers can use straight away, and stay available while they integrate them.</p></li>
</ol>
</div>
</section>

<section class="band">
<div class="block wrap">
<h2>Leadership</h2>
<div class="prose">
<p>Kiyaan Gaming is led by senior specialists in slot art direction and animation. Experienced leadership oversees every project, from the first brief to the final delivery.</p>
<p>We focus on slot games only, so the whole team understands how a slot is designed, animated and built.</p>
</div>
</div>
</section>

<section class="band">
<div class="block wrap">
<h2>Where we are going</h2>
<ol class="steps">
<li><span class="num">Today</span><h3>Games and production</h3><p>Original slot games, and art and animation production for partner studios.</p></li>
<li><span class="num">Next</span><h3>Co-development</h3><p>Building slot games together with partner studios.</p></li>
<li><span class="num">Later</span><h3>Our own library</h3><p>A growing library of Kiyaan slot games and brands.</p></li>
</ol>
</div>
</section>

<div style="padding-top: clamp(24px, 3vw, 40px)">
{cta()}
</div>""", active='studio')


def contact():
    options = '\n'.join(f'<option value="{g["slug"]}">{g["title"]}</option>' for g in GAMES)
    return layout('Contact', f"""<section class="page-head wrap">
<h1>Get in touch</h1>
<p class="lede">Tell us about your project, or ask about one of our games. We reply to every enquiry.</p>
</section>

<section class="wrap">
<div class="contact-grid">
<form id="enquiry-form" novalidate>
<div class="row">
<div class="field"><label for="name">Name</label><input id="name" name="name" type="text" autocomplete="name" required></div>
<div class="field"><label for="company">Company</label><input id="company" name="company" type="text" autocomplete="organization"></div>
</div>
<div class="field"><label for="email">Work email</label><input id="email" name="email" type="email" autocomplete="email" required></div>
<div class="row">
<div class="field"><label for="interest">I am interested in</label>
<select id="interest" name="interest">
<option value="production">Art and animation production</option>
<option value="game">Licensing or buying a game</option>
<option value="partnership">Partnership or investment</option>
<option value="other">Something else</option>
</select></div>
<div class="field"><label for="game">Game (optional)</label>
<select id="game" name="game">
<option value="">No specific game</option>
{options}
</select></div>
</div>
<div class="field"><label for="message">Message</label><textarea id="message" name="message" required></textarea></div>
<button class="btn" type="submit">Send enquiry</button>
<p class="form-status" id="form-status" role="status" tabindex="-1" hidden>This is a draft preview, so the form is not connected yet and nothing was sent. Please email <a href="mailto:{EMAIL}">{EMAIL}</a> instead.</p>
</form>
<aside>
<div><h2>Email</h2><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h2>Studio</h2><p>Kiyaan Gaming Studio Team<br>[City], India</p></div>
</aside>
</div>
</section>""", active='contact', script=True)


def privacy():
    return layout('Privacy Policy', f"""<section class="page-head wrap">
<h1>Privacy Policy</h1>
<p class="lede">The full privacy policy will be added here before the site launches.</p>
</section>
<section class="wrap" style="padding-bottom: clamp(64px, 6.8vw, 96px)">
<div class="prose">
<p>This draft preview does not collect or store any personal information. The contact form is not connected and does not send anything.</p>
<p>Questions: <a href="mailto:{EMAIL}" style="color: var(--accent)">{EMAIL}</a></p>
</div>
</section>""")


def main():
    (OUT / 'games').mkdir(parents=True, exist_ok=True)
    pages = {'index.html': home(), 'games.html': games(), 'studio.html': studio(),
             'contact.html': contact(), 'privacy.html': privacy()}
    for game in GAMES:
        pages[f"games/{game['slug']}.html"] = game_page(game)
    (OUT / 'themes.css').write_text(style_themes.themes_css(VARIANT_CSS[0]), encoding='utf-8')
    # Each page links styles.css, themes.css and site.js with ?v=<content hash>, so a browser never
    # pairs a new page with an old cached copy of them after an update.
    ver = {f: hashlib.sha1((OUT / f).read_bytes()).hexdigest()[:8] for f in ('styles.css', 'themes.css', 'site.js')}
    for name, html in pages.items():
        html = re.sub(r'(href|src)="((?:\.\./)*)(styles\.css|themes\.css|site\.js)"',
                      lambda m: f'{m[1]}="{m[2]}{m[3]}?v={ver[m[3]]}"', html)
        (OUT / name).write_text(html, encoding='utf-8')
    print('built', len(pages), 'pages in', OUT)


if __name__ == '__main__':
    main()
