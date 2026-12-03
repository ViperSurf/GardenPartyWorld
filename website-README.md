# Garden Party World — Website Recreation

A faithful recreation of **gardenpartyworld.com**, built *on top of the original
materials* held in the archive repo (`GardenPartyWorldArchive`): the raw Wayback
HTML captures, the site's own CSS/JS/images from Bara's FINDS, the blog uploads,
the MHTML-embedded assets, and the surviving original SWFs. Original markup,
CSS and layout are kept as-is wherever they exist; the builder
([`build.py`](build.py)) only rewrites URLs to local relative paths and fills
the holes listed below. Nothing was redesigned.

**136 pages, 351 asset files (~19 MB).** Open `index.html` in a browser, or
serve the folder (`python3 -m http.server`) — the Ruffle Flash player loads
from CDN, so the home page and games need network access for that one script.

## Layout

| Path | What |
|---|---|
| `index.html` | Home (2010 design) |
| `news / faqs / parents / rules / contact / terms / privacy / login / membership / leaders / signup / register` | Main site pages |
| `guide / user-guide / guide-main / tutorial / howto / tutorials` | The GardenParty Information Guide set |
| `shop / invite / friends / links / reviews / support / stuff / survey` | Secondary pages |
| `games.html` | Games page — original 2010 shell, with the two surviving mini-games embedded |
| `blog/` | WordPress blog: index, page 2, **all 53 captured posts**, 20 month archives, 6 category and 3 tag pages |
| `forum/` | phpBB forum: index, memberlist, search, 10 forum views, 11 topic views |
| `assets/` | Every original image/CSS/JS/font/SWF, at its original path (`images/`, `inc/`, `stuff/GardenParty.ttf`, `Blog/wp-content/…`, …) |

## Era choices (per page)

The canonical era is the **2010-10-20 crawl** — the fullest single-day capture
of the site, and the source of the home page and every main section page
(news, faqs, parents, rules, contact, terms, privacy, login, membership,
leaders). Pages that only survive from other crawls use the closest complete
capture, stated here so nothing is silently mixed:

- Home + main sections: **2010-10-20** (signup: 2010-10-07; register: 2010-05-23;
  stuff: 2010-05-08; survey: 2010-06-08)
- Games page shell: **2010-04-24**
- Guide set (guide, user-guide, guide-main, tutorial): **Jan–Feb 2009** — the
  guide was only ever captured in the 2008/09 design (howto: 2008-12-19;
  tutorials: 2008-09-09)
- Shop, invite, friends, links, reviews, support: **2009-01-06** crawl
- Blog index: **2009-01-06** (the blog front page); page 2: 2010-03-16.
  Each of the 53 posts uses its capture closest to 2010 (the 2010-03-15,
  2010-07-25 and 2010-11-26 crawls cover most; a few posts only survive in
  2009, 2013 or 2015 captures and keep those eras' blog sidebars)
- Forum: index **2010-03-29**, forum/topic views **2010-04-01**,
  memberlist 2010-07-10, search 2010-05-09

## How the Flash was handled

- **Home page:** the centre of the 2010 home page was the game loader. The
  *original* 1,260-byte `Holder.swf` is embedded there with
  [Ruffle](https://ruffle.rs) (CDN) at the original 790×510 size. The client it
  tried to load (`WowGarden.swf`) was never archived, so the player is wrapped
  in a link to the recreation (`../index.html`).
- **Games page:** the original page loaded the same missing client. In its
  shell, the two mini-games that *do* survive as original SWFs are embedded
  with Ruffle: **Busy Bee** (`GardenParty_-_BusyBee.swf`) and **Jet Mission**
  (`JetPackGame_3_.swf`), the Kongregate copies from the archive.
- **Login page:** the original form posted to the long-gone game server. The
  form is untouched; one clearly-marked button was added under it —
  “▶ Play Garden Party World” → `../index.html` (the recreation).
- The 2011/12 design's Flash pieces (`gp_nav.swf`, `GP-home.swf`, `kids.swf`,
  `gp_ambient.swf`, `BackgroundHQ.swf`) are preserved in `assets/` at their
  original names; the pages in this recreation are the image-button 2010/2009
  designs and don't need them.
- Traced SVG logos from the archive's pilot are in `assets/svg/` as a
  supplement; no page needed them (the original PNG/GIF logos all survive).

## Substitutions (closest original asset, never invented art)

1. `inc/light/js/scriptaculous.js` — restored from the FINDS file
   `scriptaculous__q64b440baa288.js`; its header confirms it is the
   script.aculo.us v1.7.1_beta2 loader the pages request.
2. `images/samdelion.gif` — filled from `Blog/wp-content/uploads/2009/08/samdelion.gif`
   (the same original signature image; the `/images/` copy was never captured).
3. `favicon.ico` — no favicon survives anywhere; the tab icon is the original
   `images/home/GP_home_mark1.png` site mark.
4. 2 blog images — full-size upload never captured; the WordPress `-WxH`
   thumbnail *of the same image* fills the name.
5. `inc/js/jquery-1.3.2.js` — not captured; filled with the site's own
   jquery-1.4.2.js, the version later captures of the same pages load.
6. `screens/{disco,lagoon,paint,falls,jigsaw}.jpg` — the Stuff-page gallery
   files were never captured under those names; filled with original art of
   the same locations (FINDS room screenshots; the Jigsaw Junction clean
   plate). `screens/PicShopCold.jpg` is the genuine FINDS original.
7. 578 internal links pointed at pages that were never captured (WordPress
   post 1, phpBB posting/profile screens, …) and now land on their section
   index instead of a 404.

## Honest gaps — what could not be sourced anywhere

Verification: all 136 pages return HTTP 200 locally, and 7,097 local
references were machine-checked. **196 unique referenced files exist in no
source we hold** (the archive, FINDS v1–v3, Wayback, Kongregate):

- **95 blog upload images** (mostly 2009–2010 post photos: `fer1.jpg`,
  `28nov.jpg`, the samdelion series, competition entries…). Wayback captured
  the posts but not these uploads; they are the single biggest hole and show
  as empty image frames inside otherwise complete posts.
- **48 smilies / theme icons** — the phpBB smiley set, most WordPress smilies
  (only `icon_smile`/`icon_biggrin` survive), lightwindow `images2/` and
  `inc/light/images/black-70.png` theme bits.
- **27 phpBB theme files & endpoints** — the forum's prosilver theme was
  never captured (every Wayback CDX row for it is a 302), so forum pages
  render as unstyled-but-complete phpBB HTML; `style.php`, `download/file.php`
  and `forum_fn.js` are likewise absent.
- **20 site icon/notification graphics** — `images/home/notificate_*.png`,
  `images/Icons/*` (ArtHat, DanceFloor, FishHat, GSpaceCostume),
  `freeGardener.png`, `popup_background.gif` (the lightwindow backdrop), the
  `home/_top/_mid/_btm.png` frame set.
- **8 newsletter images** (2011) and **3 desktop wallpapers**
  (`GP1024x768 / GP1280x1024 / GP1440x900.png`).
- **4 JS files** — `inc/js/faq.js`, `inc/caller.js`, `inc/rollover.js`,
  `scripts/functions.js`. Impact is small: the FAQ page's content is fully
  present in the HTML; only its toggle animation is lost.
- A handful of 2012-design background GIFs (`bg-featureleft/right.gif`,
  `fora-nav.gif`, the WP theme's `frame-mid.png`, `icon/{mail,hear,mute}15.png`,
  `iepngfix.htc`) referenced by the few 2012/13-era blog captures.

Screenshot verification note: the sandbox's Chromium is policy-gated and
could not be run headlessly from the build environment, so verification was
HTTP status + full reference-resolution + title/DOM checks rather than
pixel screenshots. The pages are the site's own HTML/CSS, so rendering
follows the original design wherever the assets above exist.

## Rebuilding

```
python3 build.py    # reassembles everything from the archive repo
python3 verify.py   # reference checker (per-ref detail)
```

`build.py` expects the archive repo at `~/workspace/projects/garden-party-world-archive`.

## Layout note (2026-12-03 restructure)
This site now lives at the repo root (`/` = website home), not under `website/`.
Its assets are at `/site-assets/` and the game lives at `/play/`; Play links point
to `play/`, and the game's Home button points back to `/`.
