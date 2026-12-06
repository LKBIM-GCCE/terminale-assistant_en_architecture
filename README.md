# Terminale Bac Pro TEB-AA – site de la classe

Un seul site pour toute la classe : consignes, séances, check-lists et liens vers les ressources.
Les fichiers lourds (plans, CCTP, maquettes) restent sur le Drive.

| Dossier | Contenu |
|---|---|
| `index.html` | Accueil de la classe : projets, agenda, règles |
| `mdqb/` | Projet Maison de quartier Bagatelle (U22) : accueil + séances S1 à S5 |
| `villa/` | Projet Villa DUPONT (U21, U22, U23) – du 4/01 au 5/02/2027 : 15 séances, fiches à remplir, export PDF |
| `assets/` | Style et script communs à toutes les pages |
| `ressources/` | Petits fichiers à télécharger (trames, fiches) |

## Modifier le site
1. Modifier les données en tête de `build.py` (MDQB). Pour la Villa : `villa/data.py` (planning, pôles) et `villa/seances_u21.py`, `seances_u22.py`, `seances_u23.py` (contenu des séances et des fiches).
2. Coller les liens Drive dans le dictionnaire `DRIVE` de `build.py`.
3. Lancer `python3 build.py`, puis publier (commit + push sur `main`).

## Publication
Settings → Pages → branche `main`, dossier `/ (root)`.

## Saisies des élèves
Les réponses saisies dans les pages (fiches, tableaux, check-lists) sont enregistrées dans le navigateur du poste.
Les élèves doivent imprimer en PDF ou exporter en .csv avant de quitter le poste.

## Export PDF des fiches (Villa)
Le bouton « Télécharger mon travail (PDF) » produit un PDF propre de toutes les fiches de la séance (jsPDF chargé depuis cdnjs à la demande, script `assets/fiche-pdf.js`).
Le nom et le prénom saisis en haut de chaque séance figurent sur les PDF.
