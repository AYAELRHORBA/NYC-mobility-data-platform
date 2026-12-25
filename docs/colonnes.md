# Colonnes des fichiers sources

Fichier créé par `src/mobility/ingest.py`. Ne pas le modifier à la main.

## yellow_tripdata_2024-05.parquet

3 723 833 lignes, 19 colonnes

| Colonne | Type |
| --- | --- |
| `VendorID` | INTEGER |
| `tpep_pickup_datetime` | TIMESTAMP |
| `tpep_dropoff_datetime` | TIMESTAMP |
| `passenger_count` | BIGINT |
| `trip_distance` | DOUBLE |
| `RatecodeID` | BIGINT |
| `store_and_fwd_flag` | VARCHAR |
| `PULocationID` | INTEGER |
| `DOLocationID` | INTEGER |
| `payment_type` | BIGINT |
| `fare_amount` | DOUBLE |
| `extra` | DOUBLE |
| `mta_tax` | DOUBLE |
| `tip_amount` | DOUBLE |
| `tolls_amount` | DOUBLE |
| `improvement_surcharge` | DOUBLE |
| `total_amount` | DOUBLE |
| `congestion_surcharge` | DOUBLE |
| `Airport_fee` | DOUBLE |

## yellow_tripdata_2025-05.parquet

4 591 845 lignes, 20 colonnes

| Colonne | Type |
| --- | --- |
| `VendorID` | INTEGER |
| `tpep_pickup_datetime` | TIMESTAMP |
| `tpep_dropoff_datetime` | TIMESTAMP |
| `passenger_count` | BIGINT |
| `trip_distance` | DOUBLE |
| `RatecodeID` | BIGINT |
| `store_and_fwd_flag` | VARCHAR |
| `PULocationID` | INTEGER |
| `DOLocationID` | INTEGER |
| `payment_type` | BIGINT |
| `fare_amount` | DOUBLE |
| `extra` | DOUBLE |
| `mta_tax` | DOUBLE |
| `tip_amount` | DOUBLE |
| `tolls_amount` | DOUBLE |
| `improvement_surcharge` | DOUBLE |
| `total_amount` | DOUBLE |
| `congestion_surcharge` | DOUBLE |
| `Airport_fee` | DOUBLE |
| `cbd_congestion_fee` | DOUBLE |

## fhvhv_tripdata_2024-05.parquet

20 704 538 lignes, 24 colonnes

| Colonne | Type |
| --- | --- |
| `hvfhs_license_num` | VARCHAR |
| `dispatching_base_num` | VARCHAR |
| `originating_base_num` | VARCHAR |
| `request_datetime` | TIMESTAMP |
| `on_scene_datetime` | TIMESTAMP |
| `pickup_datetime` | TIMESTAMP |
| `dropoff_datetime` | TIMESTAMP |
| `PULocationID` | INTEGER |
| `DOLocationID` | INTEGER |
| `trip_miles` | DOUBLE |
| `trip_time` | BIGINT |
| `base_passenger_fare` | DOUBLE |
| `tolls` | DOUBLE |
| `bcf` | DOUBLE |
| `sales_tax` | DOUBLE |
| `congestion_surcharge` | DOUBLE |
| `airport_fee` | DOUBLE |
| `tips` | DOUBLE |
| `driver_pay` | DOUBLE |
| `shared_request_flag` | VARCHAR |
| `shared_match_flag` | VARCHAR |
| `access_a_ride_flag` | VARCHAR |
| `wav_request_flag` | VARCHAR |
| `wav_match_flag` | VARCHAR |

## fhvhv_tripdata_2025-05.parquet

21 091 193 lignes, 25 colonnes

| Colonne | Type |
| --- | --- |
| `hvfhs_license_num` | VARCHAR |
| `dispatching_base_num` | VARCHAR |
| `originating_base_num` | VARCHAR |
| `request_datetime` | TIMESTAMP |
| `on_scene_datetime` | TIMESTAMP |
| `pickup_datetime` | TIMESTAMP |
| `dropoff_datetime` | TIMESTAMP |
| `PULocationID` | INTEGER |
| `DOLocationID` | INTEGER |
| `trip_miles` | DOUBLE |
| `trip_time` | BIGINT |
| `base_passenger_fare` | DOUBLE |
| `tolls` | DOUBLE |
| `bcf` | DOUBLE |
| `sales_tax` | DOUBLE |
| `congestion_surcharge` | DOUBLE |
| `airport_fee` | DOUBLE |
| `tips` | DOUBLE |
| `driver_pay` | DOUBLE |
| `shared_request_flag` | VARCHAR |
| `shared_match_flag` | VARCHAR |
| `access_a_ride_flag` | VARCHAR |
| `wav_request_flag` | VARCHAR |
| `wav_match_flag` | VARCHAR |
| `cbd_congestion_fee` | DOUBLE |

## taxi_zone_lookup.csv

265 lignes, 4 colonnes

| Colonne | Type |
| --- | --- |
| `LocationID` | BIGINT |
| `Borough` | VARCHAR |
| `Zone` | VARCHAR |
| `service_zone` | VARCHAR |
