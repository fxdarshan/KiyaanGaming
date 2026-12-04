"""Export web-size images for The Lost Gold Train.

Run from the Website folder:
    python tools/export_lost_gold_train.py "games/The Lost Gold Train" preview/media/lost-gold-train

Inputs in the game folder:
    the-lost-gold-train-prototype.html  the playable prototype; its art is embedded in it
    capture-base-game.png               a frame of the prototype's base game (1920 x 1080)
    capture-free-spins.jpg              a frame of a free spin with the Outlaw expanded (1920 x 1080)
The two captures were taken from the prototype's canvas in a browser, the free spin with the
"Free spins: the Outlaw expands" scenario.
Needs Pillow (pip install pillow). Writes WebP files with no metadata.
Also writes the lobby-tile layers to art/cutouts/ (outlaw.webp and lost-gold-train-title.webp).
"""
import base64
import io
import re
import sys
from pathlib import Path
from PIL import Image

src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
CUT = Path(__file__).resolve().parent.parent / 'art' / 'cutouts'
UI_TOP = 930   # captures: the SPIN button and the bottom bar (credit, bet, win) start below this line


def save(im, path, q=82):
    im.save(path, 'WEBP', quality=q, method=6)   # Pillow writes no EXIF unless asked
    print(f'{path.name:32s} {im.size[0]}x{im.size[1]:<5d} {path.stat().st_size / 1024:7.0f} KB')


html = (src / 'the-lost-gold-train-prototype.html').read_text(encoding='utf-8')
ART = {k: v for k, v in re.findall(r"(\w+):\s*'data:image/[a-z]+;base64,([A-Za-z0-9+/=]+)'", html)}


def art(key):
    return Image.open(io.BytesIO(base64.b64decode(ART[key]))).convert('RGBA')


# Gallery: base game and free spins without the bottom bar.
for name, file in (('screen-base.webp', 'capture-base-game.png'), ('screen-free-spins.webp', 'capture-free-spins.jpg')):
    im = Image.open(src / file).convert('RGB').crop((0, 0, 1920, UI_TOP))
    save(im.resize((1600, round(1600 * UI_TOP / 1920)), Image.LANCZOS), out / name, 80)

# Poster behind the Play demo button: the whole base-game frame, 16:9.
save(Image.open(src / 'capture-base-game.png').convert('RGB').resize((1280, 720), Image.LANCZOS), out / 'demo-poster.webp', 74)

# Symbols for the gallery.
SYMBOLS = (('outlaw', 'sym_00_idle'), ('train', 'sym_01_idle'), ('gold', 'sym_02_idle'), ('star', 'sym_03_idle'),
           ('wanted', 'sym_04_idle'), ('wild', 'sym_wild_idle'), ('scatter', 'sym_scatter_idle'),
           ('power', 'sym_power_idle'))
for name, key in SYMBOLS:
    im = art(key)
    im = im.crop(im.getbbox())
    im.thumbnail((320, 320), Image.LANCZOS)
    save(im, out / f'symbol-{name}.webp', 85)

# Lobby tile layers: the Outlaw from the knees up, and the game title.
outlaw = art('char_mascot')
outlaw = outlaw.crop(outlaw.getbbox())
save(outlaw.crop((0, 0, outlaw.width, round(outlaw.height * 0.62))), CUT / 'outlaw.webp', 88)
title = art('ui_splash_logo')
title = title.crop(title.getbbox())
title.thumbnail((800, 800), Image.LANCZOS)
save(title, CUT / 'lost-gold-train-title.webp', 88)
