"""Draw the home page banners for the slideshow, in the style of the New Year Crackers banner:
dark on the left with the game's own logo and a one-line headline, the game's art on the right.

Run from the Website folder:
    python tools/make_banners.py

Inputs: art/banners/ (key art, backgrounds, logos and characters taken from each game's files; game UI
cropped off the 3 Riches Pharaohs background; the pharaoh busts fade out at the shoulders),
art/fonts/inter-latin-700-normal.woff2.
Output: preview/media/<slug>/banner-title.webp (2400 x 1029) and banner-title-1200.webp.
The New Year Crackers banner was made on the design canvas and is not drawn here.
Needs Pillow and Playwright (pip install pillow playwright; playwright install chromium).
The button is not drawn: the page places it at 4.8% from the left and 76% from the top,
so the headline ends at about 69%, as on the New Year Crackers banner.
"""
import tempfile
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
ART = ROOT / 'art' / 'banners'
FONTS = ROOT / 'art' / 'fonts'
OUT = ROOT / 'preview' / 'media'
W, H = 2400, 1029
NAVY = '#0B1220'


def u(name):
    return (ART / name).as_uri()


# Each banner: the art layer (HTML), the logo (file, width, top), the headline (white part, gold part),
# and the colour used for the glow behind the logo.
BANNERS = [
    dict(slug='lost-gold-train', headline=('All Aboard.', 'Rob the Gold Train.'), glow='rgba(255,150,60,0.20)',
         logo=('lgt-logo.webp', 720, 120),
         art=f"""<img src="{u('lgt-keyart.webp')}" style="position:absolute; right:0; top:-40px; height:1110px;">"""),
    dict(slug='x-mas-dolls', headline=('Festive Wins.', 'Dolls That Upgrade.'), glow='rgba(120,200,255,0.18)',
         logo=('xd-logo.webp', 640, 64),
         art=f"""<img src="{u('xd-bg.webp')}" style="position:absolute; right:0; top:0; height:1029px;">
<div style="position:absolute; inset:0; background: radial-gradient(ellipse 700px 420px at 1780px 960px, rgba(5,12,30,0.55), transparent 70%);"></div>
<img src="{u('xd-mrs-claus.webp')}" style="position:absolute; left:1300px; bottom:70px; height:560px; filter: drop-shadow(0 24px 30px rgba(0,0,0,0.55));">
<img src="{u('xd-elf.webp')}" style="position:absolute; left:1980px; bottom:70px; height:560px; filter: drop-shadow(0 24px 30px rgba(0,0,0,0.55));">
<img src="{u('xd-santa.webp')}" style="position:absolute; left:1560px; bottom:40px; height:760px; filter: drop-shadow(0 30px 36px rgba(0,0,0,0.6));">"""),
    dict(slug='3-riches-pharaohs', headline=('Three Pharaohs.', 'Four Jackpots.'), glow='rgba(255,190,80,0.18)',
         logo=('rp-logo.webp', 760, 44),
         art=f"""<img class="bust" src="{u('rp-bg.webp')}" style="position:absolute; right:0; top:-30px; height:1090px;">
<div style="position:absolute; inset:0; background: radial-gradient(ellipse 760px 520px at 1780px 480px, rgba(255,200,90,0.28), transparent 70%);"></div>
<img class="bust" src="{u('rp-expand.webp')}" style="position:absolute; left:1190px; bottom:200px; width:600px; filter: drop-shadow(0 24px 30px rgba(0,0,0,0.6));">
<img class="bust" src="{u('rp-collect.webp')}" style="position:absolute; left:1730px; bottom:200px; width:600px; filter: drop-shadow(0 24px 30px rgba(0,0,0,0.6));">
<img class="bust" src="{u('rp-multi.webp')}" style="position:absolute; left:1420px; bottom:180px; width:700px; filter: drop-shadow(0 30px 36px rgba(0,0,0,0.65));">"""),
]


def banner_html(b):
    logo, logo_w, logo_top = b['logo']
    white, gold = b['headline']
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: Inter; font-weight: 700; src: url('{(FONTS / 'inter-latin-700-normal.woff2').as_uri()}') format('woff2'); }}
body {{ margin: 0; }}
.b {{ position: relative; width: {W}px; height: {H}px; overflow: hidden; background: {NAVY}; }}
.fade {{ position: absolute; inset: 0; background:
  linear-gradient(90deg, {NAVY} 0%, {NAVY} 30%, rgba(11,18,32,0.86) 40%, rgba(11,18,32,0.35) 52%, rgba(11,18,32,0) 62%),
  linear-gradient(0deg, rgba(11,18,32,0.55) 0%, rgba(11,18,32,0) 22%); }}
.glow {{ position: absolute; left: 0; top: 0; width: 1300px; height: {H}px;
  background: radial-gradient(ellipse 620px 380px at 560px 400px, {b['glow']}, transparent 70%); }}
.logo {{ position: absolute; left: 110px; top: {logo_top}px; width: {logo_w}px; filter: drop-shadow(0 16px 28px rgba(0,0,0,0.6)); }}
.rule {{ position: absolute; left: 118px; top: 622px; display: flex; align-items: center; gap: 16px; }}
.rule i {{ display: block; width: 170px; height: 3px; background: linear-gradient(90deg, rgba(240,200,110,0), #F0C86E); }}
.rule i + b + i {{ background: linear-gradient(90deg, #F0C86E, rgba(240,200,110,0)); }}
.rule b {{ width: 14px; height: 14px; background: #F0C86E; transform: rotate(45deg); }}
.head {{ position: absolute; left: 116px; top: 652px; font-family: Inter; font-weight: 700; font-size: 50px;
  letter-spacing: 0.005em; color: #FFFFFF; text-shadow: 0 3px 14px rgba(0,0,0,0.7); white-space: nowrap; }}
.head span {{ color: #F6CD6B; }}
.bust {{ -webkit-mask-image: linear-gradient(180deg, #000 0%, #000 90%, transparent 100%); mask-image: linear-gradient(180deg, #000 0%, #000 90%, transparent 100%); }}
</style></head><body><div class="b">
{b['art']}
<div class="fade"></div><div class="glow"></div>
<img class="logo" src="{u(logo)}">
<div class="rule"><i></i><b></b><i></i></div>
<div class="head">{white} <span>{gold}</span></div>
</div></body></html>"""


def main():
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={'width': W, 'height': H})
        tmp = Path(tempfile.mkdtemp())
        for b in BANNERS:
            html = tmp / f"{b['slug']}.html"   # opened as a file so local art and fonts can load
            html.write_text(banner_html(b), encoding='utf-8')
            page.goto(html.as_uri(), wait_until='networkidle')
            page.evaluate('document.fonts.ready')
            if not page.evaluate("document.fonts.check('700 40px Inter')"):
                raise SystemExit('Inter font did not load')
            if not page.evaluate("[...document.images].every(i => i.complete && i.naturalWidth > 0)"):
                raise SystemExit(f"An image did not load for {b['slug']}")
            png = tmp / f"{b['slug']}.png"
            page.screenshot(path=str(png))
            im = Image.open(png).convert('RGB')
            out = OUT / b['slug']
            out.mkdir(parents=True, exist_ok=True)
            im.save(out / 'banner-title.webp', 'WEBP', quality=80, method=6)
            im.resize((1200, 515), Image.LANCZOS).save(out / 'banner-title-1200.webp', 'WEBP', quality=82, method=6)
            print(f"{b['slug']:20s} {(out / 'banner-title.webp').stat().st_size // 1024} KB")
        browser.close()


if __name__ == '__main__':
    main()
