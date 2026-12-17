import re
# -*- coding: utf-8 -*-
"""Site de la classe Terminale Bac Pro TEB-AA.

    python3 build.py

Génère :
  index.html          accueil de la classe (projets, prochaine séance)
  mdqb/               projet Maison de quartier Bagatelle (U22)
  villa/              projet Villa DUPONT (généré par villa/build.py)

Pour modifier un contenu : changer les données ci-dessous, puis relancer le script.
Les fichiers lourds (plans, CCTP, maquettes) restent sur le Drive : coller les liens dans DRIVE.
"""
import os, html, importlib.util, hashlib

ROOT = os.path.dirname(os.path.abspath(__file__))
e = html.escape

# =====================================================================
# LIENS DRIVE — coller ici les liens de partage (laisser "" si pas prêt)
# =====================================================================
DRIVE = {
    "mdqb_dossier": "",       # dossier Drive complet du projet MDQB
    "mdqb_plans": "https://drive.google.com/drive/folders/1UXOqW2vhD6NeYxaaRi0MgC9dU_xTkAI4?usp=sharing",         # PDF : 05 plan RDC, 06 coupes, 07 façades, 09 axonométries
    "mdqb_dwg": "https://drive.google.com/drive/folders/1UXOqW2vhD6NeYxaaRi0MgC9dU_xTkAI4?usp=sharing",           # DWG : MDQB-RDC 1-50, MDQB-COUPE A-A
    "mdqb_cctp": "https://drive.google.com/drive/folders/1TS-9cxZoPV3If0CxvfkYHG1uH3xUf70Y?usp=drive_link",          # CCTP lots 03, 06, 07, 08
    "mdqb_maquette": "https://drive.google.com/drive/folders/1VJixy9ycNWsSFWpldeWZAxLlIw09SQsr?usp=drive_link",      # maquette clos-couvert .rvt + .ifc
    "mdqb_depot": "https://drive.google.com/drive/folders/17vgysIBmHUOe19bt6wQwBU5UmCSaGpYS?usp=sharing",         # dossier de dépôt des livrables élèves
    "mdqb_cartouche": "",        # modèle de cartouche rempli (PDF) — fourni par Kevin
    "mdqb_cartouches": "https://drive.google.com/drive/folders/1ThHgniPoX8GLsnOI0EEJ1Wh8B_U02dEq?usp=sharing",  # familles Revit de cartouche A0 et A3
    "mdqb_reperage_d01": "https://drive.google.com/file/d/1BHeRK7oN5nDuECZbbfNdFnpNMvulc6xy/view?usp=sharing",  # feuille D01 : repérage du détail D1 (ressource S5 C)
    "mdqb_detail_exemple": "",   # exemple de détail A3 (PDF) — fourni par Kevin
}

# =====================================================================
# CLASSE ET PROJETS
# =====================================================================
CLASSE = {
    "titre": "Terminale TEB-AA",
    "sous_titre": "Bac Pro Technicien d'études du bâtiment · option B Assistant en architecture",
}

PROJETS = [
    {"slug": "mdqb", "titre": "Maison de quartier Bagatelle", "code": "MDQB",
     "statut": "En cours", "debut": "2026-11-13", "fin": "2026-12-18", "periode": "13/11 → 18/12/2026", "unite": "U22 · Production BIM",
     "resume": "Compléter la maquette clos-couvert d'un ERP avec le second œuvre, puis produire les plans du dossier PRO.",
     "image": "assets/img/mdqb-perspective.jpg", "alt": "Perspective de la maison de quartier Bagatelle", "nb": 5},
    {"slug": "villa", "titre": "Villa DUPONT, Quillan", "code": "VILLA",
     "statut": "À venir", "debut": "2027-01-04", "fin": "2027-02-05", "periode": "04/01 → 05/02/2027", "unite": "U21 · U22 · U23",
     "resume": "Dossier de permis de construire d'une maison individuelle : trois pôles en parallèle, fiches à remplir en ligne et PDF à votre nom.",
     "image": "assets/img/villa-facade-est.jpg", "alt": "Esquisse de la façade Est de la villa", "nb": 15,
     "dates": "2027-01-04 2027-01-07 2027-01-08 2027-01-11 2027-01-14 2027-01-15 2027-01-18 2027-01-21 2027-01-22 2027-01-25 2027-01-28 2027-01-29 2027-02-01 2027-02-04 2027-02-05"},
]

# =====================================================================
# PROJET MDQB
# =====================================================================
MDQB = {
    "moa": "Mairie de Toulouse, Direction Bâtiments et Énergies",
    "adresse": "Impasse du Bachaga Boualam, 31100 Toulouse",
    "programme": "Maison de quartier : 4 salles polyvalentes, bureau, rangements, cuisine, sanitaires, locaux techniques",
    "type": "ERP en rez-de-chaussée",
    "phase": "Passage de l'APD au dossier PRO",
    "rendu": "Vendredi 18 décembre 2026",
    "situation": ("Vous êtes assistant(e) au service Programmation & Architecture de la Mairie de Toulouse, "
                  "maître d'œuvre de la maison de quartier Bagatelle. Le clos-couvert (structure, enveloppe, toiture, "
                  "menuiseries extérieures) est modélisé. Les CCTP des lots de second œuvre sont rédigés, mais la maquette "
                  "ne les intègre pas encore."),
    "mission": ("Compléter la maquette avec le second œuvre (doublages, cloisons, portes, sols, faux plafonds), puis éditer "
                "le plan plâtrerie n°5 et le plan plafond n°6 auxquels renvoie le CCTP du lot 07."),
    "problematique": ("Comment compléter une maquette clos-couvert pour qu'elle décrive fidèlement le second œuvre "
                      "prescrit par le CCTP et produise les plans d'aménagement du dossier PRO ?"),
}

COMPETENCES = [
    ("C2.3", "Proposer une solution à un problème identifié", [
        "Les solutions sont argumentées et respectent les contraintes techniques et réglementaires",
        "La description de la solution est explicite et complète",
        "Les effets de la solution sur le projet sont identifiés"]),
    ("C3.4", "Traduire graphiquement une solution technique et architecturale", [
        "Les techniques de représentation sont maîtrisées, du croquis à la maquette",
        "La représentation est précise et pertinente",
        "Le type de représentation et l'outil sont adaptés au document",
        "Les normes de représentation sont respectées"]),
]

NOMMAGE = [
    ("Maquette", "TEBAA_MDQB_NOM_Prenom.rvt"),
    ("Export IFC", "TEBAA_MDQB_NOM_Prenom.ifc"),
    ("Feuille PDF", "MDQB_NOM_Prenom_P05_Plan-RDC.pdf"),
    ("Détail à main levée (scan ou photo)", "MDQB_NOM_Prenom_D1_Detail-main-levee.pdf"),
    ("Tableau", "MDQB_NOM_Prenom_S1_Types.csv"),
]

ARBO = """NOM_Prenom_MDQB/
├─ 01_Ressources/     (copie locale du Drive)
├─ 02_Maquette/       (.rvt, .ifc)
└─ 03_Livrables/
   ├─ S1/  S2/  S3/  S4/
   └─ S5_Rendu/"""

# Séances : chaque "partie" = (durée, titre, contenu HTML)
# Les blocs interactifs : FORM_IDENTITE, MATRICE_MAQUETTE, TABLE_TYPES (définis plus bas)

from acquis_mdqb import ACQUIS
from memos_methodes import methode_memo
import encadres as EN

def md(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", e(t))

def bloc_acquis(n, pid):
    def col(kind, titre):
        items = [(i, md(t)) for i, (k, t, _) in enumerate(ACQUIS[n]) if k == kind]
        lis = "".join(f'<li><label><input type="checkbox" data-store="{pid}-acq-{i}"> <span>{t}</span></label></li>' for i, t in items)
        return f'<div><p class="label">{titre}</p><ul class="todo">{lis}</ul></div>'
    return (f'<section class="acquis"><h2>À la fin de la séance, je suis capable de…</h2>'
            f'<p class="acquis-aide">C\'est ce qui sera vérifié. Cochez chaque ligne quand vous en êtes capable ; la fiche synthèse reprend ces acquis.</p>'
            f'<div class="acquis-cols">{col("S", "Savoirs")}{col("F", "Savoir-faire")}</div></section>')

def drive_items(pairs):
    """Liste de ressources Drive : les liens pas encore renseignés ne sont pas affichés."""
    return "".join(f"<li>{drive(k, l)}</li>" for k, l in pairs if DRIVE.get(k, "x"))

def drive(key, label):
    url = DRIVE.get(key, "")
    if url:
        return f'<a class="res-link" href="{e(url)}" target="_blank" rel="noopener">{e(label)}</a>'
    return f'<span class="res-link is-missing" title="Lien Drive à ajouter">{e(label)}</span>'

def ul(items, cls="list"):
    return f'<ul class="{cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def checklist(page_id, items):
    lis = "".join(
        f'<li><label><input type="checkbox" data-store="{page_id}-chk-{i}"> <span>{t}</span></label></li>'
        for i, t in enumerate(items))
    return f'<ul class="todo">{lis}</ul>'

# ---------------------------------------------------------------------
# Mémos Revit (fichiers HTML autonomes dans memos-revit/, ajoutés au fil des besoins)
# ---------------------------------------------------------------------
MEMOS = [
    {"num": "01", "fichier": "01-naviguer.html", "titre": "Naviguer dans une maquette Revit",
     "sous": "Ouvrir les vues, se déplacer et identifier un élément", "chemin": ["Arborescence du projet", "Vues"],
     "seances": [("MDQB S1", "mdqb/s1.html"), ("Villa U22 S1", "villa/u22-s1.html")]},
    {"num": "02", "fichier": "02-importer-dwg.html", "titre": "Importer un fichier DWG",
     "sous": "Mettre un plan AutoCAD en fond de plan dans Revit", "chemin": ["Insérer", "Importer", "Importer CAO"],
     "seances": [("MDQB S2", "mdqb/s2.html"), ("Villa U22 S1", "villa/u22-s1.html")]},
    {"num": "03", "fichier": "03-creer-type-mur.html", "titre": "Créer un type de mur",
     "sous": "Exemple : cloison 72/48 (plaque + isolant + plaque)", "chemin": ["Architecture", "Mur", "Modifier le type"],
     "seances": [("MDQB S2", "mdqb/s2.html"), ("Villa U22 S1", "villa/u22-s1.html")]},
    {"num": "04", "fichier": "04-mur-entre-niveaux.html", "titre": "Modéliser un mur entre deux niveaux",
     "sous": "Du Niveau 0 au Niveau 1, avec une hauteur liée aux niveaux", "chemin": ["Architecture", "Mur", "Hauteur : Niveau 1"],
     "seances": [("MDQB S3", "mdqb/s3.html"), ("Villa U22 S1", "villa/u22-s1.html")]},
    {"num": "05", "fichier": "05-placer-porte.html", "titre": "Placer une porte dans une cloison",
     "sous": "Exemple : porte intérieure 0,73 × 2,04 m dans la cloison 72/48", "chemin": ["Architecture", "Porte"],
     "seances": [("MDQB S3", "mdqb/s3.html"), ("Villa U22 S2", "villa/u22-s2.html")]},
    {"num": "06", "fichier": "06-feuille-a3.html", "titre": "Mettre en page une feuille A3",
     "sous": "Exemple : plan de repérage plafond au 1/100 sur une feuille A3", "chemin": ["Vue", "Feuille"],
     "seances": [("MDQB S5", "mdqb/s5.html"), ("Villa U22 S4", "villa/u22-s4.html")]},
    {"num": "07", "fichier": "07-coter-etiqueter.html", "titre": "Coter et étiqueter un plan",
     "sous": "Chaîne de cotes intérieure et étiquettes de type sur le plan du RDC", "chemin": ["Annoter", "Alignée", "Étiqueter par catégorie"],
     "seances": [("MDQB S5", "mdqb/s5.html"), ("Villa U22 S3", "villa/u22-s3.html")]},
    {"num": "08", "fichier": "08-export-ifc.html", "titre": "Exporter la maquette au format IFC",
     "sous": "Livrer la maquette aux partenaires (BET, entreprises)", "chemin": ["Fichier", "Exporter", "IFC"],
     "seances": [("MDQB S5", "mdqb/s5.html"), ("Villa U22 S5", "villa/u22-s5.html")]},
    {"num": "09", "fichier": "09-export-pdf.html", "titre": "Exporter un plan en PDF",
     "sous": "Exemple : feuille P05 (A0)", "chemin": ["Fichier", "Exporter", "PDF"],
     "seances": [("MDQB S5", "mdqb/s5.html"), ("Villa U22 S4", "villa/u22-s4.html")]},
]
MEMO = {m["num"]: m for m in MEMOS}

def lien_memo(num, depth=1):
    m = MEMO[num]
    return (f'<a class="memo-link" href="{"../" * depth}memos-revit/{m["fichier"]}" target="_blank" rel="noopener">'
            f'<span class="memo-link-num mono">MÉMO {m["num"]}</span> ▶ {e(m["titre"])}</a>')

# ---------------------------------------------------------------------
# Grilles d'évaluation par compétences (sans note visible), une par séance
# ---------------------------------------------------------------------
COMP_LIB = {"C2.3": "Proposer une solution à un problème identifié",
            "C3.4": "Traduire graphiquement une solution technique et architecturale"}
NIVEAUX = [("Aucune maîtrise", "< 25 %"), ("Peu de maîtrise", "< 50 %"), ("Maîtrise partielle", "< 75 %"), ("Maîtrise totale", "> 75 %")]
GRILLES = {
 1: [("C2.3", "La fiche d'identité est complète et chaque réponse est justifiée par sa source (plan, CCTP)"),
     ("C2.3", "Le croquis du plan et de la coupe est lisible, coté depuis le sol fini, avec les lots repérés en couleur"),
     ("C2.3", "Chaque article de CCTP est traduit en type : code, composition, épaisseur totale")],
 2: [("C3.4", "La maquette est enregistrée au bon nom et les vues de travail sont organisées"),
     ("C3.4", "Le DWG est lié, calé sur deux points et épinglé"),
     ("C3.4", "Les types de murs, sols et plafonds sont conformes au tableau des types ; le paramètre « Lot CCTP » est renseigné")],
 3: [("C2.3", "La cloison et la porte choisies sont adaptées au local (coupe-feu, sanitaires, local technique) et justifiées"),
     ("C3.4", "Les cloisons sont modélisées au nu fini et à la hauteur prescrite"),
     ("C3.4", "Les portes et châssis sont insérés, leur lot est renseigné, les largeurs de passage ERP sont respectées"),
     ("C3.4", "La maquette est contrôlée par superposition au DWG et en coupe")],
 4: [("C3.4", "Les sols et les faux plafonds sont modélisés par local, à la bonne HSFP"),
     ("C3.4", "Les pièces sont créées, nommées comme sur le plan et étiquetées avec leur surface"),
     ("C3.4", "La nomenclature des finitions est créée et exportée vers Excel"),
     ("C3.4", "Les écarts de surface supérieurs à 0,5 m² sont justifiés")],
 5: [("C2.3", "Les types de parois et de plafonds sont conformes au CCTP"),
     ("C2.3", "Les choix coupe-feu et acoustiques sont cohérents avec les locaux"),
     ("C2.3", "Les incohérences du dossier sont relevées et une solution est proposée"),
     ("C3.4", "La maquette du second œuvre est complète et juste ; les pièces et surfaces sont conformes"),
     ("C3.4", "La feuille P05 est complète : plan plâtrerie n°5 coté, plan plafond n°6 et repérage des sols légendés"),
     ("C3.4", "Les feuilles sont au bon format (plan au 1/50 sur A0, détail sur A3), mises en page (cartouche, échelle, indice, Nord) et exportées au bon nom"),
     ("C3.4", "Le détail à main levée au 1/10 est juste : matériaux désignés, couches cotées")],
}

def grille_competences(n, pid):
    lignes = GRILLES.get(n)
    if not lignes:
        return ""
    head = "".join(f'<th scope="col" class="c niv">{e(t)}<span>{e(p)}</span></th>' for t, p in NIVEAUX)
    rows, prev = "", None
    for i, (c, ind) in enumerate(lignes):
        suite = c == prev
        comp = (f'<th scope="row" class="comp{" suite" if suite else ""}"><span class="mono">{c}</span>'
                f'{"" if suite else " " + e(COMP_LIB[c])}</th>')
        prev = c
        cases = "".join(f'<td class="c"><input type="radio" name="{pid}-gr{i}" value="{k}" data-store="{pid}-gr-{i}" '
                        f'aria-label="{e(ind)} : {e(t)}"></td>' for k, (t, _) in enumerate(NIVEAUX))
        rows += f'<tr>{comp}<td>{e(ind)}</td>{cases}</tr>'
    titre = next((x["titre"] for x in SEANCES if x["n"] == n), "")
    depot = DRIVE.get("mdqb_depot", "")
    lien_depot = f'<a class="btn btn-ghost" href="{e(depot)}" target="_blank" rel="noopener">Déposer sur le Drive</a>' if depot else ""
    outils = f'''<div class="autoeval-bar">
    <ol class="autoeval-steps"><li>Je me positionne honnêtement sur chaque indicateur.</li><li>J'exporte ma grille en PDF.</li><li>Je la dépose sur le Drive : l'enseignant la compare à son contrôle.</li></ol>
    <div class="eleve-fields">
      <label>Nom <input type="text" data-store="eleve-nom" autocomplete="family-name"></label>
      <label>Prénom <input type="text" data-store="eleve-prenom" autocomplete="given-name"></label>
    </div>
    <div class="actions"><button type="button" class="btn" data-autoeval-export>Exporter mon autoévaluation (PDF)</button>{lien_depot}</div>
  </div>
  <script src="../assets/autoeval.js?v={asset_v()}" defer></script>'''
    return f'''<section class="wrap section grille-comp" data-projet="MDQB" data-seance="{n}" data-pid="{pid}" data-titre="{e(titre)}">
  <h2>Grille d'autoévaluation par compétences</h2>
  <p class="section-lead">Pour chaque indicateur, je me positionne. L'enseignant fait ensuite son propre contrôle : la comparaison des deux grilles sert à adapter les prochaines séances.</p>
  <div class="table-fit"><table class="data grille-c">
    <colgroup><col class="g-comp"><col class="g-ind"><col class="g-niv"><col class="g-niv"><col class="g-niv"><col class="g-niv"></colgroup>
    <thead><tr><th scope="col">Compétence</th><th scope="col">Indicateur de réussite</th>{head}</tr></thead>
    <tbody>{rows}</tbody></table></div>
  {outils}
</section>'''

def methode(titre, contenu, memo=None):
    lien = f'<p class="memo-in">{lien_memo(memo)}</p>' if memo else ""
    return f'<details class="methode"><summary>Méthode · {e(titre)}</summary><div>{lien}{contenu}</div></details>'

# ---------------------------------------------------------------------
# Blocs interactifs de la S1
# ---------------------------------------------------------------------
IDENTITE = [
    ("moa", "Maître d'ouvrage"),
    ("moe", "Maître d'œuvre et bureau d'études (BET)"),
    ("adresse", "Adresse du projet"),
    ("usage", "Usage du bâtiment"),
    ("erp", "Type d'ERP (lettre, à justifier par l'usage)"),
    ("niveaux", "Nombre de niveaux"),
    ("hsp", "Hauteur sous plafond brute"),
    ("structure", "Structure porteuse (matériaux)"),
    ("toiture", "Type de toiture"),
    ("lots", "Lots du marché (numéro et intitulé)"),
    ("phase", "Phase des CCTP fournis et date d'indice"),
]

def form_identite():
    rows = ""
    for k, lab in IDENTITE:
        tag = "textarea" if k == "lots" else "input"
        field = (f'<textarea id="id-{k}" data-store="s1-id-{k}" rows="3"></textarea>' if tag == "textarea"
                 else f'<input id="id-{k}" type="text" data-store="s1-id-{k}">')
        rows += f'<div class="field"><label for="id-{k}">{e(lab)}</label>{field}</div>'
    locaux = '''<div class="sous-bloc"><p class="label">Liste des locaux (nom et surface relevés sur le plan RDC)</p>
<div class="table-scroll"><table class="data editable compact" id="locaux" data-store="s1-locaux" data-cols="2" data-rows="6">
<thead><tr><th scope="col">Local</th><th scope="col">Surface (m²)</th><th scope="col"><span class="sr">Supprimer</span></th></tr></thead><tbody></tbody></table></div>
<div class="actions"><button type="button" class="btn" data-action="add-row" data-target="locaux">+ Ajouter un local</button></div></div>'''
    return f'<div class="form-grid">{rows}</div>' + locaux

MAQUETTE_ELEMENTS = [
    ("Poteaux et poutres béton", "01 Gros œuvre"),
    ("Murs extérieurs", "01 Gros œuvre"),
    ("Toiture-terrasse, acrotères", "01 / 02"),
    ("Menuiseries extérieures", "04 Menuiserie alu"),
    ("Doublages des murs", "07 Plâtrerie"),
    ("Cloisons intérieures", "07 Plâtrerie"),
    ("Portes et châssis intérieurs", "06 Menuiserie bois"),
    ("Sols finis (carrelage)", "03 Carrelage"),
    ("Faux plafonds", "07 Plâtrerie"),
    ("Pièces (nom, surface)", "—"),
]

def matrice_maquette():
    head = "<tr><th scope=\"col\">Élément</th><th scope=\"col\">Lot</th><th scope=\"col\">Présent</th><th scope=\"col\">Partiel</th><th scope=\"col\">Absent</th><th scope=\"col\">Remarque</th></tr>"
    rows = ""
    for i, (el, lot) in enumerate(MAQUETTE_ELEMENTS):
        radios = "".join(
            f'<td class="c"><input type="radio" name="mq{i}" value="{v}" data-store="s1-mq-{i}" aria-label="{e(el)} : {v}"></td>'
            for v in ("présent", "partiel", "absent"))
        rows += (f'<tr><th scope="row">{e(el)}</th><td class="mono small">{e(lot)}</td>{radios}'
                 f'<td><input type="text" data-store="s1-mq-rq-{i}" aria-label="Remarque {e(el)}"></td></tr>')
    return f'<div class="table-scroll"><table class="data matrice"><thead>{head}</thead><tbody>{rows}</tbody></table></div>'

TYPES_COLS = ["Code type Revit", "Lot", "Art. CCTP", "Composition (de l'extérieur vers l'intérieur)", "Épaisseur (mm)"]
TYPES_EXEMPLE = ["DBL-BA13-COLLE", "07", "2.1", "Plots de MAP + 1 plaque BA13", "≈ 13 + plots"]

def table_types():
    th = "".join(f'<th scope="col">{e(c)}</th>' for c in TYPES_COLS) + '<th scope="col"><span class="sr">Supprimer</span></th>'
    ex = "".join(f"<td>{e(c)}</td>" for c in TYPES_EXEMPLE) + "<td></td>"
    return f'''<div class="table-fit"><table class="data editable fit" id="types" data-store="s1-types" data-cols="{len(TYPES_COLS)}">
<thead><tr>{th}</tr></thead>
<tbody><tr class="exemple">{ex}</tr></tbody></table></div>
<div class="actions">
  <button type="button" class="btn" data-action="add-row" data-target="types">+ Ajouter une ligne</button>
  <button type="button" class="btn btn-ghost" data-action="export-csv" data-target="types" data-file="MDQB_NOM_Prenom_S1_Types.csv">Télécharger pour Excel (.csv)</button>
</div>'''

# ---------------------------------------------------------------------
# Les séances
# ---------------------------------------------------------------------
SEANCES = [
  {"n": 1, "img": "mdqb-photo.jpg", "date": "2026-11-13", "jour": "Ven. 13/11", "duree": "4 h", "type": "TD 01",
   "titre": "Découvrir le projet : quoi modéliser, et où ?",
   "prob": "Que faut-il ajouter à la maquette de l'architecte, et où ?",
   "eval": "Formative",
   "situation": "L'architecte vous confie le dossier. Avant de toucher à la maquette, il veut savoir si vous avez compris le projet, ce qui est déjà modélisé, et ce que demandent les CCTP du second œuvre.",
   "donne": [("mdqb_plans", "Plans PDF (RDC, coupes, façades, axonométries)"), ("mdqb_cctp", "CCTP"),
             ("mdqb_maquette", "Maquette clos-couvert (.rvt et .ifc)")],
   "parties": [
     ("15 min", "Lancement", "<p>Présentation du projet, de la séquence et du rendu du 18/12. Créez votre arborescence de dossiers (voir l'accueil du projet).</p>"),
     ("45 min", "A · Fiche d'identité du projet",
      "<p>À l'aide des plans et des pages de garde des CCTP, complétez la fiche. Vos réponses restent enregistrées sur ce poste ; imprimez-la en PDF à la fin.</p>"
      "{FORM_IDENTITE}"
      + "{M_ERP}"),
     ("45 min", "B · Ce que contient la maquette",
      "<p>Ouvrez la maquette clos-couvert dans Revit. Parcourez le plan du RDC, une coupe et la vue 3D. Pour chaque élément, indiquez s'il est modélisé.</p>"
      + methode_memo("01") +
      '<figure class="fig"><img src="../assets/img/mdqb-3d-clos-couvert.png" alt="Vue 3D Revit de la maquette clos-couvert" loading="lazy"><figcaption>La maquette fournie : vue 3D du clos-couvert</figcaption></figure>'
      "{MATRICE}"),
     ("60 min", "C · Croquis à main levée des niveaux",
      "<p>Sur une feuille A3, au crayon, sans règle graduée :</p>"
      + ul(["<b>Plan schématique du RDC</b> : murs, poteaux, noms des locaux.",
            "<b>Coupe schématique</b> passant par une salle polyvalente et un local à faux plafond bas : dalle, sol fini (±0,00), faux plafonds, plancher haut, toiture.",
            "<b>Cotez les hauteurs</b> : hauteur sous plafond brute, hauteurs sous faux plafond (HSFP) relevées dans le CCTP du lot 07.",
            "<b>Coloriez par lot</b> où ira chaque ouvrage, avec une légende."])
      + '<div class="legende-lots"><span class="lot l07">Rouge · cloisons et doublages (lot 07)</span><span class="lot l07fp">Bleu · faux plafonds (lot 07)</span>'
        '<span class="lot l03">Vert · sols carrelés (lot 03)</span><span class="lot l06">Marron · portes et châssis (lot 06)</span></div>'
      + "{M_CROQUIS}"),
     ("60 min", "D · Tableau des types de second œuvre",
      "<p>Lisez les articles ci-dessous et créez <b>un type par ligne</b> : code, lot, article, composition et épaisseur totale. Ce tableau sera votre cahier des charges pour modéliser en S2 à S4. La première ligne est un exemple.</p>"
      + ul(["<b>Lot 07</b> : articles 2.1 à 2.7 (doublages, cloisons), 2.9 à 2.12 (faux plafonds)",
            "<b>Lot 06</b> : articles 2.1 à 2.4 (portes, châssis, placards)",
            "<b>Lot 03</b> : articles 2.2 à 2.4 (carrelages)"])
      + "<p>Codes à utiliser : <span class=\"mono\">DBL-</span> doublage, <span class=\"mono\">CLO-</span> cloison, <span class=\"mono\">FP-</span> faux plafond, <span class=\"mono\">SOL-</span> sol, <span class=\"mono\">POR-</span> porte.</p>"
      "{TABLE_TYPES}{M_CCTP}{M_CLOISON}"),
     ("15 min", "Bilan", "<p>Mise en commun : quels ouvrages manquent dans la maquette ? Quelles incohérences avez-vous relevées entre les plans et les CCTP ?</p>"),
   ],
   "livrables": ["Fiche d'identité imprimée en PDF", "Croquis A3 (photo déposée sur le Drive)", "Tableau des types (.csv)"],
   "check": ["Fiche d'identité complète, sources vérifiées", "Matrice de la maquette remplie", "Plan et coupe schématiques, locaux nommés",
             "Hauteurs cotées sur la coupe", "Code couleur par lot et légende", "Un type par article du CCTP, épaisseurs calculées",
             "Fichiers nommés et déposés dans 03_Livrables/S1"]},

  {"n": 2, "img": "mdqb-3d-clos-couvert.png", "date": "2026-11-20", "jour": "Ven. 20/11", "duree": "3 h", "type": "TP 01",
   "titre": "Préparer la maquette : fond de plan et types de parois",
   "prob": "Comment préparer une maquette pour que le second œuvre s'y modélise juste du premier coup ?",
   "eval": "Formative",
   "situation": "Le tableau des types est validé. Vous préparez la maquette avant de modéliser : fond de plan calé, types créés, paramètre de lot.",
   "donne": [("mdqb_maquette", "Maquette clos-couvert (.rvt)"), ("mdqb_dwg", "DWG : RDC 1/50 et coupe A-A")],
   "parties": [
     ("15 min", "Lancement", "<p>Rappel Revit : enregistrer sous votre nom, organisation des vues, sauvegardes.</p>"),
     ("45 min", "A · Niveaux et fond de plan",
      ul(["Enregistrez la maquette sous <span class=\"mono\">TEBAA_MDQB_NOM_Prenom.rvt</span>.",
          "Contrôlez les niveaux et la hauteur sous plafond dans une coupe.",
          "Importez le DWG du RDC (ou liez-le s'il doit évoluer) : unités en mètres, positionnement manuel.",
          "Calez le DWG sur deux poteaux, puis <b>épinglez-le</b>."])
      + "{M_DWG}"),
     ("90 min", "B · Types de murs, sols et plafonds",
      ul(["Dupliquez un type de mur de base pour chaque ligne <span class=\"mono\">DBL-</span> et <span class=\"mono\">CLO-</span> de votre tableau.",
          "Éditez la structure : couches, matériaux, épaisseurs, fonction de chaque couche.",
          "Faites de même pour les types de sol (<span class=\"mono\">SOL-</span>) et de plafond (<span class=\"mono\">FP-</span>).",
          "Vérifiez que l'épaisseur totale de chaque type correspond au tableau."])
      + "{M_TYPES}"),
     ("30 min", "C · Paramètre « Lot CCTP »",
      ul(["Créez le paramètre partagé <span class=\"mono\">Lot CCTP</span> (texte, par type) pour les murs, sols, plafonds et portes.",
          "Renseignez-le pour chaque type créé (07, 06, 03)."])),
   ],
   "livrables": ["Maquette avec DWG calé, types créés, paramètre renseigné"],
   "check": ["Fichier enregistré au bon nom", "DWG lié, calé et épinglé", "Un type par ligne du tableau",
             "Épaisseurs conformes", "Paramètre Lot CCTP renseigné"]},

  {"n": 3, "img": "mdqb-3d-clos-couvert.png", "date": "2026-11-27", "jour": "Ven. 27/11", "duree": "4 h", "type": "TP 02",
   "titre": "Cloisonnement et menuiseries intérieures",
   "prob": "Quelle cloison et quelle porte pour chaque local ?",
   "eval": "Formative",
   "situation": "Vous modélisez le cloisonnement. Certains locaux techniques exigent des parois coupe-feu : le bon type doit être au bon endroit.",
   "donne": [("mdqb_plans", "Plan RDC (PDF)"), ("mdqb_cctp", "CCTP")],
   "parties": [
     ("15 min", "Lancement", "<p>Repérage des locaux à risque et des exigences de résistance au feu.</p>"),
     ("120 min", "A · Doublages et cloisons",
      ul(["Modélisez doublages et cloisons sur le fond DWG, ligne de justification adaptée (nu fini).",
          "Choisissez le type selon le local : coupe-feu ½ h, 1 h, 2 h, cloison des sanitaires, supports de cloisons mobiles.",
          "Réglez les hauteurs prescrites : sous plancher, sous faux plafond, ou faux plafond + 10 cm.",
          "Attachez les cloisons au niveau supérieur quand c'est demandé."]) + methode_memo("04")),
     ("75 min", "B · Portes et châssis",
      ul(["Insérez les portes coupe-feu, les portes à âme pleine et les châssis fixes (dimensions suivant plan).",
          "Vérifiez les largeurs de passage (accessibilité ERP).",
          "Renseignez le paramètre Lot CCTP."]) + methode_memo("05")),
     ("30 min", "C · Contrôle", ul(["Superposez la maquette et le DWG : aucun écart visible.", "Vérifiez une coupe par local technique."])),
   ],
   "livrables": ["Maquette indice B : cloisonnement et menuiseries intérieures"],
   "check": ["Tous les locaux fermés", "Types CF placés aux bons locaux", "Hauteurs conformes au CCTP",
             "Portes et châssis insérés", "Passages PMR vérifiés"]},

  {"n": 4, "img": "revit-nomenclature.png", "date": "2026-12-11", "jour": "Ven. 11/12", "duree": "4 h", "type": "TP 03",
   "titre": "Sols, faux plafonds, pièces et surfaces",
   "prob": "La maquette donne-t-elle les mêmes surfaces que le plan de l'architecte ?",
   "eval": "Formative",
   "situation": "Le cloisonnement est en place. Vous ajoutez les sols et les faux plafonds, puis vous contrôlez les surfaces.",
   "donne": [("mdqb_plans", "Plan RDC avec surfaces (PDF)"), ("mdqb_cctp", "CCTP")],
   "parties": [
     ("15 min", "Lancement", "<p>Rappel : sol fini, faux plafond, hauteur sous faux plafond.</p>"),
     ("90 min", "A · Sols et faux plafonds",
      ul(["Modélisez les sols finis par type de carrelage et par local.",
          "Modélisez les faux plafonds par type, à la HSFP prescrite.",
          "Contrôlez en coupe : faux plafond, plénum, plancher haut."])),
     ("75 min", "B · Pièces et surfaces",
      ul(["Créez et nommez les pièces, étiquette nom + surface.",
          "Éditez la nomenclature des pièces.",
          "Comparez avec les surfaces du plan architecte et justifiez chaque écart supérieur à 0,5 m²."])),
     ("60 min", "C · Nomenclature des finitions",
      ul(["Créez une nomenclature par pièce : sol, murs, plafond, HSFP.", "Exportez-la vers Excel."])
      + '<figure class="fig"><img src="../assets/img/revit-nomenclature.png" alt="Exemple de nomenclature Revit des portes" loading="lazy"><figcaption>Exemple : nomenclature des portes regroupée par type</figcaption></figure>'),
   ],
   "livrables": ["Maquette indice C", "Nomenclatures des pièces et des finitions"],
   "check": ["Sols et faux plafonds dans tous les locaux", "HSFP conformes", "Pièces nommées avec surface",
             "Écarts de surface justifiés", "Nomenclature exportée"]},

  {"n": 5, "img": "mdqb-perspective.jpg", "date": "2026-12-18", "jour": "Ven. 18/12", "duree": "3 h", "type": "Évaluation",
   "titre": "Rendu du dossier PRO",
   "prob": "Le dossier est-il prêt à être transmis aux entreprises ?",
   "eval": "Sommative",
   "situation": "L'architecte attend les plans de second œuvre pour le dossier PRO. Vous produisez les plans, les exports et un détail.",
   "donne": [("mdqb_cartouches", "Familles Revit de cartouche (A0 et A3)"), ("mdqb_reperage_d01", "Feuille D01 : repérage du détail D1 (PDF)"), ("mdqb_depot", "Dossier de dépôt du rendu")],
   "parties": [
     ("75 min", "A · Plans de repérage pour les entreprises",
      ul(["Une seule <b>feuille A0 n° P05 « Plan RDC »</b>, qui regroupe trois vues :",
          "<b>Plan plâtrerie n°5</b> (1/50) : cloisonnement coté selon les règles ci-dessous, chaque type repéré, légende des cloisons et doublages.",
          "<b>Plan plafond n°6</b> (1/100) : repérage couleur des types de faux plafond et des HSFP, légende.",
          "<b>Repérage des sols</b> (1/100) : types de revêtement de sol, légende.",
          "Vue 3D plongeante du second œuvre."])
      + EN.regles_cotation(contexte="<p><b>Sur le plan n°5</b> : partez d'un repère fixe du clos-couvert (nu fini d'un mur ou axe d'un poteau), cotez la position et l'épaisseur de chaque cloison, puis la largeur et la position de chaque porte.</p>")
      + EN.realite_dce(["Le plan n°5 cote <b>le cloisonnement</b> : position et épaisseur des cloisons, portes.",
                        "Le plan n°6 repère <b>les faux plafonds</b> et les HSFP."],
                       "la séquence porte sur le second œuvre ; le clos-couvert est déjà défini et coté par l'architecte. On se concentre sur ce que le lot 07 doit implanter.")
      + EN.reperage_couleur()
      + methode_memo("07")),
     ("45 min", "B · Des feuilles lisibles et transmissibles",
      ul(["Feuille P05 : <b>A0</b> (cartouche A0 de Revit). Le plan au 1/50 : à cette échelle, le bâtiment (≈ 22 × 21 m) mesure déjà 44 × 42 cm, sans les cotes, les repérages ni le cartouche. Un A3 ne suffit pas.",
          "Repérages sol et plafond au 1/100 sur la même feuille ; <b>cartouche complet</b> (phase DCE, numéro, indice).",
          "Exports PDF, IFC et RVT au bon nom dans <span class=\"mono\">03_Livrables/S5_Rendu</span>."])
      + EN.cartouche(DRIVE.get("mdqb_cartouche") or None, DRIVE.get("mdqb_cartouches") or None) + methode_memo("06") + methode_memo("09") + methode_memo("08")),
     ("60 min", "C · Expliquer un point technique par un détail",
      EN.guidage_detail("la <b>cloison EI 120</b> entre la circulation-hall et le rangement 2, au droit de l'axe 2 : placez le repère D1 sur la coupe AA et sur le plan.",
                        "la jonction entre la cloison EI 120 (2 × Promatec-H 12 + ossature et isolant 48 + 2 × Promatec-H 12), qui monte jusqu'à la dalle, et <b>deux faux plafonds différents</b> : lames de bois d'un côté (HSFP 2,60 m), BA15 sur ossature de l'autre (HSFP 2,50 m). <b>À compléter</b> : l'ossature, les suspentes et les fixations de chaque plafond, et leur liaison avec la cloison.",
                        "1/10",
                        ["<b>Ressource fournie</b> : la <a class=\"res-link\" href=\"https://drive.google.com/file/d/1BHeRK7oN5nDuECZbbfNdFnpNMvulc6xy/view?usp=sharing\" target=\"_blank\" rel=\"noopener\">feuille D01</a> localise le détail sur le plan et sur la coupe AA. Sur sa vue au 1/10, <b>l'ossature et les fixations des plafonds ne sont pas dessinées</b> : c'est à vous de les compléter.",
                         "<b>À main levée</b>, sur papier, au crayon : le détail D1 complet au 1/10, avec cartouche", "Chaque matériau hachuré, désigné, avec son épaisseur",
                         "<b>Les deux ossatures et leurs fixations différenciées</b>", "Couches et hauteurs cotées (HSFP 2,50 et 2,60)", "C'est un <b>premier</b> détail : il sera repris en séquence 2 et en sujet blanc"],
                        DRIVE.get("mdqb_detail_exemple") or None)),
   ],
   "livrables": ["Feuille P05 · Plan RDC (PDF A0) : plâtrerie n°5, plafond n°6, sols", "Détail D1 à main levée au 1/10 (scan ou photo)", "Maquette .rvt et .ifc"],
   "check": ["Plans cotés et légendés", "Cartouche complet", "Exports PDF, IFC, RVT nommés", "Détail désigné et coté"],
   },
]

METHODES = {
  "M_ERP": methode("Trouver le type d'un ERP",
      "<p>Le <b>type</b> d'un ERP est une lettre qui dépend de son <b>activité</b>. On le déduit de l'usage des locaux, lu sur les plans et dans le programme :</p>"
      + ul(["<b>L</b> : salles d'audition, de conférence, de réunion, salles polyvalentes",
            "<b>R</b> : établissements d'enseignement, centres de loisirs sans hébergement",
            "<b>X</b> : établissements sportifs couverts",
            "<b>N</b> : restaurants et débits de boissons ; <b>W</b> : bureaux"])
      + "<p>Un bâtiment peut cumuler plusieurs activités : on retient alors l'activité principale. La <b>catégorie</b> (1 à 5) dépend de l'effectif accueilli ; elle n'est pas demandée ici.</p>"),
  "M_CROQUIS": methode("Réussir un croquis coté",
      ul(["Commencez par les axes et les poteaux, puis les murs.", "Respectez les proportions : comptez les trames.",
          "Traits forts pour les éléments coupés, traits fins pour les vues.", "Cotez en mètres avec deux décimales (2,50).",
          "Ajoutez un titre, votre nom, la date."])),
  "M_CCTP": methode("Lire un article de CCTP",
      ul(["<b>Description</b> : matériaux, nombre de plaques, isolant, ossature.", "<b>Performances</b> : coupe-feu, acoustique (Rw), résistance thermique (R).",
          "<b>Hauteur</b> : sous plancher, sous faux plafond, faux plafond + 10 cm.", "<b>Localisation</b> : les locaux concernés et le plan de référence."])),
  "M_CLOISON": methode("Calculer l'épaisseur d'une cloison",
      "<p>Épaisseur = ossature + plaques des deux faces. Exemple : Placostil 72/48 = rail de 48 mm + 1 BA13 par face → 48 + 2 × 12,5 ≈ 72 mm. "
      "Si l'épaisseur annoncée ne correspond pas à la composition décrite, notez-le : c'est une incohérence à signaler.</p>"),
  "M_DWG": methode_memo("02"),
  "M_TYPES": methode_memo("03"),
}

# =====================================================================
# GABARIT HTML
# =====================================================================
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">\n'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">\n')

def asset_v():
    h = hashlib.md5()
    for f in ("assets/style.css", "assets/site.js", "assets/autoeval.js"):
        h.update(open(os.path.join(ROOT, f), "rb").read())
    return h.hexdigest()[:8]

def doc(title, body, depth, nav="", brand=("Terminale TEB-AA", "Bac Pro TEB · Assistant en architecture"), footer=""):
    up = "../" * depth
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
{FONTS}<link rel="stylesheet" href="{up}assets/style.css?v={asset_v()}">
</head>
<body>
<header class="site-header">
  <div class="wrap header-inner">
    <a href="{up}index.html" class="brand">
      <span class="brand-mark" aria-hidden="true">AA</span>
      <span class="brand-text"><strong>{e(brand[0])}</strong><span>{e(brand[1])}</span></span>
    </a>
    <nav class="nav" aria-label="Navigation principale">{nav}</nav>
  </div>
</header>
<main>
{body}
</main>
{footer}
<script src="{up}assets/site.js?v={asset_v()}"></script>
</body>
</html>
'''

def nav_mdqb(active):
    items = [("../index.html", "← Classe"), ("index.html", "Projet")] + [(f"s{s['n']}.html", f"S{s['n']}") for s in SEANCES]
    return "".join(
        f'<a href="{h}" class="nav-link{" is-active" if h == active else ""}"{" aria-current=\"page\"" if h == active else ""}>{e(t)}</a>'
        for h, t in items)

def cartouche_mdqb():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <table class="cartouche" aria-label="Cartouche du projet">
      <tr><th>Projet</th><td>Maison de quartier Bagatelle – second œuvre, dossier PRO</td><th>Unité</th><td class="mono">U22</td></tr>
      <tr><th>Maître d'ouvrage</th><td>{e(MDQB["moa"])}</td><th>Séquence</th><td class="mono">13/11 – 18/12/2026</td></tr>
      <tr><th>Classe</th><td>{e(CLASSE["sous_titre"])}</td><th>Rendu</th><td class="mono">18/12/2026</td></tr>
    </table>
  </div>
</footer>'''

SCRIPT_PROJETS = r'''<script>
/* Statut des projets et bouton « Projet en cours » calculés à la date du jour */
document.addEventListener("DOMContentLoaded", function () {
  var j = new Date(); j.setHours(0, 0, 0, 0);
  var d = function (x) { var t = x.split("-"); return new Date(+t[0], t[1] - 1, +t[2]); };
  var cartes = [].slice.call(document.querySelectorAll(".projet-card[data-debut]")), cible = null, prochain = null;
  cartes.forEach(function (c) {
    var deb = d(c.dataset.debut), fin = d(c.dataset.fin), st = c.querySelector(".statut");
    var etat = j < deb ? "À venir" : (j > fin ? "Terminé" : "En cours");
    st.textContent = etat;
    c.classList.toggle("is-on", etat === "En cours"); st.classList.toggle("is-on", etat === "En cours");
    if (etat === "En cours" && !cible) cible = c;
    if (etat === "À venir" && (!prochain || deb < d(prochain.dataset.debut))) prochain = c;
  });
  var dernier = cartes.slice().sort(function (a, z) { return d(z.dataset.fin) - d(a.dataset.fin); })[0];
  var b = document.getElementById("btn-projet"), c = cible || prochain || dernier;
  if (b && c) { b.href = c.getAttribute("href"); b.textContent = (cible ? "Projet en cours : " : (prochain ? "Prochain projet : " : "Dernier projet : ")) + c.dataset.nom; }
});
</script>'''

# ---------------------------------------------------------------- accueil classe
def page_classe():
    cards = ""
    for i, p in enumerate(PROJETS, 1):
        on = p["statut"] == "En cours"
        dates = " ".join(s["date"] for s in SEANCES) if p["slug"] == "mdqb" else p.get("dates", "")
        prog = (f'<div class="progress" data-dates="{dates}"><span class="progress-bar"></span>'
                f'<span class="progress-label mono">0 / {p["nb"]} séances</span></div>') if p["nb"] else '<div class="progress is-off"><span class="progress-label">Démarrage le 4 janvier</span></div>'
        cards += f'''<a class="projet-card{" is-on" if on else ""}" href="{p["slug"]}/index.html" data-debut="{p["debut"]}" data-fin="{p["fin"]}" data-nom="{e(p["code"] if p["code"] == "MDQB" else p["code"].capitalize())}">
  <span class="projet-img"><img src="{p["image"]}" alt="{e(p["alt"])}" loading="lazy"><span class="statut{" is-on" if on else ""}">{e(p["statut"])}</span></span>
  <span class="projet-body">
    <span class="projet-num mono">PROJET {i:02d} · {e(p["code"])}</span>
    <span class="projet-title">{e(p["titre"])}</span>
    <span class="projet-resume">{e(p["resume"])}</span>
    <span class="projet-meta"><span><b>Période</b>{e(p["periode"])}</span><span><b>Unités</b>{e(p["unite"])}</span></span>
    {prog}
    <span class="btn projet-cta">Ouvrir le projet →</span>
  </span>
</a>'''
    agenda = "".join(
        f'<li data-date="{s["date"]}"><a href="mdqb/s{s["n"]}.html"><span class="ag-num mono">S{s["n"]}</span><span class="ag-date mono">{e(s["jour"])} · {e(s["duree"])}</span>'
        f'<span class="ag-title">{e(s["titre"])}<small>MDQB · {e(s["type"])}</small></span><span class="badge-next">Prochaine</span></a></li>' for s in SEANCES)
    # séances U22 du projet Villa (même agenda U22)
    import importlib.util as _iu, sys as _sys
    _sys.path.insert(0, os.path.join(ROOT, "villa"))
    _sp = _iu.spec_from_file_location("villa_u22", os.path.join(ROOT, "villa", "seances_u22.py"))
    _vu = _iu.module_from_spec(_sp); _sp.loader.exec_module(_vu)
    for _f in ("s1", "s2", "s3", "s4", "s5"):
        v = getattr(_vu, _f)()
        agenda += (f'<li data-date="{v["date"]}"><a href="villa/u22-s{v["n"]}.html"><span class="ag-num mono">S{v["n"]}</span>'
                   f'<span class="ag-date mono">{e(v["jour"])} · {e(v["duree"])}</span>'
                   f'<span class="ag-title">{e(v["titre"])}<small>Villa · U22</small></span><span class="badge-next">Prochaine</span></a></li>')
    body = f'''
<section class="hero-band">
  <div class="wrap hero-split">
    <div class="hero-text">
      <p class="eyebrow">Site de la classe · 2026-2027</p>
      <h1>{e(CLASSE["titre"])}</h1>
      <p class="hero-sub">{e(CLASSE["sous_titre"])}</p>
      <p class="lead">Consignes, séances, fiches à remplir et ressources : tout le travail de la classe est ici. Les fichiers lourds (plans, CCTP, maquettes) sont sur le Drive, accessibles depuis chaque séance.</p>
      <div class="actions"><a class="btn" id="btn-projet" href="mdqb/index.html">Projet en cours : MDQB</a><a class="btn btn-ghost" href="#agenda">Voir l'agenda</a></div>
    </div>
    <figure class="planche">
      <img src="assets/img/mdqb-photo.jpg" alt="La maison de quartier Bagatelle, Toulouse">
      <figcaption><span class="mono">PL-00</span><span>Maison de quartier Bagatelle · Toulouse</span></figcaption>
    </figure>
  </div>
</section>
<section class="wrap section">
  <div class="section-head"><span class="section-num mono">01</span><h2>Projets</h2></div>
  <div class="projets">{cards}</div>
</section>
{SCRIPT_PROJETS}
<section class="wrap section" id="agenda">
  <div class="section-head"><span class="section-num mono">02</span><h2>Agenda U22</h2></div>
  <p class="section-lead">La prochaine séance est signalée, les séances passées sont atténuées.</p>
  <ol class="agenda">{agenda}</ol>
</section>
<section class="wrap section">
  <div class="section-head"><span class="section-num mono">03</span><h2>Autoformation</h2></div>
  <a class="jeux-card" href="maison-des-jeux/index.html">
    <span class="jeux-emo" aria-hidden="true">🏠</span>
    <span class="jeux-txt"><span class="projet-title">La maison des jeux</span>
    <span class="projet-resume">Cliquez sur une partie de la maison pour jouer : gros œuvre, plâtrerie, sols, menuiseries, incendie, accessibilité… Découvrir, s'entraîner, se défier.</span></span>
    <span class="btn">Jouer →</span>
  </a>
  <a class="jeux-card memos-card" href="memos-revit/index.html">
    <span class="jeux-emo" aria-hidden="true">🎬</span>
    <span class="jeux-txt"><span class="projet-title">Les mémos Revit</span>
    <span class="projet-resume">De courtes vidéos commentées pour retrouver un geste Revit pas à pas : importer un DWG, créer un type de mur… À ouvrir dès qu'on bloque.</span></span>
    <span class="btn">Voir →</span>
  </a>
</section>
<section class="wrap section two-col">
  <div class="note">
    <div class="section-head"><span class="section-num mono">04</span><h2>Règles de travail</h2></div>
    {ul(["Un dossier par projet, organisé comme indiqué sur la page du projet.",
         "Vos réponses saisies dans les pages restent sur le poste : <b>imprimez en PDF ou téléchargez avant de partir</b>.",
         "Les livrables se déposent sur le Drive, au nom convenu, à la fin de chaque séance."])}
  </div>
  <div class="note">
    <div class="section-head"><span class="section-num mono">05</span><h2>Épreuve E22</h2></div>
    {ul(["Production de documents graphiques · 6 h sur poste.",
         "Compétences évaluées : <b>C2.3</b> et <b>C3.4</b>.",
         "Toujours demandé : maquette .ifc + format natif, plans mis en page, détail à main levée."])}
  </div>
</section>'''
    return doc(f'{CLASSE["titre"]} – site de la classe', body, 0,
               nav='<a href="index.html" class="nav-link is-active" aria-current="page">Accueil</a><a href="mdqb/index.html" class="nav-link">MDQB</a><a href="villa/index.html" class="nav-link">Villa</a><a href="maison-des-jeux/index.html" class="nav-link">Jeux</a><a href="memos-revit/index.html" class="nav-link">Mémos Revit</a>')

# ---------------------------------------------------------------- accueil MDQB
def page_mdqb():
    cards = ""
    for s in SEANCES:
        cards += f'''<a class="tl-item" href="s{s["n"]}.html" data-date="{s["date"]}">
  <span class="tl-num mono">S{s["n"]}</span>
  <span class="tl-date mono">{e(s["jour"])} · {e(s["duree"])}</span>
  <span class="tl-title">{e(s["titre"])}</span>
  <span class="tl-foot"><span class="mono small">{e(s["type"])}</span><span class="eval-tag{" is-som" if s["eval"] == "Sommative" else ""}">{e(s["eval"])}</span></span>
  <span class="badge-next">Prochaine séance</span>
</a>'''
    comps = "".join(
        f'<div class="comp"><p class="comp-code mono">{c}</p><h3>{e(n)}</h3>{ul([e(i) for i in inds], "checks")}</div>'
        for c, n, inds in COMPETENCES)
    nom = "".join(f'<div><dt>{e(a)}</dt><dd class="mono">{e(b)}</dd></div>' for a, b in NOMMAGE)
    res = drive_items([
        ("mdqb_dossier", "Dossier Drive du projet"), ("mdqb_plans", "Plans PDF"), ("mdqb_dwg", "Fonds de plan DWG"),
        ("mdqb_cctp", "CCTP"), ("mdqb_maquette", "Maquette clos-couvert"), ("mdqb_depot", "Dépôt des livrables")])
    res += '<li><a class="res-link" href="syntheses/LKBIM-MDQB-SEQ01-SYNTHESE-A3.pdf" target="_blank" rel="noopener">Synthèse A3 de la séquence (PDF)</a></li>'
    body = f'''
<section class="hero-band">
  <div class="wrap hero-split">
    <div class="hero-text">
      <p class="eyebrow">Projet 01 · U22 Production BIM · 5 séances · 18 h</p>
      <h1>Maison de quartier Bagatelle</h1>
      <p class="lead">{e(MDQB["situation"])}</p>
      <p class="lead"><b>Votre mission :</b> {e(MDQB["mission"])}</p>
    </div>
    <figure class="planche">
      <img src="../assets/img/mdqb-perspective.jpg" alt="Perspective du projet de maison de quartier Bagatelle">
      <figcaption><span class="mono">PL-01</span><span>Perspective du projet</span></figcaption>
    </figure>
  </div>
  <div class="wrap">
    <dl class="titleblock">
      <div><dt>Maître d'ouvrage</dt><dd>{e(MDQB["moa"])}</dd></div>
      <div><dt>Bâtiment</dt><dd>{e(MDQB["type"])}</dd></div>
      <div><dt>Phase</dt><dd>{e(MDQB["phase"])}</dd></div>
      <div><dt>Rendu</dt><dd>{e(MDQB["rendu"])}</dd></div>
    </dl>
    <p class="problematique">« {e(MDQB["problematique"])} »</p>
  </div>
</section>
<section class="wrap section">
  <div class="section-head"><span class="section-num mono">01</span><h2>Les séances</h2></div>
  <div class="timeline">{cards}</div>
</section>
<section class="wrap section two-col">
  <figure class="planche small-planche">
    <img src="../assets/img/mdqb-3d-clos-couvert.png" alt="Vue 3D de la maquette clos-couvert fournie">
    <figcaption><span class="mono">PL-02</span><span>Ce que vous recevez : la maquette clos-couvert</span></figcaption>
  </figure>
  <div class="note">
    <div class="section-head"><span class="section-num mono">02</span><h2>Ce que vous livrez</h2></div>
    {ul(["Maquette complétée du second œuvre (.rvt + .ifc)", "Feuille P05 (A0) : plan plâtrerie n°5 coté et légendé",
         "Plan plafond n°6 et repérage des sols (sur la même feuille P05)", "Nomenclatures des pièces et des finitions", "Détail D1 à main levée au 1/10"], "deliverables")}
  </div>
</section>
<section class="wrap section">
  <div class="section-head"><span class="section-num mono">03</span><h2>Compétences évaluées</h2></div>
  <div class="comps">{comps}</div>
</section>
<section class="wrap section two-col">
  <div class="note">
    <div class="section-head"><span class="section-num mono">04</span><h2>Ressources (Drive)</h2></div>
    <ul class="res-list">{res}</ul>
  </div>
  <div class="note">
    <div class="section-head"><span class="section-num mono">05</span><h2>Nommage et dossier</h2></div>
    <dl class="kv kv-block">{nom}</dl>
    <pre class="tree mono">{e(ARBO)}</pre>
  </div>
</section>'''
    return doc("MDQB – Maison de quartier Bagatelle", body, 1, nav=nav_mdqb("index.html"), footer=cartouche_mdqb())

# ---------------------------------------------------------------- tâches professionnelles (retour tuteur)
TACHES = {
 (1, "A · Fiche d'identité du projet"): "Avant de dessiner, l'assistant(e) d'agence s'approprie le dossier : qui commande, quoi, où, pour quel usage.",
 (1, "B · Ce que contient la maquette"): "Faire l'état des lieux de la maquette reçue de l'architecte : ce qui existe, ce qui manque.",
 (1, "C · Croquis à main levée des niveaux"): "Expliquer à un collègue, à main levée, les niveaux et les hauteurs du projet.",
 (1, "D · Tableau des types de second œuvre"): "Traduire les CCTP en une liste d'ouvrages à produire : c'est le cahier des charges de la maquette.",
 (2, "A · Niveaux et fond de plan"): "Préparer un support de travail fiable avant de produire : fond de plan juste, niveaux vérifiés.",
 (2, "B · Types de murs, sols et plafonds"): "Disposer de toutes les compositions de parois prescrites par le CCTP, prêtes à l'emploi.",
 (2, "C · Paramètre « Lot CCTP »"): "Rendre la maquette exploitable par lot, pour l'économiste et les entreprises.",
 (3, "A · Doublages et cloisons"): "Implanter le cloisonnement prescrit : la bonne paroi, au bon endroit, à la bonne hauteur.",
 (3, "B · Portes et châssis"): "Placer des menuiseries intérieures adaptées à l'usage des locaux et à l'accessibilité ERP.",
 (3, "C · Contrôle"): "Vérifier son travail avant de le transmettre : une erreur sur le plan coûte cher sur le chantier.",
 (4, "A · Sols et faux plafonds"): "Décrire les finitions de chaque local : sol et plafond, à la hauteur prescrite.",
 (4, "B · Pièces et surfaces"): "Garantir que les surfaces annoncées au maître d'ouvrage sont justes.",
 (4, "C · Nomenclature des finitions"): "Fournir un tableau des finitions exploitable par l'économiste et les entreprises.",
 (5, "A · Plans de repérage pour les entreprises"): "Produire les plans que les entreprises utiliseront pour chiffrer puis réaliser les travaux : chaque cloison doit pouvoir être implantée sans vous appeler.",
 (5, "B · Des feuilles lisibles et transmissibles"): "Transmettre des documents qui se lisent sans leur auteur, identifiables (phase, indice) et au bon format.",
 (5, "C · Expliquer un point technique par un détail"): "Montrer à l'entreprise un point de construction que le plan ne montre pas.",
}

# ---------------------------------------------------------------- page séance
def page_seance(s):
    pid = f"s{s['n']}"
    parties = ""
    for i, (duree, titre, contenu) in enumerate(s["parties"], 1):
        c = contenu
        c = c.replace("{FORM_IDENTITE}", form_identite()).replace("{MATRICE}", matrice_maquette()).replace("{TABLE_TYPES}", table_types())
        for k, v in METHODES.items():
            c = c.replace("{" + k + "}", v)
        if (s["n"], titre) in TACHES:
            c = EN.tache(TACHES[s["n"], titre]) + c
        parties += f'''<li class="partie">
  <div class="partie-head"><span class="partie-duree mono">{e(duree)}</span><h3>{e(titre)}</h3></div>
  <div class="partie-body">{c}</div>
</li>'''
    donne = drive_items(s["donne"])
    grille = grille_competences(s["n"], pid)
    prev_link = f'<a class="btn btn-ghost" href="s{s["n"]-1}.html">← S{s["n"]-1}</a>' if s["n"] > 1 else '<a class="btn btn-ghost" href="index.html">← Projet</a>'
    next_link = f'<a class="btn" href="s{s["n"]+1}.html">S{s["n"]+1} →</a>' if s["n"] < len(SEANCES) else ""
    body = f'''
<section class="hero-band seance-hero" data-date="{s["date"]}">
  <div class="wrap hero-split">
    <div class="hero-text">
      <p class="eyebrow">MDQB · {e(s["type"])} · {e(s["jour"])} · {e(s["duree"])} · {e(s["eval"])}</p>
      <h1><span class="big-num mono">S{s["n"]}</span>{e(s["titre"])}</h1>
      <p class="problematique">« {e(s["prob"])} »</p>
      <p class="lead">{e(s["situation"])}</p>
    </div>
    <figure class="planche">
      <img src="../assets/img/{s["img"]}" alt="Illustration de la séance {s["n"]}">
      <figcaption><span class="mono">S{s["n"]}</span><span>{e(s["titre"])}</span></figcaption>
    </figure>
  </div>
</section>
<section class="wrap section seance-layout">
  <div class="seance-main">
    {bloc_acquis(s["n"], pid)}
    <h2>Déroulé</h2>
    <ol class="parties">{parties}</ol>
  </div>
  <aside class="seance-aside">
    <div class="box"><p class="label">On vous donne</p><ul class="res-list">{donne}</ul></div>
    <div class="box box-synth"><p class="label">Fiche synthèse</p><a class="res-link" href="syntheses/LKBIM-MDQB-S0{s['n']}-FICHE_SYNTHESE.pdf" target="_blank" rel="noopener">Fiche synthèse S{s['n']} (PDF A4)</a></div>
    <div class="box"><p class="label">Livrables</p>{ul([e(l) for l in s["livrables"]])}</div>
    <div class="box"><p class="label">Avant de partir</p>{checklist(pid, [e(c) for c in s["check"]])}</div>
    <div class="box actions-col">
      <button type="button" class="btn" data-action="print">Imprimer / PDF</button>
      <button type="button" class="btn btn-ghost" data-action="reset" data-prefix="{pid}-">Effacer mes saisies</button>
    </div>
  </aside>
</section>
{grille}
<section class="wrap section pager">{prev_link}{next_link}</section>'''
    return doc(f"MDQB S{s['n']} – {s['titre']}", body, 1, nav=nav_mdqb(f"s{s['n']}.html"), footer=cartouche_mdqb())

# ---------------------------------------------------------------- mémos Revit
def page_memos():
    cards = ""
    for m in sorted(MEMOS, key=lambda m: m["num"]):
        chemin = '<span class="memo-sep">›</span>'.join(f"<span>{e(c)}</span>" for c in m["chemin"])
        seances = " · ".join(f'<a href="../{h}">{e(t)}</a>' for t, h in m["seances"])
        cards += f'''<article class="memo-card">
  <span class="memo-num mono">MÉMO {m["num"]}</span>
  <h3><a href="{m["fichier"]}">{e(m["titre"])}</a></h3>
  <p class="memo-sous">{e(m["sous"])}</p>
  <p class="memo-chemin">{chemin}</p>
  <p class="memo-seances small">Utilisé en : {seances}</p>
</article>'''
    body = f'''<section class="wrap section">
  <div class="section-head"><span class="section-num mono">🎬</span><h2>Mémos Revit</h2></div>
  <p class="section-lead">Chaque mémo montre un geste Revit en vidéo, étape par étape, avec les astuces à retenir. Ils sont numérotés au fur et à mesure de leur création ; les séances renvoient au mémo utile.</p>
  <div class="memo-grid">{cards}</div>
</section>'''
    nav = ('<a href="../index.html" class="nav-link">Accueil</a><a href="../mdqb/index.html" class="nav-link">MDQB</a>'
           '<a href="../villa/index.html" class="nav-link">Villa</a><a href="../maison-des-jeux/index.html" class="nav-link">Jeux</a>'
           '<a href="index.html" class="nav-link is-active" aria-current="page">Mémos Revit</a>')
    return doc("Mémos Revit – Terminale TEB-AA", body, 1, nav=nav)

RETOUR = ('<!-- tebaa-retour --><div style="max-width:1180px;margin:0 auto 12px;display:flex;gap:16px;flex-wrap:wrap;'
          'font:600 14px/1.4 system-ui,Segoe UI,Arial,sans-serif"><a href="index.html" style="color:#c2410c;text-decoration:none">← Tous les mémos Revit</a>'
          '<a href="../index.html" style="color:#5b6673;text-decoration:none">Site de la classe</a></div>')

def retour_memos():
    for m in MEMOS:
        p = os.path.join(ROOT, "memos-revit", m["fichier"])
        h = open(p, encoding="utf-8").read()
        if "<!-- tebaa-retour -->" not in h:
            h = h.replace("<body>", "<body>\n" + RETOUR, 1)
            open(p, "w", encoding="utf-8").write(h)

# =====================================================================
def write(path, content):
    path = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def build():
    write("index.html", page_classe())
    write("mdqb/index.html", page_mdqb())
    write("memos-revit/index.html", page_memos())
    retour_memos()
    for s in SEANCES:
        write(f"mdqb/s{s['n']}.html", page_seance(s))
    import prof_autoeval
    write("prof/autoeval.html", prof_autoeval.page(GRILLES, SEANCES, NIVEAUX))
    spec = importlib.util.spec_from_file_location("villa_build", os.path.join(ROOT, "villa", "build.py"))
    villa = importlib.util.module_from_spec(spec); spec.loader.exec_module(villa); villa.build()

if __name__ == "__main__":
    build()
    print("ok")
