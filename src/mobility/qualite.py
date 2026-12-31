"""E4 : qualité avant (échantillon) et après (tables propres).
Lancer depuis la racine : python src/mobility/qualite.py
"""
from pathlib import Path
import duckdb

RACINE = Path(__file__).resolve().parents[2]
ANNEE = "substr(source_fichier, length(source_fichier) - 14, 4)"
SOURCES = {
    "Yellow": {"debut": "tpep_pickup_datetime", "fin": "tpep_dropoff_datetime",
               "distance": "trip_distance", "montant": "total_amount", "entreprise": "VendorID"},
    "HVFHV": {"debut": "pickup_datetime", "fin": "dropoff_datetime",
              "distance": "trip_miles", "montant": "base_passenger_fare", "entreprise": "hvfhs_license_num"},
}
SOMME_YELLOW = " + ".join(f"coalesce({c}, 0)" for c in [
    "fare_amount", "extra", "mta_tax", "tip_amount", "tolls_amount", "improvement_surcharge",
    "congestion_surcharge", "Airport_fee", "cbd_congestion_fee"])
POSITIFS_HVFHV = " AND ".join(f"coalesce({c}, 0) >= 0" for c in [
    "base_passenger_fare", "tolls", "bcf", "sales_tax", "congestion_surcharge",
    "airport_fee", "cbd_congestion_fee", "tips"])


def pct(n, total):
    return f"{100 * n / total:.3f}".replace(".", ",") if total else "–"


def mesurer(con, source, fichiers, apres):
    c = SOURCES[source]
    lecture = f"read_parquet({fichiers}, union_by_name = true)"
    duree = f"date_diff('second', {c['debut']}, {c['fin']})"
    valide = (f"strftime({c['debut']}, '%Y-%m') = {ANNEE} || '-05' AND {duree} > 0 AND {duree} <= 86400 "
              f"AND {c['distance']} > 0 AND {c['distance']} / (nullif({duree}, 0) / 3600.0) <= 100")
    connue = "IN (SELECT LocationID FROM zones)"
    stricte = f"PULocationID {connue} AND DOLocationID {connue}"
    tests = {
        "Complétude": " AND ".join(f"{x} IS NOT NULL" for x in [
            c["debut"], c["fin"], "PULocationID", "DOLocationID", c["distance"], c["montant"]]),
        "Validité": valide,
        "Intégrité stricte": stricte,
        "Intégrité utile": f"{stricte} AND PULocationID < 264 AND DOLocationID < 264",
    }
    if source == "Yellow":
        base = " + ".join(f"coalesce({x}, 0)" for x in [
            "fare_amount", "extra", "mta_tax", "tip_amount", "tolls_amount", "improvement_surcharge"])
        juste = (f"CASE WHEN VendorID = 1 THEN abs(total_amount - ({base})) <= 0.011 "
                 f"ELSE abs(total_amount - ({SOMME_YELLOW})) <= 0.011 END")
        tests["Cohérence tarifaire"] = juste
    else:
        tests["Cohérence tarifaire"] = POSITIFS_HVFHV

    res = {}
    cle = (f"{ANNEE}, {c['entreprise']}, {c['debut']}, {c['fin']}, "
           f"PULocationID, DOLocationID, {c['distance']}")
    calculs = ", ".join(f"count(*) FILTER (WHERE {t})" for t in tests.values())
    lignes = con.execute(f"SELECT {ANNEE}, count(*), {calculs} FROM {lecture} GROUP BY 1").fetchall()
    uniques = dict(con.execute(
        f"SELECT a, count(*) FROM (SELECT {ANNEE} AS a, {cle} FROM {lecture} GROUP BY ALL) GROUP BY a").fetchall())
    for annee, total, *valeurs in lignes:
        r = {nom: pct(v, total) for nom, v in zip(tests, valeurs)}
        r["Unicité"] = pct(uniques[annee], total)
        if source == "Yellow":
            for nom, filtre in (("Cohérence, Flex Fare", "payment_type = 0"),
                                ("Cohérence, autres courses", "payment_type IS DISTINCT FROM 0")):
                n, ok = con.execute(
                    f"SELECT count(*), count(*) FILTER (WHERE {juste}) FROM {lecture} "
                    f"WHERE {ANNEE} = '{annee}' AND {filtre}").fetchone()
                r[nom] = pct(ok, n)
        if apres:
            n, ok = con.execute(
                f"SELECT count(*), count(*) FILTER (WHERE {valide}) FROM {lecture} "
                f"WHERE {ANNEE} = '{annee}' AND duree_fiable AND distance_fiable").fetchone()
            r["Validité des valeurs fiables"] = pct(ok, n)
        res[annee] = r
    return res


def main():
    con = duckdb.connect()
    tmp = RACINE / "data/tmp"
    tmp.mkdir(parents=True, exist_ok=True)
    con.execute(f"SET temp_directory = '{tmp.as_posix()}'")
    con.execute("CREATE TABLE zones AS SELECT * FROM read_csv(?)",
                [str(RACINE / "data/bronze/zones/taxi_zone_lookup.csv")])
    t = ["# E4. Qualité avant et après", "",
         "Avant : échantillon. Après : tables propres. Valeurs en %.", "",
         "Définitions :", "",
         "- Complétude : dates, zones, distance et montant remplis.",
         "- Unicité : part des lignes qui ne sont pas en trop (clé de B3).",
         "- Validité : bon mois, durée > 0 et <= 24 h, distance > 0, vitesse <= 100 mph.",
         "- Cohérence Yellow : total_amount égal à la somme des composantes, à 1 centime près. ",
         "Pour VendorID 1, extra contient déjà les surcharges (déduit des écarts, voir diag_coherence.py).",
         "- Cohérence HVFHV : aucune composante négative.",
         "- Intégrité stricte : zones présentes dans la table. Utile : sans 264 ni 265."]
    for source in SOURCES:
        print(f"Mesure de {source} ...", flush=True)
        s = source.lower()
        avant = mesurer(con, source, [(RACINE / f"data/echantillon/{s}_{a}-05.parquet").as_posix()
                                      for a in (2024, 2025)], False)
        apres = mesurer(con, source, [(RACINE / f"data/silver/{s}_propre.parquet").as_posix()], True)
        t += ["", f"## {source}", "",
              "| Métrique | 2024 avant | 2024 après | 2025 avant | 2025 après |",
              "| --- | --- | --- | --- | --- |"]
        for m in apres["2024"]:
            t.append(f"| {m} | " + " | ".join(
                x[a].get(m, "–") for a in ("2024", "2025") for x in (avant, apres)) + " |")
    sortie = RACINE / "docs/E4_qualite.md"
    sortie.write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(t))


if __name__ == "__main__":
    main()