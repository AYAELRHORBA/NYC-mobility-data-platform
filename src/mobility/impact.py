"""B8 : impact des problèmes sur les six questions.
Lancer après dbt build : python src/mobility/impact.py
"""
from pathlib import Path
import duckdb

R = Path(__file__).resolve().parents[2]
CLES = {"source", "annee", "type_jour", "heure", "arrondissement", "zone", "depart", "arrivee"}
REF = """SELECT * REPLACE (
    CASE WHEN duree_fiable THEN duree_min END AS duree_min,
    CASE WHEN duree_fiable AND distance_fiable THEN vitesse_mph END AS vitesse_mph)
    FROM base.gold.fact_courses"""
SCENARIOS = {
    "Requêtes actuelles (Q5 sans filtre durée et vitesse)": "SELECT * FROM base.gold.fact_courses",
    "P6 : doublons gardés": "SELECT * FROM ref UNION ALL SELECT * FROM jumeaux",
    "P8 à P10 : valeurs douteuses gardées": """SELECT * REPLACE (
        true AS duree_fiable, true AS distance_fiable, true AS montant_fiable)
        FROM base.gold.fact_courses""",
    "P12 : sans les zones 264 et 265": """SELECT * FROM ref
        WHERE zone_depart_id < 264 AND zone_arrivee_id < 264""",
    "P4 : courses aux cases vides supprimées": """SELECT * FROM ref
        WHERE NOT (source = 'Yellow' AND nb_passagers IS NULL)""",
}


def lancer(con, sql):
    cur = con.execute(sql)
    noms = [d[0] for d in cur.description]
    res = {}
    for ligne in cur.fetchall():
        d = dict(zip(noms, ligne))
        cle = tuple(str(d[n]) for n in noms if n in CLES)
        res[cle] = {n: d[n] for n in noms if n not in CLES and n != "rang"}
    return res


def main():
    con = duckdb.connect()
    con.execute(f"ATTACH '{(R / 'data/nyc.duckdb').as_posix()}' AS base (READ_ONLY)")
    con.execute("CREATE SCHEMA gold")
    for t in ("dim_date", "dim_zone", "dim_operateur"):
        con.execute(f"CREATE VIEW gold.{t} AS SELECT * FROM base.gold.{t}")
    con.execute(f"CREATE VIEW ref AS {REF}")
    rejets = (R / "data/silver/rejets_yellow.parquet").as_posix()
    con.execute(f"""CREATE TABLE jumeaux AS
        SELECT f.* REPLACE (r.total_amount - r.tip_amount AS montant_hors_pourboire,
                            r.cbd_congestion_fee AS peage_cbd)
        FROM ref f JOIN read_parquet('{rejets}') r
          ON f.source = 'Yellow' AND f.source_fichier = r.source_fichier
         AND f.depart_at = r.tpep_pickup_datetime AND f.arrivee_at = r.tpep_dropoff_datetime
         AND f.zone_depart_id = r.PULocationID AND f.zone_arrivee_id = r.DOLocationID
         AND f.distance_miles = r.trip_distance
        WHERE r.motif = 'R01'
        QUALIFY row_number() OVER (PARTITION BY r.source_fichier, r.source_ligne
                                   ORDER BY f.source_ligne) = 1""")
    n = con.execute("SELECT count(*) FROM jumeaux").fetchone()[0]

    requetes = {p.stem: p.read_text(encoding="utf-8").strip().rstrip(";")
                for p in sorted((R / "sql/questions").glob("q*.sql"))}
    con.execute("CREATE VIEW gold.fact_courses AS SELECT * FROM ref")
    reference = {q: lancer(con, s) for q, s in requetes.items()}

    t = ["# B8. Impact des problèmes sur les questions", "",
         f"Doublons retrouvés : {n} (attendu : 56477).", "",
         "Écart = résultat du scénario moins référence. On montre le plus grand écart de chaque mesure.", "",
         "| Scénario | Question | Mesure | Ligne | Référence | Scénario | Écart |",
         "| --- | --- | --- | --- | --- | --- | --- |"]
    absents = []
    for nom, sql in SCENARIOS.items():
        print(nom, "...", flush=True)
        con.execute(f"CREATE OR REPLACE VIEW gold.fact_courses AS {sql}")
        for q, s in requetes.items():
            res, ref = lancer(con, s), reference[q]
            if set(res) != set(ref):
                absents.append(f"- {nom}, {q} : {len(set(ref) - set(res))} ligne(s) sortie(s), "
                               f"{len(set(res) - set(ref))} entrée(s).")
            pire = {}
            for cle in set(res) & set(ref):
                for m, v in res[cle].items():
                    a = ref[cle][m]
                    if a is None or v is None:
                        continue
                    e = float(v) - float(a)
                    if abs(e) > 0.005 and abs(e) > abs(pire.get(m, (0,))[0]):
                        pire[m] = (e, cle, a, v)
            if not pire:
                t.append(f"| {nom} | {q} | – | – | – | – | aucun sur les lignes communes |")
            for m, (e, cle, a, v) in pire.items():
                t.append(f"| {nom} | {q} | {m} | {' '.join(cle)} | {a} | {v} | {e:+.2f} |")
    t += ["", "## Lignes du classement qui changent (Q3, Q4)", ""] + (absents or ["Aucune."])
    (R / "docs/B8_impact.md").write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(t))


if __name__ == "__main__":
    main()