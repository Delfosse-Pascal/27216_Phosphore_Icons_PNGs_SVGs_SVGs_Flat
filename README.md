# Phosphore — site statique hors-ligne

<!-- bloc-github:debut -->
> 📦 **Dépôt GitHub de la collection « 27216_Phosphore_Icons_PNGs_SVGs_SVGs_Flat »** — fichiers texte uniquement ; les médias restent sur le site.

- 🌐 **Site en ligne** : <https://filedn.eu/llN3kr5vmyEBPIWCwFj3O6h/27216_Phosphore_Icons_PNGs_SVGs_SVGs_Flat/index.html>
- 💾 **En local** : copiez le dossier complet (avec les médias) et double-cliquez sur `index.html`.

## 📁 Contenu du dossier

| Dossier | Contenu (premier niveau) |
|---|---|
| racine | HTML : 1 · sous-dossiers (non versionnés) : 6 |
| `_site/` | HTML : 1 · images : 1 · code : 4 · textes : 1 |
| `9072_PNGs/` | sous-dossiers (non versionnés) : 6 |
| `9072_SVGs/` | sous-dossiers (non versionnés) : 6 |
| `9072_SVGs_Flat/` | sous-dossiers (non versionnés) : 6 |
| `curseurs/` | HTML : 1 · images : 2 · curseurs : 2 |
| `musique/` | HTML : 1 · audio : 9 |

## 🚫 Ce que ce dépôt GitHub contient (et ne contient pas)

- Seuls les **fichiers texte** (HTML, CSS, JS, JSON, Markdown, TXT, scripts) de la racine et des sous-dossiers directs sont versionnés, 10 Mo maximum par fichier.
- **Ne sont pas versionnés** : images, audio, vidéos, polices, curseurs, PDF et ebooks, archives, exécutables, ainsi que tous les sous-dossiers de 2e niveau et plus.
- Un clone du dépôt ne contient donc pas les médias : la consultation complète se fait en ligne ou avec une copie locale du dossier.
<!-- bloc-github:fin -->


Galerie locale des **27 216 icônes Phosphor** de ce dossier, avec **9 musiques** et un **curseur Windows** fait main.
HTML/CSS/JS pur : pas de framework, pas de compilation, pas besoin d'Internet.

## Ouvrir le site

1. Double-cliquez sur **`index.html`** à la racine du dossier.
2. Navigateurs conseillés : **Chrome, Edge ou Firefox** récents.
3. Pour la musique : à la première ouverture du lecteur, le navigateur peut bloquer la fenêtre.
   Cliquez sur l'icône « pop-up bloquée » dans la barre d'adresse et choisissez **Toujours autoriser**.

## Structure

```
index.html                    accueil : présentation, pellicule, cases des dossiers
_site/
  site.css                    styles communs (23 thèmes, menus, grilles, lightbox)
  site.js                     menus, thèmes, polices, lightbox, pellicules, lecteur
  musique.html                lecteur audio (fenêtre indépendante)
  note.svg                    vignette de la case « Musiques »
  generer.py                  générateur du site (à relancer après ajout de médias)
  verifier.py                 contrôle : contraste, liens cassés, pages orphelines
  pages-produites.txt         liste des pages générées et nombre de médias
9072_PNGs/<style>/            index.html + page-2.html … page-31.html (50 icônes / page)
9072_SVGs/<style>/            idem
9072_SVGs_Flat/<style>/       idem   (styles : bold, duotone, fill, light, regular, thin)
musique/index.html            page Musiques : le même lecteur, pour écouter dans la page
curseurs/                     page curseur + cercle-de-braise.cur / -anime.ani / .png
```

Les 3 images JPG à la racine (`curseur voulu.jpg`, `pellicule defilante automatiquement.jpg`, `theme.jpg`)
sont des modèles de référence : elles ne sont pas affichées dans une galerie.

## Fonctionnalités

- **Barre de menus identique sur toutes les pages**, centrée : réseaux sociaux (Pinterest, Flickr, Tumblr, X, YouTube),
  puis la barre en pilules qui reste visible en haut quand on fait défiler la page.
  - **♫ Musique** : ouvre le lecteur dans sa propre fenêtre. Les navigateurs interdisent de lancer un son dans une nouvelle
    fenêtre sans clic à l'intérieur : le lecteur affiche donc un grand bouton **« ▶ Lancer la musique »**, un seul clic suffit.
    Ensuite la musique **continue** quand vous changez de page. Si le lecteur est déjà ouvert, il est réutilisé (pas de doublon)
    et un nouveau clic sur ♫ Musique relance la lecture si elle était en pause, sans repartir du début.
  - **Aa <police>** : chaque clic passe à la police suivante (9 polices Windows : Segoe Script, Georgia, Segoe UI, Cambria,
    Palatino Linotype, Trebuchet MS, Garamond, Verdana, Consolas). Le choix est mémorisé.
  - **⌂ Accueil** : bouton **multicolore**, présent sur chaque page, qui ramène à l'`index.html` racine.
    Depuis le lecteur, il ouvre l'accueil dans la fenêtre principale sans couper la musique.
  - **◐ Thèmes** : panneau de **23 ambiances** (Clair, Sombre, Lavande de Provence, Nuit d'encre…). Chaque bouton montre
    le vrai rendu du thème. Fermeture par clic à l'extérieur, Échap, ou choix d'un thème. Le choix est mémorisé.
    Au tout premier chargement, le site suit le réglage clair/sombre de Windows.
- **Pages d'icônes** : 50 icônes par page, pagination « ‹ Précédent · 1 2 3 … · Suivant › » en haut et en bas.
  Sous chaque icône : nom du fichier, taille (calculée à la génération), dimensions (lues par le navigateur ;
  pour les SVG, la taille du `viewBox`). Chaque dossier a sa propre mise en page : inclinée, maçonnerie, mosaïque,
  tuiles, colonnes décalées, pellicule horizontale. Les fonds des vignettes changent selon le format (PNG, SVG, SVG aplati).
- **Visionneuse (lightbox)** : clic sur une icône → plein écran, ← / → (boutons ou clavier), compteur « 3 / 50 », Échap pour fermer.
- **Pellicule « Copeaux de pellicule »** sur l'accueil : cartes inclinées, défilement à la molette, aux flèches du clavier et à la barre.
- **Pellicule automatique en bas de chaque page** : tous les dossiers défilent en continu ; survol = pause.
- **Lecteur de musique** (fenêtre ♫ Musique et page Musiques) : lecteur audio du navigateur (lecture/pause, progression, volume),
  boutons Préc. / Suiv. / Aléatoire / Répéter, clic sur un titre pour le jouer, taille et durée de chaque morceau,
  enchaînement automatique. Il suit le thème choisi dans le site. En cas de problème (fichier introuvable…),
  un message s'affiche sous les boutons. Le volume est mémorisé sous une clé propre à ce site (`phosphore-volume`),
  pour ne pas entrer en conflit avec vos autres sites locaux.
- **Accessibilité** : tout se pilote au clavier (Tab / Entrée), focus visible, contraste vérifié dans les 23 thèmes,
  animations coupées si Windows demande de réduire les animations.

## Ressources externes et hors-ligne

Chaque page charge aussi, depuis `filedn.eu`, les favicons, `style.css`, `basedusite.css`, `script.js` et `menu.js` du site en ligne.
- En ligne : le menu du site distant s'affiche sous la barre d'outils, les icônes de réseaux sociaux sont ajoutées.
- Hors-ligne : ces fichiers échouent silencieusement (scripts en `defer`) ; le site reste **identique et fonctionnel**.
- `_site/site.css` est chargé après les feuilles distantes et verrouille les couleurs des menus et boutons,
  pour qu'aucun style externe ne rende un texte illisible.

## Curseur

Voir la page **`curseurs/index.html`** : aperçu à essayer, téléchargement (`.ani` animé, `.cur` fixe, `.png`),
installation Windows pas à pas, utilisation et retour au curseur par défaut.

## Régénérer le site après ajout de médias

Les listes de fichiers, tailles et la playlist sont écrites en dur (le navigateur ne peut pas lire un dossier en `file://`).
Après avoir ajouté ou retiré des images, sons ou vidéos :

```
python _site/generer.py
python _site/verifier.py
```

- Il faut Python 3 avec **Pillow** (`pip install pillow`) pour dessiner le curseur.
- Tout dossier contenant au moins un média (image, audio, vidéo) obtient sa page ; un dossier ne contenant que de l'audio
  devient une page musique et alimente le lecteur.
- `verifier.py` affiche le tableau des contrastes par thème, puis signale les liens cassés et pages orphelines (code de sortie 1 en cas d'échec).
- Les thèmes se modifient dans la liste `THEMES` en haut de `generer.py` (relancer ensuite les deux commandes).
