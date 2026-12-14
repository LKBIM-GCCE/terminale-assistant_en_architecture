# -*- coding: utf-8 -*-
"""Encadré « Méthode » associé à chaque mémo Revit (même présentation partout : MDQB et Villa).
Chaque entrée : numéro → (titre de la méthode, fichier du mémo, titre du mémo, étapes écrites)."""
from html import escape as _e

METHODES = {
 "01": ("Naviguer dans une maquette Revit", "01-naviguer.html", "Naviguer dans une maquette Revit",
        ["Arborescence du projet : double-clic sur un plan, une coupe ou la vue {3D} pour l'ouvrir.",
         "Molette : zoomer · molette enfoncée : déplacer · double-clic molette : tout afficher.",
         "En 3D : Maj + molette enfoncée ou ViewCube pour tourner autour.",
         "Cliquer un élément : sa catégorie et son type s'affichent dans Propriétés ; les lunettes l'isolent temporairement."]),
 "02": ("Importer et caler un DWG", "02-importer-dwg.html", "Importer un fichier DWG",
        ["Insérer › Importer CAO (ou Lier CAO si le DWG doit évoluer) : unités mètres, positionnement manuel.",
         "Déplacer le lien en accrochant un point connu (axe de poteau).",
         "Vérifier un deuxième point pour contrôler l'orientation.",
         "Modifier › Épingler pour éviter tout déplacement."]),
 "03": ("Créer un type de mur composé", "03-creer-type-mur.html", "Créer un type de mur",
        ["Sélectionner un mur › Modifier le type › Dupliquer, nommer avec le code du tableau.",
         "Structure › Modifier : ajouter les couches, choisir matériaux et épaisseurs.",
         "Placer l'ossature en noyau, les plaques en finition.",
         "Contrôler l'épaisseur totale affichée."]),
 "04": ("Modéliser un mur entre deux niveaux", "04-mur-entre-niveaux.html", "Modéliser un mur entre deux niveaux",
        ["Architecture › Mur, puis Hauteur : niveau supérieur (le départ est le niveau de la vue ouverte).",
         "Choisir la ligne de justification avant de tracer.",
         "Cliquer le point de départ puis le point d'arrivée ; Espace inverse le côté.",
         "Ajuster si besoin les contraintes inférieure et supérieure dans les propriétés."]),
 "05": ("Placer une porte dans une cloison", "05-placer-porte.html", "Placer une porte dans une cloison",
        ["Architecture › Porte (DR), choisir le type dans Propriétés.",
         "Survoler la cloison, cliquer pour poser, puis Échap.",
         "Inverser le sens d'ouverture avec les doubles flèches.",
         "Ajuster la position avec la cote temporaire, vérifier en 3D."]),
 "06": ("Mettre en page une feuille A3", "06-feuille-a3.html", "Mettre en page une feuille A3",
        ["Régler l'échelle dans la vue avant de la placer (ici 1/100).",
         "Vue › Feuille : choisir le cartouche A3.",
         "Renseigner le numéro et le nom de la feuille dans Propriétés.",
         "Glisser la vue depuis l'arborescence, puis compléter le cartouche."]),
 "07": ("Coter et étiqueter un plan", "07-coter-etiqueter.html", "Coter et étiqueter un plan",
        ["Annoter › Alignée (DI), référence : faces du mur.",
         "Cliquer les faces successives, puis un clic dans le vide pour poser la ligne de cote.",
         "Annoter › Étiqueter par catégorie (TG).",
         "Cliquer chaque élément pour afficher son étiquette de type."]),
 "08": ("Exporter la maquette au format IFC", "08-export-ifc.html", "Exporter la maquette au format IFC",
        ["Fichier › Exporter › IFC.",
         "Configuration : IFC 2x3 – Vue de coordination 2.0.",
         "Modifier la configuration : cocher les jeux de propriétés Revit (le Lot CCTP suit).",
         "Nommer le fichier et l'enregistrer dans le dossier des livrables."]),
 "09": ("Exporter un plan en PDF", "09-export-pdf.html", "Exporter un plan en PDF",
        ["Fichier › Exporter › PDF.",
         "Vues/feuilles sélectionnées : cocher les feuilles à exporter.",
         "Nommer les fichiers (nom personnalisé).",
         "Format A3, puis Exporter et vérifier le PDF."]),
}


def methode_memo(num, chemin="../memos-revit/"):
    """Encadré dépliable « Méthode · … » avec le bouton du mémo puis les étapes écrites (format de la S2 MDQB)."""
    titre, fichier, titre_memo, etapes = METHODES[num]
    lien = (f'<p class="memo-in"><a class="memo-link" href="{chemin}{fichier}" target="_blank" rel="noopener">'
            f'<span class="memo-link-num mono">MÉMO {num}</span> ▶ {_e(titre_memo)}</a></p>')
    lis = "".join(f"<li>{_e(x)}</li>" for x in etapes)
    return (f'<details class="methode"><summary>Méthode · {_e(titre)}</summary>'
            f'<div>{lien}<ul class="list">{lis}</ul></div></details>')
