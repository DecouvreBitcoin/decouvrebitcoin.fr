# L'architecture du nouveau decouvrebitcoin.fr : toutes les pages, tous les blocs (v1, 09/10/2026)

Point de départ : **l'atelier** (les réponses de Rogzy), le brief et la relecture de Yumi. Rien ne vient des maquettes rejetées.
Ce document décrit **quoi** et **pourquoi**, avec le mouvement de chaque bloc. Le **comment visuel** (la direction artistique) se
décide ensuite, à partir de références que Rogzy aura validées.

Cible : un vrai site, **stylé, dynamique, clair, explicatif, animé**, statique sur le VPS, avec un référencement Google propre.

---

## Les principes (valables pour chaque page)
1. **Expliquer en montrant** : chaque idée difficile a sa visualisation animée (le mille-feuille, la banque contre Bitcoin, les 12 mots,
   la ligne qui descend). Peu de texte, beaucoup de sens. Ce que Rogzy fuit : **le trop de texte et le bug**.
2. **Le mouvement sert la compréhension** : il se déclenche au défilement (scroll), l'apparition est progressive et il y a des micro-interactions au
   survol et au clic. Jamais de mouvement gratuit. Pour ceux qui le demandent (`prefers-reduced-motion`), tout reste lisible sans animation.
3. **Le parcours « pourquoi → comment → je le fais en sécurité → c'est fait »** est la colonne vertébrale du site : on le retrouve
   sur l'accueil, dans chaque guide et dans l'outil « où en es-tu ? ».
4. **DB guide, PBA enseigne** : DB dit quoi, dans quel ordre et pourquoi, puis renvoie vers le cours ou le tuto PBA (URL de la table de Yumi).
   Jamais de doublon de contenu.
5. **Ton** : on tutoie, calme et factuel, sans langue de bois sur les risques, et rassurant (« c'est normal au début »).
   Une marque sans visage (peut-être plus tard le lapin IA, ou des vidéos de Rogzy).
6. **Rapide et léger** malgré l'animation : un site statique, des animations CSS et JS ciblées, des images optimisées. Pas d'usine à gaz.

---

## Le plan du site

| # | Page | URL (de travail) | Au lancement ? |
|---|---|---|---|
| 1 | Accueil | `/` | ✅ |
| 2 | Guide « Démarrer avec Bitcoin » | `/guides/demarrer/` | ✅ (le guide du lancement) |
| 3 | Outil « Où en es-tu ? » | `/ou-en-es-tu/` | ✅ en version simple (3 questions → un plan) |
| 4 | Pourquoi Bitcoin | `/pourquoi-bitcoin/` | ✅ |
| 5 | Pourquoi pas les altcoins | `/pourquoi-pas-les-altcoins/` | ✅ (page courte) |
| 6 | Les guides (l'index) | `/guides/` | ✅ (Démarrer + 3 « bientôt » avec « préviens-moi ») |
| 7 | Guide « Sécuriser tes bitcoins » | `/guides/securiser/` | après (le 2ᵉ, d'après les données de Yumi : 10 119 impressions) |
| 8 | Guide « Penser Bitcoin » | `/guides/penser-bitcoin/` | après |
| 9 | Guide « Ton propre nœud » | `/guides/noeud/` | après |
| 10 | L'accompagnement privé | `/accompagnement/` | ✅ (sans prix : « parlons-en ») |
| 11 | Nous | `/nous/` | ✅ |
| 12 | L'héritage (l'index) | `/heritage/` | ✅ |
| 13 | L'héritage, une page par projet | `/heritage/<projet>/` | ✅ pour les principaux, les autres au fil de l'eau |
| 14 | Les archives, par type (articles, podcasts, vidéos, librairie) ; les 51 textes de l'ancien site à leur adresse d'origine | `/archives/`, `/archives/articles/`, `/archives/podcasts/`, `/archives/videos/`, `/archives/librairie/`, `/<slug d'origine>/` | ✅ (servies telles quelles, datées) |
| 15 | Le lexique | renvoi vers le glossaire PBA (768 termes) | lien seulement |
| 16 | Pages légales | `/mentions-legales/`, `/confidentialite/` | ✅ |
| 17 | Page 404 | – | ✅ (utile et drôle, pas une impasse) |
| 18 | Confirmation de la newsletter | `/merci/` | ✅ |

**Navigation principale** : Guides · Où en es-tu ? · Pourquoi Bitcoin · Nous. Un bouton d'appel, toujours visible : « Je me lance ».

---

## 1. L'accueil, bloc par bloc

| # | Bloc | Ce qu'il doit faire comprendre | Mouvement / interaction |
|---|---|---|---|
| 1 | **L'ouverture (hero)** | Ici, on t'accompagne pour comprendre puis passer à l'action, en sécurité. Une phrase forte et touchante (l'esprit seashepherd.fr). | La phrase s'écrit ou se révèle mot à mot ; la ligne orange **se dessine** et descend vers la suite. Deux boutons : « Je me lance », « Où en es-tu ? ». |
| 2 | **Les 4 temps** | pourquoi ? → comment ? → je le fais en sécurité → c'est fait, je peux aller plus loin. | Au défilement, la ligne orange relie les 4 temps un à un ; chaque temps s'allume quand on l'atteint (scroll-driven). |
| 3 | **Où en es-tu ?** (l'entrée active) | Dis-nous d'où tu pars, on te dit par où passer. | 3 grandes cartes cliquables (jamais eu de bitcoin / j'en ai sur une plateforme / je veux comprendre) ; au clic, la carte s'ouvre sur la première étape de son plan. |
| 4 | **Le guide Démarrer en aperçu** | En 3 étapes, tu as compris, tu as ton portefeuille, tu as acheté proprement. | Les 3 étapes en cartes qui glissent ; une barre de progression montre « 3 étapes · gratuit · à ton rythme ». |
| 5 | **Bitcoin, c'est quoi ? (le mille-feuille)** | Monnaie face à l'État · banque dont tu as les clés · or numérique · paiement en sats. | Les 4 couches **se séparent** au défilement, chacune avec sa phrase ; un clic mène vers « Pourquoi Bitcoin ». |
| 6 | **Sans langue de bois** | Personne ici ne te promet de devenir riche. 12 mots perdus = bitcoins perdus, pour toujours. | Les 12 mots apparaissent puis **s'effacent** un à un : le choc visuel, puis la phrase rassurante (« on t'apprend à bien les garder »). |
| 7 | **Ce qu'on ne fait pas** | Ni altcoins (lien « pourquoi »), ni bons plans, ni solution miracle en un clic, ni demande de tes 12 mots. | Des lignes barrées qui se barrent au défilement. |
| 8 | **Et après ?** | L'Académie a tous les cours, gratuits, avec certificat ; si tu veux quelqu'un pour toi : l'accompagnement. | Deux cartes ; l'Académie avec un aperçu de son catalogue (le nombre de cours FR, tiré de la table). |
| 9 | **Préviens-moi** (newsletter) | Garder le lien dès le premier jour : les prochains guides arrivent. | Un champ email ; à l'envoi, une confirmation animée (la ligne orange se boucle). |
| 10 | **Pied de page** | Liens, héritage, légal, réseaux (la bonne chaîne YouTube), « ne donne jamais tes 12 mots ». | Rien de spécial ; une réassurance sobre. |

---

## 2. La page guide (un modèle unique, pour les 4 guides)

| # | Bloc | Contenu | Mouvement |
|---|---|---|---|
| 1 | En-tête | Titre (H1, la requête principale), sous-titre, « 3 étapes · gratuit » | La ligne orange part du titre |
| 2 | Intro éditoriale | 300 à 500 mots uniques au total sur la page (règle SEO d'avril), en peu de mots visibles | – |
| 3 | **La ligne qui descend** | Les étapes ; pour chacune : pourquoi, quoi faire, une note du mentor (encart), le cours ou le tuto PBA (bouton « Commencer le cours ↗ » ou « Je me lance ↗ ») | La ligne se remplit au défilement ; l'étape en cours est mise en avant ; une **barre de progression** collée en haut |
| 4 | Points de contrôle | « Tu as ton portefeuille ? Coche » : l'apprenant coche ses étapes | La coche s'anime ; état gardé dans le navigateur (localStorage), sans compte |
| 5 | Visualisations propres au guide | ex. Démarrer : à quoi ressemble une adresse, une transaction ; Sécuriser : les 12 mots, la passphrase | Schémas animés, pas de vidéo lourde |
| 6 | Liens partenaires (Démarrer, étape 3) | Les plateformes recommandées pour la France, **signalées comme liens partenaires** | – |
| 7 | Pour aller plus loin | Les guides suivants, l'Académie, l'accompagnement | Cartes |
| 8 | SEO | `HowTo`/`Course` schema, fil d'Ariane, meta unique | – |

## 3. Où en es-tu ? (l'outil actif)
- 3 questions à grandes réponses cliquables (le point de départ, ce que tu veux, ton niveau d'aise), **un plan sur mesure** à la fin :
  2 à 4 étapes tirées des guides et des tutos PBA. Rien n'est envoyé : tout se passe dans le navigateur.
- Mouvement : une question à la fois, transitions glissées, une ligne orange qui avance à chaque réponse ; le plan se construit sous tes yeux.
- Plus tard : le lapin IA pourra prendre le relais.

## 4. Pourquoi Bitcoin
- Les 4 aspects (monnaie, banque, or numérique, paiement), chacun en un écran, avec sa visualisation animée.
- **Ta banque ou Bitcoin** : une comparaison qu'on bascule, interactive.
- **21 millions** : un compteur, la courbe d'émission qui se dessine.
- **Le prix comme outil pédagogique** (pas un widget de cours en gros) : les cycles et le pourquoi ça monte, sous forme de graphique explicatif.
- Renvoi vers « Penser Bitcoin » et les cours PBA (his201, his205, eco204, eco201, phi101).

## 5. Pourquoi pas les altcoins
Une page courte, calme et factuelle, qui dit pourquoi DB ne parle que de Bitcoin. Aucun nom d'altcoin mis en avant.

## 6. Les guides (l'index)
Les 4 guides en grandes cartes ; ceux qui ne sont pas encore prêts portent « bientôt » et un « préviens-moi ». Le survol montre les étapes.

## 7. L'accompagnement privé
Pour qui, ce qu'on y fait (un cours privé, en tête-à-tête), sans prix pour l'instant, avec un formulaire de contact simple.
**Aucune structure d'offre** avant que la direction de DB l'ait décidée.

## 8. Nous
Qui est DB : la marque, l'équipe (sans visage), la mission (le guide en français pour commencer Bitcoin), le manifeste, le lien
avec l'Académie (DB est la porte d'entrée, l'Académie la bibliothèque), le contact.

## 9. L'héritage
- L'index : une **frise animée** de 2019 à aujourd'hui (académie DB → PlanB Network → Plan ₿ Academy, le Salvador, Node Nation,
  Attakaï, les ambassadeurs, La Ligne Orange, l'édition, les conférences).
- Une page par projet : ce que c'était, ses liens, **son statut** (en vie, passé à PBA, en pause, terminé). Ça montre le passé à ceux qui
  le connaissent, ça clôt proprement ou ça laisse une porte pour une relance.

## 10. Les archives
Les anciens articles, **à leur URL d'origine**, avec un bandeau « archive, publié le … ». Un index filtrable par thème.
Les 8 à forte valeur sont candidats au futur blog (`archives-analyse.md`).
Fait le 23/11 : les 51 pages (42 articles, 9 textes de la librairie) rapatriées depuis archive.org (`archives/rapatrie.py` → `archives/ancien-site/`),
nettoyées (`donnees/archives/extrait.py` → `archives/textes/*.json`, images dans `src/static/img/archives/<slug>/`, allégées par `src/build/allege.py`), rendues par
`src/build/archives_gen.py`. 40 images n'ont jamais été archivées (surtout les 4 articles du Salvador de 2021) : à reprendre depuis le drive.
Ce qui reste à écrire sur le site est marqué `.a-faire` (gras blanc sur rose, `10-composants.css`) : chercher cette classe pour la liste.

## 11. Le transverse
- **SEO** : un `<title>` et une meta uniques par page, canonical, sitemap, robots, schema, fil d'Ariane, liens PBA en `<a>` simples
  sans `nofollow`, **301 directes** depuis les anciennes URL (`redirections.md`), la Search Console sur `decouvrebitcoin.fr`.
- **Performance** : un site statique, des images optimisées, des animations légères, le contenu lisible sans JS.
- **Accessibilité** : contrastes, navigation au clavier, `prefers-reduced-motion`.
- **Jour / nuit** : ouvert (Rogzy n'est « pas convaincu »), à trancher avec la direction artistique.
- **Mesure** : une mesure d'audience respectueuse (sans cookies intrusifs), à choisir.
- **Hébergement** : GitHub Pages (`dist/` publié tel quel).

---

## Ce qu'il faut avant de dessiner quoi que ce soit
1. **Des références** : 3 à 5 sites que Rogzy trouve beaux (seashepherd.fr en est un), pour fixer le niveau de « stylé ».
2. **Une direction artistique** (Rogzy : « il faudra nous proposer une DA propre ») : la typo, les couleurs, le style d'illustration,
   le style de mouvement, construits à partir des références et de ce que l'atelier a tranché (crème chaud, orange seul, mono pour
   les étiquettes, rectangles nets, la ligne orange, le logo gardé et rafraîchi).
3. **Le prototype** : fait avec l'outillage d'un vrai site (animations, interactions), sur une URL qu'on possède, en commençant
   par l'accueil et la page guide.
