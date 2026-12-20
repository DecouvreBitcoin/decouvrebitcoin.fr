#!/usr/bin/env python3
"""Refait la liste des cours de donnees/cours/catalogue-fr.json depuis le dépôt de contenu Plan ₿ Network.

Pour chaque `courses/<id>/` qui a un `fr.md` : code, titre (name) et objectif (goal) du fr.md ; thème, sous-thème, type,
niveau et heures du course.yml ; parties (#) et chapitres (##) comptés comme le build les découpe (cours_gen.lire_cours).
Seule la clé `cours` (et `source`) change ; `tutos` et `ressources` restent tels quels.
Le build filtre ensuite : un fr.md resté en anglais ou un cours pas en ligne (compteurs.PAS_EN_LIGNE) n'est pas listé,
et le tutoiement des objectifs se fait au rendu (cours_gen.TUTOIEMENT).

Il faut le dépôt complet ou un clone avec les motifs de outils/contenu-motifs.txt (donnees/contenu/ ne garde pas tous les course.yml).
Usage : python3 outils/catalogue-cours.py <dépôt de contenu>
"""
import json, pathlib, re, subprocess, sys
import yaml

DEST = pathlib.Path(__file__).resolve().parents[1] / 'donnees' / 'cours' / 'catalogue-fr.json'


def tete(fr):
    """L'en-tête YAML du fr.md ; s'il ne se lit pas (une tabulation dans les objectifs), on prend name et goal à la main."""
    m = re.match(r'---\n(.*?)\n---\n', fr, re.S)
    if not m: return {}, fr
    try:
        t = yaml.safe_load(m.group(1)) or {}
    except yaml.YAMLError:
        t = {}
        for k in ('name', 'goal'):
            l = re.search(rf'^{k}:[ \t]*(.*)$', m.group(1), re.M)
            if l: t[k] = yaml.safe_load(l.group(1)) if l.group(1).strip()[:1] in '"\'' else l.group(1).strip()
    return t, fr[m.end():]


def compte(corps):
    _, _, reste = corps.partition('\n+++\n')
    parties = chapitres = 0; code = False
    for ligne in reste.split('\n'):
        if re.match(r'^\s*(```|~~~)', ligne): code = not code
        if code: continue
        if re.match(r'^# (?!#)', ligne): parties += 1
        elif re.match(r'^## (?!#)', ligne) and parties: chapitres += 1
    return parties, chapitres


def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    source = pathlib.Path(sys.argv[1]).expanduser().resolve()
    if not (source / 'courses').is_dir(): sys.exit(f'pas un dépôt de contenu : {source}')
    cours = []
    for d in sorted(p for p in (source / 'courses').iterdir() if p.is_dir()):
        if not (d / 'fr.md').is_file(): continue
        if not (d / 'course.yml').is_file(): sys.exit(f'{d.name} : course.yml absent (il faut le dépôt complet, pas donnees/contenu/)')
        conf = yaml.safe_load((d / 'course.yml').read_text()) or {}
        t, corps = tete((d / 'fr.md').read_text())
        if not t.get('name') or not t.get('goal'): sys.exit(f'{d.name} : name ou goal absent du fr.md')
        parties, chapitres = compte(corps)
        cours.append({'code': re.sub(r'([a-z]+)(\d+)', lambda m: m.group(1).upper() + ' ' + m.group(2), d.name), 'slug': d.name,
                      'titre': str(t['name']).strip(), 'but': str(t['goal']).strip(), 'theme': conf.get('topic'),
                      'sous': conf.get('subtopic'), 'type': conf.get('type'), 'niveau': conf.get('level'),
                      'heures': conf.get('hours'), 'parties': parties, 'chapitres': chapitres})
    commit = subprocess.run(['git', '-C', str(source), 'rev-parse', '--short=10', 'HEAD'], capture_output=True, text=True).stdout.strip() or '?'
    ancien = json.loads(DEST.read_text())
    avant = {x['slug'] for x in ancien['cours']}
    neuf = {**ancien, 'source': f'bitcoin-educational-content, {commit}', 'cours': cours}
    DEST.write_text(json.dumps(neuf, ensure_ascii=False, indent=1))
    apres = {x['slug'] for x in cours}
    print(f'{DEST.relative_to(DEST.parents[2])} : {len(cours)} cours ({commit})'
          + (f', ajoutés : {", ".join(sorted(apres - avant))}' if apres - avant else '')
          + (f', retirés : {", ".join(sorted(avant - apres))}' if avant - apres else ''))


if __name__ == '__main__':
    main()
