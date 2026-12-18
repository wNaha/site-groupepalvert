#!/usr/bin/env python3
"""Génère le site statique Groupe Palvert France dans ./public.

Usage : python3 build.py
Tout le contenu modifiable (coordonnées, textes, produits) est en haut de ce fichier.
"""
import html
import json
import os
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "public"
DOMAINE = "https://www.groupepalvertfrance.fr"
# Prévisualisation (ex. GitHub Pages) : BASE="/site-groupepalvert" PREVIEW=1 python3 build.py
BASE = os.environ.get("BASE", "").rstrip("/")
PREVIEW = os.environ.get("PREVIEW") == "1"

# --------------------------------------------------------------------------
# Coordonnées : remplacer les valeurs entre crochets.
# --------------------------------------------------------------------------
SOCIETE = {
    "nom": "Groupe Palvert France",
    "email": "contact@groupepalvertfrance.fr",
    "telephone": "[TÉLÉPHONE]",
    "siege": "[ADRESSE DU SIÈGE]",
    "siret": "[SIRET]",
    "directeur_publication": "[NOM DU DIRECTEUR DE PUBLICATION]",
    "hebergeur": "[NOM, ADRESSE ET TÉLÉPHONE DE L'HÉBERGEUR]",
}

SITES = [
    {
        "slug": "pontault-combault",
        "ville": "Pontault-Combault",
        "dep": "Seine-et-Marne",
        "num_dep": "77",
        "rue": "[ADRESSE]",
        "cp": "77340",
        "horaires": "[HORAIRES]",
        "telephone": "[TÉLÉPHONE]",
        "zone": "Seine-et-Marne, Val-de-Marne, Essonne et l'est parisien",
        "maps": "",
    },
    {
        "slug": "saint-witz",
        "ville": "Saint-Witz",
        "dep": "Val-d'Oise",
        "num_dep": "95",
        "rue": "4 rue de Moimont",
        "cp": "95470",
        "horaires": "[HORAIRES]",
        "telephone": "[TÉLÉPHONE]",
        "zone": "Val-d'Oise, Oise, la zone de Roissy-CDG et le nord parisien",
        "maps": "",
    },
]

PRODUITS = [
    {
        "slug": "epal-pharma", "nom": "EPAL Pharma", "tag": "EPAL · 1200 × 800 mm",
        "court": "Pour les industries pharmaceutique et alimentaire.",
        "texte": "Palette Europe EPAL sélectionnée pour les secteurs où la propreté et l'état du bois sont contrôlés : pharmacie, cosmétique, agroalimentaire.",
        "specs": [("Dimensions", "1200 × 800 × 144 mm"), ("Norme", "EPAL / EUR"), ("État", "Sélection propre, sans souillure"), ("Usage", "Pharmacie, cosmétique, alimentaire")],
    },
    {
        "slug": "epal-1er-choix", "nom": "EPAL 1er choix", "tag": "EPAL · 1200 × 800 mm",
        "court": "Palette Europe en excellent état.",
        "texte": "Palette Europe EPAL d'occasion en très bon état, bois clair, prête à l'échange dans les circuits de la grande distribution et du transport.",
        "specs": [("Dimensions", "1200 × 800 × 144 mm"), ("Norme", "EPAL / EUR"), ("État", "Très bon état, bois clair"), ("Usage", "Grande distribution, transport, échange")],
    },
    {
        "slug": "epal-2nd-choix", "nom": "EPAL 2nd choix", "tag": "EPAL · 1200 × 800 mm",
        "court": "Palette Europe économique, contrôlée.",
        "texte": "Palette Europe EPAL d'occasion, bois plus foncé ou réparée, contrôlée par nos équipes. Le meilleur rapport qualité-prix pour le stockage et les flux internes.",
        "specs": [("Dimensions", "1200 × 800 × 144 mm"), ("Norme", "EPAL / EUR"), ("État", "Bon état, bois foncé ou réparée"), ("Usage", "Stockage, flux internes, logistique")],
    },
    {
        "slug": "perdue-demi-lourde", "nom": "Palette perdue demi-lourde", "tag": "Palette perdue",
        "court": "Usage unique, charges moyennes.",
        "texte": "Palette à usage unique, plus robuste qu'une palette légère, pour les expéditions sans retour de charges moyennes.",
        "specs": [("Dimensions", "[DIMENSIONS DISPONIBLES]"), ("Usage", "Expédition sans retour"), ("Charge", "Moyenne")],
    },
    {
        "slug": "perdue-legere", "nom": "Palette perdue légère", "tag": "Palette perdue",
        "court": "Usage unique, charges légères.",
        "texte": "Palette à usage unique, légère et économique, pour les envois de marchandises peu lourdes.",
        "specs": [("Dimensions", "[DIMENSIONS DISPONIBLES]"), ("Usage", "Expédition sans retour"), ("Charge", "Légère")],
    },
    {
        "slug": "cp-vmf", "nom": "Palettes CP et VMF", "tag": "Chimie et plasturgie",
        "court": "Formats normalisés pour la chimie et la plasturgie.",
        "texte": "Palettes CP (CP1 à CP9) et VMF aux formats normalisés de l'industrie chimique et de la plasturgie, pour les sacs, fûts et conteneurs.",
        "specs": [("Formats", "CP1 à CP9, VMF"), ("Usage", "Chimie, plasturgie, matières en sacs ou fûts")],
    },
]

SERVICES = [
    {
        "slug": "fabrication-sur-mesure", "nom": "Fabrication sur mesure",
        "court": "Dimensions et charges adaptées à vos produits.",
        "titre": "Fabrication de palettes sur mesure",
        "intro": "Votre produit ne rentre pas dans une palette standard ? Nous fabriquons des palettes aux dimensions et à la résistance dont vous avez besoin, à l'unité comme en série.",
        "points": ["Dimensions et nombre de planches à la demande", "Bois traité NIMP 15 pour l'export sur demande", "Petites et grandes séries", "Conseil sur la charge et la manutention"],
        "mots": "palette sur mesure, fabrication palettes",
    },
    {
        "slug": "vente-livraison", "nom": "Vente et livraison",
        "court": "Stock permanent, livraison sous 24 h en Île-de-France.",
        "titre": "Vente et livraison de palettes en 24 h",
        "intro": "Grâce à notre stock permanent sur nos deux sites, nous livrons vos palettes neuves ou d'occasion sous 24 h en Île-de-France.",
        "points": ["Palettes EPAL, perdues, CP et VMF en stock", "Livraison sous 24 h", "Enlèvement possible sur nos sites", "Commandes ponctuelles ou régulières"],
        "mots": "achat palettes, livraison palettes Île-de-France",
    },
    {
        "slug": "rachat-palettes", "nom": "Rachat de palettes",
        "court": "Bonnes ou cassées, nous les ramassons sur votre site.",
        "titre": "Rachat et enlèvement de palettes usagées",
        "intro": "Vos palettes encombrent votre entrepôt ? Nous les rachetons, en bon état ou cassées, et venons les chercher sur votre site sous 24 h.",
        "points": ["Palettes en bon état rachetées", "Palettes cassées enlevées", "Ramassage sur votre site", "Chaque palette est triée, réparée ou recyclée"],
        "mots": "rachat palettes, enlèvement palettes, recyclage palettes",
    },
    {
        "slug": "reparation-palettes", "nom": "Réparation",
        "court": "Sur votre site ou dans nos dépôts.",
        "titre": "Réparation de palettes",
        "intro": "Réparer une palette coûte moins cher que d'en acheter une neuve et préserve le bois. Nous intervenons sur votre site ou dans nos dépôts.",
        "points": ["Remplacement des planches et dés abîmés", "Intervention sur site ou en dépôt", "Contrôle avant remise en circulation"],
        "mots": "réparation palettes",
    },
    {
        "slug": "import-export", "nom": "Import-Export",
        "court": "Palettes conformes pour vos envois internationaux.",
        "titre": "Palettes pour l'import et l'export",
        "intro": "Nous fournissons des palettes conformes à la norme NIMP 15 (traitement du bois exigé pour la plupart des envois hors Union européenne) et accompagnons vos flux internationaux.",
        "points": ["Palettes traitées et marquées NIMP 15", "Volumes adaptés aux conteneurs", "Pays desservis : [PAYS]"],
        "mots": "palettes export NIMP 15, palettes import export",
    },
]

# --------------------------------------------------------------------------
# Gabarits
# --------------------------------------------------------------------------
e = html.escape

LOGO_SVG = (
    '<svg width="{s}" height="{s}" viewBox="0 0 64 64" aria-hidden="true">'
    '<rect width="64" height="64" rx="14" fill="#1F4D36"/>'
    '<path d="M32 33 C32 23 38 15 48 13 C47 23 41 30 32 33 Z" fill="#7BC47F"/>'
    '<path d="M32 33 C31 26 26 21 18 20 C19 27 24 32 32 33 Z" fill="#B5DDAE"/>'
    '<rect x="10" y="35" width="44" height="6" rx="1.5" fill="#E0B270"/>'
    '<rect x="12" y="41" width="8" height="5" fill="#B9853F"/><rect x="28" y="41" width="8" height="5" fill="#B9853F"/>'
    '<rect x="44" y="41" width="8" height="5" fill="#B9853F"/>'
    '<rect x="10" y="46" width="44" height="5" rx="1.5" fill="#E0B270"/></svg>'
)

NAV = [("/palettes/", "Palettes"), ("/services/", "Services"), ("/sites/", "Nos sites"),
       ("/environnement/", "Environnement"), ("/contact/", "Contact")]

PAGES = []  # (chemin, priorité) pour le sitemap


def org_jsonld():
    return {
        "@context": "https://schema.org", "@type": "Organization", "name": SOCIETE["nom"],
        "url": DOMAINE + "/", "logo": DOMAINE + "/logo.svg", "email": SOCIETE["email"],
    }


def site_jsonld(s):
    return {
        "@context": "https://schema.org", "@type": "LocalBusiness",
        "name": f"{SOCIETE['nom']} – {s['ville']}",
        "url": f"{DOMAINE}/sites/{s['slug']}/", "image": DOMAINE + "/logo.svg",
        "telephone": s["telephone"], "email": SOCIETE["email"],
        "address": {"@type": "PostalAddress", "streetAddress": s["rue"], "postalCode": s["cp"],
                    "addressLocality": s["ville"], "addressCountry": "FR"},
        "areaServed": s["zone"], "parentOrganization": {"@type": "Organization", "name": SOCIETE["nom"]},
    }


def page(chemin, titre, description, corps, jsonld=None, priorite="0.6", fil=None):
    actif = "/" + chemin.split("/")[0] + "/" if chemin else "/"
    liens = "".join(
        f'<a href="{h}"{" aria-current=page" if h == actif else ""}>{t}</a>' for h, t in NAV
    )
    fil_html = ""
    ld = [org_jsonld()] + (jsonld or [])
    if fil:
        items = [("/", "Accueil")] + fil
        fil_html = '<nav class="breadcrumb" aria-label="Fil d\'Ariane">' + " › ".join(
            f'<a href="{h}">{e(t)}</a>' if i < len(items) - 1 else e(t) for i, (h, t) in enumerate(items)
        ) + "</nav>"
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": t, "item": DOMAINE + h} for i, (h, t) in enumerate(items)]})
    corps = corps.replace("{{FIL}}", fil_html)
    url = f"{DOMAINE}/{chemin}"
    scripts = "".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld
    )
    site_links = "".join(f'<li><a href="/sites/{s["slug"]}/">{e(s["ville"])} ({s["num_dep"]})</a></li>' for s in SITES)
    doc = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titre)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}">{'<meta name="robots" content="noindex, nofollow">' if PREVIEW else ''}
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{SOCIETE['nom']}">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{url}">
<meta name="theme-color" content="#1F4D36">
<link rel="icon" href="/logo.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/archivo-latin-800-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/style.css">
{scripts}
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="header">
  <div class="wrap">
    <a class="logo" href="/" aria-label="{SOCIETE['nom']}, accueil">{LOGO_SVG.format(s=44)}<span class="logo__txt"><span class="logo__g">GROUPE</span><span class="logo__p">PALVERT</span></span></a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
    <nav class="nav" id="menu" aria-label="Menu principal">{liens}<a class="btn btn--chene" href="/devis/">Demander un devis</a></nav>
    <a class="btn btn--chene" href="/devis/">Demander un devis</a>
  </div>
</header>
<main id="contenu">
{corps}
</main>
<footer class="footer">
  <div class="wrap">
    <div><strong style="font-family:Archivo,sans-serif;font-size:20px">{SOCIETE['nom']}</strong><p>Palettes bois neuves, d'occasion et sur mesure. Import-Export.</p><p>Agir pour l'environnement.</p></div>
    <div><strong>Nos sites</strong><ul>{site_links}</ul></div>
    <div><strong>Contact</strong><ul><li><a href="mailto:{SOCIETE['email']}">{SOCIETE['email']}</a></li><li>{e(SOCIETE['telephone'])}</li><li><a href="/devis/">Demander un devis</a></li></ul></div>
    <div><strong>Informations</strong><ul><li><a href="/a-propos/">À propos</a></li><li><a href="/recrutement/">Recrutement</a></li><li><a href="/mentions-legales/">Mentions légales</a></li><li><a href="/confidentialite/">Confidentialité</a></li></ul></div>
  </div>
  <div class="footer__bas"><div class="wrap">© {SOCIETE['nom']}. Pensez à l'environnement : réutilisez vos palettes.</div></div>
</footer>
<script src="/site.js" defer></script>
</body>
</html>
"""
    if BASE:
        for attr in ('href="/', 'src="/', 'action="/'):
            doc = doc.replace(attr, attr[:-1] + BASE + "/")
    dest = OUT / chemin / "index.html" if chemin else OUT / "index.html"
    if chemin.endswith(".html"):
        dest = OUT / chemin
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(doc, encoding="utf-8")
    if not chemin.endswith(".html") and priorite:
        PAGES.append((chemin, priorite))


def photo(label, cls=""):
    return f'<div class="photo {cls}">{e(label)}</div>'


def cta_devis(titre="Un besoin en palettes ?", texte="Devis gratuit, réponse sous 24 h ouvrées."):
    return f"""<section class="section section--foret"><div class="wrap split" style="align-items:center">
<div><h2>{e(titre)}</h2><p>{e(texte)}</p></div>
<div class="btns" style="justify-content:flex-end"><a class="btn btn--chene" href="/devis/">Demander un devis</a><a class="btn btn--contour" style="border-color:#fff;color:#fff" href="/contact/">Nous contacter</a></div>
</div></section>"""


def options(items):
    return "".join(f"<option>{e(x)}</option>" for x in items)


def form_devis(produit=None):
    prods = [p["nom"] for p in PRODUITS] + ["Palette sur mesure", "Rachat de mes palettes", "Réparation", "Autre"]
    if produit:
        prods.remove(produit)
        prods.insert(0, produit)
    return f"""<form class="form" method="post" action="/envoi.php">
<input type="hidden" name="formulaire" value="devis">
<label class="hp" aria-hidden="true">Ne pas remplir<input type="text" name="site_web" tabindex="-1" autocomplete="off"></label>
<label>Besoin<select name="besoin" required>{options(prods)}</select></label>
<label>Quantité<input type="number" name="quantite" min="1" placeholder="ex. 200" required></label>
<label>Site le plus proche<select name="site">{options([s['ville'] for s in SITES])}</select></label>
<label>Livraison ou enlèvement<select name="livraison"><option>Livraison</option><option>Enlèvement sur votre site</option><option>Je viens chercher</option></select></label>
<label>Société<input type="text" name="societe" autocomplete="organization"></label>
<label>Nom<input type="text" name="nom" autocomplete="name" required></label>
<label>Email<input type="email" name="email" autocomplete="email" required></label>
<label>Téléphone<input type="tel" name="telephone" autocomplete="tel"></label>
<label class="full">Code postal de livraison<input type="text" name="cp" inputmode="numeric" maxlength="5"></label>
<label class="full">Précisions<textarea name="message" placeholder="Dimensions, délais, fréquence…"></textarea></label>
<label class="full rgpd"><input type="checkbox" name="rgpd" required><span>J'accepte que mes données soient utilisées pour répondre à ma demande (voir la <a href="/confidentialite/">politique de confidentialité</a>).</span></label>
<div class="full"><button class="btn btn--foret" type="submit">Envoyer ma demande de devis</button></div>
</form>"""


def form_contact():
    return f"""<form class="form" method="post" action="/envoi.php">
<input type="hidden" name="formulaire" value="contact">
<label class="hp" aria-hidden="true">Ne pas remplir<input type="text" name="site_web" tabindex="-1" autocomplete="off"></label>
<label>Nom<input type="text" name="nom" autocomplete="name" required></label>
<label>Société<input type="text" name="societe" autocomplete="organization"></label>
<label>Email<input type="email" name="email" autocomplete="email" required></label>
<label>Téléphone<input type="tel" name="telephone" autocomplete="tel"></label>
<label class="full">Message<textarea name="message" required></textarea></label>
<label class="full rgpd"><input type="checkbox" name="rgpd" required><span>J'accepte que mes données soient utilisées pour répondre à ma demande (voir la <a href="/confidentialite/">politique de confidentialité</a>).</span></label>
<div class="full"><button class="btn btn--foret" type="submit">Envoyer</button></div>
</form>"""


def cartes_services():
    return "".join(
        f'<a class="card card--link" href="/services/{s["slug"]}/"><h3>{e(s["nom"])}</h3><p>{e(s["court"])}</p><span class="more">En savoir plus</span></a>'
        for s in SERVICES
    )


def cartes_produits():
    return "".join(
        f'<a class="card card--link" href="/palettes/{p["slug"]}/"><span class="tag">{e(p["tag"])}</span><h3>{e(p["nom"])}</h3><p>{e(p["court"])}</p></a>'
        for p in PRODUITS
    )


def cartes_sites():
    return "".join(
        f'<div class="card">{photo("Photo ou carte du site de " + s["ville"], "photo--large")}<h3>{e(s["ville"])} ({s["num_dep"]})</h3>'
        f'<p>{e(s["rue"])}, {s["cp"]} {e(s["ville"])}<br>{e(s["horaires"])} · {e(s["telephone"])}</p>'
        f'<a class="more" href="/sites/{s["slug"]}/">Voir le site de {e(s["ville"])}</a></div>'
        for s in SITES
    )


def liste(points):
    return '<ul class="checklist">' + "".join(f"<li>{e(x)}</li>" for x in points) + "</ul>"


# --------------------------------------------------------------------------
# Pages
# --------------------------------------------------------------------------
def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)

    villes = " et ".join(s["ville"] for s in SITES)

    # Accueil
    page("", "Palettes bois neuves, d'occasion et sur mesure en Île-de-France | Groupe Palvert France",
         f"Fabrication, vente, rachat et réparation de palettes bois. Livraison en 24 h depuis nos sites de {villes}. Devis gratuit.",
         f"""<section class="hero"><div class="wrap">
<div class="hero__txt"><p class="eyebrow">Palettes bois · Île-de-France</p>
<h1>Palettes neuves, d'occasion et sur mesure, livrées en 24 h</h1>
<p class="lead">Fabrication, vente, rachat et réparation de palettes depuis nos sites de {villes}. Chaque palette rachetée repart pour un nouveau cycle.</p>
<div class="btns"><a class="btn btn--foret" href="/devis/">Demander un devis gratuit</a><a class="btn btn--contour" href="/services/rachat-palettes/">Faire racheter mes palettes</a></div></div>
<div class="hero__img">{photo("Photo : stock de palettes sur site")}</div>
</div></section>
<section class="section--foret"><div class="wrap stats">
<div class="stat"><b>2 sites</b><span>{villes}</span></div>
<div class="stat"><b>24 h</b><span>Livraison et enlèvement</span></div>
<div class="stat"><b>[X] m²</b><span>De stock permanent</span></div>
<div class="stat"><b>[NOMBRE]</b><span>Palettes revalorisées par an</span></div>
</div></section>
<section class="section"><div class="wrap"><h2>Tout le cycle de la palette, au même endroit</h2><div class="grid grid--5" style="margin-top:32px">{cartes_services()}</div></div></section>
<section class="section section--papier"><div class="wrap"><div class="head-row"><h2>Nos palettes</h2><a href="/palettes/">Voir toute la gamme</a></div><div class="grid grid--3">{cartes_produits()}</div></div></section>
<section class="section"><div class="wrap"><h2>Deux sites pour vous servir</h2><div class="grid grid--2" style="margin-top:32px">{cartes_sites()}</div></div></section>
<section class="section section--foret"><div class="wrap split" style="align-items:center">
<div><p class="eyebrow">Agir pour l'environnement</p><h2>Une palette réparée, c'est un arbre qui reste debout</h2><p>Nous rachetons, trions et réparons les palettes usagées pour les remettre en circulation. Le bois qui ne peut plus servir est recyclé.</p><a class="btn btn--contour" style="border-color:#fff;color:#fff" href="/environnement/">Notre engagement</a></div>
<div class="pillars"><p>Ressource durable</p><p>Économie circulaire</p><p>Expertise bois et savoir-faire</p></div>
</div></section>
<section class="section section--papier" id="devis"><div class="wrap split">
<div style="flex:1 1 300px"><h2>Votre devis en 2 minutes</h2><p class="lead">Réponse sous 24 h ouvrées. Pour une urgence, appelez le site le plus proche.</p></div>
<div style="flex:2 1 520px">{form_devis()}</div>
</div></section>""", priorite="1.0")

    # Gamme
    page("palettes/", "Palettes EPAL, perdues, CP et VMF | Groupe Palvert France",
         "Toute notre gamme de palettes bois : EPAL Pharma, EPAL 1er et 2nd choix, palettes perdues, CP et VMF. Stock permanent, livraison 24 h.",
         f"""<section class="hero"><div class="wrap"><div class="hero__txt">{{{{FIL}}}}<h1>Nos palettes</h1><p class="lead">Palettes Europe EPAL, palettes perdues et formats chimie, en stock permanent sur nos deux sites.</p></div></div></section>
<section class="section"><div class="wrap"><div class="grid grid--3">{cartes_produits()}</div><p class="muted" style="margin-top:24px">Besoin d'un autre format ? Nous fabriquons aussi des <a href="/services/fabrication-sur-mesure/">palettes sur mesure</a>.</p></div></section>
{cta_devis()}""", fil=[("/palettes/", "Palettes")], priorite="0.9")

    for p in PRODUITS:
        specs = "".join(f"<tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in p["specs"])
        page(f"palettes/{p['slug']}/", f"{p['nom']} : achat et livraison en Île-de-France | Groupe Palvert France",
             f"{p['nom']} en stock à {villes}. {p['court']} Livraison sous 24 h, devis gratuit.",
             f"""<section class="hero"><div class="wrap"><div class="hero__txt">{{{{FIL}}}}<p class="eyebrow">{e(p['tag'])}</p><h1>{e(p['nom'])}</h1><p class="lead">{e(p['texte'])}</p>
<div class="btns"><a class="btn btn--foret" href="#devis">Demander un devis</a></div></div><div class="hero__img">{photo("Photo : " + p['nom'])}</div></div></section>
<section class="section"><div class="wrap split"><div><h2>Caractéristiques</h2><table class="specs">{specs}</table></div>
<div><h2>Disponible sur nos deux sites</h2><p>En stock à {villes}. Livraison sous 24 h en Île-de-France ou enlèvement sur place.</p><p>Nous rachetons aussi vos palettes usagées : <a href="/services/rachat-palettes/">en savoir plus</a>.</p></div></div></section>
<section class="section section--papier" id="devis"><div class="wrap"><h2>Devis {e(p['nom'])}</h2>{form_devis(p['nom'])}</div></section>""",
             jsonld=[{"@context": "https://schema.org", "@type": "Product", "name": p["nom"], "description": p["texte"],
                      "brand": {"@type": "Brand", "name": SOCIETE["nom"]}}],
             fil=[("/palettes/", "Palettes"), (f"/palettes/{p['slug']}/", p["nom"])], priorite="0.8")

    # Services
    page("services/", "Fabrication, vente, rachat et réparation de palettes | Groupe Palvert France",
         "Nos services palettes en Île-de-France : fabrication sur mesure, vente et livraison 24 h, rachat avec ramassage, réparation, import-export.",
         f"""<section class="hero"><div class="wrap"><div class="hero__txt">{{{{FIL}}}}<h1>Nos services</h1><p class="lead">De la fabrication au recyclage, nous gérons tout le cycle de vos palettes.</p></div></div></section>
<section class="section"><div class="wrap"><div class="grid grid--5">{cartes_services()}</div></div></section>{cta_devis()}""",
         fil=[("/services/", "Services")], priorite="0.9")

    for s in SERVICES:
        page(f"services/{s['slug']}/", f"{s['titre']} en Île-de-France | Groupe Palvert France",
             f"{s['intro'][:150].rsplit(' ', 1)[0]}…",
             f"""<section class="hero"><div class="wrap"><div class="hero__txt">{{{{FIL}}}}<h1>{e(s['titre'])}</h1><p class="lead">{e(s['intro'])}</p>
<div class="btns"><a class="btn btn--foret" href="/devis/">Demander un devis</a></div></div><div class="hero__img">{photo("Photo : " + s['nom'])}</div></div></section>
<section class="section"><div class="wrap split"><div><h2>Ce que nous proposons</h2>{liste(s['points'])}</div>
<div><h2>Près de chez vous</h2><p>Service assuré depuis nos sites de {" et ".join(f'<a href="/sites/{x["slug"]}/">{e(x["ville"])}</a>' for x in SITES)}.</p></div></div></section>
{cta_devis()}""",
             jsonld=[{"@context": "https://schema.org", "@type": "Service", "name": s["titre"], "provider": {"@type": "Organization", "name": SOCIETE["nom"]}, "areaServed": "Île-de-France"}],
             fil=[("/services/", "Services"), (f"/services/{s['slug']}/", s["nom"])], priorite="0.8")

    # Sites
    page("sites/", f"Nos sites de {villes} | Groupe Palvert France",
         f"Retrouvez Groupe Palvert France à {villes} : adresses, horaires et services de nos dépôts de palettes.",
         f"""<section class="hero"><div class="wrap"><div class="hero__txt">{{{{FIL}}}}<h1>Nos sites</h1><p class="lead">Deux dépôts pour couvrir l'est et le nord de l'Île-de-France.</p></div></div></section>
<section class="section"><div class="wrap"><div class="grid grid--2">{cartes_sites()}</div></div></section>""",
         fil=[("/sites/", "Nos sites")], priorite="0.8")

    for s in SITES:
        carte = (f'<iframe title="Plan d\'accès {e(s["ville"])}" src="{s["maps"]}" style="width:100%;aspect-ratio:4/3;border:0;border-radius:16px" loading="lazy"></iframe>'
                 if s["maps"] else photo("Plan d'accès (carte à ajouter)"))
        page(f"sites/{s['slug']}/", f"Palettes à {s['ville']} ({s['num_dep']}) : achat, rachat, réparation | Groupe Palvert France",
             f"Dépôt de palettes bois à {s['ville']} ({s['dep']}). Vente, rachat, réparation et livraison 24 h. {s['rue']}, {s['cp']} {s['ville']}.",
             f"""<section class="hero"><div class="wrap"><div class="hero__txt">{{{{FIL}}}}<p class="eyebrow">{e(s['dep'])} · {s['num_dep']}</p><h1>Palettes à {e(s['ville'])}</h1>
<p class="lead">Notre site de {e(s['ville'])} vend, rachète et répare vos palettes, avec livraison sous 24 h dans tout le secteur : {e(s['zone'])}.</p>
<div class="btns"><a class="btn btn--foret" href="/devis/">Demander un devis</a></div></div><div class="hero__img">{carte}</div></div></section>
<section class="section"><div class="wrap split">
<div><h2>Infos pratiques</h2><table class="specs"><tr><th>Adresse</th><td>{e(s['rue'])}<br>{s['cp']} {e(s['ville'])}</td></tr><tr><th>Horaires</th><td>{e(s['horaires'])}</td></tr><tr><th>Téléphone</th><td>{e(s['telephone'])}</td></tr><tr><th>Email</th><td><a href="mailto:{SOCIETE['email']}">{SOCIETE['email']}</a></td></tr></table></div>
<div><h2>Sur place</h2>{liste(["Stock permanent de palettes EPAL, perdues, CP et VMF", "Rachat et enlèvement de palettes usagées", "Réparation de palettes", "Enlèvement sur place ou livraison 24 h"])}</div>
</div></section>
<section class="section section--papier"><div class="wrap"><h2>Nos palettes disponibles à {e(s['ville'])}</h2><div class="grid grid--3" style="margin-top:32px">{cartes_produits()}</div></div></section>
{cta_devis()}""",
             jsonld=[site_jsonld(s)], fil=[("/sites/", "Nos sites"), (f"/sites/{s['slug']}/", s["ville"])], priorite="0.9")

    # Environnement
    page("environnement/", "Notre engagement pour l'environnement : économie circulaire | Groupe Palvert France",
         "Rachat, réparation et recyclage des palettes bois : comment Groupe Palvert France donne une seconde vie au bois.",
         f"""<section class="hero"><div class="wrap"><div class="hero__txt">{{{{FIL}}}}<p class="eyebrow">Agir pour l'environnement</p><h1>Une palette réparée, c'est un arbre qui reste debout</h1>
<p class="lead">Notre métier est circulaire par nature : nous rachetons les palettes usagées, les trions, les réparons et les remettons en circulation.</p></div><div class="hero__img">{photo("Photo : palettes triées et réparées")}</div></div></section>
<section class="section"><div class="wrap"><div class="grid grid--3">
<div class="card"><h3>Ressource durable</h3><p>Le bois est un matériau renouvelable. Nous privilégions le réemploi avant toute fabrication neuve.</p></div>
<div class="card"><h3>Économie circulaire</h3><p>Rachat, tri, réparation et revente : chaque palette fait plusieurs cycles avant d'être recyclée.</p></div>
<div class="card"><h3>Expertise bois et savoir-faire</h3><p>Nos équipes savent quand une palette se répare et quand son bois doit être valorisé autrement.</p></div>
</div></div></section>
<section class="section section--foret"><div class="wrap stats"><div class="stat"><b>[NOMBRE]</b><span>Palettes revalorisées par an</span></div><div class="stat"><b>[NOMBRE]</b><span>Palettes réparées par an</span></div><div class="stat"><b>[X] %</b><span>Du bois réemployé ou recyclé</span></div></div></section>
{cta_devis("Faites racheter vos palettes", "Bonnes ou cassées, nous venons les chercher sous 24 h.")}""",
         fil=[("/environnement/", "Environnement")], priorite="0.7")

    page("a-propos/", "À propos de Groupe Palvert France",
         "Groupe Palvert France, anciennement W2M Palette : spécialiste des palettes bois en Île-de-France depuis [ANNÉE].",
         f"""<section class="hero"><div class="wrap"><div class="hero__txt">{{{{FIL}}}}<h1>À propos</h1><p class="lead">W2M Palette devient Groupe Palvert France. Même équipe, mêmes sites, une nouvelle ambition : faire de la palette un modèle d'économie circulaire.</p></div><div class="hero__img">{photo("Photo : l'équipe")}</div></div></section>
<section class="section"><div class="wrap prose"><h2>Notre histoire</h2><p>[HISTOIRE DE L'ENTREPRISE : date de création, étapes, passage de W2M Palette à Groupe Palvert France.]</p><h2>Notre équipe</h2><p>[PRÉSENTATION DE L'ÉQUIPE.]</p></div></section>{cta_devis()}""",
         fil=[("/a-propos/", "À propos")], priorite="0.5")

    page("recrutement/", "Recrutement : rejoignez Groupe Palvert France",
         f"Offres d'emploi chez Groupe Palvert France à {villes} : caristes, réparateurs de palettes, chauffeurs.",
         f"""<section class="hero"><div class="wrap"><div class="hero__txt">{{{{FIL}}}}<h1>Rejoignez-nous</h1><p class="lead">Nous recrutons régulièrement sur nos sites de {villes}.</p></div></div></section>
<section class="section"><div class="wrap prose"><h2>Postes ouverts</h2><p>[LISTE DES POSTES OUVERTS]</p><p>Envoyez votre CV à <a href="mailto:{SOCIETE['email']}?subject=Candidature">{SOCIETE['email']}</a> en précisant le site qui vous intéresse.</p></div></section>""",
         fil=[("/recrutement/", "Recrutement")], priorite="0.4")

    page("devis/", "Demande de devis palettes gratuit | Groupe Palvert France",
         "Demandez votre devis gratuit pour l'achat, le rachat, la réparation ou la fabrication sur mesure de palettes. Réponse sous 24 h ouvrées.",
         f"""<section class="section section--papier"><div class="wrap">{{{{FIL}}}}<h1>Demande de devis</h1><p class="lead">Gratuit et sans engagement. Réponse sous 24 h ouvrées.</p>{form_devis()}</div></section>""",
         fil=[("/devis/", "Devis")], priorite="0.9")

    site_contacts = "".join(f"<div class=\"card\"><h3>{e(s['ville'])}</h3><p>{e(s['rue'])}, {s['cp']} {e(s['ville'])}<br>{e(s['horaires'])}<br>{e(s['telephone'])}</p></div>" for s in SITES)
    page("contact/", "Contact | Groupe Palvert France",
         f"Contactez Groupe Palvert France : {SOCIETE['email']}, sites de {villes}.",
         f"""<section class="section section--papier"><div class="wrap">{{{{FIL}}}}<h1>Contact</h1><div class="split" style="margin-top:24px"><div style="flex:2 1 520px">{form_contact()}</div>
<div style="flex:1 1 280px;display:flex;flex-direction:column;gap:16px"><div class="card"><h3>Email</h3><p><a href="mailto:{SOCIETE['email']}">{SOCIETE['email']}</a></p></div>{site_contacts}</div></div></div></section>""",
         fil=[("/contact/", "Contact")], priorite="0.7")

    page("merci/", "Merci | Groupe Palvert France", "Votre demande a bien été envoyée.",
         """<section class="section"><div class="wrap prose"><h1>Merci, votre demande est envoyée</h1><p class="lead">Nous vous répondons sous 24 h ouvrées.</p><a class="btn btn--foret" href="/">Retour à l'accueil</a></div></section>""",
         priorite=None)

    page("mentions-legales/", "Mentions légales | Groupe Palvert France", "Mentions légales du site groupepalvertfrance.fr.",
         f"""<section class="section"><div class="wrap prose">{{{{FIL}}}}<h1>Mentions légales</h1>
<h2>Éditeur</h2><p>{SOCIETE['nom']}<br>{e(SOCIETE['siege'])}<br>SIRET : {e(SOCIETE['siret'])}<br>Email : {SOCIETE['email']}<br>Téléphone : {e(SOCIETE['telephone'])}</p>
<h2>Directeur de la publication</h2><p>{e(SOCIETE['directeur_publication'])}</p>
<h2>Hébergement</h2><p>{e(SOCIETE['hebergeur'])}</p>
<h2>Propriété intellectuelle</h2><p>Les textes, logos et images de ce site sont la propriété de {SOCIETE['nom']}. Toute reproduction sans autorisation est interdite.</p></div></section>""",
         fil=[("/mentions-legales/", "Mentions légales")], priorite="0.2")

    page("confidentialite/", "Politique de confidentialité | Groupe Palvert France", "Comment Groupe Palvert France traite vos données personnelles.",
         f"""<section class="section"><div class="wrap prose">{{{{FIL}}}}<h1>Politique de confidentialité</h1>
<h2>Données collectées</h2><p>Les formulaires de devis et de contact collectent votre nom, société, email, téléphone et le contenu de votre demande. Ces données servent uniquement à vous répondre et à établir votre devis.</p>
<h2>Durée de conservation</h2><p>Trois ans à compter de notre dernier échange, sauf obligation légale contraire.</p>
<h2>Cookies</h2><p>Ce site n'utilise aucun cookie publicitaire ni de mesure d'audience nécessitant votre consentement.</p>
<h2>Vos droits</h2><p>Vous pouvez accéder à vos données, les rectifier ou les faire supprimer en écrivant à <a href="mailto:{SOCIETE['email']}">{SOCIETE['email']}</a>. Vous pouvez aussi saisir la CNIL.</p></div></section>""",
         fil=[("/confidentialite/", "Confidentialité")], priorite="0.2")

    page("404.html", "Page introuvable | Groupe Palvert France", "Cette page n'existe pas.",
         """<section class="section"><div class="wrap prose"><h1>Page introuvable</h1><p class="lead">Cette page a peut-être changé d'adresse avec notre nouveau site.</p><div class="btns"><a class="btn btn--foret" href="/">Accueil</a><a class="btn btn--contour" href="/palettes/">Nos palettes</a></div></div></section>""")

    # Fichiers techniques
    (OUT / "logo.svg").write_text(LOGO_SVG.format(s=64).replace(' aria-hidden="true"', ' xmlns="http://www.w3.org/2000/svg"'), encoding="utf-8")
    urls = "".join(f"<url><loc>{DOMAINE}/{c}</loc><priority>{p}</priority></url>" for c, p in PAGES)
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n', encoding="utf-8")
    robots = "User-agent: *\nDisallow: /\n" if PREVIEW else f"User-agent: *\nDisallow: /merci/\nSitemap: {DOMAINE}/sitemap.xml\n"
    (OUT / "robots.txt").write_text(robots, encoding="utf-8")
    print(f"{len(PAGES)} pages générées dans {OUT}")


if __name__ == "__main__":
    build()
