# Kiyaan Gaming website

Work in progress: the new website for Kiyaan Gaming, a slot game studio.

## Folders

- `preview/` is the current draft of the site as plain web pages: Home, Games, a page per game, Studio, Contact and Privacy Policy. Game titles, artwork and some text are placeholders.
- `tools/build_preview.py` writes the pages in `preview/`. Edit the game list at the top of that file, then run `python tools/build_preview.py` from this folder.
- `preview/styles.css` holds all colours and fonts.
- `tools/make_lobby_tiles.py` draws the lobby tiles (one character, the game name or the game's own title art at the bottom) from the cut-outs in `art/cutouts/` and the fonts in `art/fonts/`. Add a game to its list and run it.
- `tools/export_new_year_crackers.py` exports the New Year Crackers screens and symbols at web size.
- `tools/export_3_riches_pharaohs.py` exports the 3 Riches Pharaohs screens and symbols at web size, and the two layers of its lobby tile (the red pharaoh and the game title) into `art/cutouts/`.
- `tools/export_lost_gold_train.py` takes The Lost Gold Train's art out of its single-file build (`dist/the-lost-gold-train-prototype.html` in the game's repository, copied into `games/The Lost Gold Train/`), crops two captured game screens, and writes the screens, symbols and tile layers.
- `tools/make_banners.py` draws the home slideshow banners for The Lost Gold Train, X-mas Dolls and 3 Riches Pharaohs from the art in `art/banners/` (logo and headline on the left, game art on the right, in the style of the New Year Crackers banner). Every game with `banner_art` in `build_preview.py` gets a slide; playable demos come first; slides change every 10 seconds (`site.js`).
- `tools/make_demo.py` makes a public demo in `preview/demos/<slug>/` from a prototype's single-file build: demo controls, cheats and code comments removed, every spin random, large images recompressed. It needs Node.js: run `npm install` once in this folder.
- `tools/export_x_mas_dolls.py` exports the X-mas Dolls screens, symbols and tile layers from its single-file build (`dist/x-mas-dolls-prototype.html` in the Demo-SLot-Game repository, copied into `games/X-mas Dolls/`).

- `docs/`: problem statement, architecture, implementation plan and the earlier PRD.

On the studio computer this folder also holds `games/`: full-size source art supplied for the site. It is too large for the web and is not stored on GitHub; it is exported at web size before use.

## Publishing

The draft is published from the `gh-pages` branch so it can be opened in a browser and reviewed.

## Preview styles (temporary)

The preview has ten looks, picked with the **Preview style** bar at the top of every page: the original navy site and the nine home page directions from the design canvas (Warm Earth, Neon Glass, Leaf & Clay, Soft Clay, Ultraviolet, Paper Landscape, Dreamscape, Peach & Steel, Lavender Clay).

- The choice is remembered across pages (in the browser's local storage). A link with `?style=<key>` opens the site in that style, for example `index.html?style=warm`. Keys: original, warm, neon, leaf, softclay, ultraviolet, paper, dream, peach, lavender.
- Every style shares the same simple pages. The home page is the banner slideshow (with previous and next buttons), the games, a short studio note and the enquiry box. Each style changes the colours, fonts, buttons, cards, banner frame and backgrounds, keeping the signature look of its mockup.
- `art/styles/<key>.dc.html` are the original mockups from the design canvas, kept for reference. `tools/style_themes.py` holds each style (`TOKENS` for colours and fonts, `EXTRA` for its rules) and writes `preview/themes.css`.
- **Once a style is chosen:** keep that one, then remove the rest: the other entries in `THEMES`, `TOKENS` and `EXTRA`, the style bar and head script in `build_preview.py`, and the style-bar block at the end of `preview/site.js`.
