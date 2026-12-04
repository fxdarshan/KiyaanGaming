"""Export web-size images for 3 Riches Pharaohs from the full-size masters.

Run from the Website folder:
    python tools/export_3_riches_pharaohs.py "games/3 Riches_Pharaohs" preview/media/3-riches-pharaohs

Needs Pillow (pip install pillow). Writes WebP files with no metadata.
Also writes the lobby-tile layers to art/cutouts/ (pharaoh-red.webp and pharaohs-title.webp).
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter

src, out = Path(sys.argv[1]), Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
CUT = Path(__file__).resolve().parent.parent / 'art' / 'cutouts'
# Desktop screens are 1920 x 1080 with a 5 px black border; the bottom bar (credit, win, bet) starts at y 977.
SCREEN_BOX = (5, 5, 1915, 976)


def save(im, path, q=82):
    im.save(path, 'WEBP', quality=q, method=6)   # Pillow writes no EXIF unless asked
    print(f'{path.name:32s} {im.size[0]}x{im.size[1]:<5d} {path.stat().st_size / 1024:7.0f} KB')


# Gallery: base game and bonus screens without the bottom bar.
for name, file in (('screen-base.webp', 'Basegame_Desktop.png'), ('screen-bonus.webp', 'Freespins_Desktop.png')):
    im = Image.open(src / file).convert('RGB').crop(SCREEN_BOX)
    save(im.resize((1600, round(1600 * im.height / im.width)), Image.LANCZOS), out / name, 80)

# Symbols for the gallery, transparent, 360 px on the long side.
SYMBOLS = (('wild', 'wild.png'), ('horus', 'High_1.png'), ('anubis', 'High_2.png'), ('bastet', 'High_3.png'),
           ('cobra', 'High_4.png'), ('expand', 'expand.png'), ('multi', 'multi.png'), ('collect', 'collect.png'))
for name, file in SYMBOLS:
    im = Image.open(src / file).convert('RGBA')
    im = im.crop(im.getbbox())
    im.thumbnail((360, 360), Image.LANCZOS)
    save(im, out / f'symbol-{name}.webp', 85)

# Lobby tile layers: the red pharaoh without its MULTI label, and the game title from the logo.
red = Image.open(src / 'multi.png').convert('RGBA').crop((0, 0, 594, 418))
red = red.crop(red.getbbox())
fade = Image.linear_gradient('L').resize((red.width, 90)).transpose(Image.FLIP_TOP_BOTTOM)   # soft bottom edge
alpha = red.getchannel('A')
alpha.paste(Image.composite(Image.new('L', fade.size, 0), alpha.crop((0, red.height - 90, red.width, red.height)),
                            fade.point(lambda v: 255 - v)), (0, red.height - 90))
red.putalpha(alpha)
save(red, CUT / 'pharaoh-red.webp', 88)
# The logo's three small heads sit above the word RICHES: clear them with a soft-edged mask.
logo = Image.open(src / 'logo.png').convert('RGBA')
mask = Image.new('L', logo.size, 255)
ImageDraw.Draw(mask).rectangle((352, 0, 1060, 414), fill=0)
logo.putalpha(Image.composite(logo.getchannel('A'), Image.new('L', logo.size, 0), mask.filter(ImageFilter.GaussianBlur(3))))
title = logo.crop((0, 340, 1169, 825))
title = title.crop(title.getbbox())
title.thumbnail((1000, 1000), Image.LANCZOS)
save(title, CUT / 'pharaohs-title.webp', 88)
