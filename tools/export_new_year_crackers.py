"""Export web-size images for New Year Crackers from the full-size masters.

Run from the Website folder:
    python tools/export_new_year_crackers.py "games/New year Crackers" preview/media/new-year-crackers

Needs Pillow (pip install pillow). Writes WebP files with no metadata.
"""
import sys
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance

src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
UI_BAR_TOP = 1790   # game screens: the bottom UI bar (cash, bet, spin) starts here

def save(im, name, q=82):
    p = out / name
    im.save(p, 'WEBP', quality=q, method=6)   # Pillow writes no EXIF unless asked
    print(f'{name:32s} {im.size[0]}x{im.size[1]:<5d} {p.stat().st_size/1024:7.0f} KB')

def open_rgb(name):
    return Image.open(src / name).convert('RGB')

# Banner: free spins screen without the UI bar, 21:9.
fs = open_rgb('Freegames.png')
banner = fs.crop((0, 0, 4108, 1760)).resize((2400, 1029), Image.LANCZOS)
save(banner, 'banner.webp', 80)

# Gallery: both game screens without the UI bar.
for name, file in (('screen-base.webp', 'Basegame.png'), ('screen-free-spins.webp', 'Freegames.png')):
    im = open_rgb(file).crop((0, 0, 4108, UI_BAR_TOP))
    im = im.resize((1600, round(1600 * UI_BAR_TOP / 4108)), Image.LANCZOS)
    save(im, name, 80)

# Thumbnail 3:4: blurred base-game sky, lanterns, the pig character in front.
W, H = 900, 1200
base = open_rgb('Basegame.png')
bg = base.crop((0, 0, 1665, 2220)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(14))
bg = ImageEnhance.Brightness(bg).enhance(0.62).convert('RGBA')
lamp = Image.open(src / 'lamp.png').convert('RGBA')
lw = 190; lamp_s = lamp.resize((lw, round(lamp.height * lw / lamp.width)), Image.LANCZOS)
bg.alpha_composite(lamp_s, (40, 40)); bg.alpha_composite(lamp_s.transpose(Image.FLIP_LEFT_RIGHT), (W - lw - 40, 40))
pig = Image.open(src / 'sym_ghost_idle.png').convert('RGBA')
pig = pig.crop(pig.getbbox())
ph = 1040; pig_s = pig.resize((round(pig.width * ph / pig.height), ph), Image.LANCZOS)
bg.alpha_composite(pig_s, ((W - pig_s.width) // 2, H - ph - 20))
save(bg.convert('RGB'), 'thumb.webp', 82)

# Symbols for the gallery, transparent, 480 px on the long side.
for name, file in (('symbol-pig.webp', 'sym_wild_idle.png'), ('symbol-lion.webp', 'sym_01_mrs_claus_idle.png'),
                   ('symbol-drum.webp', 'sym_02_elf_idle.png'), ('symbol-lantern.webp', 'sym_03_nutcracker_idle.png'),
                   ('symbol-ingot.webp', 'sym_04_snowman_idle.png'), ('symbol-coins.webp', 'sym_05_gingerbread_idle.png'),
                   ('symbol-scatter.webp', 'Scatter_full.png')):
    im = Image.open(src / file).convert('RGBA'); im = im.crop(im.getbbox()); im.thumbnail((480, 480), Image.LANCZOS)
    save(im, name, 85)

# Poster behind the Play demo button: a 16:9 frame of the playable prototype's base game, if captured
# (games/New Year Crackers demo/capture-base-game.png, taken from the prototype in a browser).
capture = src.parent / 'New Year Crackers demo' / 'capture-base-game.png'
if capture.exists():
    save(Image.open(capture).convert('RGB').resize((1280, 720), Image.LANCZOS), 'demo-poster.webp', 74)
