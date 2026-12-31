"""G2 : combinaisons départ x arrivée x heure de moins de 5 courses, sur les données complètes."""
from pathlib import Path

import duckdb

SEUIL = 5
SOURCES = {"Yellow": ("yellow_tripdata", "tpep_pickup_datetime"),
           "HVFHV": ("fhvhv_tripdata", "pickup_datetime")}


def main():
    con = duckdb.connect()
    selections = []
    for service, (prefixe, colonne) in SOURCES.items():
        fichiers = sorted(Path("data/bronze").rglob(f"{prefixe}_*.parquet"))
        if len(fichiers) != 2:
            raise SystemExit(f"{service} : 2 fichiers attendus, {len(fichiers)} trouvés.")
        for f in fichiers:
            mois = f.stem.split("_")[-1]  # ex. 2025-05
            selections.append(f"""
                SELECT '{service}' AS service, '{mois}' AS mois, {colonne} AS depart,
                       PULocationID AS pu, DOLocationID AS dos
                FROM read_parquet('{f.as_posix()}')
                WHERE strftime({colonne}, '%Y-%m') = '{mois}'""")
    con.execute("CREATE VIEW courses AS " + " UNION ALL ".join(selections))

    lignes = ["# G2 : risque de ré-identification", "",
              "Données complètes, courses datées du mois de leur fichier.", "",
              "| Périmètre | Temps | Combinaisons | Moins de 5 | % des combinaisons "
              "| Courses concernées | % des courses |", "|---" * 7 + "|"]
    temps = {"heure de la journée": "hour(depart)",
             "date et heure": "date_trunc('hour', depart)"}
    perimetres = {"Les deux services": "mois", "Par service": "service, mois"}
    for nom_temps, expression in temps.items():
        for perimetre, cles in perimetres.items():
            resultat = con.execute(f"""
                WITH g AS (
                    SELECT {cles}, pu, dos, {expression} AS t, count(*) AS n
                    FROM courses GROUP BY ALL
                )
                SELECT {cles}, count(*), count(*) FILTER (WHERE n < {SEUIL}),
                       100.0 * count(*) FILTER (WHERE n < {SEUIL}) / count(*),
                       coalesce(sum(n) FILTER (WHERE n < {SEUIL}), 0),
                       100.0 * coalesce(sum(n) FILTER (WHERE n < {SEUIL}), 0) / sum(n)
                FROM g GROUP BY ALL ORDER BY ALL
            """).fetchall()
            for r in resultat:
                *noms, total, rares, p_comb, courses, p_courses = r
                lignes.append(f"| {' '.join(noms)} ({perimetre.lower()}) | {nom_temps} | {total} "
                              f"| {rares} | {p_comb:.1f} % | {int(courses)} | {p_courses:.1f} % |")
            print(f"{nom_temps}, {perimetre} : terminé")

    texte = "\n".join(lignes) + "\n"
    Path("docs/G2_mesures.md").write_text(texte, encoding="utf-8")
    print(texte)


if __name__ == "__main__":
    main()