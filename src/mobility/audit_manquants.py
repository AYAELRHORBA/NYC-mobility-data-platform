"""Audit B2 : pourcentage de valeurs manquantes, sur les données complètes.

Commande, depuis la racine du dépôt (après ingest.py) :
    python src/mobility/audit_manquants.py

Résultat : docs/audit/B2_manquants.md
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

# Colonnes clés : celles dont les questions analytiques ont besoin
# (quand, où, quelle distance, quel montant).
COLONNES_CLES = {
    "Yellow": ["tpep_pickup_datetime", "tpep_dropoff_datetime", "PULocationID", "DOLocationID",
               "trip_distance", "fare_amount", "total_amount", "tip_amount", "payment_type",
               "congestion_surcharge", "Airport_fee", "cbd_congestion_fee"],
    "HVFHV": ["hvfhs_license_num", "pickup_datetime", "dropoff_datetime", "PULocationID", "DOLocationID",
              "trip_miles", "trip_time", "base_passenger_fare", "tolls", "bcf", "sales_tax",
              "congestion_surcharge", "airport_fee", "cbd_congestion_fee", "tips"],
}


def nombre(n):
    return f"{n:,}".replace(",", " ")


def pourcent(n, total):
    if n == 0:
        return "0"
    p = 100 * n / total
    return "< 0,01" if p < 0.01 else f"{p:.2f}".replace(".", ",")


def compter_manquants(con, chemin):
    """Une seule lecture du fichier : total de lignes et nombre de NULL par colonne."""
    colonnes = [c[0] for c in con.execute("DESCRIBE SELECT * FROM read_parquet(?)", [chemin]).fetchall()]
    calculs = ", ".join(f'count(*) - count("{c}")' for c in colonnes)
    total, *vides = con.execute(f"SELECT count(*), {calculs} FROM read_parquet(?)", [chemin]).fetchone()
    return total, dict(zip(colonnes, vides))


def cellule(resultat, colonne):
    total, vides = resultat
    if colonne not in vides:
        return "colonne absente | –"
    return f"{nombre(vides[colonne])} | {pourcent(vides[colonne], total)}"


def main():
    con = duckdb.connect()
    res = {}
    for cle, chemin in FICHIERS.items():
        print(f"Lecture de {chemin} ...")
        res[cle] = compter_manquants(con, str(RACINE / chemin))

    t = ["# B2. Valeurs manquantes", "",
         "Fichier créé par `src/mobility/audit_manquants.py`, sur les données complètes. Ne pas le modifier à la main.", "",
         "« Colonne absente » n'est pas une valeur manquante : la colonne n'existait pas encore dans ce fichier."]
    entete = ["| Colonne | Mai 2024 | % | Mai 2025 | % |", "| --- | --- | --- | --- | --- |"]
    for i, source in enumerate(("Yellow", "HVFHV"), 1):
        r24, r25 = res[(source, 2024)], res[(source, 2025)]
        t += ["", f"## {i}. {source} : colonnes clés", "",
              f"Lignes lues : {nombre(r24[0])} en mai 2024 et {nombre(r25[0])} en mai 2025.", ""] + entete
        t += [f"| `{c}` | {cellule(r24, c)} | {cellule(r25, c)} |" for c in COLONNES_CLES[source]]
        autres = [c for c in r25[1] if c not in COLONNES_CLES[source] and (r25[1][c] or r24[1].get(c))]
        if autres:
            t += ["", f"Autres colonnes de {source} avec des valeurs manquantes :", ""] + entete
            t += [f"| `{c}` | {cellule(r24, c)} | {cellule(r25, c)} |" for c in autres]

    # Les valeurs manquantes de Yellow viennent-elles des courses Flex Fare ?
    t += ["", "## 3. Yellow : lien avec les courses Flex Fare (`payment_type` = 0)", "",
          "Part de lignes sans valeur, selon le type de course.", "",
          "| Colonne | Flex Fare 2024 % | Autres 2024 % | Flex Fare 2025 % | Autres 2025 % |", "| --- | --- | --- | --- | --- |"]
    suivies = [c for c in res[("Yellow", 2025)][1] if any(res[("Yellow", a)][1].get(c) for a in (2024, 2025))]
    lignes = {c: [] for c in suivies}
    for annee in (2024, 2025):
        chemin = str(RACINE / FICHIERS[("Yellow", annee)])
        presentes = [c for c in suivies if c in res[("Yellow", annee)][1]]
        for condition in ("payment_type = 0", "payment_type IS DISTINCT FROM 0"):
            calculs = "".join(f', count(*) - count("{c}")' for c in presentes)
            total, *vides = con.execute(
                f"SELECT count(*){calculs} FROM read_parquet(?) WHERE {condition}", [chemin]).fetchone()
            valeurs = dict(zip(presentes, vides))
            for c in suivies:
                lignes[c].append(pourcent(valeurs[c], total) if c in valeurs and total else "–")
    t += [f"| `{c}` | " + " | ".join(v) + " |" for c, v in lignes.items()] or ["| Aucune valeur manquante | – | – | – | – |"]

    # Valeurs présentes mais qui veulent dire « inconnu » ou « vide »
    # Les valeurs manquantes de HVFHV viennent-elles d'une seule plateforme ?
    t += ["", "## 4. HVFHV : lien avec la plateforme", "",
          "| Année | Plateforme | Courses | `originating_base_num` manquant % | `on_scene_datetime` manquant % |",
          "| --- | --- | --- | --- | --- |"]
    noms = {"HV0002": "Juno", "HV0003": "Uber", "HV0004": "Via", "HV0005": "Lyft"}
    for annee in (2024, 2025):
        for code, n, base, arrivee in con.execute(
                """SELECT hvfhs_license_num, count(*), count(*) - count(originating_base_num),
                          count(*) - count(on_scene_datetime)
                   FROM read_parquet(?) GROUP BY 1 ORDER BY 1""", [str(RACINE / FICHIERS[("HVFHV", annee)])]).fetchall():
            t.append(f"| {annee} | {noms.get(code, 'Inconnue')} (`{code}`) | {nombre(n)} | {pourcent(base, n)} | {pourcent(arrivee, n)} |")

    t += ["", "## 5. Manquants cachés", "",
          "La case est remplie, mais la valeur n'apporte pas d'information.", "",
          "| Source | Cas | Mai 2024 | % | Mai 2025 | % |", "| --- | --- | --- | --- | --- | --- |"]
    caches = [("Yellow", "`RatecodeID` = 99 (inconnu dans le dictionnaire)", "RatecodeID = 99"),
              ("Yellow", "`passenger_count` = 0", "passenger_count = 0"),
              ("HVFHV", "`dispatching_base_num` vide", "trim(dispatching_base_num) = ''"),
              ("HVFHV", "`originating_base_num` vide", "trim(originating_base_num) = ''")]
    for source, cas, condition in caches:
        cases = []
        for annee in (2024, 2025):
            chemin = str(RACINE / FICHIERS[(source, annee)])
            n = con.execute(f"SELECT count(*) FROM read_parquet(?) WHERE {condition}", [chemin]).fetchone()[0]
            cases.append(f"{nombre(n)} | {pourcent(n, res[(source, annee)][0])}")
        t.append(f"| {source} | {cas} | " + " | ".join(cases) + " |")

    sortie = RACINE / "docs/audit/B2_manquants.md"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    print("\n" + "\n".join(t))
    print("\nTerminé : docs/audit/B2_manquants.md")


if __name__ == "__main__":
    main()