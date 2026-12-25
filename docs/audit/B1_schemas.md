# B1. Comparaison des schémas

Fichier créé par `src/mobility/audit_schemas.py`. Ne pas le modifier à la main.

## 1. Entre mai 2024 et mai 2025

| | Yellow | HVFHV |
| --- | --- | --- |
| Nombre de colonnes | 19 puis 20 | 24 puis 25 |
| Colonnes apparues | `cbd_congestion_fee` | `cbd_congestion_fee` |
| Colonnes disparues | Aucune | Aucune |
| Types modifiés | Aucune | Aucune |
| Casse modifiée | Aucune | Aucune |

## 2. Entre Yellow et HVFHV (mai 2025)

| Information | Yellow | Type | HVFHV | Type | Différence |
| --- | --- | --- | --- | --- | --- |
| Fournisseur ou plateforme | `VendorID` | INTEGER | `hvfhs_license_num` | VARCHAR | Nom différent, type différent |
| Début de la course | `tpep_pickup_datetime` | TIMESTAMP | `pickup_datetime` | TIMESTAMP | Nom différent |
| Fin de la course | `tpep_dropoff_datetime` | TIMESTAMP | `dropoff_datetime` | TIMESTAMP | Nom différent |
| Zone de départ | `PULocationID` | INTEGER | `PULocationID` | INTEGER | Identique |
| Zone d'arrivée | `DOLocationID` | INTEGER | `DOLocationID` | INTEGER | Identique |
| Distance en miles | `trip_distance` | DOUBLE | `trip_miles` | DOUBLE | Nom différent |
| Durée en secondes | Absent | – | `trip_time` | BIGINT | Absent de Yellow |
| Tarif de base | `fare_amount` | DOUBLE | `base_passenger_fare` | DOUBLE | Nom différent |
| Péages | `tolls_amount` | DOUBLE | `tolls` | DOUBLE | Nom différent |
| Pourboire | `tip_amount` | DOUBLE | `tips` | DOUBLE | Nom différent |
| Surcharge de congestion | `congestion_surcharge` | DOUBLE | `congestion_surcharge` | DOUBLE | Identique |
| Frais d'aéroport | `Airport_fee` | DOUBLE | `airport_fee` | DOUBLE | Casse différente |
| Péage de la zone centrale | `cbd_congestion_fee` | DOUBLE | `cbd_congestion_fee` | DOUBLE | Identique |
| Montant total | `total_amount` | DOUBLE | Absent | – | Absent de HVFHV |
| Mode de paiement | `payment_type` | BIGINT | Absent | – | Absent de HVFHV |
| Nombre de passagers | `passenger_count` | BIGINT | Absent | – | Absent de HVFHV |
| Revenu du chauffeur | Absent | – | `driver_pay` | DOUBLE | Absent de Yellow |

Autres colonnes propres à Yellow : `RatecodeID`, `store_and_fwd_flag`, `extra`, `mta_tax`, `improvement_surcharge`.

Autres colonnes propres à HVFHV : `dispatching_base_num`, `originating_base_num`, `request_datetime`, `on_scene_datetime`, `bcf`, `sales_tax`, `shared_request_flag`, `shared_match_flag`, `access_a_ride_flag`, `wav_request_flag`, `wav_match_flag`.

## 3. Entre le dictionnaire officiel et les fichiers

- `request_source` est décrit dans le dictionnaire Yellow, mais absent des deux fichiers.

## 4. Codes de paiement

Yellow utilise des codes dans `payment_type`. HVFHV n'a aucune colonne de mode de paiement.

| Code | Sens | Mai 2024 | % | Mai 2025 | % |
| --- | --- | --- | --- | --- | --- |
| 0 | Flex Fare | 404 666 | 10,87 | 1 196 176 | 26,05 |
| 1 | Carte bancaire | 2 727 878 | 73,25 | 2 842 165 | 61,90 |
| 2 | Espèces | 502 495 | 13,49 | 418 529 | 9,11 |
| 3 | Sans frais | 24 494 | 0,66 | 29 652 | 0,65 |
| 4 | Litige | 64 300 | 1,73 | 105 323 | 2,29 |
