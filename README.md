# Découvre Bitcoin · le site

Le site de **Découvre Bitcoin** (https://decouvrebitcoin.fr/) : le guide en français pour commencer Bitcoin, Bitcoin seulement.
Quatre piliers (Comprendre, Obtenir, Sécuriser, Utiliser), les cours fondamentaux à suivre ici sans compte, le catalogue des cours,
tutos et ressources de Plan ₿ Academy, la FAQ, les archives et l'histoire du projet.

C'est un **site statique** : un script Python assemble des fragments HTML, une feuille de style et des données en pages prêtes à
servir. Pas de framework, pas de JavaScript à compiler. Hébergé sur GitHub Pages.

**Ce qui manque encore : [`A-FAIRE.md`](A-FAIRE.md).**

## Construire

Il faut Python 3.12 ou plus, avec PyYAML et Pillow :

```sh
pip install -r requirements.txt
make build        # dist/ refait de zéro (~10 s ; ~1 min la première fois, le temps de réduire les images)
make verifie      # parcourt dist/ dans Chromium : liens cassés, erreurs console, débordement (390 et 1440 px)
make propre       # efface dist/ et le cache d'images
```

`make verifie` demande Playwright (`pip install playwright && python -m playwright install chromium`) ; s'il est installé dans
un autre Python : `make verifie PYTHON_PW=<ce python>`. Pour regarder le site : `python3 -m http.server -d dist`.

Le build **échoue** s'il manque une donnée (le contenu, un cours ou un tuto inconnu de la table des liens) ou s'il reste dans
`dist/` une marque de travail en cours (`a-faire`, `todo`, `her-aposer`, `her-afournir`, `lorem`).

## L'arborescence

```
src/
  build/       le build : build.py (tête, menu, pied, assemblage) + un générateur par section, commun.py (chemins, e(), SVG)
  pages/       une page = un fragment HTML (accueil, piliers, manifeste, légal, 404…)
  css/         la feuille de style en modules ; l'ordre des noms (00-, 01-, …) EST la cascade ; dist/style.css est généré
  js/          les scripts écrits à la main (site.js partout, les autres par page)
  static/      copié tel quel : polices, favicons, logo, logos partenaires, images des archives
donnees/       ce que lisent les générateurs
  contenu/     l'extrait du dépôt de contenu Plan ₿ Network (cours, tutos, ressources) : SOURCE.txt dit d'où et de quel commit
  cours/       catalogue, tutos, likes, compteurs     faq/   questions et réponses     communautes/   relevé BTC Map
  archives/    articles, flux podcasts, listes YouTube, pages de l'ancien site
  liens-pba-fr.yml   les URL Plan ₿ Academy (copie filtrée, voir plus bas)     pictos.py   les pictos (copie, voir plus bas)
outils/        extraire-contenu.py, sync-pictos.sh, sync-liens-pba.py, verifie.py, liens_externes.py (liens externes morts → donnees/liens-morts.json)
dist/          la sortie (ignorée par git)
```

Notes de référence à la racine : `A-FAIRE.md` (ce qui manque avant et après la mise en ligne), `architecture.md`, `design-system.md`,
`redirections.md` (les 105 anciennes URL), `notre-histoire-sources.md`, `liens-externes.md`, `piliers-v3.md`.
Le build ne les lit pas.

## Ajouter une page

1. Créer `src/pages/<nn>-<nom>.html`. La première ligne est le bloc meta :
   `<!--meta {"path": "nom/", "title": "… · Découvre Bitcoin", "desc": "…", "classe": "page-…", "ariane": [["Accueil", ""], ["Nom", null]]} -->`
   (`js` : des scripts de `src/js/` en plus de site.js ; `ld` : un bloc schema.org ; `pilier` : voir plus bas).
2. Écrire le corps : des `<section>` dans `<div class="w">`, les classes existantes de `src/css/`.
3. Styles propres à la page : un module `src/css/<nn>-<nom>.css` (le numéro le place dans la cascade).
4. Mettre un lien dans le menu ou le pied si besoin (`MENU` et `pied()` dans `src/build/build.py`). La page entre seule dans
   `sitemap.xml`. Une URL qui disparaît va dans `REDIRECTIONS` (build.py) : une page de renvoi est générée.

## Ajouter un bloc dans un pilier

Les 4 piliers (`41-comprendre.html` … `44-utiliser.html`) portent `"pilier"` dans leur meta (étiquette, titre, phrase, sommaire,
cours recommandé) : le build en fait le hero commun (`@HERO_PILIER@`) et ajoute « Choisis ton pilier » en bas. Un bloc est une
`<section class="sc-bloc grain" id="<ancre>">` (une sur deux en `sombre`), texte à gauche, illustration à droite
(`<figure class="sc-visu">@ILLUS:nom@</figure>`), liens « Pour aller plus loin » vers les cours (`@PBA:code@`). Ajouter son
ancre et son titre dans `pilier.sommaire` de la meta.

## Ajouter une illustration

Pictos et illustrations ont **une seule source**, la boîte à outils (`illustrations/pictos.py`), qui sert aussi le Figma, les
vidéos et les livres. `donnees/pictos.py` en est une copie : on ne l'édite pas ici. On dessine l'illustration là-bas (`ILLUS`,
et `ILLUS_M` pour une version mobile), puis `make pictos` (ou `bash outils/sync-pictos.sh <chemin de pictos.py>`) la recopie,
et `@ILLUS:nom@` la pose dans une page.

## Les marqueurs des fragments

| Marqueur | Devient |
|---|---|
| `@P@` | le chemin relatif vers la racine (`../`, `../../`) ; sur la 404, `/` |
| `@PBA:btc101@` / `@PBAT:btc101@` | l'URL / le titre du cours sur Plan ₿ Academy (table `liens-pba-fr.yml`, jamais une URL inventée) |
| `@TUTO:wallet/backup/backup-mnemonic@` | l'URL du tuto (même table ; la fin de la clé suffit si elle est unique) |
| `@ILLUS:nom@` | l'illustration SVG, en ligne |
| `@HERO_PILIER@` · `@CHOISIS@` | le hero commun des piliers · le bandeau « Choisis ton pilier » |
| `@ARIANE@` | le fil d'Ariane (d'après `ariane` dans la meta) |
| `@FONDAMENTAUX@` · `@COMMUNAUTES@` · `@PROJETS:node-nation@` | les cartes des cours fondamentaux · la bande meetups · la section « Nos projets » |
| `@NB_COURS@` · `@NB_TUTOS@` · `@NB_RES@` | les nombres comptés dans le contenu |
| `@GLOSSAIRE@` · `@FLECHE@` | l'URL du lexique Plan ₿ Academy · la flèche des boutons |

## Les données externes

- **Contenu des cours** : `donnees/contenu/` est extrait du dépôt `PlanB-Network/bitcoin-educational-content` (plusieurs dizaines
  de Go) ; seuls les fichiers que le build lit sont gardés. Pour le mettre à jour : `make contenu SOURCE=<clone du dépôt>`, puis
  `make build` et regarder ce qui change. `DB_CONTENU=<clone>` fait lire un dépôt complet sans extraire.
- **Liens Plan ₿ Academy** : `donnees/liens-pba-fr.yml` est une copie filtrée (codes, titres, niveaux, URL) de la table tenue
  depuis l'API publique de planb.academy : `python3 outils/sync-liens-pba.py <table source>`.
- **Catalogue des cours** : `donnees/cours/catalogue-fr.json` (titre, objectif, thème, niveau, heures de chaque cours) se refait
  depuis le dépôt de contenu : `python3 outils/catalogue-cours.py <clone du dépôt>`. Le tutoiement des objectifs se fait au rendu
  (`TUTOIEMENT` dans `src/build/cours_gen.py`), un cours pas encore en ligne sur planb.academy va dans `PAS_EN_LIGNE` (`compteurs.py`).
- **Nombres** : le build recompte cours, tutos et ressources à chaque fois ; `make compteurs` enregistre la mesure et son
  historique dans `donnees/cours/compteurs.json`.
- **Meetups** : `python3 src/build/communautes_gen.py --maj` relève BTC Map dans `donnees/communautes/btcmap-fr.json`.

## Publier et mettre à jour

- **Publication** : `.github/workflows/pages.yml` construit `dist/` à chaque push sur `refonte-2026` et le publie sur GitHub Pages
  (decouvrebitcoin.fr) quand la variable du dépôt `PUBLIER_REFONTE` vaut `oui`. La bascule depuis la page d'attente de `main`
  se fait une fois, avec `bash outils/mise-en-ligne.sh`, qui fait aussi de `refonte-2026` la branche par défaut (GitHub ne lance
  les crons que là). Retour arrière : `bash outils/mise-en-ligne.sh --retour`.
- **Contenu des cours, chaque semaine** : `.github/workflows/contenu.yml` (lundi 05:17 UTC, ou à la main depuis l'onglet
  Actions) relit la branche `dev` du dépôt de contenu (seulement les fichiers de `outils/contenu-motifs.txt`), refait
  `donnees/contenu/` et les compteurs, construit, et si quelque chose a changé commite sur `refonte-2026` puis relance la
  publication. Un build cassé ne commite rien.

## Les règles

- **Pas de faux texte.** Un texte qui manque n'est pas inventé : il est marqué, et le build refuse de sortir tant qu'il reste.
- **Des textes sourcés.** Un chiffre, une date, un nom viennent d'une source (cours, archives, notes) ; les URL des cours et
  tutos viennent de la table, jamais tapées à la main.
- **Le mobile n'est pas un portage.** Menu, densité et navigation sont pensés pour le téléphone (`90-mobile.css`), pas rétrécis.
- On tutoie, calme et factuel. Le contenu se lit sans JavaScript ; les animations respectent `prefers-reduced-motion`.
- La sortie se regénère : on n'édite jamais `dist/` ni `style.css`.

## Licence

Le code et les textes de ce dépôt sont sous licence [Creative Commons BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.fr)
(texte complet dans `LICENSE`), sauf mention contraire. Le contenu des cours (`donnees/contenu/`) vient du dépôt
`PlanB-Network/bitcoin-educational-content`, sous la même licence. Les logos et marques de tiers restent à leurs propriétaires.
