# Décisions communes

| Sujet | Décision | Raison |
| --- | --- | --- |
| Les deux mois | Mai 2024 et mai 2025 | Même mois chaque année, pour ne pas confondre évolution et saisonnalité. 2020 et 2021 sont évitées (effet Covid). |
| Changement de schéma entre les deux années | Ajout de la colonne `cbd_congestion_fee` dans les données de 2025 | Annoncé sur la page officielle TLC. Mai 2024 est avant ce changement, mai 2025 est après. |
| Questions analytiques (5 à 6) | À valider ensemble | |
| Colonnes de la table commune | À décider ensemble après la comparaison des schémas (B1) | |
| Seuils de nettoyage | À décider ensemble après l'audit (B4) | |
| Tâche d'IA | Détection d'anomalies, à confirmer | Tâche proposée dans le sujet, mesurée par précision, rappel et F1. |
| Date de rendu et jalon de mi-parcours | À demander à la professeure | |

## Vérification des sources

- Date : 25/12/2026
- Page officielle : https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page
- Résultat : les 7 liens fonctionnent et les formats sont ceux attendus (Parquet, CSV, PDF). Divergence : le dictionnaire Yellow décrit un champ `request_source`, absent des fichiers de mai 2024 et mai 2025.+.
- Incident : une coupure de connexion pendant le téléchargement de `fhvhv_tripdata_2025-05.parquet`. Le script l'a signalée et le fichier a été repris avec succès.

## Effectifs réels

| Fichier | Lignes |
| --- | --- |
| yellow_tripdata_2024-05.parquet | 3 723 833 |
| yellow_tripdata_2025-05.parquet | 4 591 845 |
| fhvhv_tripdata_2024-05.parquet | 20 704 538 |
| fhvhv_tripdata_2025-05.parquet | 21 091 193 |
| Total des courses | 50 111 409 |
| taxi_zone_lookup.csv | 265 |