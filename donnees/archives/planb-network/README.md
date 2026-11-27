# Archive planb.network — 2026-11-27

Matière pour le panneau « PlanB Network » du site Découvre Bitcoin : le réseau mondial (éducateurs, hubs et communautés, entraide, universités, partenaires, programmes).

## Ce qui a été récupéré, comment

- Date : 2026-11-27. Rendu par Playwright/Chromium (le site est une application JS ; curl ne renvoie qu'une coquille). Chargements un par un, pause de quelques secondes entre les pages, user agent de navigateur générique, aucune connexion, aucun formulaire, aucun clic.
- **planb.network existe toujours comme site propre** (refait en octobre 2025 : Academy / Hubs / Funds / News / About). Il ne fait pas que copier planb.academy. Les pages de l'académie elle-même (professeurs, événements, B-CERT, catalogue) sont sur planb.academy et ont été lues là.
- Wayback Machine : utilisé pour l'ancien planb.network (accueil du 2024-05-22 et du 2025-09-05, Node Network du 2024-09-14, manifeste du 2024-12-01). Toute donnée venant de là est marquée « wayback » dans `faits.json` et doit être datée dans un texte.
- 31 pages archivées (une `.md` par page : titre, URL, source live ou Wayback, date, statut HTTP, texte visible nettoyé du menu et du pied de page, liens sortants, textes alternatifs des images quand il y en a).

### Pages par source

- **planb.network, live** : accueil, academy, hubs, funds, news, about, legal/contact, legal/legal-notice, 12 articles de news choisis pour le réseau (Educator Content, bilan d'octobre 2025, Plan ₿ Program, pack4communities ×2, résultats B-CERT 2024, Node Nation Salvador, Afrique, Taipei ×2, BTC Prague 2025, Plan ₿ Studio).
- **planb.academy, live** : catalogue (learn-anytime), professeurs, événements, B-CERT, about, educator-content, become-teacher.
- **Wayback** : 4 pages, voir plus haut.

## Fichiers

- `faits.json` : le résumé structuré. Chaque chiffre a sa source (URL exacte) et sa citation. Le champ `type` dit si le chiffre est **annoncé** (écrit tel quel sur la page) ou **compté** (nombre d'éléments d'une liste affichée, compté par nous). Contient aussi les listes : partenaires (21), communautés (35, noms seuls), hubs (avec ville, pays, lien), universités et institutions, programmes.
- `*.md` : une page par fichier. Préfixe `wayback-AAAAMMJJ_` pour les captures d'archive, `news-` pour les articles.

## Ce qui a échoué ou manque

- `satoshispritzlugano.planb.network` : 404.
- `planb.academy/en/plan-b-labs` (redirige vers `/plan-b-labs/lightning`) : page « Oops », non archivée.
- Wayback : Node Network de 2025-03, 2025-08 et 2025-12, et B-CERT de 2025-03 ne s'affichent pas (module JS de la carte non archivé, ou page vide). Le texte des questions de la Node Network 2024 a été lu dans le DOM (contenu replié), sans clic.
- La carte des communautés (Node Network) n'a jamais pu être lue : **aucune localisation des communautés n'est disponible**. Les 35 communautés de planb.network/about sont des noms sans ville ni lien.
- **Chiffres non trouvés** (laissés hors de `faits.json`) : nombre total de hubs ou communautés annoncé sur le site live (le « 20+ Communities » ne vient que du Wayback 2025-09), nombre de partenaires universitaires, nombre de pays couverts, nombre total d'événements sur le site live, nombre de nœuds de la Node Network.
- Aucune liste dédiée « universités partenaires » : le site ne présente que trois institutions (NTUT à Taipei, Politecnico di Torino, Node Nation au Salvador) dans « Partnerships with institutions ».
- Aucun logo téléchargé.

## Points d'attention

- Les chiffres ne concordent pas entre eux : « +40 professors » (planb.network/academy, live) contre « 95+ Professors » (Wayback 2025-09), 143 noms dans la liste de /about et 129 fiches sur planb.academy/en/professors. Même chose pour les cours : « +34 » (live), « 30+ » (Wayback 2025), 42 dans le catalogue. Citer la source et la date de chaque chiffre.
- Le site live n'affiche plus de compteurs (étudiants, communautés, événements). Les compteurs d'accueil n'existent que dans les captures Wayback.
- Mentions légales : planb.network/legal/legal-notice indique DecouvreBitcoin SAS comme éditeur (texte daté du 16 février 2024), alors que la page contact indique Plan B Network SA (Lugano). Contradiction présente sur le site, pas tranchée ici.
- L'article sur les « communautés dans plus de 100 pays » parle de l'éducation Bitcoin en général, pas du réseau Plan ₿.
