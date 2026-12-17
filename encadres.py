# -*- coding: utf-8 -*-
"""Encadrés communs (MDQB et Villa) issus du retour du tuteur (déc. 2026) :
règles de cotation, exercice / réalité du DCE, cartouche, guidage du détail, tâche professionnelle."""

def _ul(items):
    return '<ul class="list">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

def tache(txt):
    """Ligne d'ouverture d'une partie : la tâche professionnelle avant l'outil."""
    return f'<p class="tache"><span class="tache-k">Tâche professionnelle</span> {txt}</p>'

def regles_cotation(img="../assets/img/cotation-regles.png", contexte=""):
    return f'''<details class="methode encadre-regles"><summary>Règles · Coter un plan d'architecture</summary><div>
<p>La cotation est le <b>cahier des charges dimensionnel</b> de l'entreprise : elle doit pouvoir construire sans mesurer sur le plan et sans vous appeler. Les principes sont fixés par la norme <b>NF P02-005</b> (dessins d'architecture, de bâtiment et de génie civil · cotation).</p>
<figure class="fig"><img src="{img}" alt="Exemple de plan coté : trois lignes de cotes extérieures hiérarchisées et cotes intérieures au nu fini" loading="lazy"><figcaption>Exemple de production attendue : chaînes hiérarchisées, cotes intérieures au nu fini, contrôle final</figcaption></figure>
<div class="regles-cols">
<div><p class="label">Cotes extérieures · de la plus proche à la plus éloignée</p>
{_ul(["<b>1</b> · baies et trumeaux (les murs entre les ouvertures)",
      "<b>2</b> · parties principales : axes, décrochements, refends",
      "<b>3</b> · cote <b>hors tout</b>, la plus grande, à l'extérieur"])}</div>
<div><p class="label">Cotes intérieures</p>
{_ul(["Épaisseur des murs et des cloisons", "Dimensions de chaque local, <b>au nu fini</b>", "Position et largeur des portes, depuis un nu connu",
      "Niveaux finis : <b>±0,00</b> et triangle"])}</div>
</div>
<p class="label">Les règles à respecter</p>
{_ul(["<b>Pas de doublon</b> : chaque dimension n'est cotée qu'une fois.",
      "<b>Rien d'oublié</b> : chaque ouvrage à construire est positionné par rapport à un repère (axe, nu fini d'un mur).",
      "<b>Hiérarchiser</b> : les petites cotes près du dessin, les grandes à l'extérieur, lignes régulièrement espacées.",
      "<b>Contrôler</b> : la somme d'une chaîne est égale à la cote totale.",
      "<b>Lisibilité</b> : cotes en mètres (2 décimales), lisibles depuis le bas ou la droite, aucun chiffre coupé par un trait.",
      "<b>Cotes finies</b> : on cote l'ouvrage fini (avec enduit, doublage, revêtement)."])}
{contexte}
</div></details>'''

def realite_dce(exercice, pourquoi):
    """Encadré visible : ce que demande l'exercice vs ce que contient un vrai plan PRO/DCE."""
    return f'''<div class="note encadre-dce"><p class="label">Exercice ou réalité du DCE ?</p>
<div class="regles-cols">
<div><p><b>Dans cet exercice</b></p>{_ul(exercice)}<p class="small"><b>Pourquoi ?</b> {pourquoi}</p></div>
<div><p><b>Sur un vrai plan d'architecte en PRO / DCE</b></p>
{_ul(["Axes et trame des poteaux, repérés (A, B… / 1, 2…)", "Cotes extérieures complètes (3 ou 4 lignes) et cotes intérieures",
      "Ouvertures repérées, avec leurs dimensions", "Désignation, surface et HSFP de chaque local",
      "Niveaux finis, repères de coupes et de détails", "Légende des types, renvois au CCTP",
      "Nord, échelle, cartouche en <b>phase DCE</b> avec indice",
      "Un <b>format adapté à l'échelle</b> : un plan de bâtiment au 1/50 se rend en A1 ou en A0"])}</div>
</div>
<p class="small"><b>Est-ce normé ?</b> Aucun texte ne liste le contenu d'un plan DCE. L'<b>arrêté du 22 mars 2019</b> fixe le niveau de définition des études de projet : plans <b>généralement au 1/50</b>, détails significatifs <b>du 1/20 au 1/2</b>, plans de repérage. La représentation suit les normes <b>NF P02-001</b> (représentation), <b>NF P02-005</b> (cotation) et <b>NF EN ISO 9431</b> (cartouche). Le reste dépend du contrat de maîtrise d'œuvre et de la charte de l'agence.</p>
</div>'''

def cartouche(modele=None, familles=None):
    lien = (f'<p><a class="res-link" href="{familles}" target="_blank" rel="noopener">Familles Revit de cartouche (A0 et A3)</a> : à charger dans le projet (Insérer › Charger la famille), puis renseigner les paramètres du projet et de la feuille.</p>' if familles else '')
    lien += (f'<p><a class="res-link" href="{modele}" target="_blank" rel="noopener">Modèle de cartouche rempli</a></p>' if modele
            else '')
    return f'''<details class="methode"><summary>Règles · Remplir un cartouche</summary><div>
<p>Le cartouche est la <b>carte d'identité</b> de la feuille : sans lui, personne ne sait ce qu'il regarde ni si c'est la dernière version (NF EN ISO 9431, NF EN ISO 7200).</p>
<div class="regles-cols">
<div><p class="label">Le projet</p>{_ul(["Nom du projet et adresse", "Maître d'ouvrage", "Maître d'œuvre (agence), BET"])}</div>
<div><p class="label">La feuille</p>{_ul(["Titre et <b>numéro</b> du plan", "<b>Phase</b> : ESQ, APS, APD, PRO, <b>DCE</b>, EXE", "Échelle(s) et format", "Date, auteur, vérificateur"])}</div>
<div><p class="label">Les versions</p>{_ul(["<b>Indice</b> : A, B, C…", "Tableau des indices : indice, date, objet de la modification", "Un plan modifié change d'indice"])}</div>
</div>{lien}</div></details>'''

def guidage_detail(lieu, sujet, echelle, attendus, exemple=None):
    ex = (f'<p><a class="res-link" href="{exemple}" target="_blank" rel="noopener">Exemple de production attendue (A3)</a></p>' if exemple
          else '')
    etapes = ["Repérer le détail sur le plan ou la coupe : un <b>cercle de repère</b> (D1) au bon endroit.",
              f"Cadrer : feuille, cartouche, titre « Détail D1 », échelle <b>{echelle}</b> (calculer : 1 cm sur la feuille = combien en réel ?).",
              "Tracer d'abord les <b>supports</b> (dalle, mur porteur), en traits fins.",
              "Ajouter les <b>couches</b> dans l'ordre de mise en œuvre, à la bonne épaisseur.",
              "Hachurer avec les <b>hachures conventionnelles</b> de chaque matériau.",
              "<b>Désigner</b> chaque matériau : une flèche, un nom, une épaisseur.",
              "<b>Coter</b> les épaisseurs et les dimensions utiles, puis repasser les contours."]
    return f'''<div class="note encadre-detail">
<p class="label">Guidage du détail</p>
<div class="regles-cols">
<div><p><b>Où ?</b> {lieu}</p><p><b>Quoi ?</b> {sujet}</p></div>
<div><p><b>Attendus</b></p>{_ul(attendus)}</div>
</div>
<p class="label">Méthode pas à pas</p><ol class="list">{"".join(f"<li>{x}</li>" for x in etapes)}</ol>
{ex}</div>'''


def reperage_couleur():
    """Méthode Revit : plan de repérage en couleur à partir des paramètres des pièces."""
    etapes = ["<b>Renseigner les pièces</b> : pour chaque pièce, dans Propriétés › Identification, remplir <b>Finition de sol</b> et <b>Finition de plafond</b> avec le nom exact du type (ex. « Carrelage 30x60 », « Lame bois »). Plus rapide : remplir la colonne dans la <b>nomenclature des pièces</b>.",
              "<b>Préparer la vue</b> : dupliquer la vue du RDC (clic droit › Dupliquer la vue › Dupliquer), la renommer « PLAN PLAFOND N°6 » ou « REPÉRAGE DES SOLS », échelle 1/100, masquer les cotes.",
              "<b>Placer la légende</b> : Annoter › Remplissage de couleur › <b>Légende</b>, cliquer dans la vue, choisir le type d'espace <b>Pièces</b>.",
              "<b>Choisir le paramètre</b> : sélectionner la légende › <b>Modifier le schéma</b>. Dupliquer le schéma, le nommer « Repérage plafonds », et dans <b>Couleur</b> choisir <b>Finition de plafond</b> (ou Finition de sol).",
              "<b>Régler les couleurs</b> : une couleur et un motif par valeur, lisibles une fois imprimés. Donner un <b>titre</b> à la légende (pas « Coloriage par nom des pièces »).",
              "<b>Contrôler</b> : une pièce sans couleur est une pièce dont le paramètre est vide ou mal écrit. Une faute de frappe crée une deuxième couleur pour le même revêtement."]
    return f'''<details class="methode"><summary>Méthode · Plan de repérage en couleur (Revit)</summary><div>
<p>Un plan de repérage dit à l'entreprise <b>quel revêtement va dans quelle pièce</b>. Dans Revit, la couleur ne se dessine pas : elle est <b>calculée à partir d'un paramètre de la pièce</b>. Si l'information est juste dans la maquette, le plan est juste.</p>
<ol class="list">{"".join(f"<li>{x}</li>" for x in etapes)}</ol>
<p class="small">Une même information sert trois fois : le plan de repérage, la nomenclature des finitions (S4) et le CCTP.</p>
</div></details>'''
