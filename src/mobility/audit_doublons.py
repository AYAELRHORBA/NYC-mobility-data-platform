"""Audit B3 : doublons exacts et doublons métier, sur les données complètes.

Commande, depuis la racine du dépôt (après ingest.py) :
    python src/mobility/audit_doublons.py

Résultat : docs/audit/B3_doublons.md

Définition :
- doublon métier : même entreprise, mêmes heures, mêmes zones et même distance ;
- doublon exact : toutes les colonnes sont identiques (cas particulier du premier).
On compte les lignes EN TROP : une course écrite 3 fois donne 2 lignes en trop.
Ce script compte seulement. Il ne supprime rien.
"""

from pathlib import Path

import duckdb

RACINE = Path(__file__).resolve().parents[2]
FICHIERS = {
    ("Yellow", 2024): "data/bronze/yellow/yellow_tripdata_2024-05.parquet",
    ("Yellow", 2025): "data/bronze/yellow/yellow_tripdata_2025-05.parquet",
    ("HVFHV", 2024): "data/bronze/hvfhv/fhvhv_tripdata_2024-05.parquet",
    ("HVFHV", 2025): "data/bronze/hvfhv/fhvhv_tripdata_2025-05.parquet",
}
CLE_METIER = {
    "Yellow": ["VendorID", "tpep_pickup_datetime", "tpep_dropoff_datetime",
               "PULocationID", "DOLocationID", "trip_distance"],
    "HVFHV": ["hvfhs_license_num", "pickup_datetime", "dropoff_datetime",
              "PULocationID", "DOLocationID", "trip_miles"],
}
MONTANT = {"Yellow": "total_amount", "HVFHV": "base_passenger_fare"}


def nombre(n):
    return f"{n:,}".replace(",", " ")


def pourcent(n, total):
    if n == 0:
        return "0"
    p = 100 * n / total
    return "< 0,001" if p < 0.001 else f"{p:.3f}".replace(".", ",")


def analyser(con, source, chemin):
    cle = ", ".join(CLE_METIER[source])
    montant = MONTANT[source]
    total = con.execute("SELECT count(*) FROM read_parquet(?)", [chemin]).fetchone()[0]

    # 1. Garder seulement les lignes dont la clé apparaît plusieurs fois.
    #    Regrouper sur un code court (hash) économise beaucoup de mémoire.
    con.execute(f"""
        CREATE OR REPLACE TEMP TABLE candidats AS
        SELECT * FROM read_parquet('{chemin}')
        WHERE hash({cle}) IN (
            SELECT hash({cle}) FROM read_parquet('{chemin}') GROUP BY 1 HAVING count(*) > 1)""")

    # 2. Compter sur les vraies colonnes, pas sur le code court.
    metier = con.execute(f"""
        SELECT coalesce(sum(n - 1), 0)::BIGINT, count(*) FROM
            (SELECT count(*) AS n FROM candidats GROUP BY {cle} HAVING count(*) > 1)""").fetchone()
    colonnes = [c[0] for c in con.execute("DESCRIBE candidats").fetchall()]
    toutes = ", ".join(f'"{c}"' for c in colonnes)
    exact = con.execute(f"""
        SELECT coalesce(sum(n - 1), 0)::BIGINT FROM
            (SELECT count(*) AS n FROM candidats GROUP BY {toutes} HAVING count(*) > 1)""").fetchone()[0]

    # 3. Groupes où la même course a un montant positif et un montant négatif.
    opposes = con.execute(f"""
        SELECT count(*), coalesce(sum(n - 1), 0)::BIGINT FROM
            (SELECT count(*) AS n FROM candidats GROUP BY {cle}
             HAVING count(*) > 1 AND min({montant}) < 0 AND max({montant}) > 0)""").fetchone()

    # 4. Quelles colonnes changent entre les lignes d'une même course ?
    autres = [c for c in colonnes if c not in CLE_METIER[source]]
    calculs = ", ".join(f"""count(*) FILTER (WHERE "{c}_d")""" for c in autres)
    tests = ", ".join(f"""count(DISTINCT coalesce("{c}"::VARCHAR, 'vide')) > 1 AS "{c}_d" """ for c in autres)
    changements = con.execute(f"""
        SELECT {calculs} FROM (SELECT {tests} FROM candidats GROUP BY {cle} HAVING count(*) > 1)""").fetchone()
    changements = sorted(((c, n) for c, n in zip(autres, changements) if n), key=lambda x: -x[1])[:6]
    return {"total": total, "metier": metier[0], "groupes": metier[1], "exact": exact,
            "opposes": opposes, "changements": changements}


def main():
    temporaire = RACINE / "data/tmp"
    temporaire.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect()
    # Si la mémoire ne suffit pas, DuckDB écrit sur le disque au lieu de s'arrêter.
    con.execute(f"SET temp_directory = '{temporaire.as_posix()}'")
    con.execute("SET preserve_insertion_order = false")

    res = {}
    for (source, annee), chemin in FICHIERS.items():
        print(f"Analyse de {chemin} ...", flush=True)
        res[(source, annee)] = analyser(con, source, (RACINE / chemin).as_posix())

    t = ["# B3. Doublons", "",
         "Fichier créé par `src/mobility/audit_doublons.py`, sur les données complètes. Ne pas le modifier à la main.", "",
         "## 1. Définition", "",
         "Un doublon est une course enregistrée plusieurs fois : même entreprise, mêmes heures de départ et d'arrivée, "
         "mêmes zones et même distance.", "",
         "- Doublon exact : toutes les colonnes sont identiques.",
         "- Doublon métier non exact : au moins une autre colonne change, par exemple le prix.", "",
         "On compte les lignes en trop : une course écrite 3 fois donne 2 lignes en trop.", ""]
    for source, cle in CLE_METIER.items():
        t.append(f"Clé utilisée pour {source} : " + ", ".join(f"`{c}`" for c in cle) + ".")
    t += ["", "## 2. Résultats", "",
          "| Source | Année | Lignes | Doublons exacts | % | Doublons métier non exacts | % | Total en trop | % |",
          "| --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    for (source, annee), r in res.items():
        reste = r["metier"] - r["exact"]
        t.append(f"| {source} | {annee} | {nombre(r['total'])} | {nombre(r['exact'])} | {pourcent(r['exact'], r['total'])} | "
                 f"{nombre(reste)} | {pourcent(reste, r['total'])} | {nombre(r['metier'])} | {pourcent(r['metier'], r['total'])} |")
    t += ["", "## 3. Courses avec un montant positif et un montant négatif", "",
          "Cas possible : une course annulée ou corrigée, écrite une fois en plus et une fois en moins.", "",
          "| Source | Année | Courses en double | Dont montants opposés | Part % |", "| --- | --- | --- | --- | --- |"]
    for (source, annee), r in res.items():
        t.append(f"| {source} | {annee} | {nombre(r['groupes'])} | {nombre(r['opposes'][0])} | "
                 f"{pourcent(r['opposes'][0], r['groupes']) if r['groupes'] else '0'} |")
    t += ["", "## 4. Colonnes qui changent le plus souvent", "",
          "Nombre de courses en double où la colonne n'a pas la même valeur.", ""]
    for (source, annee), r in res.items():
        t.append(f"- {source} {annee} : " + (", ".join(f"`{c}` ({nombre(n)})" for c, n in r["changements"]) or "aucune") + ".")

    sortie = RACINE / "docs/audit/B3_doublons.md"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    print("\n" + "\n".join(t))
    print("\nTerminé : docs/audit/B3_doublons.md")


if __name__ == "__main__":
    main()
