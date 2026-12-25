"""Crée l'échantillon stratifié à partir des fichiers bruts.

Commande, depuis la racine du dépôt (après ingest.py) :
    python src/mobility/echantillon.py

Résultats :
    data/echantillon/*.parquet   4 fichiers, ignorés par Git
    config/echantillon.json      effectifs et empreintes, pour vérifier la reproductibilité
    docs/echantillon.md          contrôle de l'échantillon

Principe : chaque course reçoit un numéro fixe de 0 à 99, calculé à partir de ses
caractéristiques et de la graine. On garde les numéros inférieurs au taux choisi.
Les lignes d'une même course ont le même numéro : un doublon n'est jamais séparé.
"""

import json
import sys
from pathlib import Path

import duckdb
import yaml

from audit_doublons import CLE_METIER, FICHIERS, nombre

RACINE = Path(__file__).resolve().parents[2]
DEPART = {"Yellow": "tpep_pickup_datetime", "HVFHV": "pickup_datetime"}
# Mesures comparées entre données complètes et échantillon : nom -> calcul SQL
MESURES = {
    "Yellow": {
        "Distance médiane (miles)": "median(trip_distance)",
        "Montant total médian ($)": "median(total_amount)",
        "Part des courses Flex Fare (%)": "100.0 * avg((payment_type = 0)::INT)",
        "Part des tarifs négatifs (%)": "100.0 * avg((fare_amount < 0)::INT)",
        "Part des départs à 18 h (%)": "100.0 * avg((hour(tpep_pickup_datetime) = 18)::INT)",
    },
    "HVFHV": {
        "Distance médiane (miles)": "median(trip_miles)",
        "Tarif de base médian ($)": "median(base_passenger_fare)",
        "Part des courses Uber (%)": "100.0 * avg((hvfhs_license_num = 'HV0003')::INT)",
        "Part des arrivées hors de New York (%)": "100.0 * avg((DOLocationID = 265)::INT)",
        "Part des départs à 18 h (%)": "100.0 * avg((hour(pickup_datetime) = 18)::INT)",
    },
}


def decimal(x, chiffres=3):
    return f"{x:.{chiffres}f}".replace(".", ",")


def main():
    config = yaml.safe_load((RACINE / "config/echantillon.yml").read_text(encoding="utf-8"))
    graine, taux = int(config["graine"]), {s: int(t) for s, t in config["taux"].items()}
    if any(not 1 <= t <= 100 for t in taux.values()):
        sys.exit("ERREUR : chaque taux doit être entre 1 et 100 dans config/echantillon.yml")

    dossier = RACINE / "data/echantillon"
    dossier.mkdir(parents=True, exist_ok=True)
    temporaire = RACINE / "data/tmp"
    temporaire.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect()
    con.execute(f"SET temp_directory = '{temporaire.as_posix()}'")

    fiches, comparaisons = [], []
    for (source, annee), relatif in FICHIERS.items():
        print(f"{source} mai {annee} : {taux[source]} % ...", flush=True)
        brut = (RACINE / relatif).as_posix()
        sortie = dossier / f"{source.lower()}_{annee}-05.parquet"
        partiel = sortie.with_name(sortie.name + ".part")
        cle = ", ".join(CLE_METIER[source])
        # source_fichier et source_ligne permettent de retrouver la ligne d'origine (lignage, D5).
        con.execute(f"""
            COPY (
                SELECT * EXCLUDE (file_row_number),
                       '{Path(relatif).name}' AS source_fichier,
                       file_row_number AS source_ligne,
                       {100 / taux[source]}::DOUBLE AS poids
                FROM read_parquet('{brut}', file_row_number = true)
                WHERE ('0x' || substr(md5(concat_ws('|', '{graine}', {cle})), 1, 8))::BIGINT % 100 < {taux[source]}
            ) TO '{partiel.as_posix()}' (FORMAT parquet, COMPRESSION zstd)""")
        partiel.replace(sortie)

        ech = sortie.as_posix()
        total = con.execute("SELECT count(*) FROM read_parquet(?)", [brut]).fetchone()[0]
        gardees, somme = con.execute(
            "SELECT count(*), sum(hash(source_ligne)::HUGEINT)::VARCHAR FROM read_parquet(?)", [ech]).fetchone()
        d = DEPART[source]
        jours, mini, maxi = con.execute(f"""
            WITH a AS (SELECT {d}::DATE AS jour, count(*) AS n FROM read_parquet(?) GROUP BY 1),
                 b AS (SELECT {d}::DATE AS jour, count(*) AS n FROM read_parquet(?) GROUP BY 1)
            SELECT count(b.n), min(100.0 * coalesce(b.n, 0) / a.n), max(100.0 * coalesce(b.n, 0) / a.n)
            FROM a LEFT JOIN b USING (jour)
            WHERE jour BETWEEN DATE '{annee}-05-01' AND DATE '{annee}-05-31'""", [brut, ech]).fetchone()
        doublons = con.execute(f"""
            SELECT coalesce(sum(n - 1), 0)::BIGINT FROM
                (SELECT count(*) AS n FROM read_parquet(?) GROUP BY {cle} HAVING count(*) > 1)""", [ech]).fetchone()[0]
        fiches.append({"source": source, "annee": annee, "taux": taux[source], "graine": graine, "lignes_completes": total,
                       "lignes_gardees": gardees, "jours": jours, "taux_jour_min": round(mini, 2), "taux_jour_max": round(maxi, 2),
                       "doublons": doublons, "empreinte": somme})
        calculs = ", ".join(MESURES[source].values())
        complet = con.execute(f"SELECT {calculs} FROM read_parquet(?)", [brut]).fetchone()
        partie = con.execute(f"SELECT {calculs} FROM read_parquet(?)", [ech]).fetchone()
        comparaisons += [(source, annee, m, c, p) for m, c, p in zip(MESURES[source], complet, partie)]

    chemin_json = RACINE / "config/echantillon.json"
    message = "Premier lancement : relancer la commande pour vérifier la reproductibilité."
    if chemin_json.exists():
        ancien = json.loads(chemin_json.read_text(encoding="utf-8"))
        message = ("Reproductible : exactement les mêmes courses qu'au lancement précédent." if ancien == fiches
                   else "ATTENTION : l'échantillon est différent du précédent (taux, graine ou fichiers modifiés).")
    chemin_json.write_text(json.dumps(fiches, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

    somme = sum(f["lignes_gardees"] for f in fiches)
    t = ["# Échantillon", "",
         "Fichier créé par `src/mobility/echantillon.py`. Ne pas le modifier à la main.", "",
         f"Graine : {graine}. Strates : source, année et jour. Réglages : `config/echantillon.yml`.", "",
         "## 1. Taille", "",
         "| Source | Année | Données complètes | Échantillon | Taux obtenu % | Poids |", "| --- | --- | --- | --- | --- | --- |"]
    for f in fiches:
        t.append(f"| {f['source']} | {f['annee']} | {nombre(f['lignes_completes'])} | {nombre(f['lignes_gardees'])} | "
                 f"{decimal(100 * f['lignes_gardees'] / f['lignes_completes'], 2)} | {decimal(100 / f['taux'], 2)} |")
    t += [f"| **Total** | | {nombre(sum(f['lignes_completes'] for f in fiches))} | {nombre(somme)} | | |", "",
          f"Plafond indicatif du sujet : {nombre(config['plafond'])} lignes. "
          + ("Il est respecté." if somme <= config["plafond"] else "Il est DÉPASSÉ."),
          "", "## 2. Contrôle des jours et des doublons", "",
          "| Source | Année | Jours présents sur 31 | Taux du jour le plus bas % | Taux du jour le plus haut % | Doublons gardés |",
          "| --- | --- | --- | --- | --- | --- |"]
    t += [f"| {f['source']} | {f['annee']} | {f['jours']} | {decimal(f['taux_jour_min'], 2)} | {decimal(f['taux_jour_max'], 2)} | "
          f"{nombre(f['doublons'])} |" for f in fiches]
    t += ["", "## 3. L'échantillon ressemble-t-il aux données complètes ?", "",
          "| Source | Année | Mesure | Données complètes | Échantillon | Écart |", "| --- | --- | --- | --- | --- | --- |"]
    t += [f"| {s} | {a} | {m} | {decimal(c)} | {decimal(p)} | {decimal(p - c)} |" for s, a, m, c, p in comparaisons]

    (RACINE / "docs").mkdir(exist_ok=True)
    (RACINE / "docs/echantillon.md").write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    print("\n" + "\n".join(t))
    print(f"\n{message}\nTerminé : docs/echantillon.md")


if __name__ == "__main__":
    main()
