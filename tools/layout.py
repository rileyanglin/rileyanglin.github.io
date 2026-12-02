"""Rewrite the shared <head>, header and footer of every page.

Usage:  python tools/layout.py
Edit SITE, NAV, FOOTER or PAGES below, then run it. Pages keep their own <main>.
"""
import pathlib, re, html

SITE = "https://rileyanglin.github.io"   # change once if a custom domain is added
NAME = "Riley Anglin"
ROOT = pathlib.Path(__file__).resolve().parent.parent

# path: (title, description, social image)
PAGES = {
    "index.html": ("Riley Anglin — Engineering portfolio", "Mechanical engineering student in Ottawa building automotive electronics, repairing cars and fabricating parts. Rev86, OBD Lab, restorations and more.", "media/og-image.jpg"),
    "about.html": ("About", "Mechanical engineering student with hands-on automotive repair, fabrication and embedded software experience.", "media/og-image.jpg"),
    "journal.html": ("Development journal", "Dated notes on ongoing engineering projects: milestones, failures, fixes and open questions.", "media/og-image.jpg"),
    "workshop.html": ("Workshop", "Vehicle repairs, exhaust fabrication, CAD and connector research, RPM Lore animations and design studies.", "media/og-image.jpg"),
    "404.html": ("Page not found", "This page does not exist.", "media/og-image.jpg"),
    "projects/rev86.html": ("Rev86 — GR86 rev-matching coach", "An ESP32 listens to the GR86 CAN bus, grades every shift and serves a phone dashboard with XP and challenges.", "media/rev-live.jpg"),
    "projects/obd-lab.html": ("OBD Lab — ESP32 diagnostic platform", "Custom ESP32-S3 logger and iPhone app for investigating a real engine fault: Bluetooth, unattended start capture and signed updates.", "media/obd-board.jpg"),
    "projects/civic-restoration.html": ("2009 Honda Civic EX-L restoration", "Bought for $3,100, repaired and repainted it myself, sold for $8,200.", "media/civic-after.jpg"),
    "projects/bmw-repair.html": ("2007 BMW 328i front-end collision repair", "Rebuilding a damaged front end: hood, headlights, cooling stack and accessory drive.", "media/bmw-before.jpg"),
    "projects/accent-paintwork.html": ("2013 Hyundai Accent bodywork and paint", "Surface preparation and paint refinishing on a 2013 Hyundai Accent.", "media/accent-blue.jpg"),
    "projects/accent-projectors.html": ("Accent projector headlight conversion", "Opening factory headlight housings, fitting bi-LED projectors and solving H4 wiring with diodes.", "media/projector-test.jpg"),
    "projects/accent-rear-brakes.html": ("2013 Accent rear brakes and rust treatment", "Stripped to the knuckle, cleaned, new rotors, calipers and pads, protected with Fluid Film.", "media/accent-brake-after.jpg"),
    "projects/headlight-restoration.html": ("Headlight restorations", "Restored headlight lenses across multiple vehicles.", "media/lamp-red-civic.jpg"),
    "projects/plate-mount.html": ("GR86 no-drill licence plate mount", "A bent aluminium bracket with stainless hardware: about $40–50 instead of a $120 commercial mount.", "media/mount-front.jpg"),
    "projects/honda-sign.html": ("Backlit Honda garage sign", "A garage wall sign with letters chiselled out of wood by hand and a red LED backlight.", "media/sign-lit.jpg"),
    "projects/cutting-board.html": ("Adaptive cutting board", "A university team project: a one-handed food preparation aid developed with a stroke survivor.", "media/og-image.jpg"),
}

NAV = [("index.html#work", "Projects"), ("journal.html", "Journal"), ("workshop.html", "Workshop"), ("about.html", "About")]

CONTACT = [("https://github.com/rileyanglin", "GitHub")]
# Add when approved, e.g. ("https://www.linkedin.com/in/<handle>", "LinkedIn"), ("mailto:<address>", "Email")


def prefix(path):
    # 404.html is served at any missing URL, so it needs root-absolute links
    return "/" if path == "404.html" else "../" * path.count("/")


def head(path, title, desc, image):
    p = prefix(path)
    url = SITE + "/" + ("" if path == "index.html" else path)
    full = title if path == "index.html" else f"{title} | {NAME}"
    e = html.escape
    return f"""<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(full)}</title><meta name="description" content="{e(desc)}"><meta name="author" content="{NAME}">
<link rel="canonical" href="{url}"><meta name="theme-color" content="#161c18">
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME} — Engineering">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml"><link rel="icon" href="{p}favicon-32.png" sizes="32x32"><link rel="apple-touch-icon" href="{p}apple-touch-icon.png">
<link rel="stylesheet" href="{p}style.css"><script defer src="{p}site.js"></script>{'<meta name="robots" content="noindex">' if path == '404.html' else ''}</head>"""


def header(path):
    p = prefix(path)
    here = {"journal.html": "Journal", "workshop.html": "Workshop", "about.html": "About"}.get(path, "Projects" if path.startswith("projects/") else "")
    links = "".join(f'<a href="{p}{h}"{" aria-current=\"page\"" if t == here else ""}>{t}</a>' for h, t in NAV)
    return f"""<header><div class="nav shell"><a class="brand" href="{p}index.html">riley<span>.</span><small>ENGINEERING / PORTFOLIO</small></a><nav aria-label="Main navigation">{links}</nav><a class="nav-cta" href="{p}about.html#contact">Contact <span>↗</span></a></div></header>"""


def footer(path):
    links = " ".join(f'<a href="{h}" rel="me">{t} ↗</a>' for h, t in CONTACT)
    return f"""<footer class="shell"><span>{NAME} / Engineering portfolio</span><span class="foot-links">{links}</span><a href="#main">Back to top ↑</a></footer>"""


def sync():
    for path, (title, desc, image) in PAGES.items():
        f = ROOT / path
        if not f.exists():
            raise SystemExit(f"missing page: {path}")
        s = f.read_text(encoding="utf-8")
        s = re.sub(r"<head>.*?</head>", lambda m: head(path, title, desc, image), s, count=1, flags=re.S)
        s = re.sub(r"<header>.*?</header>", lambda m: header(path), s, count=1, flags=re.S)
        s = re.sub(r"<footer class=\"shell\">.*?</footer>", lambda m: footer(path), s, count=1, flags=re.S)
        f.write_text(s, encoding="utf-8")
    pages = [p for p in PAGES if p != "404.html"]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"<url><loc>{SITE}/{'' if p == 'index.html' else p}</loc></url>\n" for p in pages)
        + "</urlset>\n", encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    # every page on disk must be listed, so nothing ships without metadata
    # google*.html are Search Console verification files: keep them, never rewrite them
    on_disk = {str(p.relative_to(ROOT)).replace("\\", "/") for p in ROOT.rglob("*.html") if not p.name.startswith("google")}
    assert on_disk == set(PAGES), f"unlisted or missing pages: {on_disk ^ set(PAGES)}"
    print(f"synced {len(PAGES)} pages")


if __name__ == "__main__":
    sync()
