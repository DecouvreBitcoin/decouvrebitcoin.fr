#!/usr/bin/env python3
"""Recopie la table des liens Plan ₿ Academy (en français) dans donnees/liens-pba-fr.yml, filtrée.

La table source est tenue hors de ce dépôt (régénérée depuis l'API publique de planb.academy). On n'en garde QUE ce que le
build lit, et qui est public : pour chaque cours son code, son titre et son URL ; pour chaque tuto sa clé, son titre, son
niveau et son URL. Tout le reste (notes, prix, en-tête de suivi) reste dehors.
Usage : python3 outils/sync-liens-pba.py <chemin de la table source>
"""
import pathlib, re, sys

DEST = pathlib.Path(__file__).resolve().parents[1] / 'donnees' / 'liens-pba-fr.yml'
# les mêmes motifs que src/build/build.py (lire_pba) : on recopie exactement les entrées que le build trouve
COURS = re.compile(r'- code: (\S+)\n  title: (.*)\n  url: (\S+)')
TUTOS = re.compile(r'- key: (\S+)\n  title: (.*)\n(?:  level: (.*)\n)?  url: (\S+)')

def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    t = pathlib.Path(sys.argv[1]).read_text()
    out = ['# Liens Plan ₿ Academy en français : copie filtrée (codes, titres, niveaux, URL publiques).',
           '# Ne pas éditer ici : relancer outils/sync-liens-pba.py <table source>.', 'courses:']
    for m in COURS.finditer(t):
        out += [f'- code: {m.group(1)}', f'  title: {m.group(2).strip()}', f'  url: {m.group(3)}']
    out.append('tutorials:')
    for m in TUTOS.finditer(t):
        out += [f'- key: {m.group(1)}', f'  title: {m.group(2).strip()}'] + ([f'  level: {m.group(3).strip()}'] if m.group(3) is not None else []) + [f'  url: {m.group(4)}']
    for l in out:
        if l.startswith('  url: ') and not l.startswith('  url: https://planb.academy/'): sys.exit(f'URL inattendue : {l}')
    DEST.write_text('\n'.join(out) + '\n')
    print(f'{DEST.relative_to(DEST.parents[1])} : {sum(1 for _ in COURS.finditer(t))} cours, {sum(1 for _ in TUTOS.finditer(t))} tutos')

if __name__ == '__main__':
    main()
