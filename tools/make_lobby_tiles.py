"""Draw the lobby tiles: one main character or object, the game name at the bottom centre.

Run from the Website folder:
    python tools/make_lobby_tiles.py

Needs Pillow and Playwright (pip install pillow playwright; playwright install chromium).
Inputs: cut-outs in art/cutouts/, fonts in art/fonts/ (Shojumaru and Inter, both SIL Open Font License).
Output: preview/media/<slug>/tile.webp at 600 x 800 px.
To add a game, add an entry to TILES and run the script again.
"""
import math
import tempfile
from pathlib import Path

from PIL import Image, ImageFont
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
CUT = ROOT / 'art' / 'cutouts'
FONTS = ROOT / 'art' / 'fonts'
OUT = ROOT / 'preview' / 'media'
W, H = 600, 800

# light: glow behind the art; base: main colour; dark: edges and behind the name; ink: name outline.
PALETTES = {
    'red':    dict(light='#FFC15A', base='#D8261C', dark='#4E0610', ink='#3A0505'),
    'purple': dict(light='#F59BFF', base='#8E2AC8', dark='#25073F', ink='#1E0533'),
    'teal':   dict(light='#7DF2E6', base='#0E8796', dark='#052C38', ink='#03222B'),
    'green':  dict(light='#C6F57A', base='#2E9A3E', dark='#0A3518', ink='#062612'),
    'orange': dict(light='#FFE08A', base='#E0621B', dark='#4E1606', ink='#3A0F03'),
    'indigo': dict(light='#9DB6FF', base='#3445B8', dark='#0C123C', ink='#080C2B'),
    'pink':   dict(light='#FFD3EE', base='#E2409A', dark='#4A0A30', ink='#3A0624'),
    'violet': dict(light='#BFA2FF', base='#5B2BC4', dark='#120830', ink='#0C0522'),
    'canyon': dict(light='#FFC27A', base='#B8401C', dark='#2A0B06', ink='#1E0804'),
    'winter': dict(light='#BDEBFF', base='#2A6FC0', dark='#0A1C3E', ink='#06122A'),
    'desert': dict(light='#FFD98A', base='#D9651E', dark='#2B0B3A', ink='#1E0629'),
}

# Name lettering: (CSS family, weight, font file in art/fonts). Default is Shojumaru.
FONTS_BY_KEY = {
    'shojumaru': ('Shojumaru', 400, 'shojumaru-latin-400-normal.woff2'),
    'fredoka': ('Fredoka', 700, 'fredoka-latin-700-normal.woff2'),
    'cinzel': ('Cinzel', 700, 'cinzel-latin-700-normal.woff2'),
}

# art: (cut-out, width in px, top in px). extra: optional second layer drawn behind.
# title_art: optional (cut-out, width in px) of the game's own title, used instead of drawn lettering.
TILES = [
    dict(slug='new-year-crackers', name=['NEW YEAR', 'CRACKERS'], palette='red',
         art=('pig.webp', 330, 22)),
    dict(slug='lion-dance-fortune', name=['LION DANCE', 'FORTUNE'], palette='purple',
         art=('lion.webp', 470, 70)),
    dict(slug='thunder-drums', name=['THUNDER', 'DRUMS'], palette='teal',
         art=('drum.webp', 500, 96)),
    dict(slug='golden-ingots', name=['GOLDEN', 'INGOTS'], palette='green',
         art=('ingot.webp', 500, 120)),
    dict(slug='lucky-coins', name=['LUCKY', 'COINS'], palette='orange',
         art=('coins.webp', 430, 70)),
    dict(slug='x-mas-dolls', name=['X-MAS', 'DOLLS'], palette='winter',
         art=('x-mas-santa.webp', 330, 40), title_art=('x-mas-dolls-title.webp', 440)),
    dict(slug='3-riches-pharaohs', name=['3 RICHES', 'PHARAOHS'], palette='desert',
         art=('pharaoh-red.webp', 540, 96), title_art=('pharaohs-title.webp', 540)),
    dict(slug='lost-gold-train', name=['THE LOST', 'GOLD TRAIN'], palette='canyon',
         art=('outlaw.webp', 520, 14), title_art=('lost-gold-train-title.webp', 520)),
]

NAME_MAX_W = 540   # px available for the name
NAME_MAX_SIZE = 92


def fit_size(lines, font_file):
    font_path = FONTS / font_file
    for size in range(NAME_MAX_SIZE, 40, -2):
        font = ImageFont.truetype(str(font_path), size)
        if all(font.getbbox(line)[2] - font.getbbox(line)[0] + 2 * 0.12 * size <= NAME_MAX_W for line in lines):
            return size
    return 40


def ring(radius, color, steps):
    return ', '.join(f'{radius * math.cos(2 * math.pi * i / steps):.1f}px '
                     f'{radius * math.sin(2 * math.pi * i / steps):.1f}px 0 {color}' for i in range(steps))


def tile_html(t):
    p = PALETTES[t['palette']]
    family, weight, font_file = FONTS_BY_KEY[t.get('font', 'shojumaru')]
    size = fit_size(t['name'], font_file)
    outline = size * 0.09
    shadow = ', '.join([ring(outline, p['ink'], 32), f'0 {outline + 5:.0f}px 0 {p["ink"]}',
                        '0 14px 24px rgba(0, 0, 0, 0.55)'])
    art, art_w, art_top = t['art']
    extra = ''
    if 'extra' in t:
        e, e_w, e_top = t['extra']
        extra = (f'<img src="{(CUT / e).as_uri()}" style="position:absolute; left:28px; top:{e_top}px; width:{e_w}px; '
                 f'filter: drop-shadow(0 0 24px rgba(255,140,60,0.6))">'
                 f'<img src="{(CUT / e).as_uri()}" style="position:absolute; right:28px; top:{e_top - 20}px; width:{e_w}px; '
                 f'transform: scaleX(-1); filter: drop-shadow(0 0 24px rgba(255,140,60,0.6))">')
    lines = ''.join(f'<div>{line}</div>' for line in t['name'])
    if 'title_art' in t:
        ta, ta_w = t['title_art']
        lines = (f'<img src="{(CUT / ta).as_uri()}" alt="" style="width:{ta_w}px; display:block; margin:0 auto; '
                 f'filter: drop-shadow(0 10px 18px rgba(0,0,0,0.6))">')
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: {family}; font-weight: {weight}; src: url('{(FONTS / font_file).as_uri()}') format('woff2'); }}
@font-face {{ font-family: Inter; font-weight: 700; src: url('{(FONTS / 'inter-latin-700-normal.woff2').as_uri()}') format('woff2'); }}
body {{ margin: 0; }}
.tile {{ position: relative; width: {W}px; height: {H}px; overflow: hidden;
  background: radial-gradient(circle 520px at 50% 34%, {p['light']} 0%, {p['base']} 42%, {p['dark']} 100%); }}
.rays {{ position: absolute; inset: 0; background: repeating-conic-gradient(from 0deg at 50% 34%,
  rgba(255,255,255,0.13) 0deg 6deg, rgba(255,255,255,0) 6deg 15deg);
  -webkit-mask-image: radial-gradient(circle 380px at 50% 34%, #000 0%, transparent 100%); }}
.art {{ position: absolute; left: 50%; top: {art_top}px; width: {art_w}px; transform: translateX(-50%);
  filter: drop-shadow(0 18px 26px rgba(0,0,0,0.45)); }}
.fade {{ position: absolute; left: 0; right: 0; bottom: 0; height: 330px;
  background: linear-gradient(0deg, {p['dark']} 0%, {p['dark']}E6 28%, {p['dark']}00 100%); }}
.name {{ position: absolute; left: 0; right: 0; bottom: 84px; text-align: center; font-family: {family}; font-weight: {weight};
  font-size: {size}px; line-height: 1.02; color: #FFF6DC; text-shadow: {shadow}; }}
.studio {{ position: absolute; left: 0; right: 0; bottom: 36px; text-align: center; font-family: Inter;
  font-weight: 700; font-size: 20px; letter-spacing: 0.22em; color: rgba(255,255,255,0.82); }}
</style></head><body><div class="tile"><div class="rays"></div>{extra}
<img class="art" src="{(CUT / art).as_uri()}"><div class="fade"></div>
<div class="name">{lines}</div><div class="studio">KIYAAN GAMING</div></div></body></html>"""


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={'width': W, 'height': H})
        tmp = Path(tempfile.mkdtemp())
        for t in TILES:
            html = tmp / f"{t['slug']}.html"   # opened as a file so local art and fonts can load
            html.write_text(tile_html(t), encoding='utf-8')
            page.goto(html.as_uri(), wait_until='networkidle')
            page.evaluate('document.fonts.ready')
            family, weight, _ = FONTS_BY_KEY[t.get('font', 'shojumaru')]
            if 'title_art' not in t and not page.evaluate(f"document.fonts.check('{weight} 40px {family}')"):
                raise SystemExit(f'{family} font did not load')
            if not page.evaluate("[...document.images].every(i => i.complete && i.naturalWidth > 0)"):
                raise SystemExit(f"An image did not load for {t['slug']}")
            png = OUT / t['slug'] / 'tile.png'
            png.parent.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(png))
            Image.open(png).convert('RGB').save(png.with_suffix('.webp'), 'WEBP', quality=84, method=6)
            png.unlink()
            print(f"{t['slug']:22s} {png.with_suffix('.webp').stat().st_size // 1024} KB")
        browser.close()


if __name__ == '__main__':
    main()
