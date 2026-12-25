# C4 et C6. Règles de nettoyage

Fichier créé par `src/mobility/nettoyage.py` à partir de `config/regles.yml`. Ne pas le modifier à la main.

Les effectifs portent sur l'échantillon. Une course peut être concernée par plusieurs règles.

## 1. Règles et effets

| Règle | Problème | Action | Justification | Source | Effet 2024 | % | Effet 2025 | % | Contrôle après nettoyage |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R01 | P6. Course en double, avec un montant positif et un montant négatif | Rejeter | Même entreprise, mêmes heures, zones et distance. On garde la ligne positive, pour compter le trajet une seule fois. | Yellow | 21 644 | 1,163 | 34 833 | 1,517 | 0 cas restant |
| R02 | P11. Départ hors du mois du fichier | Rejeter | La date est fausse, la course ne peut pas être placée dans le temps. | Yellow | 15 | < 0,001 | 12 | < 0,001 | 0 cas restant |
| R02 | P11. Départ hors du mois du fichier | Rejeter | La date est fausse, la course ne peut pas être placée dans le temps. | HVFHV | 0 | 0 | 0 | 0 | 0 cas restant |
| R03 | P11. Durée négative | Rejeter | L'arrivée ne peut pas être avant le départ. | Yellow | 22 | 0,001 | 52 | 0,002 | 0 cas restant |
| R03 | P11. Durée négative | Rejeter | L'arrivée ne peut pas être avant le départ. | HVFHV | 0 | 0 | 0 | 0 | 0 cas restant |
| R04 | P11. Durée de plus de 24 h | Rejeter | Impossible pour une course en ville, et très rare. | Yellow | 9 | < 0,001 | 13 | < 0,001 | 0 cas restant |
| R04 | P11. Durée de plus de 24 h | Rejeter | Impossible pour une course en ville, et très rare. | HVFHV | 0 | 0 | 0 | 0 | 0 cas restant |
| R05 | P8. Durée nulle | Signaler (`duree_fiable`) | Toutes les courses Helix sont dans ce cas. Les rejeter effacerait une entreprise entière. | Yellow | 546 | 0,029 | 32 074 | 1,397 | 0 cas restant |
| R05 | P8. Durée nulle | Signaler (`duree_fiable`) | Toutes les courses Helix sont dans ce cas. Les rejeter effacerait une entreprise entière. | HVFHV | 0 | 0 | 1 | < 0,001 | 0 cas restant |
| R06 | P9. Distance nulle | Signaler (`distance_fiable`) | La course compte pour la demande, mais pas pour étudier les distances. | Yellow | 24 643 | 1,324 | 70 674 | 3,078 | 0 cas restant |
| R06 | P9. Distance nulle | Signaler (`distance_fiable`) | La course compte pour la demande, mais pas pour étudier les distances. | HVFHV | 457 | 0,011 | 552 | 0,013 | 0 cas restant |
| R07 | P10. Vitesse moyenne supérieure à 100 mph | Signaler (`distance_fiable`, `duree_fiable`) | 99,9 % des courses roulent à moins de 47 mph. On ne sait pas si c'est la distance ou la durée qui est fausse. | Yellow | 564 | 0,030 | 550 | 0,024 | 0 cas restant |
| R07 | P10. Vitesse moyenne supérieure à 100 mph | Signaler (`distance_fiable`, `duree_fiable`) | 99,9 % des courses roulent à moins de 47 mph. On ne sait pas si c'est la distance ou la durée qui est fausse. | HVFHV | 2 | < 0,001 | 0 | 0 | 0 cas restant |
| R08 | P6. Montant négatif sans ligne positive correspondante | Signaler (`montant_fiable`) | Le trajet peut être vrai, mais son prix ne peut pas servir à une moyenne. | Yellow | 2 945 | 0,158 | 21 301 | 0,928 | 0 cas restant |
| R08 | P6. Montant négatif sans ligne positive correspondante | Signaler (`montant_fiable`) | Le trajet peut être vrai, mais son prix ne peut pas servir à une moyenne. | HVFHV | 46 | 0,001 | 67 | 0,002 | 0 cas restant |
| R09 | P7. Tarif négatif avec un total positif ou nul | Garder | Presque toujours des courses Flex Fare. Le total payé est utilisable, il ne faut pas utiliser fare_amount. | Yellow | 5 487 | 0,295 | 106 988 | 4,659 | Aucun changement |
| R10 | P4. Cinq colonnes vides pour les courses Flex Fare | Garder | Mettre 0 voudrait dire « pas de frais », alors que la valeur est inconnue. | Yellow | 201 936 | 10,848 | 598 919 | 26,083 | Aucun changement |

## 2. Bilan des lignes

| Source | Année | Échantillon | Gardées | Rejetées | % rejeté | Gardées + rejetées = échantillon ? |
| --- | --- | --- | --- | --- | --- | --- |
| Yellow | 2024 | 1 861 506 | 1 839 816 | 21 690 | 1,165 | Oui |
| Yellow | 2025 | 2 296 235 | 2 261 325 | 34 910 | 1,520 | Oui |
| HVFHV | 2024 | 4 140 235 | 4 140 235 | 0 | 0 | Oui |
| HVFHV | 2025 | 4 217 395 | 4 217 395 | 0 | 0 | Oui |

Rejets par motif (première règle vraie) :

- Yellow 2024 : R01 = 21 644, R02 = 15, R03 = 22, R04 = 9.
- Yellow 2025 : R01 = 34 833, R02 = 12, R03 = 52, R04 = 13.
- HVFHV 2024 : aucun.
- HVFHV 2025 : aucun.

## 3. Informations signalées dans les tables propres

| Source | Année | Durée non fiable | Distance non fiable | Montant non fiable |
| --- | --- | --- | --- | --- |
| Yellow | 2024 | 1 107 (0,060 %) | 23 206 (1,261 %) | 2 945 (0,160 %) |
| Yellow | 2025 | 32 619 (1,442 %) | 68 758 (3,041 %) | 21 301 (0,942 %) |
| HVFHV | 2024 | 2 (< 0,001 %) | 459 (0,011 %) | 46 (0,001 %) |
| HVFHV | 2025 | 1 (< 0,001 %) | 552 (0,013 %) | 67 (0,002 %) |

## 4. Confiance géographique (C6)

Le niveau d'une course est le plus bas entre son départ et son arrivée.

- Haute : zones 1 à 263, le quartier est connu.
- Moyenne : zone 265, on sait que la course sort de New York, sans connaître le lieu exact.
- Basse : zone 264, le lieu est inconnu.

| Source | Année | Haute | % | Moyenne | % | Basse | % |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Yellow | 2024 | 1 820 776 | 98,965 | 7 632 | 0,415 | 11 408 | 0,620 |
| Yellow | 2025 | 2 244 377 | 99,251 | 9 933 | 0,439 | 7 015 | 0,310 |
| HVFHV | 2024 | 3 965 902 | 95,789 | 174 333 | 4,211 | 0 | 0 |
| HVFHV | 2025 | 4 022 352 | 95,375 | 195 043 | 4,625 | 0 | 0 |
