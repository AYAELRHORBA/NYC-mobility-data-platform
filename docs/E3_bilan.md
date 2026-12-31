# E3. Bilan quantitatif du nettoyage

Source : `docs/C4_regles.md`. Effectifs sur l'échantillon, mai 2024 et mai 2025 réunis.

## Bilan global

| Étape | Lignes |
| --- | --- |
| Échantillon avant nettoyage | 12 515 371 |
| Écartées | 56 600 (0,45 %) |
| Gardées | 12 458 771 |
| Valeurs d'origine corrigées | 0 |

## Lignes écartées, par motif (toutes Yellow)

| Règle | Motif | Lignes |
| --- | --- | --- |
| R01 | Ligne négative d'une paire + / − | 56 477 |
| R02 | Départ hors du mois | 27 |
| R03 | Durée négative | 74 |
| R04 | Durée de plus de 24 h | 22 |
| Total | | 56 600 |

## Informations non fiables dans les lignes gardées

| Information | Yellow | HVFHV | Total |
| --- | --- | --- | --- |
| Durée | 33 726 | 3 | 33 729 |
| Distance | 91 964 | 1 011 | 92 975 |
| Montant | 24 246 | 113 | 24 359 |

Une course peut avoir plusieurs informations non fiables : ces lignes ne s'additionnent pas.

## Choix

Aucune valeur n'est corrigée, pour ne pas inventer de durée, de distance ou de prix. 
L'alternative écartée est de supprimer toute ligne douteuse : la course est gardée pour compter la demande. 
Limite : chaque analyse doit filtrer avec les colonnes `..._fiable`.