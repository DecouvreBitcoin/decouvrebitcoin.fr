# Site Découvre Bitcoin — le système de design (tokens, styles, noms)

Rogzy, 18/11 : « tes tokens de couleurs, tous ces trucs-là, doivent être scalables… bien noter, harmoniser les noms et les
concepts ». On va beaucoup modifier, un peu au hasard : chaque couleur, taille, espacement passe par un token, jamais une
valeur en dur. Source : le proto v1 (`style.css`, DA v1 d'octobre). Figma : « Site Découvre Bitcoin »
(https://www.figma.com/design/iyZWVez0KWGsmBBn3HVtmn, dossier Yumi).

## Règles
- **Deux étages** : des *primitives* (la palette, cachées, jamais posées directement) → des *rôles* (ce qu'on pose : fond,
  texte, trait, accent). Changer une teinte = changer UNE primitive. Changer où elle sert = changer un alias de rôle.
- **Deux ambiances** : `Clair` (fond crème) et `Sombre` (fond encre). Un bloc sombre = le même composant en mode Sombre,
  jamais une deuxième couleur en dur (en CSS : la classe `.sombre` redéfinit les variables de rôle).
- **Noms en français**, minuscules, `/` dans Figma = `-` en CSS : `texte/discret` ↔ `--texte-discret`.
- Une valeur qui n'a pas de token n'existe pas : on crée le token d'abord, on le note ici.

## Primitives (collection « Palette », masquées)
| Token | Valeur | CSS v1 |
|---|---|---|
| creme/50 | #fffaf1 | --papier |
| creme/100 | #f6efe2 | --creme |
| creme/200 | #ede3d0 | --creme-2 |
| creme/300 | #d9ccb6 | --trait |
| sable/400 | #b8ab97 | --gris-clair |
| sable/600 | #6f655a | --gris |
| encre/700 | #3a3127 | --encre-3 |
| encre/800 | #241e17 | --encre-2 |
| encre/900 | #16120d | --encre |
| orange/100 | #fde6c8 | --orange-pale |
| orange/500 | #f7931a | --orange (le orange Bitcoin) |
| orange/600 | #ff7a00 | --orange-chaud |
| orange/800 | #b85a00 | --orange-texte (orange lisible sur crème) |
| vert/600 | #2f7a3b | (en dur v1 : « fait », statuts) |

## Rôles (collection « Couleur », modes Clair / Sombre)
| Rôle | Clair | Sombre |
|---|---|---|
| fond/page | creme/100 | encre/900 |
| fond/carte | creme/50 | encre/800 |
| fond/creux | creme/200 | encre/800 |
| fond/accent | orange/500 | orange/500 |
| fond/accent-doux | orange/100 | encre/700 |
| texte/principal | encre/900 | creme/100 |
| texte/discret | sable/600 | sable/400 |
| texte/accent | orange/800 | orange/500 |
| texte/sur-accent | encre/900 | encre/900 |
| trait/defaut | creme/300 | encre/700 |
| trait/fort | encre/900 | creme/100 |
| etat/succes | vert/600 | vert/600 |

## Typographie (styles de texte)
Polices : **Archivo** (titres et texte, 850 pour les titres, en capitales), **JetBrains Mono** (étiquettes, chiffres, boutons),
**Fraunces** (citations, italique). Le v1 avait ~40 tailles différentes : on les ramène à cette échelle (taille ordinateur ;
le téléphone réduit les titres par `clamp`).
| Style | Police | Taille / interligne | Remplace en v1 |
|---|---|---|---|
| titre/hero | Archivo 850, capitales | 118 / 0.95 | le h1 d'accueil (clamp 44→118) |
| titre/1 | Archivo 850, capitales | 84 / 0.95 | h1 de page (64–96) |
| titre/2 | Archivo 850, capitales | 64 / 1 | h2 de section (46–68) |
| titre/3 | Archivo 850, capitales | 36 / 1.05 | titres de cartes larges (26–46) |
| titre/4 | Archivo 800 | 22 / 1.1 | titres de cartes (18–32) |
| texte/grand | Archivo 400 | 19 / 1.55 | chapeaux |
| texte/corps | Archivo 400 | 17 / 1.6 | le corps |
| texte/petit | Archivo 400 | 15 / 1.5 | légendes (14–16) |
| mono/etiquette | JetBrains Mono 500, capitales, +0.12em | 12 / 1.2 | les `.tag` (11–13) |
| mono/bouton | JetBrains Mono 600, capitales | 13 / 1 | boutons, liens fléchés |
| citation | Fraunces 400 italique | 22 / 1.4 | les « » |

## Espacements et rayons (collection « Mesure »)
espace/1 4 · espace/2 8 · espace/3 12 · espace/4 16 · espace/5 24 · espace/6 32 · espace/7 48 · espace/8 72 · espace/9 120 ·
gouttiere 72 (ordinateur ; --gutter) · largeur/contenu 1320 · hauteur/nav 72 · rayon/aucun 0 (la DA est carrée) · trait/epaisseur 1.

## Les concepts du site (le même nom partout : Figma, code, nos échanges)
| Concept | Ce que c'est |
|---|---|
| hero | le haut de page, titre + chapeau + boutons |
| etape | une carte numérotée du parcours (Démarrer, Comprendre…) |
| bloc | une section pleine largeur, Clair ou Sombre |
| carte | un encadré cliquable |
| etiquette | le petit texte mono avec carré orange (« 01 — LE CHEMIN ») |
| bouton | plein orange (principal) ou contour (secondaire), texte mono, flèche |
| bandeau | la ligne orange « Ne donne jamais tes 12 mots » |
| courbe | les courbes orange légères (exploration A, choix de Rogzy 13/10) |
| pied | le pied de page |

## Codes de section (pour se parler précisément)
Chaque bloc porte un code `PAGE-NN` dans Figma : ACC (Accueil), VAL (Nos valeurs), HER (Notre histoire), FAQ, ARC (Archives), GUI (Guides),
DEM (Obtenir), SEC (Sécuriser), NOE (Utiliser), POU (Comprendre), PEN (Penser Bitcoin), ALT (altcoins), OU (Où en es-tu), PLA, LEG (légal), ERR (404).
« ACC-04 : retire » est clair pour nous deux.

## Figma : comment c'est rangé (19/11)
- **Page « 🗺 Architecture du site » (101:3, frame 104:3, 19/11)** : l'arbre « Tout le site, d'un regard ». Décision de Rogzy : 4 piliers seulement (Comprendre, Obtenir, Sécuriser, Utiliser), chacun 3-4 sections, qui expliquent brièvement puis renvoient aux cours Plan ₿ Academy ; menu Comprendre · Obtenir · Sécuriser · Utiliser · Nous. Les « guides » étaient de faux cours : leur contenu rentre dans les piliers. Retirés : page Guides, Penser Bitcoin, Pourquoi pas les altcoins (ira dans Nos valeurs). Où en es-tu = V2. Guides poussés (héritage, cybersécurité) = Ressources, plus tard. L'ancienne carte 7 colonnes est dans Archive.
- **Page « 👉 Les 4 piliers » (107:3, 19/11)** : une seule page, 4 frames côte à côte (Comprendre 107:4, Obtenir 107:151, Sécuriser 107:281, Utiliser 107:417).
  Rogzy : « réutilise ce que t'avais créé, les infographies, au bon endroit ». Chaque pilier = les sections d'origine clonées depuis Archive :
  Comprendre = hero Pourquoi Bitcoin + mille-feuille (ancien Accueil 2:197) + 4 couches + 21 M + prix + cinq cours ; Obtenir = tout le guide Démarrer ;
  Sécuriser = guide Sécuriser + « Sans langue de bois · 12 mots » (ancien Accueil 2:252) ; Utiliser = guide Nœud. Badges « En préparation » retirés.
  Hero identique sur les 4 (« Hero · pilier », Rogzy 19/11) : fil d'Ariane, étiquette « Pilier 0X », titre deux tons aux 4 carrés, texte court, « Cours recommandés · Plan ₿ Academy »
  (2-3 cours en petites puces mono), sommaire minimal à droite (4 lignes max, sans traits), sans courbe.
  Easy wins (19/11) : 20 liens « ↗ » remplacés par le Bouton principal (→) ; « Ce qui est prévu · Trois étapes, déjà tracées » retiré ; « Et les autres cryptos ? » retiré, « Passer à l'action : Obtenir → ». Juste après, la première section est sur fond clair (Comprendre ouvre sur « Une monnaie » ; mille-feuille retiré).
  L'ancienne structure (Comprendre, Penser Bitcoin, altcoins, Obtenir, Sécuriser, Utiliser, Guides, Où en es-tu) est dans Archive, ses 8 pages supprimées.
- Menu (19/11, 3e décision, codé dans le proto) : **Accueil · Les 4 piliers ▾ · Nos contenus ▾ · À propos ▾** + « Je me lance » → Comprendre. Les 4 piliers ▾ = Comprendre, Obtenir, Sécuriser, Utiliser ; Nos contenus ▾ = Cours, Tutos, Ressources ; À propos ▾ = Notre manifeste, Notre histoire (« about us » de Rogzy, en français). ~~Comprendre · Obtenir · Sécuriser · Utiliser · Nous~~. Pied au même vocabulaire : Ressources (FAQ, archives, lexique) · Les 4 piliers · Nos contenus · À propos (Notre manifeste, Notre histoire, Nous contacter). Le composant Figma « En-tête · site » (92:97) montre encore l'ancien menu : à mettre à jour.
- Pages : Système │ ✅ Accueil │ ✅ Nos valeurs · ✅ Notre histoire · ✅ Archives · ✅ FAQ │ les 4 piliers (👉 Comprendre + Penser Bitcoin + altcoins,
  Obtenir, Sécuriser, Utiliser, Guides, Où en es-tu à repenser) │ utilitaires (Plan, Merci, Confidentialité, Mentions, 404) │ Archive.
  Préfixes : **✅ fait · 👉 la prochaine · ⬜ à faire**. Une page finie passe ✅ et la suivante 👉.
- Une page validée n'a qu'une frame à x 0, « <Page> · ordinateur ». Ses états à côté (ex. les détails de projets de Notre histoire) sont posés à sa droite.
- **Page « Archive » (58:2)** : toute version remplacée y part, renommée « <page> · <version> · <date> », posée à droite de la précédente. Rien n'est supprimé.
  À y reprendre pour les piliers : l'encart 12 mots, le mille-feuille 4 couches, « sans langue de bois / ton portefeuille ».
- **Composants (page Système)** : « En-tête · site » (92:97) · « Pied · site » (98:464, avec le bandeau 12 mots) · « Bouton · principal » (98:1602, Taille normal / grand) ·
  « Bouton · secondaire » (99:343, contour, pour fond sombre) · « Filtre » (98:1609, État actif / inactif) · « Bouton · plus » (98:1618, fermé / ouvert) ·
  « Choisis ton pilier » (113:331, bandeau orange, les 4 piliers en cartes ; sur l'instance la carte du pilier en cours est en encre ; en bas de chaque pilier, Rogzy 19/11) ·
  « Icône · YouTube » (90:2) · « Icône · Texte » (90:4) · « Partenaires réseau (logos) » (84:22, sur Nos valeurs).
  Header et pied sont en instance sur les 18 pages ; les boutons, filtres et « + » sur les pages validées (les pages ⬜ les auront en étant refaites).
  Un élément commun à plusieurs pages est toujours une instance, jamais une copie.
- Couleurs : 93 % des peintures sont liées à la Palette. Hors système, à harmoniser : #757575, #ffffff (défauts de capture), #f8a640, #b3a796, #8e8273,
  #3f9d57, #000000, #3a2a14, #2b231a, #fff3c4. Pas encore fait : lier les textes capturés aux 11 styles.

## Règles de Rogzy pour toutes les pages
- **Pas de faux texte plausible** : texte sourcé, sinon lorem visible. Pas de légende ni de sous-titre décoratif. Pas catégorique sur la data.
- **Structure = 4 piliers** : Comprendre · Obtenir (jamais « Acheter ») · Sécuriser · Utiliser. Mêmes mots et numéros partout.
- Le site tutoie. Le manifeste vouvoie (« vos propres clés ») : à trancher.

## État de chaque page

**Proto codé au nouveau format (19/11).** Menu, pied (avec Contenus), accueil 57:2, les 4 piliers (« Hero · pilier », « Choisis ton pilier » en bas) et Plan du site sont dans `proto/`. URL des piliers : `/comprendre/`, `/obtenir/`, `/securiser/`, `/utiliser/` ; les anciennes redirigent (`redirections.md`). **Notre manifeste** (`/manifeste/`, ex Nos valeurs, frame 83:2) et **Notre histoire** (`/notre-histoire/`, frame 67:2 ; ses 9 projets en `/notre-histoire/<projet>/` depuis les frames de détail, `_build/histoire_gen.py`) sont recodés sur leurs maquettes (19/11) ; les v1 `/nous/` et `/heritage/…` redirigent (`redirections.md`).

**Utilitaires (V1 à relire, 19/11).** Plan du site (29:2) : hero gardé, l'arbre « Tout le site, d'un regard » (copie de la page Architecture, notes internes retirées),
parcours type et navigation retirés. Merci (30:2) et 404 (34:2) : la section « en attendant / tu cherchais peut-être » remplacée par « Choisis ton pilier ».
Confidentialité (32:2) et Mentions légales (33:2) : textes du proto gardés, à vérifier par Rogzy (« aucun cookie », l'éditeur, l'hébergeur). Badges proto retirés partout.

**Cours et LMS (Rogzy 19/11, à maquetter).** Un mix : (1) une page catalogue « Nos cours » qui met en avant TOUT Plan ₿ Academy (cours, tutos, ressources,
tirés du dépôt de contenu), en sommaire simple avec une mini description, et renvoie vers l'Academy (on ne réhéberge pas tout) ;
(2) les 3-4 cours fondamentaux réhébergés sur DB, sans compte, propres (vidéos, texte), pour la confiance ; « pour aller plus loin, crée ton compte sur l'Academy ».
Chantier `lms-db-fr`.
Page Figma « 👉 Nos cours (tests) » (118:4, 19/11), logique UX reprise du LMS (`~/pba/lms`, learn-anytime, page cours, page chapitre) :
test A catalogue en sommaire par thème (118:5) · test B catalogue en grille de cartes façon LMS (118:865) · page du cours BTC 101 (119:184 : tags, but, infos,
description + objectifs, programme en accordéon, « examen et certificat sur l'Academy ») · page chapitre 1.1 (119:401 : barre du cours, timeline par partie,
vidéo YouTube, texte, quiz 5 questions, chapitre suivant, sommaire du cours à droite ; sans compte, progression dans le navigateur).
✅ VALIDÉ (Rogzy 19/11) : la V2 Contenus et l'UX du cours BTC 101 (page du cours + chapitre) — page Figma « ✅ Contenus (cours, tutos, ressources) », V1 A/B en Archive. V2 : menu « Contenus ▾ » (Cours · Tutos · Ressources) dans l'en-tête ; 3 pages `V2 · Contenus · Cours` (121:373 :
fondamentaux avec vignettes du dépôt, catalogue en liste Bitcoin › Sécurité › Minage › Société › Entreprise › Protocole, étiquette Ici/PBA + icône GitHub
par ligne, plus de barres de niveau, phrase « suivi… compte Plan ₿ Academy / tout reste gratuit et sans compte ») · `Tutos` (123:467, 8 catégories × 5) ·
`Ressources` (123:1050, 9 catégories) ; composants « Contenus · bandeau » (123:443) et « Icône · GitHub » (121:7) ; mention « LMS de Plan ₿ Academy · contenu
Plan ₿ Network CC BY-SA 4.0 » en bas des pages cours et chapitre ; section « Le projet en questions » (123:1396) à placer dans la FAQ ou Notre histoire.
Données réelles : `cours/catalogue-fr.json` (46 cours FR, 319 tutos, ressources ; tiré du dépôt de contenu). Lorem pour les textes d'accroche.

**Header (tout le site).** Instance de « En-tête · site » : fond encre, liens 15 px Archivo ExtraBold, bouton orange avec texte encre (jamais blanc sur orange).
Le soulignement orange de la section en cours : dans le proto, calculé d'après l'adresse de la page (19/11) — Accueil sur l'accueil,
« Les 4 piliers » sur un pilier, « Nos contenus » sur cours/tutos/ressources (et les pages de cours), « À propos » sur le manifeste et Notre histoire
(projets compris) ; la sous-page ouverte est en orange dans son déroulant. Rien de souligné sur la FAQ, les Archives et les pages légales.
Déroulants : au clic, un seul ouvert à la fois, Échap ou clic dehors ferme ; sur téléphone, les 3 groupes sont dépliés dans le menu (titre gris, liens en retrait).
Menu (Rogzy 19/11, remplacé le même jour, voir plus haut) : ~~Guides · Comprendre · Nous~~ ; « Où en es-tu ? » est sorti du menu. Pied : Ressources · Les piliers · Découvre Bitcoin, et sous le logo le bouton « Commencer avec BTC 101 → » (Rogzy 19/11).

**✅ Accueil (57:2, validé 18/11, « générique mais v1 »).** En-tête · hero spirale C4 (le parcours : Comprendre, Obtenir, Sécuriser, Utiliser ; trait 1 px) ·
01 parcours (4 cartes sur un rail orange, phrase deux tons, bouton « Commencer par comprendre ») · 02 qui on est (francophone, « Ils nous ont soutenus » :
Fulgur Ventures, Tether, Paymium, StackinSat, Le Cercle du Coin, logos à fournir ; puis l'instance « Partenaires réseau ») · 03 nos valeurs · 04 nos programmes
(@NB_COURS@ cours, @NB_TUTOS@ tutoriels comptés dans le dépôt par `_build/compteurs.py`, 4 guides) · 05 réseaux · bandeau 12 mots · pied. « Où en es-tu ? » est retiré (à repenser en outil). Liens : `liens-externes.md`.
Le design est à retravailler plus tard (« très IA »).

**✅ Nos valeurs (83:2) = Notre manifeste, codé `/manifeste/` (19/11).** Titre (« Notre manifeste. ») → Qui on est (texte de Rogzy, « consortium d'éducateurs… depuis plus de 8 ans… gratuit et open source ») + liens
Notre histoire / Nos programmes → le manifeste en grand sur crème (texte exact de Plan ₿ Academy, `manifeste-source-fr.txt`) → Nos engagements en 3 colonnes
(ce qu'on enseigne, comment, ce qu'on n'enseignera jamais ; tirés du manifeste) → « Nous faisons partie de ces réseaux » (Mempool à confirmer, Liquid, RGB,
Plan ₿ Network, logos à poser) → pied.

**✅ Notre histoire (67:2), codé `/notre-histoire/` (19/11).** Notre histoire = ce qu'on a fait ; Nos valeurs = qui on est. Hero → HER-02 frise en 4 phases : 1 Lancement (2019, Rogzy :
site, YouTube, podcasts, conférences, boutique) · 2 Collectif DB (éducateurs, 10 cours, ambassadeurs, Attakaï, Node Nation) · 3 PlanB Network (2023 avec
Giacomo Zucco, ouverture aux autres éducateurs ; 2026 Plan ₿ Academy indépendante, DB relancé) · 4 2027 « Projet résilience » en teaser (open source
everything, collectif AsiMov). → HER-03 Nos projets : liste 1/4 (pastille + titre) + panneau 3/4 ; 9 projets (YouTube, podcasts, conférences, boutique,
édition, ambassadeurs, Attakaï = tout le minage dont Nerd Miner, Node Nation mis en avant, PlanB Network). Le voyage au Salvador n'est pas un projet.
Une frame de détail par projet à droite, plus deux « hors liste (à redétruire ?) » : L'académie, Nerd Miner. Dans le proto : chaque détail = une page `/notre-histoire/<projet>/` (youtube, podcasts, conferences, boutique, edition, ambassadeurs, attakai, node-nation, planb-network), même section, son panneau ouvert, « Projet précédent / suivant » en boucle ; les deux « hors liste » ne sont pas codés (`/heritage/academie/` → planb-network, `/heritage/nerd-miner/` → attakai). Les liens « à fournir » sont des cadres pointillés, pas des boutons.
→ HER-04 Wall of fame en texte, sans têtes : Membres fondateurs (Rogzy, Asi0, Lounès, Muriel) → Core contributeurs → Ils nous ont soutenus → GitHub →
relecteurs et traducteurs → auteurs et professeurs. Sources des projets : `notre-histoire-sources.md`.

**✅ FAQ (89:1866).** Hero : « Une réponse courte, puis pour aller plus loin… » + « Des réponses écrites par des humains, sans IA. Mais sens-toi libre de
demander à ton IA préférée. » → recherche + filtres → sections A à G resserrées, un seul trait foncé sous chaque titre ; chaque question porte l'icône
YouTube (46) ou Texte (4 : 11, 18, 21, 45) → Q1 montrée ouverte (réponse lorem, « Pour aller plus loin » + la vidéo) → « Une question qui n'existe pas ici ?
Merci de simplement nous contacter : contact@decouvrebitcoin.com ». Pas de mode tri. Aucune réponse n'est encore écrite (ni Whisper, ni Plan ₿ Academy).
Pas de Doodling Bitcoin (travail de David St-Onge) : on met en avant les vidéos DB. Questions : `faq/questions-v1.md`.

**✅ Archives (96:20, validée 19/11).** Hero (« 42 articles · 2021 – 2023 · archivés », les articles gardés à leur adresse, « les meilleurs
reviendront, rafraîchis, dans un futur blog ») → recherche + 7 filtres → liste datée (date, titre, thème, « Lire l'archive → »). V1 = la v0 avec le header
en composant, les flèches ↗ (rendues en emoji) remplacées par →, sans le badge proto. Tri et valeur
blog : `archives-analyse.md`.

## Échelle (Rogzy 21/11 : « tout est trop gros », il lit à 80 %)
Sur ordinateur (≥ 1000 px), la page entière est rendue à 80 % : `html{font-size:80%}` et `--vw:.8vw` dans
`src/css/02-base.css` (depuis le 22/11, plus de propriété `zoom` ni de `--zoom`). Tout le CSS est en rem ; les
valeurs fluides passent par `var(--vw)`. Mobile inchangé. Pour revenir : retirer ces deux réglages. Les sources du CSS sont
les modules de `src/css/` (l'ordre des noms est la cascade, les seuils sont documentés dans `01-jetons.css`) ;
`dist/style.css` est entièrement généré. Figma : les frames de 1440 restent dessinées à 100 % ; un écran de 1440 les
voit réduites à 80 %.
