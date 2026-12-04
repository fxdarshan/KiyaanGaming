"""Export web-size images for X-mas Dolls.

Run from the Website folder:
    python tools/export_x_mas_dolls.py "games/X-mas Dolls" preview/media/x-mas-dolls

Inputs in the game folder:
    x-mas-dolls-prototype.html  the single-file build (dist/ in the Demo-SLot-Game repository); its art is embedded
    capture-base-game.png       a frame of the base game (1920 x 1080)
    capture-free-spins.jpg      a frame of a free spin (1920 x 1080), from the "free-spins" scenario
Needs Pillow (pip install pillow). Writes WebP files with no metadata.
Also writes the lobby-tile layers to art/cutouts/ (x-mas-santa.webp and x-mas-dolls-title.webp).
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
UI_TOP = 962   # captures: the bottom bar (balance, win, bet) starts below this line


def save(im, path, q=82):
    im.save(path, 'WEBP', quality=q, method=6)   # Pillow writes no EXIF unless asked
    print(f'{path.name:32s} {im.size[0]}x{im.size[1]:<5d} {path.stat().st_size / 1024:7.0f} KB')


html = (src / 'x-mas-dolls-prototype.html').read_text(encoding='utf-8')
ART = dict(re.findall(r"(\w+):\s*'data:image/[a-z]+;base64,([A-Za-z0-9+/=]+)'", html))


def art(key):
    im = Image.open(io.BytesIO(base64.b64decode(ART[key]))).convert('RGBA')
    return im.crop(im.getbbox())


# Gallery: base game and free spins without the bottom bar.
for name, file in (('screen-base.webp', 'capture-base-game.png'), ('screen-free-spins.webp', 'capture-free-spins.jpg')):
    im = Image.open(src / file).convert('RGB').crop((0, 0, 1920, UI_TOP))
    save(im.resize((1600, round(1600 * UI_TOP / 1920)), Image.LANCZOS), out / name, 80)

# Poster behind the Play demo button: the whole base-game frame, 16:9.
save(Image.open(src / 'capture-base-game.png').convert('RGB').resize((1280, 720), Image.LANCZOS), out / 'demo-poster.webp', 74)

# Symbols for the gallery.
SYMBOLS = (('santa', 'sym_00_idle'), ('mrs-claus', 'sym_01_idle'), ('elf', 'sym_02_idle'), ('nutcracker', 'sym_03_idle'),
           ('snowman', 'sym_04_idle'), ('wild', 'sym_wild_idle'), ('reindeer', 'sym_bear_charm'), ('angel', 'sym_ghost_idle'))
for name, key in SYMBOLS:
    save(art(key), out / f'symbol-{name}.webp', 85)

# Lobby tile layers: the Santa doll and the game title.
save(art('sym_00_idle'), CUT / 'x-mas-santa.webp', 90)
save(art('ui_splash_logo'), CUT / 'x-mas-dolls-title.webp', 88)
