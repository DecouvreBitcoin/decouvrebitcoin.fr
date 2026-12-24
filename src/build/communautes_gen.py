"""Page /communautes/ (Rogzy 20/11) : les meetups Bitcoin en France, d'après BTC Map.

Les données viennent de l'API publique de BTC Map (https://api.btcmap.org/v3/areas), relevées par
`python3 src/build/communautes_gen.py --maj` dans `donnees/communautes/btcmap-fr.json` : le build
ne sort jamais sur le réseau, il lit ce relevé. Un meetup est « en France » si le centre de sa zone
tombe dans le contour de la France métropolitaine (la zone pays « France » de BTC Map)."""
import datetime, html, json, math, pathlib, sys, urllib.request

from commun import DONNEES, e

RELEVE = DONNEES / 'communautes' / 'btcmap-fr.json'
API = 'https://api.btcmap.org/v3/areas?updated_since=2015-01-01T00:00:00Z&limit=10000'

# ---------- relevé (--maj) ----------
def _coords(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'coordinates': yield from _plat(v)
            elif isinstance(v, (dict, list)): yield from _coords(v)
    elif isinstance(o, list):
        for v in o: yield from _coords(v)

def _plat(x):
    if x and isinstance(x[0], (int, float)): yield x
    else:
        for y in x: yield from _plat(y)

def _anneaux(geo):
    """Les anneaux extérieurs des polygones d'un geo_json."""
    g = geo.get('geometry', geo) if geo.get('type') == 'Feature' else geo
    if g['type'] == 'FeatureCollection':
        for f in g['features']: yield from _anneaux(f)
    elif g['type'] == 'Polygon': yield g['coordinates'][0]
    elif g['type'] == 'MultiPolygon':
        for p in g['coordinates']: yield p[0]

def _dedans(lon, lat, anneau):
    d = False; j = len(anneau) - 1
    for i in range(len(anneau)):
        xi, yi = anneau[i][:2]; xj, yj = anneau[j][:2]
        if (yi > lat) != (yj > lat) and lon < (xj - xi) * (lat - yi) / (yj - yi) + xi: d = not d
        j = i
    return d

def maj():
    req = urllib.request.Request(API, headers={'User-Agent': 'site-statique'})
    zones = json.load(urllib.request.urlopen(req, timeout=120))
    pays = next(a for a in zones if a.get('tags', {}).get('type') == 'country' and a['tags'].get('name') == 'France' and not a.get('deleted_at'))
    metro = [r for r in _anneaux(pays['tags']['geo_json']) if all(-6 < p[0] < 10 and 41 < p[1] < 52 for p in r)]
    coms = [a for a in zones if a.get('tags', {}).get('type') == 'community' and not a.get('deleted_at')]
    fr, monde = [], []
    for a in coms:
        t = a['tags']; pts = list(_coords(t.get('geo_json', {})))
        if not pts: continue
        lon = sum(p[0] for p in pts) / len(pts); lat = sum(p[1] for p in pts) / len(pts)
        monde.append([round(lon, 1), round(lat, 1)])
        if any(_dedans(lon, lat, r) for r in metro):
            fr.append({'nom': t['name'].strip(), 'alias': t['url_alias'], 'reseau': (t.get('organization') or '').lower(),
                       'lat': round(lat, 3), 'lon': round(lon, 3)})
    fr.sort(key=lambda x: x['nom'].lower())
    RELEVE.write_text(json.dumps({'date': datetime.date.today().isoformat(), 'source': API, 'monde': len(coms), 'monde_points': sorted(monde),
                                  'contour': [[[round(p[0], 3), round(p[1], 3)] for p in r] for r in metro],
                                  'meetups': fr}, ensure_ascii=False, indent=0) + '\n')
    print(f'{len(fr)} meetups en France, {len(coms)} communautés dans le monde → {RELEVE}')

# ---------- la carte ----------
def carte(rel):
    lon0, lat0 = 2.5, 46.5; k = math.cos(math.radians(lat0))
    xy = lambda lon, lat: ((lon - lon0) * k, -(lat - lat0))
    tous = [xy(*p) for r in rel['contour'] for p in r]
    x0 = min(p[0] for p in tous); x1 = max(p[0] for p in tous); y0 = min(p[1] for p in tous); y1 = max(p[1] for p in tous)
    L = 560; s = L / (x1 - x0); H = round((y1 - y0) * s)
    P = lambda lon, lat: (round((xy(lon, lat)[0] - x0) * s, 1), round((xy(lon, lat)[1] - y0) * s, 1))
    chemins = ''.join('M' + 'L'.join(f'{a},{b}' for a, b in (P(*p) for p in r)) + 'Z' for r in rel['contour'])
    # chaque point : la zone touchable (rect arrondi transparent de 40 unités, au moins 22px à 360px) puis le point visible
    def point(m):
        x, y = P(m["lon"], m["lat"])
        return (f'<a href="https://btcmap.org/community/{e(m["alias"])}" rel="noopener">'
                f'<rect class="cm-zone" x="{x - 20:.1f}" y="{y - 20:.1f}" width="40" height="40" rx="20"/>'
                f'<circle cx="{x}" cy="{y}" r="7"><title>{e(m["nom"])}</title></circle></a>')
    points = ''.join(point(m) for m in rel['meetups'])
    return f'<svg class="cm-carte" viewBox="-12 -12 {L + 24} {H + 24}" role="img" aria-label="Carte des meetups Bitcoin en France"><path class="cm-pays" d="{chemins}"/>{points}</svg>'

TERRES = DONNEES / 'communautes' / 'monde-terres.txt'
L_MONDE, H_MONDE = 720, 330  # équirectangulaire, de 58° S à 75° N
P_MONDE = lambda lon, lat: (round((lon + 180) / 360 * L_MONDE, 1), round((75 - min(max(lat, -58), 75)) / 133 * H_MONDE, 1))

def terres(geojson):
    """Les continents sous les points (Rogzy 21/11 : « on voit pas le monde »). Source : Natural Earth 110m land
    (domaine public), projeté une fois dans `donnees/communautes/monde-terres.txt` : `communautes_gen.py --terres <ne_110m_land.geojson>`."""
    g = json.loads(pathlib.Path(geojson).read_text()); d = []
    for f in g['features']:
        geo = f['geometry']; polys = [geo['coordinates']] if geo['type'] == 'Polygon' else geo['coordinates']
        for poly in polys:
            anneau = poly[0]
            if max(lat for _, lat in anneau) < -58: continue  # l'Antarctique sort du cadre
            pts = [P_MONDE(lon, lat) for lon, lat in anneau]
            d.append('M' + 'L'.join(f'{x:g} {y:g}' for x, y in pts) + 'Z')
    TERRES.write_text(''.join(d)); print(f'{TERRES.name} : {len(d)} contours')

def carte_monde(rel):
    fond = f'<path class="cm-terres" d="{TERRES.read_text()}"/>' if TERRES.exists() else ''
    pts = ''.join(f'<circle cx="{x}" cy="{y}" r="2.6"/>' for x, y in (P_MONDE(lon, lat) for lon, lat in rel.get('monde_points', [])))
    return f'<svg class="cm-monde-carte" viewBox="0 0 {L_MONDE} {H_MONDE}" role="img" aria-label="Les communautés Bitcoin dans le monde, un point par communauté (BTC Map)">{fond}{pts}</svg>'

def bande_accueil():
    """La bande « Près de 60 meetups partout en France » de l'accueil, avec la carte (Rogzy 20/11)."""
    if not RELEVE.exists(): return ''
    rel = json.loads(RELEVE.read_text()); n = len(rel['meetups'])
    return f'''<section class="acc-bloc sombre grain acc-comm" aria-labelledby="t-comm">
  <div class="w acc-comm-deux">
    <div class="entete acc-entete reveal">
      <span class="num">04 · Les communautés</span>
      <h2 id="t-comm" class="titre h-l">{'Plus' if n >= 60 else 'Près'} de 60 meetups<br><span class="o">partout en France.</span></h2>
      <p class="lead">Une rencontre par mois près de chez toi : ateliers, cours, présentations et aide en personne. Le complément de l’éducation en ligne.</p>
      <a class="btn" href="@P@communautes/"><span>Trouver un meetup</span> →</a>
    </div>
    {carte(rel)}
  </div>
</section>'''

# ---------- « Toi aussi, lance ta communauté » (Rogzy 21/11, T-20261121-04) ----------
BTC304 = 'https://planb.academy/fr/courses/creer-une-communaute-bitcoin-1c643dc9-a15f-4f9e-93b6-cb3c58b4ee35'
EDUCATEUR = 'https://planb.academy/fr/educator-content'

def lance_ta_communaute():
    """« Toi aussi, lance ta communauté » (Rogzy 21/11, v3) : à gauche le mème et le programme ouvert à tous, avec les
    outils (Contenu éducateur PBA) ; à droite le composant carte cours PBA du BTC 304. Sur /communautes/ et /ressources/."""
    import cours_gen
    carte = cours_gen.carte_cours_pba('btc304', BTC304, 'ProfEduStream')
    return f'''<section class="p-section cm-lance" id="lance" aria-labelledby="t-lance">
  <div class="w">
    <span class="tag ct-tag-o">Pas de meetup près de chez toi ?</span>
    <h2 id="t-lance" class="titre h-l ct-h2">Toi aussi, <span class="o">lance ta communauté.</span></h2>
    <div class="cm-lance-deux">
      <div class="cm-lance-prog">
        <b class="titre">Le programme est ouvert à tout le monde.</b>
        <p>Le programme d’ambassadeurs n’est pas réservé à quelques-uns : chacun peut lancer le meetup de sa ville. Toi aussi, fais ta part.</p>
        <p>On a aussi créé des outils pour accompagner les organisateurs et faciliter leur travail, en plus des bonnes pratiques vues plus haut. <a href="{EDUCATEUR}" rel="noopener">Lance-toi, on t’accompagne →</a></p>
      </div>
      {carte}
    </div>
  </div>
</section>'''

# ---------- la page ----------
def pages():
    if not RELEVE.exists():
        print(f'  ! {RELEVE.name} absent : lancer communautes_gen.py --maj', file=sys.stderr); return []
    rel = json.loads(RELEVE.read_text()); m = rel['meetups']; n = len(m)
    d = datetime.date.fromisoformat(rel['date'])
    mois = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre'][d.month - 1]
    lis = ''.join(f'<li><a href="https://btcmap.org/community/{e(x["alias"])}" rel="noopener">{e(x["nom"])}</a></li>' for x in m)
    corps = f'''<section class="g-tete sombre grain ct-tete cm-tete" aria-labelledby="t-cm">
  <span class="hero-fil" aria-hidden="true"></span>
  <div class="w">
    <span class="tag g-tete-tag o">Communautés · {n} meetups en France</span>
    <div class="cadre g-tete-cadre sans-carres">
      <h1 id="t-cm" class="titre h-xl"><span class="mot"><span>Les</span></span> <span class="mot"><span>communautés.</span></span></h1>
    </div>
    <div class="ct-tete-bas">
      <p class="lead">Depuis 2024, un programme d’ambassadeurs lancé à l’initiative de Rogzy fédère la communauté autour des meetups. Aujourd’hui, c’est un grand succès : {'plus' if n >= 60 else 'près'} de 60 meetups partout en France, et des centaines de communautés à travers le monde.</p>
    </div>
  </div>
</section>

<section class="p-section cm-liste" id="meetups" aria-labelledby="t-liste">
  <div class="w">
    <span class="tag ct-tag-o">Une fois par mois, près de chez toi · d’après BTC Map, {mois} {d.year}</span>
    <h2 id="t-liste" class="titre h-l ct-h2">Les {n} meetups en France <span class="o">pour apprendre en vrai.</span></h2>
    <p class="cm-intro">Chaque meetup organise une rencontre tous les mois. C’est le complément de l’éducation en ligne : on y pose ses questions à quelqu’un, en face.</p>
    <ul class="cm-quatre">
      <li><b class="titre">Des ateliers</b><span>On installe, on essaie, on se trompe ensemble.</span></li>
      <li><b class="titre">Des cours</b><span>Les bases, expliquées de vive voix.</span></li>
      <li><b class="titre">Des présentations</b><span>Un sujet, une personne qui le connaît.</span></li>
      <li><b class="titre">De l’aide en personne</b><span>Un souci avec ton portefeuille ? Quelqu’un t’aide à le régler.</span></li>
    </ul>
    <div class="cm-deux">
      {carte(rel)}
      <div>
        <ul class="cm-villes">{lis}</ul>
        <p class="cm-note">Chaque nom ouvre la fiche du meetup sur BTC Map : ses contacts, sa prochaine rencontre. Il manque le tien ? <a href="https://btcmap.org/communities" rel="noopener">Ajoute-le sur BTC Map →</a></p>
      </div>
    </div>
  </div>
</section>

<section class="p-section cm-monde sombre grain" aria-labelledby="t-monde">
  <div class="w">
    <div class="cm-monde-deux">
      <div>
        <span class="tag">Pas en France ?</span>
        <h2 id="t-monde" class="titre h-l ct-h2">Des communautés <span class="o">partout dans le monde.</span></h2>
        <p class="cm-intro">BTC Map en recense plus de {rel["monde"] // 100 * 100} : utilise sa carte pour trouver celle qui est près de chez toi.</p>
        <a class="btn" href="https://btcmap.org/communities/map" rel="noopener"><span>Ouvrir la carte de BTC Map</span> →</a>
      </div>
      <a class="cm-monde-vis" href="https://btcmap.org/communities/map" rel="noopener">{carte_monde(rel)}<span>Un point par communauté · BTC Map</span></a>
    </div>
  </div>
</section>

<section class="p-section cm-attention" aria-labelledby="t-att">
  <div class="w">
    <span class="tag ct-tag-o">Attention</span>
    <h2 id="t-att" class="titre h-l ct-h2">Prépare-toi <span class="o">avant d’y aller.</span></h2>
    <p class="cm-intro">Les fuites de données se multiplient dans l’industrie, et des détenteurs de bitcoins ont été la cible d’agressions. En meetup, quelques réflexes suffisent :</p>
    <ul class="cm-regles">
      <li><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="9" cy="8" r="4"/><path d="M2 21c0-4 3-6.5 7-6.5s7 2.5 7 6.5"/><path d="M17 8l5 5M22 8l-5 5"/></svg><b>Ne donne aucune information personnelle.</b><span>Ni ton adresse, ni ton nom complet si tu n’en as pas envie.</span></li>
      <li><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="6" width="20" height="14" rx="1"/><path d="M16 13h2M2 10h20"/><path d="M3 3l18 18"/></svg><b>Ne dis jamais combien tu possèdes.</b><span>Pas de montant, pas de capture d’écran de ton portefeuille.</span></li>
      <li><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="7.5" cy="15.5" r="4.5"/><path d="M10.7 12.3L21 2M17 6l3 3M14 9l2 2"/></svg><b>Ne donne jamais tes 12 mots.</b><span>À personne, même pas à quelqu’un qui veut t’aider.</span></li>
      <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8h3l2-3h8l2 3h3v12H3z"/><circle cx="12" cy="13" r="3.5"/><path d="M2 2l20 20"/></svg><b>Respecte la vie privée des autres.</b><span>Pas de photo ni de publication sans leur accord.</span></li>
      <li><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3L2 21h20z"/><path d="M12 10v5M12 18v.5"/></svg><b>Méfie-toi des bonnes affaires.</b><span>Une offre trop belle, un « placement » : c’est non.</span></li>
    </ul>
    <p class="cm-fin"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 6L9 17l-5-5"/></svg><span>Cela dit, vas-y : rencontrer des bitcoiners près de chez toi reste la meilleure façon d’apprendre.</span></p>
  </div>
</section>

''' + lance_ta_communaute() + ''''''
    desc = f'Les {n} meetups Bitcoin en France, d’après BTC Map : une rencontre par mois, des ateliers, des cours et de l’aide en personne.'
    meta = {'path': 'communautes/', 'title': 'Les communautés · Découvre Bitcoin', 'desc': desc, 'classe': 'page-ct page-cm'}
    return [(meta, corps)]

if __name__ == '__main__' and '--maj' in sys.argv:
    maj()
if __name__ == '__main__' and '--terres' in sys.argv:
    terres(sys.argv[sys.argv.index('--terres') + 1])
