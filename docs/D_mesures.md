# Mesures pour l'architecture (D1, D4, D5, G1)

Fichier créé par `src/mobility/mesures_architecture.py`. Ne pas le modifier à la main.

## 1. Temps des six requêtes

Médiane de 3 exécutions, en secondes.

| Requête | Matérialisée | Virtualisée | Rapport | Mêmes résultats |
| --- | --- | --- | --- | --- |
| q1_volume | 0.18 | 0.79 | x4.4 | oui |
| q2_temps | 0.28 | 1.13 | x4.1 | oui |
| q3_zones | 0.35 | 1.16 | x3.3 | oui |
| q4_flux | 0.50 | 1.34 | x2.7 | oui |
| q5_trajets | 2.10 | 3.16 | x1.5 | oui |
| q6_montants | 1.65 | 3.00 | x1.8 | oui |
| **Total** | 5.05 | 10.59 | x2.1 | |

## 2. Stockage

| Élément | Taille (Mo) |
| --- | --- |
| Bronze (fichiers Parquet bruts) | 1156 |
| Silver (fichiers propres) | 315 |
| Base DuckDB (tables Gold) | 1711 |

## 3. Lignage d'une valeur

- course_id : `00000aa45e351fc8fd6f1c58c46c32d9`
- fichier source : `fhvhv_tripdata_2025-05.parquet`, ligne 10242714
- montant_hors_pourboire dans Gold : 55.30

| Colonne brute | Valeur |
| --- | --- |
| base_passenger_fare | 32.49 |
| tolls | 20.0 |
| bcf | 1.31 |
| sales_tax | 0.0 |
| congestion_surcharge | 0.0 |
| airport_fee | 0.0 |
| cbd_congestion_fee | 1.5 |
| **Somme recalculée** | 55.30 |

Contrôle : la somme est égale à la valeur Gold.
