#!/usr/bin/env python3
"""Un petit convertisseur markdown → HTML, sûr (tout est échappé), sans dépendance.
Couvre ce que le dépôt de contenu emploie : titres, paragraphes, gras/italique, code, liens, images, listes (imbriquées),
citations, tableaux, blocs de code, blocs $$…$$ (rendus tels quels), filets.
`image(src, alt)` est fourni par l'appelant : il rend la balise <img> (ou None pour ignorer l'image)."""
import re

from commun import e

def url_sure(u):
    u = u.strip().strip('()').strip()
    if re.match(r'^(https?:|mailto:|#|/|\.\.?/)', u) or re.match(r'^[\w.-]+/', u):
        return u
    if re.match(r'^[a-z]+:', u, re.I):  # javascript:, data:… : refusé
        return '#'
    return u

def emphases(t):
    t = re.sub(r'\*\*(?=\S)(.+?)(?<=\S)\*\*', r'<strong>\1</strong>', t)
    t = re.sub(r'__(?=\S)(.+?)(?<=\S)__', r'<strong>\1</strong>', t)
    t = re.sub(r'(?<![\w*])\*(?=\S)(.+?)(?<=\S)\*(?![\w*])', r'<em>\1</em>', t)
    return re.sub(r'(?<![\w])_(?=\S)(.+?)(?<=\S)_(?![\w])', r'<em>\1</em>', t)

def inline(t, image=None):
    """Le texte d'une ligne : on met de côté code, images et liens (déjà rendus), on échappe le reste, puis emphases."""
    gardes = []
    def garde(h):
        gardes.append(h); return f'\x00{len(gardes) - 1}\x00'
    deplie = lambda x: re.sub(r'\x00(\d+)\x00', lambda m: gardes[int(m.group(1))], x)
    t = re.sub(r'`([^`]+)`', lambda m: garde(f'<code>{e(m.group(1))}</code>'), t)
    def img(m):
        if not image: return ''
        h = image(m.group(2).strip(), m.group(1))
        return garde(h) if h else ''
    t = re.sub(r'!\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)', img, t)
    def lien(m):
        u = url_sure(m.group(2))
        ext = ' rel="noopener"' if u.startswith('http') else ''
        return garde(f'<a href="{e(u)}"{ext}>{deplie(emphases(e(m.group(1))))}</a>')
    t = re.sub(r'\[([^\]]+)\]\(\(?\s*([^)\s]+)\s*\)', lien, t)
    t = re.sub(r'<(https?://[^>\s]+)>', lambda m: garde(f'<a href="{e(m.group(1))}" rel="noopener">{e(m.group(1))}</a>'), t)
    t = re.sub(r'(?<![\w/"=])(https?://[^\s<>"\x00]+[^\s<>"\x00.,;:!?)\]])', lambda m: garde(f'<a href="{e(m.group(1))}" rel="noopener">{e(m.group(1))}</a>'), t)
    return deplie(emphases(e(t)))

LISTE = re.compile(r'^(\s*)([-*+]|\d+[.)])\s+(.*)$')

def rendre(texte, image=None, decale=0):
    """`decale` : #### devient h(4 - decale)… (le ## d'un chapitre est le h1 de sa page)."""
    lignes = texte.replace('\t', '    ').split('\n')
    out, i, n = [], 0, len(lignes)
    def titre(niv, t):
        niv = max(2, min(6, niv - decale))
        return f'<h{niv}>{inline(t, image)}</h{niv}>'
    while i < n:
        l = lignes[i]; s = l.strip()
        if not s: i += 1; continue
        m = re.match(r'^(\s*)(```|~~~)\s*([\w+-]*)', l)
        if m:
            fin, lang, i = m.group(2), m.group(3), i + 1; bloc = []
            while i < n and not lignes[i].strip().startswith(fin): bloc.append(lignes[i]); i += 1
            i += 1
            out.append(f'<pre class="md-code"{f" data-lang={chr(34)}{e(lang)}{chr(34)}" if lang else ""}><code>{e(chr(10).join(bloc))}</code></pre>')
            continue
        if s.startswith('$$'):
            if s.endswith('$$') and len(s) > 4:
                out.append(f'<pre class="md-math"><code>{e(s[2:-2].strip())}</code></pre>'); i += 1; continue
            i += 1; bloc = []
            while i < n and not lignes[i].strip().startswith('$$'): bloc.append(lignes[i]); i += 1
            i += 1
            out.append(f'<pre class="md-math"><code>{e(chr(10).join(bloc).strip())}</code></pre>'); continue
        m = re.match(r'^(#{1,6})\s+(.*?)\s*#*$', s)
        if m: out.append(titre(len(m.group(1)), m.group(2))); i += 1; continue
        if re.match(r'^(-{3,}|\*{3,}|_{3,})$', s): out.append('<hr>'); i += 1; continue
        if s.startswith('|') and i + 1 < n and re.match(r'^\|?\s*:?-{2,}', lignes[i + 1].strip()):
            cells = lambda r: [c.strip() for c in r.strip().strip('|').split('|')]
            tete = cells(s); i += 2; rangs = []
            while i < n and lignes[i].strip().startswith('|'): rangs.append(cells(lignes[i])); i += 1
            th = ''.join(f'<th>{inline(c, image)}</th>' for c in tete)
            tb = ''.join('<tr>' + ''.join(f'<td>{inline(c, image)}</td>' for c in r) + '</tr>' for r in rangs)
            out.append(f'<div class="md-table"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'); continue
        if s.startswith('>'):
            bloc = []
            while i < n and lignes[i].strip().startswith('>'):
                bloc.append(re.sub(r'^\s*>\s?', '', lignes[i])); i += 1
            out.append(f'<blockquote>{rendre(chr(10).join(bloc), image, decale)}</blockquote>'); continue
        if LISTE.match(l):
            bloc = []
            while i < n and (LISTE.match(lignes[i]) or (lignes[i].strip() and lignes[i].startswith((' ', '\t')) and bloc)):
                bloc.append(lignes[i]); i += 1
            out.append(liste(bloc, image)); continue
        if re.match(r'^!\[[^\]]*\]\([^)]+\)$', s) and image:
            out.append(f'<figure>{inline(s, image)}</figure>'); i += 1; continue
        if s.startswith('<') and re.match(r'^</?[a-zA-Z]+[^>]*>$', s):  # balises du dépôt (<chapterId>…) : ignorées
            i += 1; continue
        par = []
        while i < n and lignes[i].strip() and not re.match(r'^(#{1,6}\s|```|~~~|>|\$\$|\|)', lignes[i].strip()) and not LISTE.match(lignes[i]) \
                and not re.match(r'^!\[[^\]]*\]\([^)]+\)$', lignes[i].strip()):
            par.append(lignes[i].strip()); i += 1
        if not par: par.append(s); i += 1
        out.append(f'<p>{"<br>".join(inline(p, image) for p in par) if any(p.endswith("  ") for p in par) else inline(" ".join(par), image)}</p>')
    return '\n'.join(out)

def liste(bloc, image):
    """Listes imbriquées par l'indentation."""
    items = []  # (indent, ordonnée, texte)
    for l in bloc:
        m = LISTE.match(l)
        if m: items.append([len(m.group(1)), m.group(2)[0].isdigit(), m.group(3)])
        elif items: items[-1][2] += ' ' + l.strip()
    def construit(k, base):
        tag = 'ol' if items[k][1] else 'ul'
        h = [f'<{tag}>']
        while k < len(items) and items[k][0] >= base:
            ind, _, t = items[k]
            if ind > base:
                sous, k = construit(k, ind); h[-1] = h[-1][:-5] + sous + '</li>'; continue
            h.append(f'<li>{inline(t, image)}</li>'); k += 1
        h.append(f'</{tag}>')
        return ''.join(h), k
    html_, k = '', 0
    while k < len(items):
        bout, k = construit(k, items[k][0]); html_ += bout
    return html_
