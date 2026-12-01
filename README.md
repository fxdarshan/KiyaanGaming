# Kiyaan Gaming website

Work in progress: the new website for Kiyaan Gaming, a slot game studio.

## Folders

- `preview/` is the current draft of the site as plain web pages: Home, Games, a page per game, Studio, Contact and Privacy Policy. Game titles, artwork and some text are placeholders.
- `tools/build_preview.py` writes the pages in `preview/`. Edit the game list at the top of that file, then run `python tools/build_preview.py` from this folder.
- `preview/styles.css` holds all colours and fonts.

On the studio computer this folder also holds two things that are not stored on GitHub:

- `docs/`: problem statement, architecture, PRD and implementation plan. These stay off GitHub while this repository is public.
- `games/`: full-size source art supplied for the site. Too large for the web; it is exported at web size before use.

## Publishing

The draft is published from the `gh-pages` branch so it can be opened in a browser and reviewed.
