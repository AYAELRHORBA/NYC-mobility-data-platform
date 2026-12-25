# B2. Valeurs manquantes

Fichier créé par `src/mobility/audit_manquants.py`, sur les données complètes. Ne pas le modifier à la main.

« Colonne absente » n'est pas une valeur manquante : la colonne n'existait pas encore dans ce fichier.

## 1. Yellow : colonnes clés

Lignes lues : 3 723 833 en mai 2024 et 4 591 845 en mai 2025.

| Colonne | Mai 2024 | % | Mai 2025 | % |
| --- | --- | --- | --- | --- |
| `tpep_pickup_datetime` | 0 | 0 | 0 | 0 |
| `tpep_dropoff_datetime` | 0 | 0 | 0 | 0 |
| `PULocationID` | 0 | 0 | 0 | 0 |
| `DOLocationID` | 0 | 0 | 0 | 0 |
| `trip_distance` | 0 | 0 | 0 | 0 |
| `fare_amount` | 0 | 0 | 0 | 0 |
| `total_amount` | 0 | 0 | 0 | 0 |
| `tip_amount` | 0 | 0 | 0 | 0 |
| `payment_type` | 0 | 0 | 0 | 0 |
| `congestion_surcharge` | 404 666 | 10,87 | 1 196 176 | 26,05 |
| `Airport_fee` | 404 666 | 10,87 | 1 196 176 | 26,05 |
| `cbd_congestion_fee` | colonne absente | – | 0 | 0 |

Autres colonnes de Yellow avec des valeurs manquantes :

| Colonne | Mai 2024 | % | Mai 2025 | % |
| --- | --- | --- | --- | --- |
| `passenger_count` | 404 666 | 10,87 | 1 196 176 | 26,05 |
| `RatecodeID` | 404 666 | 10,87 | 1 196 176 | 26,05 |
| `store_and_fwd_flag` | 404 666 | 10,87 | 1 196 176 | 26,05 |

## 2. HVFHV : colonnes clés

Lignes lues : 20 704 538 en mai 2024 et 21 091 193 en mai 2025.

| Colonne | Mai 2024 | % | Mai 2025 | % |
| --- | --- | --- | --- | --- |
| `hvfhs_license_num` | 0 | 0 | 0 | 0 |
| `pickup_datetime` | 0 | 0 | 0 | 0 |
| `dropoff_datetime` | 0 | 0 | 0 | 0 |
| `PULocationID` | 0 | 0 | 0 | 0 |
| `DOLocationID` | 0 | 0 | 0 | 0 |
| `trip_miles` | 0 | 0 | 0 | 0 |
| `trip_time` | 0 | 0 | 0 | 0 |
| `base_passenger_fare` | 0 | 0 | 0 | 0 |
| `tolls` | 0 | 0 | 0 | 0 |
| `bcf` | 0 | 0 | 0 | 0 |
| `sales_tax` | 0 | 0 | 0 | 0 |
| `congestion_surcharge` | 0 | 0 | 0 | 0 |
| `airport_fee` | 0 | 0 | 0 | 0 |
| `cbd_congestion_fee` | colonne absente | – | 0 | 0 |
| `tips` | 0 | 0 | 0 | 0 |

Autres colonnes de HVFHV avec des valeurs manquantes :

| Colonne | Mai 2024 | % | Mai 2025 | % |
| --- | --- | --- | --- | --- |
| `originating_base_num` | 5 147 476 | 24,86 | 6 034 550 | 28,61 |
| `on_scene_datetime` | 5 147 470 | 24,86 | 0 | 0 |

## 3. Yellow : lien avec les courses Flex Fare (`payment_type` = 0)

Part de lignes sans valeur, selon le type de course.

| Colonne | Flex Fare 2024 % | Autres 2024 % | Flex Fare 2025 % | Autres 2025 % |
| --- | --- | --- | --- | --- |
| `passenger_count` | 100,00 | 0 | 100,00 | 0 |
| `RatecodeID` | 100,00 | 0 | 100,00 | 0 |
| `store_and_fwd_flag` | 100,00 | 0 | 100,00 | 0 |
| `congestion_surcharge` | 100,00 | 0 | 100,00 | 0 |
| `Airport_fee` | 100,00 | 0 | 100,00 | 0 |

## 4. HVFHV : lien avec la plateforme

| Année | Plateforme | Courses | `originating_base_num` manquant % | `on_scene_datetime` manquant % |
| --- | --- | --- | --- | --- |
| 2024 | Uber (`HV0003`) | 15 538 267 | < 0,01 | 0 |
| 2024 | Lyft (`HV0005`) | 5 166 271 | 99,64 | 99,64 |
| 2025 | Uber (`HV0003`) | 15 038 869 | 0 | 0 |
| 2025 | Lyft (`HV0005`) | 6 052 324 | 99,71 | 0 |

## 5. Manquants cachés

La case est remplie, mais la valeur n'apporte pas d'information.

| Source | Cas | Mai 2024 | % | Mai 2025 | % |
| --- | --- | --- | --- | --- | --- |
| Yellow | `RatecodeID` = 99 (inconnu dans le dictionnaire) | 40 934 | 1,10 | 46 056 | 1,00 |
| Yellow | `passenger_count` = 0 | 39 748 | 1,07 | 23 967 | 0,52 |
| HVFHV | `dispatching_base_num` vide | 0 | 0 | 0 | 0 |
| HVFHV | `originating_base_num` vide | 0 | 0 | 0 | 0 |
