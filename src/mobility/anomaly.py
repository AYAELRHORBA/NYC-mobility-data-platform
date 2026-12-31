"""Détection d'anomalies (F2) et tirage des 200 cas à annoter (F3).

Lit gold.fact_courses en lecture seule. N'écrase jamais un fichier d'annotation.
À lancer depuis la racine du dépôt.
"""
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd
from sklearn.ensemble import IsolationForest

GRAINE = 42
TAILLE = 500_000        # courses étudiées par service
TAUX_ALERTE = 0.01      # même volume d'alertes pour les deux méthodes
PAR_STRATE = 25         # 4 strates x 2 services x 25 = 200 cas
VARIABLES = ["distance_miles", "duree_min", "vitesse_mph", "prix_par_mile", "heure"]
SERVICES = {"yellow": "yellow%", "hvfhv": "fhvhv%"}
DOSSIER = Path("annotations")


def charger(con, motif):
    return con.execute(f"""
        SELECT course_id, distance_miles, duree_min, vitesse_mph, heure,
               montant_hors_pourboire,
               montant_hors_pourboire / distance_miles AS prix_par_mile
        FROM gold.fact_courses
        WHERE source_fichier LIKE ? AND duree_fiable AND distance_fiable
              AND montant_fiable AND distance_miles > 0
        ORDER BY hash(course_id), course_id
        LIMIT {TAILLE}
    """, [motif]).df().dropna().reset_index(drop=True)


def score_iqr(x):
    """Plus grand écart hors des quartiles, en nombre d'IQR."""
    q1, q3 = x.quantile(0.25), x.quantile(0.75)
    iqr = (q3 - q1).replace(0, 1)
    ecart = np.maximum(q1 - x, x - q3).clip(lower=0)
    return (ecart / iqr).max(axis=1)


def alertes(score):
    rang = score.rank(method="first", ascending=False)
    return rang <= int(len(score) * TAUX_ALERTE)


def main():
    sorties = [DOSSIER / n for n in ("cas_m1.csv", "cas_m2.csv", "cle_ne_pas_ouvrir.csv")]
    if any(f.exists() for f in sorties):
        raise SystemExit("Des cas existent déjà dans annotations/ : arrêt sans rien écraser.")

    con = duckdb.connect("data/nyc.duckdb", read_only=True)
    cas = []
    for service, motif in SERVICES.items():
        df = charger(con, motif)
        if df.empty:
            raise SystemExit(f"Aucune course trouvée pour {service}.")
        x = df[VARIABLES].astype(float)
        modele = IsolationForest(n_estimators=200, max_samples=256, random_state=GRAINE)
        df["score_if"] = -modele.fit(x).score_samples(x)
        df["score_iqr"] = score_iqr(x)
        df["alerte_if"] = alertes(df["score_if"])
        df["alerte_iqr"] = alertes(df["score_iqr"])
        df["service"] = service
        print(f"{service} : {len(df)} courses, {df['alerte_if'].sum()} alertes par méthode, "
              f"{(df['alerte_if'] & df['alerte_iqr']).sum()} communes")

        for (a, b), strate in df.groupby(["alerte_if", "alerte_iqr"]):
            n = min(PAR_STRATE, len(strate))
            tirage = strate.sample(n=n, random_state=GRAINE)
            cas.append(tirage.assign(poids=len(strate) / n))

    cas = pd.concat(cas).sample(frac=1, random_state=GRAINE).reset_index(drop=True)
    cas["cas"] = range(1, len(cas) + 1)

    vue = cas[["cas", "service", "distance_miles", "duree_min", "vitesse_mph",
               "montant_hors_pourboire", "prix_par_mile", "heure"]].round(2)
    vue = vue.assign(etiquette="", commentaire="")
    double = vue.groupby("service").sample(n=25, random_state=GRAINE).sort_values("cas")

    DOSSIER.mkdir(exist_ok=True)
    options = {"index": False, "sep": ";", "decimal": ",", "encoding": "utf-8-sig"}
    vue.to_csv(sorties[0], **options)
    double.to_csv(sorties[1], **options)
    cas[["cas", "course_id", "service", "score_if", "score_iqr",
         "alerte_if", "alerte_iqr", "poids"]].to_csv(sorties[2], index=False)
    print(f"{len(vue)} cas pour M1, {len(double)} pour M2.")


if __name__ == "__main__":
    main()