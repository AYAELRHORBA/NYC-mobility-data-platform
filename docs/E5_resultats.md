# E5. Résultats des six questions

Fichier créé par `src/mobility/questions.py`. Ne pas le modifier à la main.

Volumes estimés avec `sum(poids)`.

## Q1. Comment le nombre de courses évolue-t-il entre mai 2024 et mai 2025, par service ?

Requête : `sql/questions/q1_volume.sql`

| source | annee | courses_estimees | part_du_marche_pct | evolution_pct |
| --- | --- | --- | --- | --- |
| HVFHV | 2024 | 20701175 | 84.91 |  |
| HVFHV | 2025 | 21086975 | 82.34 | 1.86 |
| Yellow | 2024 | 3679632 | 15.09 |  |
| Yellow | 2025 | 4522650 | 17.66 | 22.91 |

## Q2. Quand la demande est-elle la plus forte, en semaine et le week-end ?

Requête : `sql/questions/q2_temps.sql`

| source | annee | type_jour | heure | courses_par_jour |
| --- | --- | --- | --- | --- |
| HVFHV | 2024 | Semaine | 0 | 19322 |
| HVFHV | 2024 | Semaine | 1 | 11985 |
| HVFHV | 2024 | Semaine | 2 | 7720 |
| HVFHV | 2024 | Semaine | 3 | 6321 |
| HVFHV | 2024 | Semaine | 4 | 8454 |
| HVFHV | 2024 | Semaine | 5 | 12312 |
| HVFHV | 2024 | Semaine | 6 | 20775 |
| HVFHV | 2024 | Semaine | 7 | 33056 |
| HVFHV | 2024 | Semaine | 8 | 39232 |
| HVFHV | 2024 | Semaine | 9 | 33406 |
| HVFHV | 2024 | Semaine | 10 | 28340 |
| HVFHV | 2024 | Semaine | 11 | 26415 |
| HVFHV | 2024 | Semaine | 12 | 26915 |
| HVFHV | 2024 | Semaine | 13 | 28145 |
| HVFHV | 2024 | Semaine | 14 | 32114 |
| HVFHV | 2024 | Semaine | 15 | 32620 |
| HVFHV | 2024 | Semaine | 16 | 32863 |
| HVFHV | 2024 | Semaine | 17 | 36410 |
| HVFHV | 2024 | Semaine | 18 | 37676 |
| HVFHV | 2024 | Semaine | 19 | 35583 |
| HVFHV | 2024 | Semaine | 20 | 34370 |
| HVFHV | 2024 | Semaine | 21 | 35882 |
| HVFHV | 2024 | Semaine | 22 | 35709 |
| HVFHV | 2024 | Semaine | 23 | 31698 |
| HVFHV | 2024 | Week-end | 0 | 39243 |
| HVFHV | 2024 | Week-end | 1 | 30855 |
| HVFHV | 2024 | Week-end | 2 | 23837 |
| HVFHV | 2024 | Week-end | 3 | 18063 |
| HVFHV | 2024 | Week-end | 4 | 14462 |
| HVFHV | 2024 | Week-end | 5 | 12102 |
| HVFHV | 2024 | Week-end | 6 | 14198 |
| HVFHV | 2024 | Week-end | 7 | 17027 |
| HVFHV | 2024 | Week-end | 8 | 20783 |
| HVFHV | 2024 | Week-end | 9 | 26083 |
| HVFHV | 2024 | Week-end | 10 | 29931 |
| HVFHV | 2024 | Week-end | 11 | 31513 |
| HVFHV | 2024 | Week-end | 12 | 33419 |
| HVFHV | 2024 | Week-end | 13 | 33918 |
| HVFHV | 2024 | Week-end | 14 | 35533 |
| HVFHV | 2024 | Week-end | 15 | 36613 |
| HVFHV | 2024 | Week-end | 16 | 36559 |
| HVFHV | 2024 | Week-end | 17 | 38086 |
| HVFHV | 2024 | Week-end | 18 | 39754 |
| HVFHV | 2024 | Week-end | 19 | 39841 |
| HVFHV | 2024 | Week-end | 20 | 38605 |
| HVFHV | 2024 | Week-end | 21 | 39049 |
| HVFHV | 2024 | Week-end | 22 | 39849 |
| HVFHV | 2024 | Week-end | 23 | 37270 |
| HVFHV | 2025 | Semaine | 0 | 19515 |
| HVFHV | 2025 | Semaine | 1 | 12150 |
| HVFHV | 2025 | Semaine | 2 | 7844 |
| HVFHV | 2025 | Semaine | 3 | 6477 |
| HVFHV | 2025 | Semaine | 4 | 8551 |
| HVFHV | 2025 | Semaine | 5 | 12482 |
| HVFHV | 2025 | Semaine | 6 | 20887 |
| HVFHV | 2025 | Semaine | 7 | 32041 |
| HVFHV | 2025 | Semaine | 8 | 39815 |
| HVFHV | 2025 | Semaine | 9 | 35257 |
| HVFHV | 2025 | Semaine | 10 | 29985 |
| HVFHV | 2025 | Semaine | 11 | 28070 |
| HVFHV | 2025 | Semaine | 12 | 28841 |
| HVFHV | 2025 | Semaine | 13 | 29773 |
| HVFHV | 2025 | Semaine | 14 | 33072 |
| HVFHV | 2025 | Semaine | 15 | 33454 |
| HVFHV | 2025 | Semaine | 16 | 34459 |
| HVFHV | 2025 | Semaine | 17 | 38400 |
| HVFHV | 2025 | Semaine | 18 | 39237 |
| HVFHV | 2025 | Semaine | 19 | 37134 |
| HVFHV | 2025 | Semaine | 20 | 35400 |
| HVFHV | 2025 | Semaine | 21 | 35298 |
| HVFHV | 2025 | Semaine | 22 | 35088 |
| HVFHV | 2025 | Semaine | 23 | 30954 |
| HVFHV | 2025 | Week-end | 0 | 38214 |
| HVFHV | 2025 | Week-end | 1 | 30578 |
| HVFHV | 2025 | Week-end | 2 | 23484 |
| HVFHV | 2025 | Week-end | 3 | 17958 |
| HVFHV | 2025 | Week-end | 4 | 14652 |
| HVFHV | 2025 | Week-end | 5 | 12615 |
| HVFHV | 2025 | Week-end | 6 | 14476 |
| HVFHV | 2025 | Week-end | 7 | 17308 |
| HVFHV | 2025 | Week-end | 8 | 20989 |
| HVFHV | 2025 | Week-end | 9 | 26113 |
| HVFHV | 2025 | Week-end | 10 | 29479 |
| HVFHV | 2025 | Week-end | 11 | 31198 |
| HVFHV | 2025 | Week-end | 12 | 32195 |
| HVFHV | 2025 | Week-end | 13 | 32962 |
| HVFHV | 2025 | Week-end | 14 | 34313 |
| HVFHV | 2025 | Week-end | 15 | 35657 |
| HVFHV | 2025 | Week-end | 16 | 36149 |
| HVFHV | 2025 | Week-end | 17 | 38144 |
| HVFHV | 2025 | Week-end | 18 | 39572 |
| HVFHV | 2025 | Week-end | 19 | 39307 |
| HVFHV | 2025 | Week-end | 20 | 38413 |
| HVFHV | 2025 | Week-end | 21 | 38211 |
| HVFHV | 2025 | Week-end | 22 | 39302 |
| HVFHV | 2025 | Week-end | 23 | 38151 |
| Yellow | 2024 | Semaine | 0 | 2332 |
| Yellow | 2024 | Semaine | 1 | 1115 |
| Yellow | 2024 | Semaine | 2 | 592 |
| Yellow | 2024 | Semaine | 3 | 389 |
| Yellow | 2024 | Semaine | 4 | 425 |
| Yellow | 2024 | Semaine | 5 | 796 |
| Yellow | 2024 | Semaine | 6 | 1983 |
| Yellow | 2024 | Semaine | 7 | 4224 |
| Yellow | 2024 | Semaine | 8 | 5504 |
| Yellow | 2024 | Semaine | 9 | 5547 |
| Yellow | 2024 | Semaine | 10 | 5495 |
| Yellow | 2024 | Semaine | 11 | 5723 |
| Yellow | 2024 | Semaine | 12 | 6140 |
| Yellow | 2024 | Semaine | 13 | 6406 |
| Yellow | 2024 | Semaine | 14 | 7212 |
| Yellow | 2024 | Semaine | 15 | 7377 |
| Yellow | 2024 | Semaine | 16 | 7394 |
| Yellow | 2024 | Semaine | 17 | 8435 |
| Yellow | 2024 | Semaine | 18 | 8936 |
| Yellow | 2024 | Semaine | 19 | 7601 |
| Yellow | 2024 | Semaine | 20 | 6794 |
| Yellow | 2024 | Semaine | 21 | 7514 |
| Yellow | 2024 | Semaine | 22 | 7082 |
| Yellow | 2024 | Semaine | 23 | 5210 |
| Yellow | 2024 | Week-end | 0 | 5939 |
| Yellow | 2024 | Week-end | 1 | 4441 |
| Yellow | 2024 | Week-end | 2 | 3098 |
| Yellow | 2024 | Week-end | 3 | 1978 |
| Yellow | 2024 | Week-end | 4 | 1246 |
| Yellow | 2024 | Week-end | 5 | 615 |
| Yellow | 2024 | Week-end | 6 | 997 |
| Yellow | 2024 | Week-end | 7 | 1521 |
| Yellow | 2024 | Week-end | 8 | 2366 |
| Yellow | 2024 | Week-end | 9 | 3649 |
| Yellow | 2024 | Week-end | 10 | 4808 |
| Yellow | 2024 | Week-end | 11 | 5748 |
| Yellow | 2024 | Week-end | 12 | 6634 |
| Yellow | 2024 | Week-end | 13 | 6941 |
| Yellow | 2024 | Week-end | 14 | 7136 |
| Yellow | 2024 | Week-end | 15 | 7124 |
| Yellow | 2024 | Week-end | 16 | 7079 |
| Yellow | 2024 | Week-end | 17 | 7256 |
| Yellow | 2024 | Week-end | 18 | 7295 |
| Yellow | 2024 | Week-end | 19 | 6843 |
| Yellow | 2024 | Week-end | 20 | 5568 |
| Yellow | 2024 | Week-end | 21 | 5491 |
| Yellow | 2024 | Week-end | 22 | 5600 |
| Yellow | 2024 | Week-end | 23 | 4931 |
| Yellow | 2025 | Semaine | 0 | 3302 |
| Yellow | 2025 | Semaine | 1 | 1648 |
| Yellow | 2025 | Semaine | 2 | 878 |
| Yellow | 2025 | Semaine | 3 | 589 |
| Yellow | 2025 | Semaine | 4 | 670 |
| Yellow | 2025 | Semaine | 5 | 1167 |
| Yellow | 2025 | Semaine | 6 | 2561 |
| Yellow | 2025 | Semaine | 7 | 5029 |
| Yellow | 2025 | Semaine | 8 | 6560 |
| Yellow | 2025 | Semaine | 9 | 6505 |
| Yellow | 2025 | Semaine | 10 | 6330 |
| Yellow | 2025 | Semaine | 11 | 6512 |
| Yellow | 2025 | Semaine | 12 | 7049 |
| Yellow | 2025 | Semaine | 13 | 7446 |
| Yellow | 2025 | Semaine | 14 | 8259 |
| Yellow | 2025 | Semaine | 15 | 8773 |
| Yellow | 2025 | Semaine | 16 | 9105 |
| Yellow | 2025 | Semaine | 17 | 10495 |
| Yellow | 2025 | Semaine | 18 | 11092 |
| Yellow | 2025 | Semaine | 19 | 9389 |
| Yellow | 2025 | Semaine | 20 | 8600 |
| Yellow | 2025 | Semaine | 21 | 8993 |
| Yellow | 2025 | Semaine | 22 | 8658 |
| Yellow | 2025 | Semaine | 23 | 6761 |
| Yellow | 2025 | Week-end | 0 | 8182 |
| Yellow | 2025 | Week-end | 1 | 6524 |
| Yellow | 2025 | Week-end | 2 | 4620 |
| Yellow | 2025 | Week-end | 3 | 2998 |
| Yellow | 2025 | Week-end | 4 | 1942 |
| Yellow | 2025 | Week-end | 5 | 1112 |
| Yellow | 2025 | Week-end | 6 | 1486 |
| Yellow | 2025 | Week-end | 7 | 1980 |
| Yellow | 2025 | Week-end | 8 | 2973 |
| Yellow | 2025 | Week-end | 9 | 4421 |
| Yellow | 2025 | Week-end | 10 | 5776 |
| Yellow | 2025 | Week-end | 11 | 6657 |
| Yellow | 2025 | Week-end | 12 | 7384 |
| Yellow | 2025 | Week-end | 13 | 7754 |
| Yellow | 2025 | Week-end | 14 | 7924 |
| Yellow | 2025 | Week-end | 15 | 8120 |
| Yellow | 2025 | Week-end | 16 | 8450 |
| Yellow | 2025 | Week-end | 17 | 8967 |
| Yellow | 2025 | Week-end | 18 | 9010 |
| Yellow | 2025 | Week-end | 19 | 8281 |
| Yellow | 2025 | Week-end | 20 | 7371 |
| Yellow | 2025 | Week-end | 21 | 7284 |
| Yellow | 2025 | Week-end | 22 | 7969 |
| Yellow | 2025 | Week-end | 23 | 7529 |

## Q3. Quelles sont les 10 principales zones de départ de chaque service ?

Requête : `sql/questions/q3_zones.sql`

| source | annee | rang | arrondissement | zone | courses_estimees | part_pct |
| --- | --- | --- | --- | --- | --- | --- |
| HVFHV | 2024 | 1 | Queens | LaGuardia Airport | 435155 | 2.1 |
| HVFHV | 2024 | 2 | Queens | JFK Airport | 395450 | 1.91 |
| HVFHV | 2024 | 3 | Manhattan | East Village | 267080 | 1.29 |
| HVFHV | 2024 | 4 | Brooklyn | Crown Heights North | 266135 | 1.29 |
| HVFHV | 2024 | 5 | Manhattan | Times Sq/Theatre District | 256735 | 1.24 |
| HVFHV | 2024 | 6 | Manhattan | Midtown Center | 245945 | 1.19 |
| HVFHV | 2024 | 7 | Manhattan | TriBeCa/Civic Center | 241035 | 1.16 |
| HVFHV | 2024 | 8 | Manhattan | East Chelsea | 239590 | 1.16 |
| HVFHV | 2024 | 9 | Manhattan | West Chelsea/Hudson Yards | 238100 | 1.15 |
| HVFHV | 2024 | 10 | Brooklyn | East New York | 220460 | 1.06 |
| HVFHV | 2025 | 1 | Queens | LaGuardia Airport | 466910 | 2.21 |
| HVFHV | 2025 | 2 | Queens | JFK Airport | 373240 | 1.77 |
| HVFHV | 2025 | 3 | Brooklyn | Crown Heights North | 266115 | 1.26 |
| HVFHV | 2025 | 4 | Manhattan | East Village | 247985 | 1.18 |
| HVFHV | 2025 | 5 | Manhattan | Times Sq/Theatre District | 245905 | 1.17 |
| HVFHV | 2025 | 6 | Manhattan | Midtown Center | 240985 | 1.14 |
| HVFHV | 2025 | 7 | Brooklyn | Bushwick South | 233635 | 1.11 |
| HVFHV | 2025 | 8 | Manhattan | TriBeCa/Civic Center | 230900 | 1.09 |
| HVFHV | 2025 | 9 | Brooklyn | East New York | 229625 | 1.09 |
| HVFHV | 2025 | 10 | Brooklyn | Williamsburg (North Side) | 218090 | 1.03 |
| Yellow | 2024 | 1 | Manhattan | Upper East Side South | 181060 | 4.92 |
| Yellow | 2024 | 2 | Manhattan | Midtown Center | 173056 | 4.7 |
| Yellow | 2024 | 3 | Manhattan | Upper East Side North | 166840 | 4.53 |
| Yellow | 2024 | 4 | Queens | JFK Airport | 162526 | 4.42 |
| Yellow | 2024 | 5 | Queens | LaGuardia Airport | 125790 | 3.42 |
| Yellow | 2024 | 6 | Manhattan | Lincoln Square East | 123904 | 3.37 |
| Yellow | 2024 | 7 | Manhattan | Midtown East | 123868 | 3.37 |
| Yellow | 2024 | 8 | Manhattan | Times Sq/Theatre District | 120278 | 3.27 |
| Yellow | 2024 | 9 | Manhattan | Penn Station/Madison Sq West | 113242 | 3.08 |
| Yellow | 2024 | 10 | Manhattan | Midtown North | 106128 | 2.88 |
| Yellow | 2025 | 1 | Manhattan | Upper East Side South | 204954 | 4.53 |
| Yellow | 2025 | 2 | Queens | JFK Airport | 182924 | 4.04 |
| Yellow | 2025 | 3 | Manhattan | Midtown Center | 182316 | 4.03 |
| Yellow | 2025 | 4 | Manhattan | Upper East Side North | 180482 | 3.99 |
| Yellow | 2025 | 5 | Manhattan | Lincoln Square East | 135680 | 3.0 |
| Yellow | 2025 | 6 | Manhattan | Times Sq/Theatre District | 133660 | 2.96 |
| Yellow | 2025 | 7 | Manhattan | Midtown East | 130298 | 2.88 |
| Yellow | 2025 | 8 | Manhattan | Penn Station/Madison Sq West | 127870 | 2.83 |
| Yellow | 2025 | 9 | Queens | LaGuardia Airport | 123444 | 2.73 |
| Yellow | 2025 | 10 | Manhattan | Union Sq | 118476 | 2.62 |

## Q4. Quels flux entre arrondissements dominent ?

Requête : `sql/questions/q4_flux.sql`

| source | annee | depart | arrivee | courses_estimees | part_pct |
| --- | --- | --- | --- | --- | --- |
| HVFHV | 2024 | Manhattan | Manhattan | 5583220 | 26.97 |
| HVFHV | 2024 | Brooklyn | Brooklyn | 4077465 | 19.7 |
| HVFHV | 2024 | Queens | Queens | 2764830 | 13.36 |
| HVFHV | 2024 | Bronx | Bronx | 1841385 | 8.9 |
| HVFHV | 2024 | Manhattan | Queens | 824435 | 3.98 |
| HVFHV | 2024 | Manhattan | Brooklyn | 721160 | 3.48 |
| HVFHV | 2024 | Queens | Manhattan | 658430 | 3.18 |
| HVFHV | 2024 | Brooklyn | Manhattan | 624495 | 3.02 |
| HVFHV | 2025 | Manhattan | Manhattan | 5192465 | 24.62 |
| HVFHV | 2025 | Brooklyn | Brooklyn | 4287030 | 20.33 |
| HVFHV | 2025 | Queens | Queens | 2992005 | 14.19 |
| HVFHV | 2025 | Bronx | Bronx | 1963015 | 9.31 |
| HVFHV | 2025 | Manhattan | Queens | 859980 | 4.08 |
| HVFHV | 2025 | Manhattan | Brooklyn | 724915 | 3.44 |
| HVFHV | 2025 | Queens | Manhattan | 674710 | 3.2 |
| HVFHV | 2025 | Brooklyn | Manhattan | 627935 | 2.98 |
| Yellow | 2024 | Manhattan | Manhattan | 3058140 | 83.11 |
| Yellow | 2024 | Queens | Manhattan | 196010 | 5.33 |
| Yellow | 2024 | Manhattan | Queens | 102554 | 2.79 |
| Yellow | 2024 | Queens | Queens | 77200 | 2.1 |
| Yellow | 2024 | Manhattan | Brooklyn | 65348 | 1.78 |
| Yellow | 2024 | Queens | Brooklyn | 48250 | 1.31 |
| Yellow | 2024 | Brooklyn | Brooklyn | 28532 | 0.78 |
| Yellow | 2024 | Brooklyn | Manhattan | 17282 | 0.47 |
| Yellow | 2025 | Manhattan | Manhattan | 3608664 | 79.79 |
| Yellow | 2025 | Queens | Manhattan | 220560 | 4.88 |
| Yellow | 2025 | Queens | Queens | 128604 | 2.84 |
| Yellow | 2025 | Manhattan | Queens | 112572 | 2.49 |
| Yellow | 2025 | Brooklyn | Brooklyn | 104080 | 2.3 |
| Yellow | 2025 | Manhattan | Brooklyn | 92824 | 2.05 |
| Yellow | 2025 | Queens | Brooklyn | 66152 | 1.46 |
| Yellow | 2025 | Brooklyn | Manhattan | 50696 | 1.12 |

## Q5. Distance, durée et vitesse diffèrent-elles entre les services et les années ?

Requête : `sql/questions/q5_trajets.sql`

| source | annee | distance_mediane_miles | duree_mediane_min | vitesse_mediane_mph |
| --- | --- | --- | --- | --- |
| HVFHV | 2024 | 3.05 | 16.87 | 11.26 |
| HVFHV | 2025 | 3.02 | 16.62 | 11.27 |
| Yellow | 2024 | 1.81 | 13.35 | 9.15 |
| Yellow | 2025 | 1.95 | 14.12 | 9.4 |

## Q6. Comment le montant payé (hors pourboire) évolue-t-il, et quelle part des courses paie le péage CBD ?

Requête : `sql/questions/q6_montants.sql`

| source | annee | montant_median_usd | usd_par_mile_median | courses_avec_peage_cbd_pct |
| --- | --- | --- | --- | --- |
| HVFHV | 2024 | 23.81 | 7.43 |  |
| HVFHV | 2025 | 23.98 | 7.59 | 34.37 |
| Yellow | 2024 | 18.9 | 10.19 |  |
| Yellow | 2025 | 19.35 | 9.87 | 72.58 |
