# -*- coding: utf-8 -*-
"""U22 – Production BIM (M. Lormeau, vendredi 4 h / 3 h)."""
from fiches import *

R = "ressources/"
MEMO = "../memos-revit/"


def s1():
    return {
        "n": 1, "date": "2027-01-08", "jour": "Ven. 8/01", "duree": "4 h",
        "titre": "Démarrer la maquette",
        "prob": "Comment démarrer une maquette fiable, fidèle à l'esquisse, qui servira à produire toutes les pièces du permis ?",
        "situation": "Le chef de projet vous confie la maquette Revit de la villa. Le gabarit de l'agence est fourni : familles, types de parois, vues et feuilles sont prêts. Vous modélisez l'esquisse telle quelle ; les modifications du pôle réglementation arriveront lundi.",
        "img": "villa-plan-rdc.jpg",
        "acquis": [("S", "Le rôle d'un **gabarit** et d'un **fond de plan lié** (et non importé)"),
                   ("S", "La composition d'un **mur composé** : couches, fonctions, noyau, épaisseur totale"),
                   ("F", "Caler un DWG, contrôler les **niveaux** et le **quadrillage**"),
                   ("F", "Modéliser murs, cloisons et plancher bas avec le **bon type** et la **bonne justification**")],
        "synthese": [("Référence", "±0,00", "Le sol fini du RdC est l'altitude zéro. TN à -0,04 m, égout à +3,00 m, plafond à +2,50 m."),
                     ("Mur du logement", "43,1 cm", "Enduit 2 + isolant 15 + brique 20 + doublage 4,8 + BA13 1,3. Le garage : 37 cm."),
                     ("Sens de tracé", "Horaire", "Revit place la face extérieure à gauche du tracé : en tournant dans le sens horaire, l'enduit est dehors."),
                     ("Fond de plan", "Lier + épingler", "Un DWG lié ne surcharge pas la maquette. Épinglé, il ne bouge plus.")],
        "parties": [
            ("20 min", "Ouvrir le gabarit et paramétrer",
             ol(["Ouvrez le gabarit <span class=\"mono\">TEBAA_Villa.rte</span> fourni et enregistrez le projet sous <span class=\"mono\">TEBAA_NOM_Prenom_Villa.rvt</span> dans <span class=\"mono\">02_Maquette</span> (3 sauvegardes maximum).",
                 "Gérer › Informations sur le projet : vérifiez le client, l'adresse, le nom du bâtiment ; complétez <b>Auteur</b> avec votre nom.",
                 "Vérifiez les unités (UN) : longueurs en cm, surfaces en m², pente en %."])),
            ("50 min", "Fond de plan, niveaux et quadrillage",
             ol(["Vue RDC FINI : Insérer › <b>Lier</b> un fichier DAO › <span class=\"mono\">VILLA_Esquisse_RDC.dwg</span> (vue actuelle uniquement, mètre, origine à origine).",
                 "Épinglez le lien (PN). Mesurez une cote connue pour contrôler l'échelle.",
                 "En élévation, contrôlez les niveaux du gabarit : EGOUT, PLAFOND, RDC FINI, TN, SOUBASSEMENT.",
                 "Tracez le quadrillage A à E et 1 à 6 sur les axes de l'esquisse, puis épinglez-le."])
             + f'<p class="memo-in"><a class="memo-link" href="{MEMO}02-importer-dwg.html" target="_blank" rel="noopener"><span class="memo-link-num mono">MÉMO 02</span> ▶ Importer un fichier DWG</a></p>'),
            ("100 min", "Murs, cloisons et plancher bas",
             ol(["Murs du logement : type <span class=\"mono\">EXT_ITE15_Brique20_Doublage48_BA13</span>, hauteur EGOUT, justification <b>nu de finition extérieur</b>, tracé dans le sens horaire.",
                 "Murs du garage : <span class=\"mono\">EXT_Garage_ITE15_Brique20</span> ; mur garage / logement : <span class=\"mono\">INT_Brique20_Doublage48_BA13</span>, doublage côté logement.",
                 "Cloisons <span class=\"mono\">INT_Cloison_72-48</span> jusqu'au PLAFOND ; cloisons hydrofuges <span class=\"mono\">98-48_Hydro</span> autour de la SDB, de la SDE et du WC.",
                 "Plancher bas du logement (dessus à ±0,00) et dalle brute du garage (dessus à -0,14 m).",
                 "Vérifiez en 3D et dans une coupe."])
             + f'<p class="memo-in"><a class="memo-link" href="{MEMO}03-creer-type-mur.html" target="_blank" rel="noopener"><span class="memo-link-num mono">MÉMO 03</span> ▶ Créer un type de mur</a></p>'
             + methode("Pourquoi l'épaisseur des murs compte", "<p>La surface de plancher se mesure au nu intérieur des murs extérieurs. Avec des murs de 43,1 cm, elle est d'environ 147 m². Avec des murs plus fins, elle dépasserait 150 m² : l'architecte deviendrait obligatoire. Respectez exactement les types du gabarit.</p>")),
            ("50 min", "Relevé de contrôle de la maquette",
             "<p>Mesurez dans Revit et comparez aux valeurs attendues. Corrigez tout écart avant de partir.</p>"
             + fiche("A · Relevé de contrôle – maquette indice A",
                     grille("Niveaux", ["Niveau", "Attendu", "Mesuré dans la maquette"],
                            [["EGOUT", "+3,00 m"], ["PLAFOND", "+2,50 m"], ["RDC FINI", "±0,00 m"], ["TN", "-0,04 m"], ["SOUBASSEMENT", "-0,50 m"]], ["donne", "text"]),
                     grille("Types et dimensions", ["Élément", "Attendu", "Mesuré"],
                            [["Épaisseur mur du logement", "43,1 cm"], ["Épaisseur mur du garage", "37 cm"], ["Dimensions hors tout", "18,405 × 17,86 m"],
                             ["Garage intérieur", "4,50 × 3,50 m"], ["Retrait de l'entrée", "1,00 × 1,66 m"], ["Épaisseur du plancher du logement", "26 cm"]], ["donne", "text"]),
                     coches("Contrôles", ["Fond de plan lié et épinglé", "Quadrillage épinglé", "Enduit à l'extérieur sur tous les murs", "Pièces humides en cloisons hydrofuges",
                                          "Aucun avertissement bloquant (Gérer › Avertissements)"]))),
            ("20 min", "Bilan", "<p>Enregistrez (indice A), téléchargez votre relevé en PDF.</p>"),
        ],
        "donne": [(R + "VILLA_Esquisse_RDC.dwg", "Fond de plan de l'esquisse (DWG)"), (R + "VILLA_Esquisse_ESQ01-03.pdf", "Esquisse : plan, façades, coupe (PDF)"),
                  ("#", "Gabarit TEBAA_Villa.rte (dossier partagé)"), (R + "G02_Fond_de_plan_Niveaux_Quadrillage.pdf", "Guide G02 · Fond de plan et niveaux (PDF)"),
                  (R + "G03_Murs_et_cloisons.pdf", "Guide G03 · Murs et cloisons (PDF)"), (R + "G04_Plancher_bas.pdf", "Guide G04 · Plancher bas (PDF)")],
        "livrables": ["Maquette indice A (.rvt)", "Relevé de contrôle (PDF)"],
        "check": ["Fichier nommé et enregistré dans 02_Maquette", "DWG lié, épinglé, échelle vérifiée", "Murs et cloisons au bon type",
                  "Plancher bas et dalle du garage", "Relevé sans écart"],
    }


def s2():
    return {
        "n": 2, "date": "2027-01-15", "jour": "Ven. 15/01", "duree": "3 h",
        "titre": "Modifications et menuiseries",
        "prob": "Comment intégrer une demande de modification sans casser la maquette ?",
        "situation": "Le pôle réglementation a transmis ses fiches de modification lundi. Vous les appliquez à la maquette en choisissant et justifiant chaque solution, puis vous placez les menuiseries et les équipements.",
        "img": "villa-facade-nord.jpg",
        "acquis": [("S", "Ce qu'est une **famille** et un **type** de menuiserie, et leurs paramètres d'identité"),
                   ("S", "La traçabilité d'une modification : **indice**, registre"),
                   ("F", "Proposer et **justifier** une solution à un problème identifié"),
                   ("F", "Placer et repérer les **menuiseries**, éditer une **nomenclature**")],
        "synthese": [("Modifier", "Justifier", "Chaque modification appliquée a une solution argumentée et ses effets sur le projet identifiés."),
                     ("Tracer", "Indice B", "Toute modification transmise fait monter l'indice et s'inscrit au registre."),
                     ("Repérer", "F01 · P01", "Chaque menuiserie porte un repère unique (Marque) et une étiquette."),
                     ("Contrôler", "Nomenclature", "La nomenclature compte et dimensionne les menuiseries : elle sert au contrôle et au descriptif.")],
        "parties": [
            ("40 min", "Appliquer les fiches de modification",
             "<p>Pour chaque fiche reçue d'U21 : choisissez une solution, appliquez-la, notez ses effets sur le projet.</p>"
             + fiche("A · Traitement des fiches de modification",
                     liste("", ["Fiche n°", "Modification demandée", "Solution retenue et justification", "Effets sur le projet (surfaces, plans, façades)", "Faite ?"], n=4))
             + methode("Exemple de raisonnement", "<p>Garage trop court pour une place de 2,5 × 5 m : allonger le garage (surface et emprise modifiées, façade Ouest reprise) ou créer des places extérieures (plan de masse et pleine terre modifiés). On retient la solution qui respecte le PLU avec le moins d'effets sur le reste du projet.</p>")),
            ("90 min", "Menuiseries et équipements",
             ol(["Placez portes, fenêtres et baies selon l'esquisse (familles du gabarit), en respectant les hauteurs d'appui des façades.",
                 "Renseignez la <b>Marque</b> de chaque type : F01, F02… pour les fenêtres, P01… pour les portes. Étiquetez-les en plan.",
                 "Placez les équipements sanitaires et la cuisine en respectant les dégagements.",
                 "Ouvrez les nomenclatures de portes et de fenêtres du gabarit et vérifiez-les."])),
            ("40 min", "Contrôle de la maquette",
             fiche("B · Contrôle – maquette indice B",
                   champs(("Nombre de fenêtres et baies",), ("Nombre de portes",), ("Surface totale des baies (m²)",)),
                   coches("Points de contrôle", ["Repères uniques et étiquettes en plan", "Sens d'ouverture cohérents", "Hauteurs d'appui conformes aux façades",
                                                 "Équipements placés, dégagements respectés", "Modifications d'U21 intégrées", "Registre des modifications à jour (indice B)"]))),
            ("10 min", "Bilan", "<p>Enregistrez l'indice B et téléchargez votre fiche.</p>"),
        ],
        "donne": [("#", "Fiches de modification d'U21 (dossier partagé)"), (R + "G06_Menuiseries_Equipements.pdf", "Guide G06 · Menuiseries et équipements (PDF)"),
                  (R + "T4_Liste_controle_maquette_AVP.pdf", "Liste de contrôle de la maquette (PDF)"), (R + "G10_EXTENSION_Piscine.pdf", "Extension facultative : piscine (PDF)")],
        "livrables": ["Maquette indice B (.rvt)", "Fiche de traitement des modifications (PDF)"],
        "check": ["Toutes les fiches d'U21 traitées et justifiées", "Menuiseries repérées et étiquetées", "Nomenclatures vérifiées", "Indice B enregistré"],
    }


def s3():
    return {
        "n": 3, "date": "2027-01-22", "jour": "Ven. 22/01", "duree": "4 h",
        "titre": "Toiture, site et plan de masse",
        "prob": "Comment démontrer sur le plan de masse que l'implantation respecte le PLU ?",
        "situation": "La maquette prend forme. Vous modélisez la toiture conforme au PLU, puis implantez la maison sur son terrain et produisez le plan de masse PC02, pièce clé pour l'instructeur.",
        "img": "villa-plan-masse.jpg",
        "acquis": [("S", "Les règles d'implantation : **reculs**, **hauteur absolue**, unité foncière"),
                   ("S", "Le contenu obligatoire d'un **plan de masse PC02**"),
                   ("F", "Modéliser une **toiture à quatre pentes** avec débord et pente imposée"),
                   ("F", "Modéliser le **terrain** et les **limites**, coter les reculs")],
        "synthese": [("Toiture", "30 %", "Quatre pentes, toutes les lignes définissent la pente. Débord de 50 cm depuis le nu de l'enduit."),
                     ("Hauteur", "≈ 4,58 m", "Faîtage moins terrain naturel. Le PLU autorise 9 m au maximum."),
                     ("Implantation", "3 m / H/2", "3 m de la voie ; H/2 et au moins 3 m des limites séparatives et du fond."),
                     ("Plan de masse", "1/200", "Cotes en 3 dimensions, reculs, accès, stationnement, réseaux, plantations, Nord, cônes de vue.")],
        "parties": [
            ("60 min", "Toiture et plafonds",
             ol(["Vue en plan EGOUT : Toit par tracé, mode <b>Choisir des murs</b>, débord 50 cm, « Définit la pente » cochée sur toutes les lignes.",
                 "Pente 30 %, niveau de base EGOUT, type <span class=\"mono\">TOIT_Tuiles_TC_Charpente</span>.",
                 "Attachez les murs extérieurs à la toiture (Attacher haut).",
                 "Plafonds automatiques dans les pièces chauffées (type avec isolant soufflé), garage à part.",
                 "Placez une cote altimétrique sur le faîtage en façade."])
             + fiche("A · Contrôle de la toiture",
                     champs(("Pente relevée (%)",), ("Débord relevé (cm)",), ("Altitude du faîtage (m)",), ("Hauteur absolue TN → faîtage (m)",)),
                     choix("Conformité au PLU (pente 25 à 35 %, hauteur ≤ 9 m, tuiles terre cuite)", ["Conforme", "Non conforme"]))),
            ("80 min", "Terrain et implantation",
             ol(["Vue Site : liez <span class=\"mono\">VILLA_Cadastre_AD276-AD277.dwg</span>, contrôlez l'échelle, orientez le Nord.",
                 "Tracez les limites de propriété AD 276 et AD 277 et comparez leurs surfaces aux contenances cadastrales.",
                 "Créez le solide topographique au niveau TN, subdivisez l'allée, la terrasse, le stationnement.",
                 "Positionnez la maison et cotez les reculs."])
             + fiche("B · Vérification de l'implantation",
                     grille("", ["Règle UB", "Exigence", "Valeur mesurée", "Conforme ?"],
                            [["Recul sur voie", "≥ 3 m"], ["Recul sur limite séparative latérale", "≥ H/2 et ≥ 3 m"], ["Recul en fond de terrain", "≥ H/2 et ≥ 3 m"],
                             ["Stationnement", "Places de 2,5 × 5 m"], ["Pleine terre", "≥ 60 % du terrain"]], ["donne", "text", ("select", ["Oui", "Non"])]),
                     champs(("Surface mesurée AD 276 (m²)",), ("Surface mesurée AD 277 (m²)",)))),
            ("90 min", "Plan de masse PC02 et plan du RdC",
             ol(["Dupliquez la vue Site avec détails, renommez-la <b>PC02 – PLAN DE MASSE</b>, échelle 1/200.",
                 "Ajoutez les annotations de la liste ci-dessous.",
                 "Finalisez la vue <b>PLAN RDC</b> : cotations extérieures et intérieures, étiquettes de pièces (nom et surface)."])
             + fiche("C · Contenu du plan de masse",
                     coches("", ["Cotes des limites et des reculs", "Cotes de niveau TN, RdC, faîtage", "Flèche Nord et échelle graphique", "Accès, stationnement, clôture, portail",
                                 "Raccordements eau potable, eaux usées, eaux pluviales, électricité (légende)", "Dispositif de gestion des eaux pluviales",
                                 "Arbres conservés, plantés ou abattus", "Cônes de vue PC07 et PC08 (photos d'U23)"]))),
            ("10 min", "Bilan", "<p>Enregistrez l'indice C. La maquette sera exploitée par U23 et contrôlée par U21.</p>"),
        ],
        "donne": [(R + "VILLA_Cadastre_AD276-AD277.dwg", "Fond cadastral (DWG)"), (R + "G05_Toiture_4_pentes_Plafonds.pdf", "Guide G05 · Toiture et plafonds (PDF)"),
                  (R + "G07_Site_Implantation_Plan_de_masse.pdf", "Guide G07 · Site et plan de masse (PDF)"),
                  (R + "M03_Fiche_methode_Plan_de_masse_PC02.pdf", "Fiche méthode M03 · Plan de masse (PDF)"),
                  (R + "G08_Vues_Cotation_Feuilles_PDF.pdf", "Guide G08 · Vues et cotation (PDF)")],
        "livrables": ["Maquette indice C (.rvt)", "Fiches de contrôle (PDF)"],
        "check": ["Toiture 4 pentes conforme", "Terrain et limites modélisés", "Reculs cotés et conformes", "Plan de masse complet", "Plan RdC coté"],
    }


def s4():
    return {
        "n": 4, "date": "2027-01-29", "jour": "Ven. 29/01", "duree": "3 h",
        "titre": "Façades, coupes et mises en page",
        "prob": "Comment représenter les volumes du projet de façon lisible et conforme pour l'instructeur ?",
        "situation": "Le dossier de permis se termine. Vous produisez les façades, la coupe sur terrain et la justification de la surface de plancher, puis vous mettez en page toutes vos pièces. Elles partent ce soir vers le pôle réglementation pour le contrôle de lundi.",
        "img": "villa-coupe.jpg",
        "acquis": [("S", "Les informations attendues sur les **façades PC05** et la **coupe PC03**"),
                   ("S", "La justification de la **surface de plancher** par un plan de surface"),
                   ("F", "Annoter façades et coupes : **niveaux**, **matériaux**, **teintes**"),
                   ("F", "Mettre en page des **feuilles A3** avec cartouche et exporter en PDF nommés")],
        "synthese": [("Façades", "PC05", "Les 4 façades et la toiture : niveaux TN, égout, faîtage ; matériaux et teintes."),
                     ("Coupe", "PC03", "Le profil du terrain naturel et du terrain fini, l'implantation en hauteur."),
                     ("Surface", "≈ 147 m²", "Plan de surface au nu intérieur, garage exclu : il confirme le calcul d'U21."),
                     ("Feuilles", "1 pièce = 1 feuille", "Titre, numéro de pièce, échelle, Nord, cartouche complet ; PDF nommés selon le bordereau.")],
        "parties": [
            ("50 min", "Façades",
             ol(["Ouvrez les quatre élévations ; appliquez les matériaux de la planche des teintes d'U23.",
                 "Cotez les niveaux : TN, sol fini, égout, faîtage.",
                 "Annotez les matériaux et les teintes (étiquettes de matériau)."])),
            ("35 min", "Coupe sur terrain",
             ol(["Créez la coupe AA' passant par le séjour, prolongée sur le terrain.",
                 "Faites apparaître le terrain naturel et le terrain fini, les niveaux et la hauteur totale."])),
            ("35 min", "Pièces et surface de plancher",
             ol(["Placez les pièces et vérifiez leurs noms et surfaces.",
                 "Créez le plan de surface « surface de plancher » : contour au nu intérieur, garage exclu.",
                 "Éditez la nomenclature de surface."])
             + fiche("A · Justification de la surface de plancher",
                     champs(("Surface de plancher de la maquette (m²)",), ("Surface de plancher calculée par U21 (m²)",), ("Écart (m²)",)),
                     champ("Explication de l'écart éventuel", 2),
                     choix("Recours obligatoire à l'architecte ?", ["Oui", "Non"]))),
            ("50 min", "Mises en page et export",
             ol(["Une feuille A3 par pièce : PC01, PC02, PC03, PC05, plus la justification de surface.",
                 "Révision : indice A – Dépôt PC.",
                 "Exportez un PDF par feuille, nommé <span class=\"mono\">NOM_Prenom_PC02_Plan-de-masse.pdf</span>."])
             + fiche("B · Contrôle des feuilles",
                     grille("", ["Feuille", "Échelle", "Titre et n°", "Nord / cartouche", "PDF exporté"],
                            ["PC01 · Plan de situation", "PC02 · Plan de masse", "PC03 · Coupe sur terrain", "PC05 · Façades et toiture", "Justification de la surface de plancher"],
                            ["text", ("select", ["Oui", "Non"]), ("select", ["Oui", "Non"]), ("select", ["Oui", "Non"])]))
             + transmettre("U21", "Déposez vos PDF dans le dossier partagé ce soir : ils seront contrôlés lundi.")),
            ("10 min", "Bilan", "<p>Vérifiez que les surfaces sont identiques sur la justification, le Cerfa d'U21 et la notice d'U23.</p>"),
        ],
        "donne": [(R + "R07_Fiche_methode_Coupes_Facades_Annotations.pdf", "Fiche R07 · Coupes, façades, annotations (PDF)"),
                  (R + "G09_Pieces_Surfaces_SP.pdf", "Guide G09 · Pièces et surface de plancher (PDF)"),
                  (R + "G11_Dossier_PC_pieces_graphiques.pdf", "Guide G11 · Pièces graphiques du PC (PDF)"),
                  (R + "M09_Fiche_memoire_Feuilles_mise_en_page_Revit.pdf", "Mémo M09 · Feuilles et mise en page (PDF)"),
                  ("#", "Planche des teintes d'U23 (dossier partagé)")],
        "livrables": ["PC01, PC02, PC03, PC05 et justification de surface (PDF)", "Fiches de contrôle (PDF)"],
        "check": ["4 façades annotées", "Coupe sur terrain", "Surface de plancher justifiée", "Feuilles complètes, PDF nommés", "PDF déposés pour U21"],
    }


def s5():
    return {
        "n": 5, "date": "2027-02-05", "jour": "Ven. 5/02", "duree": "4 h",
        "titre": "Insertion, détail et rendu",
        "prob": "Le dossier graphique est-il prêt à être déposé ?",
        "situation": "Dernière séance : vous corrigez les anomalies relevées au contrôle instructeur, réalisez l'insertion paysagère PC06 sous Twinmotion, dessinez un détail à main levée comme à l'examen, puis rendez le dossier complet.",
        "img": "villa-facade-est.jpg",
        "acquis": [("S", "Le rôle du **document d'insertion PC06** et ses exigences (point de vue, proportions)"),
                   ("S", "La constitution d'un **seuil de baie** de plain-pied (sans marche)"),
                   ("F", "Produire un rendu **Twinmotion** et l'insérer dans une photo du site"),
                   ("F", "Dessiner un **détail à main levée** à l'échelle, matériaux désignés")],
        "synthese": [("Insertion", "Même point de vue", "Le rendu reprend la position et la focale de la photo PC06 ; l'échelle se cale sur un élément connu."),
                     ("Twinmotion", "PNG transparent", "Le rendu avec fond transparent se superpose proprement à la photo du site."),
                     ("Détail", "1/5", "Coupe verticale du seuil : dallage, isolant, chape, revêtement, menuiserie, appui, désignation de chaque matériau."),
                     ("Rendu", ".rvt + .ifc", "La maquette se rend au format natif et au format d'échange IFC, comme à l'épreuve E22.")],
        "parties": [
            ("40 min", "Corrections après contrôle",
             fiche("A · Corrections",
                   liste("", ["Remarque de l'instructeur", "Pièce concernée", "Correction apportée"], n=4))),
            ("90 min", "Insertion paysagère PC06 sous Twinmotion",
             ol(["Dans Revit, ouvrez une vue 3D et lancez la synchronisation Twinmotion (Direct Link) ou exportez la maquette.",
                 "Dans Twinmotion : vérifiez les matériaux (planche des teintes d'U23), ajoutez la végétation et la clôture.",
                 "Placez la caméra au point de vue de la capture PC06 d'U23 (hauteur d'œil, direction). Réglez la focale pour retrouver les proportions de la photo.",
                 "Exportez l'image en PNG <b>avec fond transparent</b>, à la résolution de la photo.",
                 "Superposez le rendu à la photo dans Photopea ou GIMP ; calez l'échelle sur un élément connu (portail, voiture, clôture).",
                 "Mettez l'image en page sur une feuille A3 avec cartouche : <b>PC06</b>."])
             + fiche("B · Fiche de l'insertion",
                     champs(("Photo du site utilisée (nom du fichier)",), ("Élément de référence pour l'échelle",), ("Focale ou angle de vue réglé",)),
                     coches("Contrôle", ["Même point de vue que la photo", "Proportions vérifiées", "Teintes identiques aux façades et à la notice", "Végétation projetée ajoutée",
                                         "PC06 exporté en PDF"]))),
            ("60 min", "Détail à main levée",
             "<p>Sur feuille A4, au crayon, à l'échelle 1/5 : coupe verticale sur le seuil de la baie du séjour donnant sur la terrasse, sans marche entre l'intérieur et l'extérieur.</p>"
             + fiche("C · Désignation des matériaux du détail",
                     liste("", ["Repère", "Matériau / ouvrage", "Épaisseur"], n=6, exemple=["1", "Dallage béton armé", "12 cm"]),
                     coches("Auto-contrôle", ["Échelle 1/5 respectée", "Tous les matériaux désignés", "Hachures conventionnelles", "Continuité de l'isolation traitée",
                                              "Seuil sans ressaut, écoulement de l'eau vers l'extérieur"]))),
            ("50 min", "Rendu du dossier",
             fiche("D · Rendu final",
                   coches("", ["Maquette TEBAA_NOM_Prenom_Villa.rvt", "Export .ifc", "PC01 · Plan de situation", "PC02 · Plan de masse", "PC03 · Coupe",
                               "PC05 · Façades et toiture", "PC06 · Insertion", "Justification de la surface de plancher", "Détail à main levée (scan ou photo)",
                               "Tous les fichiers nommés et déposés dans 03_Livrables/U22"]))),
        ],
        "donne": [(R + "R10_Fiche_methode_Export_3D_Insertion.pdf", "Fiche R10 · Vue 3D et insertion (PDF)"), ("#", "Capture PC06 d'U23 (dossier partagé)"),
                  ("#", "Grille du contrôle instructeur d'U21"), ("https://www.photopea.com/", "Photopea (retouche en ligne)")],
        "livrables": ["PC06 (PDF)", "Détail à main levée", "Maquette .rvt et .ifc", "Dossier graphique complet"],
        "check": ["Anomalies corrigées", "Insertion PC06 réalisée", "Détail dessiné et désigné", "Maquette exportée en IFC", "Dossier complet déposé"],
    }


SEANCES = [s1, s2, s3, s4, s5]
