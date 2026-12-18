# Site Groupe Palvert France

Site statique sur mesure : 24 pages HTML, sans CMS, sans cookie, polices hébergées sur le site (conforme RGPD).

## Contenu du dossier
- `build.py` : génère le site. Les coordonnées, produits et services sont en haut du fichier.
- `static/` : feuille de style, polices, script du menu mobile, `envoi.php` (formulaires), `.htaccess`.
- `public/` : le site prêt à mettre en ligne (régénéré par `python3 build.py`).
- `redirections-w2m/.htaccess` : redirections 301 de l'ancien site w2m.fr.

## À compléter avant la mise en ligne
Les valeurs entre crochets dans `build.py` : adresse de Pontault-Combault, horaires, téléphones, SIRET, siège, hébergeur,
directeur de publication, chiffres clés ([X] m², [NOMBRE]), dimensions des palettes perdues, pays import-export,
histoire, postes ouverts. Puis les photos (zones beiges).

## Mise en ligne
Hébergement Apache avec PHP (OVH, o2switch, Hostinger…) : copier le contenu de `public/` à la racine.
Les formulaires envoient un email via `envoi.php` à l'adresse réglée en tête du fichier.
