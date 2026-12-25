# B4. Courses aberrantes

Fichier créé par `src/mobility/audit_aberrations.py`, sur les données complètes. Ne pas le modifier à la main.

Vitesse moyenne = distance ÷ durée. Elle n'est calculée que si la durée est positive. Le tarif est `fare_amount` pour Yellow et `base_passenger_fare` pour HVFHV.

Une même course peut avoir plusieurs motifs : il ne faut donc pas additionner les lignes.

## 1. Yellow

| Motif | Mai 2024 | % | Mai 2025 | % |
| --- | --- | --- | --- | --- |
| Durée négative (arrivée avant le départ) | 42 | 0,001 | 101 | 0,002 |
| Durée nulle | 1 105 | 0,030 | 64 171 | 1,397 |
| Durée de plus de 24 h | 15 | < 0,001 | 26 | < 0,001 |
| Distance nulle avec tarif positif | 44 888 | 1,205 | 109 193 | 2,378 |
| Distance négative | 0 | 0 | 0 | 0 |
| Tarif négatif | 59 947 | 1,610 | 325 266 | 7,084 |
| Départ hors du mois du fichier | 33 | < 0,001 | 24 | < 0,001 |
| Vitesse supérieure à 65 mph (105 km/h) | 1 294 | 0,035 | 1 421 | 0,031 |
| Vitesse supérieure à 80 mph (129 km/h) | 1 158 | 0,031 | 1 268 | 0,028 |
| Vitesse supérieure à 100 mph (161 km/h) | 1 071 | 0,029 | 1 175 | 0,026 |
| **Au moins un motif (vitesse > 100 mph)** | 106 093 | 2,849 | 498 383 | 10,854 |

## 2. HVFHV

| Motif | Mai 2024 | % | Mai 2025 | % |
| --- | --- | --- | --- | --- |
| Durée négative (arrivée avant le départ) | 0 | 0 | 0 | 0 |
| Durée nulle | 1 | < 0,001 | 5 | < 0,001 |
| Durée de plus de 24 h | 0 | 0 | 0 | 0 |
| Distance nulle avec tarif positif | 2 510 | 0,012 | 2 778 | 0,013 |
| Distance négative | 0 | 0 | 0 | 0 |
| Tarif négatif | 266 | 0,001 | 327 | 0,002 |
| Départ hors du mois du fichier | 0 | 0 | 0 | 0 |
| Vitesse supérieure à 65 mph (105 km/h) | 89 | < 0,001 | 35 | < 0,001 |
| Vitesse supérieure à 80 mph (129 km/h) | 21 | < 0,001 | 7 | < 0,001 |
| Vitesse supérieure à 100 mph (161 km/h) | 6 | < 0,001 | 4 | < 0,001 |
| **Au moins un motif (vitesse > 100 mph)** | 2 782 | 0,013 | 3 110 | 0,015 |

## 3. Pour choisir le seuil de vitesse

Vitesse moyenne des courses, en mph. « 99 % » veut dire : 99 % des courses roulent moins vite que cette valeur.

| Source | Année | Médiane | 99 % | 99,9 % | 99,99 % | Maximum |
| --- | --- | --- | --- | --- | --- | --- |
| Yellow | 2024 | 9,1 | 33,6 | 46,5 | 1268,8 | 2058207,9 |
| Yellow | 2025 | 9,2 | 33,9 | 46,5 | 2009,5 | 3119835,6 |
| HVFHV | 2024 | 11,3 | 37,1 | 46,7 | 53,7 | 172,8 |
| HVFHV | 2025 | 11,3 | 36,9 | 46,5 | 53,4 | 169,2 |

## 4. Dates de départ extrêmes

| Source | Année | Première | Dernière |
| --- | --- | --- | --- |
| Yellow | 2024 | 2002-12-31 16:46:07 | 2024-06-01 23:54:14 |
| Yellow | 2025 | 2009-01-01 00:20:39 | 2025-06-01 00:04:31 |
| HVFHV | 2024 | 2024-05-01 00:00:00 | 2024-05-31 23:59:59 |
| HVFHV | 2025 | 2025-05-01 00:00:00 | 2025-05-31 23:59:59 |

## 5. Yellow : d'où viennent ces cas ?

| Année | Type | Courses | Tarif négatif | dont total négatif | dont total positif ou nul | Durée nulle | Distance nulle, tarif positif |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2024 | Flex Fare | 404 666 | 11 157 | 11 | 11 146 | 93 | 6 130 |
| 2024 | Autres courses | 3 319 167 | 48 790 | 48 790 | 0 | 1 012 | 38 758 |
| 2025 | Flex Fare | 1 196 176 | 247 658 | 34 398 | 213 260 | 136 | 70 806 |
| 2025 | Autres courses | 3 395 669 | 77 608 | 77 608 | 0 | 64 035 | 38 387 |

## 6. Yellow : durée nulle par entreprise

| Année | Entreprise (`VendorID`) | Courses | Durée nulle | % de ses courses |
| --- | --- | --- | --- | --- |
| 2024 | Creative Mobile Technologies (1) | 896 908 | 1 017 | 0,113 |
| 2024 | Curb Mobility (2) | 2 826 700 | 85 | 0,003 |
| 2024 | Myle Technologies (6) | 225 | 3 | 1,333 |
| 2025 | Creative Mobile Technologies (1) | 889 031 | 778 | 0,088 |
| 2025 | Curb Mobility (2) | 3 639 117 | 127 | 0,003 |
| 2025 | Myle Technologies (6) | 436 | 5 | 1,147 |
| 2025 | Helix (7) | 63 261 | 63 261 | 100,000 |
