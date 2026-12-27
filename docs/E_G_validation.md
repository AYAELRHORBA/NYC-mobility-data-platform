# Validation et limites (E1, E2, G4)

## E1. Double exécution

Suivre le README, puis relever cette empreinte après chacune des deux exécutions de `dbt build` :

`select count(*), sum(hash(f)::hugeint) from gold.fact_courses as f`

| Exécution | Date | Durée | Lignes | Empreinte |
| --- | --- | --- | --- | --- |
| 1 | 27/12/2026 | 59,4 s | 12458771 | 114919097384212802232468295 |
| 2 | 27/12/2026 | 54,3 s | 12458771 | 114919097384212802232468295 |

Résultat identique pour les deux exécutions de `dbt build`. Ce test couvre l'étape dbt ; l'exécution complète depuis `ingest.py` reste à faire.

## E2. Prévu et réalisé

À confronter avec l'architecture retenue par le membre 3 (D).

| Composant | État | Raison |
| --- | --- | --- |
| Ingestion et stockage brut | Implémenté | `ingest.py` |
| Nettoyage | Implémenté | `nettoyage.py` |
| Table commune et modèle en étoile | Implémenté | dbt et DuckDB |
| Tests de qualité du modèle | Implémenté | tests dbt et pytest |
| Orchestration automatique | Décrit seulement | Lancement manuel suffisant pour deux mois |
| Détection d'anomalies | À compléter | Partie F |
| Dashboard | Non réalisé | Optionnel |

## G4. Limites et évolutions

Limites :

- Deux mois seulement : une différence entre 2024 et 2025 n'est pas forcément une tendance, ni un effet du péage CBD.
- Échantillon de 50 % (Yellow) et 20 % (HVFHV) : les volumes sont des estimations. Sur les pourcentages contrôlés, l'écart maximal avec les données complètes est de 0,033 point ; les six résultats n'ont pas été comparés aux données complètes.
- Les zones rares peuvent être mal représentées par l'échantillon.
- Le montant n'a pas exactement la même composition dans les deux services.
- Les courses annulées peuvent rester comptées (limite de la règle R01).

Trois évolutions pour tout l'historique :

1. Traitement incrémental, mois par mois, avec `fact_courses` partitionnée par année et mois.
2. Contrat de schéma par période, pour détecter les colonnes ajoutées ou renommées avant le chargement.
3. Orchestrateur et stockage objet, à justifier par des mesures de durée et de volume.
