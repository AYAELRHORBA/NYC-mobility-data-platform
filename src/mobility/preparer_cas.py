"""Met les cas au format du protocole F3 de M1. Ne modifie pas les fichiers existants."""
from pathlib import Path

import duckdb
import pandas as pd

from anomaly import SERVICES, charger

DOSSIER = Path("annotations")
SORTIE = DOSSIER / "envoi"
FORMAT = {"sep": ";", "decimal": ",", "encoding": "utf-8-sig"}


def fiches(con, cas):
    """cas : colonnes id et course_id. Ajoute les informations prévues par le protocole."""
    con.register("cas", cas[["id", "course_id"]])
    return con.execute("""
        WITH zones AS (
            SELECT LocationID, Borough || ' - ' || Zone AS nom
            FROM read_csv_auto('data/bronze/zones/taxi_zone_lookup.csv')
        )
        SELECT c.id, f.source AS service, f.depart_at AS date_heure,
               d.nom AS zone_depart, a.nom AS zone_arrivee,
               round(f.distance_miles, 2) AS distance_miles,
               round(f.duree_min, 2) AS duree_min,
               round(f.vitesse_mph, 2) AS vitesse_mph,
               round(f.montant_hors_pourboire, 2) AS montant_hors_pourboire,
               f.peages, f.frais_aeroport,
               '' AS label, '' AS commentaire
        FROM cas c
        JOIN gold.fact_courses f USING (course_id)
        LEFT JOIN zones d ON d.LocationID = f.zone_depart_id
        LEFT JOIN zones a ON a.LocationID = f.zone_arrivee_id
        ORDER BY c.id
    """).df()


def main():
    if SORTIE.exists():
        raise SystemExit("annotations/envoi existe déjà : arrêt sans rien écraser.")
    con = duckdb.connect("data/nyc.duckdb", read_only=True)
    cle = pd.read_csv(DOSSIER / "cle_ne_pas_ouvrir.csv").rename(columns={"cas": "id"})
    ids_m2 = pd.read_csv(DOSSIER / "cas_m2.csv", **FORMAT)["cas"]

    # 20 cas d'essai, hors des 200
    essai = pd.concat([
        charger(con, motif).loc[lambda d: ~d["course_id"].isin(cle["course_id"])]
        .sample(n=10, random_state=43)
        for motif in SERVICES.values()
    ]).sample(frac=1, random_state=43)
    essai["id"] = [f"E{i:02d}" for i in range(1, len(essai) + 1)]

    lots = {"essai_20.csv": essai, "cas_200_m1.csv": cle,
            "cas_50_m2.csv": cle[cle["id"].isin(ids_m2)]}
    resultats = {nom: fiches(con, lot) for nom, lot in lots.items()}
    for nom, lot in lots.items():
        if len(resultats[nom]) != len(lot):
            raise SystemExit(f"{nom} : des courses sont introuvables dans Gold, rien n'est écrit.")

    SORTIE.mkdir()
    for nom, table in resultats.items():
        table.to_csv(SORTIE / nom, index=False, **FORMAT)
        print(f"{nom} : {len(table)} cas")


if __name__ == "__main__":
    main()