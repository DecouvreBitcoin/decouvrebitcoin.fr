# Plan de redirection des 105 URL de decouvrebitcoin.fr (proposition du 09/10/2026)

**Mis à jour le 09/10 après la décision de Rogzy** : tous les **articles sont archivés** (même URL), quelle que soit la piste ci-dessous ;
leur valeur pour un blog est dans `archives-analyse.md`. Le reste (les pages) reste une proposition. La boutique et BTCPay sont coupés :
`/attakai/` ne doit plus renvoyer vers la boutique. Les cibles PBA viennent toutes de `pba-links-fr.yml` (tutos présents dans la table, cours `linkable`), vérifiées par script.
**19/11 (soir) : `/nous/` devient `/manifeste/` et `/heritage/…` devient `/notre-histoire/…`** (menu « À propos ») ; les cibles ci-dessous sont à jour. **19/11 : les guides sont fondus dans les 4 piliers** (`/comprendre/`, `/obtenir/`, `/securiser/`, `/utiliser/`) ; les cibles « guide » ci-dessous pointent vers le pilier (voir « Pages du proto retirées » en bas).

En chiffres : 36 archives · 13 pages d'héritage · 9 déjà redirigées · 14 vers PBA (8 cours, 6 tutos) · 7 vers un guide · 6 en 410 ·
3 « archive ou 410 » · le reste vers l'accueil, la page Nous ou les pages légales (l'accompagnement est parti sur le futur site pro, 19/10).

Règles appliquées :
- Toutes les redirections sont des **301 directes**, sans page intermédiaire (règle SEO d'avril).
- Un ancien tuto pas à pas va vers **le tuto PBA** : pas de doublon, la valeur SEO part vers l'Académie.
- Un ancien texte éditorial de DB (le Salvador, les tribunes, les retours d'expérience, la librairie) reste **en archive** : c'est l'héritage.
- Une actualité datée sans valeur, ou un lancement de cours aujourd'hui non liable : **410**.

| URL | Titre | Piste | Cible |
|---|---|---|---|
| `/lancement-de-la-formation-crypto-301/` | Lancement CRYPTO 301 ! | 410 (cours non liable) | — |
| `/partie-4-bitcoin-beach/` | Bitcoin Beach, la fin du voyage dans le pays Bitcoin | archive | héritage Salvador |
| `/conference-adopting-bitcoin-2021/` | Conférence Adopting Bitcoin 2021 | archive | héritage Salvador |
| `/investigation-sur-le-chivo-wallet-%f0%9f%a7%90/` | Investigation sur le Chivo Wallet 🧐 | archive | héritage Salvador |
| `/le-bitcoin-au-salvador/` | Le Bitcoin au Salvador | archive | héritage Salvador |
| `/resistons-a-la-censure/` | Résistons à la censure | archive (éditorial DB daté) | — |
| `/azores/` | Azores | archive (éditorial DB daté) | — |
| `/les-commandements-de-bitcoin/` | Les commandements de Bitcoin | archive (éditorial DB daté) | — |
| `/recommandations-pour-les-utilisateurs-du-ln/` | Recommandations pour les utilisateurs du LN | archive (éditorial DB daté) | — |
| `/bitcoin-soyez-votre-propre-banque-pensez-comme-une-banque/` | Soyez votre propre banque, pensez comme elle | archive (éditorial DB daté) | — |
| `/len-sassaman/` | Len Sassaman | archive (éditorial DB daté) | — |
| `/blixt/` | Plan ₿ Academy | déjà redirigé, à garder | https://planb.academy/tutorials/wallet |
| `/guide-dutilisation-de-lntxbot/` | Guide d'Utilisation de LNtxBot | archive (éditorial DB daté) | — |
| `/si-tas-pas-damis-utilises-joinbot/` | Si t'as pas d'amis, utilises JoinBot ! | archive (éditorial DB daté) | — |
| `/salvador-here-we-go-again/` | Salvador - Here we go again ! | archive | héritage Salvador |
| `/comparatif-des-portefeuilles-ln/` | Comparatif des portefeuilles LN | archive (éditorial DB daté) | — |
| `/nostr/` | Nostr | archive (éditorial DB daté) | — |
| `/hackbitcoin-une-certaine-vision-de-ladoption/` | HackBitcoin, une certaine vision de l’adoption | archive (éditorial DB daté) | — |
| `/noeud-umbrel-lnbits/` | Nœud Umbrel + LNBits | → PBA tuto | business/lnbits |
| `/comment-deployer-un-noeud-bitcoin-ln-avec-umbrel/` | Comment déployer un nœud Bitcoin/LN avec Umbrel ? | → PBA tuto | node/umbrel |
| `/lancement-de-la-formation-btc-205/` | Lancement de la formation BTC 205 | 410 (cours non liable) | — |
| `/debuter-avec-le-reseau-lightning/` | Débuter avec le réseau Lightning | → PBA cours | lnp201 |
| `/regardez-tout-ce-quon-peut-faire-sur-lightning/` | Regardez tout ce qu'on peut faire sur Lightning ! | archive (éditorial DB daté) | — |
| `/quelques-noeuds-ln-de-bonne-facture/` | Quelques nœuds LN de bonne facture | archive (éditorial DB daté) | — |
| `/le-lightning-network-et-lanalogie-avec-laeroport/` | Le Lightning Network et l'analogie avec l'aéroport | archive (éditorial DB daté) | — |
| `/retour-dexperience-sur-mon-noeud-ln-umbrel/` | Retour d’expérience sur mon nœud LN (Umbrel) | archive (éditorial DB daté) | — |
| `/guide-sur-la-gestion-de-votre-liquidite-sur-ln/` | Guide sur la gestion de votre liquidité sur LN | archive (éditorial DB daté) | — |
| `/tribune-sur-le-kyc-et-lidentification-des-bitcoins-onchain/` | Tribune sur le KYC et l'identification des bitcoins onc | archive (éditorial DB daté) | — |
| `/echanges-sous-marin-entre-le-reseau-bitcoin-et-lightning/` | Échanges sous-marin entre le réseau Bitcoin et Lightnin | archive (éditorial DB daté) | — |
| `/maintenance-pour-noeud-lightning/` | Maintenance pour nœud Lightning | archive (éditorial DB daté) | — |
| `/darthcoin-a-propos-de-letude-du-bitcoin/` | DarthCoin à propos de l'étude du Bitcoin | archive (éditorial DB daté) | — |
| `/experiences-sur-les-frais-de-routage-du-lightning-network/` | Expériences sur les frais de routage du Lightning Netwo | archive (éditorial DB daté) | — |
| `/edb-62-recap-blue-wallet-arrete-le-custodial/` | EDB 62 récap - Blue Wallet arrête le custodial ! | 410 (actu datée) | — |
| `/guide-dachat-des-pieces-pour-modification/` | Guide d’achat des pièces pour modification | → PBA tuto | mining/attakai |
| `/newsletter-les-derniers-sujets-chez-decouvrebitcoin/` | Newsletter - Les derniers sujets chez DécouvreBitcoin | 410 | — |
| `/modification-du-hardware/` | Modification du hardware | → PBA tuto | mining/attakai |
| `/modification-software/` | Modification software | → PBA tuto | mining/attakai |
| `/guide-dachat-dun-asic-doccasion/` | Guide d’achat d’un ASIC d’occasion | → PBA cours | min101 |
| `/attakai-presentation/` | Attakaï présentation ! | → PBA tuto | mining/attakai |
| `/premiers-pas-pour-accepter-bitcoin-dans-son-commerce/` | Premiers pas pour accepter Bitcoin dans son commerce | → PBA cours | biz101 |
| `/les-prismes-lightning/` | Les prismes Lightning | archive (éditorial DB daté) | — |
| `/lancement-de-la-formation-secu-101/` | Lancement de la formation SECU 101 | → PBA cours | scu101 |
| `/lequipe-se-rend-a-aix-en-provence/` | L'équipe se rend à Aix-en-Provence ! | 410 | — |
| `/` | Accueil | nouvel accueil | / |
| `/thematique/journal-du-coin/` | Journal du Coin | 410 | — |
| `/thematique/el-salvador/` | Node Nation (@NodeNationSV) / X | déjà redirigé, à garder | https://x.com/NodeNationSV |
| `/la-librairie/articles/bitcoin-fud/` | Bitcoin FUD - | archive | librairie : textes fondateurs |
| `/conditions-generales-dutilisation/` | CONDITIONS GÉNÉRALES D'UTILISATION | → nouvelles pages légales | /mentions-legales/ |
| `/mentions-legales/` | MENTIONS LÉGALES | nouvelles pages légales (fusion) | /mentions-legales/ |
| `/information_legales/` | Mentions légales | → (doublon) | /mentions-legales/ |
| `/la-librairie/articles/article-le-manifeste-dun-cypherpunk/` | Article - Le manifeste d'un cypherpunk | archive | librairie : textes fondateurs |
| `/la-librairie/bitcoiners/fanis-michalakis/` | Fanis Michalakis | archive | librairie : textes fondateurs |
| `/la-librairie/bitcoiners/ludovic-lars/` | Ludovic Lars | archive | librairie : textes fondateurs |
| `/la-librairie/bitcoiners/univers-bitcoin/` | Univers Bitcoin | archive | librairie : textes fondateurs |
| `/la-librairie/bitcoiners/theo-mogenet/` | Théo Mogenet | archive | librairie : textes fondateurs |
| `/thematique/noeud/` | Les nœuds | → pilier | /utiliser/ |
| `/la-librairie/articles/article-declaration-dindependance-du-cyberespace/` | Article - Déclaration d'indépendance du cyberespace | archive | librairie : textes fondateurs |
| `/la-librairie/articles/article-manifeste-crypto-anarchiste/` | Article - Manifeste Crypto Anarchiste | archive | librairie : textes fondateurs |
| `/la-librairie/articles/article-white-paper/` | Article - White Paper - Bitcoin | archive | librairie : textes fondateurs |
| `/thematique/securite/` | La sécurité Bitcoin | → pilier | /securiser/ |
| `/thematique/ecologie/` | Ecologie | archive ou 410 | — |
| `/thematique/lightning-network/` | Lightning Network | → PBA cours | lnp201 |
| `/thematique/acheter-du-bitcoin/` | Acheter du Bitcoin | → pilier | /obtenir/#utiliser |
| `/thematique/artiste/` | Bitcoin en art | archive ou 410 | — |
| `/le-parcours-bitcoin/` | Le parcours Bitcoin | → pilier | /obtenir/ |
| `/politique-de-confidentialite-2/` | Politique de confidentialité | nouvelle politique (fusion) | /confidentialite/ |
| `/privacy-policy/` | Privacy Policy | → (doublon) | /confidentialite/ |
| `/interviews/` | Interviews | héritage | /notre-histoire/podcasts/ |
| `/tutoriel/mixage/samourai-whirlpool/` | Plan ₿ Academy | déjà redirigé, à garder | https://planb.academy/tutorials/wallet |
| `/thematique/` | Thématique | → accueil | / |
| `/thematique/attakai/` | Plan ₿ Academy | déjà redirigé, à garder | https://planb.academy/tutorials/mining/attakai |
| `/blog/` |  | déjà redirigé, à garder | blog.planb.network |
| `/le-parcours-bitcoin/chapitre-4-obtenir-des-bitcoins/` | Chapitre 4 - Obtenir des bitcoins | → pilier | /obtenir/#utiliser |
| `/le-parcours-bitcoin/chapitre-5-introduction-au-lightning-network/` | Chapitre 5 - Introduction au Lightning Network | → PBA cours | lnp201 |
| `/le-parcours-bitcoin/chapitre-3-bitcoin-technique/` | Chapitre 3 - Bitcoin Technique | → PBA cours | btc101 |
| `/commercants/` | Plan ₿ Academy | déjà redirigé, à garder | https://planb.academy/tutorials/merchant |
| `/podcast-de-db/` | Plan ₿ Academy | déjà redirigé, à garder | https://planb.academy/resources/podcasts |
| `/le-parcours-bitcoin/chapitre-2-les-portefeuilles/` | Chapitre 2 - Les portefeuilles | → pilier | /obtenir/#portefeuille |
| `/le-parcours-bitcoin/chapitre-1-la-monnaie/` | Chapitre 1 - La monnaie | → pilier | /comprendre/#monnaie |
| `/projet/` | Plan ₿ Academy | déjà redirigé, à garder | https://planb.network/about |
| `/attakai/` |  | déjà redirigé, à garder | shop (fermée) → PBA tuto mining/attakai |
| `/dossier-de-presse/` | Dossier de presse | → Notre manifeste | /manifeste/ |
| `/les-ambassadeurs/` | Les ambassadeurs | → (doublon) | /notre-histoire/ambassadeurs/ |
| `/projet-nerdminer/` | nerdminer | héritage | /notre-histoire/attakai/ |
| `/projet-attakai/` | attakai | héritage | /notre-histoire/attakai/ |
| `/accepter-bitcoin-dans-son-commerce/` | Accepter Bitcoin dans son commerce | → PBA cours | biz101 |
| `/conferences/` | Conférences | héritage | /notre-histoire/conferences/ |
| `/contact/` | Contact | → Notre manifeste | /manifeste/ |
| `/evenementiel/` | Événementiel | héritage | /notre-histoire/conferences/ |
| `/manifesto/` | Manifesto | → Notre manifeste | /manifeste/ |
| `/podcasts/` | Podcasts | héritage | /notre-histoire/podcasts/ |
| `/publication/` | Publication | héritage | /notre-histoire/edition/ |
| `/expertise-de-projet/` | Expertise de projet | → le site pro quand il existera (Rogzy 19/10) ; d'ici là, Notre manifeste | /manifeste/ |
| `/1-1-call/` | 1-1 call | → le site pro quand il existera (Rogzy 19/10) ; d'ici là, Notre manifeste | /manifeste/ |
| `/miner-a-la-maison/` | Home Mining | héritage | /notre-histoire/attakai/ |
| `/medias/` | Nos médias | héritage | /notre-histoire/podcasts/ |
| `/accueil-decouvre-bitcoin/` | Accueil DécouvreBitcoin | → accueil | / |
| `/planb-network/` | PlanB Network | héritage | /notre-histoire/planb-network/ |
| `/thematique/juridique/` | Juridique | archive ou 410 | fiscalité = futur éditorial DB |
| `/ambassadeurs/` | Ambassadeurs | héritage | /notre-histoire/ambassadeurs/ |
| `/projet-node-nation/` | Node Nation | héritage | /notre-histoire/node-nation/ |
| `/nos-projets/` | Nos projets : apprenez-en plus sur le projet | héritage (index) | /notre-histoire/ |
| `/solutions-b2b/` | Solutions B2B | → le site pro quand il existera (Rogzy 19/10) ; d'ici là, Notre manifeste | /manifeste/ |
| `/notre-histoire/` | Notre histoire | même URL (la page existe à nouveau, 19/11) | /notre-histoire/ |
| `/a-propos/` | À propos | → Notre manifeste | /manifeste/ |
## Les domaines anglais et espagnol (ajout du 21/10, décision de Rogzy : « redirection pour le moment »)
`thebitcoinrabbithole.com` (61 pages EN) et `descubrebitcoin.com` (2 pages ES) sont servis par le même WordPress que decouvrebitcoin.fr et tombent avec lui.
Au lancement : une 301 pour chacune, cible page à page à poser (proposé : l'équivalent anglais sur Plan ₿ Academy, sinon l'accueil du nouveau site). La liste est dans `ancien-site/audit-donnees.json` (langue `en` / `es`).

## Pages du proto retirées (19/11, nouveau format 4 piliers)
Dans le proto, une page de redirection statique (meta refresh, `noindex`) ; en ligne, des 301 dans Caddy.

| Ancienne URL du proto | Cible |
|---|---|
| `/guides/` | `/comprendre/` |
| `/guides/demarrer/` | `/obtenir/` |
| `/guides/securiser/` | `/securiser/` |
| `/guides/noeud/` | `/utiliser/` |
| `/guides/penser-bitcoin/` | `/comprendre/` |
| `/pourquoi-bitcoin/` | `/comprendre/` |
| `/pourquoi-pas-les-altcoins/` | `/comprendre/` (son texte ira dans Nos valeurs : fragment gardé hors dépôt) |
| `/ou-en-es-tu/` | `/comprendre/` (l'outil revient en V2) |
| `/nous/` | `/manifeste/` (Nos valeurs devient Notre manifeste, menu « À propos », 19/11) |
| `/heritage/` | `/notre-histoire/` |
| `/heritage/youtube/` | `/notre-histoire/youtube/` |
| `/heritage/la-ligne-orange/` | `/notre-histoire/podcasts/` |
| `/heritage/conferences/` | `/notre-histoire/conferences/` |
| `/heritage/edition/` | `/notre-histoire/edition/` |
| `/heritage/ambassadeurs/` | `/notre-histoire/ambassadeurs/` |
| `/heritage/attakai/` | `/notre-histoire/attakai/` |
| `/heritage/nerd-miner/` | `/notre-histoire/attakai/` (Attakaï porte tout le minage, Nerd Miner compris) |
| `/heritage/node-nation/` | `/notre-histoire/node-nation/` |
| `/heritage/academie/` | `/notre-histoire/planb-academy/` |
