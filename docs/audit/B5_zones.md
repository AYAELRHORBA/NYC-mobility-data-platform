# B5. Zones inconnues ou absentes

Fichier créé par `src/mobility/audit_zones.py`, sur les données complètes. Ne pas le modifier à la main.

## 1. La table des zones

265 lignes, 265 numéros différents, de 1 à 265.

| Numéro | Borough | Zone |
| --- | --- | --- |
| 264 | Unknown | N/A |
| 265 | N/A | Outside of NYC |

## 2. Yellow

| Mesure | Mai 2024 | % | Mai 2025 | % |
| --- | --- | --- | --- | --- |
| Départ en zone 264 | 11 680 | 0,314 | 7 596 | 0,165 |
| Départ en zone 265 | 2 183 | 0,059 | 2 091 | 0,046 |
| Arrivée en zone 264 | 17 836 | 0,479 | 9 800 | 0,213 |
| Arrivée en zone 265 | 15 425 | 0,414 | 20 490 | 0,446 |
| Départ ou arrivée en 264 ou 265 | 38 725 | 1,040 | 34 771 | 0,757 |
| Départ absent de la table | 0 | 0 | 0 | 0 |
| Arrivée absente de la table | 0 | 0 | 0 | 0 |

## 3. HVFHV

| Mesure | Mai 2024 | % | Mai 2025 | % |
| --- | --- | --- | --- | --- |
| Départ en zone 264 | 0 | 0 | 0 | 0 |
| Départ en zone 265 | 841 | 0,004 | 862 | 0,004 |
| Arrivée en zone 264 | 0 | 0 | 0 | 0 |
| Arrivée en zone 265 | 872 697 | 4,215 | 973 618 | 4,616 |
| Départ ou arrivée en 264 ou 265 | 873 271 | 4,218 | 974 167 | 4,619 |
| Départ absent de la table | 0 | 0 | 0 | 0 |
| Arrivée absente de la table | 0 | 0 | 0 | 0 |

## 4. Taux d'intégrité référentielle

- Taux strict : le départ et l'arrivée existent dans la table des zones (264 et 265 comprises).
- Taux utile : le départ et l'arrivée sont de vraies zones (264 et 265 exclues).

| Source | Année | Taux strict % | Taux utile % | Courses à problème |
| --- | --- | --- | --- | --- |
| Yellow | 2024 | 100,000 | 98,960 | 38 725 |
| Yellow | 2025 | 100,000 | 99,243 | 34 771 |
| HVFHV | 2024 | 100,000 | 95,782 | 873 271 |
| HVFHV | 2025 | 100,000 | 95,381 | 974 167 |
