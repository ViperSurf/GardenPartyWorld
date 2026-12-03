#!/usr/bin/env python3
"""
Garden Party World — website recreation builder.

Assembles the website (repo root) from the ORIGINAL harvested materials in the archive repo:
raw Wayback captures (02_wayback/html), original images (02_wayback/images),
FINDS site tree (inc/css/js, images, stuff/font), blog uploads, MHTML-embedded
assets, and the Kongregate SWFs. Original markup/CSS is kept as-is; only
URLs are rewritten to local relative paths and the dead Flash game loader is
replaced by a Ruffle player (see README.md for era choices and gaps).

Run:  python3 tools-build-website.py   (from the repo root)
"""
import glob, json, os, re, shutil, sys, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))  # repo root
ARCH = os.path.expanduser("~/workspace/projects/garden-party-world-archive")
HTML_DIR = os.path.join(ARCH, "02_wayback/html")
IMG_DIR = os.path.join(ARCH, "02_wayback/images")
FINDS_WWW = os.path.join(ARCH, "01_originals_from_user/extracted/GardenPartyWorld FINDS/www.gardenpartyworld.com")
FINDS_ROOT = os.path.join(ARCH, "01_originals_from_user/extracted/GardenPartyWorld FINDS")
BLOG_UP = os.path.join(ARCH, "02_wayback/blog_uploads")
MHTML_DIR = os.path.join(ARCH, "01_originals_from_user/mhtml_parsed")
KONG = os.path.join(ARCH, "03_web_live/kongregate")
OUT = HERE
ASSETS = os.path.join(OUT, "site-assets")  # renamed from assets/ so it cannot collide with play/assets/

LOG = {"substitutions": [], "gaps": [], "pages": []}

# ---------------------------------------------------------------- assets ----
def copy_file(src, dst):
    if os.path.exists(dst):
        return
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)

def build_assets():
    if os.path.isdir(ASSETS):
        shutil.rmtree(ASSETS)
    os.makedirs(ASSETS)
    # 1. FINDS original site tree (inc/, images/, stuff/ incl. GardenParty.ttf)
    for root, _dirs, files in os.walk(FINDS_WWW):
        for f in files:
            src = os.path.join(root, f)
            rel = os.path.relpath(src, FINDS_WWW)
            copy_file(src, os.path.join(ASSETS, rel))
    # scriptaculous.js was saved in FINDS under a mangled name; content header
    # confirms it is script.aculo.us v1.7.1_beta2 loader.
    mangled = os.path.join(ASSETS, "inc/light/js/scriptaculous__q64b440baa288.js")
    if os.path.exists(mangled):
        shutil.copyfile(mangled, os.path.join(ASSETS, "inc/light/js/scriptaculous.js"))
        LOG["substitutions"].append(
            "inc/light/js/scriptaculous.js restored from FINDS file "
            "scriptaculous__q64b440baa288.js (verified script.aculo.us v1.7.1_beta2 by its header comment)")
    # 2. FINDS root-level stylesheets/scripts (2008-era pages link /style.css etc.)
    for f in ["main.css", "style.css", "gpstyle.css", "gpwstyles.css", "admin.css", "swf.js"]:
        src = os.path.join(FINDS_ROOT, f)
        if os.path.exists(src):
            copy_file(src, os.path.join(ASSETS, f))
    # root CSS captured from the live site in 2018 (css02.css / main.css / lightwindow.css at /)
    for cap, name in [("20181117165054_gardenpartyworld.com_css02.css", "css02.css"),
                      ("20181117165055_gardenpartyworld.com_main.css", "main_root.css"),
                      ("20181117165056_gardenpartyworld.com_lightwindow.css", "lightwindow_root.css")]:
        src = os.path.join(HTML_DIR, cap)
        if os.path.exists(src):
            copy_file(src, os.path.join(ASSETS, name))
    # 3. Wayback image harvest: filename = <14-digit ts>_<path with __ for />
    for fn in os.listdir(IMG_DIR):
        m = re.match(r"^\d{14}_(.*)$", fn)
        if not m:
            continue
        rel = m.group(1).replace("__", "/")
        copy_file(os.path.join(IMG_DIR, fn), os.path.join(ASSETS, rel))
    # 4. Blog uploads -> Blog/wp-content/uploads/YYYY/MM/file
    for root, _dirs, files in os.walk(BLOG_UP):
        for f in files:
            if f.endswith(".csv"):
                continue
            src = os.path.join(root, f)
            rel = os.path.relpath(src, BLOG_UP)
            copy_file(src, os.path.join(ASSETS, "Blog/wp-content/uploads", rel))
    # 5. MHTML-embedded assets (fills e.g. the WordPress theme style.css)
    for man in glob.glob(os.path.join(MHTML_DIR, "*.manifest.json")):
        try:
            data = json.load(open(man))
        except Exception:
            continue
        stem = os.path.basename(man).replace(".manifest.json", "")
        fdir = os.path.join(MHTML_DIR, stem + "_files")
        for part in data.get("parts", []):
            if part.get("role") != "embedded":
                continue
            loc = part.get("content_location", "")
            m = re.search(r"web\.archive\.org/web/\d+[a-z_]*_/https?://(?:www\.)?gardenpartyworld\.com/(.*)$", loc)
            if not m:
                continue  # Wayback chrome / third-party, not site content
            rel = urllib.parse.unquote(m.group(1)).split("?")[0]
            saved = os.path.join(fdir, part.get("saved_as", ""))
            if os.path.exists(saved) and rel and not rel.endswith("/"):
                copy_file(saved, os.path.join(ASSETS, rel))
    # 5b. Same original images at their second original path: 2013-era blog
    # posts reference the author signature as /images/samdelion.gif (it also
    # lives at Blog/wp-content/uploads/2009/08/samdelion.gif).
    sig = os.path.join(ASSETS, "Blog/wp-content/uploads/2009/08/samdelion.gif")
    if os.path.exists(sig):
        copy_file(sig, os.path.join(ASSETS, "images/samdelion.gif"))
        LOG["substitutions"].append(
            "images/samdelion.gif filled from Blog/wp-content/uploads/2009/08/samdelion.gif "
            "(same original image; the /images/ path copy was never captured)")
    # No favicon was ever captured; use the original GP home mark image so the
    # browser tab icon is a genuine site asset rather than a hole.
    mark = os.path.join(ASSETS, "images/home/GP_home_mark1.png")
    if os.path.exists(mark):
        copy_file(mark, os.path.join(ASSETS, "favicon.ico"))
        LOG["substitutions"].append(
            "favicon.ico: no original favicon survives; substituted the original "
            "images/home/GP_home_mark1.png site mark")
    # 6. Flash: the original 1,260-byte Holder loader + website SWFs + games
    holder = os.path.join(FINDS_ROOT, "gardenpartyworld.swf")
    if os.path.exists(holder):
        copy_file(holder, os.path.join(ASSETS, "Game2/Holder.swf"))
        copy_file(holder, os.path.join(ASSETS, "Holder.swf"))
    for fn in os.listdir(os.path.join(ARCH, "02_wayback/swf")):
        m = re.match(r"^\d{14}_(.*)$", fn)
        if m:
            copy_file(os.path.join(ARCH, "02_wayback/swf", fn),
                      os.path.join(ASSETS, "swf", m.group(1).replace("__", "/")))
    for f in ["GardenParty_-_BusyBee.swf", "JetPackGame_3_.swf"]:
        src = os.path.join(KONG, f)
        if os.path.exists(src):
            copy_file(src, os.path.join(ASSETS, "games", f))
    # 6b. WordPress full-size images whose only surviving copy is the WP
    # thumbnail variant (foo-300x193.jpg): same original image, smaller.
    uproot = os.path.join(ASSETS, "Blog/wp-content/uploads")
    n_variant = 0
    for root, _d, files in os.walk(uproot):
        for f in files:
            m = re.match(r"^(.*)-\d+x\d+(\.\w+)$", f)
            if m:
                base = os.path.join(root, m.group(1) + m.group(2))
                if not os.path.exists(base):
                    shutil.copyfile(os.path.join(root, f), base)
                    n_variant += 1
    if n_variant:
        LOG["substitutions"].append(
            f"{n_variant} blog upload images: full-size original never captured; "
            "the WordPress-generated -WxH thumbnail of the same image fills the name")
    # 6c. Root-level website SWFs (the 2011/12 design referenced /gp_nav.swf etc.)
    swfdir = os.path.join(ARCH, "02_wayback/swf")
    by_base = {}
    for fn in os.listdir(swfdir):
        m = re.match(r"^\d{14}_(.*\.swf)$", fn)
        if m and "__" not in m.group(1):
            by_base.setdefault(m.group(1), []).append(fn)
    for base, caps in by_base.items():
        copy_file(os.path.join(swfdir, sorted(caps)[-1]), os.path.join(ASSETS, base))
    # 6d. jquery-1.3.2.js was never captured; the site's own jquery-1.4.2.js
    # (which later captures of the same pages use) fills the name.
    jq = os.path.join(ASSETS, "inc/js/jquery-1.4.2.js")
    if os.path.exists(jq):
        copy_file(jq, os.path.join(ASSETS, "inc/js/jquery-1.3.2.js"))
        LOG["substitutions"].append(
            "inc/js/jquery-1.3.2.js: not captured; filled with the site's own "
            "jquery-1.4.2.js (the version later captures of the same pages load)")
    # 6e. The Stuff page's /screens/ gallery: those screenshots were never
    # captured, but FINDS/clean-plate art of the same locations survives.
    finds_assets = os.path.join(ARCH, "01_originals_from_user/extracted/GardenPartyWorld FINDS/GardenPartyWorldAssets")
    plates = os.path.join(ARCH, "12_clean_plates")
    screens_map = {
        "disco.jpg": os.path.join(finds_assets, "GPW_RoomDisco.png"),
        "lagoon.jpg": os.path.join(finds_assets, "GPW_RoomLazyLagoon.png"),
        "paint.jpg": os.path.join(finds_assets, "GPW_RoomPaint.png"),
        "falls.jpg": os.path.join(plates, "jigsaw_junction.png"),
        "jigsaw.jpg": os.path.join(plates, "jigsaw_junction.png"),
    }
    try:
        from PIL import Image
        for name, src in screens_map.items():
            dst = os.path.join(ASSETS, "screens", name)
            if os.path.exists(src) and not os.path.exists(dst):
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                Image.open(src).convert("RGB").save(dst, "JPEG", quality=88)
        # PicShopCold.jpg survives under its own name in FINDS — a true original.
        pic = os.path.join(finds_assets, "PicShopCold.jpg")
        if os.path.exists(pic):
            copy_file(pic, os.path.join(ASSETS, "screens/PicShopCold.jpg"))
        LOG["substitutions"].append(
            "screens/{disco,lagoon,paint,falls,jigsaw}.jpg: the Stuff-page gallery "
            "screenshots were never captured under those names; filled with original "
            "art of the same locations (FINDS room screenshots / the Jigsaw Junction "
            "clean plate). screens/PicShopCold.jpg IS the original FINDS file of that name")
    except Exception as e:
        LOG["gaps"].append(f"screens substitution failed: {e}")
    # 7. Traced SVG logos (pilot) — supplementary, originals were Flash/PNG
    svgdir = os.path.join(ARCH, "07_recreation_svg/pilot")
    if os.path.isdir(svgdir):
        for f in os.listdir(svgdir):
            if f.endswith(".svg"):
                copy_file(os.path.join(svgdir, f), os.path.join(ASSETS, "svg", f))
    # 8. Rewrite absolute paths inside copied CSS so backgrounds resolve
    for root, _dirs, files in os.walk(ASSETS):
        for f in files:
            if not f.endswith(".css"):
                continue
            p = os.path.join(root, f)
            rel = os.path.relpath(ASSETS, root)  # e.g. ../.. from inc/css
            prefix = "" if rel == "." else rel.replace(os.sep, "/") + "/"
            txt = open(p, encoding="utf-8", errors="ignore").read()
            # FINDS copies of these stylesheets were themselves saved from
            # Wayback replays and contain web.archive.org-rewritten URLs.
            txt = re.sub(r"https?://web\.archive\.org/web/\d+[a-z_]*_/https?:/{1,2}(?:www\.)?gardenpartyworld\.com/", "/", txt)
            txt = re.sub(r"(?:\.\./)+web/\d+[a-z_]*_/https?:/{1,2}(?:www\.)?gardenpartyworld\.com/", "/", txt)
            txt = re.sub(r"/web/\d+[a-z_]*_/https?:/{1,2}(?:www\.)?gardenpartyworld\.com/", "/", txt)
            txt = re.sub(r"https?://(?:www\.)?gardenpartyworld\.com/", "/", txt)
            new = re.sub(r"url\(\s*(['\"]?)/(images|inc|stuff|media|Blog)/",
                         lambda m: f"url({m.group(1)}{prefix}{m.group(2)}/", txt)
            new = re.sub(r"@import\s+(['\"])/(images|inc|stuff|media|Blog)/",
                         lambda m: f"@import {m.group(1)}{prefix}{m.group(2)}/", new)
            if new != txt:
                open(p, "w", encoding="utf-8").write(new)

# ----------------------------------------------------------------- pages ----
def pick(patterns):
    """Return the first existing capture in HTML_DIR matching glob patterns."""
    for pat in patterns:
        hits = sorted(glob.glob(os.path.join(HTML_DIR, pat)))
        if hits:
            return hits[0]
    return None

# output rel path -> (capture glob patterns, era note)
ROOT_PAGES = {
    "index.html":      (["20101020051101_*"], "2010-10-20"),
    "news.html":       (["20101020082558_*"], "2010-10-20"),
    "faqs.html":       (["20101020073516_*"], "2010-10-20"),
    "parents.html":    (["20101020075456_*"], "2010-10-20"),
    "rules.html":      (["20101020080453_*"], "2010-10-20"),
    "contact.html":    (["20101020081715_*"], "2010-10-20"),
    "terms.html":      (["20101020082418_*"], "2010-10-20"),
    "privacy.html":    (["20101020083635_*"], "2010-10-20"),
    "login.html":      (["20101020080826_*"], "2010-10-20"),
    "membership.html": (["20101020150652_*"], "2010-10-20"),
    "leaders.html":    (["20101020160114_*"], "2010-10-20"),
    "signup.html":     (["20101007070027_*signup3*"], "2010-10-07"),
    "register.html":   (["20100523061234_*Register.html"], "2010-05-23"),
    "guide.html":      (["20090106162611_*guide-home*"], "2009-01-06"),
    "user-guide.html": (["20090106171748_*user-guide*"], "2009-01-06"),
    "guide-main.html": (["20090208163500_*_guide.php"], "2009-02-08"),
    "tutorial.html":   (["20090208163838_*tutorial*"], "2009-02-08"),
    "howto.html":      (["20081219201753_*howto*"], "2008-12-19"),
    "tutorials.html":  (["20080909104457_*turorials*"], "2008-09-09"),
    "shop.html":       (["20090106162024_*shop*"], "2009-01-06"),
    "invite.html":     (["20090106161057_*invite*"], "2009-01-06"),
    "friends.html":    (["20090106164119_*friends*"], "2009-01-06"),
    "links.html":      (["20090106161534_*links*"], "2009-01-06"),
    "reviews.html":    (["20090106170322_*reviews*"], "2009-01-06"),
    "support.html":    (["20090106172541_*support*", "20080910000225_*support*"], "2009-01-06"),
    "stuff.html":      (["20100508180255_*stuff*"], "2010-05-08"),
    "survey.html":     (["20100608095834_*survey*"], "2010-06-08"),
    "games.html":      (["20100424192448_*Game.html"], "2010-04-24"),
}

# original path (no leading slash, no query) -> output rel path
PATH_MAP = {
    "": "index.html", "index.php": "index.html", "index.html": "index.html",
    "news.php": "news.html", "faqs.php": "faqs.html", "parents.php": "parents.html",
    "rules.php": "rules.html", "contact.php": "contact.html", "terms.php": "terms.html",
    "privacy.php": "privacy.html", "login.php": "login.html",
    "membership.php": "membership.html", "membership2.php": "membership.html",
    "leaders.php": "leaders.html", "signup3.php": "signup.html", "signup2.php": "signup.html",
    "Register.html": "register.html", "register.html": "register.html",
    "guide-home.php": "guide.html", "user-guide.php": "user-guide.html",
    "guide.php": "guide-main.html", "tutorial.php": "tutorial.html",
    "howto.php": "howto.html", "turorials.php": "tutorials.html", "tutorials.php": "tutorials.html",
    "shop.php": "shop.html", "invite.php": "invite.html", "friends.php": "friends.html",
    "links.php": "links.html", "reviews.php": "reviews.html", "support.php": "support.html",
    "stuff.php": "stuff.html", "survey.php": "survey.html",
    "Game.html": "games.html", "game.html": "games.html", "Game.php": "games.html",
    "Blog": "blog/index.html", "Blog/": "blog/index.html", "blog": "blog/index.html",
    "blog/": "blog/index.html", "Blog/index.php": "blog/index.html",
    "Forum": "forum/index.html", "Forum/": "forum/index.html",
    "Forum/index.php": "forum/index.html", "forum/index.php": "forum/index.html",
    "Forum/memberlist.php": "forum/memberlist.html",
    "Forum/search.php": "forum/search.html",
    "Game": "games.html", "Register": "register.html", "Register/": "register.html",
    "signup.php": "signup.html", "account.php": "login.html",
    "forgot_password.php": "login.html", "accounts.php": "login.html",
    "leader_board.php": "leaders.html", "news_right.php": "news.html",
    "signup.php.": "signup.html",
}
ROOT_CSS = {"style.css", "main.css", "gpstyle.css", "gpwstyles.css", "admin.css", "css02.css"}
ASSET_PREFIXES = ("images/", "inc/", "stuff/", "media/", "Blog/wp-content/",
                  "Game2/", "Register/", "swf/", "games/", "svg/", "screens/")
ROOT_SWF = {"gp_nav.swf", "GP-home.swf", "kids.swf", "gp_ambient.swf",
            "BackgroundHQ.swf", "Holder.swf"}

WP_SERVICE = {"Blog/xmlrpc.php", "Blog/wp-trackback.php", "Blog/wp-comments-post.php",
              "Blog/wp-login.php", "Blog/wp-includes/wlwmanifest.xml", "labels.rdf"}

def map_url(raw, page_dir):
    """Map an original site URL to a local relative URL, or None to leave as-is."""
    if raw is None:
        return None
    u = raw.strip()
    frag = ""
    if "#" in u:
        u, _, frag = u.partition("#")
        frag = "#" + frag
    if not u or u.startswith(("#", "mailto:", "javascript:", "data:")):
        return None
    u = re.sub(r"^https?://(?:www\.|playden\.|ww1\.)?gardenpartyworld\.com", "", u)
    u = u.replace("&amp;", "&")
    if u.startswith(("http://", "https://", "//")):
        return None  # external
    path, _, query = u.partition("?")
    path = path.lstrip("/")
    while path.startswith(("./", "../")):
        path = path[2:] if path.startswith("./") else path[3:]
    if path in ROOT_SWF:
        return rel("assets/" + path, page_dir)
    if path in WP_SERVICE:
        # WordPress service endpoints (xmlrpc, trackbacks, comment posting) —
        # never page content; restore the original absolute URL untouched.
        return "http://www.gardenpartyworld.com/" + path
    qs = urllib.parse.parse_qs(query)
    # phpBB links are relative to /Forum/ (bare filenames)
    if page_dir == "forum":
        if path == "viewforum.php" and "f" in qs:
            return rel(f"forum/viewforum-{qs['f'][0]}.html", page_dir)
        if path == "viewtopic.php":
            if "f" in qs and "p" in qs:
                return rel(f"forum/viewtopic-{qs['f'][0]}-{qs['p'][0]}.html", page_dir)
            return rel("forum/index.html", page_dir)
        if path in ("index.php", ""):
            return rel("forum/index.html", page_dir)
        if path == "memberlist.php":
            return rel("forum/memberlist.html", page_dir)
        if path == "search.php":
            return rel("forum/search.html", page_dir)
        if path in ("viewforum.php", "faq.php", "ucp.php", "posting.php"):
            return rel("forum/index.html", page_dir)
    # WordPress blog routing
    if path in ("Blog", "Blog/", "Blog/index.php", "blog", "blog/", "blog/index.php"):
        if "p" in qs:
            return rel(f"blog/post-{qs['p'][0]}.html", page_dir)
        if "m" in qs:
            return rel(f"blog/month-{qs['m'][0]}.html", page_dir)
        if "cat" in qs:
            return rel(f"blog/cat-{qs['cat'][0]}.html", page_dir)
        if "paged" in qs:
            return rel("blog/page-2.html", page_dir)
        if "feed" in qs:
            return rel("blog/index.html", page_dir)
        return rel("blog/index.html", page_dir)
    # phpBB forum routing
    if path in ("Forum/viewforum.php", "forum/viewforum.php") and "f" in qs:
        return rel(f"forum/viewforum-{qs['f'][0]}.html", page_dir)
    if path in ("Forum/viewtopic.php", "forum/viewtopic.php"):
        if "f" in qs and "p" in qs:
            return rel(f"forum/viewtopic-{qs['f'][0]}-{qs['p'][0]}.html", page_dir)
        return rel("forum/index.html", page_dir)
    if path in PATH_MAP:
        return rel(PATH_MAP[path], page_dir)
    if path in ROOT_CSS:
        return rel("assets/" + path, page_dir)
    if any(path.startswith(p) for p in ASSET_PREFIXES):
        return rel("assets/" + path, page_dir)
    if path == "favicon.ico":
        return rel("assets/favicon.ico", page_dir)
    return None

def rel(target, page_dir):
    if page_dir in ("", "."):
        return target
    depth = page_dir.count("/") + 1
    return "../" * depth + target

ATTR_RE = re.compile(r"(\b(?:href|src|action|background)\s*=\s*)(\"([^\"]*)\"|'([^']*)')", re.I)

def rewrite(html, page_dir):
    # 0. absolute self-URLs -> root-relative so the rules below catch them
    #    (bare domain mentions in prose have no trailing path and stay intact)
    #    Some later captures were saved WITH Wayback-rewritten URLs; unwrap those first.
    html = re.sub(r"https?://web\.archive\.org/web/\d+[a-z_]*_/https?:/{1,2}(?:www\.)?gardenpartyworld\.com/", "/", html)
    html = re.sub(r"(?:\.\./)+web/\d+[a-z_]*_/https?:/{1,2}(?:www\.)?gardenpartyworld\.com/", "/", html)
    html = re.sub(r"/web/\d+[a-z_]*_/https?:/{1,2}(?:www\.)?gardenpartyworld\.com/", "/", html)
    html = re.sub(r"https?://(?:www\.|playden\.|ww1\.)?gardenpartyworld\.com/", "/", html)
    # 1. asset prefixes anywhere (covers lightwindow params, JS strings, inline CSS)
    for p in ASSET_PREFIXES:
        html = html.replace('"/' + p, '"' + rel("assets/" + p, page_dir))
        html = html.replace(" '/" + p, " '" + rel("assets/" + p, page_dir))
        html = html.replace("(/" + p, "(" + rel("assets/" + p, page_dir))
        html = html.replace("url(/" + p, "url(" + rel("assets/" + p, page_dir))
        html = html.replace("url('/" + p, "url('" + rel("assets/" + p, page_dir))
        html = html.replace('url("/' + p, 'url("' + rel("assets/" + p, page_dir))
        # relative asset refs inside <style> blocks (guide template)
        html = html.replace("url(" + p, "url(" + rel("assets/" + p, page_dir))
        html = html.replace("url('" + p, "url('" + rel("assets/" + p, page_dir))
        html = html.replace('url("' + p, 'url("' + rel("assets/" + p, page_dir))
        # ../-relative asset refs (site root clamps above-root, as browsers do)
        html = html.replace("../" + p, rel("assets/" + p, page_dir))
        html = html.replace("../../" + p, rel("assets/" + p, page_dir))
    html = html.replace('"/favicon.ico', '"' + rel("assets/favicon.ico", page_dir))
    # 2. attribute-level page routing
    def sub(m):
        val = m.group(3) if m.group(3) is not None else m.group(4)
        base, _, frag = (val or "").partition("#")
        new = map_url(base, page_dir)
        if new is None:
            return m.group(0)
        if frag:
            new += "#" + frag
        q = '"' if m.group(3) is not None else "'"
        return f"{m.group(1)}{q}{new}{q}"
    html = ATTR_RE.sub(sub, html)
    return html

RUFFLE_CDN = "https://unpkg.com/@ruffle-rs/ruffle@latest/dist/ruffle.min.js"

def inject_index(html):
    snippet = f"""
<!-- Recreation: the original Flash loader (Holder.swf, the real 1,260-byte
     loader) is played with Ruffle; the client it tried to load (WowGarden.swf)
     was never archived, so clicking the player enters the recreation. -->
<script src="{RUFFLE_CDN}"></script>
<script>
window.openFlashObject = function(){{}};
window.openGameBox = function(){{}};
window.openRegistrationBox = function(){{}};
window.addEventListener('DOMContentLoaded', function(){{
  var fc = document.getElementById('flashContent');
  if (!fc || !window.RufflePlayer) return;
  var p = RufflePlayer.newest().createPlayer();
  p.style.width = '790px'; p.style.height = '510px';
  var a = document.createElement('a');
  a.href = 'play/'; a.title = 'Play the Garden Party World recreation';
  a.appendChild(p); fc.innerHTML = ''; fc.appendChild(a);
  p.load('assets/Game2/Holder.swf');
}});
</script>
</body>"""
    return html.replace("</body>", snippet, 1) if "</body>" in html else html + snippet

def inject_login(html):
    snippet = """
<!-- Recreation addition: the original login posted to the (gone) game server;
     this button enters the recreated game. -->
<div style="text-align:center; padding:18px 0 26px 0;">
  <a href="play/" style="display:inline-block; background:#5da32c; color:#ffffff;
     font-family:Verdana, sans-serif; font-weight:bold; font-size:20px; text-decoration:none;
     border:3px solid #2f6118; border-radius:14px; padding:12px 44px;">&#9654; Play Garden Party World</a>
  <div style="color:#ffffff; font-family:Verdana, sans-serif; font-size:12px; margin-top:8px;">
    (the recreated game — the original server is offline)</div>
</div>
</body>"""
    return html.replace("</body>", snippet, 1) if "</body>" in html else html + snippet

def inject_games(html):
    # drop the original Holder loader script block
    html = re.sub(r"<script[^>]*>(?:(?!</script>).)*gameswf(?:(?!</script>).)*</script>", "", html, flags=re.S)
    snippet = f"""
<!-- Recreation: the original page loaded the main client (Holder/WowGarden,
     never archived). The two mini-games that DO survive as original SWFs are
     embedded here with Ruffle, in the original page shell. -->
<div style="text-align:center; margin: 10px auto; width: 800px;">
  <h2 style="font-family:Verdana,sans-serif; color:#2f6118;">Busy Bee</h2>
  <div id="game-busybee"></div>
  <h2 style="font-family:Verdana,sans-serif; color:#2f6118;">Jet Mission</h2>
  <div id="game-jet"></div>
</div>
<script src="{RUFFLE_CDN}"></script>
<script>
window.addEventListener('DOMContentLoaded', function(){{
  if (!window.RufflePlayer) return;
  var conf = RufflePlayer.newest();
  [['game-busybee','assets/games/GardenParty_-_BusyBee.swf'],
   ['game-jet','assets/games/JetPackGame_3_.swf']].forEach(function(g){{
     var el = document.getElementById(g[0]); if (!el) return;
     var p = conf.createPlayer(); p.style.width='700px'; p.style.height='525px';
     el.appendChild(p); p.load(g[1]);
  }});
}});
</script>
</body>"""
    return html.replace("</body>", snippet, 1) if "</body>" in html else html + snippet

def write_page(out_rel, capture, era, page_dir, transform=None):
    if not capture or not os.path.exists(capture):
        LOG["gaps"].append(f"page {out_rel}: no capture found")
        return
    html = open(capture, encoding="utf-8", errors="ignore").read()
    html = rewrite(html, page_dir)
    if transform:
        html = transform(html)
    dst = os.path.join(OUT, out_rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, "w", encoding="utf-8").write(html)
    LOG["pages"].append(f"{out_rel} <- {os.path.basename(capture)} ({era})")

def era_rank(fname):
    ts = fname[:8]
    year = int(ts[:4])
    # prefer captures closest to the 2010 canonical era
    return (abs(year - 2010), -int(ts))

def build_pages():
    for out_rel, (pats, era) in ROOT_PAGES.items():
        cap = pick(pats)
        tf = None
        if out_rel == "index.html":
            tf = inject_index
        elif out_rel == "login.html":
            tf = inject_login
        elif out_rel == "games.html":
            tf = inject_games
        write_page(out_rel, cap, era, "", tf)
    # ---- blog ----
    write_page("blog/index.html", pick(["20090106171316_*Blog.html"]), "2009-01-06", "blog")
    write_page("blog/page-2.html", pick(["20100316233230_*Blog_paged_2*"]), "2010-03-16", "blog")
    posts = {}
    for cap in glob.glob(os.path.join(HTML_DIR, "*Blog_p_*.html")):
        m = re.search(r"Blog_p_(\d+)\.html$", cap)
        if m:
            posts.setdefault(m.group(1), []).append(cap)
    for pid, caps in sorted(posts.items(), key=lambda kv: int(kv[0])):
        best = sorted(caps, key=lambda c: era_rank(os.path.basename(c)))[0]
        write_page(f"blog/post-{pid}.html", best, os.path.basename(best)[:8], "blog")
    months = {}
    for cap in glob.glob(os.path.join(HTML_DIR, "*Blog_m_*.html")):
        m = re.search(r"Blog_m_(\d+)\.html$", cap)
        if m:
            months.setdefault(m.group(1), []).append(cap)
    for ym, caps in sorted(months.items()):
        best = sorted(caps, key=lambda c: era_rank(os.path.basename(c)))[0]
        write_page(f"blog/month-{ym}.html", best, os.path.basename(best)[:8], "blog")
    cats = {}
    for cap in glob.glob(os.path.join(HTML_DIR, "*Blog_cat_*.html")):
        m = re.search(r"Blog_cat_(\d+)\.html$", cap)
        if m:
            cats.setdefault(m.group(1), []).append(cap)
    for cid, caps in sorted(cats.items()):
        best = sorted(caps, key=lambda c: era_rank(os.path.basename(c)))[0]
        write_page(f"blog/cat-{cid}.html", best, os.path.basename(best)[:8], "blog")
    tags = {}
    for cap in glob.glob(os.path.join(HTML_DIR, "*Blog_tag_*.html")):
        m = re.search(r"Blog_tag_(.+)\.html$", cap)
        if m:
            tags.setdefault(m.group(1), []).append(cap)
    for tag, caps in sorted(tags.items()):
        best = sorted(caps, key=lambda c: era_rank(os.path.basename(c)))[0]
        write_page(f"blog/tag-{tag}.html", best, os.path.basename(best)[:8], "blog")
    # ---- forum ----
    write_page("forum/index.html", pick(["20100329151946_*Forum_index*"]), "2010-03-29", "forum")
    write_page("forum/memberlist.html", pick(["20100710055803_*memberlist*"]), "2010-07-10", "forum")
    write_page("forum/search.html", pick(["20100509151712_*Forum_search*", "20100509183353_*Forum_search*"]), "2010-05-09", "forum")
    for cap in sorted(glob.glob(os.path.join(HTML_DIR, "*Forum_viewforum*"))):
        m = re.search(r"viewforum\.php_f_(\d+)", cap)
        if m:
            write_page(f"forum/viewforum-{m.group(1)}.html", cap, os.path.basename(cap)[:8], "forum")
    for cap in sorted(glob.glob(os.path.join(HTML_DIR, "*Forum_viewtopic*"))):
        m = re.search(r"viewtopic\.php_f_(\d+)_p_(\d+)", cap)
        if m:
            write_page(f"forum/viewtopic-{m.group(1)}-{m.group(2)}.html", cap, os.path.basename(cap)[:8], "forum")

def fallback_pass():
    """Internal .html links whose target page was never captured point at the
    nearest section index instead of a 404 (e.g. blog post 1, phpBB posting
    screens). Counted and logged — the targets are genuine gaps."""
    count = 0
    href_re = re.compile(r"(href\s*=\s*)(\"([^\"]+)\"|'([^']+)')", re.I)
    for root, _d, files in os.walk(OUT):
        if "assets" in root.split(os.sep):
            continue
        for f in files:
            if not f.endswith(".html"):
                continue
            p = os.path.join(root, f)
            page_dir = os.path.relpath(root, OUT)
            txt = open(p, encoding="utf-8", errors="ignore").read()

            def sub(m):
                nonlocal count
                val = m.group(3) if m.group(3) is not None else m.group(4)
                if not val or val.startswith(("#", "http", "mailto:", "javascript:")):
                    return m.group(0)
                clean = val.split("#")[0].split("?")[0]
                if not clean.endswith(".html"):
                    return m.group(0)
                target = os.path.normpath(os.path.join(root, urllib.parse.unquote(clean)))
                if os.path.exists(target):
                    return m.group(0)
                count += 1
                if page_dir == "blog":
                    new = "index.html"
                elif page_dir == "forum":
                    new = "index.html"
                else:
                    new = "index.html" if page_dir == "." else "../index.html"
                q = '"' if m.group(3) is not None else "'"
                return f"{m.group(1)}{q}{new}{q}"
            new_txt = href_re.sub(sub, txt)
            if new_txt != txt:
                open(p, "w", encoding="utf-8").write(new_txt)
    if count:
        LOG["substitutions"].append(
            f"{count} internal links pointed at pages that were never captured "
            "(e.g. WordPress post 1, phpBB posting/ucp screens) and now land on "
            "their section index instead of a 404")

def main():
    build_assets()
    build_pages()
    fallback_pass()
    print(json.dumps(LOG, indent=1))

if __name__ == "__main__":
    main()
