"""Nettoie Yellow et HVFHV séparément, avec les règles de config/regles.yml.

Commande, depuis la racine du dépôt (après echantillon.py) :
    python src/mobility/nettoyage.py

Résultats :
    data/silver/yellow_propre.parquet, data/silver/hvfhv_propre.parquet
    data/silver/rejets_yellow.parquet, data/silver/rejets_hvfhv.parquet
    docs/C4_regles.md         problème, règle, justification, effet, contrôle
    config/nettoyage.json     effectifs, pour vérifier la reproductibilité

Aucune valeur d'origine n'est modifiée : on ajoute seulement des colonnes.
"""

import json
import sys
from pathlib import Path

import duckdb
import yaml

from audit_doublons import CLE_METIER, nombre

RACINE = Path(__file__).resolve().parents[2]
CHAMPS_FIABLES = ["duree_fiable", "distance_fiable", "montant_fiable"]
ANNEES = (2024, 2025)
ALIAS = {
    "Yellow": {"debut": "tpep_pickup_datetime", "fin": "tpep_dropoff_datetime", "distance": "trip_distance",
               "tarif": "fare_amount", "montant": "total_amount", "flex_fare": "payment_type = 0"},
    "HVFHV": {"debut": "pickup_datetime", "fin": "dropoff_datetime", "distance": "trip_miles",
              "tarif": "base_passenger_fare", "montant": "base_passenger_fare", "flex_fare": "false"},
}


def pourcent(n, total):
    if n == 0:
        return "0"
    p = 100 * n / total
    return "< 0,001" if p < 0.001 else f"{p:.3f}".replace(".", ",")


def confiance(zone):
    """C6 : 1 à 263 = quartier connu, 265 = hors de New York, 264 = inconnu."""
    return (f"CASE WHEN {zone} BETWEEN 1 AND 263 THEN 'haute' "
            f"WHEN {zone} = 265 THEN 'moyenne' ELSE 'basse' END")


def preparer(con, source, regles):
    """Crée la vue 'travail' : colonnes d'origine, calculs utiles et résultat de chaque règle."""
    a = ALIAS[source]
    fichiers = [(RACINE / f"data/echantillon/{source.lower()}_{an}-05.parquet").as_posix() for an in ANNEES]
    colonnes = [c[0] for c in con.execute(
        "DESCRIBE SELECT * FROM read_parquet(?, union_by_name = true)", [fichiers]).fetchall()]
    cle = ", ".join(CLE_METIER[source])
    # Une ligne négative est en trop si la même course existe aussi avec un montant positif.
    paire = (f"{a['montant']} < 0 AND max({a['montant']}) OVER (PARTITION BY {cle}) > 0"
             if source == "Yellow" else "false")
    con.execute(f"""
        CREATE OR REPLACE VIEW calculs AS
        SELECT *, {a['distance']} AS distance, {a['tarif']} AS tarif, {a['montant']} AS montant,
               date_diff('second', {a['debut']}, {a['fin']}) AS duree,
               coalesce({a['flex_fare']}, false) AS flex_fare,
               coalesce({paire}, false) AS paire_negative,
               substr(source_fichier, length(source_fichier) - 14, 4)::INT AS annee,
               strftime({a['debut']}, '%Y-%m') = substr(source_fichier, length(source_fichier) - 14, 7) AS dans_mois
        FROM read_parquet({fichiers}, union_by_name = true)""")
    tests = ", ".join(f"coalesce({r['condition']}, false) AS {r['id']}" for r in regles)
    con.execute(f"CREATE OR REPLACE VIEW travail AS SELECT *, {tests} FROM calculs")
    return ", ".join(f'"{c}"' for c in colonnes)


def ecrire(con, requete, nom):
    chemin = RACINE / "data/silver" / nom
    partiel = chemin.with_name(chemin.name + ".part")
    con.execute(f"COPY ({requete}) TO '{partiel.as_posix()}' (FORMAT parquet, COMPRESSION zstd)")
    partiel.replace(chemin)
    return chemin.as_posix()


def traiter(con, source, toutes_regles):
    regles = [r for r in toutes_regles if source in r["sources"]]
    rejets = [r for r in regles if r["action"] == "rejeter"]
    signalements = [r for r in regles if r["action"] == "signaler"]
    origine = preparer(con, source, regles)

    rejetee = " OR ".join(r["id"] for r in rejets)
    # Le motif est la première règle vraie : une ligne n'est comptée qu'une fois dans les rejets.
    motif = "CASE " + " ".join(f"WHEN {r['id']} THEN '{r['id']}'" for r in rejets) + " END"
    fiables = ", ".join(
        "NOT (" + (" OR ".join(r["id"] for r in signalements if champ in r["champs"]) or "false") + f") AS {champ}"
        for champ in CHAMPS_FIABLES)

    propre = ecrire(con, f"""
        SELECT {origine}, annee, {fiables},
               {confiance('PULocationID')} AS confiance_depart, {confiance('DOLocationID')} AS confiance_arrivee
        FROM travail WHERE NOT ({rejetee})""", f"{source.lower()}_propre.parquet")
    rejet = ecrire(con, f"SELECT {origine}, annee, {motif} AS motif FROM travail WHERE {rejetee}",
                   f"rejets_{source.lower()}.parquet")

    # Effectifs
    par_annee = {}
    calculs = ", ".join(f"count(*) FILTER (WHERE {r['id']})" for r in regles)
    for an, total, n_rejets, *v in con.execute(
            f"SELECT annee, count(*), count(*) FILTER (WHERE {rejetee}), {calculs} FROM travail GROUP BY 1 ORDER BY 1").fetchall():
        par_annee[an] = {"total": total, "rejets": n_rejets, "regles": dict(zip([r["id"] for r in regles], v))}
    gardees = dict(con.execute("SELECT annee, count(*) FROM read_parquet(?) GROUP BY 1", [propre]).fetchall())
    motifs = {}
    for an, m, n in con.execute("SELECT annee, motif, count(*) FROM read_parquet(?) GROUP BY 1, 2 ORDER BY 1, 2", [rejet]).fetchall():
        motifs.setdefault(an, {})[m] = n
    zones = con.execute("""
        SELECT annee, CASE WHEN 'basse' IN (confiance_depart, confiance_arrivee) THEN 'basse'
                           WHEN 'moyenne' IN (confiance_depart, confiance_arrivee) THEN 'moyenne' ELSE 'haute' END, count(*)
        FROM read_parquet(?) GROUP BY 1, 2""", [propre]).fetchall()
    fiable = {an: v for an, *v in con.execute(
        "SELECT annee, " + ", ".join(f"count(*) FILTER (WHERE NOT {c})" for c in CHAMPS_FIABLES)
        + " FROM read_parquet(?) GROUP BY 1", [propre]).fetchall()}

    # Contrôles sur la table propre, relue depuis le disque
    a = ALIAS[source]
    cle = ", ".join(CLE_METIER[source])
    controles = {}
    duree = f"date_diff('second', {a['debut']}, {a['fin']})"
    mois = f"strftime({a['debut']}, '%Y-%m') <> annee || '-05'"
    vitesse = f"{duree} > 0 AND {a['distance']} / ({duree} / 3600.0) > 100"
    tests = {"R02": mois, "R03": f"{duree} < 0", "R04": f"{duree} > 86400",
             "R05": f"{duree} = 0 AND duree_fiable", "R06": f"{a['distance']} <= 0 AND distance_fiable",
             "R07": f"{vitesse} AND (duree_fiable OR distance_fiable)", "R08": f"{a['montant']} < 0 AND montant_fiable"}
    valeurs = con.execute("SELECT " + ", ".join(f"count(*) FILTER (WHERE {t})" for t in tests.values())
                          + " FROM read_parquet(?)", [propre]).fetchone()
    controles.update(zip(tests, valeurs))
    if source == "Yellow":
        controles["R01"] = con.execute(f"""
            SELECT count(*) FROM (SELECT 1 FROM read_parquet(?) GROUP BY {cle}
            HAVING min({a['montant']}) < 0 AND max({a['montant']}) > 0)""", [propre]).fetchone()[0]
    return {"annees": {an: {**par_annee[an], "gardees": gardees.get(an, 0), "motifs": motifs.get(an, {}),
                            "zones": {z: n for x, z, n in zones if x == an},
                            "non_fiables": dict(zip(CHAMPS_FIABLES, fiable[an]))} for an in par_annee},
            "controles": controles}


def main():
    regles = yaml.safe_load((RACINE / "config/regles.yml").read_text(encoding="utf-8"))["regles"]
    (RACINE / "data/silver").mkdir(parents=True, exist_ok=True)
    temporaire = RACINE / "data/tmp"
    temporaire.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect()
    con.execute(f"SET temp_directory = '{temporaire.as_posix()}'")
    con.execute("SET preserve_insertion_order = false")

    res = {}
    for source in ("Yellow", "HVFHV"):
        print(f"Nettoyage de {source} ...", flush=True)
        res[source] = traiter(con, source, regles)

    t = ["# C4 et C6. Règles de nettoyage", "",
         "Fichier créé par `src/mobility/nettoyage.py` à partir de `config/regles.yml`. Ne pas le modifier à la main.", "",
         "Les effectifs portent sur l'échantillon. Une course peut être concernée par plusieurs règles.", "",
         "## 1. Règles et effets", "",
         "| Règle | Problème | Action | Justification | Source | Effet 2024 | % | Effet 2025 | % | Contrôle après nettoyage |",
         "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |"]
    ok = True
    for r in regles:
        for source in r["sources"]:
            effets = []
            for an in ANNEES:
                x = res[source]["annees"][an]
                effets.append(f"{nombre(x['regles'][r['id']])} | {pourcent(x['regles'][r['id']], x['total'])}")
            reste = res[source]["controles"].get(r["id"])
            ok = ok and not reste
            controle = "Aucun changement" if reste is None else (
                "0 cas restant" if reste == 0 else f"ERREUR : {nombre(reste)} cas restants")
            action = r["action"].capitalize() + (" (" + ", ".join(f"`{c}`" for c in r["champs"]) + ")" if "champs" in r else "")
            t.append(f"| {r['id']} | {r['probleme']} | {action} | {r['justification']} | {source} | {effets[0]} | {effets[1]} | {controle} |")

    t += ["", "## 2. Bilan des lignes", "",
          "| Source | Année | Échantillon | Gardées | Rejetées | % rejeté | Gardées + rejetées = échantillon ? |",
          "| --- | --- | --- | --- | --- | --- | --- |"]
    for source, r in res.items():
        for an, x in r["annees"].items():
            juste = x["gardees"] + sum(x["motifs"].values()) == x["total"]
            ok = ok and juste
            t.append(f"| {source} | {an} | {nombre(x['total'])} | {nombre(x['gardees'])} | {nombre(x['rejets'])} | "
                     f"{pourcent(x['rejets'], x['total'])} | {'Oui' if juste else 'NON'} |")
    t += ["", "Rejets par motif (première règle vraie) :", ""]
    for source, r in res.items():
        for an, x in r["annees"].items():
            t.append(f"- {source} {an} : " + (", ".join(f"{m} = {nombre(n)}" for m, n in x["motifs"].items()) or "aucun") + ".")
    t += ["", "## 3. Informations signalées dans les tables propres", "",
          "| Source | Année | Durée non fiable | Distance non fiable | Montant non fiable |", "| --- | --- | --- | --- | --- |"]
    for source, r in res.items():
        for an, x in r["annees"].items():
            t.append(f"| {source} | {an} | " + " | ".join(
                f"{nombre(n)} ({pourcent(n, x['gardees'])} %)" for n in x["non_fiables"].values()) + " |")
    t += ["", "## 4. Confiance géographique (C6)", "",
          "Le niveau d'une course est le plus bas entre son départ et son arrivée.", "",
          "- Haute : zones 1 à 263, le quartier est connu.",
          "- Moyenne : zone 265, on sait que la course sort de New York, sans connaître le lieu exact.",
          "- Basse : zone 264, le lieu est inconnu.", "",
          "| Source | Année | Haute | % | Moyenne | % | Basse | % |", "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for source, r in res.items():
        for an, x in r["annees"].items():
            t.append(f"| {source} | {an} | " + " | ".join(
                f"{nombre(x['zones'].get(z, 0))} | {pourcent(x['zones'].get(z, 0), x['gardees'])}" for z in ("haute", "moyenne", "basse")) + " |")

    (RACINE / "docs/C4_regles.md").write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    fiche = json.loads(json.dumps(res))
    chemin = RACINE / "config/nettoyage.json"
    message = "Premier lancement : relancer la commande pour vérifier la reproductibilité."
    if chemin.exists():
        message = ("Reproductible : mêmes effectifs qu'au lancement précédent."
                   if json.loads(chemin.read_text(encoding="utf-8")) == fiche
                   else "ATTENTION : effectifs différents du lancement précédent (règles ou échantillon modifiés).")
    chemin.write_text(json.dumps(fiche, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("\n" + "\n".join(t))
    print(f"\n{message}")
    print("Contrôles : " + ("tous réussis." if ok else "ÉCHEC, voir le tableau."))
    print("Terminé : docs/C4_regles.md")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
