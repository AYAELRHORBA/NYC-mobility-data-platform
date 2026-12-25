# B7. Problèmes mesurés, risques non vérifiés, problèmes non trouvés

Synthèse des audits B1 à B6, sur les données complètes : 50 111 409 courses, mai 2024 et mai 2025.

Les numéros P1 à P12 serviront pour les règles de nettoyage (C4) et la mesure d'impact (B8).

## 1. Problèmes observés et mesurés

| N° | Problème | Source | Mai 2024 | Mai 2025 | Preuve |
| --- | --- | --- | --- | --- | --- |
| P1 | Noms et casse différents pour la même information (`trip_distance` / `trip_miles`, `Airport_fee` / `airport_fee`) | Les deux | Toutes les lignes | Toutes les lignes | B1 |
| P2 | Informations présentes d'un seul côté (montant total, mode de paiement, durée) | Les deux | Toutes les lignes | Toutes les lignes | B1 |
| P3 | Colonne `cbd_congestion_fee` absente en 2024 | Les deux | Absente | Présente | B1 |
| P4 | Cinq colonnes vides pour les courses Flex Fare | Yellow | 404 666 (10,87 %) | 1 196 176 (26,05 %) | B2 |
| P5 | `originating_base_num` vide, presque toujours pour Lyft | HVFHV | 5 147 476 (24,86 %) | 6 034 550 (28,61 %) | B2 |
| P6 | Courses en double, avec un montant positif et un montant négatif | Yellow | 43 202 (1,160 %) | 69 845 (1,521 %) | B3 |
| P7 | Tarif négatif alors que le total est positif ou nul (Flex Fare) | Yellow | 11 146 (0,299 %) | 213 260 (4,644 %) | B4 |
| P8 | Durée nulle, dont les 63 261 courses de l'entreprise Helix en 2025 | Yellow | 1 105 (0,030 %) | 64 171 (1,397 %) | B4 |
| P9 | Distance nulle avec un tarif positif | Yellow | 44 888 (1,205 %) | 109 193 (2,378 %) | B4 |
| P9 | Distance nulle avec un tarif positif | HVFHV | 2 510 (0,012 %) | 2 778 (0,013 %) | B4 |
| P10 | Vitesse moyenne supérieure à 100 mph | Yellow | 1 071 (0,029 %) | 1 175 (0,026 %) | B4 |
| P10 | Vitesse moyenne supérieure à 100 mph | HVFHV | 6 | 4 | B4 |
| P11 | Départ hors du mois du fichier, durée négative ou de plus de 24 h | Yellow | 33 / 42 / 15 | 24 / 101 / 26 | B4 |
| P12 | Départ ou arrivée en zone 264 (inconnue) ou 265 (hors de New York) | Yellow | 38 725 (1,040 %) | 34 771 (0,757 %) | B5 |
| P12 | Départ ou arrivée en zone 264 (inconnue) ou 265 (hors de New York) | HVFHV | 873 271 (4,218 %) | 974 167 (4,619 %) | B5 |

Une même course peut avoir plusieurs problèmes : ces effectifs ne s'additionnent pas.

## 2. Risques non vérifiés

| Risque | Pourquoi ce n'est pas vérifié |
| --- | --- |
| Les montants négatifs des courses en double sont des annulations | Les fichiers ne donnent pas la raison d'un montant négatif. |
| 34 398 courses Flex Fare de 2025 ont un tarif et un total négatifs | Aucune explication trouvée dans le dictionnaire. |
| La distance et le prix des courses Helix sont peut-être faux aussi | Seule la durée a été contrôlée. |
| Une partie des heures de Yellow est arrondie à la minute (2,57 % puis 3,17 % de minutes rondes, au lieu de 1,67 % attendu) | L'origine de l'écart n'a pas été cherchée. |
| Les 23 courses HVFHV en double sont peut-être de vraies courses différentes | L'heure de commande et le prix changent, mais rien ne permet de trancher. |
| Une zone de 1 à 263 peut être fausse | On vérifie que le numéro existe, pas que le lieu est exact. |
| Des erreurs restent possibles sous les seuils, par exemple une vitesse fausse de 60 mph | Elles ressemblent à de vraies courses. |
| Les définitions ont pu changer depuis mai 2024 | Seule la version actuelle des dictionnaires a été lue. |

## 3. Problèmes cherchés sans être trouvés

| Problème cherché | Résultat |
| --- | --- |
| Colonnes disparues, types ou casse modifiés entre 2024 et 2025 | 0 |
| Valeurs vides dans les dates, zones, distances et tarifs principaux | 0 |
| Doublons exacts | 0 dans les quatre fichiers |
| Distances négatives | 0 |
| Départs hors du mois dans HVFHV | 0 |
| Numéros de zone absents de la table | 0 |
| Décalage horaire entre Yellow et HVFHV | Aucun : meilleure ressemblance sans décalage (0,935 en 2024 et 0,953 en 2025) |
