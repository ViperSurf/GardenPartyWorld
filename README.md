# Garden Party World — Recreation
A faithful recreation of Garden Party World (Asylum Entertainment / OysterWorld, 2008-2013),
built ONLY from assets and evidence in the archival repo (ViperSurf/GardenPartyWorldArchive, private).
This repo is the GAME. The archive repo stays archival-only.
Status: in development. See docs/DESIGN.md for the evidence-based spec.

## Site layout (restructured 2026-12-03)
- `/` — the recreated **website** (gardenpartyworld.com as it was): home, blog, forum, guide, games, parents, shop…
  Its original assets live under `/site-assets/` (renamed from `assets/` so they cannot collide with the game's assets).
- `/play/` — the **game** itself (menu → server select → character pick → world). Its assets live under `/play/assets/`.
- The website's Play button / login button point to `/play/`; the game's HUD has a Home button back to `/`.
- Rebuild the website from the original archive materials with `python3 tools-build-website.py`; check links with `python3 tools-verify-website.py`.
