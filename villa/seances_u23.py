# -*- coding: utf-8 -*-
"""U23 – Présentation et communication (M. Gauzert, jeudi 2 h)."""
from fiches import *

R = "ressources/"


def s1():
    return {
        "n": 1, "date": "2027-01-07", "jour": "Jeu. 7/01", "duree": "2 h",
        "titre": "Analyse du site et prises de vue",
        "prob": "Dans quel paysage la maison va-t-elle s'insérer, et d'où faut-il la montrer ?",
        "situation": "Le service instructeur veut voir le terrain et son environnement : deux photos (PC07 et PC08) et une image du projet dans son site (PC06). Faute de visite, vous travaillez sur Street View. Vos points de vue partent vers le pôle BIM (U22), qui calera sa vue d'insertion dessus.",
        "img": "villa-plan-masse.jpg",
        "acquis": [("S", "Le rôle des pièces **PC06**, **PC07** et **PC08** du permis de construire"),
                   ("S", "Les éléments d'un paysage urbain : gabarits, toitures, teintes, clôtures, végétation"),
                   ("F", "Choisir un **point de vue** pertinent et le **repérer** sur un plan (cône de vue)"),
                   ("F", "Décrire un site avec le vocabulaire professionnel")],
        "synthese": [("Environnement proche", "PC07", "Le terrain et ses abords immédiats, vus depuis la rue."),
                     ("Environnement lointain", "PC08", "Le terrain dans le paysage : la photo montre comment le projet s'inscrit dans le quartier."),
                     ("Insertion", "PC06", "Le projet dessiné dans la photo du site, au même point de vue et à la bonne échelle."),
                     ("Repérage", "① ②", "Chaque prise de vue est repérée par un cône de vue numéroté sur le plan de situation ou de masse.")],
        "parties": [
            ("15 min", "Lancement", "<p>Présentation du pôle image : ce que vous produirez d'ici le 4 février (photos, perspective, notice, maquette d'étude).</p>"),
            ("45 min", "Lire le site",
             "<p>Ouvrez Google Maps, adresse <b>71 avenue Maurice Sarraut, 11500 Quillan</b>, puis Street View. Parcourez la rue dans les deux sens.</p>"
             + fiche("A · Fiche d'analyse du site",
                     champs(("Type de rue (largeur, trottoir, stationnement)",), ("Gabarit des constructions voisines (plain-pied, R+1…)",),
                            ("Formes et matériaux des toitures",), ("Matériaux et teintes des façades",), ("Clôtures et portails observés",),
                            ("Végétation (haies, arbres, jardins)",)),
                     champ("Ambiance générale du quartier en deux phrases", 2))),
            ("50 min", "Choisir les points de vue",
             "<p>Faites trois captures d'écran Street View et enregistrez-les dans <span class=\"mono\">03_Livrables/U23</span>. Repérez chaque prise de vue par un cône numéroté sur le plan cadastral.</p>"
             + fiche("B · Prises de vue",
                     grille("", ["Pièce", "Position de la prise de vue", "Direction (vers…)", "Ce que montre l'image", "Nom du fichier"],
                            ["PC07 · environnement proche", "PC08 · environnement lointain", "PC06 · point de vue de l'insertion"], ["text", "text", "text", "text"]),
                     coches("", ["Cônes de vue ① ② ③ dessinés sur le plan cadastral", "Captures nommées NOM_Prenom_PC07.jpg, PC08, PC06"]))
             + methode("Bien choisir une prise de vue", ul([
                 "PC07 : depuis la rue, face au terrain, à hauteur d'œil. On doit voir l'accès et les voisins immédiats.",
                 "PC08 : plus loin, avec le recul nécessaire pour voir le terrain dans le quartier ou le paysage.",
                 "PC06 : un point de vue d'où la maison sera bien visible, sans obstacle au premier plan.",
                 "Une photo sans repérage sur un plan est une pièce incomplète."]))
             + transmettre("U22", "Déposez la capture PC06 et sa position dans le dossier partagé : le pôle BIM s'en servira pour l'insertion Twinmotion.")),
            ("10 min", "Bilan", "<p>Mise en commun des points de vue retenus. Téléchargez votre fiche en PDF.</p>"),
        ],
        "donne": [(R + "Plan_cadastral_AD276-AD277.pdf", "Plan cadastral (PDF)"), ("https://www.google.fr/maps/place/71+Av.+Maurice+Sarraut,+11500+Quillan", "Google Maps / Street View"),
                  (R + "M06_Fiche_methode_PC04_PC06_PC07_PC08.pdf", "Fiche méthode M06 · PC04 à PC08 (PDF)")],
        "livrables": ["Fiche d'analyse du site (PDF)", "Captures PC06, PC07, PC08 repérées"],
        "check": ["Site décrit sur 6 critères", "3 prises de vue choisies et justifiées", "Cônes de vue sur le plan", "Capture PC06 déposée pour U22"],
    }


def s2():
    return {
        "n": 2, "date": "2027-01-14", "jour": "Jeu. 14/01", "duree": "2 h",
        "titre": "Construire la perspective",
        "prob": "Comment représenter la villa telle que l'œil la voit depuis la rue ?",
        "situation": "Le client a du mal à lire les plans. Le chef de projet vous demande une perspective dessinée à la main depuis la rue, à partir du plan et des façades de l'esquisse, en intégrant les modifications demandées par le pôle réglementation.",
        "img": "villa-facade-est.jpg",
        "acquis": [("S", "Les éléments d'une perspective conique : **ligne d'horizon**, **points de fuite**, **ligne de terre**"),
                   ("S", "La différence entre perspective **cavalière**, **axonométrique** et **conique**"),
                   ("F", "Construire une perspective conique à **deux points de fuite** à partir d'un plan et d'une façade"),
                   ("F", "Reporter les hauteurs à partir d'une **ligne de mesure**")],
        "synthese": [("Ligne d'horizon", "1,60 m", "La ligne d'horizon est à hauteur des yeux de l'observateur debout."),
                     ("Fuyantes", "2 PF", "Les deux familles de lignes horizontales du bâtiment fuient vers deux points placés sur la ligne d'horizon."),
                     ("Verticales", "Restent verticales", "En perspective à deux points de fuite, les arêtes verticales restent verticales et parallèles."),
                     ("Hauteurs", "Ligne de mesure", "Les hauteurs se reportent en vraie grandeur sur l'arête la plus proche, puis fuient vers les PF.")],
        "parties": [
            ("30 min", "Principes",
             "<p>Le professeur présente la méthode au tableau sur un volume simple. Répondez, puis faites l'exercice du cube sur papier.</p>"
             + fiche("A · Les mots de la perspective",
                     champs(("Ligne d'horizon : définition",), ("Point de fuite : définition",), ("Ligne de terre : définition",)),
                     choix("Quelle perspective garde les dimensions réelles en profondeur ?", ["Cavalière", "Conique", "Aucune des deux"]),
                     choix("Où sont placés les points de fuite ?", ["Sur la ligne de terre", "Sur la ligne d'horizon", "N'importe où"]))),
            ("80 min", "Construire la perspective de la villa",
             "<p>Format A3 paysage, crayon HB, règle et équerre. Travaillez à partir du plan RdC et des façades de l'esquisse, modifiés selon les fiches d'U21.</p>"
             + figure("villa-facade-est.jpg", "Esquisse ESQ02 · façade Est")
             + ol(["Choisissez le point de vue (celui de PC06) et tracez la <b>ligne d'horizon</b> à 1,60 m au-dessus de la ligne de terre.",
                   "Placez le plan incliné en haut de la feuille et l'observateur en bas ; tracez les rayons visuels parallèles aux façades pour trouver les <b>deux points de fuite</b>.",
                   "Tracez l'arête verticale la plus proche : c'est la <b>ligne de mesure</b>. Reportez-y les hauteurs (sol fini, égout +3,00 m, faîtage).",
                   "Reportez les angles du plan, puis tracez les fuyantes de chaque façade vers son point de fuite.",
                   "Placez les baies, puis la toiture à quatre pentes (débord de 50 cm, faîtage et arêtiers).",
                   "Vérifiez les proportions avec l'esquisse avant de passer à la mise au net."])
             + fiche("B · Paramètres de votre perspective",
                     champs(("Échelle du plan utilisé",), ("Position de l'observateur (distance, côté)",), ("Hauteur de la ligne d'horizon",)),
                     coches("Auto-contrôle", ["Les deux PF sont sur la ligne d'horizon", "Les verticales sont verticales", "Les hauteurs partent de la ligne de mesure",
                                              "La toiture a quatre pentes, sans pignon", "Les modifications d'U21 sont intégrées"]))),
            ("10 min", "Bilan", "<p>Photographiez votre construction et déposez-la dans <span class=\"mono\">03_Livrables/U23</span>.</p>"),
        ],
        "donne": [(R + "VILLA_Esquisse_ESQ01-03.pdf", "Esquisse : plan et façades (PDF)"), ("dossier.html", "Dossier client"),
                  ("#", "Fiches de modification d'U21 (dossier partagé)")],
        "livrables": ["Perspective construite au crayon (A3)", "Fiche des paramètres (PDF)"],
        "check": ["Vocabulaire maîtrisé", "Construction complète au crayon", "Auto-contrôle coché", "Photo déposée"],
    }


def s3():
    return {
        "n": 3, "date": "2027-01-21", "jour": "Jeu. 21/01", "duree": "2 h",
        "titre": "Mise au net et couleur",
        "prob": "Comment rendre lisibles les matériaux et les teintes pour le client, dans le respect du PLU ?",
        "situation": "La construction est validée. Vous mettez la perspective au net et en couleur. Les teintes et matériaux choisis doivent respecter les règles d'aspect transmises par le pôle réglementation : la planche des teintes part ensuite vers le pôle BIM pour la maquette et l'insertion.",
        "img": "villa-facade-nord.jpg",
        "acquis": [("S", "Les règles d'aspect extérieur du PLU : enduits, teintes, toiture, menuiseries, clôtures"),
                   ("S", "Les **plans** d'une image : premier plan, sujet, arrière-plan"),
                   ("F", "Mettre au net un dessin : **hiérarchie des traits**, ombres, végétation"),
                   ("F", "Constituer une **planche de teintes et matériaux** cohérente et conforme")],
        "synthese": [("Le trait", "3 épaisseurs", "Trait fort pour les contours proches, moyen pour les ouvertures, fin pour les détails et l'arrière-plan."),
                     ("La couleur", "Conforme PLU", "Enduit taloché d'une teinte non blanche, tuiles de teinte terre cuite, teintes de menuiseries autorisées."),
                     ("La profondeur", "3 plans", "Premier plan (clôture, végétation), sujet (la maison), arrière-plan (ciel, collines)."),
                     ("La cohérence", "1 seule planche", "Les teintes de la perspective, des façades, de la notice et de l'insertion sont les mêmes.")],
        "parties": [
            ("50 min", "Mise au net",
             "<p>Sur calque ou sur la construction gommée : repassez les traits utiles au feutre fin, ajoutez le terrain, la clôture, le portail et la végétation projetée.</p>"
             + coches("", ["Trois épaisseurs de trait respectées", "Traits de construction effacés", "Terrain, clôture et portail dessinés", "Végétation au premier plan et autour de la maison"])),
            ("55 min", "Couleurs et matériaux",
             "<p>Choisissez les teintes à partir des souhaits du client et des règles d'aspect transmises par U21. Indiquez une référence de nuancier pour chaque teinte.</p>"
             + fiche("A · Planche des teintes et matériaux",
                     grille("", ["Élément", "Matériau", "Teinte (référence de nuancier)", "Conforme au PLU ?"],
                            ["Façade principale", "Façade secondaire (deuxième teinte)", "Toiture", "Menuiseries extérieures", "Volets roulants (coffres)",
                             "Porte de garage", "Clôture", "Portail coulissant"], ["text", "text", ("select", ["Oui", "Non", "À vérifier"])]),
                     champ("Justification de vos choix (souhaits du client, PLU, site)", 3))
             + transmettre("U22", "Déposez la planche des teintes dans le dossier partagé : le pôle BIM l'applique aux matériaux de la maquette vendredi.")),
            ("15 min", "Bilan", "<p>Affichage des perspectives et critique collective : lisibilité, proportions, conformité des teintes.</p>"),
        ],
        "donne": [("#", "Règles d'aspect d'U21 (dossier partagé)"), ("dossier.html", "Dossier client (souhaits architecturaux)"),
                  (R + "PLUi_CCPA_Reglement.pdf", "Règlement du PLUi, aspect extérieur (PDF)")],
        "livrables": ["Perspective en couleur (A3)", "Planche des teintes et matériaux (PDF)"],
        "check": ["Perspective mise au net", "Couleurs posées, profondeur rendue", "8 éléments renseignés avec teinte et référence",
                  "Conformité au PLU vérifiée", "Planche déposée pour U22"],
    }


def s4():
    rubriques = [("1. État initial du terrain et de ses abords", "Superficie, parcelles, topographie, végétation, constructions voisines, accès, réseaux."),
                 ("2. Aménagement du terrain", "Ce qui est modifié ou conservé : terrassements, plantations, gestion des eaux pluviales."),
                 ("3. Implantation, organisation et volume", "Forme de la maison, reculs, hauteur, rapport avec les maisons voisines."),
                 ("4. Traitement des limites", "Clôtures (type, hauteur), haies, portail."),
                 ("5. Matériaux et couleurs", "Façades, toiture, menuiseries, volets, descentes d'eaux pluviales."),
                 ("6. Espaces libres et plantations", "Espaces verts, arbres, part de pleine terre."),
                 ("7. Accès et stationnement", "Accès véhicules et piétons, nombre et dimensions des places.")]
    return {
        "n": 4, "date": "2027-01-28", "jour": "Jeu. 28/01", "duree": "2 h",
        "titre": "Notice descriptive PC04",
        "prob": "Comment présenter en texte le parti architectural du projet au service instructeur ?",
        "situation": "Le dossier de permis approche. Vous rédigez la notice PC04, qui décrit en texte ce que les plans ne disent pas. Elle part aujourd'hui vers le pôle réglementation, qui contrôle le dossier lundi.",
        "img": "villa-facade-est.jpg",
        "acquis": [("S", "Les **sept rubriques** de la notice PC04 (article R431-8 du Code de l'urbanisme)"),
                   ("S", "La différence entre décrire un projet et recopier une règle"),
                   ("F", "Rédiger une notice **claire, structurée et argumentée**"),
                   ("F", "Vérifier la **cohérence** des chiffres avec le Cerfa et les plans")],
        "synthese": [("Structure", "7 rubriques", "État initial, aménagement, implantation, limites, matériaux, espaces libres, accès."),
                     ("Rédaction", "Au présent", "Phrases courtes, sans jargon : la notice est lue par l'instructeur et parfois par les voisins."),
                     ("Contenu", "Le projet", "On décrit le projet (« tuiles de teinte terre cuite »), pas la règle (« conformément à l'article… »)."),
                     ("Cohérence", "Mêmes chiffres", "Surfaces, hauteurs et teintes identiques au Cerfa, aux plans et à l'insertion.")],
        "parties": [
            ("15 min", "Lire une notice", "<p>Analyse collective d'une notice réelle projetée : qu'apprend-on qu'on ne voit pas sur les plans ?</p>"),
            ("85 min", "Rédiger la notice de la villa",
             "<p>Rédigez chaque rubrique en 3 à 6 lignes. Appuyez-vous sur votre analyse du site, la note d'études d'U21 et votre planche des teintes.</p>"
             + fiche("A · Notice descriptive PC04 – Villa DUPONT", *[champ(t, 4, ph=p) for t, p in rubriques])
             + methode("Ce qu'attend l'instructeur", ul([
                 "Une notice d'une à deux pages, au présent, sans jargon.",
                 "Des valeurs chiffrées : superficie, reculs, hauteur, pleine terre, nombre de places.",
                 "Les mêmes matériaux et teintes que sur les façades (PC05) et l'insertion (PC06).",
                 "Pas de copier-coller du règlement : on décrit le projet."]))
             + transmettre("U21", "Déposez la notice en PDF dans le dossier partagé avant ce soir : elle sera contrôlée lundi.")),
            ("20 min", "Relecture croisée",
             coches("Grille de relecture", ["Les 7 rubriques sont traitées", "Les chiffres sont présents et cohérents", "Le texte décrit le projet, pas la règle",
                                            "Orthographe et vocabulaire professionnel soignés"])),
        ],
        "donne": [(R + "M06_Fiche_methode_PC04_PC06_PC07_PC08.pdf", "Fiche méthode M06 · Notice PC04 (PDF)"), ("dossier.html", "Dossier client"),
                  ("#", "Note d'études d'U21 (dossier partagé)")],
        "livrables": ["Notice PC04 (PDF)"],
        "check": ["7 rubriques rédigées", "Chiffres cohérents avec le Cerfa", "Relecture croisée faite", "Notice déposée pour U21"],
    }


def s5():
    return {
        "n": 5, "date": "2027-02-04", "jour": "Jeu. 4/02", "duree": "2 h",
        "titre": "Maquette d'étude",
        "prob": "Quels volumes représenter, et à quelle échelle, pour faire comprendre le projet ?",
        "situation": "Pour la réunion de présentation au client, l'agence veut une maquette volumétrique simple de la villa sur son terrain. Vous corrigez aussi votre notice d'après la grille du contrôle instructeur.",
        "img": "villa-coupe.jpg",
        "acquis": [("S", "Le rôle d'une **maquette d'étude** : comprendre les volumes, pas les détails"),
                   ("S", "Le passage des cotes réelles aux cotes de maquette : **échelle**"),
                   ("F", "Réaliser une maquette volumétrique **à l'échelle** et **cohérente** avec les plans"),
                   ("F", "Corriger une pièce écrite d'après un **contrôle**")],
        "synthese": [("Échelle", "1/200", "1 m réel = 5 mm sur la maquette. 17,86 m → 89 mm."),
                     ("Simplicité", "Volumes", "On représente les masses (murs, toiture, terrain), pas les menuiseries ni les détails."),
                     ("Contexte", "Le socle", "Le terrain et ses limites donnent l'implantation et les reculs."),
                     ("Contrôle", "Cotes", "Chaque dimension de la maquette se vérifie sur les plans de l'esquisse.")],
        "parties": [
            ("25 min", "Préparer les gabarits",
             "<p>Calculez les dimensions de maquette au 1/200, puis tracez les gabarits sur le carton plume (épaisseur 3 mm).</p>"
             + fiche("A · Dimensions de la maquette au 1/200",
                     grille("", ["Élément", "Dimension réelle (m)", "Dimension maquette (mm)"],
                            [["Longueur hors tout (façade Est)", "17,86"], ["Largeur hors tout (façade Nord)", "18,405"], ["Hauteur à l'égout", "3,00"],
                             ["Hauteur au faîtage", "≈ 4,58"], ["Débord de toiture", "0,50"], ["Côté du socle (terrain simplifié)", ""]], ["donne", "text"]),
                     champ("Comment avez-vous représenté la toiture à quatre pentes ?", 2))),
            ("70 min", "Réaliser la maquette",
             ol(["Découpez le socle et dessinez les limites du terrain et l'implantation (reculs).",
                 "Découpez et assemblez les murs du L, puis du garage.",
                 "Réalisez la toiture : un pan par versant, arêtiers et noue.",
                 "Ajoutez l'allée, la terrasse et quelques arbres simplifiés.",
                 "Contrôlez les dimensions avec la fiche A, puis photographiez la maquette (vue plongeante et vue depuis la rue)."])
             + coches("Auto-contrôle", ["Échelle respectée à 1 mm près", "Toiture sans pignon", "Implantation cohérente avec le plan de masse", "Travail propre et solide"])),
            ("25 min", "Corriger la notice",
             "<p>Reprenez la grille du contrôle instructeur reçue lundi et corrigez votre notice PC04 (séance 4).</p>"
             + fiche("B · Corrections de la notice", liste("", ["Remarque de l'instructeur", "Correction apportée"], n=3))),
        ],
        "donne": [(R + "VILLA_Esquisse_ESQ01-03.pdf", "Esquisse cotée (PDF)"), ("#", "Grille du contrôle instructeur d'U21"),
                  ("u23-s4.html", "Votre notice PC04 (séance 4)")],
        "livrables": ["Maquette d'étude au 1/200 et ses photos", "Notice PC04 corrigée (PDF)"],
        "check": ["Dimensions calculées", "Maquette terminée et contrôlée", "Photos déposées", "Notice corrigée et redéposée"],
    }


SEANCES = [s1, s2, s3, s4, s5]
