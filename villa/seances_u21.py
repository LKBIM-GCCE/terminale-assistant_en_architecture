# -*- coding: utf-8 -*-
"""U21 – Urbanisme et réglementation (M. Gauzert, lundi 3 h)."""
from fiches import *

R = "ressources/"
RISQUES = ["Inondation", "Remontée de nappe", "Séisme", "Retrait-gonflement des argiles", "Feu de forêt", "Radon"]
THEMES_UB = ["Destination (logement autorisé ?)", "Recul par rapport à la voie", "Recul par rapport aux limites séparatives",
             "Recul en fond de terrain", "Limite entre AD 276 et AD 277", "Hauteur maximale", "Toiture (pente, matériau, teinte)",
             "Façades (enduit, teintes)", "Menuiseries et volets", "Pompe à chaleur (unité extérieure)", "Clôtures et portail",
             "Espaces libres / pleine terre", "Stationnement", "Accès, eau potable, eaux usées", "Eaux pluviales"]
CONF = ("select", ["✔ conforme", "✘ non conforme", "? à vérifier"])


def s1():
    return {
        "n": 1, "date": "2027-01-04", "jour": "Lun. 4/01", "duree": "3 h",
        "titre": "Lancement et recueil des données",
        "prob": "Quelles démarches et quelles données faut-il pour avoir le droit de construire cette maison ?",
        "situation": "Premier jour à l'agence. M. et Mme DUPONT veulent faire construire leur maison à Quillan. Avant de vous confier le dossier, le chef de projet vérifie que vous maîtrisez le vocabulaire de l'acte de construire, puis vous demande de rassembler les données officielles du terrain.",
        "img": "villa-plan-masse.jpg",
        "acquis": [("S", "Les acteurs d'un projet : **maître d'ouvrage**, **maître d'œuvre**, bureaux d'études, entreprises, contrôle"),
                   ("S", "Les phases d'un projet et le moment du **permis de construire** (fin d'APD)"),
                   ("F", "Choisir l'autorisation adaptée : **rien, DP, PC ou PA**"),
                   ("F", "Trouver le **zonage**, les **références cadastrales** et les **risques** sur les sites officiels")],
        "synthese": [("Qui fait quoi", "MOA / MOE", "Le maître d'ouvrage commande, finance et dépose le permis. Le maître d'œuvre conçoit et prépare le dossier."),
                     ("Seuil architecte", "150 m²", "Au-delà de 150 m² de surface de plancher, un particulier doit faire appel à un architecte."),
                     ("Autorisation", "PC", "Construction neuve de plus de 20 m² : permis de construire (Cerfa 13406 pour une maison)."),
                     ("Le terrain", "2 549 m²", "Deux parcelles au même propriétaire = une seule unité foncière : les règles s'appliquent à l'ensemble.")],
        "parties": [
            ("20 min", "Lancement : l'agence et le projet",
             "<p>Présentation de l'agence (trois pôles : U21, U22, U23), du dossier client et du rendu du 5 février. Lisez le dossier client et complétez la fiche.</p>"
             + fiche("A · Le projet en bref",
                     champs(("Maître d'ouvrage",), ("Adresse du terrain",), ("Références cadastrales",), ("Contenance de chaque parcelle",),
                            ("Superficie du terrain retenue",), ("Document d'urbanisme et zone",)),
                     champ("Programme résumé (locaux principaux)", 3),
                     champ("Souhaits architecturaux du client", 3))),
            ("50 min", "Les acteurs et les phases du projet",
             "<p>À l'aide du diaporama, indiquez le rôle de chaque acteur, puis numérotez les phases de 1 à 8 dans l'ordre chronologique.</p>"
             + fiche("B · Acteurs et phases",
                     grille("Rôle des acteurs", ["Acteur", "Son rôle dans le projet"],
                            ["Maître d'ouvrage (MOA)", "Maître d'œuvre (MOE)", "Architecte", "Bureau d'études structure", "Bureau d'études fluides et thermique",
                             "Économiste de la construction", "Bureau de contrôle", "Coordonnateur SPS", "Entreprises de travaux", "Assistant en architecture (vous)"]),
                     grille("Ordre des phases", ["Phase", "Ordre (1 à 8)", "Acteurs principaux"],
                            ["DCE · Dossier de consultation des entreprises", "Programme", "Réception", "ESQ, APS, APD · Esquisse et avant-projet",
                             "Études préalables", "Chantier · EXE et DET", "PRO · Projet", "AOR · Assistance aux opérations de réception"]),
                     champ("À quel moment le permis de construire est-il déposé ?"))),
            ("40 min", "DP, PC, PA ou rien ?",
             "<p>Pour chaque situation, choisissez l'autorisation et justifiez en une ligne.</p>"
             + fiche("C · Choisir l'autorisation",
                     grille("", ["Situation", "Autorisation", "Justification"],
                            ["Abri de jardin de 4 m²", "Abri de jardin de 12 m²", "Garage indépendant de 25 m²", "Piscine non couverte de 32 m²",
                             "Extension de 30 m² d'une maison de 100 m², zone UB", "Extension de 30 m² d'une maison de 130 m², zone UB",
                             "Véranda accolée de 15 m²", "Maison neuve de 148 m² (villa DUPONT)", "Panneaux solaires sur une toiture existante",
                             "Division d'un terrain en 6 lots à bâtir"],
                            [("select", ["Rien", "DP", "PC", "PA"]), "text"]))
             + methode("Les seuils à connaître", ul([
                 "<b>≤ 5 m²</b> créés : aucune formalité (hors secteur protégé).",
                 "<b>5 à 20 m²</b> : déclaration préalable (DP). En zone U d'un PLU, une extension peut aller jusqu'à <b>40 m²</b> en DP.",
                 "<b>&gt; 20 m²</b> (ou &gt; 40 m² en extension en zone U) : permis de construire (PC).",
                 "Si la surface totale après travaux dépasse <b>150 m²</b> : PC et architecte obligatoires.",
                 "Piscine non couverte de 10 à 100 m² : DP. Lotissement avec voie commune : permis d'aménager (PA)."]))),
            ("60 min", "Recueil des données officielles",
             "<p>Comme en agence, vérifiez les données du dossier client sur les sites officiels : "
             "<a href=\"https://www.geoportail-urbanisme.gouv.fr/\" target=\"_blank\" rel=\"noopener\">Géoportail de l'urbanisme</a>, "
             "<a href=\"https://cadastre.gouv.fr/\" target=\"_blank\" rel=\"noopener\">cadastre.gouv.fr</a>, "
             "<a href=\"https://www.georisques.gouv.fr/\" target=\"_blank\" rel=\"noopener\">Géorisques</a>. Comparez avec le rapport Géorisques fourni.</p>"
             + fiche("D · Fiche de recueil des données du terrain",
                     champs(("Zone du PLUi relevée sur le Géoportail",), ("Prescriptions particulières sur le terrain",),
                            ("Références et contenances vérifiées sur le cadastre",), ("Voie d'accès au terrain",)),
                     grille("Risques à l'adresse", ["Risque", "Niveau", "Conséquence pour le projet"], RISQUES,
                            [("select", ["Aucun", "Faible", "Modéré", "Moyen", "Fort", "Existant"]), "text"]),
                     champ("Incohérences repérées entre les documents (adresse, surface, zonage…)", 3,
                           aide="Lisez attentivement l'adresse indiquée sur le rapport Géorisques."))
             + methode("Les sources officielles", tableau(["Site", "Ce que vous y trouvez"], [
                 ["Géoportail de l'urbanisme", "Zonage, règlement du PLU, prescriptions, servitudes"],
                 ["cadastre.gouv.fr", "Références cadastrales, contenance, plan de situation"],
                 ["Géorisques", "Risques naturels et technologiques à l'adresse"],
                 ["Légifrance", "Définitions officielles : surface de plancher, emprise au sol"]]))),
            ("10 min", "Bilan", "<p>Correction collective. Cochez ce que vous savez faire, puis téléchargez votre travail en PDF.</p>"),
        ],
        "donne": [(R + "VILLA_Esquisse_ESQ01-03.pdf", "Esquisse ESQ01 à ESQ03 (PDF)"), ("dossier.html", "Dossier client (page web)"),
                  (R + "Plan_cadastral_AD276-AD277.pdf", "Plan cadastral (PDF)"), (R + "Informations_parcelles_AD276-AD277.pdf", "Informations des parcelles (PDF)"),
                  (R + "Rapport_Georisques_AD276.pdf", "Rapport Géorisques (PDF)")],
        "livrables": ["Fiches A à D complétées (PDF)"],
        "check": ["Fiche « projet en bref » complète", "Rôle des 10 acteurs et ordre des phases", "10 situations justifiées",
                  "Zonage, cadastre et risques vérifiés sur les sites officiels", "Incohérences signalées", "PDF téléchargé et déposé"],
    }


def s2():
    return {
        "n": 2, "date": "2027-01-11", "jour": "Lun. 11/01", "duree": "3 h",
        "titre": "PLU et conformité de l'esquisse",
        "prob": "L'esquisse est-elle constructible telle quelle sur ce terrain ? Sinon, que faut-il modifier ?",
        "situation": "Le chef de projet veut savoir si l'esquisse de l'architecte respecte le PLUi avant de lancer la maquette. Vos fiches de modification partent ce soir vers le pôle BIM (U22) et le pôle image (U23) : ils les appliquent dès jeudi et vendredi.",
        "img": "villa-plan-rdc.jpg",
        "acquis": [("S", "Les pièces d'un PLU : **règlement graphique**, **règlement écrit**, **lexique**"),
                   ("S", "Le vocabulaire : alignement, limite séparative, unité foncière, hauteur absolue, pleine terre"),
                   ("F", "Traduire une règle du PLU en **contrainte chiffrée** et la confronter au projet"),
                   ("F", "Rédiger une **fiche de demande de modification** claire et sourcée")],
        "synthese": [("Recul sur voie", "≥ 3 m", "Mesuré depuis l'alignement (limite terrain / voie), jusqu'au nu de la façade."),
                     ("Limites séparatives", "H/2 ≥ 3 m", "Distance au moins égale à la moitié de la hauteur, jamais inférieure à 3 m. Pas de recul sur la limite interne AD 276 / AD 277."),
                     ("Toiture", "25 à 35 %", "Toiture en pente, tuiles de teinte terre cuite. Pas de PAC en toiture."),
                     ("Pleine terre", "≥ 60 %", "Terrain de plus de 2 000 m² : au moins 60 % de pleine terre, soit environ 1 530 m².")],
        "parties": [
            ("20 min", "Lire le règlement de la zone UB",
             "<p>Ouvrez le règlement du PLUi. Repérez les trois parties utiles et notez les pages.</p>"
             + fiche("A · Se repérer dans le PLUi",
                     grille("", ["Partie du règlement", "Pages", "À quoi elle sert pour le projet"],
                            ["Dispositions générales", "Chapitre de la zone UB", "Lexique"], ["text", "text"])),
             ),
            ("90 min", "Tableau des contraintes",
             "<p>Pour chaque thème, relevez la règle (avec sa page), traduisez-la en exigence chiffrée, mesurez la valeur sur l'esquisse et concluez.</p>"
             + figure("villa-plan-rdc.jpg", "Esquisse ESQ01 · plan du rez-de-chaussée")
             + fiche("B · Tableau des contraintes de la zone UB",
                     grille("", ["Thème", "Source (page)", "Exigence chiffrée", "Projet (esquisse)", "Conforme ?", "Solution proposée"],
                            THEMES_UB, ["text", "text", "text", CONF, "text"], cls="large"))
             + methode("Traduire une règle en contrainte", "<p>Exemple fictif :</p>" + tableau(
                 ["Règle (extrait)", "Contrainte chiffrée", "Valeur projet", "Conforme ?"],
                 [["« Distance au moins égale à la moitié de la hauteur, sans être inférieure à 3 m »", "H = 5 m → H/2 = 2,5 m → 3 m minimum", "4,20 m", "✔"],
                  ["« Pente de toiture comprise entre 30 % et 40 % »", "30 % ≤ pente ≤ 40 %", "25 %", "✘ → porter la pente à 30 %"]])
                 + "<p>Notez toujours la source (page du règlement) : le chef de projet doit retrouver la règle en quelques secondes.</p>")
             + methode("Pièges fréquents", ul([
                 "Analyser une seule parcelle alors que le terrain en compte deux.",
                 "Appliquer un recul sur la limite entre AD 276 et AD 277 : elle est interne à l'unité foncière.",
                 "Mesurer la hauteur depuis le sol du RdC au lieu du <b>terrain naturel</b>.",
                 "Oublier le lexique, qui donne la méthode de mesure.",
                 "Recopier le règlement sans le confronter au projet."]))),
            ("50 min", "Fiches de demande de modification",
             "<p>Une ligne par non-conformité. Soyez précis : le pôle qui reçoit la fiche doit pouvoir appliquer la modification sans vous demander.</p>"
             + fiche("C · Fiches de demande de modification",
                     liste("", ["N°", "Ouvrage concerné", "Non-conformité constatée", "Règle (page)", "Modification demandée", "Pôle destinataire"], n=4,
                           exemple=["M01", "Toiture", "Pente de 40 %", "UB p. 36", "Ramener la pente à 30 %", "U22 et U23"]))
             + transmettre("U22 et U23", "En fin de séance, téléchargez le PDF et déposez-le dans le dossier partagé du projet : le pôle BIM et le pôle image l'appliquent cette semaine.")),
            ("20 min", "Mise en commun", "<p>Confrontation des tableaux : quelles non-conformités tout le monde a-t-il trouvées ? Lesquelles ont échappé à certains ?</p>"),
        ],
        "donne": [(R + "PLUi_CCPA_Reglement.pdf", "Règlement du PLUi, zone UB et lexique (PDF)"), (R + "VILLA_Esquisse_ESQ01-03.pdf", "Esquisse ESQ01 à ESQ03 (PDF)"),
                  (R + "M01_Fiche_methode_Lire_un_PLU.pdf", "Fiche méthode M01 · Lire un PLU (PDF)"), ("dossier.html", "Dossier client")],
        "livrables": ["Tableau des contraintes (PDF)", "Fiches de modification transmises à U22 et U23"],
        "check": ["Pages du règlement repérées", "15 thèmes renseignés, sources citées", "Raisonnement sur 2 549 m²",
                  "Une fiche par non-conformité", "PDF déposé pour U22 et U23"],
    }


def s3():
    return {
        "n": 3, "date": "2027-01-18", "jour": "Lun. 18/01", "duree": "3 h",
        "titre": "Note d'études",
        "prob": "Le projet répond-il au programme du client, au site et aux réglementations ?",
        "situation": "Le chef de projet attend une note d'études de deux pages qui résume l'analyse du projet : est-il fonctionnel, s'intègre-t-il au site, quelles réglementations s'appliquent ? Les règles d'aspect extérieur partent ce soir vers le pôle image (U23).",
        "img": "villa-facade-est.jpg",
        "acquis": [("S", "Les trois volets d'analyse d'un programme : **fonctionnel**, **réglementaire**, **culturel**"),
                   ("S", "Les réglementations d'une maison neuve : **RE2020**, **parasismique**, **argiles**, accessibilité, incendie"),
                   ("F", "Comparer un **programme** aux surfaces réellement obtenues"),
                   ("F", "Rédiger une **note d'études** exploitable par l'équipe projet")],
        "synthese": [("Analyser", "3 volets", "Fonctionnel (usage, surfaces), réglementaire (PLU, risques, normes), culturel (site, architecture locale)."),
                     ("Environnement", "RE2020", "Maison neuve : attestation jointe au permis (Bbio ≤ Bbio max), puis attestation à l'achèvement."),
                     ("Séisme", "Zone 3", "Sismicité modérée : règles parasismiques applicables (chaînages), pas d'attestation au PC pour une maison."),
                     ("Accessibilité", "Exemptée", "Maison construite pour le propre usage du maître d'ouvrage. Le plain-pied reste un atout.")],
        "parties": [
            ("45 min", "Analyse fonctionnelle",
             "<p>Comparez le programme du client aux surfaces de l'esquisse, puis analysez l'organisation de la maison.</p>"
             + fiche("A · Programme et esquisse",
                     grille("", ["Local", "Surface souhaitée", "Surface de l'esquisse", "Écart / remarque"],
                            [["Séjour – salle à manger", "≈ 50 m²"], ["Cuisine", "≈ 8 m²"], ["Buanderie", "≈ 4 m²"], ["Suite parentale (chambre, SDB, dressing)", "≈ 25 m²"],
                             ["Chambres enfants (×3)", "13 à 16 m²"], ["Salle d'eau", "≈ 9 m²"], ["WC", "≈ 2 m²"], ["Garage", "≈ 16 m²"]],
                            ["donne", "text", "text"]),
                     champ("Séparation jour / nuit : comment l'esquisse organise-t-elle les espaces ?", 3),
                     champ("Circulations et liaisons demandées (cuisine – buanderie – garage, suite parentale à l'écart…)", 3),
                     choix("Le programme du client est-il respecté ?", ["Oui", "Oui, avec réserves", "Non"]))),
            ("30 min", "Analyse culturelle et site",
             "<p>Parcourez l'avenue Maurice Sarraut sur Street View. Observez l'architecture locale de la haute vallée de l'Aude.</p>"
             + fiche("B · Le projet dans son site",
                     champs(("Volumes des maisons voisines (hauteur, plain-pied, étage)",), ("Toitures observées (forme, pente, matériau)",),
                            ("Façades (matériaux, teintes)",), ("Clôtures et végétation",)),
                     champ("Le projet s'intègre-t-il à son environnement ? Argumentez.", 3))),
            ("30 min", "Autres réglementations",
             "<p>Pour chaque réglementation, dites si elle s'applique à la villa et ce qu'elle impose.</p>"
             + fiche("C · Réglementations applicables",
                     grille("", ["Réglementation", "Applicable ?", "Exigences et documents à prévoir"],
                            ["Environnementale (RE2020)", "Parasismique", "Retrait-gonflement des argiles", "Accessibilité", "Sécurité incendie", "Acoustique",
                             "Recours à l'architecte"], [("select", ["Oui", "Non", "À vérifier"]), "text"]))
             + methode("Les bonnes questions à se poser", tableau(["Réglementation", "Question"], [
                 ["RE2020", "Le projet entre-t-il dans son champ ? Quel document joindre au permis ?"],
                 ["Parasismique", "Dans quelle zone de sismicité est la commune ?"],
                 ["Argiles", "Quel niveau d'exposition ? Étude géotechnique obligatoire ?"],
                 ["Accessibilité", "S'applique-t-elle à une maison construite pour son propre usage ?"],
                 ["Incendie", "Dans quelle famille d'habitation se classe le bâtiment ?"],
                 ["Acoustique", "Le terrain est-il proche d'une voie classée bruyante ?"]]))),
            ("65 min", "Rédiger la note d'études",
             "<p>Rédigez directement dans la fiche. Phrases courtes, valeurs chiffrées, sources citées. Le PDF téléchargé constitue votre note.</p>"
             + fiche("D · Note d'études – Villa DUPONT",
                     champ("1. Objet de la note (2 ou 3 lignes)", 3),
                     champ("2. Présentation du projet (nature, MOA, terrain, zone, programme)", 4),
                     champ("3. Documents consultés", 3),
                     liste("4. Synthèse des non-conformités et solutions", ["N°", "Non-conformité", "Solution proposée", "Impact sur le projet"], n=4),
                     champ("5. Points à faire valider par le chef de projet", 3),
                     champ("6. Conclusion : le projet est-il réalisable ? Sous quelles conditions ?", 3))
             + fiche("E · Règles d'aspect extérieur à transmettre au pôle image",
                     consigne("Ces règles servent à U23 pour la perspective et la planche des teintes."),
                     grille("", ["Élément", "Règle du PLU (page)", "Conséquence pour la présentation"],
                            ["Façades", "Toiture", "Menuiseries et volets", "Clôtures et portail", "Unité extérieure de PAC"], ["text", "text"]))
             + transmettre("U23", "Déposez le PDF dans le dossier partagé avant la séance de jeudi.")),
            ("10 min", "Bilan", "<p>Relisez votre note avec la grille d'auto-contrôle, puis téléchargez-la.</p>"
             + coches("Auto-contrôle de la note", ["Nature et typologie du projet déterminées", "Règles sourcées et chiffrées", "Chaque non-conformité a une solution",
                                                    "Vocabulaire professionnel, orthographe soignée"])),
        ],
        "donne": [("dossier.html", "Dossier client"), (R + "VILLA_Esquisse_ESQ01-03.pdf", "Esquisse (PDF)"), (R + "Rapport_Georisques_AD276.pdf", "Rapport Géorisques (PDF)"),
                  (R + "PLUi_CCPA_Reglement.pdf", "Règlement du PLUi (PDF)")],
        "livrables": ["Note d'études (PDF, 2 pages hors tableaux)", "Règles d'aspect transmises à U23"],
        "check": ["Programme comparé à l'esquisse", "Analyse du site argumentée", "7 réglementations examinées",
                  "Note rédigée et relue", "Règles d'aspect déposées pour U23"],
    }


def s4():
    return {
        "n": 4, "date": "2027-01-25", "jour": "Lun. 25/01", "duree": "3 h",
        "titre": "Surfaces réglementaires et Cerfa",
        "prob": "Quelles surfaces le projet génère-t-il, et comment les déclarer sans erreur ?",
        "situation": "Le projet se précise. Le chef de projet vous demande les surfaces réglementaires : elles fixent le formulaire, le recours à l'architecte, la taxe d'aménagement et le respect du PLU. Vous préparez ensuite le Cerfa du permis.",
        "img": "villa-plan-rdc.jpg",
        "acquis": [("S", "La différence entre **surface de plancher**, **emprise au sol**, **surface taxable** et surface habitable"),
                   ("S", "Les **déductions** de la surface de plancher pour une maison (garage, murs extérieurs, trémies)"),
                   ("F", "Calculer les surfaces à partir d'un plan et vérifier la **pleine terre**"),
                   ("F", "Remplir le **Cerfa 13406** en cohérence avec les surfaces")],
        "synthese": [("Surface de plancher", "Nu intérieur", "Murs extérieurs exclus, cloisons comprises, garage déduit. Elle fixe le seuil des 150 m²."),
                     ("Emprise au sol", "Nu extérieur", "Projection du bâtiment, garage compris. Terrasse non couverte et débord de toit exclus."),
                     ("Surface taxable", "Garage compris", "Comme la surface de plancher, mais le garage reste compté : elle sert à la taxe d'aménagement."),
                     ("Contrôle", "SP < ST < ES", "Surface de plancher < surface taxable < emprise au sol. Sinon, il y a une erreur.")],
        "parties": [
            ("30 min", "Exercice d'application",
             "<p>Maison de plain-pied, rectangle extérieur de 12,00 × 9,00 m, murs extérieurs de 30 cm, garage intérieur de 3,00 × 6,00 m, combles perdus, "
             "auvent sur poteaux de 2,00 × 3,00 m. Terrain de 600 m² : terrasse dallée sur mortier 30 m², allée en gravier 60 m², reste en pelouse.</p>"
             + fiche("A · Exercice d'application",
                     champs(("Emprise au sol (m²)",), ("Surface intérieure brute (m²)",), ("Surface de plancher (m²)",), ("Surface taxable (m²)",), ("Part de pleine terre (%)",)),
                     champ("Détail de vos calculs", 4))),
            ("60 min", "Les surfaces de la villa",
             "<p>Décomposez la maison en rectangles. Murs du logement : 43,1 cm ; murs du garage : 37 cm ; garage intérieur : 4,50 × 3,50 m.</p>"
             + fiche("B · Surfaces du projet",
                     liste("Emprise au sol : rectangles au nu extérieur", ["Rectangle", "Désignation", "Longueur (m)", "Largeur (m)", "+ / −", "Surface (m²)"], n=5,
                           exemple=["R1", "Aile nord (garage + chambres)", "18,405", "5,935", "+", "109,23"]),
                     liste("Surface intérieure brute : rectangles au nu intérieur", ["Rectangle", "Désignation", "Longueur (m)", "Largeur (m)", "+ / −", "Surface (m²)"], n=5),
                     champs(("Emprise au sol (m²)",), ("Surface intérieure brute (m²)",), ("Déduction du garage (m²)",), ("Surface de plancher (m²)",), ("Surface taxable (m²)",)),
                     choix("Recours obligatoire à l'architecte ?", ["Oui", "Non"]),
                     choix("Contrôle : SP < surface taxable < emprise au sol ?", ["Cohérent", "À vérifier"]))
             + methode("Les déductions de la surface de plancher", ul([
                 "On part du <b>nu intérieur</b> des murs extérieurs ; les cloisons intérieures restent comptées.",
                 "On déduit : embrasures des portes et fenêtres extérieures, vides et trémies, surfaces sous 1,80 m, <b>garage</b>, combles non aménageables.",
                 "SHOB, SHON et COS n'existent plus : ne les utilisez pas."]))),
            ("30 min", "Pleine terre et espaces libres",
             "<p>Terrain de 2 549 m² : relisez la règle des espaces libres de la zone UB pour choisir la bonne tranche.</p>"
             + fiche("C · Pleine terre",
                     grille("", ["Type de surface", "Coefficient", "Surface (m²)"],
                            [["Construction (emprise au sol)", "0"], ["Terrasses dallées sur mortier", "0"], ["Stationnement extérieur en gravier", "0,3"],
                             ["Allée d'accès", "selon matériau"], ["Espaces verts en pleine terre (par différence)", "1"]], ["donne", "text"]),
                     champs(("Pleine terre minimale exigée (%)",), ("Pleine terre du projet (%)",)),
                     choix("Conformité pleine terre", ["Conforme", "Non conforme"]))),
            ("50 min", "Préparer le Cerfa 13406",
             "<p>Remplissez ce brouillon, puis reportez-le sur le formulaire officiel téléchargé sur service-public.fr. Les surfaces doivent être identiques à vos calculs.</p>"
             + fiche("D · Brouillon du Cerfa 13406",
                     champs(("Demandeur (identité)",), ("Adresse du terrain",), ("Références cadastrales",), ("Superficie du terrain (m²)",),
                            ("Nature des travaux",), ("Nombre de logements et de pièces",), ("Nombre de niveaux",)),
                     choix("Cadre « architecte »", ["Recours à un architecte", "Déclaration sur l'honneur de non-recours (SP < 150 m²)"]),
                     champs(("Destination et sous-destination",), ("Surface de plancher créée (m²)",), ("Emprise au sol créée (m²)",),
                            ("Places de stationnement créées",), ("Surface affectée au stationnement (m²)",)),
                     coches("Bordereau des pièces jointes", ["PCMI1 · Plan de situation", "PCMI2 · Plan de masse", "PCMI3 · Plan en coupe", "PCMI4 · Notice",
                                                            "PCMI5 · Façades et toitures", "PCMI6 · Document d'insertion", "PCMI7 · Photo proche",
                                                            "PCMI8 · Photo lointaine", "Attestation RE2020"]))
             + methode("Erreurs fréquentes sur le Cerfa", tableau(["Erreur", "Correction"], [
                 ["L'agence indiquée comme demandeur", "Le demandeur est le maître d'ouvrage, propriétaire du terrain."],
                 ["Une seule parcelle déclarée", "Déclarez les deux parcelles et la superficie totale."],
                 ["Garage compté dans la surface de plancher", "Il est déduit de la SP, mais compté dans l'emprise et la surface taxable."],
                 ["Formulaire non signé", "Pas de signature = dossier incomplet."]]))),
            ("10 min", "Bilan", "<p>Comparez vos résultats en binôme. Le pôle BIM vérifiera votre surface de plancher avec la maquette vendredi.</p>"),
        ],
        "donne": [(R + "M02_Fiche_methode_Surfaces_Espaces_libres.pdf", "Fiche méthode M02 · Surfaces (PDF)"),
                  (R + "M04_Fiche_methode_Cerfa_13406.pdf", "Fiche méthode M04 · Cerfa 13406 (PDF)"),
                  ("https://www.service-public.fr/particuliers/vosdroits/R11637", "Cerfa 13406 officiel (service-public.fr)"),
                  (R + "VILLA_Esquisse_ESQ01-03.pdf", "Esquisse cotée (PDF)")],
        "livrables": ["Fiches de calcul (PDF)", "Cerfa 13406 rempli"],
        "check": ["Exercice résolu", "Emprise, SP et surface taxable calculées", "Seuil de 150 m² vérifié",
                  "Pleine terre ≥ exigence du PLU", "Cerfa cohérent avec les surfaces"],
    }


def s5():
    sections = [
        ("1. Complétude du dossier", ["Cerfa 13406 de la dernière version, rempli et signé", "Bordereau coché et cohérent avec les pièces",
                                      "PCMI1 à PCMI8 présentes", "Attestation RE2020 présente", "Fichiers PDF nommés selon la convention"]),
        ("2. Présentation des pièces graphiques", ["Chaque plan : titre, numéro de pièce, échelle, Nord, cartouche", "Échelles adaptées et lisibles",
                                                   "Cotations suffisantes, conventions respectées"]),
        ("3. Informations nécessaires à l'instruction", ["PCMI2 : construction cotée, reculs, accès, stationnement, réseaux, plantations",
                                                         "PCMI3 : terrain naturel, terrain fini, implantation en hauteur",
                                                         "PCMI5 : niveaux TN, égout, faîtage, matériaux et teintes", "Points de vue PCMI7 / PCMI8 repérés"]),
        ("4. Cohérence entre les pièces", ["Surface de plancher identique : Cerfa = plan de surface = notice", "Emprise au sol identique : Cerfa = notice",
                                           "Références cadastrales et superficie identiques partout", "Hauteurs identiques : PCMI2, PCMI3, PCMI5",
                                           "Matériaux et teintes identiques : PCMI4 = PCMI5 = PCMI6"]),
        ("5. Conformité au PLU (zone UB)", ["Reculs sur voie et limites séparatives", "Hauteur ≤ 9 m", "Toiture 25 à 35 %, tuiles terre cuite",
                                            "Façades et clôtures conformes", "Pleine terre ≥ 60 %", "Stationnement 2,5 × 5 m", "Eaux pluviales gérées à la parcelle"]),
    ]
    grilles = "".join(grille(t, ["Point de contrôle", "Avis", "Remarque / pièce concernée"], items,
                             [("select", ["Conforme", "Non conforme", "Absent"]), "text"]) for t, items in sections)
    return {
        "n": 5, "date": "2027-02-01", "jour": "Lun. 1/02", "duree": "3 h",
        "titre": "RE2020 et contrôle instructeur croisé",
        "prob": "Le dossier est-il complet et cohérent avant son dépôt ?",
        "situation": "Le service instructeur de Quillan renvoie souvent des dossiers incomplets : le délai de deux mois ne démarre qu'avec un dossier complet. Vous complétez l'attestation RE2020, puis vous jouez l'instructeur sur le dossier d'un camarade. Vos grilles partent vers U22 et U23 pour les corrections finales.",
        "img": "villa-coupe.jpg",
        "acquis": [("S", "Ce que vérifie l'**attestation RE2020** au dépôt : **Bbio** et **DH**"),
                   ("S", "Le circuit d'un dépôt dématérialisé : **AEE**, **ARE**, délai d'instruction"),
                   ("F", "Contrôler la **complétude** et la **cohérence** d'un dossier de permis"),
                   ("F", "Rédiger une **demande de pièces complémentaires** précise")],
        "synthese": [("Au dépôt", "Bbio ≤ max", "Le besoin bioclimatique du projet doit être inférieur au Bbio max (58 ≤ 63). Le DH est vérifié aussi."),
                     ("Instruction", "2 mois", "Délai pour une maison individuelle, qui ne démarre qu'une fois le dossier complet."),
                     ("Cohérence", "1 écart", "Une seule différence entre deux pièces suffit à déclencher une demande de pièces complémentaires."),
                     ("Traçabilité", "AEE + ARE", "Accusé d'enregistrement puis accusé de réception : la preuve de ce qui a été déposé.")],
        "parties": [
            ("40 min", "Attestation RE2020",
             "<p>Reprenez les données du bureau d'études thermiques (dossier client, § 5).</p>"
             + fiche("A · Attestation de prise en compte de la RE2020",
                     champs(("Maître d'ouvrage",), ("Adresse du terrain",), ("Références cadastrales",), ("Type de bâtiment",), ("Zone climatique",),
                            ("Altitude",), ("Surface de référence Sréf (m²)",)),
                     grille("Exigences de résultat", ["Indicateur", "Valeur du projet", "Valeur maximale", "Conforme ?"], ["Bbio", "DH (°C.h)"],
                            ["text", "text", ("select", ["Oui", "Non"])]),
                     coches("Exigences de moyens et engagements", ["Surface des baies ≥ 1/6 de la surface habitable", "Mesure de la ventilation avant réception",
                                                                   "Analyse du cycle de vie avant ouverture du chantier"]),
                     champ("Qui signe l'attestation ?"))),
            ("80 min", "Contrôle instructeur croisé",
             "<p>Échangez votre dossier avec celui d'un camarade (pièces de U22 et U23 reçues jeudi et vendredi). Vous êtes l'instructeur : chaque remarque cite la pièce concernée.</p>"
             + fiche("B · Grille de contrôle du dossier PC",
                     champs(("Instructeur (vous)",), ("Dossier contrôlé de",)),
                     grilles)),
            ("25 min", "Surfaces : calcul et maquette",
             fiche("C · Comparaison des surfaces",
                   champs(("Surface de plancher calculée à la main (m²)",), ("Surface de plancher de la maquette (m²)",), ("Écart (m²)",)),
                   champ("Explication de l'écart", 3))),
            ("25 min", "Décision et dépôt",
             fiche("D · Fiche de décision",
                   champ("Pièces manquantes", 2), champ("Incohérences relevées", 3), champ("Non-conformités au PLU", 2),
                   choix("Décision", ["Dossier complet", "Demande de pièces complémentaires"]),
                   grille("Dépôt en ligne : remettez les étapes dans l'ordre", ["Étape", "Ordre (1 à 6)"],
                          ["Joindre les pièces en PDF, une par fichier", "Créer un compte au nom du demandeur", "Recevoir l'accusé de réception (ARE)",
                           "Repérer le guichet numérique de la commune", "Valider et recevoir l'accusé d'enregistrement (AEE)", "Choisir le type de demande et saisir le formulaire"]))
             + transmettre("U22 et U23", "Remettez la grille au propriétaire du dossier : il corrige ses pièces jeudi (U23) et vendredi (U22).")),
            ("10 min", "Bilan", "<p>Quelles erreurs reviennent le plus souvent ? Notez-les pour ne plus les faire.</p>"),
        ],
        "donne": [(R + "M05_Fiche_methode_Attestation_RE2020.pdf", "Fiche méthode M05 · RE2020 (PDF)"),
                  (R + "G12_Controle_dossier_PC_instructeur.pdf", "Guide G12 · Contrôle instructeur (PDF)"),
                  (R + "M07_Fiche_methode_Depot_GNAU.pdf", "Fiche méthode M07 · Dépôt en ligne (PDF)"), ("dossier.html", "Dossier client (données thermiques)")],
        "livrables": ["Attestation RE2020 (PDF)", "Grille de contrôle d'un autre dossier (PDF)"],
        "check": ["Attestation complète, Bbio et DH vérifiés", "24 points de contrôle renseignés", "Remarques précises, pièce citée",
                  "Écart de surface expliqué", "Grille remise au camarade"],
    }


SEANCES = [s1, s2, s3, s4, s5]
