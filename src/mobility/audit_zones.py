"""Audit B5 : intégrité référentielle des zones, sur les données complètes.

Commande, depuis la racine du dépôt (après ingest.py) :
    python src/mobility/audit_zones.py

Résultat : docs/audit/B5_zones.md
"""

from pathlib import Path

import duckdb

RACINE = Path(__file__).resolve().parents[2]
ZONES = "data/bronze/zones/taxi_zone_lookup.csv"
FICHIERS = {
    ("Yellow", 2024): "data/bronze/yellow/yellow_tripdata_2024-05.parquet",
    ("Yellow", 2025): "data/bronze/yellow/yellow_tripdata_2025-05.parquet",
    ("HVFHV", 2024): "data/bronze/hvfhv/fhvhv_tripdata_2024-05.parquet",
    ("HVFHV", 2025): "data/bronze/hvfhv/fhvhv_tripdata_2025-05.parquet",
}
D, A = "PULocationID", "DOLocationID"  # départ, arrivée
ABSENT = "({c} IS NULL OR {c} NOT IN (SELECT LocationID FROM zones))"

MESURES = {
    "Départ en zone 264": f"{D} = 264",
    "Départ en zone 265": f"{D} = 265",
    "Arrivée en zone 264": f"{A} = 264",
    "Arrivée en zone 265": f"{A} = 265",
    "Départ ou arrivée en 264 ou 265": f"{D} IN (264, 265) OR {A} IN (264, 265)",
    "Départ absent de la table": ABSENT.format(c=D),
    "Arrivée absente de la table": ABSENT.format(c=A),
}
PROBLEME = " OR ".join(MESURES[m] for m in ("Départ ou arrivée en 264 ou 265", "Départ absent de la table", "Arrivée absente de la table"))
HORS_TABLE = f"{MESURES['Départ absent de la table']} OR {MESURES['Arrivée absente de la table']}"


def nombre(n):
    return f"{n:,}".replace(",", " ")


def pourcent(n, total):
    if n == 0:
        return "0"
    p = 100 * n / total
    return "< 0,001" if p < 0.001 else f"{p:.3f}".replace(".", ",")


def main():
    con = duckdb.connect()
    con.execute("CREATE TABLE zones AS SELECT * FROM read_csv(?)", [str(RACINE / ZONES)])
    n_zones, n_uniques, mini, maxi = con.execute(
        "SELECT count(*), count(DISTINCT LocationID), min(LocationID), max(LocationID) FROM zones").fetchone()

    res = {}
    for cle, chemin in FICHIERS.items():
        print(f"Analyse de {chemin} ...", flush=True)
        calculs = ", ".join(f"count(*) FILTER (WHERE {c})" for c in [*MESURES.values(), PROBLEME, HORS_TABLE])
        total, *v = con.execute(f"SELECT count(*), {calculs} FROM read_parquet(?)", [str(RACINE / chemin)]).fetchone()
        res[cle] = {"total": total, "mesures": dict(zip(MESURES, v)), "probleme": v[-2], "hors_table": v[-1]}

    t = ["# B5. Zones inconnues ou absentes", "",
         "Fichier créé par `src/mobility/audit_zones.py`, sur les données complètes. Ne pas le modifier à la main.", "",
         "## 1. La table des zones", "",
         f"{n_zones} lignes, {n_uniques} numéros différents, de {mini} à {maxi}.", "",
         "| Numéro | Borough | Zone |", "| --- | --- | --- |"]
    t += [f"| {i} | {b} | {z} |" for i, b, z in con.execute(
        "SELECT LocationID, Borough, Zone FROM zones WHERE LocationID IN (264, 265) ORDER BY 1").fetchall()]
    for i, source in enumerate(("Yellow", "HVFHV"), 2):
        a, b = res[(source, 2024)], res[(source, 2025)]
        t += ["", f"## {i}. {source}", "", "| Mesure | Mai 2024 | % | Mai 2025 | % |", "| --- | --- | --- | --- | --- |"]
        for m in MESURES:
            t.append(f"| {m} | {nombre(a['mesures'][m])} | {pourcent(a['mesures'][m], a['total'])} | "
                     f"{nombre(b['mesures'][m])} | {pourcent(b['mesures'][m], b['total'])} |")

    t += ["", "## 4. Taux d'intégrité référentielle", "",
          "- Taux strict : le départ et l'arrivée existent dans la table des zones (264 et 265 comprises).",
          "- Taux utile : le départ et l'arrivée sont de vraies zones (264 et 265 exclues).", "",
          "| Source | Année | Taux strict % | Taux utile % | Courses à problème |", "| --- | --- | --- | --- | --- |"]
    for (source, annee), r in res.items():
        strict = 100 * (1 - r["hors_table"] / r["total"])
        utile = 100 * (1 - r["probleme"] / r["total"])
        t.append(f"| {source} | {annee} | " + f"{strict:.3f} | {utile:.3f}".replace(".", ",") + f" | {nombre(r['probleme'])} |")

    sortie = RACINE / "docs/audit/B5_zones.md"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    print("\n" + "\n".join(t))
    print("\nTerminé : docs/audit/B5_zones.md")


if __name__ == "__main__":
    main()
