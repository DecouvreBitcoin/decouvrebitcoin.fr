# COPIE de boite-a-outils/illustrations/pictos.py (la source unique des pictos, aussi pour le Figma).
# Ne pas éditer ici : modifier la source, puis relancer outils/sync-pictos.sh.
"""Pictos et illustrations : UNE source pour le site, le Figma, les vidéos et les livres (Rogzy 24/11).

Vit dans ~/boite-a-outils/illustrations (Rogzy 24/11) ; le site DB l'importe (site-db proto/_build/build.py).
- PICTOS : chaque picto est un SVG autonome (origine 0,0, sa propre taille). `python3 pictos.py <dossier>` les écrit dans
  <dossier>/img/pictos/<nom>.svg (par défaut ./sortie) et écrit pictos-figma.json (à côté de ce fichier) (pictos + illustrations) que Yumi pousse dans le Figma
  (page « 🎨 Pictos & illustrations », un composant par picto : le modifier là-bas le modifie partout dans le fichier).
- ILLUS : une illustration = des pictos posés à des coordonnées + quelques traits (flèches, courbes) + des étiquettes.
  `illus(nom)` rend le SVG en ligne pour les pages (balise @ILLUS:nom@ dans les pages, voir build.py).
Couleurs = les jetons du site (01-jetons.css). Un picto se dessine pour un fond clair ; sur fond sombre, ses aplats papier
restent visibles.
"""
import json, html, os

ENCRE, ORANGE, CREME, PAPIER, TRAIT, GRIS, GRIS_CLAIR, ORANGE_TEXTE, ECRAN = (
    '#16120d', '#f7931a', '#f6efe2', '#fffaf1', '#d9ccb6', '#6f655a', '#b8ab97', '#b85a00', '#2a241d')
T = 'stroke="%s" stroke-width="2.5" stroke-linejoin="round"' % ENCRE


def _btc(x, y):  # le B de la pièce
    return (f'<path d="M{x-4} {y-7} V{y+7} M{x-4} {y-7} H{x+2} Q{x+6} {y-7} {x+6} {y-3} Q{x+6} {y} {x+1} {y} H{x-4} '
            f'M{x+1} {y} Q{x+7} {y} {x+7} {y+3.5} Q{x+7} {y+7} {x+2} {y+7} H{x-4}" fill="none" stroke="{ENCRE}" stroke-width="2"/>')


def _personne(fond):
    return (f'<circle cx="26" cy="15" r="13" fill="{fond}" {T}/>'
            f'<path d="M2 72 Q2 40 26 40 Q50 40 50 72 Z" fill="{fond}" {T}/>')


def _cle(c):
    return (f'<circle cx="10" cy="10" r="7.5" fill="none" stroke="{c}" stroke-width="3"/>'
            f'<path d="M17.5 10 H37 M31 10 V17 M37 10 V16" fill="none" stroke="{c}" stroke-width="3" stroke-linecap="round"/>')


def _coffre(n, ouvertes=()):
    s = (f'<rect x="2" y="2" width="110" height="110" rx="8" fill="{ORANGE}" {T}/>'
         f'<rect x="12" y="12" width="90" height="90" rx="4" fill="none" stroke="{ENCRE}" stroke-width="2"/>'
         f'<rect x="14" y="112" width="14" height="8" fill="{ENCRE}"/><rect x="86" y="112" width="14" height="8" fill="{ENCRE}"/>')
    ys = {1: [57], 2: [40, 74], 3: [32, 57, 82]}[n]
    for i, y in enumerate(ys):
        r = 16 if n == 1 else 9
        s += f'<circle cx="57" cy="{y}" r="{r}" fill="{PAPIER if i in ouvertes else ENCRE}" stroke="{ENCRE}" stroke-width="2"/>'
        if n == 1:
            s += f'<path d="M57 {y-10} V{y+10} M47 {y} H67" stroke="{PAPIER}" stroke-width="2.5"/>'
    return s


def _feuille():
    s = f'<g transform="rotate(-4 48 62)"><rect x="8" y="7" width="80" height="110" fill="{PAPIER}" {T}/>'
    for i in range(6):
        s += f'<path d="M20 {25+i*15} q5 -5 10 0 t10 0 t10 0 t10 0 t10 0" fill="none" stroke="{ENCRE}" stroke-width="1.8" stroke-linecap="round"/>'
    return s + '</g>'


def _feuille12():
    s = f'<g transform="rotate(-3 90 125)"><rect x="6" y="6" width="168" height="240" fill="{PAPIER}" {T}/>'
    for i in range(12):
        x, y = 24 + (i // 6) * 72, 40 + (i % 6) * 34
        s += (f'<circle cx="{x}" cy="{y}" r="2.5" fill="{ORANGE}"/>'
              f'<path d="M{x+8} {y} q6 -6 12 0 t12 0 t12 0 t10 0" fill="none" stroke="{ENCRE}" stroke-width="2" stroke-linecap="round"/>')
    s += '</g>'
    s += (f'<g transform="rotate(35 150 236)"><rect x="120" y="228" width="78" height="10" fill="{ORANGE}" stroke="{ENCRE}" stroke-width="2"/>'
          f'<path d="M198 228 L212 233 L198 238 Z" fill="{ENCRE}"/></g>')
    return s


PICTOS = {  # nom : (largeur, hauteur, contenu SVG)
    'personne': (52, 74, _personne(PAPIER)),
    'personne-orange': (52, 74, _personne(ORANGE)),
    'buste': (84, 104, f'<circle cx="42" cy="32" r="30" fill="{PAPIER}" {T}/><path d="M2 102 Q2 66 42 66 Q82 66 82 102" fill="{PAPIER}" {T}/>'),
    'bulle-secret': (100, 62, f'<path d="M14 36 Q4 4 50 4 Q96 4 96 28 Q96 52 52 50 L40 60 L42 48 Q18 46 14 36 Z" fill="{ORANGE}" {T}/>'
                     + ''.join(f'<circle cx="{32+i*12}" cy="27" r="3.5" fill="{ENCRE}"/>' for i in range(5))),
    'banque': (96, 76, f'<path d="M4 24 L48 2 L92 24 Z" fill="{TRAIT}" {T}/>'
               + ''.join(f'<rect x="{x}" y="30" width="7" height="34" fill="{PAPIER}" stroke="{ENCRE}" stroke-width="2"/>' for x in (18, 36, 54, 72))
               + f'<rect x="2" y="64" width="92" height="8" fill="{TRAIT}" {T}/>'),
    'plateforme': (184, 180, f'<rect x="12" y="50" width="160" height="128" fill="{TRAIT}" {T}/><path d="M2 52 L92 2 L182 52 Z" fill="{PAPIER}" {T}/>'),
    'piece': (40, 40, f'<circle cx="20" cy="20" r="17" fill="{ORANGE}" {T}/>' + _btc(20, 20)),
    'cle': (40, 20, _cle(ENCRE)),
    'cle-orange': (40, 20, _cle(ORANGE)),
    'coffre': (114, 122, _coffre(1)),
    'coffre-2': (114, 122, _coffre(2)),
    'coffre-3': (114, 122, _coffre(3, (0, 1))),
    'feuille': (96, 124, _feuille()),
    'feuille-12-mots': (216, 256, _feuille12()),
    'appareil': (66, 100, f'<rect x="2" y="2" width="62" height="96" rx="14" fill="{ORANGE}" {T}/><rect x="12" y="14" width="42" height="28" rx="3" fill="{ENCRE}"/>'
                 f'<rect x="18" y="22" width="20" height="4" fill="{CREME}"/><rect x="18" y="31" width="28" height="4" fill="{GRIS}"/>'
                 f'<circle cx="22" cy="72" r="7" fill="{ENCRE}"/><circle cx="44" cy="72" r="7" fill="{ENCRE}"/>'),
    'telephone': (78, 144, f'<rect x="2" y="2" width="74" height="140" rx="12" fill="{PAPIER}" {T}/><rect x="12" y="18" width="54" height="100" rx="3" fill="{ENCRE}"/>'
                  f'<circle cx="39" cy="52" r="13" fill="{ORANGE}" stroke="{ENCRE}" stroke-width="2"/>' + _btc(39, 52)
                  + f'<rect x="20" y="76" width="38" height="5" rx="2" fill="{GRIS_CLAIR}"/><rect x="20" y="88" width="26" height="5" rx="2" fill="{GRIS}"/><rect x="30" y="128" width="18" height="4" rx="2" fill="{ENCRE}"/>'),
    'ordinateur': (194, 116, f'<rect x="28" y="2" width="138" height="90" rx="6" fill="{PAPIER}" {T}/><rect x="38" y="12" width="118" height="70" fill="{ENCRE}"/>'
                   f'<rect x="46" y="22" width="60" height="5" fill="{GRIS_CLAIR}"/><rect x="46" y="36" width="90" height="4" fill="{GRIS}"/><rect x="46" y="46" width="80" height="4" fill="{GRIS}"/>'
                   f'<rect x="46" y="58" width="40" height="12" fill="{ORANGE}"/><path d="M14 94 H180 L192 112 H2 Z" fill="{PAPIER}" {T}/>'),
    'maison': (64, 70, f'<path d="M2 28 L32 2 L62 28 V68 H2 Z" fill="{PAPIER}" {T}/>'),
    'interdit': (56, 56, f'<circle cx="28" cy="28" r="26" fill="none" {T}/><line x1="10" y1="46" x2="46" y2="10" stroke="{ORANGE}" stroke-width="3.5" stroke-linecap="round"/>'),
    'bloque': (26, 26, f'<circle cx="13" cy="13" r="11" fill="{PAPIER}" stroke="{ORANGE}" stroke-width="2.5"/><line x1="5" y1="21" x2="21" y2="5" stroke="{ORANGE}" stroke-width="2.5"/>'),
    'photo': (30, 26, f'<rect x="2" y="6" width="26" height="18" rx="3" fill="none" stroke="{ENCRE}" stroke-width="2.2"/><circle cx="15" cy="15" r="5" fill="none" stroke="{ENCRE}" stroke-width="2.2"/><rect x="10" y="2" width="10" height="4" fill="{ENCRE}"/>'),
    'nuage': (34, 24, f'<path d="M4 21 a7 7 0 0 1 2 -13 a9 9 0 0 1 17 -3 a7 7 0 0 1 9 9 a6 6 0 0 1 -2 7 Z" fill="none" stroke="{ENCRE}" stroke-width="2.2" stroke-linejoin="round"/>'),
    'silhouette': (26, 26, f'<circle cx="13" cy="8" r="6" fill="none" stroke="{ENCRE}" stroke-width="2.2"/><path d="M2 25 q0 -11 11 -11 q11 0 11 11" fill="none" stroke="{ENCRE}" stroke-width="2.2"/>'),
    'flamme': (24, 28, f'<path d="M12 2 C22 12 22 20 12 26 C2 20 4 12 10 10 C10 14 14 16 12 2 Z" fill="{ORANGE}"/>'),
    'flocon': (26, 26, ''.join(f'<line x1="{13-11*c:.1f}" y1="{13-11*s:.1f}" x2="{13+11*c:.1f}" y2="{13+11*s:.1f}" stroke="{CREME}" stroke-width="2.5" stroke-linecap="round"/>'
                                for c, s in ((1, 0), (.5, .866), (-.5, .866)))),
    'eclair': (22, 50, f'<path d="M18 2 L4 24 H16 L4 48" fill="none" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'),
    'wifi': (26, 20, f'<path d="M3 9 q10 -10 20 0 M8 14 q5 -5 10 0" fill="none" stroke="{ORANGE}" stroke-width="2.2" stroke-linecap="round"/><circle cx="13" cy="18" r="1.8" fill="{ORANGE}"/>'),
    'sans-wifi': (26, 24, f'<path d="M3 11 q10 -10 20 0 M8 16 q5 -5 10 0" fill="none" stroke="{GRIS_CLAIR}" stroke-width="2.2" stroke-linecap="round"/><line x1="3" y1="22" x2="23" y2="2" stroke="{ORANGE}" stroke-width="2.5" stroke-linecap="round"/>'),
    'billet': (66, 42, f'<rect x="2" y="2" width="62" height="38" rx="3" fill="{TRAIT}" {T}/><circle cx="33" cy="21" r="11" fill="{PAPIER}" stroke="{ENCRE}" stroke-width="2"/>'
               f'<path d="M38 15 A7 7 0 1 0 38 27 M27 19.5 H35 M27 23 H35" fill="none" stroke="{ENCRE}" stroke-width="2" stroke-linecap="round"/>'),
    'carte-id': (66, 46, f'<rect x="2" y="2" width="62" height="42" rx="6" fill="{PAPIER}" {T}/><circle cx="20" cy="18" r="6" fill="none" stroke="{ENCRE}" stroke-width="2"/>'
                 f'<path d="M10 36 q0 -10 10 -10 q10 0 10 10" fill="none" stroke="{ENCRE}" stroke-width="2"/><rect x="36" y="14" width="20" height="4" fill="{GRIS}"/><rect x="36" y="24" width="16" height="4" fill="{GRIS}"/>'),
    'valide': (26, 26, f'<circle cx="13" cy="13" r="11" fill="{ORANGE}" stroke="{ENCRE}" stroke-width="2"/><path d="M8 13 L12 17 L19 9" fill="none" stroke="{ENCRE}" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'),
    'question': (26, 26, f'<circle cx="13" cy="13" r="11" fill="{PAPIER}" stroke="{ORANGE}" stroke-width="2.5"/><path d="M9.5 10 q0 -4 3.5 -4 q3.5 0 3.5 3.5 q0 2.5 -3.5 3.5 v2" fill="none" stroke="{ENCRE}" stroke-width="2.2" stroke-linecap="round"/><circle cx="13" cy="19" r="1.4" fill="{ENCRE}"/>'),
    'certificat': (76, 96, f'<rect x="2" y="2" width="72" height="92" fill="{PAPIER}" {T}/><rect x="12" y="14" width="52" height="5" fill="{ENCRE}"/><rect x="12" y="26" width="44" height="3" fill="{GRIS}"/>'
                   f'<rect x="12" y="34" width="48" height="3" fill="{GRIS}"/><rect x="12" y="42" width="36" height="3" fill="{GRIS}"/><path d="M44 66 l-6 22 l8 -5 l4 8 l2 -22" fill="{ORANGE}" stroke="{ENCRE}" stroke-width="1.8" stroke-linejoin="round"/>'
                   f'<circle cx="50" cy="66" r="11" fill="{ORANGE}" stroke="{ENCRE}" stroke-width="2"/>'),
    'noeud': (98, 66, f'<rect x="2" y="2" width="94" height="62" rx="8" fill="{PAPIER}" {T}/><circle cx="18" cy="18" r="4" fill="{ORANGE}"/><circle cx="32" cy="18" r="4" fill="{ORANGE}"/>'
              + ''.join(f'<rect x="{x}" y="38" width="4" height="16" fill="{GRIS}"/>' for x in (56, 64, 72, 80))),
    'noeud-mini': (44, 30, f'<rect x="2" y="2" width="40" height="26" rx="5" fill="{PAPIER}" stroke="{ENCRE}" stroke-width="2"/><circle cx="11" cy="11" r="2.5" fill="{ORANGE}"/>'),
    'asic': (112, 82, f'<rect x="2" y="2" width="108" height="78" rx="6" fill="{TRAIT}" {T}/><circle cx="56" cy="41" r="28" fill="{PAPIER}" stroke="{ENCRE}" stroke-width="2.5"/>'
             + ''.join(f'<path d="M56 41 q{dx} {dy} {ex} {ey}" fill="none" stroke="{ENCRE}" stroke-width="2.5" stroke-linecap="round"/>' for dx, dy, ex, ey in ((10, -18, 0, -24), (18, 10, 24, 0), (-10, 18, 0, 24), (-18, -10, -24, 0)))
             + f'<circle cx="56" cy="41" r="5" fill="{ORANGE}" stroke="{ENCRE}" stroke-width="2"/>'),
    'bloc': (58, 58, f'<path d="M29 2 L55 15 L29 28 L3 15 Z" fill="{ORANGE}" {T}/><path d="M3 15 V43 L29 56 V28 Z" fill="{TRAIT}" {T}/><path d="M55 15 V43 L29 56 V28 Z" fill="{PAPIER}" {T}/>'),
    'bloc-prochain': (58, 58, f'<path d="M29 2 L55 15 L29 28 L3 15 Z M3 15 V43 L29 56 V28 M55 15 V43 L29 56" fill="none" stroke="{ORANGE}" stroke-width="2.5" stroke-dasharray="5 4" stroke-linejoin="round"/>'),
    'boutique': (152, 132, f'<rect x="10" y="40" width="132" height="90" fill="{PAPIER}" {T}/>'
                 + ''.join(f'<path d="M{2+i*37} 40 L{8+i*37} 8 H{45+i*37} L{39+i*37} 40 Z" fill="{ORANGE if i % 2 == 0 else PAPIER}" {T}/>' for i in range(4))
                 + f'<rect x="24" y="64" width="34" height="66" fill="{TRAIT}" {T}/><rect x="72" y="62" width="56" height="38" fill="{TRAIT}" {T}/>'),
    'qr': (62, 62, f'<rect x="2" y="2" width="58" height="58" rx="4" fill="{PAPIER}" {T}/>'
           + ''.join(f'<rect x="{x}" y="{y}" width="14" height="14" fill="none" stroke="{ENCRE}" stroke-width="3"/><rect x="{x+5}" y="{y+5}" width="4" height="4" fill="{ENCRE}"/>' for x, y in ((10, 10), (38, 10), (10, 38)))
           + ''.join(f'<rect x="{x}" y="{y}" width="5" height="5" fill="{ENCRE}"/>' for x, y in ((38, 38), (46, 44), (40, 50), (50, 38), (30, 30), (28, 14)))),
    'plus': (22, 22, f'<path d="M2 11 H20 M11 2 V20" stroke="{ENCRE}" stroke-width="3" stroke-linecap="round"/>'),
}

# ---- illustrations : (type, ...) ----
#  ('p', picto, x, y[, échelle])            un picto (l'échelle sert aux versions mobiles)
#  ('f', x1, y, x2, style, couleur)         une flèche horizontale ; style 'pointilles' | 'pleine'
#  ('c', d, couleur)                        une courbe en pointillés (chemin SVG)
#  ('r', d, couleur)                        un trait plein (chemin SVG) : liens d'un réseau, maillons d'une chaîne
#  ('v', x, y1, y2, style, couleur)         une flèche verticale (pointe en y2)
#  ('l', x1, y1, x2, y2)                    un trait de séparation en pointillés
#  ('j', x, y, l)                           la jauge chaud → froid
#  ('b', x, y, l, h, texte)                 une pastille sombre (texte orange)
#  ('t', texte, cx, y, style, couleur)      une étiquette centrée ; style 'nom' (Archivo gras) | 'mono' ; ('t', …, 'g') = alignée à gauche
ILLUS = {
    'banque-ou-bitcoin': (502, 270, [
        ('t', 'Avec une banque', 0, 0, 'mono', GRIS, 'g'),
        ('p', 'personne', 14, 31), ('f', 74, 72, 126, 'pointilles', GRIS), ('p', 'banque', 132, 30),
        ('f', 234, 72, 270, 'pointilles', GRIS), ('p', 'bloque', 239, 36), ('p', 'banque', 276, 30),
        ('f', 378, 72, 430, 'pointilles', GRIS), ('p', 'personne', 436, 31),
        ('t', 'Ta banque', 180, 114, 'nom', ENCRE), ('t', 'Peut bloquer', 252, 18, 'mono', ORANGE_TEXTE), ('t', 'Sa banque', 324, 114, 'nom', ENCRE),
        ('l', 0, 146, 502, 146),
        ('t', 'Avec Bitcoin', 0, 164, 'mono', ORANGE_TEXTE, 'g'),
        ('p', 'personne', 14, 186), ('f', 78, 223, 428, 'pleine', ORANGE), ('p', 'personne-orange', 436, 186),
        ('t', "D'une personne à l'autre", 251, 238, 'mono', GRIS),
    ]),
    'trois-portefeuilles': (502, 300, [
        ('p', 'telephone', 40, 24), ('p', 'wifi', 128, 30), ('p', 'ordinateur', 158, 52), ('p', 'appareil', 400, 52), ('p', 'sans-wifi', 470, 28),
        ('t', 'Appli', 79, 184, 'nom', CREME), ('t', 'Phoenix, Aqua', 79, 204, 'mono', GRIS_CLAIR),
        ('t', 'Ordinateur', 255, 184, 'nom', CREME), ('t', 'Sparrow, Liana', 255, 204, 'mono', GRIS_CLAIR),
        ('t', 'Appareil dédié', 433, 184, 'nom', CREME), ('t', 'BitBox02, COLDCARD', 433, 204, 'mono', GRIS_CLAIR),
        ('p', 'flamme', 4, 247), ('j', 36, 258, 430), ('p', 'flocon', 474, 248),
        ('t', 'Connecté · pour payer', 36, 278, 'mono', ORANGE, 'g'), ('t', 'Hors ligne · pour garder', 316, 278, 'mono', CREME, 'g'),
    ]),
    'douze-mots': (502, 330, [
        ('p', 'appareil', 14, 80), ('f', 92, 128, 158, 'pointilles', ENCRE), ('p', 'feuille-12-mots', 170, 20),
        ('p', 'photo', 427, 59), ('p', 'interdit', 414, 44), ('p', 'nuage', 425, 150), ('p', 'interdit', 414, 134),
        ('p', 'silhouette', 429, 239), ('p', 'interdit', 414, 224),
        ('t', 'Une seule fois', 47, 190, 'mono', GRIS), ('t', 'Tes 12 mots, à la main', 262, 290, 'nom', ENCRE),
        ('t', 'Photo', 442, 104, 'mono', GRIS), ('t', 'En ligne', 442, 194, 'mono', GRIS), ('t', 'Personne', 442, 284, 'mono', GRIS),
    ]),
    'trois-facons-acheter': (502, 240, [
        ('p', 'personne', 30, 48), ('p', 'personne-orange', 86, 48), ('p', 'piece', 64, 6),
        ('p', 'banque', 203, 40), ('p', 'carte-id', 218, 128), ('p', 'valide', 272, 120),
        ('p', 'banque', 370, 40), ('p', 'question', 446, 30),
        ('t', 'Entre personnes', 84, 188, 'nom', ENCRE), ('t', 'Peach, Bisq', 84, 208, 'mono', GRIS),
        ('t', 'Plateforme régulée', 251, 188, 'nom', ENCRE), ('t', 'identité vérifiée', 251, 208, 'mono', GRIS),
        ('t', 'Non régulée', 418, 188, 'nom', ENCRE), ('t', 'plus de risques', 418, 208, 'mono', ORANGE_TEXTE),
    ]),
    'quatre-etapes': (502, 214, [
        ('c', 'M4 14 H362 V162 H4 Z', GRIS), ('t', 'Sur la plateforme', 18, 24, 'mono', GRIS_CLAIR, 'g'),
        ('p', 'carte-id', 29, 56), ('f', 104, 79, 144, 'pointilles', CREME), ('p', 'billet', 153, 58), ('f', 228, 79, 268, 'pointilles', CREME),
        ('p', 'piece', 280, 59), ('f', 328, 79, 404, 'pleine', ORANGE), ('p', 'appareil', 414, 4), ('p', 'piece', 456, 0),
        ('t', '1 · Un compte', 62, 118, 'nom', CREME), ('t', 'vérifié ou non', 62, 138, 'mono', GRIS_CLAIR),
        ('t', '2 · Envoyer des €', 186, 118, 'nom', CREME), ('t', 'virement', 186, 138, 'mono', GRIS_CLAIR),
        ('t', '3 · Acheter', 300, 118, 'nom', CREME), ('t', 'prix du jour', 300, 138, 'mono', GRIS_CLAIR),
        ('t', '4 · Retirer', 447, 118, 'nom', ORANGE), ('t', 'chez toi', 447, 138, 'mono', ORANGE),
        ('t', 'La 4e étape est celle qui compte', 251, 192, 'mono', ORANGE),
    ]),
    'gagner': (502, 220, [
        ('p', 'personne-orange', 40, 52), ('p', 'boutique', 330, 14),
        ('f', 112, 74, 318, 'pointilles', ENCRE), ('f', 318, 132, 112, 'pleine', ORANGE),
        ('p', 'piece', 176, 112), ('p', 'piece', 220, 112),
        ('t', 'Ton travail, tes services', 215, 50, 'mono', GRIS), ('t', 'Payé en bitcoin', 215, 160, 'mono', ORANGE_TEXTE),
        ('t', 'Toi', 66, 136, 'nom', ENCRE), ('t', 'Un client, un employeur', 406, 154, 'nom', ENCRE),
        ('t', 'Sans passer par un achat', 251, 198, 'mono', GRIS),
    ]),
    'vrai-ou-faux': (502, 196, [
        ('p', 'appareil', 52, 28), ('p', 'piece', 100, 14), ('p', 'cle-orange', 128, 72),
        ('l', 236, 10, 236, 186),
        ('p', 'certificat', 270, 22), ('p', 'question', 334, 12), ('f', 356, 76, 396, 'pointilles', GRIS_CLAIR),
        ('p', 'piece', 430, 4), ('p', 'banque', 402, 42),
        ('t', 'Du vrai bitcoin', 110, 150, 'nom', CREME), ('t', 'tu as les clés', 110, 170, 'mono', ORANGE),
        ('t', 'Un papier', 308, 150, 'nom', CREME), ('t', 'ETF, contrats', 308, 170, 'mono', GRIS_CLAIR),
        ('t', 'Leurs bitcoins', 450, 150, 'nom', CREME), ('t', 'pas tes clés', 450, 170, 'mono', ORANGE),
    ]),
    'ton-noeud': (502, 260, [
        ('c', 'M32 39 L140 23 M32 39 L112 111 M140 23 L112 111 M140 23 L322 19 M322 19 L452 45 M322 19 L392 115 M452 45 L392 115'
              ' M452 45 L470 165 M392 115 L470 165 M470 165 L372 211 M392 115 L372 211 M372 211 L132 215 M132 215 L42 155'
              ' M42 155 L112 111 M42 155 L32 39 M132 215 L112 111', GRIS),
        ('r', 'M251 125 L112 111 M251 125 L322 19 M251 125 L392 115 M251 125 L132 215 M251 125 L372 211', ORANGE),
        ('p', 'noeud-mini', 10, 24), ('p', 'noeud-mini', 118, 8), ('p', 'noeud-mini', 300, 4), ('p', 'noeud-mini', 430, 30),
        ('p', 'noeud-mini', 20, 140), ('p', 'noeud-mini', 90, 96), ('p', 'noeud-mini', 370, 100), ('p', 'noeud-mini', 448, 150),
        ('p', 'noeud-mini', 110, 200), ('p', 'noeud-mini', 350, 196),
        ('p', 'noeud', 202, 92),
        ('t', 'Ton nœud', 251, 162, 'nom', ENCRE), ('t', 'vérifie chaque bloc', 251, 182, 'mono', GRIS),
        ('t', 'Pas de centre : chacun garde sa copie', 251, 244, 'mono', GRIS),
    ]),
    'minage': (502, 250, [
        ('t', 'La chaîne de blocs', 6, 0, 'mono', GRIS_CLAIR, 'g'),
        ('r', 'M64 59 H72 M130 59 H138 M196 59 H204', GRIS_CLAIR), ('c', 'M264 59 H288', ORANGE),
        ('p', 'bloc', 6, 30), ('p', 'bloc', 72, 30), ('p', 'bloc', 138, 30), ('p', 'bloc', 204, 30), ('p', 'bloc-prochain', 290, 30),
        ('t', 'Le prochain', 319, 8, 'mono', ORANGE),
        ('t', 'un bloc toutes les 10 min', 134, 100, 'mono', GRIS_CLAIR),
        ('v', 319, 138, 98, 'pleine', ORANGE), ('t', 'Tu es dessus', 384, 108, 'nom', ORANGE),
        ('p', 'asic', 263, 140), ('t', 'Ta machine', 200, 168, 'nom', CREME), ('t', 'cherche le bloc', 200, 188, 'mono', GRIS_CLAIR),
        ('p', 'piece', 398, 150), ('p', 'piece', 442, 160), ('p', 'piece', 412, 186),
        ('t', 'Trouvé : bitcoins neufs', 418, 234, 'mono', ORANGE),
    ]),
    'lightning': (502, 250, [
        ('t', 'Lightning · par-dessus', 0, 0, 'mono', ORANGE_TEXTE, 'g'),
        ('c', 'M172 72 V170 M330 72 V170', GRIS),
        ('f', 76, 57, 426, 'pleine', ORANGE),
        ('p', 'personne-orange', 20, 20), ('p', 'noeud-mini', 150, 42), ('p', 'noeud-mini', 308, 42), ('p', 'personne', 430, 20), ('p', 'eclair', 240, 0),
        ('t', 'Toi', 46, 100, 'nom', ENCRE), ('t', 'Lui', 456, 100, 'nom', ENCRE),
        ('t', 'en une seconde', 251, 82, 'mono', ORANGE_TEXTE), ('t', 'presque gratuit', 251, 98, 'mono', GRIS),
        ('l', 0, 130, 502, 130),
        ('t', 'Bitcoin · la base', 0, 142, 'mono', GRIS, 'g'),
        ('r', 'M88 189 H110 M168 189 H190 M248 189 H270 M328 189 H350 M408 189 H430', GRIS),
        ('p', 'bloc', 30, 160), ('p', 'bloc', 110, 160), ('p', 'bloc', 190, 160), ('p', 'bloc', 270, 160), ('p', 'bloc', 350, 160), ('p', 'bloc', 430, 160),
        ('t', 'un bloc toutes les 10 min', 251, 230, 'mono', GRIS),
    ]),
    'accepter': (502, 210, [
        ('p', 'personne', 26, 66), ('f', 92, 104, 188, 'pointilles', CREME), ('p', 'qr', 200, 72), ('f', 274, 104, 330, 'pointilles', CREME),
        ('p', 'boutique', 340, 40),
        ('t', 'Ton client', 52, 156, 'nom', CREME), ('t', 'scanne et paie', 231, 150, 'mono', GRIS_CLAIR), ('t', 'Ta boutique', 416, 180, 'nom', ORANGE),
    ]),
    'niveau-0': (640, 200, [
        ('p', 'personne', 34, 30), ('t', 'Toi', 60, 112, 'nom', ENCRE), ('f', 96, 90, 168, 'pointilles', ENCRE),
        ('p', 'plateforme', 172, 18), ('p', 'coffre', 207, 72), ('p', 'cle-orange', 244, 36),
        ('p', 'eclair', 372, 26), ('p', 'piece', 410, 70), ('p', 'piece', 456, 98), ('p', 'piece', 502, 60),
        ('t', 'Piratée ? Faillite ?', 470, 150, 'mono', ORANGE_TEXTE),
    ]),
    'niveau-1': (640, 200, [
        ('p', 'appareil', 40, 40), ('p', 'plus', 129, 79), ('p', 'feuille', 170, 28), ('f', 290, 90, 380, 'pointilles', ENCRE),
        ('p', 'coffre', 420, 26), ('p', 'piece', 512, 12),
        ('t', 'Ton portefeuille', 73, 150, 'nom', ENCRE), ('t', 'Tes 12 mots', 218, 160, 'nom', ENCRE), ('t', 'sur papier', 218, 178, 'mono', GRIS),
        ('t', 'Tes bitcoins', 477, 160, 'nom', ENCRE),
    ]),
    'niveau-2': (640, 200, [
        ('p', 'feuille', 30, 30), ('p', 'plus', 139, 79), ('p', 'buste', 196, 60), ('p', 'bulle-secret', 262, 4),
        ('f', 340, 110, 410, 'pointilles', ENCRE), ('p', 'coffre-2', 440, 40),
        ('t', 'Tes 12 mots', 78, 162, 'nom', ENCRE), ('t', 'Ta passphrase', 238, 170, 'nom', ENCRE), ('t', 'ailleurs, ou en tête', 238, 188, 'mono', GRIS),
        ('t', 'Tes bitcoins', 497, 172, 'nom', ENCRE),
    ]),
    'niveau-3': (640, 200, [
        ('t', 'Maison', 60, 8, 'nom', ENCRE), ('t', 'Coffre', 170, 8, 'nom', ENCRE), ('t', 'Un proche', 280, 8, 'nom', ENCRE),
        ('p', 'maison', 28, 34), ('p', 'cle-orange', 40, 74), ('p', 'maison', 138, 34), ('p', 'cle-orange', 150, 74),
        ('p', 'maison', 248, 34), ('p', 'cle-orange', 260, 74),
        ('c', 'M60 108 Q60 140 160 156 M170 108 Q170 130 190 140 M280 108 Q280 140 240 156', GRIS),
        ('b', 160, 140, 80, 34, '2 sur 3'), ('f', 250, 157, 410, 'pointilles', ENCRE), ('p', 'coffre-3', 440, 40),
        ('t', 'Tes bitcoins', 497, 172, 'nom', ENCRE),
    ]),
    # ---- Comprendre (24/11) ----
    'monnaie-plafond': (502, 244, [
        ('t', "Monnaie d'État", 0, 0, 'mono', GRIS, 'g'), ('t', 'Bitcoin', 272, 0, 'mono', ORANGE_TEXTE, 'g'),
        ('v', 226, 180, 52, 'pointilles', GRIS), ('l', 251, 20, 251, 236),
        ('r', 'M276 56 H500', ORANGE), ('t', '21 millions', 388, 36, 'mono', ORANGE_TEXTE),
        ('t', 'Toujours plus de billets', 110, 202, 'nom', ENCRE), ('t', 'chacun vaut un peu moins', 110, 224, 'mono', GRIS),
        ('t', 'Jamais plus de 21 millions', 388, 202, 'nom', ENCRE), ("t", "une règle écrite d'avance", 388, 224, 'mono', ORANGE_TEXTE),
    ] + [('p', 'billet', 10 + c * 52, 165 - i * 11, .6) for c, n in enumerate((2, 4, 7, 11)) for i in range(n)]
      + [('p', 'piece', 282 + c * 52, 162 - i * 9, .7) for c, n in enumerate((6, 9, 11, 12)) for i in range(n)]),
    'or-numerique': (502, 206, [
        ('p', 'piece', 20, 40, 2.4), ('f', 136, 88, 236, 'pleine', ORANGE), ('t', 'se découpe', 186, 62, 'mono', ORANGE_TEXTE),
        ('t', '1 bitcoin', 68, 162, 'nom', ENCRE), ("t", "rare, comme l'or", 68, 184, 'mono', GRIS),
        ('t', '100 000 000 sats', 362, 162, 'nom', ENCRE), ('t', 'tu en achètes un morceau', 362, 184, 'mono', GRIS),
    ] + [('p', 'piece', 262 + c * 30, 34 + r * 30, .5) for r in range(4) for c in range(7)]),
    'paiement-monde': (502, 190, [
        ('p', 'telephone', 30, 10, .8), ('p', 'telephone', 390, 10, .8),
        ('f', 108, 68, 380, 'pleine', ORANGE), ('p', 'eclair', 233, 6),
        ('t', 'quelques secondes', 244, 82, 'mono', ORANGE), ('t', 'frais minimes', 244, 100, 'mono', GRIS_CLAIR),
        ('t', 'Toi', 61, 136, 'nom', CREME), ('t', 'ici', 61, 158, 'mono', GRIS_CLAIR),
        ('t', 'Un ami', 421, 136, 'nom', CREME), ('t', 'dans un autre pays', 421, 158, 'mono', GRIS_CLAIR),
    ]),
}


# ---- versions mobiles (Rogzy 24/11 : « fais un effort sur le mobile ») ----
# Largeur 300 (affichée ~350 px : les étiquettes restent lisibles) ; pictos réduits par l'échelle, mise en page en hauteur.
ILLUS_M = {
    'banque-ou-bitcoin': (300, 228, [
        ('t', 'Avec une banque', 0, 0, 'mono', GRIS, 'g'),
        ('p', 'personne', 0, 24, .6), ('f', 36, 46, 62, 'pointilles', GRIS), ('p', 'banque', 66, 22, .6),
        ('p', 'bloque', 136, 33), ('p', 'banque', 170, 22, .6), ('f', 234, 46, 260, 'pointilles', GRIS), ('p', 'personne', 266, 24, .6),
        ('t', 'Ta banque', 95, 76, 'nom', ENCRE), ('t', 'Sa banque', 199, 76, 'nom', ENCRE), ('t', 'Peut bloquer', 149, 96, 'mono', ORANGE_TEXTE),
        ('l', 0, 122, 300, 122),
        ('t', 'Avec Bitcoin', 0, 136, 'mono', ORANGE_TEXTE, 'g'),
        ('p', 'personne', 0, 160, .6), ('f', 40, 182, 262, 'pleine', ORANGE), ('p', 'personne-orange', 266, 160, .6),
        ('t', "D'une personne à l'autre", 150, 212, 'mono', GRIS),
    ]),
    'trois-portefeuilles': (300, 214, [
        ('p', 'telephone', 32, 10, .45), ('p', 'wifi', 72, 4), ('p', 'ordinateur', 111, 29, .4), ('p', 'appareil', 230, 15, .6), ('p', 'sans-wifi', 274, 0),
        ('t', 'Appli', 50, 86, 'nom', CREME), ('t', 'Phoenix', 50, 106, 'mono', GRIS_CLAIR), ('t', 'Aqua', 50, 120, 'mono', GRIS_CLAIR),
        ('t', 'Ordinateur', 150, 86, 'nom', CREME), ('t', 'Sparrow', 150, 106, 'mono', GRIS_CLAIR), ('t', 'Liana', 150, 120, 'mono', GRIS_CLAIR),
        ('t', 'Appareil dédié', 250, 86, 'nom', CREME), ('t', 'BitBox02', 250, 106, 'mono', GRIS_CLAIR), ('t', 'COLDCARD', 250, 120, 'mono', GRIS_CLAIR),
        ('p', 'flamme', 0, 146), ('j', 30, 157, 240), ('p', 'flocon', 274, 147),
        ('t', 'Connecté · pour payer', 0, 180, 'mono', ORANGE, 'g'), ('t', 'Hors ligne · pour garder', 217, 198, 'mono', CREME),
    ]),
    'douze-mots': (300, 232, [
        ('p', 'appareil', 30, 40, .5), ('f', 70, 66, 112, 'pointilles', ENCRE), ('p', 'feuille-12-mots', 120, 0, .55),
        ('t', 'Une seule fois', 0, 100, 'mono', GRIS, 'g'), ('t', 'Tes 12 mots, à la main', 180, 146, 'nom', ENCRE),
        ('p', 'photo', 38, 183, .8), ('p', 'interdit', 33, 176, .6),
        ('p', 'nuage', 136, 184, .8), ('p', 'interdit', 133, 176, .6),
        ('p', 'silhouette', 240, 182, .8), ('p', 'interdit', 233, 176, .6),
        ('t', 'Photo', 50, 216, 'mono', GRIS), ('t', 'En ligne', 150, 216, 'mono', GRIS), ('t', 'Personne', 250, 216, 'mono', GRIS),
    ]),
    'trois-facons-acheter': (300, 212, [
        ('p', 'personne', 6, 20, .5), ('p', 'personne-orange', 36, 20, .5), ('p', 'piece', 24, 0, .5),
        ('t', 'Entre personnes', 100, 12, 'nom', ENCRE, 'g'), ('t', 'Peach, Bisq', 100, 32, 'mono', GRIS, 'g'),
        ('l', 0, 70, 300, 70),
        ('p', 'banque', 0, 84, .55), ('p', 'carte-id', 36, 110, .45), ('p', 'valide', 60, 104, .7),
        ('t', 'Plateforme régulée', 100, 92, 'nom', ENCRE, 'g'), ('t', 'identité vérifiée', 100, 112, 'mono', GRIS, 'g'),
        ('l', 0, 144, 300, 144),
        ('p', 'banque', 0, 160, .55), ('p', 'question', 50, 152, .7),
        ('t', 'Non régulée', 100, 166, 'nom', ENCRE, 'g'), ('t', 'plus de risques', 100, 186, 'mono', ORANGE_TEXTE, 'g'),
    ]),
    'quatre-etapes': (300, 322, [
        ('c', 'M0 14 H300 V196 H0 Z', GRIS), ('t', 'Sur la plateforme', 14, 24, 'mono', GRIS_CLAIR, 'g'),
        ('p', 'carte-id', 14, 50, .5), ('t', '1 · Un compte', 64, 46, 'nom', CREME, 'g'), ('t', 'vérifié ou non', 64, 66, 'mono', GRIS_CLAIR, 'g'),
        ('p', 'billet', 14, 98, .5), ('t', '2 · Envoyer des €', 64, 92, 'nom', CREME, 'g'), ('t', 'virement', 64, 112, 'mono', GRIS_CLAIR, 'g'),
        ('p', 'piece', 18, 140, .6), ('t', '3 · Acheter', 64, 136, 'nom', CREME, 'g'), ('t', 'prix du jour', 64, 156, 'mono', GRIS_CLAIR, 'g'),
        ('v', 30, 168, 232, 'pleine', ORANGE),
        ('p', 'appareil', 14, 240, .5), ('p', 'piece', 38, 232, .45),
        ('t', '4 · Retirer', 64, 250, 'nom', ORANGE, 'g'), ('t', 'chez toi', 64, 270, 'mono', ORANGE, 'g'),
        ('t', 'La 4e étape est celle qui compte', 150, 306, 'mono', ORANGE),
    ]),
    'gagner': (300, 156, [
        ('p', 'personne-orange', 0, 30, .6), ('p', 'boutique', 224, 18, .5),
        ('f', 40, 46, 214, 'pointilles', ENCRE), ('f', 214, 84, 40, 'pleine', ORANGE),
        ('p', 'piece', 108, 74, .5), ('p', 'piece', 132, 74, .5),
        ('t', 'Ton travail', 128, 26, 'mono', GRIS), ('t', 'Payé en bitcoin', 128, 100, 'mono', ORANGE_TEXTE),
        ('t', 'Toi', 16, 80, 'nom', ENCRE), ('t', 'Un client,', 258, 90, 'nom', ENCRE), ('t', 'un employeur', 258, 106, 'nom', ENCRE),
        ('t', 'Sans passer par un achat', 150, 140, 'mono', GRIS),
    ]),
    'vrai-ou-faux': (300, 176, [
        ('p', 'appareil', 10, 12, .6), ('p', 'piece', 38, 2, .5), ('p', 'cle-orange', 56, 44, .6),
        ('t', 'Du vrai bitcoin', 110, 22, 'nom', CREME, 'g'), ('t', 'tu as les clés', 110, 42, 'mono', ORANGE, 'g'),
        ('l', 0, 92, 300, 92),
        ('p', 'certificat', 8, 112, .5), ('p', 'question', 38, 104, .7), ('f', 52, 138, 82, 'pointilles', GRIS_CLAIR),
        ('p', 'piece', 99, 106, .45), ('p', 'banque', 88, 122, .45),
        ('t', 'Un papier', 150, 114, 'nom', CREME, 'g'), ('t', 'ETF, contrats', 150, 134, 'mono', GRIS_CLAIR, 'g'),
        ('t', 'pas tes clés', 150, 150, 'mono', ORANGE, 'g'),
    ]),
    'minage': (300, 212, [
        ('t', 'La chaîne de blocs', 0, 0, 'mono', GRIS_CLAIR, 'g'), ('t', 'Le prochain', 197, 0, 'mono', ORANGE),
        ('r', 'M35 37 H42 M77 37 H84 M119 37 H126', GRIS_CLAIR), ('c', 'M162 37 H178', ORANGE),
        ('p', 'bloc', 0, 20, .6), ('p', 'bloc', 42, 20, .6), ('p', 'bloc', 84, 20, .6), ('p', 'bloc', 126, 20, .6), ('p', 'bloc-prochain', 180, 20, .6),
        ('t', 'un bloc toutes les 10 min', 90, 64, 'mono', GRIS_CLAIR),
        ('v', 197, 120, 60, 'pleine', ORANGE), ('t', 'Tu es dessus', 210, 80, 'nom', ORANGE, 'g'),
        ('p', 'asic', 164, 124, .6), ('t', 'Ta machine', 80, 132, 'nom', CREME), ('t', 'cherche le bloc', 80, 150, 'mono', GRIS_CLAIR),
        ('p', 'piece', 240, 128, .6), ('p', 'piece', 264, 142, .6), ('p', 'piece', 244, 158, .6),
        ('t', 'Trouvé : bitcoins neufs', 150, 196, 'mono', ORANGE),
    ]),
    'lightning': (300, 186, [
        ('t', 'Lightning · par-dessus', 0, 0, 'mono', ORANGE_TEXTE, 'g'),
        ('c', 'M81 53 V122 M219 53 V122', GRIS),
        ('f', 32, 42, 268, 'pleine', ORANGE),
        ('p', 'personne-orange', 0, 20, .55), ('p', 'noeud-mini', 66, 32, .7), ('p', 'noeud-mini', 204, 32, .7), ('p', 'personne', 271, 20, .55),
        ('p', 'eclair', 144, 14, .6),
        ('t', 'Toi', 14, 66, 'nom', ENCRE), ('t', 'Lui', 285, 66, 'nom', ENCRE),
        ('t', 'en une seconde', 150, 62, 'mono', ORANGE_TEXTE), ('t', 'presque gratuit', 150, 78, 'mono', GRIS),
        ('l', 0, 100, 300, 100),
        ('t', 'Bitcoin · la base', 150, 108, 'mono', GRIS),
        ('r', 'M35 141 H53 M88 141 H106 M141 141 H159 M194 141 H212 M247 141 H265', GRIS),
        ('p', 'bloc', 0, 124, .6), ('p', 'bloc', 53, 124, .6), ('p', 'bloc', 106, 124, .6), ('p', 'bloc', 159, 124, .6), ('p', 'bloc', 212, 124, .6), ('p', 'bloc', 265, 124, .6),
        ('t', 'un bloc toutes les 10 min', 150, 170, 'mono', GRIS),
    ]),
    'accepter': (300, 116, [
        ('p', 'personne', 10, 20, .6), ('f', 50, 42, 100, 'pointilles', CREME), ('p', 'qr', 108, 20, .7), ('f', 158, 42, 196, 'pointilles', CREME),
        ('p', 'boutique', 206, 0, .6),
        ('t', 'Ton client', 35, 74, 'nom', CREME), ('t', 'scanne et paie', 130, 74, 'mono', GRIS_CLAIR), ('t', 'Ta boutique', 252, 90, 'nom', ORANGE),
    ]),
    'niveau-0': (300, 130, [
        ('p', 'personne', 0, 30, .6), ('t', 'Toi', 15, 82, 'nom', ENCRE), ('f', 38, 58, 66, 'pointilles', ENCRE),
        ('p', 'plateforme', 70, 10, .5), ('p', 'coffre', 87.5, 37, .5), ('p', 'cle-orange', 106, 19, .5),
        ('p', 'eclair', 190, 6, .7), ('p', 'piece', 214, 44, .7), ('p', 'piece', 246, 62, .7), ('p', 'piece', 268, 34, .7),
        ('t', 'Piratée ? Faillite ?', 228, 108, 'mono', ORANGE_TEXTE),
    ]),
    'niveau-1': (300, 236, [
        ('p', 'appareil', 70, 0, .5), ('t', 'Ton portefeuille', 124, 16, 'nom', ENCRE, 'g'),
        ('p', 'plus', 76, 58),
        ('p', 'feuille', 68, 88, .4), ('t', 'Tes 12 mots', 124, 98, 'nom', ENCRE, 'g'), ('t', 'sur papier', 124, 116, 'mono', GRIS, 'g'),
        ('v', 87, 146, 176, 'pointilles', ENCRE),
        ('p', 'coffre', 61, 182, .45), ('t', 'Tes bitcoins', 124, 200, 'nom', ENCRE, 'g'),
    ]),
    'niveau-2': (300, 236, [
        ('p', 'feuille', 68, 0, .4), ('t', 'Tes 12 mots', 124, 16, 'nom', ENCRE, 'g'),
        ('p', 'plus', 76, 58),
        ('p', 'buste', 64, 90, .45), ('p', 'bulle-secret', 88, 80, .4),
        ('t', 'Ta passphrase', 136, 98, 'nom', ENCRE, 'g'), ('t', 'ailleurs, ou en tête', 136, 116, 'mono', GRIS, 'g'),
        ('v', 87, 146, 176, 'pointilles', ENCRE),
        ('p', 'coffre-2', 61, 182, .45), ('t', 'Tes bitcoins', 124, 200, 'nom', ENCRE, 'g'),
    ]),
    'niveau-3': (300, 250, [
        ('t', 'Maison', 50, 0, 'nom', ENCRE), ('t', 'Coffre', 150, 0, 'nom', ENCRE), ('t', 'Un proche', 250, 0, 'nom', ENCRE),
        ('p', 'maison', 31, 22, .6), ('p', 'cle-orange', 38, 46, .6), ('p', 'maison', 131, 22, .6), ('p', 'cle-orange', 138, 46, .6),
        ('p', 'maison', 231, 22, .6), ('p', 'cle-orange', 238, 46, .6),
        ('c', 'M50 68 Q50 96 112 108 M150 68 V100 M250 68 Q250 96 188 108', GRIS),
        ('b', 110, 100, 80, 30, '2 sur 3'), ('v', 150, 134, 160, 'pointilles', ENCRE),
        ('p', 'coffre-3', 124, 166, .45), ('t', 'Tes bitcoins', 150, 226, 'nom', ENCRE),
    ]),
    # ---- Comprendre (24/11) ----
    'monnaie-plafond': (300, 172, [
        ('t', "Monnaie d'État", 0, 0, 'mono', GRIS, 'g'), ('t', 'Bitcoin', 162, 0, 'mono', ORANGE_TEXTE, 'g'),
        ('l', 150, 16, 150, 168), ('r', 'M158 40 H298', ORANGE), ('t', '21 millions', 229, 22, 'mono', ORANGE_TEXTE),
        ('t', 'Toujours plus', 66, 136, 'nom', ENCRE), ('t', 'chacun vaut moins', 70, 156, 'mono', GRIS),
        ('t', '21 millions max', 229, 136, 'nom', ENCRE), ("t", "écrit d'avance", 229, 156, 'mono', ORANGE_TEXTE),
    ] + [('p', 'billet', 6 + c * 34, 111 - i * 7, .4) for c, n in enumerate((2, 4, 7, 10)) for i in range(n)]
      + [('p', 'piece', 162 + c * 34, 109 - i * 6, .48) for c, n in enumerate((6, 9, 11, 12)) for i in range(n)]),
    'or-numerique': (300, 150, [
        ('p', 'piece', 20, 14, 1.4), ('f', 88, 42, 130, 'pleine', ORANGE),
        ('t', '1 bitcoin', 48, 86, 'nom', ENCRE), ('t', '100 000 000 sats', 214, 106, 'nom', ENCRE),
        ('t', 'tu en achètes un morceau', 150, 134, 'mono', GRIS),
    ] + [('p', 'piece', 144 + c * 24, 4 + r * 22, .36) for r in range(4) for c in range(6)]),
    'paiement-monde': (300, 136, [
        ('p', 'telephone', 10, 6, .5), ('p', 'telephone', 251, 6, .5),
        ('f', 58, 42, 242, 'pleine', ORANGE), ('p', 'eclair', 143, 2, .6),
        ('t', 'quelques secondes', 150, 54, 'mono', ORANGE), ('t', 'frais minimes', 150, 70, 'mono', GRIS_CLAIR),
        ('t', 'Toi', 30, 86, 'nom', CREME), ('t', 'Un ami', 270, 86, 'nom', CREME),
        ("t", "d'un pays à l'autre", 150, 118, 'mono', GRIS_CLAIR),
    ]),
}


def _reduit(items, k, dx=0, dy=0, echelles=None):
    """Réduit une illustration (le réseau de nœuds) : coordonnées et chemins × k ; les pictos à l'échelle donnée."""
    import re
    out = []
    for it in items:
        if it[0] == 'p':
            out.append(('p', it[1], round(it[2] * k + dx, 1), round(it[3] * k + dy, 1), (echelles or {}).get(it[1], k)))
        elif it[0] in 'cr':
            out.append((it[0], re.sub(r'-?\d+(\.\d+)?', lambda m: f'{float(m.group()) * k:g}', it[1]), it[2]))
    return out

# le réseau : même graphe, réduit ; chaque picto recentré sur son point
_r = []
for it in _reduit(ILLUS['ton-noeud'][2], .6):
    if it[0] == 'p':
        pw, ph, _ = PICTOS[it[1]]
        e = .8 if it[1] == 'noeud' else .7
        cx, cy = it[2] + pw * .6 / 2, it[3] + ph * .6 / 2
        it = ('p', it[1], round(cx - pw * e / 2, 1), round(cy - ph * e / 2, 1), e)
    _r.append(it)
ILLUS_M['ton-noeud'] = (300, 206, _r + [
    ('t', 'Ton nœud', 150, 146, 'nom', ENCRE), ('t', 'vérifie chaque bloc', 150, 164, 'mono', GRIS),
    ('t', 'Pas de centre : chacun garde sa copie', 150, 190, 'mono', GRIS)])


def svg_picto(nom):
    w, h, c = PICTOS[nom]
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{c}</svg>'


def _fleche(x1, y, x2, style, c, vertical=False):
    dash = ' stroke-dasharray="6 6"' if style == 'pointilles' else ''
    lw = 2.5 if style == 'pointilles' else 4.5
    s = 1 if x2 > x1 else -1  # la pointe va vers x2, à droite comme à gauche
    if vertical:  # x1 = y de départ, x2 = y de la pointe, y = l'abscisse
        return (f'<path d="M{y} {x1} V{x2-2*s}" stroke="{c}" stroke-width="{lw}"{dash} stroke-linecap="round"/>'
                f'<path d="M{y-8} {x2-10*s} L{y} {x2} L{y+8} {x2-10*s}" fill="none" stroke="{c}" stroke-width="{lw}" stroke-linecap="round" stroke-linejoin="round"/>')
    return (f'<path d="M{x1} {y} H{x2-2*s}" stroke="{c}" stroke-width="{lw}"{dash} stroke-linecap="round"/>'
            f'<path d="M{x2-10*s} {y-8} L{x2} {y} L{x2-10*s} {y+8}" fill="none" stroke="{c}" stroke-width="{lw}" stroke-linecap="round" stroke-linejoin="round"/>')


def _texte(t):
    _, s, x, y, style, c, *al = t
    ancre = 'start' if al else 'middle'
    if style == 'mono':
        return (f'<text x="{x}" y="{y+9}" text-anchor="{ancre}" fill="{c}" font-family="var(--mono)" font-size="9.5" font-weight="500" '
                f'letter-spacing="1.2">{html.escape(s.upper())}</text>')
    return f'<text x="{x}" y="{y+12}" text-anchor="{ancre}" fill="{c}" font-family="var(--texte)" font-size="13" font-weight="700">{html.escape(s)}</text>'


def illus(nom, classe='illus'):
    """Le SVG en ligne ; si une version mobile existe (ILLUS_M), les deux, l'une cachée selon l'écran (CSS .illus-l / .illus-m)."""
    if nom in ILLUS_M:
        return _illus(nom, ILLUS[nom], classe + ' illus-l') + _illus(nom + '-m', ILLUS_M[nom], classe + ' illus-m')
    return _illus(nom, ILLUS[nom], classe)


def _illus(nom, d, classe):
    w, h, items = d
    out = []
    for it in items:
        k = it[0]
        if k == 'p':
            pw, ph, c = PICTOS[it[1]]
            e = it[4] if len(it) > 4 else 1  # échelle (versions mobiles)
            out.append(f'<svg x="{it[2]}" y="{it[3]}" width="{pw*e:g}" height="{ph*e:g}" viewBox="0 0 {pw} {ph}" overflow="visible">{c}</svg>')
        elif k == 'f':
            out.append(_fleche(*it[1:]))
        elif k == 'v':
            x, y1, y2, style, c = it[1:]
            out.append(_fleche(y1, x, y2, style, c, vertical=True))
        elif k == 'r':
            out.append(f'<path d="{it[1]}" fill="none" stroke="{it[2]}" stroke-width="2.5" stroke-linecap="round"/>')
        elif k == 'c':
            out.append(f'<path d="{it[1]}" fill="none" stroke="{it[2]}" stroke-width="2" stroke-dasharray="4 4"/>')
        elif k == 'l':
            out.append(f'<line x1="{it[1]}" y1="{it[2]}" x2="{it[3]}" y2="{it[4]}" stroke="{GRIS if it[1] == it[3] else TRAIT}" stroke-width="1.5" stroke-dasharray="3 5"/>')
        elif k == 'j':
            x, y, l = it[1:]
            out.append(f'<defs><linearGradient id="jauge-{nom}" x1="0" x2="1"><stop offset="0" stop-color="{ORANGE}"/><stop offset="1" stop-color="{CREME}"/></linearGradient></defs>'
                       f'<rect x="{x}" y="{y}" width="{l}" height="6" rx="3" fill="url(#jauge-{nom})"/>')
        elif k == 'b':
            x, y, l, hh, s = it[1:]
            out.append(f'<rect x="{x}" y="{y}" width="{l}" height="{hh}" rx="{hh/2}" fill="{ENCRE}"/>'
                       f'<text x="{x+l/2}" y="{y+hh/2+5}" text-anchor="middle" fill="{ORANGE}" font-family="var(--texte)" font-size="14" font-weight="800">{html.escape(s)}</text>')
        elif k == 't':
            out.append(_texte(it))
    return (f'<svg class="{classe}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-hidden="true" '
            f'xmlns="http://www.w3.org/2000/svg">{"".join(out)}</svg>')


def ecrit(racine):
    d = os.path.join(racine, 'img', 'pictos')
    os.makedirs(d, exist_ok=True)
    for nom in PICTOS:
        with open(os.path.join(d, nom + '.svg'), 'w') as f:
            f.write(svg_picto(nom) + '\n')
    exp = {'pictos': {n: {'w': w, 'h': h, 'svg': svg_picto(n)} for n, (w, h, _) in PICTOS.items()},
           'illus': {n: {'w': w, 'h': h, 'items': items} for n, (w, h, items) in ILLUS.items()},
           'illus_m': {n: {'w': w, 'h': h, 'items': items} for n, (w, h, items) in ILLUS_M.items()}}
    with open(os.path.join(os.path.dirname(__file__), 'pictos-figma.json'), 'w') as f:
        json.dump(exp, f, ensure_ascii=False)


if __name__ == '__main__':
    import sys
    ecrit(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sortie'))
    print(len(PICTOS), 'pictos,', len(ILLUS), 'illustrations')
