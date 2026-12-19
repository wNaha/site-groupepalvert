# Groupe Palvert France — proposition de refonte

Site statique multipage en français, HTML + CSS + JavaScript natifs, sans dépendance de compilation. Les 24 pages reprennent les routes publiques de la version initiale. La charte proposée utilise le vert forêt, le vert dynamique, le bois naturel et le blanc minéral.

## Visualiser sur votre ordinateur
- Décompresser l'archive.
- Ouvrir `index.html` dans le dossier décompressé.
- Utiliser les menus et le catalogue. Le site fonctionne également via un serveur HTTP local.
- Le HTML autonome fourni séparément contient toutes les pages et styles sous forme de démonstration navigable.

## Déployer sur GitHub Pages
1. Créer une branche de test ou sauvegarder le dépôt actuel.
2. Copier tout le contenu décompressé (y compris `.nojekyll`, `assets` et les dossiers de pages) à la racine du dossier publié par GitHub Pages.
3. Vérifier la configuration de la branche et du dossier de publication. Les liens sont relatifs : aucun chemin de serveur absolu ou nom de dépôt n’est imposé.
4. Tester la navigation, le catalogue, les liens de devis, le formulaire, les menus clavier et l'affichage sur vos appareils.
5. Pour production, renseigner l'URL définitive et générer un sitemap/canonical appropriés.

## Organisation
- `index.html` : accueil
- `services/` : hub et 5 fiches métier
- `palettes/` : catalogue (recherche, filtres, comparateur 3 produits) et 6 fiches
- `sites/` : présentation et fiches des 2 implantations
- `environnement/`, `a-propos/`, `recrutement/`, `contact/`
- `devis/` : formulaire conditionnel, avec URL préremplie depuis chaque prestation et produit
- `mentions-legales/`, `confidentialite/` : brouillons à compléter impérativement avant mise en production
- `assets/style.css`, `assets/app.js` : styles et interactions communs
- `assets/*.webp` : logo concept et photographies illustratives

## Important avant publication
- Les photographies et le logo sont des concepts générés, non contractuels. Remplacer les photographies d’illustration par des photos réelles du client ; valider et vectoriser le logo et vérifier sa disponibilité.
- Compléter toutes les informations de société, coordonnées, adresse exacte de Pontault-Combault et horaires. Aucun chiffre d’affaires, stock, certification, capacité, nom de client ou avis n'a été inventé.
- Vérifier les promesses de livraison et d'enlèvement en 24 h, les zones et la disponibilité. Les textes les laissent volontairement à confirmer selon le devis.
- Vérifier les données techniques et les certifications éventuelles des références de palettes. Les images du catalogue ne prouvent aucun marquage ni conformité.
- Valider les mentions légales et la politique de confidentialité. Ne pas publier les brouillons en l'état.
- Le formulaire est statique : il prépare un récapitulatif et un courriel adressé à **contact@groupepalvertfrance.fr**, sans transmission ni stockage automatique. L'utilisateur doit envoyer l'e-mail lui-même. Connecter un service de réception de formulaires ou un serveur si un envoi direct est souhaité (validation serveur, anti-spam, confirmation de réception, politique de données).
- Tous les textes et choix graphiques sont une proposition à présenter au client.

## Contrôles effectués
Validation syntaxique du JavaScript, parsing HTML, vérification exhaustive des liens et chemins d'images. Un test visuel réel dans un navigateur et un test d'envoi n'ont pas été finalisés dans l'environnement de création ; effectuer les contrôles de recette avant publication.

## Version 2 (décembre 2026)
- Le site est dans `site/`. La prévisualisation GitHub Pages est publiée par `.github/workflows/pages.yml`, qui ajoute `noindex` pour que Google ne l'indexe pas.
- Polices Manrope (titres) et Inter (texte) hébergées dans `site/assets/fonts/` (pas d'appel à Google Fonts, conforme RGPD).
- Ajoutés : balises canonical et Open Graph, données structurées Organization et LocalBusiness (fiches des 2 sites), `sitemap.xml`, `robots.txt`.
- Page Services : cartes avec description et action propre à chaque besoin. Accueil : secteurs clients et « Comment ça marche ».
- Schéma « Une palette, plusieurs vies » redessiné sans chevauchement.

## Version de référence (19 décembre 2026)
`reference/Groupe_Palvert_site_optimise.html` est la version de référence fournie par Alex : un fichier unique (39 pages, navigation en `#/page/`).
C'est elle que publie la prévisualisation GitHub Pages. Le dossier `site/` (pages séparées) est l'ancienne version, à régénérer depuis la référence avant la mise en ligne définitive pour le référencement.
