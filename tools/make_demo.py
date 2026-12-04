"""Make a public demo page from a slot prototype's single-file build.

Run from the Website folder:
    python tools/make_demo.py SOURCE.html preview/demos/<slug>/index.html "Game title"

Examples:
    python tools/make_demo.py "games/The Lost Gold Train/the-lost-gold-train-prototype.html" preview/demos/lost-gold-train/index.html "The Lost Gold Train"
    python tools/make_demo.py "games/X-mas Dolls/x-mas-dolls-prototype.html" preview/demos/x-mas-dolls/index.html "X-mas Dolls"
    python tools/make_demo.py "games/New Year Crackers demo/new-year-crackers-prototype.html" preview/demos/new-year-crackers/index.html "New Year Crackers"

Sources: the dist/*.html single-file builds in the game repositories on GitHub (The-Lost-Gold-Train,
Demo-SLot-Game, 01_New_Year_Crackers), copied into the game folders.

What changes from the prototype (the game itself and its maths stay the same):
- the demo controls panel is hidden and its scripted spin list is emptied, so every spin is random
- the cheat menu, its hotkeys and its scenario links are removed
- every comment is removed from the page's code and styles (they name people, tools and reference games);
  the code itself is not changed (tools/strip_comments.mjs, no compression or renaming)
- sound effects and art that were never supplied (file paths, not embedded) point at an empty file, so the
  page makes no failed requests; the game uses its built-in sounds and drawn art, as in the prototype
- large WebP images (animations, mascot, logo) are recompressed at the same size, to cut the download
- the game fills its window with no margin
Needs Pillow (pip install pillow) and Node.js with terser (npm install terser).
"""
import base64
import io
import re
import subprocess
import sys
import tempfile
from pathlib import Path
from PIL import Image

src, out, title = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
TOOLS = Path(__file__).resolve().parent
html = src.read_text(encoding='utf-8')
size_in = len(html)


def must_sub(pattern, repl, text, count=1, flags=re.S):
    new, n = re.subn(pattern, repl, text, count=count, flags=flags)
    if n == 0:
        raise SystemExit(f'Pattern not found: {pattern[:60]}')
    return new


# 1. Remove the cheats script (cheat button, menu, hotkeys, scenario links).
html = must_sub(r'<script>\s*/\* src/cheats\.js \*/.*?</script>\s*', '', html)

# 2. Empty the scripted spin list if the demo panel loads one on start (older builds did).
html = re.sub(r"G\.queue = \[\{ type: .*?\];", 'G.queue = [];', html, count=1, flags=re.S)

# 3. Assets that were never supplied: point them at an empty file, so they fail to load without a request
#    and the game uses its built-in stand-in, exactly as when the file is missing.
html = re.sub(r"'assets/(images|audio)/[^']+'", "'data:,'", html)

# 4. Recompress large WebP images at the same pixel size (frame sizes come from the sheet size).
def shrink(m):
    key, data = m.group(1), m.group(2)
    raw = base64.b64decode(data)
    im = Image.open(io.BytesIO(raw))
    if getattr(im, 'n_frames', 1) > 1:
        return m.group(0)
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=70, method=6)
    if buf.tell() >= len(raw):
        return m.group(0)
    return f"{key}: 'data:image/webp;base64,{base64.b64encode(buf.getvalue()).decode()}'"

html, n = re.subn(r"(\w+):\s*'data:image/webp;base64,([A-Za-z0-9+/=]{400000,})'", shrink, html)
print(f'{n} large images checked')

# 5. Fill the window: the prototype leaves a 12 px margin round the game for its panel layout.
html = must_sub(r'Math\.min\(\(r\.width - 24\) / cv\.width, \(r\.height - 24\) / cv\.height\)',
                'Math.min(r.width / cv.width, r.height / cv.height)', html)

# 6. Remove every comment. Embedded files are swapped for short tokens first, so the JavaScript
#    tool only reads code; then they are put back.
blobs = []
def stash(m):
    blobs.append(m.group(0))
    return f'__BLOB_{len(blobs) - 1}__'

html = re.sub(r'data:[a-z]+/[a-z0-9.+-]+;base64,[A-Za-z0-9+/=]+', stash, html)
html = re.sub(r'<!--.*?-->', '', html, flags=re.S)
html = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + re.sub(r'/\*.*?\*/', '', m.group(2), flags=re.S) + m.group(3), html, flags=re.S)

def strip_script(m):
    with tempfile.TemporaryDirectory() as tmp:
        a, b = Path(tmp) / 'in.js', Path(tmp) / 'out.js'
        a.write_text(m.group(2), encoding='utf-8')
        subprocess.run(['node', str(TOOLS / 'strip_comments.mjs'), str(a), str(b)], check=True)
        return m.group(1) + '\n' + b.read_text(encoding='utf-8') + '\n' + m.group(3)

html = re.sub(r'(<script>)(.*?)(</script>)', strip_script, html, flags=re.S)
html = re.sub(r'__BLOB_(\d+)__', lambda m: blobs[int(m.group(1))], html)
# An unused config table in the book-style builds lists the reference game's symbol names.
html = re.sub(r'refSymbol:\{[^}]*\},', '', html)

# 7. Title and the demo-only styles: game only, sized to the window or the frame it sits in.
html = must_sub(r'<title>[^<]*</title>', f'<title>{title} | Free demo | Kiyaan Gaming</title>', html)
DEMO_CSS = """<style>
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
