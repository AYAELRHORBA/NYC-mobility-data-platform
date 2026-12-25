"""Audit B1 : compare les schémas de Yellow et HVFHV, et des deux années.

Commande, depuis la racine du dépôt (après ingest.py) :
    python src/mobility/audit_schemas.py

Résultat : docs/audit/B1_schemas.md
"""

import json
import sys
from pathlib import Path

import duckdb

RACINE = Path(__file__).resolve().parents[2]
FICHIERS = {
    ("Yellow", 2024): "yellow_tripdata_2024-05.parquet",
    ("Yellow", 2025): "yellow_tripdata_2025-05.parquet",
    ("HVFHV", 2024): "fhvhv_tripdata_2024-05.parquet",
    ("HVFHV", 2025): "fhvhv_tripdata_2025-05.parquet",
}

# Même information, noms à comparer (d'après les dictionnaires officiels).
# None : l'information n'existe pas dans cette source.
EQUIVALENCES = [
    ("Fournisseur ou plateforme", "VendorID", "hvfhs_license_num"),
    ("Début de la course", "tpep_pickup_datetime", "pickup_datetime"),
    ("Fin de la course", "tpep_dropoff_datetime", "dropoff_datetime"),
    ("Zone de départ", "PULocationID", "PULocationID"),
    ("Zone d'arrivée", "DOLocationID", "DOLocationID"),
    ("Distance en miles", "trip_distance", "trip_miles"),
    ("Durée en secondes", None, "trip_time"),
    ("Tarif de base", "fare_amount", "base_passenger_fare"),
    ("Péages", "tolls_amount", "tolls"),
    ("Pourboire", "tip_amount", "tips"),
    ("Surcharge de congestion", "congestion_surcharge", "congestion_surcharge"),
    ("Frais d'aéroport", "Airport_fee", "airport_fee"),
    ("Péage de la zone centrale", "cbd_congestion_fee", "cbd_congestion_fee"),
    ("Montant total", "total_amount", None),
    ("Mode de paiement", "payment_type", None),
    ("Nombre de passagers", "passenger_count", None),
    ("Revenu du chauffeur", None, "driver_pay"),
]

# Champs décrits dans le dictionnaire officiel mais à chercher dans les fichiers.
DICTIONNAIRE_SEUL = {"Yellow": ["request_source"], "HVFHV": []}

CODES_PAIEMENT = {
    0: "Flex Fare", 1: "Carte bancaire", 2: "Espèces", 3: "Sans frais",
    4: "Litige", 5: "Inconnu", 6: "Course annulée",
}


def nombre(n):
    return f"{n:,}".replace(",", " ")


def lire_schemas():
    """Lit les colonnes notées dans le manifeste : {(source, année): {colonne: type}}."""
    manifeste = json.loads((RACINE / "config/manifest.json").read_text(encoding="utf-8"))
    par_nom = {f["nom"]: f for f in manifeste["fichiers"]}
    return {cle: {c["nom"]: c["type"] for c in par_nom[nom]["colonnes"]} for cle, nom in FICHIERS.items()}


def comparer_annees(avant, apres):
    """Colonnes apparues, disparues, au type modifié ou à la casse modifiée."""
    casse_avant = {c.lower(): c for c in avant}
    casse_apres = {c.lower(): c for c in apres}
    return {
        "Colonnes apparues": [casse_apres[c] for c in casse_apres if c not in casse_avant],
        "Colonnes disparues": [casse_avant[c] for c in casse_avant if c not in casse_apres],
        "Types modifiés": [f"{c} ({avant[c]} → {apres[c]})" for c in avant if c in apres and avant[c] != apres[c]],
        "Casse modifiée": [f"{casse_avant[c]} → {casse_apres[c]}" for c in casse_avant
                           if c in casse_apres and casse_avant[c] != casse_apres[c]],
    }


def difference(nom_y, type_y, nom_h, type_h):
    if nom_y is None:
        return "Absent de Yellow"
    if nom_h is None:
        return "Absent de HVFHV"
    ecarts = []
    if nom_y != nom_h:
        ecarts.append("casse différente" if nom_y.lower() == nom_h.lower() else "nom différent")
    if type_y != type_h:
        ecarts.append("type différent")
    return ", ".join(ecarts).capitalize() or "Identique"


def compter_paiements():
    """Compte les codes de paiement de Yellow sur les données complètes."""
    resultats = {}
    for annee in (2024, 2025):
        chemin = RACINE / "data/bronze/yellow" / FICHIERS[("Yellow", annee)]
        with duckdb.connect() as con:
            lignes = con.execute(
                "SELECT payment_type, count(*) FROM read_parquet(?) GROUP BY 1", [str(chemin)]
            ).fetchall()
        resultats[annee] = dict(lignes)
    return resultats


def main():
    schemas = lire_schemas()
    t = ["# B1. Comparaison des schémas", "",
         "Fichier créé par `src/mobility/audit_schemas.py`. Ne pas le modifier à la main.", "",
         "## 1. Entre mai 2024 et mai 2025", "", "| | Yellow | HVFHV |", "| --- | --- | --- |"]
    t.append("| Nombre de colonnes | " + " | ".join(
        f"{len(schemas[(s, 2024)])} puis {len(schemas[(s, 2025)])}" for s in ("Yellow", "HVFHV")) + " |")
    ecarts = {s: comparer_annees(schemas[(s, 2024)], schemas[(s, 2025)]) for s in ("Yellow", "HVFHV")}
    for motif in ecarts["Yellow"]:
        t.append(f"| {motif} | " + " | ".join(
            ", ".join(f"`{c}`" for c in ecarts[s][motif]) or "Aucune" for s in ("Yellow", "HVFHV")) + " |")

    y, h = schemas[("Yellow", 2025)], schemas[("HVFHV", 2025)]
    t += ["", "## 2. Entre Yellow et HVFHV (mai 2025)", "",
          "| Information | Yellow | Type | HVFHV | Type | Différence |", "| --- | --- | --- | --- | --- | --- |"]
    for info, cy, ch in EQUIVALENCES:
        for c, schema in ((cy, y), (ch, h)):
            if c and c not in schema:
                sys.exit(f"ERREUR : la colonne {c} n'existe pas dans les fichiers. Corriger EQUIVALENCES.")
        ty, th = y.get(cy, "–"), h.get(ch, "–")
        t.append(f"| {info} | {f'`{cy}`' if cy else 'Absent'} | {ty} | {f'`{ch}`' if ch else 'Absent'} | {th} | "
                 f"{difference(cy, ty, ch, th)} |")
    for source, schema, i in (("Yellow", y, 1), ("HVFHV", h, 2)):
        vues = {e[i] for e in EQUIVALENCES}
        reste = [c for c in schema if c not in vues]
        t += ["", f"Autres colonnes propres à {source} : " + ", ".join(f"`{c}`" for c in reste) + "."]

    t += ["", "## 3. Entre le dictionnaire officiel et les fichiers", ""]
    absents = [(s, c) for s, cs in DICTIONNAIRE_SEUL.items() for c in cs
               if all(c not in schemas[(s, a)] for a in (2024, 2025))]
    t += [f"- `{c}` est décrit dans le dictionnaire {s}, mais absent des deux fichiers." for s, c in absents] or ["Aucun écart."]

    codes = compter_paiements()
    totaux = {a: sum(codes[a].values()) for a in codes}
    t += ["", "## 4. Codes de paiement", "",
          "Yellow utilise des codes dans `payment_type`. HVFHV n'a aucune colonne de mode de paiement.", "",
          "| Code | Sens | Mai 2024 | % | Mai 2025 | % |", "| --- | --- | --- | --- | --- | --- |"]
    for code in sorted(set(codes[2024]) | set(codes[2025]), key=lambda c: (c is None, c)):
        sens = "Valeur manquante" if code is None else CODES_PAIEMENT.get(code, "Code absent du dictionnaire")
        cases = " | ".join(f"{nombre(codes[a].get(code, 0))} | {100 * codes[a].get(code, 0) / totaux[a]:.2f}".replace(".", ",")
                           for a in (2024, 2025))
        t.append(f"| {'NULL' if code is None else code} | {sens} | {cases} |")

    sortie = RACINE / "docs/audit/B1_schemas.md"
    sortie.parent.mkdir(parents=True, exist_ok=True)
    sortie.write_text("\n".join(t) + "\n", encoding="utf-8", newline="\n")
    print("\n".join(t))
    print(f"\nTerminé : {sortie.relative_to(RACINE)}")


if __name__ == "__main__":
    main()
