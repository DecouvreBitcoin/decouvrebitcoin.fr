# Les 4 piliers, v3 : la carte de Rogzy (21/11/2026)

Décision de Rogzy (menu du 21/11, ses mots résumés fidèlement). Chaque pilier couvre UN sujet, sans recouvrir les autres.
Le contenu est cartographié « en mode schéma » : les options concrètes, les étapes, les risques ; chaque étape renvoie
au cours ou au tuto (DB ou Plan ₿ Academy).

## Constat avant v3 (audit Yumi 21/11)
- Aucune erreur technique (liens, images, console, lorem) sur les 4 pages.
- 4 systèmes différents : Comprendre = 6 bandes visuelles ; Obtenir = frise 3 étapes + mentor + maquettes + cases ;
  Sécuriser = liste d'étapes + grille des 12 mots + cadre isolé ; Utiliser = 3 lignes (« Ton propre nœud »).
- Recouvrement : l'étape 3 d'Obtenir (« Utiliser proprement ») mange le pilier 4.
- Reste de l'ancien cadre à 4 carrés : Obtenir (« Coche tes étapes »), Sécuriser (« Personne ici ne te promet… »).
- Les cours ne sont pas présentés pareil (liste « Cinq cours pour creuser » seulement sur Comprendre).

## 01 · Comprendre
Inchangé pour l'instant (pas dans la demande du 21/11).

## 02 · Obtenir = comment l'acheter (et rien d'autre)
- Avoir une exposition à Bitcoin, idéalement du vrai bitcoin.
- Un schéma des options : acheter à un particulier · sur une plateforme réglementée · sur une plateforme non réglementée.
  (Gagner des bitcoins en travaillant : mentionné, très sommaire.)
- Les étapes, dans tous les cas : 1. avoir un compte (vérifié KYC ou non) → 2. envoyer de l'argent → 3. acheter →
  4. retirer tes bitcoins pour les sécuriser (→ pilier 03).
- Le « faux bitcoin » (ETF, contrats) : on en parle, pas mis en avant, avec « attention au risque ».
- Sort d'Obtenir : le portefeuille et l'usage (« Ton portefeuille », « Utiliser proprement ») → Sécuriser et Utiliser.

## 03 · Sécuriser
- Il faut un portefeuille froid ; différents types de portefeuilles, qui doivent être open source.
- La clé privée : les 12 mots, la passphrase, le multisig.
- Des hacks arrivent régulièrement ; garder sur une plateforme d'échange comporte des risques.
- Si tu laisses sur une plateforme : gestionnaire de mots de passe, 2FA, protections supplémentaires.
- « HODL et ne rien faire / investir » est une façon d'utiliser Bitcoin, couverte par Obtenir + Sécuriser.

## 04 · Utiliser = tous les autres usages, multidisciplinaire
- Faire partie du réseau : un nœud, et le minage.
- Lightning Network : un portefeuille Lightning pour envoyer et recevoir, les micro-paiements.
- Accepter Bitcoin : en donation, dans son e-commerce, avec différentes solutions (BTCPay Server…), savoir faire une facture.

## Gabarit commun (Rogzy 21/11 soir)
La logique de Comprendre sur les 4 : des blocs qui expliquent un concept clé (infographie simple, nette, peu de texte),
chacun avec « Pour aller plus loin » en petit (cours, tutos, FAQ). Pas de checklist d'étapes. On dessine dans Figma d'abord.

## État (21/11 soir)
- Code : les 3 piliers sont encore en liste d'étapes (bt-ligne), à remplacer.
- Figma : maquettes « v3 blocs » Obtenir 197:3, Sécuriser 199:3, Utiliser 200:3, en attente du go de Rogzy.

## Ordre de travail
Go de Rogzy sur les maquettes → composant bloc commun dans le code (celui de Comprendre) → Obtenir, Sécuriser, Utiliser → recapture Figma.

## Sécuriser v4 (Rogzy 24/11)
Ordre voulu : 01 qui garde ton argent (banque ↔ Bitcoin, d'une personne à l'autre) → « pas tes clés, pas tes bitcoins » ;
02 les logiciels qui gardent tes clés (appli, ordi, appareil dédié, avec exemples) ; 03 les 12 mots ; 04 choisis ta sécurité :
niveaux 0 plateforme · 1 une clé · 2 passphrase · 3 multisig, un clic montre l'installation (infographie) et les tutos du niveau.
Figma : frame 273:1331 + composant 274:1646. Montants par niveau : à fixer par Rogzy (marqués en rose).
Bloc « Choisis ton pilier » : plus d'orange, ni sur le site ni dans Figma (24/11) ; idem bloc Suis-nous de l'accueil.
- 24/11 (suite) : Rogzy garde la version illustrée de Sécuriser → codée et publiée (4 blocs, onglets des niveaux 0-3,
  montants en rose « € à fixer »). Bibliothèque de pictos : `donnees/pictos.py` (source unique, page Figma 279:3).
  Maquettes Obtenir v4 (283:2203) et Utiliser v4 (283:2903) dans le même gabarit, en attente de son avis.
- Retours de Rogzy (24/11 soir) à reprendre après compaction :
  Utiliser : nœud = réseau plus distribué (vrai graphe, plus dense) ; minage = remettre la chaîne de blocs et montrer
  qu'on est dessus ; Lightning = à mieux faire. Obtenir : mieux dans l'ensemble, mais « 4 étapes » (compte, envoyer,
  acheter), « gagner en travaillant » et « faux bitcoin » sont faibles, à refaire.
- 24/11 (soir) : les 6 illustrations refaites après ses retours (boîte à outils), Figma à jour, Obtenir et Utiliser
  codées dans le gabarit de Sécuriser (4 blocs chacun) et publiées. 32-obtenir.css retiré (plus utilisé).
- 24/11 (nuit) : mobile repensé (Rogzy « fais un effort ») : 15 illustrations ont une version mobile (pictos.py ILLUS_M,
  en hauteur, étiquettes lisibles), ordre texte → image → liens. Sécuriser 04 : « selon tes besoins », encadré
  d'avertissement (contexte, pas de solution miracle, « être sa propre banque implique des responsabilités »),
  montants : moins de 5 000 € · autour de 30 000 € · plus de 50 000 €. Captures mobiles dans le Figma (290-292:3025).
