# Contrôle des variables

## yellow

### Corrélations de Spearman

| | distance_miles | duree_min | vitesse_mph | prix_par_mile | heure |
|---|---|---|---|---|---|
| distance_miles | 1.00 | 0.83 | 0.59 | -0.89 | -0.00 |
| duree_min | 0.83 | 1.00 | 0.12 | -0.60 | 0.01 |
| vitesse_mph | 0.59 | 0.12 | 1.00 | -0.73 | -0.02 |
| prix_par_mile | -0.89 | -0.60 | -0.73 | 1.00 | 0.04 |
| heure | -0.00 | 0.01 | -0.02 | 0.04 | 1.00 |

### Alertes communes avec le modèle actuel

| Essai | Alertes communes |
|---|---|
| Autre graine (repère) | 88.2 % |
| Sans distance_miles | 69.0 % |
| Sans duree_min | 76.7 % |
| Sans vitesse_mph | 75.9 % |
| Sans prix_par_mile | 59.7 % |
| Sans heure | 76.0 % |
| Heure en sinus et cosinus | 77.2 % |

## hvfhv

### Corrélations de Spearman

| | distance_miles | duree_min | vitesse_mph | prix_par_mile | heure |
|---|---|---|---|---|---|
| distance_miles | 1.00 | 0.87 | 0.69 | -0.71 | -0.03 |
| duree_min | 0.87 | 1.00 | 0.28 | -0.45 | 0.03 |
| vitesse_mph | 0.69 | 0.28 | 1.00 | -0.73 | -0.11 |
| prix_par_mile | -0.71 | -0.45 | -0.73 | 1.00 | 0.06 |
| heure | -0.03 | 0.03 | -0.11 | 0.06 | 1.00 |

### Alertes communes avec le modèle actuel

| Essai | Alertes communes |
|---|---|
| Autre graine (repère) | 88.0 % |
| Sans distance_miles | 60.2 % |
| Sans duree_min | 75.2 % |
| Sans vitesse_mph | 78.9 % |
| Sans prix_par_mile | 84.3 % |
| Sans heure | 81.8 % |
| Heure en sinus et cosinus | 83.6 % |
