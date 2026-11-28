# Hoffmann Toiture

Site web de Hoffmann Toiture, couvreur zingueur à Aulnay-sous-Bois (Seine-Saint-Denis), intervention dans un rayon de 30 km.

Le site est mis en ligne automatiquement avec GitHub Pages à chaque modification du dossier site-web : https://electis-wallonie.github.io/hoffmann-toiture/

Organisation : le dossier site-web contient la page (index.html), les styles (css), les icônes (js) et les photos de chantier (images). Le fichier .github/workflows/deploy.yml gère la mise en ligne.


## Pages du site

- `index.html` : page d'accueil
- `fuite-toiture.html`, `renovation-toiture.html`, `gouttieres-zinguerie.html`, `ravalement-facade.html` : pages de destination pour Google Ads (une par service)
- `confidentialite.html` : politique de confidentialité

Les 5 pages sont générées par `outils/generer_site.py` (textes, photos, avis, villes). Après une modification : `python3 outils/generer_site.py`.
Le formulaire (Web3Forms), le suivi Google Ads / pixel Meta et le bandeau cookies sont dans `site-web/js/site.js`.
