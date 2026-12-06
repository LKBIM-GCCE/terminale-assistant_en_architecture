# -*- coding: utf-8 -*-
"""Fiches synthèse : une par séance, construite sur l'objectif de la séance.
Blocs : ("h", titre) · ("p", texte) · ("ul", [items]) · ("table", [colonnes], [[lignes]]) · ("box", titre, texte).
Le texte accepte **gras**."""

S = {}

# ============================== U21 ==============================
S["u21", 1] = {
    "objectif": "Identifier les acteurs et les étapes d'un projet, choisir l'autorisation d'urbanisme et recueillir les données officielles du terrain.",
    "blocs": [
        ("h", "1. Les acteurs de l'acte de construire"),
        ("table", ["Acteur", "Son rôle"], [
            ["Maître d'ouvrage (MOA)", "Le client : il commande, finance, décide et **dépose le permis**."],
            ["Maître d'œuvre (MOE)", "L'agence ou l'architecte : conçoit le projet, **prépare le dossier**, suit le chantier."],
            ["Bureaux d'études (BET)", "Structure, fluides, thermique : dimensionnent les ouvrages, réalisent l'étude RE2020."],
            ["Bureau de contrôle", "Vérifie la solidité et la sécurité, missionné par le maître d'ouvrage."],
            ["Entreprises", "Réalisent les travaux, un lot par corps d'état."],
            ["Mairie (service instructeur)", "Instruit la demande et délivre l'autorisation."]]),
        ("h", "2. Les phases d'un projet"),
        ("p", "Études préalables → programme → esquisse, APS, APD → **dépôt du permis à la fin de l'APD** → PRO → DCE → chantier (EXE, DET) → AOR → réception."),
        ("h", "3. Choisir l'autorisation"),
        ("table", ["Travaux", "Autorisation"], [
            ["Moins de 5 m² créés", "Aucune formalité (hors secteur protégé)"],
            ["De 5 à 20 m² (jusqu'à 40 m² en extension, zone U d'un PLU)", "Déclaration préalable (DP)"],
            ["Plus de 20 m² (ou plus de 40 m² en extension en zone U)", "Permis de construire (PC)"],
            ["Surface totale après travaux > 150 m²", "PC **et recours obligatoire à un architecte**"],
            ["Division en lots avec voie commune", "Permis d'aménager (PA)"]]),
        ("h", "4. Où trouver les données du terrain"),
        ("table", ["Donnée", "Source officielle"], [
            ["Zone du PLU, règlement, prescriptions", "Géoportail de l'urbanisme"],
            ["Références cadastrales, contenance", "cadastre.gouv.fr"],
            ["Risques naturels et technologiques", "Géorisques"]]),
        ("box", "À retenir", "Deux parcelles contiguës au même propriétaire forment **une seule unité foncière** : les règles s'appliquent sur 2 549 m². Les documents fournis se vérifient toujours sur les sources officielles ; toute incohérence se signale."),
    ]}

S["u21", 2] = {
    "objectif": "Lire un PLU, traduire ses règles en contraintes chiffrées, vérifier la conformité de l'esquisse et rédiger des demandes de modification.",
    "blocs": [
        ("h", "1. Les pièces du PLU utiles au projet"),
        ("table", ["Pièce", "Ce qu'on y trouve"], [
            ["Règlement graphique (zonage)", "La zone du terrain et les prescriptions particulières"],
            ["Dispositions générales", "Les règles communes à toutes les zones"],
            ["Règlement de la zone (UB)", "Destinations, implantation, hauteur, aspect, espaces libres, stationnement, réseaux"],
            ["Lexique", "**Comment mesurer** : hauteur, recul, pleine terre…"]]),
        ("h", "2. La méthode d'analyse"),
        ("ul", ["Identifier le terrain et l'unité foncière.", "Trouver la zone et ses prescriptions.", "Lire les dispositions générales et le lexique.",
                "Lire le chapitre de la zone dans l'ordre.", "**Traduire chaque règle en contrainte chiffrée**, avec sa page.",
                "Confronter au projet : conforme, non conforme, à vérifier.", "Proposer une solution pour chaque non-conformité."]),
        ("h", "3. Les règles essentielles de la zone UB pour la villa"),
        ("table", ["Thème", "Contrainte"], [
            ["Recul sur voie", "≥ 3 m de l'alignement"],
            ["Limites séparatives et fond", "≥ H/2, jamais moins de 3 m (pas sur la limite interne AD 276 / AD 277)"],
            ["Hauteur", "≤ 9 m du terrain naturel au faîtage"],
            ["Toiture", "En pente de 25 à 35 %, tuiles de teinte terre cuite"],
            ["Pleine terre", "Terrain > 2 000 m² : ≥ 60 % du terrain"],
            ["Stationnement", "Places de 2,5 × 5 m"]]),
        ("h", "4. Une fiche de modification efficace"),
        ("p", "Un numéro · l'ouvrage concerné · le constat chiffré · la règle et sa page · la modification demandée, précise · le pôle destinataire."),
        ("box", "À retenir", "Une règle n'est utile que **chiffrée, sourcée et confrontée au projet**. On mesure la hauteur depuis le terrain naturel, pas depuis le sol du RdC."),
    ]}

S["u21", 3] = {
    "objectif": "Analyser un programme sous ses aspects fonctionnels, réglementaires et culturels, puis rédiger une note d'études exploitable.",
    "blocs": [
        ("h", "1. Analyser un programme : trois volets"),
        ("table", ["Volet", "Questions à se poser"], [
            ["Fonctionnel", "Les surfaces répondent-elles au programme ? Jour et nuit séparés ? Circulations courtes ? Liaisons demandées respectées ?"],
            ["Réglementaire", "Le projet respecte-t-il le PLU, les risques, les normes applicables ?"],
            ["Culturel et site", "Le projet s'inscrit-il dans l'architecture locale : volumes, toitures, matériaux, teintes ?"]]),
        ("h", "2. Les réglementations d'une maison neuve"),
        ("table", ["Réglementation", "Pour la villa"], [
            ["RE2020", "Applicable : attestation jointe au permis, puis à l'achèvement"],
            ["Parasismique", "Zone 3 (modérée) : dispositions constructives, pas d'attestation au PC"],
            ["Argiles", "Exposition moyenne : étude géotechnique, fondations adaptées"],
            ["Accessibilité", "Exemptée : maison construite pour le propre usage du maître d'ouvrage"],
            ["Incendie", "Habitation individuelle de plain-pied : 1re famille"],
            ["Acoustique", "À vérifier selon le classement sonore des voies"]]),
        ("h", "3. Le plan d'une note d'études"),
        ("ul", ["Objet de la note", "Présentation du projet", "Documents consultés", "Analyse (tableaux)", "Non-conformités et solutions",
                "Points à faire valider", "Conclusion : réalisable, sous quelles conditions"]),
        ("box", "À retenir", "Une note d'études est **courte, sourcée, chiffrée** et se termine par une conclusion claire. Elle sert à l'équipe : chaque non-conformité a sa solution."),
    ]}

S["u21", 4] = {
    "objectif": "Calculer les surfaces réglementaires du projet, vérifier la pleine terre et remplir le Cerfa 13406 de façon cohérente.",
    "blocs": [
        ("h", "1. Les quatre surfaces à connaître"),
        ("table", ["Surface", "Mesurée au", "Garage", "Elle sert à"], [
            ["Surface de plancher (SP)", "Nu intérieur des façades", "Déduit", "Seuil de 150 m² (architecte), Cerfa"],
            ["Emprise au sol", "Nu extérieur des murs", "Compris", "Cerfa, règles du PLU"],
            ["Surface taxable", "Nu intérieur des façades", "Compris", "Taxe d'aménagement"],
            ["Pleine terre", "Sol libre de construction et de revêtement", "—", "Règle d'espaces libres du PLU"]]),
        ("h", "2. La méthode de calcul"),
        ("ul", ["Décomposer le bâtiment en rectangles.", "Emprise : rectangles au nu extérieur.", "Surface intérieure brute : rectangles au nu intérieur.",
                "SP = surface intérieure brute − garage − trémies − surfaces sous 1,80 m.", "Surface taxable = surface intérieure brute − trémies (garage gardé).",
                "Pleine terre = terrain − construction − surfaces revêtues."]),
        ("h", "3. Le Cerfa 13406 sans erreur"),
        ("ul", ["Le demandeur est le **maître d'ouvrage**, pas l'agence.", "Les **deux parcelles** et la superficie totale.",
                "SP < 150 m² : déclaration sur l'honneur de non-recours à l'architecte.", "Surfaces identiques aux plans et à la notice.",
                "Bordereau coché, formulaire **signé**."]),
        ("box", "À retenir", "Contrôle de cohérence : **SP < surface taxable < emprise au sol**. Toute surface déclarée doit pouvoir être justifiée par un plan de surface."),
    ]}

S["u21", 5] = {
    "objectif": "Vérifier qu'un dossier de permis est complet, cohérent et conforme avant son dépôt, et connaître le circuit du dépôt en ligne.",
    "blocs": [
        ("h", "1. L'attestation RE2020 au dépôt"),
        ("table", ["Indicateur", "Ce qu'il mesure", "Vérifié"], [
            ["Bbio", "Qualité de la conception (orientation, isolation, compacité)", "Au dépôt : Bbio ≤ Bbio max"],
            ["DH", "Inconfort en été", "Au dépôt : DH ≤ DH max"],
            ["Cep, Cep,nr", "Consommation d'énergie primaire", "À l'achèvement"],
            ["Ic construction", "Impact carbone des matériaux", "Avant le chantier (ACV)"]]),
        ("h", "2. Contrôler un dossier : cinq familles de points"),
        ("table", ["Famille", "Exemples"], [
            ["Complétude", "Cerfa signé, PCMI1 à PCMI8, attestation RE2020"],
            ["Présentation", "Titre, numéro, échelle, Nord, cartouche"],
            ["Informations d'instruction", "Reculs cotés, TN et terrain fini, niveaux, cônes de vue"],
            ["Cohérence", "Mêmes surfaces, hauteurs, teintes et références sur toutes les pièces"],
            ["Conformité au PLU", "Reculs, hauteur, toiture, pleine terre, stationnement, eaux pluviales"]]),
        ("h", "3. Le dépôt en ligne"),
        ("p", "Guichet de la commune → compte au nom du demandeur → formulaire → **une pièce PDF par fichier** → accusé d'enregistrement (AEE) → accusé de réception (ARE) avec le numéro et le délai."),
        ("box", "À retenir", "Le délai d'instruction (2 mois pour une maison) ne démarre qu'avec un **dossier complet**. Une seule incohérence entre deux pièces déclenche une demande de pièces complémentaires."),
    ]}

# ============================== U23 ==============================
S["u23", 1] = {
    "objectif": "Analyser le site du projet et choisir les prises de vue des pièces PC06, PC07 et PC08.",
    "blocs": [
        ("h", "1. Les pièces qui montrent le site"),
        ("table", ["Pièce", "Ce qu'elle montre", "Exigence"], [
            ["PC07", "Le terrain et ses abords immédiats", "Point de vue repéré sur un plan"],
            ["PC08", "Le terrain dans le paysage lointain", "Point de vue repéré sur un plan"],
            ["PC06", "Le projet dessiné dans la photo du site", "Même point de vue que la photo, bonne échelle"]]),
        ("h", "2. Lire un site"),
        ("ul", ["Gabarit des constructions voisines (plain-pied, étage)", "Formes, pentes et matériaux des toitures", "Matériaux et teintes des façades",
                "Clôtures, portails, haies", "Végétation et arbres", "Largeur de la rue, trottoirs, stationnement"]),
        ("h", "3. Choisir un bon point de vue"),
        ("ul", ["À hauteur d'œil, depuis l'espace public.", "Le terrain bien visible, sans obstacle au premier plan.", "Assez de recul pour PC08."]),
        ("box", "À retenir", "Chaque prise de vue est repérée par un **cône de vue numéroté** sur le plan de situation ou le plan de masse. Une photo non repérée rend la pièce incomplète."),
    ]}

S["u23", 2] = {
    "objectif": "Construire une perspective conique à deux points de fuite à partir d'un plan et d'une façade.",
    "blocs": [
        ("h", "1. Le vocabulaire"),
        ("table", ["Élément", "Définition"], [
            ["Ligne de terre", "Le sol sur lequel se tient l'observateur"],
            ["Ligne d'horizon", "La hauteur des yeux de l'observateur (1,60 m debout)"],
            ["Points de fuite", "Points de la ligne d'horizon vers lesquels convergent les lignes horizontales du bâtiment"],
            ["Ligne de mesure", "L'arête verticale la plus proche, où les hauteurs se reportent en vraie grandeur"]]),
        ("h", "2. Trois perspectives, trois usages"),
        ("table", ["Perspective", "Caractéristique", "Usage"], [
            ["Cavalière", "Fuyantes parallèles, souvent réduites", "Dessin technique, détail"],
            ["Axonométrique", "Trois axes, aucune déformation de distance", "Vue d'ensemble, maquette 3D"],
            ["Conique", "Fuyantes vers des points de fuite", "Présentation au client : vision réaliste"]]),
        ("h", "3. La méthode"),
        ("ul", ["Placer la ligne de terre et la ligne d'horizon.", "Trouver les deux points de fuite à partir du plan et de l'observateur.",
                "Tracer la ligne de mesure et y reporter les hauteurs.", "Tracer les fuyantes, puis les ouvertures et la toiture."]),
        ("box", "À retenir", "Les points de fuite sont **toujours sur la ligne d'horizon**. Les verticales restent verticales. Les hauteurs partent de la ligne de mesure."),
    ]}

S["u23", 3] = {
    "objectif": "Mettre au net et en couleur une perspective, avec des teintes et matériaux conformes au PLU.",
    "blocs": [
        ("h", "1. La hiérarchie des traits"),
        ("table", ["Trait", "Usage"], [
            ["Fort", "Contours proches, silhouette du bâtiment"],
            ["Moyen", "Ouvertures, toiture, arêtes secondaires"],
            ["Fin", "Détails, textures, arrière-plan"]]),
        ("h", "2. Rendre la profondeur"),
        ("ul", ["Trois plans : premier plan (clôture, végétation), sujet (la maison), arrière-plan.", "Ombres propres et portées cohérentes avec une seule source de lumière.",
                "Couleurs plus saturées au premier plan, plus pâles au loin."]),
        ("h", "3. Teintes et règles d'aspect"),
        ("ul", ["Enduit taloché, lissé ou brossé d'une teinte non blanche.", "Tuiles de teinte terre cuite.", "Teintes de menuiseries autorisées par le PLU.",
                "Une référence de nuancier pour chaque teinte."]),
        ("box", "À retenir", "**Une seule planche de teintes** pour tout le dossier : la perspective, les façades, la notice et l'insertion disent la même chose."),
    ]}

S["u23", 4] = {
    "objectif": "Rédiger la notice descriptive PC04 du projet, claire, structurée et cohérente avec les autres pièces.",
    "blocs": [
        ("h", "1. Les sept rubriques (art. R431-8 du Code de l'urbanisme)"),
        ("table", ["Rubrique", "Contenu attendu"], [
            ["État initial", "Terrain, topographie, végétation, voisins, accès, réseaux"],
            ["Aménagement du terrain", "Ce qui change ou reste : terrassements, plantations, eaux pluviales"],
            ["Implantation et volume", "Forme, reculs, hauteur, rapport aux voisins"],
            ["Limites", "Clôtures, haies, portail"],
            ["Matériaux et couleurs", "Façades, toiture, menuiseries, volets"],
            ["Espaces libres", "Espaces verts, arbres, pleine terre"],
            ["Accès et stationnement", "Accès, nombre et dimensions des places"]]),
        ("h", "2. Les règles de rédaction"),
        ("ul", ["Au présent, phrases courtes, sans jargon.", "Des valeurs chiffrées.", "On décrit le projet, on ne recopie pas la règle.", "Une à deux pages."]),
        ("box", "À retenir", "La notice dit **ce que les plans ne disent pas**, avec les **mêmes chiffres et les mêmes teintes** que le Cerfa, les façades et l'insertion."),
    ]}

S["u23", 5] = {
    "objectif": "Réaliser une maquette d'étude volumétrique à l'échelle, cohérente avec les plans.",
    "blocs": [
        ("h", "1. Le rôle de la maquette d'étude"),
        ("p", "Faire comprendre **les volumes et l'implantation** : on représente les masses (murs, toiture, terrain), pas les détails."),
        ("h", "2. Passer à l'échelle 1/200"),
        ("table", ["Dimension réelle", "Sur la maquette"], [["1 m", "5 mm"], ["3,00 m (égout)", "15 mm"], ["17,86 m", "≈ 89 mm"], ["50 cm (débord)", "2,5 mm"]]),
        ("h", "3. Les étapes"),
        ("ul", ["Calculer les dimensions et tracer les gabarits.", "Socle : terrain, limites, implantation.", "Murs, puis toiture (un pan par versant).",
                "Abords simplifiés.", "Contrôle des cotes, photos."]),
        ("box", "À retenir", "Une maquette d'étude est **simple, à l'échelle et vérifiée** : chaque dimension se contrôle sur les plans."),
    ]}

# ============================== U22 ==============================
S["u22", 1] = {
    "objectif": "Démarrer une maquette fiable à partir de l'esquisse : gabarit, fond de plan, niveaux, murs, cloisons et plancher bas.",
    "blocs": [
        ("h", "1. Les références du projet"),
        ("table", ["Niveau", "Altitude", "Rôle"], [
            ["EGOUT", "+3,00 m", "Arase des murs, départ de la toiture"], ["PLAFOND", "+2,50 m", "Sous-face des plafonds"],
            ["RDC FINI", "±0,00 m", "Sol fini, référence du projet"], ["TN", "-0,04 m", "Terrain naturel"], ["SOUBASSEMENT", "-0,50 m", "Fondations"]]),
        ("h", "2. Les types de parois"),
        ("table", ["Type", "Composition (ext. → int.)", "Épaisseur"], [
            ["EXT_ITE15_Brique20_Doublage48_BA13", "Enduit 2 + isolant 15 + brique 20 + doublage 4,8 + BA13 1,3", "43,1 cm"],
            ["EXT_Garage_ITE15_Brique20", "Enduit 2 + isolant 15 + brique 20", "37 cm"],
            ["INT_Cloison_72-48", "BA13 + ossature 48 + BA13", "7,2 cm"]]),
        ("h", "3. Les bons gestes"),
        ("ul", ["**Lier** le DWG (pas importer), puis l'**épingler**.", "Murs extérieurs : justification au nu extérieur, tracé dans le **sens horaire**.",
                "Hauteurs contraintes aux niveaux : murs à EGOUT, cloisons à PLAFOND.", "Contrôler en 3D et en coupe."]),
        ("box", "À retenir", "L'épaisseur des murs fixe la surface de plancher : avec 43,1 cm, la villa reste sous **150 m²**. Un type faux, et le projet change de régime."),
    ]}

S["u22", 2] = {
    "objectif": "Intégrer une demande de modification en justifiant la solution, puis placer, repérer et contrôler les menuiseries.",
    "blocs": [
        ("h", "1. Résoudre un problème identifié"),
        ("ul", ["Comprendre le constat et la règle.", "Lister les solutions possibles.", "Les comparer : respect des règles, effets sur le projet, simplicité.",
                "**Choisir et justifier.**", "Identifier les effets : surfaces, plans, façades.", "Tracer : indice, registre."]),
        ("h", "2. Les paramètres d'une menuiserie"),
        ("table", ["Paramètre", "Rôle"], [
            ["Type (largeur × hauteur)", "Dimensions de la baie, selon l'esquisse"], ["Marque", "Repère unique : F01, P01…"],
            ["Hauteur d'appui", "Cohérence avec les façades"], ["Sens d'ouverture", "Usage et dégagements"]]),
        ("h", "3. Contrôler avec une nomenclature"),
        ("p", "La nomenclature compte, dimensionne et repère chaque menuiserie : elle sert au contrôle, au descriptif et à l'attestation RE2020 (surface de baies)."),
        ("box", "À retenir", "Toute modification est **justifiée, appliquée et tracée** (indice B). Une maquette se corrige, elle ne se recommence pas."),
    ]}

S["u22", 3] = {
    "objectif": "Modéliser une toiture conforme au PLU, implanter la maison sur son terrain et produire le plan de masse PC02.",
    "blocs": [
        ("h", "1. La toiture à quatre pentes"),
        ("table", ["Réglage", "Valeur"], [["Mode", "Choisir des murs, toutes les lignes définissent la pente"], ["Pente", "30 % (PLU : 25 à 35 %)"],
                                          ["Débord", "50 cm depuis le nu de l'enduit"], ["Niveau de base", "EGOUT"], ["Hauteur absolue", "≈ 4,58 m (≤ 9 m)"]]),
        ("h", "2. Implanter et vérifier"),
        ("ul", ["Lier le cadastre, contrôler l'échelle, orienter le Nord.", "Tracer les limites de propriété, comparer aux contenances.",
                "Créer le terrain au niveau TN, subdiviser allée, terrasse, stationnement.", "Coter les reculs : 3 m sur voie, H/2 et 3 m minimum ailleurs."]),
        ("h", "3. Le contenu du plan de masse PC02"),
        ("ul", ["Construction cotée en trois dimensions", "Reculs, accès, stationnement, clôture", "Raccordements aux réseaux et eaux pluviales",
                "Plantations", "Nord, échelle 1/200, cônes de vue PC07 et PC08"]),
        ("box", "À retenir", "Le plan de masse est la pièce qui **démontre** l'implantation : chaque règle du PLU vérifiée doit s'y lire par une cote."),
    ]}

S["u22", 4] = {
    "objectif": "Produire les façades, la coupe et la justification de la surface de plancher, puis mettre en page les pièces du permis.",
    "blocs": [
        ("h", "1. Ce que l'instructeur cherche"),
        ("table", ["Pièce", "Informations attendues"], [
            ["PC03 · Coupe", "Terrain naturel et terrain fini, implantation en hauteur, niveaux"],
            ["PC05 · Façades", "Les quatre façades et la toiture, niveaux TN, égout, faîtage, matériaux et teintes"],
            ["Justification de surface", "Plan de surface au nu intérieur, garage exclu, nomenclature"]]),
        ("h", "2. Une feuille conforme"),
        ("ul", ["Une pièce par feuille A3.", "Titre et numéro de pièce.", "Échelle et Nord.", "Cartouche complet, indice de révision.",
                "PDF nommé : NOM_Prenom_PC05_Facades.pdf."]),
        ("box", "À retenir", "La surface de plancher de la maquette doit **confirmer le calcul manuel** et être identique sur le Cerfa et la notice."),
    ]}

S["u22", 5] = {
    "objectif": "Corriger le dossier, réaliser l'insertion PC06 sous Twinmotion, dessiner un détail à main levée et rendre le dossier complet.",
    "blocs": [
        ("h", "1. L'insertion paysagère PC06"),
        ("ul", ["Synchroniser la maquette avec Twinmotion, vérifier les matériaux.", "Placer la caméra au point de vue de la photo du site.",
                "Exporter en **PNG à fond transparent**.", "Superposer à la photo, caler l'échelle sur un élément connu.", "Mettre en page avec cartouche."]),
        ("h", "2. Le détail à main levée (format E22)"),
        ("ul", ["Échelle imposée (1/5 à 1/10) respectée.", "Tous les matériaux désignés, avec leur épaisseur.", "Hachures conventionnelles.",
                "Proportions justes, trait lisible."]),
        ("h", "3. Le rendu"),
        ("p", "Maquette au format natif **.rvt et au format d'échange .ifc**, pièces PC01 à PC06 en PDF, justification de surface, détail."),
        ("box", "À retenir", "Une insertion juste reprend **le même point de vue et la même échelle** que la photo. Un dossier se rend complet, nommé et vérifié."),
    ]}
