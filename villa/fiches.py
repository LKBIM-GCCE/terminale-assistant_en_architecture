# -*- coding: utf-8 -*-
"""Briques des fiches à remplir (projet Villa).
Chaque élément porte data-pdf pour l'export PDF propre (assets/fiche-pdf.js)
et data-store pour l'enregistrement sur le poste (assets/site.js)."""
import html, re, unicodedata

e = html.escape
_ctx = {"pid": "x", "used": set()}

def page_id(pid):
    _ctx["pid"] = pid; _ctx["used"] = set()

def key(label):
    s = unicodedata.normalize("NFD", label).encode("ascii", "ignore").decode()
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:28] or "k"
    k, i = s, 2
    while k in _ctx["used"]:
        k = f"{s}-{i}"; i += 1
    _ctx["used"].add(k)
    return f'{_ctx["pid"]}-{k}'

def fiche(titre, *items):
    return f'<div class="fiche" data-titre="{e(titre)}"><p class="fiche-titre">{e(titre)}</p>{"".join(items)}</div>'

def consigne(t):
    return f'<p class="fiche-consigne" data-pdf="text">{t}</p>'

def champ(label, rows=0, ph="", aide=""):
    k = key(label)
    f = (f'<textarea id="{k}" data-store="{k}" rows="{rows}" placeholder="{e(ph)}"></textarea>' if rows
         else f'<input id="{k}" type="text" data-store="{k}" placeholder="{e(ph)}">')
    a = f'<span class="aide">{aide}</span>' if aide else ""
    return f'<div class="field" data-pdf="field" data-label="{e(label)}"><label for="{k}">{e(label)}</label>{a}{f}</div>'

def champs(*specs):
    """Grille de champs courts : champs(("Label", "placeholder"), ...)"""
    return '<div class="form-grid">' + "".join(champ(s[0], 0, s[1] if len(s) > 1 else "") for s in specs) + "</div>"

def choix(label, options):
    k = key(label)
    opts = "".join(
        f'<label class="pill"><input type="radio" name="{k}" value="{e(o)}" data-label="{e(o)}" data-store="{k}"><span>{e(o)}</span></label>'
        for o in options)
    return f'<div class="field choix" data-pdf="choice" data-label="{e(label)}"><p class="choix-label">{e(label)}</p><div class="pills">{opts}</div></div>'

def coches(label, items):
    k = key(label)
    lis = "".join(f'<li><label><input type="checkbox" data-store="{k}-{i}"> <span>{t}</span></label></li>' for i, t in enumerate(items))
    lab = f'<p class="choix-label">{e(label)}</p>' if label else ""
    return f'<div class="field" data-pdf="check" data-label="{e(label)}">{lab}<ul class="todo">{lis}</ul></div>'

def grille(label, cols, lignes, types=None, cls=""):
    """Tableau à lignes fixes : 1re colonne = texte donné ; autres colonnes = saisie.
    types[i] : 'text' (défaut), 'area', ('select', [options]) ou 'donne' (texte fourni dans la ligne)."""
    k = key(label or "grille")
    types = types or ["text"] * (len(cols) - 1)
    th = "".join(f'<th scope="col">{e(c)}</th>' for c in cols)
    body = ""
    for r, ligne in enumerate(lignes):
        cells = ligne if isinstance(ligne, (list, tuple)) else [ligne]
        tr = f'<th scope="row">{cells[0]}</th>'
        for c, t in enumerate(types):
            ck = f"{k}-{r}-{c}"
            given = cells[c + 1] if len(cells) > c + 1 else ""
            if t == "donne":
                tr += f'<td class="donne">{given}</td>'
            elif t == "area":
                tr += f'<td><textarea data-store="{ck}" rows="2" aria-label="{e(cols[c+1])}"></textarea></td>'
            elif isinstance(t, tuple) and t[0] == "select":
                o = '<option value=""></option>' + "".join(f'<option>{e(x)}</option>' for x in t[1])
                tr += f'<td><select data-store="{ck}" aria-label="{e(cols[c+1])}">{o}</select></td>'
            else:
                tr += f'<td><input type="text" data-store="{ck}" aria-label="{e(cols[c+1])}"></td>'
        body += f"<tr>{tr}</tr>"
    lab = f'<p class="choix-label">{e(label)}</p>' if label else ""
    return (f'<div class="sous-bloc" data-pdf="table" data-label="{e(label)}">{lab}<div class="table-scroll">'
            f'<table class="data fill {cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div></div>')

def liste(label, cols, n=4, exemple=None, bouton="+ Ajouter une ligne"):
    """Tableau libre : l'élève ajoute des lignes."""
    k = key(label or "liste")
    tid = k.replace("-", "_")
    th = "".join(f'<th scope="col">{e(c)}</th>' for c in cols) + '<th scope="col"><span class="sr">Supprimer</span></th>'
    ex = ""
    if exemple:
        ex = '<tr class="exemple">' + "".join(f"<td>{e(c)}</td>" for c in exemple) + "<td></td></tr>"
    lab = f'<p class="choix-label">{e(label)}</p>' if label else ""
    return (f'<div class="sous-bloc">{lab}<div class="table-scroll"><table class="data editable" id="{tid}" data-store="{k}" '
            f'data-cols="{len(cols)}" data-rows="{n}" data-pdf="table" data-label="{e(label)}"><thead><tr>{th}</tr></thead>'
            f'<tbody>{ex}</tbody></table></div><div class="actions"><button type="button" class="btn btn-small" '
            f'data-action="add-row" data-target="{tid}">{e(bouton)}</button></div></div>')

def methode(titre, contenu):
    return f'<details class="methode"><summary>Méthode · {e(titre)}</summary><div>{contenu}</div></details>'

def ul(items, cls="list"):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def ol(items):
    return '<ol class="etapes">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"

def tableau(cols, rows):
    th = "".join(f'<th scope="col">{c}</th>' for c in cols)
    tb = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="table-scroll"><table class="data"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'

def figure(img, legende):
    return f'<figure class="fig"><img src="../assets/img/{img}" alt="{e(legende)}" loading="lazy"><figcaption>{e(legende)}</figcaption></figure>'

def transmettre(vers, quoi):
    return f'<p class="transmettre"><span class="tag tag-{vers[:3].lower()}">→ {e(vers)}</span> {quoi}</p>'
