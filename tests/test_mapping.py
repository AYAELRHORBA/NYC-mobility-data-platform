"""Vérifie que config/mapping.yml et les deux modèles Silver ont les mêmes colonnes."""

import re
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parents[1]


def colonnes_sql(nom):
    sql = (RACINE / f"dbt/models/silver/{nom}.sql").read_text(encoding="utf-8")
    corps = sql.split("select", 1)[1].rsplit("\nfrom read_parquet", 1)[0]
    colonnes = []
    for ligne in corps.splitlines():
        alias = re.search(r"\bas\s+(\w+),?\s*$", ligne)
        simple = re.fullmatch(r"\s{4}(\w+),?", ligne)
        if alias or simple:
            colonnes.append((alias or simple).group(1))
    return colonnes


def test_mapping_complet():
    mapping = yaml.safe_load((RACINE / "config/mapping.yml").read_text(encoding="utf-8"))
    attendu = [champ["nom"] for champ in mapping["champs"]]
    assert sorted(colonnes_sql("stg_yellow")) == sorted(attendu)
    assert sorted(colonnes_sql("stg_hvfhv")) == sorted(attendu)
