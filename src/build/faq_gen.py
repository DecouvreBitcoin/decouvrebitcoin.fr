#!/usr/bin/env python3
"""La grande FAQ : le fragment de /faq/ depuis `donnees/faq/questions-v1.md` (la source) et `reponses-v1.md` (les réponses).
Chaque question garde son numéro (q01…q46, tri du 25/11), son thème et ses vidéos DB (identifiant YouTube entre parenthèses).
Calculé à l'import ; build.py prend `fragment()` (bloc meta compris, comme un fragment de src/pages/).
Seul : `python3 src/build/faq_gen.py` affiche le décompte."""
import json, re
from commun import DONNEES, e
SRC = DONNEES / 'faq' / 'questions-v1.md'
REP = DONNEES / 'faq' / 'reponses-v1.md'  # les réponses courtes (Yumi 21/11, à relire par Rogzy)

themes, cur = [], None
for ligne in SRC.read_text().splitlines():
    m = re.match(r'## ([A-G])\. (.+?) \(\d+\)', ligne)
    if m:
        cur = {'id': m.group(1), 'nom': m.group(2), 'q': []}; themes.append(cur); continue
    m = re.match(r'(\d+)\. (.+)$', ligne)
    if m and cur:
        n, reste = int(m.group(1)), m.group(2)
        q = re.split(r'\s*(?:▶|→)', reste, maxsplit=1)[0].strip()
        vids = re.findall(r'\(([A-Za-z0-9_-]{11})\)', reste)
        renvoi = re.search(r'→ (.+)$', reste)
        vieux = '⏳' in reste
        cur['q'].append({'n': n, 'q': q, 'v': vids, 'r': renvoi.group(1) if renvoi else '', 'vieux': vieux})

REPONSES = {int(m.group(1)): m.group(2).strip() for m in re.finditer(r'^(\d+)\. (.+)$', REP.read_text(), re.M)} if REP.exists() else {}
# Le cours à suivre pour aller plus loin, en petit sous la réponse (Rogzy 21/11). Ceux que la source nomme (BTC 101/102, ECON 204),
# plus les évidents : sécurité → SCU 101, Lightning → LNP 201, minage → MIN 101.
COURS_Q = {1: 'btc101', 2: 'btc101', 4: 'btc102', 9: 'min101', 10: 'btc102', 11: 'btc101', 13: 'btc102', 18: 'btc102',
           20: 'btc102', 22: 'btc102', 28: 'lnp201', 31: 'btc101', 32: 'btc101', 35: 'eco204', 46: 'scu101'}  # numéros du tri du 25/11
FONDAMENTAUX = ['btc101', 'btc102', 'scu101']
# Un renvoi « → … » de la source devient un lien quand on connaît sa cible (tri du 25/11) ; sinon il reste en texte.
RENVOIS = {'le guide Démarrer': '@P@guides/demarrer/', 'le tuto Phoenix': '@TUTO:wallet/phoenix@',
           'le tuto Peach (achat de personne à personne)': '@TUTO:exchange/peach@',
           'le tuto des mots de secours': '@TUTO:wallet/backup-mnemonic@'}
def lien_cours(cid):
    code = re.sub(r'([a-z]+)(\d+)', lambda m: m.group(1).upper() + ' ' + m.group(2), cid)
    href = f'@P@cours/{cid}/' if cid in FONDAMENTAUX else f'@PBA:{cid}@'
    return f'<a class="fq-cours" href="{href}"><span>Le cours</span> {code} →</a>'
blocs = []
for t in themes:
    items = []
    for q in t['q']:
        qid = f"q{q['n']:02d}"
        vids = ''.join(f'<a class="fq-vid" href="https://www.youtube.com/watch?v={v}" rel="noopener">▶ La vidéo{" " + str(i+1) if len(q["v"])>1 else ""}{" · ancienne" if q["vieux"] and i==0 else ""} ↗</a>' for i, v in enumerate(q['v']))
        r = q['r'].strip()
        renvoi = (f'<a class="fq-renvoi" href="{RENVOIS[r]}">{e(r[0].upper() + r[1:])} →</a>' if r in RENVOIS
                  else f'<span class="fq-renvoi">{e(r)}</span>') if r else ''
        cours = lien_cours(COURS_Q[q['n']]) if q['n'] in COURS_Q else ''
        items.append(f'''      <details class="fq" id="{qid}" data-n="{q['n']}" data-theme="{t['id']}">
        <summary><span class="fq-n">{q['n']:02d}</span><span class="fq-q">{e(q['q'])}</span><span class="fq-plus" aria-hidden="true"></span></summary>
        <div class="fq-r">
          {f'<p class="fq-texte">{e(REPONSES[q["n"]])}</p>' if q['n'] in REPONSES else f'<p class="fq-texte gris">La réponse courte arrive. En attendant : {"la vidéo de Découvre Bitcoin." if q["v"] else "le bon contenu ci-dessous."}</p>'}
          <div class="fq-liens">{vids}{renvoi}{cours}</div>
        </div>
      </details>''')
    blocs.append(f'''    <section class="fq-theme" data-theme="{t['id']}" aria-labelledby="th-{t['id']}">
      <h2 id="th-{t['id']}" class="titre h-m"><span class="o">{t['id']}.</span> {e(t['nom'])}</h2>
{chr(10).join(items)}
    </section>''')

total = sum(len(t['q']) for t in themes)
avec_video = sum(1 for t in themes for q in t['q'] if q['v'])
meta = {"path": "faq/", "title": "Toutes tes questions sur Bitcoin · FAQ · Découvre Bitcoin",
        "desc": f"Les {total} questions qu'on nous pose le plus sur Bitcoin, et pour chacune la vidéo ou le cours qui y répond.",
        "classe": "page-faq", "js": ["faq.js"],
        "ariane": [["Accueil", ""], ["FAQ", None]]}
schema = {"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": "fr-FR",
          "mainEntity": [{"@type": "Question", "name": q['q']} for t in themes for q in t['q']]}
frag = f'''<!--meta {json.dumps(meta, ensure_ascii=False)} -->
<section class="g-tete sombre grain" aria-labelledby="t-faq">
  <span class="hero-fil" aria-hidden="true"></span>
  <div class="w">
    @ARIANE@
    <span class="tag g-tete-tag">FAQ · {total} questions</span>
    <div class="cadre g-tete-cadre sans-carres">
      <h1 id="t-faq" class="titre h-xl"><span class="mot"><span>Toutes</span></span> <span class="mot"><span>tes</span></span> <span class="mot o"><span>questions.</span></span></h1>
    </div>
    <div class="g-tete-bas">
      <p class="lead">Nous avons répondu à la plupart des questions sur Bitcoin, en vidéo et dans nos cours. Pour chacune, la référence est juste en dessous.</p>
    </div>
  </div>
</section>

<section class="fq-page grain">
  <div class="w">
    <div class="fq-barre">
      <label class="fq-cherche"><span class="tag">Cherche</span><input type="search" id="fq-q" placeholder="ex. 12 mots, impôts, Lightning…" autocomplete="off"></label>
      <div class="fq-filtres" role="group" aria-label="Thèmes"><button type="button" class="on" data-f="">Tout</button>{''.join(f'<button type="button" data-f="{t["id"]}">{e(t["nom"])}</button>' for t in themes)}</div>
      <p class="fq-compte gris" aria-live="polite"></p>
    </div>
{chr(10).join(blocs)}
    <p class="fq-vide gris" hidden>Aucune question ne correspond. Pose-la nous : elle rejoindra la liste.</p>
  </div>
</section>
<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
'''


def fragment():
    return frag


if __name__ == '__main__':
    print(f'faq : {total} questions, {avec_video} avec vidéo, thèmes {[t["id"] for t in themes]}')
