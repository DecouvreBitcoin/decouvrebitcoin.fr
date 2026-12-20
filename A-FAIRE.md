# Ce qui manque avant et après la mise en ligne

État au 25/11/2026, à la remise du dépôt. Le site se construit et passe `make verifie` (0 lien cassé, 0 erreur console,
0 débordement). Ce qui suit est ce qu'on n'a pas, ou ce qui reste à décider. Rayer une ligne quand elle est faite.

## À fournir (Rogzy, ou à retrouver ailleurs)

- [ ] **Wall of fame : l'ancienne page DB 2021–2023.** La section est en ligne (`/notre-histoire/`, fondateurs, core
      contributeurs, soutiens, GitHub, relecteurs, auteurs), reconstruite depuis le dépôt de contenu. Il manque l'avant-2023 :
      export WordPress de l'ancienne page, ou capture Wayback de decouvrebitcoin.fr. Pistes : Wayback Machine sur decouvrebitcoin.fr.
      Fait le 27/11 : les 35 patreons, relevés sur les crédits de fin de vidéo. Les mêmes écrans listent 14 « Contributeurs » et
      ~90 « Remerciements » avec leur rôle (correcteur, early believer, seed investor…), pas encore sur le site : à trier.
- [ ] **Soutiens et mécènes** : patreons en ligne (27/11) ; reste la plateforme de dons s'il y en avait une.
- [ ] **Crédits des cours d'avant mai 2023** et la clé des identifiants anonymes (`rabbit-hole`, `zero-shock`…).
- [ ] **Le dépôt de la refonte** `DecouvreBitcoin/db_website` (`team.ts`, `partners.ts`) : plus de clone sur disque.
- [ ] **Ambassadeurs 2023 et invités de La Ligne Orange.**
- [ ] **Photos à fournir** (page Notre histoire) : le magazine DB (L'édition) ; le cadre « Photo à fournir » est retiré (20/12), à remettre avec la photo. Node Nation est complet (photo, logos, GitHub, X, 27/11).
- [ ] **Liens d'affiliation** du guide Démarrer (Bitstack, StackinSat, Paymium, Relai) : aujourd'hui des liens simples.
- [ ] **Image de partage 1200 × 630** : `og:image` est le lapin en 256 px, faute de visuel.
- [x] **L'éditeur des mentions légales** : remis le 20/12 (Découvre Bitcoin SAS, SIREN 904 364 445, siège à Lezennes, capital
      de 1 000 €). Directeur de la publication : « le représentant légal de Découvre Bitcoin SAS » (William, 20/12).
- [x] **Téléphone** (mentions légales) : laissé vide, pas de ligne (William, 20/12) ; le contact reste l'e-mail.

## À trancher

- [ ] **Partenaires réseau** (Mempool, Liquid, RGB, Plan ₿ Network, Bitcoin Bazar) : section retirée de l'accueil et du manifeste
      (Rogzy 27/11), à remettre avec Asi0 : quels partenaires, avec leur accord, et où. Logos gardés dans `src/static/img/logos/`.
      Bitcoin Bazar reste dans le pied de page et le menu À propos.

- [x] Wall of fame : doublons fusionnés (141 contributeurs GitHub) ; les lecturers retirés du dépôt ne sont pas affichés (26/11).
- [ ] Core contributeurs : liste à relire.
- [x] Comprendre : 4 blocs (monnaie, 21 millions, ta banque, or numérique), Rogzy 27/11.
- [ ] FAQ : triée le 25/11 (46 questions) ; la réponse « impôts » ne donne plus de taux, à compléter avec le taux de l'année.

## À vérifier (relecture avant publication)

- [ ] Les textes finaux, page par page (orthographe, ton, chiffres).
- [x] Le contenu des cours vient maintenant de la branche `dev` du dépôt de contenu (20/12, commit 11c0e7e ; `workshop` n'existe
      plus sur le dépôt). Régénéré chaque semaine par `.github/workflows/contenu.yml` (lundi matin, voir le README).
- [ ] Avertissements du build à regarder : un identifiant YouTube invalide dans btc101 (`GdeLB39QdUQv`, bloc d'attente) ;
      deux tutos portefeuille sans texte français, retirés du catalogue.

## Mise en ligne

- [ ] GitHub Pages : publier `dist/` (le build pose `CNAME`, `.nojekyll`, `robots.txt`, `sitemap.xml`, la 404).
- [ ] DNS de decouvrebitcoin.fr vers GitHub Pages.
- [ ] Anciennes URL : GitHub Pages ne fait pas de 301. Les archives gardent leur URL ; les autres redirections sont des pages
      meta-refresh (table `REDIRECTIONS` de `src/build/build.py`). Le plan complet des 105 URL est dans `redirections.md` :
      les vraies 301 demanderaient un autre hébergement ou un CDN devant.
