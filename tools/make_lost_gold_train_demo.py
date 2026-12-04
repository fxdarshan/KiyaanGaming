"""Make the public demo of The Lost Gold Train from the playable prototype.

Run from the Website folder:
    python tools/make_lost_gold_train_demo.py "games/The Lost Gold Train/the-lost-gold-train-prototype.html" preview/demos/lost-gold-train/index.html

What changes from the prototype (the game itself and its maths stay the same):
- the demo controls panel is hidden and its scripted spin list is emptied, so every spin is random
- the cheat menu and its hotkeys are removed
- sound files and win banners that were never supplied are dropped from the asset list
  (the game falls back to its built-in sounds and drawn banners, as it does in the prototype)
- the game fills its window with no margin
- the symbol win animations are scaled to 60% and recompressed, to cut the download
Needs Pillow (pip install pillow).
"""
import base64
import io
import re
import sys
from pathlib import Path
from PIL import Image

src, out = Path(sys.argv[1]), Path(sys.argv[2])
html = src.read_text(encoding='utf-8')
size_in = len(html)


def must_sub(pattern, repl, text, count=1, flags=re.S):
    new, n = re.subn(pattern, repl, text, count=count, flags=flags)
    if n == 0:
        raise SystemExit(f'Pattern not found: {pattern[:60]}')
    return new


# 1. Remove the cheats script (cheat button, menu and hotkeys).
html = must_sub(r'<script>\s*/\* src/cheats\.js \*/.*?</script>\s*', '', html)

# 2. Empty the scripted spin list that the demo panel loads on start.
html = must_sub(r"G\.queue = \[\{ type: 'small' \}.*?\];", 'G.queue = [];', html)

# 3. Drop assets that were never supplied, so the page makes no failed requests.
html = must_sub(r'sounds: \{.*?\n  \}', 'sounds: {}', html)
html = re.sub(r"\n\s*\w+:\s*'assets/images/[^']+',?[^\n]*", '', html)

# 4. Smaller win animations. Frame sizes come from the sheet size, so scaling is safe.
def shrink(m):
    key, data = m.group(1), m.group(2)
    im = Image.open(io.BytesIO(base64.b64decode(data)))
    im = im.resize((round(im.width * 0.6), round(im.height * 0.6)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=70, method=6)
    return f"{key}: '{''.join(['data:image/webp;base64,', base64.b64encode(buf.getvalue()).decode()])}'"

html, n = re.subn(r"(sym_\w+_win):\s*'data:image/webp;base64,([A-Za-z0-9+/=]+)'", shrink, html)
print(f'{n} win animations recompressed')

# 5. Fill the window: the prototype leaves a 12 px margin round the game for its panel layout.
html = must_sub(r'Math\.min\(\(r\.width - 24\) / cv\.width, \(r\.height - 24\) / cv\.height\)',
                'Math.min(r.width / cv.width, r.height / cv.height)', html)

# 6. Title and the demo-only styles: game only, sized to the window or the frame it sits in.
html = must_sub(r'<title>[^<]*</title>', '<title>The Lost Gold Train | Free demo | Kiyaan Gaming</title>', html)
DEMO_CSS = """<style>
/* Public demo: game only. */
.panel, .show-panel, .cheat-btn, .cheat-menu, .cheat-chip, .cheat-toast { display: none !important; }
body { background: #0B1220; }
.app, .app.no-panel { grid-template-columns: 1fr !important; grid-template-rows: 1fr !important; height: 100% !important; }
.stage-wrap { height: 100% !important; padding: 0 !important; }
canvas#stage { border-radius: 0; box-shadow: none; }
</style>
</head>"""
html = must_sub(r'</head>', DEMO_CSS, html)

out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(html, encoding='utf-8')
print(f'{out}: {size_in / 1e6:.1f} MB -> {len(html) / 1e6:.1f} MB')
