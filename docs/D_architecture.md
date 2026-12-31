# Partie D : architecture

Proposition à valider par le groupe. Les mesures citées « D_mesures » viennent de `docs/D_mesures.md`.

## D1. Approche retenue et alternatives

Nous retenons une approche **ELT matérialisée** dans DuckDB : les fichiers bruts sont chargés sans modification (Bronze), puis transformés par des requêtes SQL (Silver, Gold).

| Approche | Principe | Avantages | Inconvénients pour ce cas | Choix |
| --- | --- | --- | --- | --- |
| ELT matérialisé (DuckDB, dbt) | Charger le brut, transformer, stocker le résultat | Brut conservé, règles rejouables, aucun serveur | Reconstruction à chaque nouveau mois, une seule machine | Retenu |
| ETL vers un entrepôt serveur | Transformer avant de charger | Accès concurrent, droits d'accès | Serveur à administrer ; le brut écarté ne peut plus être audité dans l'entrepôt | Écarté |
| Lakehouse (Delta Lake, Iceberg) | Tables transactionnelles sur fichiers | Historique des versions, gros volumes | Composants en plus, sans besoin mesuré pour deux mois de données | Écarté |
| Virtualisation | Vues calculées à chaque requête | Pas de copie, toujours à jour avec les sources | Harmonisation recalculée à chaque requête | Alternative principale, mesurée puis écartée |

Justification : les fichiers ne changent qu'à chaque publication, et les six questions relisent les mêmes courses. La comparaison chiffrée avec la virtualisation est dans D_mesures, section 1.

Limite : le test ne virtualise que la table de faits. Le nettoyage reste matérialisé, donc le coût réel d'une virtualisation complète serait plus élevé.

Sur les six requêtes (médiane de 3 exécutions), la version matérialisée prend 2,33 s au total, contre 5,20 s pour la version virtualisée, avec des résultats identiques. En contrepartie, la base DuckDB occupe 1 711 Mo et la construction de `fact_courses` a pris environ 24 s. Le gain de temps ne compense donc cette construction qu'après au moins 9 passages des six requêtes.

## D2. Batch, streaming ou hybride

Nous retenons le **batch mensuel**.

- Fréquence de la source : TLC publie les données chaque mois, en général avec deux mois de délai ([page officielle](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page)). Un traitement en continu n'aurait aucune donnée plus récente à lire.
- Besoins : les trois décisions de A1 relèvent de la planification et de la politique tarifaire. Elles ne demandent pas de réponse en temps réel.
- Coût : DuckDB et dbt sont gratuits et tournent sur un ordinateur portable. La construction dbt a pris 32 s sur la machine de test, hors téléchargement, audit, échantillon et nettoyage.
- Latence acceptable : quelques heures de traitement resteraient négligeables face au délai de publication.

## D3. Flux complet

```mermaid
flowchart LR
    S[TLC : Parquet et CSV] --> I[ingest.py : format et SHA-256]
    I --> B[(Bronze : fichiers bruts)]
    B --> A[Audit B1 à B6, données complètes]
    B --> E[echantillon.py : graine 42]
    E --> N[nettoyage.py : règles R01 à R10]
    N --> R[(Rejets avec motif)]
    N --> P[(Silver : Parquet propres)]
    P --> H[dbt : harmonisation]
    H --> G[(Gold : étoile DuckDB)]
    G --> T[Tests dbt et pytest]
    G --> Q[Six requêtes]
    G --> M[Détection d'anomalies, prévue]
```

| Étape | Rôle | Contrôle |
| --- | --- | --- |
| Ingestion | Télécharger sans modifier | Format, colonnes clés, empreinte dans `config/manifest.json` |
| Audit | Mesurer les problèmes | Scripts versionnés |
| Échantillon | Réduire le volume de 50 111 409 courses | Effectifs et empreintes dans `config/echantillon.json` |
| Nettoyage | Rejeter ou signaler | Lignes gardées + rejets = échantillon |
| Harmonisation et étoile | Intégrer Yellow et HVFHV (12 458 771 courses) | 18 tests dbt |
| Mise à disposition | Répondre aux questions | `docs/E5_resultats.md` |

## D4. Grille de compromis

| Critère | Choix retenu | Virtualisation |
| --- | --- | --- |
| Coût | Outils gratuits ; stockage des couches (D_mesures, section 2) | Outils gratuits ; moins de stockage |
| Complexité | Un ordre d'exécution à respecter | Moins d'étapes à lancer, requêtes plus lourdes |
| Performance | Résultats déjà calculés (D_mesures, section 1) | Recalcul à chaque requête (D_mesures, section 1) |
| Évolutivité | Limitée à une machine ; tout est reconstruit à chaque mois | Limitée à une machine ; le temps de requête augmente avec le volume |
| Fraîcheur | Celle de la dernière exécution | Celle des fichiers Silver |
| Maintenabilité | SQL dbt, tests et règles versionnés | Mêmes règles, erreurs découvertes à la requête |

## D5. Gouvernance et lignage

### Métadonnées, catalogue, vocabulaire

| Besoin | Support dans le dépôt |
| --- | --- |
| Métadonnées des sources (URL, date, taille, empreinte, colonnes) | `config/manifest.json`, `docs/colonnes.md` |
| Catalogue des tables et tests | `dbt/models/schema.yml` |
| Vocabulaire commun et formules | `config/mapping.yml` |
| Règles de qualité | `config/regles.yml`, `docs/C4_regles.md` |

### Responsabilités

| Donnée | Responsable |
| --- | --- |
| Fichiers sources | TLC (éditeur) |
| Bronze, audit, échantillon, nettoyage | Membre 1 |
| Harmonisation, Gold, analyses | Membre 2 |
| Gouvernance, lignage, vie privée | Membre 3 |

### Retrouver l'origine d'une valeur

Chaque course de `gold.fact_courses` porte `source_fichier` et `source_ligne`. Exemple avec `montant_hors_pourboire` d'une course HVFHV :

1. Gold : la valeur, identifiée par `course_id`.
2. dbt `stg_hvfhv` : somme de `base_passenger_fare`, `tolls`, `bcf`, `sales_tax`, `congestion_surcharge`, `airport_fee` et `cbd_congestion_fee`.
3. Silver : ligne conservée par les règles de nettoyage, valeurs d'origine inchangées.
4. Bronze : ligne `source_ligne` du fichier `source_fichier`.

La course retenue, ses sept valeurs brutes et le contrôle de la somme sont dans D_mesures, section 3.

Limites : le nettoyage est un script Python, il n'apparaît donc pas dans le graphe de lignage de dbt. `course_id` change si TLC republie un fichier avec un autre ordre de lignes.
