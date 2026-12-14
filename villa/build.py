# -*- coding: utf-8 -*-
"""Générateur de l'espace Villa DUPONT – Terminale TEB-AA.
Lancé par ../build.py (ou seul : python3 villa/build.py).

  data.py           pôles, planning, échanges, pièces du PC, programme
  fiches.py         briques des fiches à remplir (champs, tableaux, choix…)
  seances_u21.py    séances U21 (lundi)   · seances_u23.py (jeudi) · seances_u22.py (vendredi)

Pages produites : index, dossier, u21, u22, u23 et une page par séance (u21-s1.html…).
"""
import os, sys, html, re, hashlib
ROOT = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, ROOT)
import fiches
from data import PROJET, POLES, PLANNING, ECHANGES, PIECES_PC, PROGRAMME
import seances_u21, seances_u22, seances_u23
from syntheses import S as SYNTH
import encadres as EN

def capable(k, t):
    """Acquis sous « je suis capable de… » : les savoirs deviennent « Expliquer … »."""
    return ("Expliquer " + t[0].lower() + t[1:]) if k == "S" else t

# Tâches professionnelles (retour tuteur) : la tâche métier avant l'outil
TACHES = {
 ("u22", "Ouvrir le gabarit et paramétrer"): "Démarrer un projet dans les règles de l'agence : gabarit, informations du projet, unités.",
 ("u22", "Fond de plan, niveaux et quadrillage"): "Poser les références qui serviront à toutes les pièces du permis.",
 ("u22", "Murs, cloisons et plancher bas"): "Traduire l'esquisse en une maquette fidèle : les surfaces du permis en dépendent.",
 ("u22", "Relevé de contrôle de la maquette"): "Contrôler sa production avant de la transmettre à l'équipe.",
 ("u22", "Appliquer les fiches de modification"): "Répondre à une demande du chef de projet en justifiant la solution retenue.",
 ("u22", "Menuiseries et équipements"): "Définir et repérer chaque baie : façades, descriptif et RE2020 en dépendent.",
 ("u22", "Contrôle de la maquette"): "Contrôler sa production avant de la transmettre à l'équipe.",
 ("u22", "Toiture et plafonds"): "Donner au projet un volume conforme au PLU.",
 ("u22", "Terrain et implantation"): "Implanter la maison sur son terrain et vérifier les reculs imposés.",
 ("u22", "Plan de masse PC02 et plan du RdC"): "Démontrer à l'instructeur, par des cotes, que l'implantation respecte le PLU.",
 ("u22", "Façades"): "Montrer à l'instructeur l'aspect extérieur du projet : niveaux, matériaux, teintes.",
 ("u22", "Coupe sur terrain"): "Montrer l'implantation en hauteur par rapport au terrain naturel.",
 ("u22", "Pièces et surface de plancher"): "Justifier la surface de plancher déclarée sur le Cerfa.",
 ("u22", "Mises en page et export"): "Produire des pièces de permis lisibles, identifiables et correctement nommées.",
 ("u22", "Corrections après contrôle"): "Corriger le dossier d'après le contrôle du pôle urbanisme.",
 ("u22", "Insertion paysagère PC06 sous Twinmotion"): "Montrer au service instructeur la maison dans son environnement réel.",
 ("u22", "Détail à main levée"): "Expliquer un point de construction (le seuil de baie) que les plans ne montrent pas.",
 ("u22", "Rendu du dossier"): "Remettre un dossier complet, vérifié et prêt au dépôt.",
}

e = html.escape
MODS = {"u21": seances_u21, "u22": seances_u22, "u23": seances_u23}
COULEUR = {"u21": "#2d5f8f", "u22": "#2f7a55", "u23": "#a96a14"}
ORDRE_SEMAINE = ["u21", "u23", "u22"]


def md(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", e(t))


def asset_v():
    h = hashlib.md5()
    for f in ("style.css", "site.js", "fiche-pdf.js"):
        p = os.path.join(ROOT, "..", "assets", f)
        if os.path.exists(p):
            h.update(open(p, "rb").read())
    return h.hexdigest()[:8]


FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">\n')


def seances(u):
    """Séances d'un pôle, chacune générée avec son préfixe de saisie."""
    out = []
    for fn in MODS[u].SEANCES:
        pid = f"v-{u}s{fn.__name__[1:]}"
        fiches.page_id(pid)
        s = fn(); s["u"] = u; s["pid"] = pid; s["fichier"] = f"{u}-s{s['n']}.html"
        out.append(s)
    return out


ALL = {u: seances(u) for u in ("u21", "u22", "u23")}


def nav(active):
    items = [("../index.html", "← Classe"), ("index.html", "Projet"), ("dossier.html", "Dossier client"),
             ("u21.html", "U21"), ("u23.html", "U23"), ("u22.html", "U22")]
    out = ""
    for h, t in items:
        on = h == active or (active.startswith(h[:3]) and h.startswith("u2"))
        cls = "nav-link" + (" is-active" if on else "") + (f" pole-{h[:3]}" if h.startswith("u2") else "")
        out += f'<a href="{h}" class="{cls}"{" aria-current=\"page\"" if on else ""}>{e(t)}</a>'
    return out


def cartouche(unite="U21 · U22 · U23"):
    return f'''<footer class="site-footer">
  <div class="wrap">
    <table class="cartouche" aria-label="Cartouche du projet">
      <tr><th>Projet</th><td>Construction d'une maison individuelle – Villa DUPONT</td><th>Unités</th><td class="mono">{e(unite)}</td></tr>
      <tr><th>Adresse</th><td>{e(PROJET["adresse"])} · parcelles {e(PROJET["parcelles"])}</td><th>Période</th><td class="mono">04/01 – 05/02/2027</td></tr>
      <tr><th>Classe</th><td>Terminale Bac Pro Technicien d'études du bâtiment · option B Assistant en architecture</td><th>Rendu</th><td class="mono">05/02/2027</td></tr>
    </table>
  </div>
</footer>'''


def doc(title, body, active, attrs="", pdf=False, unite="U21 · U22 · U23"):
    v = asset_v()
    js = f'<script src="../assets/fiche-pdf.js?v={v}"></script>\n' if pdf else ""
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
{FONTS}<link rel="stylesheet" href="../assets/style.css?v={v}">
</head>
<body{attrs}>
<header class="site-header">
  <div class="wrap header-inner">
    <a href="../index.html" class="brand">
      <span class="brand-mark" aria-hidden="true">AA</span>
      <span class="brand-text"><strong>Projet Villa</strong><span>Terminale TEB-AA</span></span>
    </a>
    <nav class="nav" aria-label="Navigation du projet">{nav(active)}</nav>
  </div>
</header>
<main>
{body}
</main>
{cartouche(unite)}
<script src="../assets/site.js?v={v}"></script>
{js}</body>
</html>
'''


def tag(code):
    c = code.lower()[:3]
    return f'<span class="tag tag-{c}">{e(code)}</span>' if c in POLES else e(code)


def tags(text):
    parts = re.split(r"\s*(?:,| et )\s*", text)
    return " ".join(tag(p) if p in ("U21", "U22", "U23") else e(p) for p in parts)


def lien(href, label):
    if href == "#":
        return f'<span class="res-link is-missing" title="À récupérer dans le dossier partagé de la classe">{e(label)}</span>'
    ext = href.startswith("http")
    ico = "pdf" if href.endswith(".pdf") else ("dwg" if href.endswith(".dwg") else ("web" if ext or href.endswith(".html") else "doc"))
    tgt = ' target="_blank" rel="noopener"' if ext or href.endswith(".pdf") else ""
    dl = " download" if href.endswith(".dwg") else ""
    return f'<a class="res-link res-{ico}" href="{e(href)}"{tgt}{dl}>{e(label)}</a>'


# ------------------------------------------------------------------ fiche synthèse
def bloc_synthese(s):
    u, p = s["u"], POLES[s["u"]]
    d = SYNTH[u, s["n"]]
    out = ""
    for b in d["blocs"]:
        k = b[0]
        if k == "h":
            out += f'<h3 class="syn-h" data-syn="h">{md(b[1])}</h3>'
        elif k == "p":
            out += f'<p class="syn-p" data-syn="p">{md(b[1])}</p>'
        elif k == "ul":
            out += '<ul class="syn-ul" data-syn="ul">' + "".join(f"<li>{md(i)}</li>" for i in b[1]) + "</ul>"
        elif k == "table":
            th = "".join(f"<th>{e(c)}</th>" for c in b[1])
            tb = "".join("<tr>" + "".join(f"<td>{md(c)}</td>" for c in r) + "</tr>" for r in b[2])
            out += f'<div class="table-scroll"><table class="syn-table" data-syn="table"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>'
        elif k == "box":
            out += f'<div class="syn-box" data-syn="box" data-titre="{e(b[1])}"><p class="syn-box-t">{e(b[1])}</p><p>{md(b[2])}</p></div>'
    import glob, os
    base = f'LKBIM-VILLA-{u.upper()}-S0{s["n"]}-FICHE_SYNTHESE'
    imgs = sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'syntheses', base + '-*.jpg')))
    pages = "".join(f'<img src="syntheses/{os.path.basename(i)}" alt="Fiche synthèse S{s["n"]}, page {k}" loading="lazy">' for k, i in enumerate(imgs, 1))
    return f'''<section class="synthese" data-objectif="{e(d["objectif"])}">
  <div class="synthese-top"><h2>Fiche synthèse</h2><a class="btn btn-ghost" href="syntheses/{base}.pdf" target="_blank" rel="noopener">Télécharger la fiche synthèse (PDF)</a></div>
  <div class="syn-pages">{pages}</div>
</section>'''


# ------------------------------------------------------------------ page séance
def page_seance(s):
    u, p = s["u"], POLES[s["u"]]
    liste_s = ALL[u]
    parties = ""
    for duree, titre, contenu in s["parties"]:
        if (u, titre) in TACHES:
            contenu = EN.tache(TACHES[u, titre]) + contenu
        parties += f'''<li class="partie">
  <div class="partie-head"><span class="partie-duree mono">{e(duree)}</span><h3>{e(titre)}</h3></div>
  <div class="partie-body">{contenu}</div>
</li>'''
    acq = ""
    for kind, titre in (("S", "Savoirs"), ("F", "Savoir-faire")):
        lis = "".join(f'<li><label><input type="checkbox" data-store="{s["pid"]}-acq-{i}"> <span>{md(capable(k, t))}</span></label></li>'
                      for i, (k, t) in enumerate(s["acquis"]) if k == kind)
        acq += f'<div><p class="label">{titre}</p><ul class="todo">{lis}</ul></div>'
    synth = bloc_synthese(s)
    donne = "".join(f"<li>{lien(h, l)}</li>" for h, l in s["donne"])
    check = "".join(f'<li><label><input type="checkbox" data-store="{s["pid"]}-chk-{i}"> <span>{e(c)}</span></label></li>' for i, c in enumerate(s["check"]))
    i = s["n"] - 1
    prev = f'<a class="btn btn-ghost" href="{liste_s[i-1]["fichier"]}">← Séance {i}</a>' if i > 0 else f'<a class="btn btn-ghost" href="{u}.html">← {p["code"]}</a>'
    nxt = f'<a class="btn" href="{liste_s[i+1]["fichier"]}">Séance {i+2} →</a>' if i + 1 < len(liste_s) else f'<a class="btn" href="{u}.html">{p["code"]} : bilan →</a>'
    attrs = (f' class="villa-seance pole-{u}" data-projet="Villa DUPONT" data-unite="{p["code"]}" data-seance="Séance {s["n"]}" '
             f'data-titre="{e(s["titre"])}" data-couleur="{COULEUR[u]}" data-enseignant="{e(p["enseignant"])}" '
             f'data-pole-nom="{e(p["nom"])}" data-jour="{e(s["jour"])}"')
    body = f'''
<section class="hero-band seance-hero hero-{u}" data-date="{s["date"]}">
  <div class="wrap hero-split">
    <div class="hero-text">
      <p class="eyebrow"><span class="tag tag-{u}">{p["code"]}</span> {e(p["nom"])} · {e(s["jour"])} · {e(s["duree"])} · {e(p["enseignant"])}</p>
      <h1><span class="big-num mono">S{s["n"]}</span>{e(s["titre"])}</h1>
      <p class="problematique">« {e(s["prob"])} »</p>
      <p class="lead">{e(s["situation"])}</p>
    </div>
    <figure class="planche">
      <img src="../assets/img/{s["img"]}" alt="Illustration : {e(s["titre"])}">
      <figcaption><span class="mono">{p["code"]}-S{s["n"]}</span><span>{e(s["titre"])}</span></figcaption>
    </figure>
  </div>
</section>
<section class="wrap" aria-label="Identification"><div class="eleve-bar">
  <p class="label">Mon identité (reprise sur mes PDF)</p>
  <div class="eleve-fields">
    <label>Nom <input type="text" data-store="eleve-nom" autocomplete="family-name"></label>
    <label>Prénom <input type="text" data-store="eleve-prenom" autocomplete="given-name"></label>
  </div>
  <p class="small">Vos saisies restent enregistrées sur ce poste. En fin de séance : <b>Télécharger mon travail (PDF)</b>.</p>
</div></section>
<section class="wrap section seance-layout">
  <div class="seance-main">
    <section class="acquis"><h2>À la fin de la séance, je suis capable de…</h2>
      <p class="acquis-aide">C'est ce qui sera vérifié. Cochez chaque ligne quand vous en êtes capable.</p>
      <div class="acquis-cols">{acq}</div></section>
    <h2>Déroulé</h2>
    <ol class="parties">{parties}</ol>
    {synth}
  </div>
  <aside class="seance-aside">
    <div class="box box-pdf">
      <button type="button" class="btn btn-big" data-pdf-action="travail">Télécharger mon travail (PDF)</button>
      <p class="small">Un PDF propre de toutes les fiches de la séance, à votre nom.</p>
    </div>
    <div class="box"><p class="label">On vous donne</p><ul class="res-list">{donne}</ul></div>
    <div class="box"><p class="label">Livrables</p>{fiches.ul([e(l) for l in s["livrables"]])}</div>
    <div class="box"><p class="label">Avant de partir</p><ul class="todo">{check}</ul></div>
    <div class="box actions-col">
      <button type="button" class="btn btn-ghost" data-action="reset" data-prefix="{s["pid"]}-">Effacer mes saisies de la séance</button>
    </div>
  </aside>
</section>
<section class="wrap section pager">{prev}{nxt}</section>'''
    return doc(f"{p['code']} S{s['n']} – {s['titre']} · Villa", body, s["fichier"], attrs, pdf=True, unite=p["code"])


# ------------------------------------------------------------------ page pôle
def page_pole(u):
    p = POLES[u]
    comps = "".join(f'<div class="comp"><p class="comp-code mono">{c}</p><h3>{e(n)}</h3>{fiches.ul([e(i) for i in inds], "checks")}</div>'
                    for c, n, inds in p["competences"])
    cards = ""
    for s in ALL[u]:
        cards += f'''<a class="tl-item villa-card" href="{s["fichier"]}" data-date="{s["date"]}">
  <span class="badge-next">Prochaine séance</span>
  <span class="tl-num mono">S{s["n"]}</span>
  <span class="tl-date mono">{e(s["jour"])} · {e(s["duree"])}</span>
  <span class="tl-title">{e(s["titre"])}</span>
  <span class="tl-prob">{e(s["prob"])}</span>
</a>'''
    rec = fiches.tableau(["De", "Quand", "Contenu"], [(tags(a), f'<span class="mono">{e(b)}</span>', e(c)) for a, b, c in p["recoit"]])
    tra = fiches.tableau(["Vers", "Quand", "Contenu"], [(tags(a), f'<span class="mono">{e(b)}</span>', e(c)) for a, b, c in p["transmet"]])
    body = f'''
<section class="hero wrap hero-{u}">
  <p class="eyebrow">{e(p["epreuve"])}</p>
  <h1><span class="code-big">{p["code"]}</span> {e(p["nom"])}</h1>
  <p class="lead">{e(p["role"])}.</p>
  <dl class="facts">
    <div><dt>Créneau</dt><dd>{e(p["creneau"])}</dd></div>
    <div><dt>Volume</dt><dd>{e(p["volume"])}</dd></div>
    <div><dt>Séances</dt><dd>{len(ALL[u])}</dd></div>
    <div><dt>Enseignant</dt><dd>{e(p["enseignant"])}</dd></div>
  </dl>
</section>
<section class="wrap section">
  <h2>Les séances</h2>
  <p class="section-lead">La prochaine séance est signalée. Chaque séance contient ses fiches à remplir et sa fiche synthèse.</p>
  <div class="timeline">{cards}</div>
</section>
<section class="wrap section">
  <h2>Compétences évaluées</h2>
  <div class="comps">{comps}</div>
</section>
<section class="wrap section two-col">
  <div><h2>Je reçois</h2>{rec}</div>
  <div><h2>Je transmets</h2>{tra}</div>
</section>
<section class="wrap section">
  <h2>Livrables évalués</h2>
  {fiches.ul([e(l) for l in p["livrables"]], "deliverables")}
</section>'''
    return doc(f"{p['code']} – {p['nom']} · Villa", body, f"{u}.html", f' class="pole-{u}"', unite=p["code"])


# ------------------------------------------------------------------ accueil projet
RESSOURCES = [
    ("Données du projet", [("VILLA_Esquisse_ESQ01-03.pdf", "Esquisse : plan de masse, plan RdC, façades, coupe"), ("VILLA_Esquisse_RDC.dwg", "Fond de plan de l'esquisse (DWG)"),
                           ("Plan_cadastral_AD276-AD277.pdf", "Plan cadastral"), ("VILLA_Cadastre_AD276-AD277.dwg", "Fond cadastral (DWG)"),
                           ("Informations_parcelles_AD276-AD277.pdf", "Informations des parcelles"), ("PLUi_CCPA_Reglement.pdf", "Règlement du PLUi"),
                           ("Rapport_Georisques_AD276.pdf", "Rapport Géorisques")]),
    ("Fiches méthode", [("M01_Fiche_methode_Lire_un_PLU.pdf", "M01 · Lire un PLU"), ("M02_Fiche_methode_Surfaces_Espaces_libres.pdf", "M02 · Surfaces et espaces libres"),
                        ("M03_Fiche_methode_Plan_de_masse_PC02.pdf", "M03 · Plan de masse PC02"), ("M04_Fiche_methode_Cerfa_13406.pdf", "M04 · Cerfa 13406"),
                        ("M05_Fiche_methode_Attestation_RE2020.pdf", "M05 · Attestation RE2020"), ("M06_Fiche_methode_PC04_PC06_PC07_PC08.pdf", "M06 · PC04, PC06, PC07, PC08"),
                        ("M07_Fiche_methode_Depot_GNAU.pdf", "M07 · Dépôt en ligne"), ("R07_Fiche_methode_Coupes_Facades_Annotations.pdf", "R07 · Coupes et façades"),
                        ("R09_Fiche_methode_Pieces_Plan_de_surface.pdf", "R09 · Pièces et plan de surface"), ("R10_Fiche_methode_Export_3D_Insertion.pdf", "R10 · Vue 3D et insertion")]),
    ("Guides Revit pas à pas", [("G01_Demarrer_le_projet.pdf", "G01 · Démarrer le projet"), ("G02_Fond_de_plan_Niveaux_Quadrillage.pdf", "G02 · Fond de plan, niveaux"),
                                ("G03_Murs_et_cloisons.pdf", "G03 · Murs et cloisons"), ("G04_Plancher_bas.pdf", "G04 · Plancher bas"),
                                ("G05_Toiture_4_pentes_Plafonds.pdf", "G05 · Toiture et plafonds"), ("G06_Menuiseries_Equipements.pdf", "G06 · Menuiseries"),
                                ("G07_Site_Implantation_Plan_de_masse.pdf", "G07 · Site et plan de masse"), ("G08_Vues_Cotation_Feuilles_PDF.pdf", "G08 · Vues et cotation"),
                                ("G09_Pieces_Surfaces_SP.pdf", "G09 · Pièces et surface"), ("G10_EXTENSION_Piscine.pdf", "G10 · Piscine (facultatif)"),
                                ("G11_Dossier_PC_pieces_graphiques.pdf", "G11 · Pièces graphiques du PC"), ("G12_Controle_dossier_PC_instructeur.pdf", "G12 · Contrôle instructeur"),
                                ("M08_Fiche_memoire_Styles_de_cote_Revit.pdf", "M08 · Styles de cote"), ("M09_Fiche_memoire_Feuilles_mise_en_page_Revit.pdf", "M09 · Feuilles"),
                                ("T4_Liste_controle_maquette_AVP.pdf", "Liste de contrôle de la maquette")]),
]


def page_index():
    poles = ""
    for u in ORDRE_SEMAINE:
        p = POLES[u]
        poles += f'''<a class="pole-card pole-{u}" href="{u}.html">
  <span class="pole-code">{p["code"]}</span>
  <span class="pole-name">{e(p["nom"])}</span>
  <span class="pole-role">{e(p["role"])}</span>
  <dl class="kv">
    <div><dt>Créneau</dt><dd>{e(p["creneau"])}</dd></div>
    <div><dt>Volume</dt><dd>{e(p["volume"])}</dd></div>
    <div><dt>Compétences</dt><dd class="mono">{" · ".join(c[0] for c in p["competences"])}</dd></div>
    <div><dt>Enseignant</dt><dd>{e(p["enseignant"])}</dd></div>
  </dl>
  <span class="pole-go">Voir les séances</span>
</a>'''
    rows = ""
    for w, (sem, d, start, a, b, c, jal) in enumerate(PLANNING):
        cells = ""
        for u in ORDRE_SEMAINE:
            s = ALL[u][w]
            cells += f'<td><a class="plan-link pole-{u}" href="{s["fichier"]}"><span class="mono small">{e(s["jour"])}</span> {e(s["titre"])}</a></td>'
        j = f'<span class="milestone{" is-final" if "Rendu" in jal else ""}">{e(jal)}</span>' if jal else ""
        rows += f'<tr data-week="{start}"><th scope="row"><span class="mono">{e(sem)}</span><small>{e(d)}</small></th>{cells}<td>{j}</td></tr>'
    plan = f'''<div class="table-scroll"><table class="data planning">
<thead><tr><th scope="col">Semaine</th><th scope="col" class="h-u21">Lundi · U21</th><th scope="col" class="h-u23">Jeudi · U23</th><th scope="col" class="h-u22">Vendredi · U22</th><th scope="col">Jalon</th></tr></thead>
<tbody>{rows}</tbody></table></div>'''
    ech = fiches.tableau(["Échéance", "De", "Vers", "Contenu", "Support"],
                         [(f'<span class="mono">{e(a)}</span>', tags(b), tags(c), e(d), e(f)) for a, b, c, d, f in ECHANGES])
    pc = fiches.tableau(["Pièce", "Intitulé", "Pôle"], [(f'<span class="mono">{e(a)}</span>', e(b), tag(c)) for a, b, c in PIECES_PC])
    res = ""
    for titre, items in RESSOURCES:
        res += f'<div class="note"><h3>{e(titre)}</h3><ul class="res-list">' + "".join(f"<li>{lien('ressources/' + f, l)}</li>" for f, l in items) + "</ul></div>"
    body = f'''
<section class="hero-band">
  <div class="wrap hero-split">
    <div class="hero-text">
      <p class="eyebrow">Projet 2 · Terminale TEB-AA · 5 semaines · 4/01 → 5/02/2027</p>
      <h1>Villa DUPONT, Quillan</h1>
      <p class="lead">Vous êtes assistant(e) dans une agence de maîtrise d'œuvre. M. et Mme DUPONT veulent faire construire leur maison de plain-pied avec garage. L'agence prépare le permis de construire : trois pôles y travaillent en même temps et s'échangent leurs résultats.</p>
      <p class="problematique">« Comment constituer un dossier de permis de construire complet, cohérent et conforme au PLU ? »</p>
    </div>
    <figure class="planche">
      <img src="../assets/img/villa-facade-est.jpg" alt="Esquisse de la façade Est de la villa">
      <figcaption><span class="mono">ESQ02</span><span>Esquisse · façade Est</span></figcaption>
    </figure>
  </div>
  <div class="wrap">
    <dl class="titleblock">
      <div><dt>Terrain</dt><dd>{e(PROJET["parcelles"])} · {e(PROJET["surface"])}</dd></div>
      <div><dt>Zonage</dt><dd>Zone {e(PROJET["zone"])} du PLUi</dd></div>
      <div><dt>Objectif</dt><dd>Dossier de permis de construire complet</dd></div>
      <div><dt>Rendu</dt><dd>{e(PROJET["rendu"])}</dd></div>
    </dl>
  </div>
</section>
<section class="wrap section">
  <div class="section-head"><span class="section-num mono">01</span><h2>Les trois pôles de l'agence</h2></div>
  <p class="section-lead">Dans l'ordre de la semaine : U21 le lundi, U23 le jeudi, U22 le vendredi. Chaque pôle utilise ce que le précédent lui a transmis.</p>
  <div class="poles">{poles}</div>
</section>
<section class="wrap section">
  <div class="section-head"><span class="section-num mono">02</span><h2>Planning</h2></div>
  <p class="section-lead">Cliquez sur une séance pour l'ouvrir. La semaine en cours est surlignée. Semaines A : vendredi 4 h ; semaines B : vendredi 3 h.</p>
  {plan}
</section>
<section class="wrap section two-col">
  <div>
    <div class="section-head"><span class="section-num mono">03</span><h2>Échanges entre pôles</h2></div>
    <p class="section-lead">Une transmission en retard bloque le pôle suivant. Les fichiers se déposent dans le dossier partagé de la classe.</p>
    {ech}
  </div>
  <div>
    <div class="section-head"><span class="section-num mono">04</span><h2>Pièces du permis</h2></div>
    <p class="section-lead">Le rendu du 5 février rassemble ces pièces, dans l'ordre du bordereau du Cerfa.</p>
    {pc}
  </div>
</section>
<section class="wrap section">
  <div class="section-head"><span class="section-num mono">05</span><h2>Ressources à télécharger</h2></div>
  <p class="section-lead">Les mêmes ressources sont proposées dans chaque séance, au moment où elles servent.</p>
  <div class="res-grid">{res}</div>
</section>
<section class="wrap section">
  <div class="section-head"><span class="section-num mono">06</span><h2>Comment travailler avec les fiches</h2></div>
  <div class="how">
    <div><p class="how-num mono">1</p><p>Saisissez votre <b>nom et prénom</b> en haut de la séance : ils apparaissent sur vos PDF.</p></div>
    <div><p class="how-num mono">2</p><p>Remplissez les fiches <b>directement dans la page</b>. Tout reste enregistré sur le poste, même si vous fermez la page.</p></div>
    <div><p class="how-num mono">3</p><p>En fin de séance, cliquez sur <b>Télécharger mon travail (PDF)</b> : un document propre, à votre nom.</p></div>
    <div><p class="how-num mono">4</p><p>Déposez le PDF dans <span class="mono">03_Livrables</span> et, s'il est attendu par un autre pôle, dans le dossier partagé.</p></div>
  </div>
</section>'''
    return doc("Villa DUPONT – Projet Terminale TEB-AA", body, "index.html")


# ------------------------------------------------------------------ dossier client
def page_dossier():
    prog = fiches.tableau(["Local", "Surface souhaitée", "Exigences du client"], [(e(a), f'<span class="mono">{e(b)}</span>', e(c)) for a, b, c in PROGRAMME])
    desc = fiches.tableau(["Ouvrage", "Description"], [
        ["Fondations", "Semelles filantes en béton armé, à confirmer par l'étude géotechnique"],
        ["Plancher bas", "Dallage BA 12 cm sur terre-plein, isolant PU 8 cm sous chape, chape 5 cm, carrelage collé (pièces de vie et pièces humides), parquet flottant (chambres)"],
        ["Garage", "Dallage BA 12 cm, finition quartz, non chauffé"],
        ["Murs extérieurs", "Enduit sur isolant 15 cm (ITE) / brique 20 cm / doublage isolant sur ossature 48 mm + plaque de plâtre"],
        ["Murs du garage", "Enduit sur isolant 15 cm / brique 20 cm apparente côté garage"],
        ["Mur garage / logement", "Brique 20 cm / doublage isolant 48 mm + plaque de plâtre côté logement"],
        ["Cloisons", "Plaques de plâtre sur ossature 48 mm (72 mm), BA13 et laine minérale ; hydrofuges dans les pièces humides"],
        ["Charpente, couverture", "Fermettes bois, toiture 4 pentes à 30 %, tuiles de teinte terre cuite, débord de 50 cm"],
        ["Isolation de la toiture", "Combles perdus : isolant soufflé 30 cm sur plafond en plaque de plâtre"],
        ["Eaux pluviales", "Gouttières et descentes fermées, raccordées à un dispositif de gestion à la parcelle"],
        ["Menuiseries extérieures", "Aluminium, double vitrage, volets roulants à coffres intégrés, porte de garage sectionnelle"],
        ["Chauffage, ECS", "Pompe à chaleur air/eau, plancher chauffant basse température, ballon thermodynamique"],
        ["Ventilation", "VMC simple flux hygroréglable type B"],
        ["Abords", "Allée d'accès, terrasse, espaces verts engazonnés et plantés, clôture grillagée doublée d'une haie, portail coulissant"]])
    bet = fiches.tableau(["Donnée", "Valeur"], [["Zone climatique", "H3"], ["Altitude", "&lt; 400 m"], ["Surface de référence (Sréf)", "à reporter depuis votre calcul"],
                                                ["Bbio du projet", "58 points"], ["Bbio max", "63 points"], ["Cep,nr du projet", "48 kWhep/m².an"],
                                                ["Degrés-heures d'inconfort (DH)", "420 °C.h"], ["DH max", "1 250 °C.h"]])
    hyp = fiches.tableau(["Hypothèse", "Valeur retenue"], [["Topographie", "Terrain considéré comme plat"], ["Terrain naturel (TN)", "-0,04 m par rapport au sol fini du RdC (±0,00)"],
                                                          ["Accès", "Par l'avenue Maurice Sarraut (à repérer sur le plan cadastral)"],
                                                          ["Réseaux", "Eau potable, assainissement collectif, électricité, télécom en limite de terrain"],
                                                          ["Eaux pluviales", "Pas de réseau public : gestion à la parcelle"],
                                                          ["Sol", "Étude géotechnique à faire réaliser par le maître d'ouvrage"],
                                                          ["Pollution des sols", "Terrain non concerné par un secteur d'information sur les sols"]])
    body = f'''
<section class="hero-band">
  <div class="wrap hero-split">
    <div class="hero-text">
      <p class="eyebrow">Données d'entrée · commun aux trois pôles</p>
      <h1>Dossier client</h1>
      <p class="lead">M. et Mme DUPONT, couple avec trois enfants, ont acquis un terrain de deux parcelles contiguës à Quillan. Ils souhaitent une maison de plain-pied, lumineuse, ouverte sur le jardin, adaptée à leur vie future : aucune marche entre les pièces.</p>
      <p class="problematique">Les analyses (règles du PLU, risques, surfaces, conformité) ne sont pas données : c'est à vous de les réaliser.</p>
    </div>
    <figure class="planche">
      <img src="../assets/img/villa-plan-rdc.jpg" alt="Esquisse du plan du rez-de-chaussée">
      <figcaption><span class="mono">ESQ01</span><span>Esquisse · plan du RdC</span></figcaption>
    </figure>
  </div>
</section>
<section class="wrap section two-col">
  <div>
    <h2>Le terrain</h2>
    <dl class="kv kv-block">
      <div><dt>Adresse</dt><dd>{e(PROJET["adresse"])}</dd></div>
      <div><dt>Cadastre</dt><dd>Section AD, parcelles 276 (1 271 m²) et 277 (1 278 m²)</dd></div>
      <div><dt>Propriétaire</dt><dd>M. et Mme DUPONT (les deux parcelles)</dd></div>
      <div><dt>Urbanisme</dt><dd>{e(PROJET["plu"])}, zone UB</dd></div>
      <div><dt>Occupation</dt><dd>Terrain nu, non bâti</dd></div>
    </dl>
  </div>
  <div>
    <h2>Souhaits architecturaux</h2>
    {fiches.ul(["Toiture à 4 pentes en tuiles, conforme aux règles de la commune", "Façades enduites en deux teintes : gris clair et gris anthracite",
                "Menuiseries de teinte gris anthracite, volets roulants à coffres intégrés", "Jardin le plus végétalisé possible, clôture discrète, portail coulissant",
                "Maison économe en énergie, chauffage par pompe à chaleur"])}
    <p class="small">Ces souhaits doivent être confrontés au PLU : certains pourraient ne pas être autorisés.</p>
  </div>
</section>
<section class="wrap section"><h2>Programme</h2><p class="section-lead">Surfaces indicatives, à comparer aux surfaces réellement obtenues dans l'esquisse.</p>{prog}</section>
<section class="wrap section two-col">
  <div><h2>Hypothèses de travail</h2>{hyp}</div>
  <div><h2>Données du bureau d'études thermiques</h2><p class="section-lead">Valeurs fictives à visée pédagogique, pour l'attestation RE2020.</p>{bet}</div>
</section>
<section class="wrap section"><h2>Descriptif sommaire des ouvrages</h2>{desc}</section>
<section class="wrap section two-col">
  <div>
    <h2>Conventions de nommage</h2>
    <dl class="kv kv-block">
      <div><dt>Maquette</dt><dd class="mono">TEBAA_NOM_Prenom_Villa.rvt</dd></div>
      <div><dt>Pièces PDF</dt><dd class="mono">NOM_Prenom_PC02_Plan-de-masse.pdf</dd></div>
      <div><dt>Fiches</dt><dd class="mono">VILLA_U21_Seance-2_Travail_NOM_Prenom.pdf</dd></div>
      <div><dt>Indice</dt><dd>A à la création, puis B, C… à chaque modification transmise</dd></div>
    </dl>
  </div>
  <div>
    <h2>Arborescence de votre dossier</h2>
<pre class="tree mono">NOM_Prenom_Villa/
├─ 01_Ressources/
├─ 02_Maquette/
└─ 03_Livrables/
   ├─ U21/
   ├─ U22/
   └─ U23/</pre>
  </div>
</section>
<section class="wrap section">
  <h2>Registre des modifications</h2>
  <p class="section-lead">Tenu par chaque élève : toute modification transmise d'un pôle à l'autre y figure.</p>
  <div class="fiche" data-titre="Registre des modifications">{fiches.page_id("v-dossier") or ""}{fiches.liste("", ["Indice", "Date", "Pôle émetteur", "Pièce concernée", "Modification"], n=3, exemple=["A", "08/01", "U22", "Maquette", "Création à partir de l'esquisse"])}</div>
</section>'''
    return doc("Dossier client – Villa DUPONT", body, "dossier.html")


def build():
    pages = {"index.html": page_index(), "dossier.html": page_dossier()}
    for u in ("u21", "u22", "u23"):
        pages[f"{u}.html"] = page_pole(u)
        for s in ALL[u]:
            pages[s["fichier"]] = page_seance(s)
    for f, html_ in pages.items():
        with open(os.path.join(ROOT, f), "w", encoding="utf-8") as fh:
            fh.write(html_)
    return len(pages)


if __name__ == "__main__":
    print(build(), "pages")
