"""Contrôle des variables du modèle : corrélations et ablation. Ne modifie aucune donnée."""
from pathlib import Path

import duckdb
import numpy as np
from sklearn.ensemble import IsolationForest

from anomaly import GRAINE, SERVICES, VARIABLES, alertes, charger


def detecter(x, graine=GRAINE):
    modele = IsolationForest(n_estimators=200, max_samples=256, random_state=graine)
    return alertes(__import__("pandas").Series(-modele.fit(x).score_samples(x), index=x.index))


def main():
    con = duckdb.connect("data/nyc.duckdb", read_only=True)
    lignes = ["# Contrôle des variables", ""]
    for service, motif in SERVICES.items():
        df = charger(con, motif)
        x = df[VARIABLES].astype(float)
        base = detecter(x)

        def commun(autre):
            return f"{100 * (base & autre).sum() / base.sum():.1f} %"

        lignes += [f"## {service}", "", "### Corrélations de Spearman", ""]
        corr = x.rank().corr()
        lignes += ["| | " + " | ".join(VARIABLES) + " |", "|---" * (len(VARIABLES) + 1) + "|"]
        for v in VARIABLES:
            lignes.append(f"| {v} | " + " | ".join(f"{c:.2f}" for c in corr.loc[v]) + " |")

        lignes += ["", "### Alertes communes avec le modèle actuel", "",
                   "| Essai | Alertes communes |", "|---|---|",
                   f"| Autre graine (repère) | {commun(detecter(x, GRAINE + 1))} |"]
        for v in VARIABLES:
            lignes.append(f"| Sans {v} | {commun(detecter(x.drop(columns=v)))} |")
        angle = 2 * np.pi * x["heure"] / 24
        cyclique = x.drop(columns="heure").assign(heure_sin=np.sin(angle), heure_cos=np.cos(angle))
        lignes += [f"| Heure en sinus et cosinus | {commun(detecter(cyclique))} |", ""]
        print(f"{service} : terminé")

    texte = "\n".join(lignes)
    Path("docs/F_features.md").write_text(texte, encoding="utf-8")
    print(texte)


if __name__ == "__main__":
    main()