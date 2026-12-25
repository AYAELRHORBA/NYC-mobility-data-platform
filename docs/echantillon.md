# Échantillon

Fichier créé par `src/mobility/echantillon.py`. Ne pas le modifier à la main.

Graine : 42. Strates : source, année et jour. Réglages : `config/echantillon.yml`.

## 1. Taille

| Source | Année | Données complètes | Échantillon | Taux obtenu % | Poids |
| --- | --- | --- | --- | --- | --- |
| Yellow | 2024 | 3 723 833 | 1 861 506 | 49,99 | 2,00 |
| Yellow | 2025 | 4 591 845 | 2 296 235 | 50,01 | 2,00 |
| HVFHV | 2024 | 20 704 538 | 4 140 235 | 20,00 | 5,00 |
| HVFHV | 2025 | 21 091 193 | 4 217 395 | 20,00 | 5,00 |
| **Total** | | 50 111 409 | 12 515 371 | | |

Plafond indicatif du sujet : 15 000 000 lignes. Il est respecté.

## 2. Contrôle des jours et des doublons

| Source | Année | Jours présents sur 31 | Taux du jour le plus bas % | Taux du jour le plus haut % | Doublons gardés |
| --- | --- | --- | --- | --- | --- |
| Yellow | 2024 | 31 | 49,69 | 50,44 | 21 644 |
| Yellow | 2025 | 31 | 49,75 | 50,32 | 34 833 |
| HVFHV | 2024 | 31 | 19,91 | 20,08 | 4 |
| HVFHV | 2025 | 31 | 19,86 | 20,11 | 1 |

## 3. L'échantillon ressemble-t-il aux données complètes ?

| Source | Année | Mesure | Données complètes | Échantillon | Écart |
| --- | --- | --- | --- | --- | --- |
| Yellow | 2024 | Distance médiane (miles) | 1,800 | 1,800 | 0,000 |
| Yellow | 2024 | Montant total médian ($) | 21,360 | 21,360 | 0,000 |
| Yellow | 2024 | Part des courses Flex Fare (%) | 10,867 | 10,848 | -0,019 |
| Yellow | 2024 | Part des tarifs négatifs (%) | 1,610 | 1,611 | 0,001 |
| Yellow | 2024 | Part des départs à 18 h (%) | 7,187 | 7,168 | -0,019 |
| Yellow | 2025 | Distance médiane (miles) | 1,890 | 1,890 | 0,000 |
| Yellow | 2025 | Montant total médian ($) | 21,420 | 21,420 | 0,000 |
| Yellow | 2025 | Part des courses Flex Fare (%) | 26,050 | 26,083 | 0,033 |
| Yellow | 2025 | Part des tarifs négatifs (%) | 7,084 | 7,092 | 0,009 |
| Yellow | 2025 | Part des départs à 18 h (%) | 7,185 | 7,187 | 0,002 |
| HVFHV | 2024 | Distance médiane (miles) | 3,050 | 3,050 | 0,000 |
| HVFHV | 2024 | Tarif de base médian ($) | 20,150 | 20,160 | 0,010 |
| HVFHV | 2024 | Part des courses Uber (%) | 75,048 | 75,040 | -0,008 |
| HVFHV | 2024 | Part des arrivées hors de New York (%) | 4,215 | 4,208 | -0,007 |
| HVFHV | 2024 | Part des départs à 18 h (%) | 5,711 | 5,722 | 0,011 |
| HVFHV | 2025 | Distance médiane (miles) | 3,020 | 3,020 | 0,000 |
| HVFHV | 2025 | Tarif de base médian ($) | 19,990 | 20,010 | 0,020 |
| HVFHV | 2025 | Part des courses Uber (%) | 71,304 | 71,328 | 0,024 |
| HVFHV | 2025 | Part des arrivées hors de New York (%) | 4,616 | 4,622 | 0,006 |
| HVFHV | 2025 | Part des départs à 18 h (%) | 5,773 | 5,783 | 0,009 |
