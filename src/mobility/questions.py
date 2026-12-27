"""Exécute les six requêtes de sql/questions/ et écrit leurs résultats (question E5).

Commande, depuis la racine du dépôt (après dbt build) :
    python src/mobility/questions.py

Résultat : docs/E5_resultats.md
"""

import sys
from pathlib import Path

import duckdb

RACINE = Path(__file__).resolve().parents[2]


def cellule(v):
    return "" if v is None else str(v)


def main():
    base = RACINE / "data/nyc.duckdb"
    if not base.exists():
        sys.exit("ERREUR : data/nyc.duckdb introuvable. Lancer d'abord dbt build.")
    requetes = sorted((RACINE / "sql/questions").glob("q*.sql"))
    texte = ["# E5. Résultats des six questions", "",
             "Fichier créé par `src/mobility/questions.py`. Ne pas le modifier à la main.", "",
             "Volumes estimés avec `sum(poids)`."]
    vides = []
    with duckdb.connect(str(base), read_only=True) as con:
        for chemin in requetes:
            sql = chemin.read_text(encoding="utf-8")
            titre = sql.splitlines()[0].lstrip("- ")
            curseur = con.execute(sql)
            colonnes = [c[0] for c in curseur.description]
            lignes = curseur.fetchall()
            if not lignes:
                vides.append(chemin.name)
            texte += ["", f"## {titre}", "", f"Requête : `sql/questions/{chemin.name}`", "",
                      "| " + " | ".join(colonnes) + " |", "| " + " | ".join("---" for _ in colonnes) + " |"]
            texte += ["| " + " | ".join(cellule(v) for v in ligne) + " |" for ligne in lignes]
    (RACINE / "docs/E5_resultats.md").write_text("\n".join(texte) + "\n", encoding="utf-8", newline="\n")
    print(f"{len(requetes)} requêtes exécutées -> docs/E5_resultats.md")
    if vides:
        print("ATTENTION, résultat vide : " + ", ".join(vides))
    return 1 if vides or len(requetes) != 6 else 0


if __name__ == "__main__":
    sys.exit(main())
