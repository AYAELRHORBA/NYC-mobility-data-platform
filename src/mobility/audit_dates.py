"""Audit B6 : type, fuseau et précision des dates et heures, sur les données complètes.

Commande, depuis la racine du dépôt (après ingest.py) :
    python src/mobility/audit_dates.py

Résultat : docs/audit/B6_dates.md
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
DEPART = {"Yellow": "tpep_pickup_datetime", "HVFHV": "pickup_datetime"}
ARRIVEE = {"Yellow": "tpep_dropoff_datetime", "HVFHV": "dropoff_datetime"}


def nombre(n):
    return f"{n:,}".replace(",", " ")


def decimal(x, chiffres=2):
    return f"{x:.{chiffres}f}".replace(".", ",")


def correlation(x, y):
    """1 : les deux courbes ont la même forme. 0 : aucun lien. -1 : formes opposées."""
    mx, my = sum(x) / len(x), sum(y) / len(y)
    haut = sum((a - mx) * (b - my) for a, b in zip(x, y))
    bas = (sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y)) ** 0.5
    return haut / bas if bas else 0.0


def fuseau_ecrit(con, chemin, colonne):
    """Lit dans le fichier Parquet si l'heure est déclarée en UTC."""
    ligne = con.execute("SELECT logical_type FROM parquet_schema(?) WHERE name = ?", [chemin, colonne]).fetchone()
    texte = str(ligne[0]).replace(" ", "").lower() if ligne and ligne[0] else ""
    if "isadjustedtoutc=1" in texte or "isadjustedtoutc=true" in texte:
        return "Déclaré en UTC"
    return "Aucun fuseau déclaré"


def main():
    con = duckdb.connect()
    types, profils, precision = [], {}, []
    for (source, annee), relatif in FICHIERS.items():
        print(f"Analyse de {relatif} ...", flush=True)
        chemin = (RACINE / relatif).as_posix()
        d, a = DEPART[source], ARRIVEE[source]
        for nom, type_, *_ in con.execute("DESCRIBE SELECT * FROM read_parquet(?)", [chemin]).fetchall():
            if "TIMESTAMP" in type_ or "DATE" in type_:
                types.append((source, annee, nom, type_, fuseau_ecrit(con, chemin, nom)))
        total, rondes, fractions = con.execute(f"""
            SELECT count(*), count(*) FILTER (WHERE second({d}) = 0),
                   count(*) FILTER (WHERE {d} <> date_trunc('second', {d}) OR {a} <> date_trunc('second', {a}))
            FROM read_parquet(?)""", [chemin]).fetchone()
        precision.append((source, annee, 100 * rondes / total, fractions))
        heures = dict(con.execute(f"SELECT hour({d}), count(*) FROM read_parquet(?) GROUP BY 1", [chemin]).fetchall())
        profils[(source, annee)] = [100 * heures.get(h, 0) / total for h in range(24)]

    t = ["# B6. Dates et heures", "",
         "Fichier créé par `src/mobility/audit_dates.py`, sur les données complètes. Ne pas le modifier à la main.", "",
         "## 1. Type et fuseau écrits dans les fichiers", "",
         "| Source | Année | Colonne | Type | Fuseau |", "| --- | --- | --- | --- | --- |"]
    t += [f"| {s} | {an} | `{n}` | {ty} | {f} |" for s, an, n, ty, f in types]

    t += ["", "## 2. Précision de l'heure de départ", "",
          "Si les heures sont à la seconde près, environ 1,67 % des départs (1 sur 60) tombent sur une minute ronde.", "",
          "| Source | Année | Départs sur une minute ronde % | Heures avec une fraction de seconde |", "| --- | --- | --- | --- |"]
    t += [f"| {s} | {an} | {decimal(p)} | {nombre(f)} |" for s, an, p, f in precision]

    cles = list(FICHIERS)
    t += ["", "## 3. Part des départs par heure (%)", "",
          "| Heure | " + " | ".join(f"{s} {an}" for s, an in cles) + " |", "| --- " * (len(cles) + 1) + "|"]
    for h in range(24):
        t.append(f"| {h} h | " + " | ".join(decimal(profils[c][h]) for c in cles) + " |")
    t.append("| **Heure la plus creuse** | " + " | ".join(f"{profils[c].index(min(profils[c]))} h" for c in cles) + " |")
    t.append("| **Heure la plus forte** | " + " | ".join(f"{profils[c].index(max(profils[c]))} h" for c in cles) + " |")

    t += ["", "## 4. Test du décalage entre les deux sources", "",
          "On décale la courbe HVFHV heure par heure et on mesure sa ressemblance avec Yellow (corrélation, 1 = même forme). "
          "En mai, l'heure UTC a 4 h d'avance sur New York. Si une seule source était en UTC, "
          "la meilleure ressemblance serait à + 4 h ou − 4 h.", "",
          "| Année | Sans décalage | + 4 h | − 4 h | Meilleur décalage |", "| --- | --- | --- | --- | --- |"]
    for annee in (2024, 2025):
        y, h = profils[("Yellow", annee)], profils[("HVFHV", annee)]
        r = {d: correlation(y, [h[(i + d) % 24] for i in range(24)]) for d in range(-11, 13)}
        meilleur = max(r, key=r.get)
        t.append(f"| {annee} | {decimal(r[0], 3)} | {decimal(r[4], 3)} | {decimal(r[-4], 3)} | {meilleur:+d} h ({decimal(r[meilleur], 3)}) |")

    sortie = RACINE / "docs/audit/B6_dates.md"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    print("\n" + "\n".join(t))
    print("\nTerminé : docs/audit/B6_dates.md")


if __name__ == "__main__":
    main()
