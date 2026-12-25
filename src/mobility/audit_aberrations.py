"""Audit B4 : courses aberrantes, sur les données complètes.

Commande, depuis la racine du dépôt (après ingest.py) :
    python src/mobility/audit_aberrations.py

Résultat : docs/audit/B4_aberrations.md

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
# Les mêmes notions n'ont pas le même nom dans les deux sources (voir B1).
COLONNES = {
    "Yellow": {"debut": "tpep_pickup_datetime", "fin": "tpep_dropoff_datetime",
               "distance": "trip_distance", "tarif": "fare_amount"},
    "HVFHV": {"debut": "pickup_datetime", "fin": "dropoff_datetime",
              "distance": "trip_miles", "tarif": "base_passenger_fare"},
}
SEUILS_VITESSE = [65, 80, 100]  # en miles par heure
SEUIL_PROPOSE = 100
DUREE_MAX = 24 * 3600  # en secondes

# nom affiché -> condition SQL
MOTIFS = {
    "Durée négative (arrivée avant le départ)": "duree < 0",
    "Durée nulle": "duree = 0",
    "Durée de plus de 24 h": f"duree > {DUREE_MAX}",
    "Distance nulle avec tarif positif": "distance = 0 AND tarif > 0",
    "Distance négative": "distance < 0",
    "Tarif négatif": "tarif < 0",
    "Départ hors du mois du fichier": "NOT dans_mois",
}
for s in SEUILS_VITESSE:
    MOTIFS[f"Vitesse supérieure à {s} mph ({round(s * 1.609)} km/h)"] = f"vitesse > {s}"

# Une course est aberrante si au moins un motif est vrai, avec le seuil de vitesse proposé.
UN_MOTIF = " OR ".join(f"coalesce({c}, false)" for c in MOTIFS.values()
                       if not c.startswith("vitesse") or c == f"vitesse > {SEUIL_PROPOSE}")


def nombre(n):
    return f"{n:,}".replace(",", " ")


def decimal(x, chiffres=1):
    return f"{x:.{chiffres}f}".replace(".", ",")


def pourcent(n, total):
    if n == 0:
        return "0"
    p = 100 * n / total
    return "< 0,001" if p < 0.001 else decimal(p, 3)


def analyser(con, source, annee, chemin):
    c = COLONNES[source]
    base = f"""
        WITH courses AS (
            SELECT date_diff('second', {c['debut']}, {c['fin']}) AS duree,
                   {c['distance']} AS distance, {c['tarif']} AS tarif, {c['debut']} AS debut,
                   {c['debut']} >= TIMESTAMP '{annee}-05-01' AND {c['debut']} < TIMESTAMP '{annee}-06-01' AS dans_mois
            FROM read_parquet('{chemin}')),
        calcul AS (
            SELECT *, CASE WHEN duree > 0 THEN distance / (duree / 3600.0) END AS vitesse FROM courses)"""
    compteurs = ", ".join(f"count(*) FILTER (WHERE {cond})" for cond in MOTIFS.values())
    total, au_moins_un, *valeurs = con.execute(
        f"{base} SELECT count(*), count(*) FILTER (WHERE {UN_MOTIF}), {compteurs} FROM calcul").fetchone()
    quantiles = con.execute(
        f"{base} SELECT quantile_cont(vitesse, [0.5, 0.99, 0.999, 0.9999]), max(vitesse) FROM calcul").fetchone()
    dates = con.execute(f"{base} SELECT min(debut), max(debut) FROM calcul").fetchone()
    return {"total": total, "un": au_moins_un, "motifs": dict(zip(MOTIFS, valeurs)),
            "vitesse": [*quantiles[0], quantiles[1]], "dates": dates}


def origine_yellow(con, annee, chemin):
    """Compte les cas étonnants de Yellow selon le type de course (Flex Fare ou autre)."""
    return con.execute(f"""
        SELECT CASE WHEN payment_type = 0 THEN 'Flex Fare' ELSE 'Autres courses' END AS type, count(*),
               count(*) FILTER (WHERE fare_amount < 0),
               count(*) FILTER (WHERE fare_amount < 0 AND total_amount < 0),
               count(*) FILTER (WHERE fare_amount < 0 AND total_amount >= 0),
               count(*) FILTER (WHERE tpep_pickup_datetime = tpep_dropoff_datetime),
               count(*) FILTER (WHERE trip_distance = 0 AND fare_amount > 0)
        FROM read_parquet('{chemin}') GROUP BY 1 ORDER BY 1 DESC""").fetchall()


def main():
    con = duckdb.connect()
    res = {}
    for (source, annee), chemin in FICHIERS.items():
        print(f"Analyse de {chemin} ...", flush=True)
        res[(source, annee)] = analyser(con, source, annee, (RACINE / chemin).as_posix())

    t = ["# B4. Courses aberrantes", "",
         "Fichier créé par `src/mobility/audit_aberrations.py`, sur les données complètes. Ne pas le modifier à la main.", "",
         "Vitesse moyenne = distance ÷ durée. Elle n'est calculée que si la durée est positive. "
         "Le tarif est `fare_amount` pour Yellow et `base_passenger_fare` pour HVFHV.", "",
         "Une même course peut avoir plusieurs motifs : il ne faut donc pas additionner les lignes."]
    for i, source in enumerate(("Yellow", "HVFHV"), 1):
        a, b = res[(source, 2024)], res[(source, 2025)]
        t += ["", f"## {i}. {source}", "", "| Motif | Mai 2024 | % | Mai 2025 | % |", "| --- | --- | --- | --- | --- |"]
        for m in MOTIFS:
            t.append(f"| {m} | {nombre(a['motifs'][m])} | {pourcent(a['motifs'][m], a['total'])} | "
                     f"{nombre(b['motifs'][m])} | {pourcent(b['motifs'][m], b['total'])} |")
        t.append(f"| **Au moins un motif (vitesse > {SEUIL_PROPOSE} mph)** | {nombre(a['un'])} | {pourcent(a['un'], a['total'])} | "
                 f"{nombre(b['un'])} | {pourcent(b['un'], b['total'])} |")

    t += ["", "## 3. Pour choisir le seuil de vitesse", "",
          "Vitesse moyenne des courses, en mph. « 99 % » veut dire : 99 % des courses roulent moins vite que cette valeur.", "",
          "| Source | Année | Médiane | 99 % | 99,9 % | 99,99 % | Maximum |", "| --- | --- | --- | --- | --- | --- | --- |"]
    for (source, annee), r in res.items():
        t.append(f"| {source} | {annee} | " + " | ".join(decimal(v) for v in r["vitesse"]) + " |")
    t += ["", "## 4. Dates de départ extrêmes", "", "| Source | Année | Première | Dernière |", "| --- | --- | --- | --- |"]
    for (source, annee), r in res.items():
        t.append(f"| {source} | {annee} | {r['dates'][0]} | {r['dates'][1]} |")

    t += ["", "## 5. Yellow : d'où viennent ces cas ?", "",
          "| Année | Type | Courses | Tarif négatif | dont total négatif | dont total positif ou nul | Durée nulle | Distance nulle, tarif positif |",
          "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for annee in (2024, 2025):
        for ligne in origine_yellow(con, annee, (RACINE / FICHIERS[("Yellow", annee)]).as_posix()):
            t.append(f"| {annee} | {ligne[0]} | " + " | ".join(nombre(n) for n in ligne[1:]) + " |")

    entreprises = {1: "Creative Mobile Technologies", 2: "Curb Mobility", 6: "Myle Technologies", 7: "Helix"}
    t += ["", "## 6. Yellow : durée nulle par entreprise", "",
          "| Année | Entreprise (`VendorID`) | Courses | Durée nulle | % de ses courses |", "| --- | --- | --- | --- | --- |"]
    for annee in (2024, 2025):
        for v, n, nul in con.execute(
                """SELECT VendorID, count(*), count(*) FILTER (WHERE tpep_pickup_datetime = tpep_dropoff_datetime)
                   FROM read_parquet(?) GROUP BY 1 ORDER BY 1""", [str(RACINE / FICHIERS[("Yellow", annee)])]).fetchall():
            t.append(f"| {annee} | {entreprises.get(v, 'Inconnue')} ({v}) | {nombre(n)} | {nombre(nul)} | {pourcent(nul, n)} |")

    sortie = RACINE / "docs/audit/B4_aberrations.md"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    print("\n" + "\n".join(t))
    print("\nTerminé : docs/audit/B4_aberrations.md")


if __name__ == "__main__":
    main()