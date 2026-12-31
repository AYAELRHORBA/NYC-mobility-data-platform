# E4. Qualité avant et après

Avant : échantillon. Après : tables propres. Valeurs en %.

Définitions :

- Complétude : dates, zones, distance et montant remplis.
- Unicité : part des lignes qui ne sont pas en trop (clé de B3).
- Validité : bon mois, durée > 0 et <= 24 h, distance > 0, vitesse <= 100 mph.
- Cohérence Yellow : total_amount égal à la somme des composantes, à 1 centime près. 
Pour VendorID 1, extra contient déjà les surcharges (déduit des écarts, voir diag_coherence.py).
- Cohérence HVFHV : aucune composante négative.
- Intégrité stricte : zones présentes dans la table. Utile : sans 264 ni 265.

## Yellow

| Métrique | 2024 avant | 2024 après | 2025 avant | 2025 après |
| --- | --- | --- | --- | --- |
| Complétude | 100,000 | 100,000 | 100,000 | 100,000 |
| Validité | 98,643 | 98,738 | 95,532 | 95,576 |
| Intégrité stricte | 100,000 | 100,000 | 100,000 | 100,000 |
| Intégrité utile | 98,959 | 98,965 | 99,238 | 99,251 |
| Cohérence tarifaire | 90,201 | 90,090 | 78,168 | 77,836 |
| Unicité | 98,837 | 100,000 | 98,483 | 100,000 |
| Cohérence, Flex Fare | 11,209 | 11,200 | 19,082 | 19,083 |
| Cohérence, autres courses | 99,813 | 99,816 | 99,017 | 99,001 |
| Validité des valeurs fiables | – | 100,000 | – | 100,000 |

## HVFHV

| Métrique | 2024 avant | 2024 après | 2025 avant | 2025 après |
| --- | --- | --- | --- | --- |
| Complétude | 100,000 | 100,000 | 100,000 | 100,000 |
| Validité | 99,989 | 99,989 | 99,987 | 99,987 |
| Intégrité stricte | 100,000 | 100,000 | 100,000 | 100,000 |
| Intégrité utile | 95,789 | 95,789 | 95,375 | 95,375 |
| Cohérence tarifaire | 99,999 | 99,999 | 99,998 | 99,998 |
| Unicité | 100,000 | 100,000 | 100,000 | 100,000 |
| Validité des valeurs fiables | – | 100,000 | – | 100,000 |
