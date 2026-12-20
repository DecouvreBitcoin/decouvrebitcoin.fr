#!/usr/bin/env python3
"""Découvre Bitcoin · prototype · l'assembleur des pages (statique, sans dépendance).

Un seul système : la tête, la nav et le pied de page vivent ICI, une fois. Chaque page intérieure est un
fragment `src/pages/<nom>.html` qui commence par un bloc `<!--meta {json} -->` :
  {"path": "plan/", "title": "...", "desc": "...",
   "js": ["pb.js"], "classe": "page-plan", "ariane": [["Accueil", ""], ["Ici", null]],
   "pilier": {...}}   ← une page pilier : le « Hero · pilier » commun et « Choisis ton pilier » en bas (voir PILIERS)
Marqueurs dans les fragments : @P@ = le préfixe relatif vers la racine du site (« ../ », « ../../ »),
@PBA:btc101@ = l'URL du cours (table donnees/liens-pba-fr.yml, JAMAIS une URL inventée), @PBAT:btc101@ = son titre,
@TUTO:wallet/backup/backup-mnemonic@ = l'URL d'un tuto, @GLOSSAIRE@ = le lexique, @HERO_PILIER@ = le hero commun des
4 piliers (depuis meta.pilier), @CHOISIS@ = le bandeau « Choisis ton pilier » (composant Figma 113:331),
@PROJETS:node-nation@ = la section « Nos projets » de Notre histoire, ce projet ouvert (histoire_gen.py).
Le menu souligne tout seul la section en cours, d'après meta.path (plus de champ « actif »).
Toutes les pages, accueil compris, sont des fragments. Les URL retirées (REDIRECTIONS) deviennent des pages de redirection.

Usage : make build   (ou python3 src/build/build.py, depuis n'importe où ; écrit dans dist/, refait de zéro)
"""
import html, json, pathlib, re, shutil, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import commun
from commun import CSS, DEPOT, DIST, DONNEES, FLECHE, JS, PAGES, SITE, STATIQUE
import communautes_gen  # /communautes/ : les meetups de BTC Map (relevé donnees/communautes/btcmap-fr.json)
import compteurs  # @NB_COURS@ / @NB_TUTOS@ : comptés dans le dépôt de contenu (compteurs.py)
CHIFFRES = None  # rempli au lancement
import archives_gen  # /archives/ : le sommaire et une page par type (articles, podcasts, vidéos)
import histoire_gen  # Notre histoire : la section « Nos projets » et les 9 pages de projet
import faq_gen  # /faq/ : depuis donnees/faq/
sys.path.insert(0, str(DONNEES))
import pictos  # pictos et illustrations : @ILLUS:nom@ — donnees/pictos.py, copie de la boîte à outils (outils/sync-pictos.sh)

RACINE = DIST
YML = DONNEES / 'liens-pba-fr.yml'
DOMAINE = 'decouvrebitcoin.fr'  # GitHub Pages : le fichier CNAME
PLAN = []  # les chemins des vraies pages (ni redirections ni 404) : sitemap.xml

# ---------- la table des liens PBA ----------
def lire_pba():
    t = YML.read_text()
    cours = {m.group(1): (m.group(2).strip(), m.group(3)) for m in
             re.finditer(r'- code: (\S+)\n  title: (.*)\n  url: (\S+)', t)}
    tutos = {m.group(1): (m.group(2).strip(), m.group(3)) for m in
             re.finditer(r'- key: (\S+)\n  title: (.*)\n(?:  level: .*\n)?  url: (\S+)', t)}
    return cours, tutos
COURS, TUTOS = lire_pba()
GLOSSAIRE = 'https://planb.academy/fr/resources/glossary'

# Tout lien Plan ₿ Academy sort en français (Rogzy 20/11) : les textes du dépôt pointent souvent vers planb.academy/… sans /fr.
# Un lien qui porte un uuid connu de la table prend l'URL française de la table ; sinon on insère /fr. Un lien dont le texte
# est l'URL nue prend le titre français de la table.
UUID = re.compile(r'[0-9a-z]{8}-[0-9a-z]{4}-[0-9a-z]{4}-[0-9a-z]{4}-[0-9a-z]{12}')
PAR_UUID = {}
for _t, _u in list(COURS.values()) + list(TUTOS.values()):
    _m = UUID.search(_u)
    if _m: PAR_UUID[_m.group(0)] = (_t, _u)

def lien_fr(u):
    m = re.match(r'https?://(?:www\.)?planb\.academy(/.*)?$', u)
    if not m: return u, None
    chemin = m.group(1) or '/'
    if chemin.startswith('/fr/') or chemin == '/fr': return u, None
    k = UUID.search(chemin)
    if k and k.group(0) in PAR_UUID: return PAR_UUID[k.group(0)][1], PAR_UUID[k.group(0)][0]
    chemin = re.sub(r'^/(en|es|de|it|pt|ja|zh-Hans)(?=/|$)', '', chemin)
    return 'https://planb.academy/fr' + (chemin if chemin != '/' else '/'), None

def liens_fr(page_html):
    def a(m):
        avant, u, apres, texte = m.group(1), m.group(2), m.group(3), m.group(4)
        nu, titre = lien_fr(html.unescape(u))
        if nu == html.unescape(u): return m.group(0)
        if texte.strip() in (u, html.unescape(u)): texte = html.escape(titre) if titre else html.escape(nu)
        return f'<a {avant}href="{html.escape(nu)}"{apres}>{texte}</a>'
    return re.sub(r'<a ([^>]*?)href="([^"]+)"([^>]*)>(.*?)</a>', a, page_html, flags=re.S)

_LM = json.loads((DONNEES / 'liens-morts.json').read_text(encoding='utf-8')) if (DONNEES / 'liens-morts.json').exists() else {'morts': [], 'vers': {}}
_MORTS, _VERS = set(_LM['morts']), _LM['vers']

def liens_morts(page_html):
    """donnees/liens-morts.json : un lien mort disparaît (bouton) ou redevient du texte (dans une phrase) ; « vers » le renvoie chez nous."""
    def a(m):
        avant, u, apres, texte = m.group(1), m.group(2), m.group(3), m.group(4)
        v = html.unescape(u)
        if v in _VERS: return f'<a {avant}href="{_VERS[v]}"{apres}>{texte}</a>'
        if v not in _MORTS and u not in _MORTS: return m.group(0)
        brut = re.sub(r'<[^>]+>', '', texte).strip()
        return '' if brut.endswith(('→', '↗')) else texte
    return re.sub(r'<a ([^>]*?)href="([^"]+)"([^>]*)>(.*?)</a>', a, page_html, flags=re.S)

def typo_fr(page_html):
    """Espaces insécables à la française dans le TEXTE seulement (pas dans les balises, scripts, styles) :
    plus de « ? » ou de « : » seul en début de ligne sur mobile (Rogzy 22/11)."""
    morceaux = re.split(r'(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<pre\b.*?</pre>|<code\b.*?</code>|<textarea\b.*?</textarea>|<kbd\b.*?</kbd>|<samp\b.*?</samp>|<(?:[^>"\']|"[^"]*"|\'[^\']*\')+>)', page_html, flags=re.S | re.I)
    for i in range(0, len(morceaux), 2):
        t = morceaux[i]
        t = re.sub(r'[ \u00a0\u202f]+([?!;:»])', '\u202f\\1', t)
        t = re.sub(r'«[ \u00a0\u202f]+', '«\u202f', t)
        t = t.replace('\u202f:', '\u00a0:')
        morceaux[i] = t
    return ''.join(morceaux)

def remplace(txt, prefixe):
    def pba(m):
        c = m.group(2)
        if c not in COURS: sys.exit(f'cours inconnu dans la table PBA : {c}')
        return COURS[c][1] if m.group(1) == 'PBA' else html.escape(COURS[c][0])
    def tuto(m):
        k = m.group(1)
        hits = [v for key, v in TUTOS.items() if key == k or key.endswith('/' + k)]
        if not hits: sys.exit(f'tuto inconnu dans la table PBA : {k}')
        return hits[0][1]
    txt = re.sub(r'@(PBA|PBAT):([a-z0-9]+)@', pba, txt)
    txt = re.sub(r'@TUTO:([^@]+)@', tuto, txt)
    txt = re.sub(r'@ILLUS:([a-z0-9-]+)@', lambda m: pictos.illus(m.group(1)), txt)
    return txt.replace('@GLOSSAIRE@', GLOSSAIRE).replace('@FLECHE@', FLECHE).replace('@P@', prefixe)


# les 4 piliers (Rogzy 19/11) : mêmes mots, mêmes numéros partout ; la phrase courte = le composant « Choisis ton pilier »
PILIERS = [('comprendre', '01', 'Comprendre', 'Pourquoi Bitcoin'),
           ('obtenir', '02', 'Obtenir', 'Où et comment acheter'),
           ('securiser', '03', 'Sécuriser', 'Ton portefeuille froid, ta clé'),
           ('utiliser', '04', 'Utiliser', 'Ton nœud, Lightning, les paiements')]

# le menu (Rogzy 19/11, 3e version) : Accueil · Les 4 piliers ▾ · Nos contenus ▾ · À propos ▾, et « Je me lance »
MENU = [('piliers', 'Les 4 piliers', [(f'{c}/', nom) for c, _, nom, _ in PILIERS]),
        ('contenus', 'Nos contenus', [('cours/', 'Cours (@NB_COURS@)'), ('tutos/', 'Tutos (@NB_TUTOS@)'), ('ressources/', 'Ressources (@NB_RES@)')]),  # les nombres : Rogzy 20/11
        ('apropos', 'À propos', [('manifeste/', 'Notre manifeste'), ('notre-histoire/', 'Notre histoire'), ('communautes/', 'Les communautés'), ('https://bitcoinbazar.fr/', 'La boutique ↗')])]  # Bitcoin Bazar, Rogzy 25/11

def nav(p, chemin=''):
    """Le parent est souligné quand une de ses sous-pages est ouverte (le chemin de la page commence par celui du lien)."""
    cur_acc = ' aria-current="true"' if chemin == '' else ''
    blocs = [f'        <li><a href="{p or "./"}"{cur_acc}>Accueil</a></li>']
    for cle, nom, liens in MENU:
        actif = any(chemin.startswith(h) for h, _ in liens)
        sous = '\n'.join(f'            <li><a href="{h if h.startswith('http') else p + h}"{' rel="noopener"' if h.startswith('http') else ''}{(' aria-current="page"' if chemin == h else ' aria-current="true"') if chemin.startswith(h) else ""}>{n}</a></li>' for h, n in liens)
        blocs.append(f'''        <li class="menu-deroule"><button type="button" class="menu-bouton" aria-expanded="false" aria-controls="menu-{cle}"{' data-actif=""' if actif else ''}>{nom} <span aria-hidden="true">▾</span></button>
          <ul class="sous-menu" id="menu-{cle}">
{sous}
          </ul>
        </li>''')
    menu = '\n'.join(blocs)
    return f'''<header class="nav" id="haut">
  <div class="w nav-in">
    <a class="logo" href="{p or './'}" aria-label="Découvre Bitcoin, accueil"><img src="{p}img/lapin.png" alt="" width="46" height="45"><span>Découvre<br>Bitcoin</span></a>
    <button class="burger" type="button" aria-expanded="false" aria-controls="menu"><span class="sr">Menu</span><i></i><i></i></button>
    <nav aria-label="Navigation principale">
      <ul class="menu" id="menu">
{menu}
        <li class="menu-cta"><a class="btn" href="{p}comprendre/"><span>Je me lance</span>{FLECHE}</a></li>
      </ul>
    </nav>
    <a class="btn btn-s" href="{p}comprendre/"><span>Je me lance</span>{FLECHE}</a>
  </div>
</header>'''

def pied(p):
    piliers = ''.join(f'<li><a href="{p}{c}/">{nom}</a></li>' for c, _, nom, _ in PILIERS)
    return f'''<footer class="pied sombre grain">
  <div class="w">
    <div class="cadre pied-alerte"><i></i><i></i><i></i><i></i><p class="titre">Ne donne jamais tes 24 mots ni tes informations personnelles. <span class="o">À personne. Même pas à nous.</span></p></div>
    <div class="pied-grille">
      <div>
        <a class="logo" href="{p or './'}"><img src="{p}img/lapin.png" alt="" width="46" height="45"><span>Découvre<br>Bitcoin</span></a>
        <p class="gris pied-baseline">Le guide en français pour commencer Bitcoin. Bitcoin seulement.</p>
        <a class="btn btn-s pied-btn" href="{p}cours/btc101/"><span>Commencer avec BTC 101</span>{FLECHE}</a>
      </div>
      <div><h3 class="tag">Ressources</h3><ul><li><a href="{p}faq/">La FAQ</a></li><li><a href="{p}archives/">Les archives</a></li><li><a href="{GLOSSAIRE}" rel="noopener">Le lexique →</a></li></ul></div>
      <div><h3 class="tag">Les 4 piliers</h3><ul>{piliers}</ul></div>
      <div><h3 class="tag">Nos contenus</h3><ul><li><a href="{p}cours/">Cours</a></li><li><a href="{p}tutos/">Tutos</a></li><li><a href="{p}ressources/">Ressources</a></li></ul></div>
      <div><h3 class="tag">À propos</h3><ul><li><a href="{p}manifeste/">Notre manifeste</a></li><li><a href="{p}notre-histoire/">Notre histoire</a></li><li><a href="{p}communautes/">Les communautés</a></li><li><a href="https://bitcoinbazar.fr/" rel="noopener">La boutique ↗</a></li><li><a href="mailto:contact@decouvrebitcoin.com">Nous contacter</a></li></ul></div>
    </div>
    <div class="pied-bas"><span>© Découvre Bitcoin 2020–2026</span><span><a href="{p}mentions-legales/">Mentions légales</a> · <a href="{p}confidentialite/">Confidentialité</a></span></div>
  </div>
</footer>'''

# ---------- les composants des piliers ----------
def code_cours(c):
    return f'{c[:3].upper()} {c[3:]}'

def hero_pilier_v2(m):
    """« Comprendre V2 · A2 » (Figma 136:64, Rogzy 20/11) : étiquette, titre sans les 4 carrés, phrase d'intro,
    puis sommaire à gauche et UN cours recommandé à droite, sans cadre, sur un trait orange."""
    h = m['pilier']; v = h['v2']
    som = ''.join(f'<li><a href="#{a}"><b>{i + 1:02d}</b><span>{nom}</span></a></li>' for i, (a, nom) in enumerate(h['sommaire']))
    t1, t2 = h['titre']
    import cours_gen  # un cours fondamental se suit ici (/cours/<id>/), les autres sur Plan ₿ Academy
    lien = f'@P@cours/{v["cours"]}/' if v['cours'] in cours_gen.FONDAMENTAUX else f'@PBA:{v["cours"]}@'
    return f'''<section class="g-tete hpi hpi2 sombre grain" aria-labelledby="t-pilier">
  <span class="hero-fil" aria-hidden="true"></span>
  <div class="w">
    <span class="tag g-tete-tag">{h['tag']}</span>
    <h1 id="t-pilier" class="titre h-xl hpi2-titre"><span class="mot"><span>{t1}</span></span> <span class="mot"><span>{t2}</span></span></h1>
    <p class="lead hpi2-lead">{h['lead']}</p>
    <div class="hpi2-bas">
      <ol class="g-sommaire hpi-sommaire hpi2-sommaire">{som}</ol>
      <div class="hpi2-cours">
        <span class="tag">Cours recommandé</span>
        <a class="hpi2-cours-t titre" href="{lien}"><span class="o">{code_cours(v['cours'])}</span> · @PBAT:{v['cours']}@</a>
        <p>{v['phrase']}</p>
        <p class="hpi2-meta"><span>{v['meta']}</span><a href="{lien}">Commencer →</a></p>
      </div>
    </div>
  </div>
</section>'''

def choisis(p, courant=''):
    """« Choisis ton pilier » (Figma 113:331) : bandeau sur fond de page, les 4 piliers en cartes ; la carte du pilier en cours est en encre."""
    cartes = []
    for c, n, nom, phrase in PILIERS:
        cur = ' aria-current="page"' if c == courant else ''
        cartes.append(f'<a class="pil-carte{" en-cours" if cur else ""}" href="{p}{c}/"{cur}><span class="pil-n">{n}</span><svg class="pil-fl" width="26" height="14" viewBox="0 0 26 14" aria-hidden="true"><path d="M0 7h24M18 1l6 6-6 6" stroke="currentColor" stroke-width="2.4" fill="none"/></svg><b class="titre">{nom}</b><small>{phrase}</small></a>')
    return f'''<section class="choisis" aria-labelledby="t-choisis">
  <div class="w">
    <span class="tag">Les 4 piliers</span>
    <h2 id="t-choisis" class="titre h-l">Choisis ton pilier.</h2>
    <div class="choisis-cartes">
      {(chr(10) + '      ').join(cartes)}
    </div>
  </div>
</section>'''

# ---------- les URL retirées (19/11) : une page de redirection statique ----------
# GitHub Pages ne sait pas faire de 301 : une page qui renvoie tout de suite (meta refresh + lien), noindex, canonique vers la cible.
REDIRECTIONS = {
    'plan/': '',  # carte d'avancement du chantier, pas une page publique (24/11)
    'guides/': 'comprendre/',
    'guides/demarrer/': 'obtenir/',
    'guides/securiser/': 'securiser/',
    'guides/noeud/': 'utiliser/',
    'guides/penser-bitcoin/': 'comprendre/',
    'pourquoi-bitcoin/': 'comprendre/',
    'pourquoi-pas-les-altcoins/': 'comprendre/',
    'ou-en-es-tu/': 'comprendre/',
    # À propos (19/11) : Nos valeurs → Notre manifeste, L'héritage → Notre histoire et ses 9 projets
    'nous/': 'manifeste/',
    'heritage/': 'notre-histoire/',
    'heritage/youtube/': 'notre-histoire/youtube/',
    'heritage/la-ligne-orange/': 'notre-histoire/podcasts/',
    'heritage/conferences/': 'notre-histoire/conferences/',
    'heritage/edition/': 'notre-histoire/edition/',
    'heritage/ambassadeurs/': 'notre-histoire/ambassadeurs/',
    'heritage/attakai/': 'notre-histoire/attakai/',
    'heritage/nerd-miner/': 'notre-histoire/attakai/',
    'heritage/node-nation/': 'notre-histoire/node-nation/',
    'heritage/academie/': 'notre-histoire/planb-academy/',
}

# ---------- l'ancien site WordPress (redirections.md) : les URL qui n'ont ni page ni archive dans la refonte ----------
# Le plan des 105 URL : 52 archives gardent leur adresse (archives_gen.py), l'accueil reste /, et voici les autres.
# Cible interne : chemin relatif à la racine ; cible externe : URL complète (Plan ₿ Academy en français, comme lien_fr).
# Restent en 404 (le plan dit 410, que GitHub Pages ne sait pas servir) : /thematique/journal-du-coin/, /thematique/ecologie/,
# /thematique/artiste/, /thematique/juridique/, et /la-librairie/bitcoiners/univers-bitcoin/ (retirée, Rogzy 27/11).
# Ajustés au site réel (20/12) : /obtenir/#utiliser n'existe pas (devient #acheter), « les portefeuilles » va vers
# /securiser/#portefeuille, et blog.planb.network ne répond plus (devient planb.network/fr/blog).
PBA_TUTO_ATTAKAI = 'https://planb.academy/fr/tutorials/mining/hardware/attakai-0d177e6b-e167-4b25-8e38-4ec74213d1fb'
REDIRECTIONS_ANCIEN_SITE = {
    # déjà redirigées par l'ancien site, à garder
    'blixt/': 'https://planb.academy/fr/tutorials/wallet',
    'tutoriel/mixage/samourai-whirlpool/': 'https://planb.academy/fr/tutorials/wallet',
    'thematique/el-salvador/': 'https://x.com/NodeNationSV',
    'thematique/attakai/': PBA_TUTO_ATTAKAI,
    'attakai/': PBA_TUTO_ATTAKAI,  # la boutique est fermée : le tuto, plus le shop
    'blog/': 'https://planb.network/fr/blog',
    'commercants/': 'https://planb.academy/fr/tutorials/merchant',
    'podcast-de-db/': 'https://planb.academy/fr/resources/podcasts',
    'projet/': 'https://planb.network/about',
    # vers un cours Plan ₿ Academy (URL de donnees/liens-pba-fr.yml)
    'thematique/lightning-network/': '@PBA:lnp201@',
    'le-parcours-bitcoin/chapitre-5-introduction-au-lightning-network/': '@PBA:lnp201@',
    'le-parcours-bitcoin/chapitre-3-bitcoin-technique/': '@PBA:btc101@',
    'accepter-bitcoin-dans-son-commerce/': '@PBA:biz101@',
    # pages légales
    'conditions-generales-dutilisation/': 'mentions-legales/',
    'information_legales/': 'mentions-legales/',
    'politique-de-confidentialite-2/': 'confidentialite/',
    'privacy-policy/': 'confidentialite/',
    # vers un pilier
    'thematique/noeud/': 'utiliser/',
    'thematique/securite/': 'securiser/',
    'thematique/acheter-du-bitcoin/': 'obtenir/#acheter',
    'le-parcours-bitcoin/': 'obtenir/',
    'le-parcours-bitcoin/chapitre-4-obtenir-des-bitcoins/': 'obtenir/#acheter',
    'le-parcours-bitcoin/chapitre-2-les-portefeuilles/': 'securiser/#portefeuille',
    'le-parcours-bitcoin/chapitre-1-la-monnaie/': 'comprendre/#monnaie',
    # vers l'accueil
    'thematique/': '',
    'accueil-decouvre-bitcoin/': '',
    # vers Notre manifeste (le site pro n'existe pas encore, Rogzy 19/10)
    'dossier-de-presse/': 'manifeste/',
    'contact/': 'manifeste/',
    'manifesto/': 'manifeste/',
    'a-propos/': 'manifeste/',
    'expertise-de-projet/': 'manifeste/',
    '1-1-call/': 'manifeste/',
    'solutions-b2b/': 'manifeste/',
    # vers Notre histoire
    'nos-projets/': 'notre-histoire/',
    'interviews/': 'notre-histoire/podcasts/',
    'podcasts/': 'notre-histoire/podcasts/',
    'medias/': 'notre-histoire/podcasts/',
    'conferences/': 'notre-histoire/conferences/',
    'evenementiel/': 'notre-histoire/conferences/',
    'les-ambassadeurs/': 'notre-histoire/ambassadeurs/',
    'ambassadeurs/': 'notre-histoire/ambassadeurs/',
    'projet-nerdminer/': 'notre-histoire/attakai/',
    'projet-attakai/': 'notre-histoire/attakai/',
    'miner-a-la-maison/': 'notre-histoire/attakai/',
    'planb-network/': 'notre-histoire/planb-network/',
    'projet-node-nation/': 'notre-histoire/node-nation/',
    'publication/': 'notre-histoire/edition/',
}

def redirection(depuis, vers):
    """Une page de renvoi : `vers` est un chemin du site (relatif à la racine), une URL complète, ou @PBA:<code>@."""
    m = re.fullmatch(r'@PBA:(\w+)@', vers)
    if m:
        if m.group(1) not in COURS: sys.exit(f'redirection {depuis} : cours {m.group(1)} absent de {YML.name}')
        vers = COURS[m.group(1)][1]
    if vers.startswith('https://'):
        cible = canonique = vers
    else:
        if vers.split('#')[0] and not (RACINE / vers.split('#')[0] / 'index.html').exists():
            sys.exit(f'redirection {depuis} : la cible /{vers} n\'existe pas dans dist/')
        prof = depuis.strip('/').count('/') + 1
        cible = '../' * prof + vers
        canonique = f'{SITE}{vers}'
    sortie = RACINE / depuis / 'index.html'
    if sortie.exists(): sys.exit(f'redirection {depuis} : une vraie page existe déjà à cette adresse')
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex">
<title>Cette page a déménagé · Découvre Bitcoin</title>
<link rel="canonical" href="{html.escape(canonique)}">
<meta http-equiv="refresh" content="0; url={html.escape(cible)}">
<script>location.replace({json.dumps(cible)} + (location.hash && {json.dumps('#' not in cible)} ? location.hash : ''))</script>
</head>
<body>
<p>Cette page a déménagé : <a href="{html.escape(cible)}">{html.escape(canonique)}</a></p>
</body>
</html>
''')
    return sortie.relative_to(RACINE)

def tete(p, m):
    path = m['path']
    ld = m.get('ld')
    ariane = m.get('ariane')
    ld_ariane = ''
    if ariane:
        items = [{"@type": "ListItem", "position": i + 1, "name": n, **({"item": SITE + h} if h is not None else {})}
                 for i, (n, h) in enumerate(ariane)]
        ld_ariane = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}, ensure_ascii=False)
    blocs = ''.join(f'<script type="application/ld+json">{x}</script>\n' for x in [ld_ariane, json.dumps(ld, ensure_ascii=False) if ld else ''] if x)
    return f'''<!doctype html>
<html lang="fr" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(m['title'])}</title>
<link rel="icon" href="{p}img/favicon-32.png" sizes="32x32">
<link rel="icon" href="{p}img/favicon-192.png" sizes="192x192">
<meta name="description" content="{html.escape(m['desc'])}">
<link rel="canonical" href="{SITE}{path}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Découvre Bitcoin">
<meta property="og:title" content="{html.escape(m.get('og', m['title']))}">
<meta property="og:description" content="{html.escape(m['desc'])}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}img/lapin.png">
<meta property="og:image:width" content="256">
<meta property="og:image:height" content="249">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#16120d">
<link rel="preload" href="{p}fonts/Archivo-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}style.css">
{blocs}<script>document.documentElement.classList.replace('no-js','js')</script>
</head>'''

def ariane_html(p, ariane):
    if not ariane: return ''
    lis = []
    for n, h in ariane:
        lis.append(f'<li aria-current="page">{n}</li>' if h is None else f'<li><a href="{p}{h}">{n}</a></li>')
    return f'<nav class="ariane" aria-label="Fil d\'Ariane"><ol>{"".join(lis)}</ol></nav>'

def page(brut, nom):
    mm = re.match(r'<!--meta\s*(\{.*?\})\s*-->\n', brut, re.S)
    if not mm: sys.exit(f'meta manquante : {nom}')
    return rend(json.loads(mm.group(1)), brut[mm.end():])

def rend(m, corps):
    path = m['path']
    if path.endswith('.html'):
        sortie, prof = RACINE / path, path.count('/')
    else:
        sortie, prof = RACINE / path / 'index.html', path.strip('/').count('/') + 1 if path else 0
    # la 404 est servie par GitHub Pages à n'importe quelle profondeur : ses liens partent de la racine du site
    p = '/' if path == '404.html' else '../' * prof
    if path != '404.html': PLAN.append(path)
    if m.get('pilier'):
        corps = corps.replace('@HERO_PILIER@', hero_pilier_v2(m))
        if '@CHOISIS@' not in corps: corps = corps.rstrip() + '\n\n@CHOISIS@\n'
    corps = corps.replace('@CHOISIS@', choisis(p, m.get('pilier', {}).get('cle', '')))
    if '@FONDAMENTAUX@' in corps:
        import cours_gen
        corps = corps.replace('@FONDAMENTAUX@', '\n'.join(cours_gen.cartes_fondamentaux(cours_gen.fondamentaux())))
    corps = corps.replace('@COMMUNAUTES@', communautes_gen.bande_accueil())
    corps = re.sub(r'@PROJETS:([a-z-]+)@', lambda x: histoire_gen.section(x.group(1)), corps)
    corps = corps.replace('@ARIANE@', ariane_html(p, m.get('ariane')))
    corps = compteurs.remplace(corps, CHIFFRES)
    js = ''.join(f'<script src="{p}{f}" defer></script>\n' for f in ['site.js'] + m.get('js', []))
    out = f'''{tete(p, m)}
<body class="page-guide {m.get('classe', '')}">
<a class="evitement" href="#contenu">Aller au contenu</a>
<div class="progression" aria-hidden="true"><span></span></div>

{nav(p, path)}
{m.get('avant_main', '')}
<main id="contenu">
{corps.strip()}
</main>

{pied(p)}

{js}</body>
</html>
'''
    out = compteurs.remplace(remplace(liens_morts(out), p), CHIFFRES)
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text(typo_fr(liens_fr(out)))
    return sortie.relative_to(RACINE)

# ---------- la feuille de style ----------
# Les sources sont les modules de src/css/, assemblés dans l'ordre de leur nom (00-…, 01-…) : cet ordre EST la cascade.
# style.css est entièrement généré : on n'y écrit jamais à la main. Les commentaires restent dans les modules ; la feuille
# servie n'en garde qu'un repère par module (un huitième du poids en moins, un quart une fois compressée).
ENTETE_CSS = '/* Découvre Bitcoin · style.css · généré par src/build/build.py depuis src/css/*.css, ne pas éditer ici */\n'
def sans_commentaires(t):
    """Retire les commentaires CSS, sans toucher aux chaînes (le grain est une URL data: entre guillemets)."""
    out = []; i = 0; guillemet = None
    while i < len(t):
        c = t[i]
        if guillemet:
            out.append(c)
            if c == '\\': out.append(t[i + 1]); i += 1
            elif c == guillemet: guillemet = None
        elif c in '"\'': guillemet = c; out.append(c)
        elif t.startswith('/*', i): i = t.index('*/', i) + 1
        else: out.append(c)
        i += 1
    return re.sub(r'\n\s*\n+', '\n', ''.join(out)).strip()

def css():
    modules = sorted(CSS.glob('*.css'))
    if not modules: sys.exit('aucun module dans src/css/')
    (RACINE / 'style.css').write_text(ENTETE_CSS + '\n'.join(f'/* --- {m.name} --- */\n{sans_commentaires(m.read_text())}\n' for m in modules))

def vide_dist():
    """dist/ est refait de zéro à chaque build : rien de périmé n'y traîne. Garde-fou : jamais le dépôt ni un de ses parents."""
    if DIST in (DEPOT, commun.SRC, DONNEES, pathlib.Path.home()) or DIST in DEPOT.parents or DEPOT.is_relative_to(DIST):
        sys.exit(f'dist refusé : {DIST}')
    if DIST.exists():
        if DIST != DEPOT / 'dist' and any(DIST.iterdir()) and not (DIST / 'index.html').exists():
            sys.exit(f'dist refusé : {DIST} n’est pas vide et ne ressemble pas à une sortie du site')
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

def copie_fixes():
    """Les fichiers écrits à la main : src/static/ (polices, images, favicons) à la racine, src/js/*.js à la racine."""
    shutil.copytree(STATIQUE, DIST, dirs_exist_ok=True)
    for f in sorted(JS.glob('*.js')): shutil.copyfile(f, DIST / f.name)

def fichiers_racine():
    """Ce que GitHub Pages et les moteurs lisent à la racine : CNAME, .nojekyll (servir tel quel, sans Jekyll), robots.txt, sitemap.xml."""
    (RACINE / 'CNAME').write_text(DOMAINE + '\n')
    (RACINE / '.nojekyll').write_text('')
    (RACINE / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {SITE}sitemap.xml\n')
    urls = ''.join(f'  <url><loc>{html.escape(SITE + p)}</loc></url>\n' for p in sorted(set(PLAN)))
    (RACINE / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                        f'<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}</urlset>\n')

# Le site part en ligne : plus aucune marque de travail en cours. Un de ces mots dans dist/ arrête le build.
MARQUES = re.compile(r'\b(?:a-faire|todo|her-aposer|her-afournir|lorem)\b', re.I)  # mots entiers : « Mastodon » passe
def garde_fou():
    trouves = []
    for f in sorted(RACINE.rglob('*')):
        if f.suffix not in ('.html', '.css', '.js', '.txt', '.xml'): continue
        for n, ligne in enumerate(f.read_text(errors='ignore').splitlines(), 1):
            for m in MARQUES.finditer(ligne):
                trouves.append(f'{f.relative_to(RACINE)}:{n} : « {ligne[max(0, m.start() - 40):m.end() + 40].strip()} »')
    if trouves:
        print('\n'.join(trouves[:30]), file=sys.stderr)
        sys.exit(f'build refusé : {len(trouves)} marque(s) de travail en cours dans dist/ (a-faire, todo, her-aposer, her-afournir, lorem)')

if __name__ == '__main__':
    CHIFFRES = compteurs.chiffres()
    vide_dist()
    copie_fixes()
    css()
    faits = []
    for frag in sorted(PAGES.glob('*.html')):
        faits.append(page(frag.read_text(), frag.name))
    faits.append(page(faq_gen.fragment(), 'faq_gen.py'))
    import cours_gen  # Contenus : /cours/, /tutos/, /ressources/ et les cours fondamentaux (depuis le contenu extrait)
    faits += [rend(m, corps) for m, corps in cours_gen.pages(COURS, TUTOS)]
    faits += [rend(m, corps) for m, corps in histoire_gen.pages()]
    faits += [rend(m, corps) for m, corps in communautes_gen.pages()]
    faits += [rend(m, corps) for m, corps in archives_gen.pages()]
    faits += [redirection(a, b) for a, b in REDIRECTIONS.items()]
    faits += [redirection(a, b) for a, b in REDIRECTIONS_ANCIEN_SITE.items()]
    fichiers_racine()
    garde_fou()
    print('\n'.join(str(x) for x in faits))
