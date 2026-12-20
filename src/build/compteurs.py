"""Les chiffres du site (nombre de cours et de tutos en français), comptés dans le dépôt de contenu, jamais tapés à la main.

Rogzy 20/11 : « aligne le nombre de cours sur le repo réel, et crée un petit système qui le traque ».
- Compte : un cours = un dossier `courses/<id>/` dont le `fr.md` est VRAIMENT en français ; un tuto = un `tutorials/**/fr.md` en français.
  (20/11 : 4 cours et 2 tutos ont un fr.md resté en anglais ; ils ne comptent pas et sortent du catalogue.)
- Mémoire : `donnees/cours/compteurs.json` garde la dernière mesure (date, commit du dépôt, chiffres) et un historique.
  Le build mesure et affiche l'écart quand un chiffre bouge, sans rien écrire ; on enregistre exprès : `make compteurs`.
  Sans le contenu (donnees/contenu/ ou DB_CONTENU), le build s'arrête.
- Dans les pages : @NB_COURS@ et @NB_TUTOS@.
Lancer seul : `python3 src/build/compteurs.py [--enregistre]` (affiche la mesure et l'historique ; --enregistre l'écrit)."""
import datetime, json, re, subprocess, sys
from commun import CONTENU, DONNEES

FICHIER = DONNEES / 'cours' / 'compteurs.json'


MOTS_FR = {'le', 'la', 'les', 'des', 'est', 'une', 'et', 'du', 'pour', 'dans', 'que', 'qui'}
MOTS_EN = {'the', 'is', 'and', 'of', 'to', 'in', 'that', 'for', 'with', 'this', 'you', 'are'}


def est_francais(fichier):
    """Un fr.md peut être une copie anglaise pas encore traduite : on compte les mots-outils de chaque langue."""
    mots = re.findall(r"[a-zàâçéèêëîïôûùüÿœ']+", fichier.read_text(errors='ignore').lower())
    return sum(m in MOTS_FR for m in mots) >= sum(m in MOTS_EN for m in mots)


# cours présents dans le dépôt mais pas en ligne sur planb.academy (leur lien retombe sur « Tous les cours ») :
# retirés du site en attendant qu'on les fasse (Rogzy 22/11, tâche Horizon n° 461). À vider quand ils sortent.
# 20/12 : lnp404, phi303, sid402, sid406, nouveaux sur dev, absents de l'API publique de planb.academy (content.getCourses).
PAS_EN_LIGNE = {'ene101', 'btc208', 'eco208', 'lnp404', 'phi303', 'sid402', 'sid406'}

def cours_fr():
    return sorted(d.name for d in (CONTENU / 'courses').iterdir()
                  if (d / 'fr.md').is_file() and est_francais(d / 'fr.md') and d.name not in PAS_EN_LIGNE)


def tutos_fr():
    return sorted(str(f.parent.relative_to(CONTENU / 'tutorials')) for f in (CONTENU / 'tutorials').rglob('fr.md') if est_francais(f))


# les dossiers de ressources listés sur /ressources/ (CAT_RES de cours_gen.py)
RESSOURCES = ['glossary', 'projects', 'books', 'conferences', 'channels', 'podcasts', 'papers', 'newsletters', 'movies']

def ressources():
    return sum(sum(1 for d in (CONTENU / 'resources' / r).iterdir() if d.is_dir()) for r in RESSOURCES)


def catalogue():
    """Les cours et tutos que le site sait lister : donnees/cours/catalogue-fr.json et tutos-fr.json (titres, niveaux, thèmes)."""
    cours = {x['slug'] for x in json.loads((DONNEES / 'cours' / 'catalogue-fr.json').read_text())['cours']}
    tutos = {x[2] for l in json.loads((DONNEES / 'cours' / 'tutos-fr.json').read_text()).values() for x in l}
    return cours, tutos


def _mesure():
    # On compte ce que le site affiche (20/12) : un cours en français du dépôt qui manque au catalogue n'a pas de fiche,
    # il n'est ni listé ni compté, et le build le signale (le chiffre de l'accueil et celui de /cours/ restent égaux).
    cat_cours, cat_tutos = catalogue()
    fr_cours, fr_tutos = set(cours_fr()), set(tutos_fr())
    for nom, hors in (('cours', fr_cours - cat_cours), ('tutos', fr_tutos - cat_tutos)):
        if hors:
            print(f"  ! compteurs : {len(hors)} {nom} en français absents du catalogue, ni listés ni comptés : "
                  f"{', '.join(sorted(hors)[:10])}{' …' if len(hors) > 10 else ''}", file=sys.stderr)
    cours = len(fr_cours & cat_cours)
    tutos = len(fr_tutos & cat_tutos)
    return {'cours': cours, 'tutos': tutos, 'ressources': ressources(), 'commit': commit_contenu()}


def commit_contenu():
    """Le commit du dépôt de contenu : celui du dépôt complet (DB_CONTENU), sinon celui noté dans l'extrait (SOURCE.txt)."""
    if (CONTENU / '.git').exists():
        try:
            return subprocess.run(['git', '-C', str(CONTENU), 'rev-parse', '--short', 'HEAD'],
                                  capture_output=True, text=True, check=True).stdout.strip()
        except Exception:
            return '?'
    m = re.search(r'^commit: *([0-9a-f]{7})', (CONTENU / 'SOURCE.txt').read_text(), re.M) if (CONTENU / 'SOURCE.txt').exists() else None
    return m.group(1) if m else '?'


def chiffres(bavard=True, enregistre=False):
    ancien = json.loads(FICHIER.read_text()) if FICHIER.exists() else {'historique': []}
    if not (CONTENU / 'courses').is_dir():
        sys.exit(f'contenu absent : {CONTENU} (lancer outils/extraire-contenu.py, ou DB_CONTENU=<dépôt de contenu>)')
    m = _mesure()
    der = ancien.get('historique', [])[-1:] or [{}]
    if tuple(der[0].get(k) for k in ('cours', 'tutos', 'ressources')) != (m['cours'], m['tutos'], m['ressources']):
        if bavard and der[0]:
            print(f"  ! compteurs : cours {der[0].get('cours')} → {m['cours']}, tutos {der[0].get('tutos')} → {m['tutos']}")
        if enregistre:
            ancien.setdefault('historique', []).append({**m, 'date': datetime.date.today().isoformat()})
            ancien.update(m)
            FICHIER.write_text(json.dumps(ancien, ensure_ascii=False, indent=1) + '\n')
        elif bavard:
            print('  ! compteurs : mesure non enregistrée (make compteurs pour l’écrire dans donnees/cours/compteurs.json)')
    return {**ancien, **m}


def remplace(texte, c):
    res = f"{c.get('ressources', 0):,}".replace(',', '\u202f')
    return texte.replace('@NB_COURS@', str(c['cours'])).replace('@NB_TUTOS@', str(c['tutos'])).replace('@NB_RES@', res)


if __name__ == '__main__':
    c = chiffres(enregistre='--enregistre' in sys.argv)
    print(f"cours en français : {c['cours']} · tutos en français : {c['tutos']} (dépôt {c.get('commit')})")
    for h in c.get('historique', []):
        print(f"  {h['date']}  cours {h['cours']:>3}  tutos {h['tutos']:>4}  ({h['commit']})")
