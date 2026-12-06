# -*- coding: utf-8 -*-
"""Générateur du site Projet Villa DUPONT – Terminale TEB-AA.
Écrit les pages dans villa/. Lancé par ../build.py
"""
import os, html, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
DIST = os.path.join(ROOT, "dist")

# ---------------------------------------------------------------- données
PROJET = {
    "titre": "Villa DUPONT",
    "adresse": "71 avenue Maurice Sarraut, 11500 Quillan",
    "parcelles": "AD 276 et AD 277",
    "surface": "2 549 m²",
    "zone": "UB",
    "plu": "PLUi Communauté de communes des Pyrénées Audoises (19/12/2019)",
    "rendu": "Vendredi 5 février 2027",
}

POLES = {
    "u21": {"code": "U21", "nom": "Urbanisme et réglementation", "role": "Chef de projet : conformité et autorisations",
            "epreuve": "E21 · Analyse d'un programme de construction · écrit 4 h · coef. 2",
            "creneau": "Lundi, 3 h", "volume": "15 h",
            "enseignant": "M. Gauzert",
            "competences": [
                ("C2.1", "Analyser un dossier", [
                    "L'inventaire des pièces écrites et graphiques est complet et exact",
                    "Les plans, coupes et façades sont lus et interprétés correctement",
                    "Les contraintes techniques, réglementaires et environnementales sont repérées",
                    "Les documents administratifs sont renseignés"]),
                ("C2.2", "Vérifier la cohérence du projet avec les contraintes réglementaires et techniques", [
                    "La compatibilité entre choix architecturaux et règles (PLU, RE2020) est analysée",
                    "Les incohérences entre les pièces du dossier sont identifiées",
                    "Les solutions proposées sont cohérentes"])],
            "recoit": [("U23", "Jeudi 28/01", "Notice PC04 pour le contrôle"),
                       ("U22", "Vendredi 29/01", "Pièces graphiques PC01 à PC05 et surfaces de la maquette")],
            "transmet": [("U22 et U23", "Lundi 11/01", "Fiches de demande de modification de l'esquisse"),
                         ("U23", "Lundi 18/01", "Règles d'aspect extérieur (note d'études)"),
                         ("U22 et U23", "Lundi 1/02", "Grilles du contrôle instructeur")],
            "livrables": ["Fiche de recueil des données du terrain", "Tableau des contraintes et fiches de modification",
                          "Note d'études (2 pages)", "Tableau des surfaces et de la pleine terre",
                          "Cerfa 13406 et attestation RE2020 (PC16-1)", "Grille de contrôle du dossier d'un autre élève"],
            "seances": [
                ("2027-01-04", "Lun. 4/01", "3 h", "Lancement et recueil des données",
                 "Quelles démarches et quelles données faut-il pour construire cette maison ?",
                 ["Découvrir l'agence, ses trois pôles et le dossier client",
                  "Identifier les acteurs, les phases d'un projet et l'autorisation adaptée (DP, PC, PA)",
                  "Relever le zonage sur le Géoportail de l'urbanisme, la référence et la contenance sur cadastre.gouv.fr, les risques sur Géorisques"],
                 "Fiche activité « acte de construire » · Fiche de recueil des données du terrain",
                 "Activité découverte · Dossier client · Rapport Géorisques · Plan cadastral"),
                ("2027-01-11", "Lun. 11/01", "3 h", "PLU et conformité de l'esquisse",
                 "L'esquisse est-elle constructible telle quelle sur ce terrain ?",
                 ["Relever dans la zone UB les règles d'implantation, hauteur, toiture, façades, clôtures, pleine terre, stationnement, réseaux",
                  "Tenir compte des deux parcelles",
                  "Confronter l'esquisse aux règles et lister les non-conformités",
                  "Rédiger une fiche de demande de modification par non-conformité"],
                 "Tableau des contraintes · Fiches de modification (transmises à U22 et U23 en fin de séance)",
                 "M01 Lire un PLU · Règlement PLUi zone UB et lexique · Esquisse ESQ01 à ESQ03"),
                ("2027-01-18", "Lun. 18/01", "3 h", "Note d'études",
                 "Le projet répond-il au programme, au site et aux réglementations ?",
                 ["Comparer le programme du client aux surfaces de l'esquisse, analyser circulations et séparation jour / nuit",
                  "Situer le projet dans l'architecture locale de la haute vallée de l'Aude",
                  "Identifier les autres réglementations : RE2020, sismique, acoustique, accessibilité",
                  "Rédiger la note d'études à destination du chef de projet"],
                 "Note d'études 2 pages (PDF) · Règles d'aspect transmises à U23",
                 "Trame de note d'études · Dossier client"),
                ("2027-01-25", "Lun. 25/01", "3 h", "Surfaces et Cerfa",
                 "Quelles surfaces le projet génère-t-il et comment les déclarer ?",
                 ["Calculer la surface de plancher, l'emprise au sol, la surface taxable et la pleine terre",
                  "Vérifier le seuil de recours obligatoire à l'architecte (150 m² de surface de plancher)",
                  "Remplir le Cerfa 13406 en cohérence avec les surfaces"],
                 "Tableau des surfaces et de la pleine terre · Cerfa 13406",
                 "M02 Surfaces et espaces libres · Tableau des surfaces · M04 Cerfa 13406"),
                ("2027-02-01", "Lun. 1/02", "3 h", "RE2020 et contrôle instructeur croisé",
                 "Le dossier est-il complet et cohérent avant son dépôt ?",
                 ["Renseigner l'attestation RE2020 à partir des données du bureau d'études thermiques",
                  "Contrôler le dossier d'un autre élève comme le service instructeur",
                  "Comparer les surfaces calculées à la main et celles de la maquette",
                  "Rédiger la grille de validation et la demande de pièces complémentaires"],
                 "Attestation RE2020 (PC16-1) · Grille de validation (transmise à U22 et U23)",
                 "M05 Attestation RE2020 · Liste de contrôle du dossier PC · M07 Dépôt dématérialisé"),
            ]},
    "u22": {"code": "U22", "nom": "Production BIM", "role": "Pôle études et maquette",
            "epreuve": "E22 · Production de documents graphiques · 6 h sur poste · coef. 3",
            "creneau": "Vendredi, 4 h (sem. A) ou 3 h (sem. B)", "volume": "18 h",
            "enseignant": "M. Lormeau",
            "competences": [
                ("C2.3", "Proposer une solution à un problème identifié", [
                    "Les solutions sont argumentées et respectent les contraintes techniques, réglementaires et environnementales",
                    "La description de la solution est explicite et complète",
                    "Les effets de la solution sur le projet sont identifiés"]),
                ("C3.4", "Traduire graphiquement une solution technique et architecturale", [
                    "Les techniques de représentation sont maîtrisées, du croquis à la maquette",
                    "La représentation est précise et pertinente",
                    "Le type de représentation et l'outil sont adaptés au document",
                    "Les normes de représentation sont respectées"])],
            "recoit": [("U23", "Jeudi 7/01", "Points de vue et photos du site (PC07, PC08)"),
                       ("U21", "Lundi 11/01", "Fiches de demande de modification de l'esquisse"),
                       ("U23", "Jeudi 21/01", "Teintes et matériaux validés"),
                       ("U21", "Lundi 1/02", "Grilles du contrôle instructeur")],
            "transmet": [("U21", "Vendredi 29/01", "Pièces graphiques PC01 à PC05 et surfaces pour le contrôle")],
            "livrables": ["Maquette .rvt et export .ifc", "PC01 plan de situation", "PC02 plan de masse",
                          "PC03 coupe", "PC05 façades", "PC06 insertion Twinmotion", "Plan du rez-de-chaussée coté",
                          "Justification de la surface de plancher", "Détail à main levée"],
            "seances": [
                ("2027-01-08", "Ven. 8/01", "4 h", "Démarrer la maquette",
                 "Comment démarrer une maquette fiable à partir de l'esquisse ?",
                 ["Ouvrir le gabarit fourni et enregistrer la maquette selon la convention de nommage",
                  "Vérifier le fond de plan lié, les niveaux et le quadrillage",
                  "Modéliser les murs extérieurs et les cloisons de l'esquisse telle quelle",
                  "Modéliser le plancher bas et la dalle du garage"],
                 "Maquette indice A",
                 "Gabarit TEBAA_Villa · G01 à G04 · Mémos Revit"),
                ("2027-01-15", "Ven. 15/01", "3 h", "Modifications et menuiseries",
                 "Comment intégrer une demande de modification sans casser la maquette ?",
                 ["Appliquer les fiches de modification d'U21 et justifier la solution retenue",
                  "Placer menuiseries et équipements, renseigner les repères",
                  "Contrôler la maquette avec la liste de contrôle"],
                 "Maquette indice B · Fiches de modification visées",
                 "G06 Menuiseries et équipements · T4 Liste de contrôle · Fiches de modification"),
                ("2027-01-22", "Ven. 22/01", "4 h", "Toiture, site et plan de masse",
                 "Comment démontrer sur le plan de masse que l'implantation respecte le PLU ?",
                 ["Modéliser la toiture 4 pentes à 30 % en tuiles terre cuite, attacher les murs",
                  "Modéliser le terrain et les limites, implanter la maison (reculs 3 m sur voie, H/2 et 3 m minimum en limites)",
                  "Vérifier la place de stationnement 2,5 × 5 m",
                  "Produire le plan de masse PC02 et le plan du RdC coté"],
                 "Maquette indice C · PC02 · Plan RdC",
                 "G05 Toiture · G07 Site et plan de masse · M03 Plan de masse"),
                ("2027-01-29", "Ven. 29/01", "3 h", "Façades, coupes et mises en page",
                 "Comment représenter les volumes du projet de façon lisible et conforme ?",
                 ["Annoter les 4 façades : matériaux, teintes, niveaux TN, égout, faîtage",
                  "Produire la coupe AA' sur le terrain, créer les pièces et la nomenclature de surface",
                  "Mettre en page PC01, PC02, PC03, PC05 sur A3 et exporter en PDF pour U21"],
                 "PC01 · PC03 · PC05 · Justification de la surface de plancher",
                 "R07 Coupes et façades · G09 Pièces et surfaces · G11 Pièces graphiques du PC"),
                ("2027-02-05", "Ven. 5/02", "4 h", "Insertion, détail et rendu",
                 "Le dossier graphique est-il prêt à être déposé ?",
                 ["Corriger les anomalies relevées au contrôle instructeur",
                  "Réaliser l'insertion paysagère PC06 sous Twinmotion sur la photo du site",
                  "Dessiner à main levée le détail du seuil de baie sans marche, échelle 1/5",
                  "Exporter la maquette en .ifc et en .rvt, déposer les livrables"],
                 "Rendu final : maquette, PC01 à PC06, détail",
                 "R10 Export 3D et insertion · Grille de validation d'U21"),
            ]},
    "u23": {"code": "U23", "nom": "Présentation et communication", "role": "Pôle image",
            "epreuve": "E23 · Élaboration d'éléments de présentation · pratique et écrit 4 h · coef. 2",
            "creneau": "Jeudi, 2 h", "volume": "10 h",
            "enseignant": "M. Gauzert",
            "competences": [
                ("C3.5", "Rédiger une notice architecturale", [
                    "La notice est claire, structurée et argumentée",
                    "Les choix architecturaux sont justifiés par rapport au programme et au site"]),
                ("C3.6", "Élaborer des éléments de présentation architecturale", [
                    "Les documents de présentation sont visuellement efficaces et professionnels",
                    "Les outils de représentation et de rendu sont adaptés"]),
                ("C3.7", "Réaliser une maquette d'étude", [
                    "La maquette est à l'échelle et cohérente avec les documents graphiques",
                    "Le travail est soigné, solide et adapté à la présentation"])],
            "recoit": [("U21", "Lundi 11/01", "Fiches de modification de l'esquisse"),
                       ("U21", "Lundi 18/01", "Règles d'aspect extérieur"),
                       ("U21", "Lundi 1/02", "Grilles du contrôle instructeur")],
            "transmet": [("U22", "Jeudi 7/01", "Points de vue et photos du site (PC07, PC08)"),
                         ("U22", "Jeudi 21/01", "Teintes et matériaux validés"),
                         ("U21", "Jeudi 28/01", "Notice PC04 pour le contrôle")],
            "livrables": ["Photos PC07 et PC08 repérées", "Perspective conique en couleur",
                          "Notice PC04", "Maquette d'étude volumétrique au 1/200"],
            "seances": [
                ("2027-01-07", "Jeu. 7/01", "2 h", "Analyse du site",
                 "Dans quel paysage la maison va-t-elle s'insérer ?",
                 ["Parcourir le site sur Street View, relever matériaux, teintes et volumes du voisinage",
                  "Choisir les points de vue des photos PC07 (proche) et PC08 (lointain), les repérer sur le plan de situation",
                  "Choisir le point de vue de la future insertion PC06"],
                 "Fiche d'analyse du site · Photos PC07 et PC08 (transmises à U22)",
                 "Plan cadastral · Street View · M06 PC04, PC06, PC07, PC08"),
                ("2027-01-14", "Jeu. 14/01", "2 h", "Construire la perspective",
                 "Comment représenter la villa telle que l'œil la perçoit depuis la rue ?",
                 ["Identifier ligne d'horizon, point de vue et points de fuite",
                  "Construire la perspective conique à 2 points de fuite à partir du plan et des façades",
                  "Intégrer les fiches de modification d'U21"],
                 "Perspective construite au crayon",
                 "Fiche méthode perspective · Esquisse ESQ01 à ESQ03 · Fiches de modification"),
                ("2027-01-21", "Jeu. 21/01", "2 h", "Mise au net et couleur",
                 "Comment rendre lisibles matériaux et teintes pour le client ?",
                 ["Mettre au net le trait, ajouter terrain, clôture, végétation",
                  "Mettre en couleur selon les règles d'aspect : enduits gris clair et anthracite, tuiles terre cuite, menuiseries anthracite",
                  "Valider la planche de teintes et matériaux (transmise à U22)"],
                 "Perspective en couleur · Planche teintes et matériaux",
                 "Note d'études U21 · Dossier client"),
                ("2027-01-28", "Jeu. 28/01", "2 h", "Notice PC04",
                 "Comment présenter le parti architectural au service instructeur ?",
                 ["Décrire l'état initial du terrain et l'insertion du projet",
                  "Justifier matériaux, teintes, traitement des abords, accès, eaux pluviales"],
                 "Notice PC04 (transmise à U21 pour le contrôle)",
                 "Trame notice PC04 · M06 · Note d'études U21 · Rapport Géorisques"),
                ("2027-02-04", "Jeu. 4/02", "2 h", "Maquette d'étude",
                 "Quels volumes représenter, et à quelle échelle, pour faire comprendre le projet ?",
                 ["Découper et assembler les volumes de la villa et le socle du terrain au 1/200",
                  "Vérifier la cohérence avec les plans, photographier la maquette",
                  "Corriger la notice PC04 selon la grille du contrôle instructeur"],
                 "Maquette d'étude au 1/200 et sa photo · Notice PC04 finale",
                 "Plans de l'esquisse · Carton plume · Grille de validation d'U21"),
            ]},
}

PLANNING = [
    ("S1 · A", "4-8/01", "2027-01-04", "Lancement, acte de construire, recueil des données",
     "Analyse du site, photos PC07 et PC08",
     "Gabarit, murs, cloisons, plancher bas (4 h)", ""),
    ("S2 · B", "11-15/01", "2027-01-11", "PLU zone UB, conformité, fiches de modification",
     "Construction de la perspective",
     "Modifications, menuiseries, équipements (3 h)", ""),
    ("S3 · A", "18-22/01", "2027-01-18", "Note d'études",
     "Perspective : mise au net et couleur",
     "Toiture, terrain, plan de masse PC02, plan RdC (4 h)", ""),
    ("S4 · B", "25-29/01", "2027-01-25", "Surfaces réglementaires, Cerfa 13406",
     "Notice PC04",
     "Façades, coupes, surfaces, PC01 à PC05 (3 h)", "Pièces à U21"),
    ("S5 · A", "1-5/02", "2027-02-01", "RE2020, contrôle instructeur croisé",
     "Maquette d'étude au 1/200",
     "Corrections, insertion Twinmotion PC06, détail, export (4 h)", "Rendu final · 5/02"),
]

ECHANGES = [
    ("Jeu. 7/01", "U23", "U22", "Points de vue et photos du site pour l'insertion", "Photos PC07 et PC08 repérées"),
    ("Lun. 11/01", "U21", "U22 et U23", "Non-conformités de l'esquisse : reculs, toiture, stationnement, pleine terre", "Fiche de demande de modification"),
    ("Lun. 18/01", "U21", "U23", "Règles d'aspect extérieur : façades, teintes, toiture, clôtures", "Note d'études"),
    ("Jeu. 21/01", "U23", "U22", "Teintes et matériaux validés", "Planche teintes et matériaux"),
    ("Jeu. 28/01 · Ven. 29/01", "U23 et U22", "U21", "Notice PC04, pièces graphiques PC01 à PC05, surfaces", "PDF nommés"),
    ("Lun. 1/02", "U21", "U22 et U23", "Anomalies relevées au contrôle instructeur", "Grille de validation du dossier PC"),
]

PIECES_PC = [
    ("Cerfa 13406", "Demande de permis de construire pour une maison individuelle", "U21"),
    ("PC01", "Plan de situation", "U22"),
    ("PC02", "Plan de masse", "U22"),
    ("PC03", "Plan en coupe du terrain et de la construction", "U22"),
    ("PC04", "Notice décrivant le terrain et le projet", "U23"),
    ("PC05", "Plans des façades et des toitures", "U22"),
    ("PC06", "Document graphique d'insertion du projet (Twinmotion)", "U22"),
    ("PC07", "Photographie de l'environnement proche", "U23"),
    ("PC08", "Photographie de l'environnement lointain", "U23"),
    ("PC16-1", "Attestation de prise en compte de la RE2020", "U21"),
]

PROGRAMME = [
    ("Séjour – salle à manger", "≈ 50 m²", "Grandes baies ouvrant sur le jardin et la terrasse"),
    ("Cuisine", "≈ 8 m²", "Ouverte sur le séjour, accès direct à la buanderie"),
    ("Buanderie", "≈ 4 m²", "Proche du garage"),
    ("Suite parentale", "≈ 25 m²", "Chambre, salle de bains, dressing, à l'écart des enfants"),
    ("Chambres enfants (×3)", "13 à 16 m² chacune", "Regroupées dans une même aile"),
    ("Salle d'eau", "≈ 9 m²", "Partagée par les chambres des enfants"),
    ("WC séparé", "≈ 2 m²", ""),
    ("Garage", "≈ 16 m²", "1 véhicule, accès direct à la maison"),
    ("Terrasse", "—", "Côté séjour, dans le prolongement des baies"),
    ("Piscine (option)", "≈ 8 × 4 m", "Extension pour les élèves en avance"),
]

DOCUMENTS = [
    ("Dossier client Villa DUPONT", "DOCX", "Toutes les séances"),
    ("Esquisse : plan RdC, façades, coupe AA (ESQ01 à ESQ03)", "PDF et DWG", "U21, U22, U23"),
    ("Plan cadastral et fond cadastral AD 276 – AD 277", "PDF et DWG", "U21, U22"),
    ("Informations littérales des parcelles", "PDF", "U21 (Cerfa)"),
    ("Règlement du PLUi, zone UB et lexique", "PDF", "U21, U22, U23"),
    ("Rapport Géorisques", "PDF", "U21, U23 (PC04)"),
    ("Données du bureau d'études thermiques", "Dossier client § 5", "U21 (PC16-1)"),
    ("Gabarit Revit TEBAA_Villa", "RTE", "U22"),
]

NAV = [("index.html", "Accueil"), ("dossier.html", "Dossier client"),
       ("u21.html", "U21"), ("u22.html", "U22"), ("u23.html", "U23")]

# ---------------------------------------------------------------- helpers
e = html.escape

def head(title):
    return (f'<title>{e(title)}</title>\n'
            '<meta name="claude:viewport-fit-sides" content="cover">\n'
            '<meta name="description" content="Projet fil rouge Terminale Bac Pro TEB-AA : villa DUPONT, Quillan.">\n'
            '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
            '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
            '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">\n'
            '<link rel="stylesheet" href="../assets/style.css">\n')

def header(active):
    links = "".join(
        f'<a href="{h}" class="nav-link{" is-active" if h == active else ""}{" pole-" + h[:3] if h.startswith("u2") else ""}"'
        f'{" aria-current=\"page\"" if h == active else ""}>{e(t)}</a>'
        for h, t in NAV)
    return f'''<header class="site-header">
  <div class="wrap header-inner">
    <a href="index.html" class="brand">
      <span class="brand-mark" aria-hidden="true">PC</span>
      <span class="brand-text"><strong>Projet Villa</strong><span>Terminale TEB-AA</span></span>
    </a>
    <nav class="nav" aria-label="Navigation principale"><a href="../index.html" class="nav-link">← Classe</a>{links}</nav>
  </div>
</header>'''

def cartouche():
    return f'''<footer class="site-footer">
  <div class="wrap">
    <table class="cartouche" aria-label="Cartouche du projet">
      <tr><th>Projet</th><td>Construction d'une maison individuelle – {e(PROJET["titre"])}</td><th>Indice</th><td class="mono">A</td></tr>
      <tr><th>Adresse</th><td>{e(PROJET["adresse"])} · parcelles {e(PROJET["parcelles"])}</td><th>Date</th><td class="mono">06/12/2026</td></tr>
      <tr><th>Classe</th><td>Terminale Bac Pro Technicien d'études du bâtiment, option assistant en architecture</td><th>Rendu</th><td class="mono">05/02/2027</td></tr>
    </table>
  </div>
</footer>'''

def page(fname, title, body, active, skeleton=True):
    inner = head(title) + "\n" + header(active) + "\n<main>\n" + body + "\n</main>\n" + cartouche() + SCRIPT
    if skeleton:
        return ('<!doctype html>\n<html lang="fr">\n<head>\n<meta charset="utf-8">\n'
                '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
                + head(title) + '</head>\n<body>\n' + header(active) + "\n<main>\n" + body +
                "\n</main>\n" + cartouche() + SCRIPT + "\n</body>\n</html>\n")
    return inner

SCRIPT = '''
<script>
(function(){
  // Met en évidence la semaine et les séances en cours
  var today = new Date(); today.setHours(0,0,0,0);
  document.querySelectorAll('[data-week]').forEach(function(row){
    var start = new Date(row.getAttribute('data-week') + 'T00:00:00');
    var end = new Date(start); end.setDate(end.getDate() + 6);
    if (today >= start && today <= end) row.classList.add('is-now');
  });
  var next = null;
  document.querySelectorAll('[data-date]').forEach(function(card){
    var d = new Date(card.getAttribute('data-date') + 'T00:00:00');
    if (d < today) card.classList.add('is-past');
    else if (!next) { next = card; card.classList.add('is-next'); }
  });
})();
</script>'''

def ul(items, cls=""):
    return f'<ul class="{cls}">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

def table(headers, rows, cls="", numeric=None):
    th = "".join(f"<th scope=\"col\">{e(h)}</th>" for h in headers)
    body = ""
    for r in rows:
        body += "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
    return f'<div class="table-scroll"><table class="data {cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table></div>'

def pole_tag(code):
    c = code.lower()[:3]
    return f'<span class="tag tag-{c}">{e(code)}</span>' if c in POLES else e(code)

def tags(text):
    return " ".join(pole_tag(t.strip()) if t.strip() in ("U21", "U22", "U23") else e(t) for t in text.replace(" et ", ",").split(",")) if any(u in text for u in ("U21","U22","U23")) else e(text)

# ---------------------------------------------------------------- pages
def page_index():
    poles = ""
    for k, p in POLES.items():
        poles += f'''<a class="pole-card pole-{k}" href="{k}.html">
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
    for s, d, start, a, b, c, syn in PLANNING:
        syn_html = f'<span class="milestone{" is-final" if "Rendu" in syn else ""}">{e(syn)}</span>' if syn else ""
        rows += (f'<tr data-week="{start}"><th scope="row"><span class="mono">{s}</span><small>{d}</small></th>'
                 f'<td>{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td><td>{syn_html}</td></tr>')
    plan = f'''<div class="table-scroll"><table class="data planning">
<thead><tr><th scope="col">Semaine</th><th scope="col" class="h-u21">Lundi · U21</th><th scope="col" class="h-u23">Jeudi · U23</th><th scope="col" class="h-u22">Vendredi · U22</th><th scope="col">Jalon</th></tr></thead>
<tbody>{rows}</tbody></table></div>'''
    ech = table(["Échéance", "De", "Vers", "Contenu", "Support"],
                [(f'<span class="mono">{e(a)}</span>', tags(b), tags(c), e(d), e(f)) for a, b, c, d, f in ECHANGES])
    pc = table(["Pièce", "Intitulé", "Pôle"], [(f'<span class="mono">{e(a)}</span>', e(b), pole_tag(c)) for a, b, c in PIECES_PC])
    body = f'''
<section class="hero wrap">
  <p class="eyebrow">Projet d'introduction · Terminale · 5 semaines · 4/01 → 5/02/2027</p>
  <h1>Villa DUPONT, Quillan</h1>
  <p class="lead">Vous êtes technicien(ne) d'études dans une agence de maîtrise d'œuvre. M. et Mme DUPONT veulent faire construire leur maison de plain-pied avec garage. L'agence doit déposer le permis de construire : trois pôles y travaillent en même temps.</p>
  <dl class="facts">
    <div><dt>Terrain</dt><dd>{e(PROJET["parcelles"])} · {e(PROJET["surface"])}</dd></div>
    <div><dt>Zonage</dt><dd>Zone {e(PROJET["zone"])} du PLUi</dd></div>
    <div><dt>Objectif</dt><dd>Dossier de permis de construire complet</dd></div>
    <div><dt>Rendu</dt><dd>{e(PROJET["rendu"])}</dd></div>
  </dl>
</section>

<section class="wrap section">
  <h2>Les trois pôles de l'agence</h2>
  <p class="section-lead">Chaque pôle correspond à une unité du diplôme. Les trois avancent en parallèle et s'échangent des informations à dates fixes.</p>
  <div class="poles">{poles}</div>
</section>

<section class="wrap section">
  <h2>Planning</h2>
  <p class="section-lead">La semaine en cours est surlignée. Semaines A : vendredi 4 h ; semaines B : vendredi 3 h.</p>
  {plan}
</section>

<section class="wrap section two-col">
  <div>
    <h2>Échanges entre pôles</h2>
    <p class="section-lead">Une transmission en retard bloque le pôle suivant : respectez ces dates.</p>
    {ech}
  </div>
  <div>
    <h2>Pièces du permis de construire</h2>
    <p class="section-lead">Le rendu final rassemble ces pièces, dans l'ordre du bordereau du Cerfa.</p>
    {pc}
  </div>
</section>
'''
    return body

def page_dossier():
    prog = table(["Local", "Surface souhaitée", "Exigences du client"],
                 [(e(a), f'<span class="mono">{e(b)}</span>', e(c)) for a, b, c in PROGRAMME])
    docs = table(["Document", "Format", "Utilisé par"], [(e(a), e(b), tags(c)) for a, b, c in DOCUMENTS])
    body = f'''
<section class="hero wrap">
  <p class="eyebrow">Données d'entrée · commun aux trois pôles</p>
  <h1>Dossier client</h1>
  <p class="lead">M. et Mme DUPONT, couple avec trois enfants, souhaitent une maison de plain-pied, lumineuse, ouverte sur le jardin et sans aucune marche entre les pièces. Les analyses ne sont pas données : c'est à vous de les réaliser.</p>
</section>

<section class="wrap section two-col">
  <div>
    <h2>Le terrain</h2>
    <dl class="kv kv-block">
      <div><dt>Adresse</dt><dd>{e(PROJET["adresse"])}</dd></div>
      <div><dt>Cadastre</dt><dd>Section AD, parcelles 276 (1 271 m²) et 277 (1 278 m²)</dd></div>
      <div><dt>Urbanisme</dt><dd>{e(PROJET["plu"])}, zone UB</dd></div>
      <div><dt>Topographie</dt><dd>Terrain considéré comme plat, TN à −0,20 m du sol fini du RdC</dd></div>
      <div><dt>Réseaux</dt><dd>Eau, assainissement collectif, électricité, télécom en limite de terrain</dd></div>
      <div><dt>Eaux pluviales</dt><dd>Pas de réseau public : gestion à la parcelle</dd></div>
    </dl>
  </div>
  <div>
    <h2>Souhaits architecturaux</h2>
    {ul(["Toiture à 4 pentes en tuiles, conforme aux règles de la commune",
         "Façades enduites en deux teintes : gris clair et gris anthracite",
         "Menuiseries gris anthracite, volets roulants à coffres intégrés",
         "Jardin le plus végétalisé possible, clôture discrète, portail coulissant",
         "Maison économe en énergie, chauffage par pompe à chaleur"], "list")}
  </div>
</section>

<section class="wrap section">
  <h2>Programme</h2>
  <p class="section-lead">Surfaces indicatives à comparer aux surfaces réellement obtenues dans l'esquisse.</p>
  {prog}
</section>

<section class="wrap section">
  <h2>Documents fournis</h2>
  {docs}
</section>

<section class="wrap section two-col">
  <div>
    <h2>Conventions de nommage</h2>
    <dl class="kv kv-block">
      <div><dt>Maquette</dt><dd class="mono">TEBAA_NOM_Prenom_Villa.rvt</dd></div>
      <div><dt>Pièces PDF</dt><dd class="mono">NOM_Prenom_PC02_Plan-de-masse.pdf</dd></div>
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
  <p class="section-lead">À tenir à jour par chaque élève : toute modification transmise d'un pôle à l'autre y figure.</p>
  {table(["Indice", "Date", "Pôle émetteur", "Pièce concernée", "Modification"],
         [('<span class="mono">A</span>', '<span class="mono">08/01</span>', pole_tag("U22"), "Maquette", "Création à partir de l'esquisse"),
          ('<span class="mono">B</span>', '<span class="mono">15/01</span>', pole_tag("U21"), "Maquette", "Exemple : recul porté à 3 m sur la voie"),
          ('<span class="mono">…</span>', "", "", "", "")], "register")}
</section>
'''
    return body

def page_pole(k):
    p = POLES[k]
    comps = ""
    for code, nom, inds in p["competences"]:
        comps += f'<div class="comp"><p class="comp-code mono">{code}</p><h3>{e(nom)}</h3>{ul(inds, "checks")}</div>'
    seances = ""
    for i, (iso, date, duree, titre, prob, act, livr, res) in enumerate(p["seances"], 1):
        seances += f'''<article class="seance" data-date="{iso}" id="s{i}">
  <header class="seance-head">
    <p class="seance-date"><span class="mono">{e(date)}</span><span>{e(duree)}</span></p>
    <h3><span class="seance-num mono">{p["code"]}-{i:02d}</span> {e(titre)}</h3>
    <span class="badge-next">Prochaine séance</span>
  </header>
  <p class="prob">{e(prob)}</p>
  <div class="seance-grid">
    <div><p class="label">On demande</p>{ul(act, "list")}</div>
    <div class="seance-side">
      <p class="label">Livrables</p><p>{e(livr)}</p>
      <p class="label">Ressources</p><p class="res">{e(res)}</p>
    </div>
  </div>
</article>'''
    rec = table(["De", "Quand", "Contenu"], [(tags(a), f'<span class="mono">{e(b)}</span>', e(c)) for a, b, c in p["recoit"]])
    tra = table(["Vers", "Quand", "Contenu"], [(tags(a), f'<span class="mono">{e(b)}</span>', e(c)) for a, b, c in p["transmet"]])
    body = f'''
<section class="hero wrap hero-{k}">
  <p class="eyebrow">{e(p["epreuve"])}</p>
  <h1><span class="code-big">{p["code"]}</span> {e(p["nom"])}</h1>
  <p class="lead">{e(p["role"])}.</p>
  <dl class="facts">
    <div><dt>Créneau</dt><dd>{e(p["creneau"])}</dd></div>
    <div><dt>Volume</dt><dd>{e(p["volume"])}</dd></div>
    <div><dt>Séances</dt><dd>{len(p["seances"])}</dd></div>
    <div><dt>Enseignant</dt><dd>{e(p["enseignant"])}</dd></div>
  </dl>
</section>

<section class="wrap section">
  <h2>Compétences évaluées</h2>
  <div class="comps">{comps}</div>
</section>

<section class="wrap section pole-{k}">
  <h2>Séances</h2>
  <p class="section-lead">La prochaine séance est signalée ; les séances passées sont atténuées.</p>
  <div class="seances">{seances}</div>
</section>

<section class="wrap section two-col">
  <div><h2>Je reçois</h2>{rec}</div>
  <div><h2>Je transmets</h2>{tra}</div>
</section>

<section class="wrap section">
  <h2>Livrables évalués</h2>
  {ul(p["livrables"], "deliverables")}
</section>
'''
    return body

PAGES = [
    ("index.html", "Projet Villa DUPONT", page_index),
    ("dossier.html", "Dossier client – Villa DUPONT", page_dossier),
    ("u21.html", "U21 – Villa DUPONT", lambda: page_pole("u21")),
    ("u22.html", "U22 – Villa DUPONT", lambda: page_pole("u22")),
    ("u23.html", "U23 – Villa DUPONT", lambda: page_pole("u23")),
]

def build():
    """Écrit les pages de la Villa dans ce dossier (villa/). Le style est partagé : ../assets/style.css"""
    for fname, title, fn in PAGES:
        with open(os.path.join(ROOT, fname), "w", encoding="utf-8") as f:
            f.write(page(fname, title, fn(), fname, True))

if __name__ == "__main__":
    build()
    print("ok")
