# B8. Matrice problème × question

Détail : `docs/B8_impact.md`. Durées et vitesses : `src/mobility/diag_duree.py`.
Plus grand écart observé, Yellow 2025 sauf indication.

| Problème | Q1 volume | Q2 heures | Q3 zones | Q4 flux | Q5 trajets | Q6 montants |
| --- | --- | --- | --- | --- | --- | --- |
| P6 doublons gardés | +69 666 courses | +169 par jour | JFK +11 528 | Manhattan +48 128 | durée −0,04 min | −0,10 $ |
| P8 à P10 valeurs douteuses | aucun | aucun | aucun | aucun | distance −0,05 mile ; durée −0,17 min ; vitesse −0,16 mph |
| P12 si on excluait 264 et 265 (HVFHV) | −975 215 courses | −2 712 par jour | JFK −75 615 | part Manhattan +1,20 point | distance −0,16 mile | 2024 : −0,85 $ |
| P4 si on supprimait les cases vides | évolution 22,91 → 1,5 % | −3 382 par jour | JFK +1,45 point | part Manhattan +2,67 points | distance −0,23 mile | +0,86 $ par mile |

## Autres problèmes

- P1 à P3 (schémas) : traités par le mapping, effet non mesuré.
- P5 : aucune des six requêtes n'utilise cette colonne.
- P7 : Q6 utilise le montant hors pourboire, pas `fare_amount`.
- P11 : 123 lignes rejetées dans l'échantillon, effet non mesuré séparément.

## Lecture

- Les doublons gonflent surtout le volume Yellow (environ +1,5 % en 2025).
- Supprimer les courses aux cases vides fausserait la conclusion sur l'évolution de Yellow.
- Les zones 264 et 265 doivent rester dans les volumes.
- Les durées douteuses, concentrées en 2025, abaissent la durée médiane Yellow de 0,17 min.
- Les durées douteuses, concentrées en 2025 (Helix surtout), abaissent la durée médiane Yellow de 0,17 min (diag_duree.py).