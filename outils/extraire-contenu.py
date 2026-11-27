#!/usr/bin/env python3
"""Extrait du dépôt de contenu Plan ₿ Network (bitcoin-educational-content, ~23 Go) les SEULS fichiers que le build lit,
dans donnees/contenu/, et note le commit source dans donnees/contenu/SOURCE.txt. Le build n'a ensuite plus besoin du dépôt.

Comment : on lance le build sur le dépôt complet (DB_CONTENU), dans une sortie et un cache d'images temporaires (cache
froid : chaque image source est vraiment ouverte), en notant chaque fichier ouvert sous le dépôt. On recopie ces fichiers.
Un dossier que le build ne fait que compter (ressources, cours sans fr.md) est recréé vide, avec un fichier `.garde`.

Usage : python3 outils/extraire-contenu.py <dépôt de contenu>      (ou : make contenu SOURCE=<dépôt de contenu>)
Puis : make build (qui lit donnees/contenu/) ; comparer la sortie avant de commiter.
"""
import datetime, os, pathlib, runpy, shutil, subprocess, sys, tempfile

DEPOT = pathlib.Path(__file__).resolve().parents[1]
DEST = DEPOT / 'donnees' / 'contenu'
BUILD = DEPOT / 'src' / 'build' / 'build.py'


def trace(source):
    """Lance le build (dans ce processus) et rend (fichiers ouverts, dossiers listés) sous `source`."""
    ouverts, listes = set(), set()
    prefixe = str(source) + os.sep
    def hook(ev, args):
        if ev == 'open' and args and isinstance(args[0], (str, bytes, os.PathLike)):
            p = os.fsdecode(args[0])
            if p.startswith(prefixe): ouverts.add(p)
        elif ev in ('os.scandir', 'os.listdir') and args and isinstance(args[0], (str, bytes, os.PathLike)):
            p = os.fsdecode(args[0])
            if p.startswith(prefixe) or p == str(source): listes.add(p)
    with tempfile.TemporaryDirectory() as tmp:
        os.environ.update(DB_CONTENU=str(source), DB_DIST=str(pathlib.Path(tmp) / 'dist'), DB_CACHE=str(pathlib.Path(tmp) / 'cache'))
        sys.addaudithook(hook)
        argv = sys.argv
        sys.argv = [str(BUILD)]
        try:
            runpy.run_path(str(BUILD), run_name='__main__')
        finally:
            sys.argv = argv
    return ouverts, listes


def main():
    if len(sys.argv) != 2: sys.exit(__doc__)
    source = pathlib.Path(sys.argv[1]).expanduser().resolve()
    if not (source / 'courses').is_dir(): sys.exit(f'pas un dépôt de contenu : {source}')
    sortie = sys.stdout
    sys.stdout = open(os.devnull, 'w')  # la liste des pages du build
    try:
        ouverts, listes = trace(source)
    finally:
        sys.stdout.close(); sys.stdout = sortie
    fichiers = sorted(pathlib.Path(p) for p in ouverts if pathlib.Path(p).is_file())
    if DEST.exists(): shutil.rmtree(DEST)
    DEST.mkdir(parents=True)
    taille = 0
    for f in fichiers:
        cible = DEST / f.relative_to(source)
        cible.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(f, cible)
        taille += f.stat().st_size
    # dossiers vus seulement comme entrées d'un dossier listé (comptés, jamais ouverts) : recréés vides
    gardes = 0
    for l in sorted(listes):
        for c in pathlib.Path(l).iterdir():
            if c.is_dir() and str(c) not in listes:
                cible = DEST / c.relative_to(source)
                if not cible.exists():
                    cible.mkdir(parents=True); (cible / '.garde').write_text(''); gardes += 1
    git = lambda *a: subprocess.run(['git', '-C', str(source), *a], capture_output=True, text=True).stdout.strip()
    sale = git('status', '--porcelain', '--untracked-files=no')
    (DEST / 'SOURCE.txt').write_text(
        'Extrait de https://github.com/PlanB-Network/bitcoin-educational-content (CC BY-SA 4.0) : les seuls fichiers lus par le build.\n'
        'Ne pas éditer : relancer outils/extraire-contenu.py <dépôt de contenu>.\n'
        f'commit: {git("rev-parse", "HEAD") or "?"}{" (avec des modifications locales)" if sale else ""}\n'
        f'branche: {git("rev-parse", "--abbrev-ref", "HEAD") or "?"}\n'
        f'extrait le: {datetime.date.today().isoformat()}\n'
        f'fichiers: {len(fichiers)} ({taille / 1e6:.1f} Mo), dossiers seulement comptés: {gardes}\n')
    print(f'donnees/contenu : {len(fichiers)} fichiers, {taille / 1e6:.1f} Mo, {gardes} dossiers comptés (.garde)')


if __name__ == '__main__':
    main()
