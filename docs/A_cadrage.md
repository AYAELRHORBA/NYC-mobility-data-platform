# Partie A : cadrage (A1, A3, A4, A5)

Proposition à valider par le groupe.

## A1. Utilisateurs et décisions

Cas d'étude : une autorité métropolitaine de mobilité.

| Utilisateur | Décision à éclairer | Questions |
| --- | --- | --- |
| Régulateur des taxis et VTC | Comment suivre l'équilibre entre Yellow et HVFHV ? | Q1 |
| Planificateur des transports | Où et à quelles heures organiser l'offre (stations, zones de prise en charge) ? | Q2, Q3, Q4 |
| Responsable de la politique tarifaire et de congestion | Faut-il suivre ou ajuster les mesures après l'arrivée du péage CBD ? | Q5, Q6 |

Limite : les données décrivent les courses réalisées, pas les demandes non satisfaites.

## A3. Entités, clés et relations

```mermaid
erDiagram
    ZONE ||--o{ COURSE : "zone de départ"
    ZONE ||--o{ COURSE : "zone d'arrivée"
    OPERATEUR ||--o{ COURSE : effectue
    DATE ||--o{ COURSE : "jour de départ"
    COURSE {
        string course_id PK
        string operateur_id FK
        date date_id FK
        int zone_depart_id FK
        int zone_arrivee_id FK
    }
    ZONE {
        int zone_id PK
        string arrondissement
        string zone
    }
    OPERATEUR {
        string operateur_id PK
        string source
        string operateur_code
    }
    DATE {
        date date_id PK
        int annee
        boolean week_end
    }
```

- **Course** : les fichiers n'ont pas d'identifiant. `course_id` est construit avec le fichier et le numéro de ligne.
- **Clé métier** (détection des doublons, B3) : entreprise, heures de départ et d'arrivée, zones et distance. Elle n'est pas unique dans les données brutes, donc elle ne sert pas de clé primaire.
- **Zone** : `PULocationID` et `DOLocationID` référencent `LocationID` de la table des zones.
- **Limite** : `course_id` change si TLC republie un fichier avec un autre ordre de lignes.

## A4. Six questions et traçabilité

| N° | Question | Champs | Requête | Résultat attendu (hypothèse) |
| --- | --- | --- | --- | --- |
| Q1 | Comment le nombre de courses évolue-t-il, par service ? (croise Yellow et HVFHV) | source, date, poids | `q1_volume.sql` | Hausse des deux services, plus forte pour Yellow |
| Q2 | Quand la demande est-elle la plus forte, en semaine et le week-end ? | heure, week_end, poids | `q2_temps.sql` | Pointes en fin de journée ; nuits plus actives le week-end |
| Q3 | Quelles sont les 10 principales zones de départ de chaque service ? (croise) | zone_depart_id, zone, poids | `q3_zones.sql` | Yellow concentré à Manhattan et aux aéroports ; HVFHV plus dispersé |
| Q4 | Quels flux entre arrondissements dominent ? (croise) | arrondissements, poids | `q4_flux.sql` | Manhattan vers Manhattan domine chez Yellow |
| Q5 | Distance, durée et vitesse diffèrent-elles ? (croise) | distance, durée, indicateurs de fiabilité | `q5_trajets.sql` | Courses HVFHV plus longues en distance médiane |
| Q6 | Comment évolue le montant hors pourboire, et quelle part des courses paie le péage CBD ? (croise) | montant, distance, peage_cbd | `q6_montants.sql` | Péage CBD présent en 2025 sur une part notable des courses |

La colonne « attendu » contient des hypothèses. Les résultats mesurés sont dans `E5_resultats.md`.
La hausse attendue en Q1 est déjà visible dans les effectifs complets de l'audit.

## A5. Les trois axes d'intégration

- **Données (hétérogénéité)** : elle est schématique et sémantique, car Yellow et HVFHV nomment différemment les mêmes informations et le montant total n'existe que dans Yellow (B1).
- **Temps** : le traitement est en batch, car TLC publie les fichiers par mois avec un délai et les trois décisions de A1 ne demandent pas de temps réel.
- **Architecture** : l'intégration est matérialisée dans DuckDB, car les mêmes 12,5 millions de courses sont interrogées plusieurs fois et les résultats doivent être reproductibles ; la virtualisation recalculerait l'harmonisation à chaque requête.

Limite : une base matérialisée doit être reconstruite à chaque nouveau mois.
