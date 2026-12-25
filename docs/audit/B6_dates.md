# B6. Dates et heures

Fichier créé par `src/mobility/audit_dates.py`, sur les données complètes. Ne pas le modifier à la main.

## 1. Type et fuseau écrits dans les fichiers

| Source | Année | Colonne | Type | Fuseau |
| --- | --- | --- | --- | --- |
| Yellow | 2024 | `tpep_pickup_datetime` | TIMESTAMP | Aucun fuseau déclaré |
| Yellow | 2024 | `tpep_dropoff_datetime` | TIMESTAMP | Aucun fuseau déclaré |
| Yellow | 2025 | `tpep_pickup_datetime` | TIMESTAMP | Aucun fuseau déclaré |
| Yellow | 2025 | `tpep_dropoff_datetime` | TIMESTAMP | Aucun fuseau déclaré |
| HVFHV | 2024 | `request_datetime` | TIMESTAMP | Aucun fuseau déclaré |
| HVFHV | 2024 | `on_scene_datetime` | TIMESTAMP | Aucun fuseau déclaré |
| HVFHV | 2024 | `pickup_datetime` | TIMESTAMP | Aucun fuseau déclaré |
| HVFHV | 2024 | `dropoff_datetime` | TIMESTAMP | Aucun fuseau déclaré |
| HVFHV | 2025 | `request_datetime` | TIMESTAMP | Aucun fuseau déclaré |
| HVFHV | 2025 | `on_scene_datetime` | TIMESTAMP | Aucun fuseau déclaré |
| HVFHV | 2025 | `pickup_datetime` | TIMESTAMP | Aucun fuseau déclaré |
| HVFHV | 2025 | `dropoff_datetime` | TIMESTAMP | Aucun fuseau déclaré |

## 2. Précision de l'heure de départ

Si les heures sont à la seconde près, environ 1,67 % des départs (1 sur 60) tombent sur une minute ronde.

| Source | Année | Départs sur une minute ronde % | Heures avec une fraction de seconde |
| --- | --- | --- | --- |
| Yellow | 2024 | 2,57 | 0 |
| Yellow | 2025 | 3,17 | 0 |
| HVFHV | 2024 | 1,79 | 0 |
| HVFHV | 2025 | 1,84 | 0 |

## 3. Part des départs par heure (%)

| Heure | Yellow 2024 | Yellow 2025 | HVFHV 2024 | HVFHV 2025 |
| --- | --- | --- | --- | --- |
| 0 h | 2,76 | 3,25 | 3,67 | 3,67 |
| 1 h | 1,67 | 2,11 | 2,52 | 2,57 |
| 2 h | 1,04 | 1,35 | 1,77 | 1,83 |
| 3 h | 0,68 | 0,89 | 1,41 | 1,45 |
| 4 h | 0,54 | 0,72 | 1,50 | 1,52 |
| 5 h | 0,63 | 0,78 | 1,84 | 1,84 |
| 6 h | 1,46 | 1,54 | 2,87 | 2,79 |
| 7 h | 2,95 | 2,83 | 4,34 | 4,09 |
| 8 h | 3,94 | 3,76 | 5,17 | 5,05 |
| 9 h | 4,26 | 4,03 | 4,71 | 4,78 |
| 10 h | 4,48 | 4,23 | 4,30 | 4,39 |
| 11 h | 4,83 | 4,49 | 4,16 | 4,26 |
| 12 h | 5,29 | 4,92 | 4,28 | 4,38 |
| 13 h | 5,50 | 5,14 | 4,43 | 4,52 |
| 14 h | 6,04 | 5,61 | 4,92 | 4,92 |
| 15 h | 6,18 | 5,88 | 5,03 | 5,01 |
| 16 h | 6,16 | 6,11 | 5,06 | 5,15 |
| 17 h | 6,85 | 6,89 | 5,50 | 5,62 |
| 18 h | 7,19 | 7,19 | 5,71 | 5,77 |
| 19 h | 6,23 | 6,23 | 5,50 | 5,56 |
| 20 h | 5,48 | 5,66 | 5,32 | 5,32 |
| 21 h | 5,89 | 5,83 | 5,50 | 5,32 |
| 22 h | 5,63 | 5,79 | 5,52 | 5,34 |
| 23 h | 4,33 | 4,78 | 4,96 | 4,86 |
| **Heure la plus creuse** | 4 h | 4 h | 3 h | 3 h |
| **Heure la plus forte** | 18 h | 18 h | 18 h | 18 h |

## 4. Test du décalage entre les deux sources

On décale la courbe HVFHV heure par heure et on mesure sa ressemblance avec Yellow (corrélation, 1 = même forme). En mai, l'heure UTC a 4 h d'avance sur New York. Si une seule source était en UTC, la meilleure ressemblance serait à + 4 h ou − 4 h.

| Année | Sans décalage | + 4 h | − 4 h | Meilleur décalage |
| --- | --- | --- | --- | --- |
| 2024 | 0,935 | 0,292 | 0,267 | +0 h (0,935) |
| 2025 | 0,953 | 0,215 | 0,363 | +0 h (0,953) |
