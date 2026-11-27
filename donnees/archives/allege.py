"""Allège les images rapatriées (src/static/img/archives) : largeur max 1600 px, PNG en palette (pngquant), JPEG qualité 82.
Le nom du fichier ne change pas. Un fichier déjà léger (< 300 Ko) n'est pas touché."""
import pathlib, subprocess, sys
from PIL import Image
IMG = pathlib.Path(__file__).resolve().parents[2] / 'src' / 'static' / 'img' / 'archives'
MAXI, SEUIL = 1600, 300_000
avant = apres = 0
for f in sorted(IMG.rglob('*')):
    if not f.is_file() or f.suffix.lower() not in ('.png', '.jpg', '.jpeg', '.webp'): continue
    t = f.stat().st_size; avant += t
    if t >= SEUIL:
        try:
            im = Image.open(f); im.load()
            if getattr(im, 'n_frames', 1) == 1:
                if im.width > MAXI: im = im.resize((MAXI, round(im.height * MAXI / im.width)), Image.LANCZOS)
                tmp = f.with_name(f.name + '.tmp')
                ext = f.suffix.lower()
                if ext == '.png':
                    im.save(tmp, 'PNG', optimize=True)
                    subprocess.run(['pngquant', '--force', '--skip-if-larger', '--quality', '70-92', '--output', str(tmp), str(tmp)], check=False)
                elif ext == '.webp': im.save(tmp, 'WEBP', quality=82)
                else: im.convert('RGB').save(tmp, 'JPEG', quality=82, optimize=True, progressive=True)
                if tmp.stat().st_size < t: tmp.replace(f)
                else: tmp.unlink()
        except Exception as x:
            print('  pas touché', f, x, file=sys.stderr)
    apres += f.stat().st_size
print(f'{avant/1e6:.1f} Mo -> {apres/1e6:.1f} Mo')
