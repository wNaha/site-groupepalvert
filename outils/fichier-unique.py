#!/usr/bin/env python3
"""Assemble tout le site dans un seul fichier HTML autonome (images et polices incluses).

Usage : python3 outils/fichier-unique.py site Groupe_Palvert_site.html
La navigation passe par des adresses en #/page/ (gérées par assets/app.js via window.PALVERT_PAGES).
"""
import base64, json, mimetypes, posixpath, re, sys
from pathlib import Path

SITE, SORTIE = Path(sys.argv[1]), Path(sys.argv[2])
MIME = {".webp": "image/webp", ".woff2": "font/woff2", ".png": "image/png", ".svg": "image/svg+xml", ".jpg": "image/jpeg"}
_cache = {}


def data_uri(p: Path):
    if p not in _cache:
        _cache[p] = f"data:{MIME.get(p.suffix, mimetypes.guess_type(p.name)[0])};base64," + base64.b64encode(p.read_bytes()).decode()
    return _cache[p]


def route_de(rel):  # "palettes/epal-pharma/index.html" -> "/palettes/epal-pharma/"
    d = posixpath.dirname(rel)
    return "/" + (d + "/" if d else "")


def reecrire(h, rel):
    base = posixpath.dirname(rel)

    def lien(m):
        attr, url = m.group(1), m.group(2)
        if url.startswith(("http", "mailto:", "tel:", "#", "data:")):
            return m.group(0)
        chemin, _, q = url.partition("?")
        cible = posixpath.normpath(posixpath.join(base, chemin))
        if cible.endswith(".html"):
            r = route_de(cible if cible.endswith("index.html") else cible)
            if r == "/./":
                r = "/"
            return f'{attr}="#{r}' + (f"?{q}" if q else "") + '"'
        f = SITE / cible
        if f.is_file():
            return f'{attr}="{data_uri(f)}"'
        return m.group(0)

    return re.sub(r'(href|src|srcset)="([^"]+)"', lien, h)


pages, coque = {}, None
for f in sorted(SITE.rglob("index.html")):
    rel = f.relative_to(SITE).as_posix()
    h = f.read_text(encoding="utf-8")
    route = route_de(rel).replace("/./", "/")
    if route == "//":
        route = "/"
    seg = route.strip("/").split("/")[0]
    nav = seg if seg in ("palettes", "services", "sites", "environnement", "contact") else "home"
    main = re.search(r'<main id="main" tabindex="-1">(.*)</main>', h, re.S).group(1)
    pages[route] = {
        "title": re.search(r"<title>(.*?)</title>", h).group(1),
        "description": (re.search(r'<meta name="description" content="(.*?)">', h) or [None, ""])[1],
        "nav": nav,
        "main": reecrire(main, rel),
    }
    if rel == "index.html":
        coque = h

css = (SITE / "assets/style.css").read_text(encoding="utf-8")
css = re.sub(r"url\((fonts/[^)]+)\)", lambda m: f"url({data_uri(SITE / 'assets' / m.group(1))})", css)
js = (SITE / "assets/app.js").read_text(encoding="utf-8")

h = coque
h = re.sub(r'<link rel="stylesheet" href="assets/style.css">', lambda m: f"<style>{css}</style>", h)
h = re.sub(r'<link rel="(canonical|preload)"[^>]*>', "", h)
h = re.sub(r'<script type="application/ld\+json">.*?</script>', "", h, flags=re.S)
h = re.sub(r'<meta property="og:[^>]*>', "", h)
h = re.sub(r'<main id="main" tabindex="-1">.*</main>', '<main id="main" tabindex="-1"></main>', h, flags=re.S)
h = h.replace('<script src="assets/app.js" defer></script>', "@@SCRIPTS@@")
h = reecrire(h, "index.html")
donnees = json.dumps(pages, ensure_ascii=False).replace("</", "<\\/")
h = h.replace("@@SCRIPTS@@", f"<script>window.PALVERT_PAGES={donnees}</script><script>{js}</script>")
SORTIE.write_text(h, encoding="utf-8")
print(f"{len(pages)} pages, {SORTIE.stat().st_size // 1024} Ko -> {SORTIE}")
