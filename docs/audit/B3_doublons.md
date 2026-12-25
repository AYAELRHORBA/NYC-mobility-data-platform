# B3. Doublons

Fichier créé par `src/mobility/audit_doublons.py`, sur les données complètes. Ne pas le modifier à la main.

## 1. Définition

Un doublon est une course enregistrée plusieurs fois : même entreprise, mêmes heures de départ et d'arrivée, mêmes zones et même distance.

- Doublon exact : toutes les colonnes sont identiques.
- Doublon métier non exact : au moins une autre colonne change, par exemple le prix.

On compte les lignes en trop : une course écrite 3 fois donne 2 lignes en trop.

Clé utilisée pour Yellow : `VendorID`, `tpep_pickup_datetime`, `tpep_dropoff_datetime`, `PULocationID`, `DOLocationID`, `trip_distance`.
Clé utilisée pour HVFHV : `hvfhs_license_num`, `pickup_datetime`, `dropoff_datetime`, `PULocationID`, `DOLocationID`, `trip_miles`.

## 2. Résultats

| Source | Année | Lignes | Doublons exacts | % | Doublons métier non exacts | % | Total en trop | % |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Yellow | 2024 | 3 723 833 | 0 | 0 | 43 202 | 1,160 | 43 202 | 1,160 |
| Yellow | 2025 | 4 591 845 | 0 | 0 | 69 845 | 1,521 | 69 845 | 1,521 |
| HVFHV | 2024 | 20 704 538 | 0 | 0 | 14 | < 0,001 | 14 | < 0,001 |
| HVFHV | 2025 | 21 091 193 | 0 | 0 | 9 | < 0,001 | 9 | < 0,001 |

## 3. Courses avec un montant positif et un montant négatif

Cas possible : une course annulée ou corrigée, écrite une fois en plus et une fois en moins.

| Source | Année | Courses en double | Dont montants opposés | Part % |
| --- | --- | --- | --- | --- |
| Yellow | 2024 | 43 202 | 43 202 | 100,000 |
| Yellow | 2025 | 69 845 | 69 845 | 100,000 |
| HVFHV | 2024 | 14 | 0 | 0 |
| HVFHV | 2025 | 9 | 0 | 0 |

## 4. Colonnes qui changent le plus souvent

Nombre de courses en double où la colonne n'a pas la même valeur.

- Yellow 2024 : `total_amount` (43 202), `improvement_surcharge` (43 186), `fare_amount` (43 019), `mta_tax` (41 663), `congestion_surcharge` (35 027), `extra` (21 915).
- Yellow 2025 : `total_amount` (69 845), `improvement_surcharge` (69 627), `fare_amount` (69 345), `mta_tax` (65 755), `congestion_surcharge` (55 210), `cbd_congestion_fee` (46 856).
- HVFHV 2024 : `request_datetime` (14), `base_passenger_fare` (14), `bcf` (14), `sales_tax` (14), `driver_pay` (5), `tips` (2).
- HVFHV 2025 : `request_datetime` (9), `base_passenger_fare` (9), `sales_tax` (8), `bcf` (6), `driver_pay` (6), `on_scene_datetime` (2).
