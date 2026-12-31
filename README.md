# NYC Mobility Data Platform

Pipeline qui réunit les courses **Yellow Taxi** et **HVFHV** de New York dans une seule base propre, mesure la qualité des données et répond à six questions de mobilité.

Projet du module *Data Spaces, Data Integration & Semantic Interoperability*, Master Intelligence Artificielle et Sciences de Données, FSTT, 2026-2027.

## Statut

En cours. Les étapes ci-dessous sont cochées quand le code est exécuté et relu.

- [x] Téléchargement des données
- [x] Audit des données complètes
- [x] Échantillon reproductible
- [x] Nettoyage de Yellow et de HVFHV
- [x] Harmonisation dans une table commune
- [x] Modèle final en étoile et six requêtes
- [ ] Détection d'anomalies et évaluation
- [ ] Deux exécutions identiques sur une machine neuve

## Parcours des données

Téléchargement → audit → échantillon → nettoyage → table commune → modèle final → analyses et IA

## Équipe

| Rôle | Nom | Partie |
| --- | --- | --- |
| Membre 1 | À compléter | Dépôt, téléchargement, audit, échantillon, nettoyage, qualité |
| Membre 2 | À compléter | Mapping, harmonisation, modèle final, analyses |
| Membre 3 | À compléter | Architecture, IA, lignage, tests, vie privée |

## Sources

| Source | Lien |
| --- | --- |
| Courses Yellow et HVFHV, table des zones, dictionnaires | [NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page) |

Période : mai 2024 et mai 2025. Liste des fichiers : `config/sources.yml`. Versions et dates de téléchargement : `config/manifest.json`.

## Installation et exécution
Prérequis : Windows et Python 3.11.9. Lancer les commandes depuis la racine du projet, dans l'ordre (terminal CMD).

À compléter : chaque membre ajoute ici la commande de son étape, dans l'ordre d'exécution.
1. python --version
   py -3.11 -m venv .venv
   .venv\Scripts\activate
    python -m pip install -r requirements.txt

2. `python -m venv .venv`
3. `.venv\Scripts\python -m pip install -r requirements.txt`
4. `.venv\Scripts\python src\mobility\ingest.py` (downloads about 1.2 GB)
5. `.venv\Scripts\python src\mobility\audit_schemas.py` (compare les schémas, question B1)
6. `.venv\Scripts\python src\mobility\audit_manquants.py` (valeurs manquantes, question B2)
7. `.venv\Scripts\python src\mobility\audit_doublons.py` (doublons, question B3)
8. `.venv\Scripts\python src\mobility\audit_aberrations.py` (courses aberrantes, question B4)
9. `.venv\Scripts\python src\mobility\audit_zones.py` (zones inconnues, question B5)
10. `.venv\Scripts\python src\mobility\audit_dates.py` (dates et heures, question B6)
11. `.venv\Scripts\python src\mobility\echantillon.py` (échantillon stratifié)
12. `.venv\Scripts\python src\mobility\nettoyage.py` (nettoyage, questions C4 et C6)
13. `.venv\Scripts\dbt build --project-dir dbt --profiles-dir dbt` (table commune, modèle en étoile et tests)
14. `.venv\Scripts\python -m pytest tests` (mapping et effectifs)
15. `.venv\Scripts\python src\mobility\questions.py` (six questions, résultats dans docs/E5_resultats.md)
15. `.venv\Scripts\python src\mobility\questions.py` (six questions, résultats dans docs/E5_resultats.md)
16. `.venv\Scripts\python src\mobility\qualite.py` (qualité avant et après, question E4)
17. `.venv\Scripts\python src\mobility\impact.py` (impact des problèmes, question B8)


## Organisation

| Dossier | Contenu |
| --- | --- |
| `config/` | Sources, règles de nettoyage, échantillon, mapping |
| `contracts/` | Colonnes attendues dans chaque fichier |
| `src/mobility/` | Scripts Python |
| `sql/` | Requêtes d'audit et six questions |
| `dbt/` | Tables Silver et Gold |
| `annotations/` | Cas annotés pour l'IA |
| `notebooks/` | Analyses, nettoyées avant envoi |
| `app/` | Dashboard, en option |
| `tests/` | Tests |
| `docs/` | Décisions, journal, usage de l'IA |
| `data/` | Données locales, ignorées par Git |

## Règles d'équipe

1. Aucun fichier de données dans Git.
2. Chacun travaille sur sa branche, puis ouvre une pull request relue par un autre membre.
3. Chaque chiffre du rapport vient d'un script du dépôt.
4. Chaque usage d'IA générative est noté dans `docs/usage_ia.md`.
