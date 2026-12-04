"""Draw two placeholder games: a 5x5 candy game and an 8x8 gems game.

Run from the Website folder:
    python tools/make_mockups.py

Everything is drawn in code (SVG and CSS), so the art is original.
Writes, for each game, into preview/media/<slug>/:
    screen.webp         a 1600 x 900 game-screen mockup
    symbol-<name>.webp  each symbol on a transparent background
and the lobby-tile cut-outs art/cutouts/candy-hero.webp and art/cutouts/gems-hero.webp.
Then run tools/make_lobby_tiles.py for the tiles.
Neither game is listed on the site any more (3 Riches Pharaohs and The Lost Gold Train took their places),
so its output is not used.
Needs Pillow and Playwright.
"""
import math
import random
import tempfile
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / 'art' / 'fonts'
MEDIA = ROOT / 'preview' / 'media'
CUT = ROOT / 'art' / 'cutouts'


# ---------- candy symbols (200 x 200 view box) ----------

def grad(gid, stops, radial=False, cx='38%', cy='32%'):
    s = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in stops)
    if radial:
        return f'<radialGradient id="{gid}" cx="{cx}" cy="{cy}" r="75%">{s}</radialGradient>'
    return f'<linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">{s}</linearGradient>'


def shine(x, y, rx=18, ry=9, rot=-30, op=0.6):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#fff" opacity="{op}" transform="rotate({rot} {x} {y})"/>'


def star_points(cx, cy, r1, r2, n=5, rot=-90):
    pts = []
    for i in range(n * 2):
        r = r1 if i % 2 == 0 else r2
        a = math.radians(rot + i * 180 / n)
        pts.append(f'{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}')
    return ' '.join(pts)


def candy_heart(p):
    return (f'<defs>{grad(p+"g", [(0, "#FFA3C2"), (0.55, "#E8306A"), (1, "#9C1240")], True)}</defs>'
            f'<path d="M100 176 C38 130 16 92 30 60 C44 30 84 28 100 58 C116 28 156 30 170 60 C184 92 162 130 100 176 Z" '
            f'fill="url(#{p}g)" stroke="#7A0C33" stroke-width="5"/>' + shine(66, 66) + shine(140, 62, 7, 4, -20, 0.5))


def candy_wrapped(p):
    stripes = ''.join(f'<rect x="{x}" y="40" width="12" height="130" fill="#FFF3DE" opacity="0.85" transform="rotate(28 100 100)"/>'
                      for x in range(38, 170, 30))
    return (f'<defs>{grad(p+"g", [(0, "#FFD38F"), (0.55, "#FF8A1F"), (1, "#C25200")], True)}'
            f'<clipPath id="{p}c"><ellipse cx="100" cy="100" rx="54" ry="42"/></clipPath></defs>'
            f'<polygon points="52,100 8,64 20,100 8,136" fill="#FFB14D" stroke="#A84600" stroke-width="5" stroke-linejoin="round"/>'
            f'<polygon points="148,100 192,64 180,100 192,136" fill="#FFB14D" stroke="#A84600" stroke-width="5" stroke-linejoin="round"/>'
            f'<ellipse cx="100" cy="100" rx="54" ry="42" fill="url(#{p}g)"/>'
            f'<g clip-path="url(#{p}c)">{stripes}</g>'
            f'<ellipse cx="100" cy="100" rx="54" ry="42" fill="none" stroke="#A84600" stroke-width="5"/>' + shine(80, 80, 16, 7))


def spiral_path(cx, cy, turns=3.2, r_max=56, steps=220):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        a = t * turns * 2 * math.pi
        r = t * r_max
        pts.append(f'{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}')
    return 'M' + ' L'.join(pts)


def candy_lollipop(p):
    return (f'<defs>{grad(p+"g", [(0, "#FFB3E1"), (0.6, "#FF4FA3"), (1, "#C2186E")], True)}</defs>'
            f'<rect x="93" y="118" width="14" height="76" rx="7" fill="#F7EBDD" stroke="#B9A48C" stroke-width="4"/>'
            f'<circle cx="100" cy="84" r="66" fill="url(#{p}g)" stroke="#8E0F51" stroke-width="5"/>'
            f'<path d="{spiral_path(100, 84)}" fill="none" stroke="#FFF7FB" stroke-width="10" stroke-linecap="round" opacity="0.92"/>'
            f'<path d="{spiral_path(100, 84, r_max=52)}" fill="none" stroke="#7DE3FF" stroke-width="4" stroke-linecap="round" opacity="0.8" transform="rotate(60 100 84)"/>'
            + shine(70, 52, 16, 8))


def candy_star(p):
    return (f'<defs>{grad(p+"g", [(0, "#FFF6B0"), (0.55, "#FFC21A"), (1, "#D98400")], True)}</defs>'
            f'<polygon points="{star_points(100, 106, 88, 40)}" fill="url(#{p}g)" stroke="#9A5A00" stroke-width="5" stroke-linejoin="round"/>'
            + shine(78, 82, 14, 7))


def candy_gumdrop(p):
    rnd = random.Random(3)
    dots = ''.join(f'<rect x="{rnd.uniform(52, 142):.0f}" y="{rnd.uniform(70, 150):.0f}" width="5" height="5" rx="1.5" fill="#fff" opacity="0.8" transform="rotate({rnd.randint(0, 90)})" transform-origin="center"/>'
                   for _ in range(22))
    return (f'<defs>{grad(p+"g", [(0, "#C9FA8E"), (0.55, "#43C23F"), (1, "#1C7A22")], True)}</defs>'
            f'<path d="M36 164 Q34 54 100 44 Q166 54 164 164 Q100 180 36 164 Z" fill="url(#{p}g)" stroke="#145A19" stroke-width="5"/>'
            f'{dots}' + shine(74, 78, 15, 8))


def candy_bonbon(p):
    stripes = ''.join(f'<rect x="{x}" y="20" width="13" height="170" fill="#EAF6FF" opacity="0.85" transform="rotate(-35 100 100)"/>'
                      for x in range(20, 190, 32))
    return (f'<defs>{grad(p+"g", [(0, "#B5E2FF"), (0.55, "#2E8BFF"), (1, "#123E9E")], True)}'
            f'<clipPath id="{p}c"><circle cx="100" cy="100" r="62"/></clipPath></defs>'
            f'<circle cx="100" cy="100" r="62" fill="url(#{p}g)"/><g clip-path="url(#{p}c)">{stripes}</g>'
            f'<circle cx="100" cy="100" r="62" fill="none" stroke="#0E2F7A" stroke-width="5"/>' + shine(76, 74))


def candy_bean(p):
    return (f'<defs>{grad(p+"g", [(0, "#ECC6FF"), (0.55, "#A64DFF"), (1, "#5B1799")], True)}</defs>'
            f'<path d="M48 120 C30 70 70 34 112 46 C150 56 176 92 160 128 C146 160 114 150 98 140 C82 132 60 156 48 120 Z" '
            f'fill="url(#{p}g)" stroke="#43106F" stroke-width="5"/>' + shine(84, 66, 20, 8, -15))


CANDY = [('lollipop', candy_lollipop), ('heart', candy_heart), ('wrapped', candy_wrapped), ('star', candy_star),
         ('gumdrop', candy_gumdrop), ('bonbon', candy_bonbon), ('bean', candy_bean)]


# ---------- gem symbols ----------

GEM_COLOURS = {
    'ruby': ('#FFB3C0', '#E8263F', '#7A0618'), 'sapphire': ('#B8D4FF', '#2A6BFF', '#0B2A7A'),
    'emerald': ('#B8FFD0', '#16B85A', '#05592A'), 'amethyst': ('#E7C2FF', '#9B3DF0', '#4A0F80'),
    'topaz': ('#FFF0A8', '#FFB61F', '#9A5A00'), 'aqua': ('#C8FFFB', '#22D3D0', '#08706E'),
    'diamond': ('#FFFFFF', '#CFE3FF', '#7D93C7'),
}


def regular(n, r, rot=-90, cx=100, cy=100, sx=1.0, sy=1.0):
    return [(cx + r * sx * math.cos(math.radians(rot + 360 * i / n)), cy + r * sy * math.sin(math.radians(rot + 360 * i / n)))
            for i in range(n)]


GEM_SHAPES = {
    'ruby': regular(8, 80, -112.5),
    'sapphire': regular(6, 82, -90),
    'emerald': [(64, 30), (136, 30), (170, 64), (170, 136), (136, 170), (64, 170), (30, 136), (30, 64)],
    'amethyst': [(100, 20), (182, 160), (18, 160)],
    'topaz': [(100, 14), (176, 100), (100, 186), (24, 100)],
    'aqua': regular(14, 80, -90),
    'diamond': regular(10, 82, -90),
}


def gem(name, p):
    light, mid, dark = GEM_COLOURS[name]
    outer = GEM_SHAPES[name]
    cx = sum(x for x, _ in outer) / len(outer)
    cy = sum(y for _, y in outer) / len(outer)
    table = [(cx + (x - cx) * 0.52, cy + (y - cy) * 0.52 - 4) for x, y in outer]
    facets = ''
    for i in range(len(outer)):
        a, b = outer[i], outer[(i + 1) % len(outer)]
        c, d = table[(i + 1) % len(outer)], table[i]
        shade = [light, mid, dark][i % 3] if len(outer) > 3 else [light, mid, dark][i]
        op = 0.9 if shade != light else 0.75
        facets += (f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {c[0]:.1f},{c[1]:.1f} {d[0]:.1f},{d[1]:.1f}" '
                   f'fill="{shade}" opacity="{op}"/>')
    pts = lambda ps: ' '.join(f'{x:.1f},{y:.1f}' for x, y in ps)
    sx, sy = table[0]
    return (f'<defs>{grad(p+"t", [(0, light), (0.6, mid), (1, light)])}</defs>'
            f'<polygon points="{pts(outer)}" fill="{dark}"/>{facets}'
            f'<polygon points="{pts(table)}" fill="url(#{p}t)" stroke="{light}" stroke-width="2" opacity="0.95"/>'
            f'<polygon points="{pts(outer)}" fill="none" stroke="{dark}" stroke-width="5" stroke-linejoin="round"/>'
            f'<polygon points="{star_points(cx - 22, cy - 26, 15, 3, 4, 0)}" fill="#fff" opacity="0.95"/>')


GEMS = [(n, (lambda n: lambda p: gem(n, p))(n)) for n in GEM_COLOURS]


def svg(inner, size=200):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="{size}" height="{size}">{inner}</svg>'


# ---------- screens ----------

def ring(r, color, n=24):
    return ', '.join(f'{r * math.cos(2 * math.pi * i / n):.1f}px {r * math.sin(2 * math.pi * i / n):.1f}px 0 {color}' for i in range(n))


def font_face():
    f = lambda n: (FONTS / n).as_uri()
    return (f"@font-face{{font-family:Fredoka;font-weight:700;src:url('{f('fredoka-latin-700-normal.woff2')}')}}"
            f"@font-face{{font-family:Cinzel;font-weight:700;src:url('{f('cinzel-latin-700-normal.woff2')}')}}"
            f"@font-face{{font-family:Inter;font-weight:700;src:url('{f('inter-latin-700-normal.woff2')}')}}")


def board_html(symbols, size, cell, gap, win_cells, seed, win_symbol):
    rnd = random.Random(seed)
    names = [n for n, _ in symbols]
    draw = dict(symbols)
    grid = {}
    for r in range(size):
        for c in range(size):
            if (r, c) in win_cells:
                grid[r, c] = win_symbol
                continue
            # No accidental wins: the winning symbol appears only in the highlighted win,
            # and no other symbol touches the same symbol to its left or above.
            avoid = {win_symbol, grid.get((r, c - 1)), grid.get((r - 1, c))}
            grid[r, c] = rnd.choice([n for n in names if n not in avoid])
    cells = ''
    for r in range(size):
        for c in range(size):
            name = grid[r, c]
            win = (r, c) in win_cells
            cls = 'cell win' if win else 'cell'
            cells += f'<div class="{cls}">{svg(draw[name](f"s{r}{c}"), int(cell * 0.86))}</div>'
    return cells


def candy_screen():
    cell, gap, size = 112, 10, 5
    win = {(1, 1), (1, 2), (2, 2), (3, 2), (3, 3)}
    rnd = random.Random(11)
    sprinkles = ''.join(
        f'<i style="left:{rnd.uniform(0, 1580):.0f}px;top:{rnd.uniform(0, 880):.0f}px;'
        f'background:{rnd.choice(["#FF5DA2", "#7DE3FF", "#FFD23F", "#8AF07C", "#B57CFF", "#fff"])};'
        f'transform:rotate({rnd.randint(0, 180)}deg)"></i>' for _ in range(70))
    clouds = ''.join(f'<b style="left:{x}px;top:{y}px;width:{w}px;height:{w * 0.55:.0f}px"></b>'
                     for x, y, w in ((-60, 640, 420), (1240, 600, 460), (200, 760, 360), (1000, 780, 380), (1350, 120, 260), (40, 140, 240)))
    title_shadow = ', '.join([ring(4, '#FF4FA3', 24), ring(9, '#7A0C4A', 32), '0 12px 0 #5A0838', '0 18px 30px rgba(90,8,56,0.45)'])
    board = board_html(CANDY, size, cell, gap, win, 5, 'heart')
    side = cell * size + gap * (size - 1) + 48
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{font_face()}
body{{margin:0}}
.s{{position:relative;width:1600px;height:900px;overflow:hidden;font-family:Inter;
  background:radial-gradient(ellipse 900px 600px at 50% 40%,#FFE6F5 0%,#FFB8E0 45%,#C79BFF 100%)}}
.s i{{position:absolute;width:16px;height:6px;border-radius:3px;opacity:.8}}
.s b{{position:absolute;border-radius:50%;background:#fff;opacity:.75;filter:blur(2px)}}
.title{{position:absolute;top:22px;left:0;right:0;text-align:center;font-family:Fredoka;font-size:84px;
  letter-spacing:2px;color:#FFF;text-shadow:{title_shadow}}}
.board{{position:absolute;left:50%;top:150px;transform:translateX(-50%);width:{side}px;height:{side}px;box-sizing:border-box;
  padding:24px;border-radius:40px;background:rgba(255,255,255,.38);border:10px solid #fff;
  box-shadow:0 0 0 6px #FF7EC0,0 24px 50px rgba(120,20,90,.35);display:grid;
  grid-template-columns:repeat({size},{cell}px);gap:{gap}px}}
.cell{{display:flex;align-items:center;justify-content:center;border-radius:22px;background:rgba(255,255,255,.55)}}
.cell.win{{background:rgba(255,246,170,.9);box-shadow:0 0 0 4px #FFE45C,0 0 26px #FFF07A}}
.panel{{position:absolute;top:300px;width:250px;padding:26px 20px;box-sizing:border-box;border-radius:28px;
  background:rgba(255,255,255,.55);border:6px solid #fff;text-align:center;color:#8A1457;box-shadow:0 14px 30px rgba(120,20,90,.25)}}
.panel h3{{margin:0;font-family:Fredoka;font-size:30px;letter-spacing:1px}}
.panel p{{margin:8px 0 0;font-size:17px;font-weight:700;color:#A0407A}}
.big{{font-family:Fredoka;font-size:72px;color:#fff;text-shadow:{ring(4, '#E2307F', 20)};margin-top:6px}}
.spin{{position:absolute;right:150px;top:360px;width:170px;height:170px;border-radius:50%;
  background:radial-gradient(circle at 40% 35%,#FFB3E1,#FF2F8E 60%,#B5085E);border:8px solid #fff;
  box-shadow:0 16px 34px rgba(150,10,90,.45);display:flex;align-items:center;justify-content:center}}
.small{{position:absolute;width:74px;height:74px;border-radius:50%;background:#fff;color:#E2307F;font:700 18px Inter;
  display:flex;align-items:center;justify-content:center;box-shadow:0 8px 18px rgba(150,10,90,.3)}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:56px;background:rgba(120,20,90,.55);color:#fff;
  font:700 18px Inter;letter-spacing:3px;display:flex;align-items:center;justify-content:center;gap:120px}}
</style></head><body><div class="s">{clouds}{sprinkles}
<div class="title">CANDY CARNIVAL</div>
<div class="panel" style="left:140px"><h3>CASCADES</h3><div class="big">x3</div><p>Winning candies pop and new ones fall</p></div>
<div class="board">{board}</div>
<div class="spin"><svg width="86" height="86" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v5h-5"/></svg></div>
<div class="small" style="right:300px;top:560px">AUTO</div><div class="small" style="right:200px;top:600px">+</div><div class="small" style="right:100px;top:560px">&minus;</div>
<div class="bar"><span>DEMO MODE</span><span>5 &times; 5 CLUSTER PAYS</span><span>CONCEPT MOCKUP</span></div>
</div></body></html>"""


def gems_screen():
    cell, gap, size = 70, 6, 8
    win = {(3, 1), (3, 2), (3, 3), (3, 4), (3, 5)}
    rnd = random.Random(21)
    shards = ''
    for x0, flip in ((40, 1), (1560, -1)):
        for _ in range(7):
            h = rnd.uniform(160, 420); w = h * rnd.uniform(0.22, 0.36)
            x = x0 + flip * rnd.uniform(0, 180); y = 900 - rnd.uniform(0, 120)
            tilt = flip * rnd.uniform(-22, 14)
            col = rnd.choice(['#7B4DFF', '#22D3D0', '#B94DFF', '#4D7BFF'])
            shards += (f'<div class="shard" style="left:{x - w / 2:.0f}px;top:{y - h:.0f}px;width:{w:.0f}px;height:{h:.0f}px;'
                       f'transform:rotate({tilt:.0f}deg);background:linear-gradient(90deg,{col}AA,#ffffff55 45%,{col}66 55%,{col}22)"></div>')
    sparkles = ''.join(f'<i style="left:{rnd.uniform(0, 1600):.0f}px;top:{rnd.uniform(0, 860):.0f}px;opacity:{rnd.uniform(.3, .9):.2f}"></i>'
                       for _ in range(60))
    title_shadow = ', '.join([ring(3, '#B07A12', 20), ring(7, '#2A1300', 28), '0 10px 0 #1A0B00', '0 0 40px rgba(255,210,120,.45)'])
    board = board_html(GEMS, size, cell, gap, win, 8, 'sapphire')
    side = cell * size + gap * (size - 1) + 44
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>{font_face()}
body{{margin:0}}
.s{{position:relative;width:1600px;height:900px;overflow:hidden;font-family:Inter;
  background:radial-gradient(ellipse 820px 620px at 50% 46%,#3B1C7A 0%,#1A0B45 55%,#07041A 100%)}}
.shard{{position:absolute;clip-path:polygon(50% 0,100% 18%,100% 100%,0 100%,0 18%);opacity:.75;filter:drop-shadow(0 0 18px #7B4DFF)}}
.s i{{position:absolute;width:4px;height:4px;border-radius:50%;background:#fff;box-shadow:0 0 10px #9DE7FF}}
.title{{position:absolute;top:24px;left:0;right:0;text-align:center;font-family:Cinzel;font-weight:700;font-size:82px;
  letter-spacing:8px;color:#FFE7A3;text-shadow:{title_shadow}}}
.board{{position:absolute;left:50%;top:150px;transform:translateX(-50%);width:{side}px;height:{side}px;box-sizing:border-box;
  padding:22px;border-radius:22px;background:rgba(8,4,28,.72);border:8px solid transparent;
  background-clip:padding-box;box-shadow:0 0 0 8px #C99A3C,0 0 0 11px #5A3A00,0 0 60px rgba(123,77,255,.55);display:grid;
  grid-template-columns:repeat({size},{cell}px);gap:{gap}px}}
.cell{{display:flex;align-items:center;justify-content:center;border-radius:10px;background:rgba(255,255,255,.06);
  box-shadow:inset 0 0 0 1px rgba(255,255,255,.08)}}
.cell.win{{background:rgba(90,200,255,.22);box-shadow:0 0 0 3px #7FE6FF,0 0 22px #54C8FF}}
.panel{{position:absolute;top:300px;width:250px;padding:26px 20px;box-sizing:border-box;border-radius:18px;text-align:center;
  background:rgba(12,6,36,.8);border:3px solid #C99A3C;color:#FFE7A3;box-shadow:0 0 30px rgba(123,77,255,.4)}}
.panel h3{{margin:0;font-family:Cinzel;font-size:28px;letter-spacing:3px}}
.panel p{{margin:8px 0 0;font-size:16px;font-weight:700;color:#C9B6FF}}
.big{{font-family:Cinzel;font-size:70px;color:#fff;text-shadow:0 0 18px #7FE6FF;margin-top:4px}}
.spin{{position:absolute;right:150px;top:360px;width:170px;height:170px;border-radius:50%;
  background:radial-gradient(circle at 40% 35%,#9DE7FF,#2A6BFF 60%,#0B2A7A);border:6px solid #C99A3C;
  box-shadow:0 0 40px rgba(84,200,255,.6);display:flex;align-items:center;justify-content:center}}
.small{{position:absolute;width:74px;height:74px;border-radius:50%;background:rgba(12,6,36,.85);border:3px solid #C99A3C;color:#FFE7A3;
  font:700 18px Inter;display:flex;align-items:center;justify-content:center}}
.bar{{position:absolute;left:0;right:0;bottom:0;height:56px;background:rgba(0,0,0,.55);color:#FFE7A3;border-top:2px solid #5A3A00;
  font:700 18px Inter;letter-spacing:3px;display:flex;align-items:center;justify-content:center;gap:120px}}
</style></head><body><div class="s">{shards}{sparkles}
<div class="title">GEM VAULT</div>
<div class="panel" style="left:140px"><h3>MULTIPLIER</h3><div class="big">x2</div><p>Grows with every cascade</p></div>
<div class="board">{board}</div>
<div class="spin"><svg width="86" height="86" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v5h-5"/></svg></div>
<div class="small" style="right:300px;top:560px">AUTO</div><div class="small" style="right:200px;top:600px">+</div><div class="small" style="right:100px;top:560px">&minus;</div>
<div class="bar"><span>DEMO MODE</span><span>8 &times; 8 CASCADING GRID</span><span>CONCEPT MOCKUP</span></div>
</div></body></html>"""


def hero(items):
    """Several symbols overlapping, for the lobby-tile cut-out. items: (draw, x, y, size)."""
    parts = ''.join(f'<div style="position:absolute;left:{x}px;top:{y}px">{svg(d(f"h{i}"), s)}</div>'
                    for i, (d, x, y, s) in enumerate(items))
    return f'<!doctype html><html><body style="margin:0;background:transparent"><div style="position:relative;width:720px;height:720px">{parts}</div></body></html>'


def main():
    tmp = Path(tempfile.mkdtemp())
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(viewport={'width': 1600, 'height': 900})

        def shot(html, out, w, h, transparent=False):
            f = tmp / (out.stem + '.html')
            f.write_text(html, encoding='utf-8')
            page.set_viewport_size({'width': w, 'height': h})
            page.goto(f.as_uri(), wait_until='networkidle')
            page.evaluate('document.fonts.ready')
            png = tmp / (out.stem + '.png')
            page.screenshot(path=str(png), omit_background=transparent)
            im = Image.open(png)
            im = im.crop(im.getbbox()) if transparent else im.convert('RGB')
            out.parent.mkdir(parents=True, exist_ok=True)
            im.save(out, 'WEBP', quality=86, method=6)
            print(f'{out.relative_to(ROOT)}  {im.size[0]}x{im.size[1]}  {out.stat().st_size // 1024} KB')

        for slug, symbols, screen in (('candy-carnival', CANDY, candy_screen()), ('gem-vault', GEMS, gems_screen())):
            shot(screen, MEDIA / slug / 'screen.webp', 1600, 900)
            for name, draw in symbols:
                html = f'<!doctype html><html><body style="margin:0;background:transparent">{svg(draw("x"), 360)}</body></html>'
                shot(html, MEDIA / slug / f'symbol-{name}.webp', 360, 360, transparent=True)

        draw = dict(CANDY)
        shot(hero([(draw['wrapped'], 330, 330, 360), (draw['lollipop'], 60, 20, 560), (draw['heart'], 20, 400, 260)]),
             CUT / 'candy-hero.webp', 720, 720, transparent=True)
        g = dict(GEMS)
        shot(hero([(g['ruby'], 20, 160, 360), (g['emerald'], 340, 160, 360), (g['diamond'], 150, 260, 440)]),
             CUT / 'gems-hero.webp', 720, 720, transparent=True)
        browser.close()


if __name__ == '__main__':
    main()
