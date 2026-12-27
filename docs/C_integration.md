# Partie C : intégration (C1, C3, C6)

Le mapping (C2) et les formules (C5) sont dans `config/mapping.yml`.

## C1. Modèle cible

Étoile avec une table de faits et trois dimensions (zone, opérateur, date). **Grain : une ligne = une course.**

- **Raison** : les six questions filtrent ou groupent par service, date et zone ; l'échantillon gardé compte 12 458 771 courses, ce qui reste traitable en local.
- **Alternative comparée** : une seule table large. Elle évite les jointures, mais répète l'arrondissement et le nom de zone sur chaque ligne. Aucun temps d'exécution n'a été mesuré pour comparer les deux.
- **Limite** : les arrondissements sont aussi recopiés dans la table de faits pour simplifier les requêtes.

## C3. Glossaire et équivalence sémantique

| Concept commun | Définition | Yellow | HVFHV | Comparable ? |
| --- | --- | --- | --- | --- |
| Montant hors pourboire | Payé par le client, sans pourboire | `total_amount - tip_amount` | somme du tarif, des péages, taxes et frais | Partiellement : composantes différentes |
| Tarif de base | Prix avant frais et taxes | `fare_amount` | `base_passenger_fare` | Partiellement ; non fiable pour Flex Fare |
| Péage CBD | Péage de la zone centrale, 2025 | `cbd_congestion_fee` | `cbd_congestion_fee` | Oui |
| Péages | Péages routiers | `tolls_amount` | `tolls` | Oui |
| Pourboire | Pourboire enregistré | `tip_amount` | `tips` | Non : Yellow ignore les espèces |
| Frais d'aéroport | Frais liés à l'aéroport | `Airport_fee` | `airport_fee` | Partiellement : règles différentes |
| Mode de paiement | Moyen de paiement | `payment_type` | absent | Non |

Harmonisation : on compare le montant hors pourboire, toujours par service, et jamais le pourboire entre services.

## C6. Confiance géographique

| Niveau | Zones | Justification |
| --- | --- | --- |
| Haute | 1 à 263 | Quartier identifié. Le numéro est vérifié, pas l'exactitude du lieu. |
| Moyenne | 265 | La course sort de New York, lieu exact inconnu. |
| Basse | 264 | Lieu inconnu. |

Effets mesurés : voir la partie 4 de `C4_regles.md` (HVFHV : environ 4 à 5 % de courses en confiance moyenne).
