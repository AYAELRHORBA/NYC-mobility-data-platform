"""Compare l'architecture matérialisée à une virtualisation (D1, D4, G1) et trace une valeur (D5).

Commande, depuis la racine du dépôt (après dbt build) :
    python src/mobility/mesures_architecture.py

Résultat : docs/D_mesures.md

Virtualisation testée : la table de faits devient une vue, recalculée à chaque requête
à partir des fichiers Silver. Le nettoyage, lui, reste matérialisé : le coût mesuré
est donc un minimum pour la virtualisation.
"""

import re
import statistics
import sys
import time
from pathlib import Path

import duckdb

RACINE = Path(__file__).resolve().parents[2]
REPETITIONS = 3


def chronometrer(con, sql):
    durees = []
    for _ in range(REPETITIONS):
        debut = time.perf_counter()
        lignes = con.execute(sql).fetchall()
        durees.append(time.perf_counter() - debut)
    return statistics.median(durees), lignes


def taille_mo(*chemins):
    return sum(c.stat().st_size for c in chemins) / 1e6


def main():
    base = RACINE / "data/nyc.duckdb"
    if not base.exists():
        sys.exit("ERREUR : data/nyc.duckdb introuvable. Lancer d'abord dbt build.")

    # La vue reprend exactement le SQL du modèle dbt de la table de faits.
    modele = (RACINE / "dbt/models/gold/fact_courses.sql").read_text(encoding="utf-8")
    virtuel = re.sub(r"\{\{\s*ref\('courses'\)\s*\}\}", "silver.courses", modele)
    virtuel = re.sub(r"\{\{\s*ref\('dim_zone'\)\s*\}\}", "gold.dim_zone", virtuel)

    con = duckdb.connect(str(base), read_only=True)
    con.execute(f"CREATE TEMP VIEW fait_virtuel AS {virtuel}")

    mesures = []
    for chemin in sorted((RACINE / "sql/questions").glob("q*.sql")):
        sql = chemin.read_text(encoding="utf-8").strip().rstrip(";")
        print(f"{chemin.name} ...", flush=True)
        t_mat, r_mat = chronometrer(con, sql)
        t_virt, r_virt = chronometrer(con, sql.replace("gold.fact_courses", "fait_virtuel"))
        identiques = sorted(map(str, r_mat)) == sorted(map(str, r_virt))
        mesures.append((chemin.stem, t_mat, t_virt, identiques))

    # D5 : une course HVFHV choisie de façon fixe, retrouvée dans le fichier brut.
    colonnes_brutes = ["base_passenger_fare", "tolls", "bcf", "sales_tax",
                       "congestion_surcharge", "airport_fee", "cbd_congestion_fee"]
    cid, fichier, ligne, montant = con.execute("""
        SELECT course_id, source_fichier, source_ligne, montant_hors_pourboire
        FROM gold.fact_courses
        WHERE source = 'HVFHV' AND montant_fiable AND peage_cbd > 0
        ORDER BY course_id LIMIT 1""").fetchone()
    brut = next((RACINE / "data/bronze").rglob(fichier)).as_posix()
    valeurs = con.execute(
        f"SELECT {', '.join(colonnes_brutes)} FROM read_parquet(?, file_row_number = true) "
        "WHERE file_row_number = ?", [brut, ligne]).fetchone()
    con.close()
    somme = sum(v or 0 for v in valeurs)

    silver = list((RACINE / "data/silver").glob("*_propre.parquet"))
    bronze = list((RACINE / "data/bronze").rglob("*.parquet"))

    t = ["# Mesures pour l'architecture (D1, D4, D5, G1)", "",
         "Fichier créé par `src/mobility/mesures_architecture.py`. Ne pas le modifier à la main.", "",
         "## 1. Temps des six requêtes", "",
         f"Médiane de {REPETITIONS} exécutions, en secondes.", "",
         "| Requête | Matérialisée | Virtualisée | Rapport | Mêmes résultats |",
         "| --- | --- | --- | --- | --- |"]
    for nom, m, v, ok in mesures:
        t.append(f"| {nom} | {m:.2f} | {v:.2f} | x{v / m:.1f} | {'oui' if ok else 'NON'} |")
    tm, tv = sum(x[1] for x in mesures), sum(x[2] for x in mesures)
    t += [f"| **Total** | {tm:.2f} | {tv:.2f} | x{tv / tm:.1f} | |", "",
          "## 2. Stockage", "",
          "| Élément | Taille (Mo) |", "| --- | --- |",
          f"| Bronze (fichiers Parquet bruts) | {taille_mo(*bronze):.0f} |",
          f"| Silver (fichiers propres) | {taille_mo(*silver):.0f} |",
          f"| Base DuckDB (tables Gold) | {taille_mo(base):.0f} |", "",
          "## 3. Lignage d'une valeur", "",
          f"- course_id : `{cid}`",
          f"- fichier source : `{fichier}`, ligne {ligne}",
          f"- montant_hors_pourboire dans Gold : {montant:.2f}", "",
          "| Colonne brute | Valeur |", "| --- | --- |"]
    t += [f"| {c} | {v} |" for c, v in zip(colonnes_brutes, valeurs)]
    t += [f"| **Somme recalculée** | {somme:.2f} |", "",
          f"Contrôle : {'la somme est égale à la valeur Gold.' if abs(somme - montant) < 0.005 else 'ÉCART, à analyser.'}"]

    (RACINE / "docs/D_mesures.md").write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(t))


if __name__ == "__main__":
    main()
