import re
"""Notre histoire · HER-03 « Nos projets » (Figma 67:118 et les 9 frames de détail posées à sa droite, 87:92 → 87:748).

Une liste 1/4 (pastille + titre) et le panneau 3/4 du projet choisi. Sur /notre-histoire/ : Node Nation (mis en avant, 8/9) ;
chaque projet a sa page /notre-histoire/<projet>/ avec la même section, son panneau ouvert. Sans JS, tout marche (des liens).
Texte : celui des frames Figma (sourcé dans notre-histoire-sources.md) ; le lorem des frames reste du lorem.
Les deux frames « hors liste (à redétruire ?) » (L'académie, Nerd Miner) ne sont pas codées : leurs anciennes URL redirigent.
"""

# etat : 'actif' (pastille verte pleine) ou 'inconnu' (cercle vide) ; statut = l'étiquette du panneau
# liens : (texte, url) ; url None = « lien à fournir » (cadre pointillé, pas un lien)
# archives : (texte, chemin) = le renvoi vers la page d'archives du même type (archives_gen.py)
PROJETS = [
    {'slug': 'youtube', 'nom': 'La chaîne YouTube', 'etat': 'actif', 'statut': 'Actif',
     'chapo': 'Formations, interviews et tutoriels 100 % gratuits.',
     'recit': "406 vidéos au 12 octobre 2026, dont une soixantaine de FAQ entre 2021 et 2023.",
     'reperes': [],
     'playlists': [('Les cours', 'https://www.youtube.com/@decouvrebitcoin/playlists'), ('Interviews', 'PLinTFKehfR4xpJG_JyOHmnq_AAyTgXkT0'),
                   ('Vlog', 'PLinTFKehfR4wEJ0GCSU-noBx8f9egXGFj'), ('Notre aventure', 'PLinTFKehfR4wrf3rkSXfNhMSjnNK6m3mQ'),
                   ('La Librairie Bitcoin', 'PLinTFKehfR4wsPX3r3YkSwbl8kgqZ2q4n'), ('Bitcoin MAXI', 'PLinTFKehfR4wRiX3z06EKEBPfpY0yWSXZ'),
                   ('Fiscalité 2021', 'PLinTFKehfR4wGdmXX3Gn9A6J3f5w4j78g'), ('5 min Recap', 'PLinTFKehfR4w4tV1xSsmHR1lpMObCzfIq'),
                   ('La Ligne Orange', 'PLinTFKehfR4yClfOqRxtz5GENXuQpnChF'), ("L'Entonnoir du Bitcoin", 'PLinTFKehfR4zAtfi1d-cXNYvth84eJC1n')],
     'liens': [('La chaîne sur YouTube', 'https://www.youtube.com/@decouvrebitcoin')],
     'archives': ('Les vidéos en archive', 'archives/videos/')},
    {'slug': 'podcasts', 'nom': 'Les podcasts', 'etat': 'inconnu', 'statut': None,
     'chapo': "La Ligne Orange et L'Entonnoir du Bitcoin.",
     'recit': "La Ligne Orange, avec Rogzy et Loïc : des interviews d'« experts de notre industrie » et des lectures d'articles, "
              "14 épisodes sur YouTube. L'Entonnoir du Bitcoin : l'hebdo du dimanche, 36 épisodes.",
     'reperes': [('2023', "L'Entonnoir du Bitcoin, épisode 62 (février)")],
     'liens': [('La Ligne Orange sur Fountain', 'https://fountain.fm/show/igUS9EHCOv0I1pGgDuWC')],
     'archives': ('Les épisodes en archive', 'archives/podcasts/')},
    {'slug': 'conferences', 'nom': 'Les conférences', 'etat': 'actif', 'statut': 'Actif',
     'chapo': "Sur scène, de Biarritz à San Salvador.",
     'recit': "17 interventions filmées depuis 2021, conférences et tables rondes, en français, en anglais et en espagnol : "
              "Surfin' Bitcoin, Adopting Bitcoin, BTC Prague, Bitcoin Atlantis, Plan ₿ Forum. Et sur le terrain : novembre 2021 au Salvador "
              "(le Chivo Wallet, Bitcoin Beach), octobre 2022 aux Açores, puis retour au Salvador en novembre 2022, avec HackBitcoin.",
     'photos': [{'src': 'img/projets/rogzy.webp', 'alt': 'Rogzy, micro en main, sur scène', 'w': 400, 'h': 450}], 'photos_cote': True,
     'reperes': [], 'liens': [],
     'archives': ('Les conférences en archive', 'archives/conferences/')},
    {'slug': 'boutique', 'nom': 'La boutique en ligne', 'etat': 'inconnu', 'statut': 'Fermée',
     'chapo': 'Fermée : Bitcoin Bazar prend le relais.',
     'recit': "On a fermé la boutique, et son BTCPay avec. Les kits Nerd Miner et Attakaï se montent toujours soi-même, avec les tutos. "
              "Pour le matériel, les livres et les objets faits par des bitcoiners, va voir Bitcoin Bazar.",
     'reperes': [], 'liens': [('Bitcoin Bazar, la boutique', 'https://bitcoinbazar.fr/')]},
    {'slug': 'edition', 'nom': "L'édition", 'etat': 'inconnu', 'statut': None,
     'chapo': 'Des livres, un magazine et des affiches.',
     'recit': "On a adoré créer des livres. Le magazine Découvre Bitcoin, The Timechain Codex, et une librairie de textes fondateurs : "
              "le White Paper, des manifestes. The Timechain Codex se trouve aujourd'hui chez Bitcoin Bazar.",
     'photos': [{'afournir': 'Le magazine Découvre Bitcoin'}, {'src': 'img/projets/timechain-codex.webp', 'alt': 'La couverture de The Timechain Codex', 'w': 300, 'h': 440, 'fit': 'contain'}],
     'reperes': [], 'liens': [('The Timechain Codex chez Bitcoin Bazar', 'https://bitcoinbazar.fr/products/bitcoin-une-solution-contre-intuitive-au-changement-climatique-copy')],
     'archives': ('La librairie en archive', 'archives/librairie/')},
    {'slug': 'ambassadeurs', 'nom': 'Les ambassadeurs', 'etat': 'actif', 'statut': 'Actif',
     'chapo': 'Des bitcoiners qui font vivre Bitcoin près de chez toi.',
     'recit': "Les ambassadeurs de Découvre Bitcoin organisent des rencontres, des ateliers et des apéros Bitcoin dans leur ville. "
              "C'est là qu'on pose ses premières questions à quelqu'un en vrai. Le programme continue avec les communautés locales : "
              "trouve la plus proche de chez toi.",
     'photos': [{'carte': 'france'}], 'photos_cote': True,
     'reperes': [], 'liens': [('Les communautés près de chez toi', '@P@communautes/')]},
    {'slug': 'attakai', 'nom': 'Attakaï', 'etat': 'inconnu', 'statut': 'Non actif',
     'chapo': 'Nos solutions de minage, du chauffage au Nerd Miner.',
     'recit': "Une initiative de @BlobOnChain avec Découvre Bitcoin : un S9 d'occasion devient un chauffage. Attakaï veut dire « température "
              "idéale » en japonais. Le Nerd Miner, un mini-mineur ESP32, en fait partie. Les kits ne sont plus vendus, mais tout reste "
              "possible en Do It Yourself : les tutos de Plan ₿ Academy donnent les pièces à acheter et chaque étape, du démontage au réglage.",
     'photos': [{'src': 'img/projets/attakai.webp', 'alt': "Un mineur S9 transformé en chauffage Attakaï, posé sur une table", 'w': 776, 'h': 238}], 'photos_cote': True,
     'reperes': [],
     'liens': [('Le tuto Attakaï sur Plan ₿ Academy', '@TUTO:mining/attakai@'), ('Le tuto Nerd Miner sur Plan ₿ Academy', '@TUTO:mining/nerdminer@')],
     'archives': ('Les articles Attakaï en archive', 'archives/articles/#minage')},
    {'slug': 'node-nation', 'nom': 'Node Nation', 'etat': 'inconnu', 'statut': 'Non actif',
     'chapo': 'Un programme Bitcoin pour les lycéens du Salvador.',
     'recit': "Un programme éducatif pour les lycéens du Salvador, lancé en 2023 avec l'éducateur salvadorien Pupusas G, le Bitcoin Office "
              "et Découvre Bitcoin, soutenu par PlanB Network. Une équipe d'éducateurs locaux installe un nœud Bitcoin dans chaque lycée : "
              "plus de 30 lycées et plus de 1 500 élèves ont appris à monter un nœud et à manipuler du matériel, par un apprentissage "
              "ludique, pensé pour les jeunes. L'objectif : les 5 000 écoles publiques du pays. Tout le programme est ouvert : le guide "
              "de l'élève est sur GitHub.",
     'photos': [{'src': 'img/projets/node-nation-classe.webp', 'alt': 'Un éducateur Node Nation face à une classe de lycéens au Salvador', 'w': 1020, 'h': 930}],
     'photos_cote': True, 'logos': 
[{'src': 'img/projets/node-nation-pensum.webp', 'alt': 'Node Nation, le programme 2025 : finances, philosophie, technologie', 'w': 1200, 'h': 600},
                {'src': 'img/projets/node-nation-logos.webp', 'alt': 'Gobierno de El Salvador et Node Nation', 'w': 251, 'h': 143}],
     'reperes': [],
     'liens': [('Le guide de l\'élève sur GitHub', 'https://github.com/PupusasGame/Node-Nation-Student-Guide'), ('Node Nation sur X', 'https://x.com/NodeNationSV')]},
    {'slug': 'planb-network', 'nom': 'PlanB Network', 'etat': 'inconnu', 'statut': 'Non actif',
     'chapo': "Un réseau mondial d'éducateurs Bitcoin.",
     'recit': "Fondé par Rogzy et Giacomo Zucco, avec Tether, Fulgur Ventures et Découvre Bitcoin : un réseau d'éducateurs qui "
              "s'entraident pour enseigner Bitcoin partout. Plus de 35 communautés locales, de Bitcoin Beach au Bénin ; des hubs à Tokyo, "
              "Lugano et Taipei ; des universités (Politecnico di Torino, NTUT à Taipei) ; Node Nation au Salvador ; une vingtaine de "
              "partenaires, dont Blockstream, JAN3 et Breez. L'entraide, c'est aussi des packs pour les communautés, une quarantaine de "
              "meetups soutenus en France avec Le Cercle du Coin, une bibliothèque de contenus partagée entre éducateurs, et chaque "
              "octobre le Plan ₿ Forum à Lugano.",
     'reperes': [], 'liens': [('PlanB Network', 'https://planb.network/')]},
    {'slug': 'planb-academy', 'nom': 'Plan ₿ Academy', 'etat': 'actif', 'statut': 'Actif',
     'chapo': 'Nos cours, ouverts à tous les éducateurs.',
     'recit': "Les cours Découvre Bitcoin (BTC 101 à 205, SECU 101, CRYPTO 301, ECON 101…) sont devenus ceux de Plan ₿ Academy, ouverts aux "
              "autres éducateurs et traduits dans des dizaines de langues. Découvre Bitcoin en reste le contributeur principal.",
     'reperes': [('2023', 'Le dépôt de contenu ouvert (13 mai)'), ('2025', 'Le nom Plan ₿ Academy (28 octobre)'),
                 ('2026', 'Plan ₿ Academy indépendante, Découvre Bitcoin relancé')],
     'liens': [('Plan ₿ Academy', 'https://planb.academy/fr')]},
]
PROJETS.sort(key=lambda x: x['etat'] != 'actif')  # les projets actifs en haut (Rogzy 27/11)
PAR_SLUG = {x['slug']: x for x in PROJETS}
import json
from commun import FLECHE, PAGES, e


def _af(t):
    """Le texte qui reste à écrire (lorem, « À confirmer ») est marqué .a-faire : gros, gras, blanc sur rose, pour le repérer en naviguant."""
    return re.sub(r'([Ll]orem ipsum[^<]*|À confirmer)', r'<span class="a-faire">\1</span>', e(t))


def _liste(courant):
    lis = []
    for x in PROJETS:
        cur = ' aria-current="page"' if x['slug'] == courant else ''
        lis.append(f'<li><a href="@P@notre-histoire/{x["slug"]}/#projets"{cur}><i class="her-pastille {x["etat"]}" aria-hidden="true"></i>{e(x["nom"])}</a></li>')
    x = PAR_SLUG[courant]
    # sur téléphone, la liste se replie derrière le projet en cours (site.js la ferme ; sans JS elle reste ouverte)
    return (f'<details class="her-choix" open><summary><span><small>Projet</small><i class="her-pastille {x["etat"]}" aria-hidden="true"></i>{e(x["nom"])}</span>'
            '<b aria-hidden="true">▾</b></summary>'
            '<ol class="her-liste" aria-label="Les 9 projets">' + ''.join(lis) + '</ol></details>')


def _playlists(x):
    """Les playlists de la chaîne, en deux colonnes sous le texte, chacune vers YouTube (Rogzy 27/11)."""
    if not x.get('playlists'): return ''
    u = lambda i: i if i.startswith('http') else f'https://www.youtube.com/playlist?list={i}'
    return ('<h4 class="her-label her-pl-titre">Nos playlists</h4><ul class="her-playlists">'
            + ''.join(f'<li><a href="{u(i)}" rel="noopener">{e(t)} ↗</a></li>' for t, i in x['playlists']) + '</ul>')


def _logos(x):
    """Une rangée basse de logos sous le texte (Node Nation, Rogzy 27/11)."""
    if not x.get('logos'): return ''
    return ('<div class="her-logos">' + ''.join(
        f'<img src="@P@{l["src"]}" alt="{e(l["alt"])}" width="{l["w"]}" height="{l["h"]}" loading="lazy">' for l in x['logos']) + '</div>')


def _photos(x):
    """Les photos d'un projet ; {'afournir': quoi} = un cadre pointillé bien visible, jamais une image inventée (Rogzy 19/11)."""
    fs = []
    for p in x.get('photos', []):
        if p.get('carte') == 'france':  # la carte des meetups de BTC Map, la même que l'accueil et /communautes/
            import communautes_gen
            if communautes_gen.RELEVE.exists():
                rel = json.loads(communautes_gen.RELEVE.read_text())
                fs.append(f'<figure class="her-photo her-photo-carte">{communautes_gen.carte(rel)}</figure>')
            continue
        if 'afournir' in p:
            fs.append(f'<figure class="her-photo her-photo-afournir"><span>Photo à fournir · {e(p["afournir"])}</span></figure>')
        else:
            fs.append(f'<figure class="her-photo{" her-photo-entier" if p.get("fit") == "contain" else ""}{" her-photo-petit" if p.get("taille") == "petit" else ""}"><img src="@P@{p["src"]}" alt="{e(p["alt"])}" width="{p["w"]}" height="{p["h"]}" loading="lazy"></figure>')
    return f'<div class="her-photos">{"".join(fs)}</div>' if fs else ''


def _panneau(x, titre_h):
    i = PROJETS.index(x)
    prec, suiv = PROJETS[i - 1], PROJETS[(i + 1) % len(PROJETS)]
    rep = ''
    if x['reperes']:
        rep = ('<div class="her-reperes"><h4 class="her-label">Les repères</h4><ol>'
               + ''.join(f'<li><b class="titre">{a}</b><span>{e(t)}</span></li>' for a, t in x['reperes']) + '</ol></div>')
    liens = ''
    if x['liens'] or x.get('archives'):
        bs = []
        if x.get('archives'):  # le renvoi vers la page d'archives du même type (Rogzy 22/11)
            t, u = x['archives']
            bs.append(f'<a class="btn btn-s" href="@P@{u}"><span>{e(t)}</span>{FLECHE}</a>')
        for t, u in x['liens']:
            if u is None:
                bs.append(f'<span class="her-afournir">{e(t)} · lien à fournir</span>')
            else:
                bs.append(f'<a class="btn btn-s" href="{u}" rel="noopener"><span>{e(t)}</span>{FLECHE}</a>')
        liens = '<div class="her-liens"><h4 class="her-label">Les liens</h4><div>' + ''.join(bs) + '</div></div>'
    return f'''<article class="her-panneau" aria-labelledby="t-projet">
        {f'<span class="her-statut {x["etat"]}"><i class="her-pastille {x["etat"]}" aria-hidden="true"></i>{_af(x["statut"])}</span>' if x["statut"] else ''}
        <{titre_h} id="t-projet" class="titre her-titre">{e(x["nom"])}.</{titre_h}>
        <p class="her-chapo">{_af(x["chapo"])}</p>
        {'' if x.get('photos_cote') else _photos(x)}
        <div class="her-corps{" her-corps-seul" if not (rep or x.get('photos_cote')) else ""}">
          {f'<div class="her-recit"><h4 class="her-label">Ce que c\'est</h4><p>{_af(x["recit"])}</p>{_playlists(x)}{_logos(x)}</div>' if x["recit"] else ''}
          {rep}{_photos(x) if x.get('photos_cote') else ''}
        </div>
        {liens}
        <nav class="her-suite" aria-label="Projets">
          <a href="@P@notre-histoire/{prec["slug"]}/#projets" rel="prev">← Projet précédent</a>
          <span>{i + 1} / {len(PROJETS)}</span>
          <a href="@P@notre-histoire/{suiv["slug"]}/#projets" rel="next">Projet suivant →</a>
        </nav>
      </article>'''


def section(slug, seul=False):
    """HER-03. seul=True : la page d'un projet (le titre du projet devient le h1, l'ariane est en tête)."""
    x = PAR_SLUG[slug]
    tete = ('@ARIANE@\n    <p class="titre h-l her-h2">Nos projets.</p>' if seul
            else '<h2 id="t-projets" class="titre h-l her-h2">Nos projets.</h2>')
    return f'''<section id="projets" class="her-projets sombre grain{" her-seul" if seul else ""}"{"" if seul else ' aria-labelledby="t-projets"'}>
  <div class="w">
    {tete}
    <div class="her-grille">
      {_liste(slug)}
      {_panneau(x, "h1" if seul else "h3")}
    </div>
  </div>
</section>'''


def pages():
    """La page d'un projet = toute la page Notre histoire (frise au-dessus, wall of fame en dessous),
    avec CE projet ouvert dans « Nos projets » (Rogzy 20/11 : on doit pouvoir scroller et voir le wall of fame)."""
    src = (PAGES / '69-notre-histoire.html').read_text()
    corps = src.split('-->', 1)[1]
    for x in PROJETS:
        m = {"path": f"notre-histoire/{x['slug']}/", "title": f"{x['nom']} · Notre histoire · Découvre Bitcoin",
             "desc": f"{x['nom']} : {x['chapo']}" if not x['chapo'].startswith('Lorem') else f"{x['nom']}, un projet de Découvre Bitcoin.",
             "classe": "page-her",
             "ariane": [["Accueil", ""], ["Notre histoire", "notre-histoire/"], [x['nom'], None]]}
        yield m, corps.replace('@PROJETS:node-nation@', f'@PROJETS:{x["slug"]}@')
