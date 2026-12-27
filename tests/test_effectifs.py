"""Compare la table finale aux effectifs annoncés par le membre 1 (docs/C4_regles.md).

À lancer après dbt build, avec l'échantillon par défaut (Yellow 50 %, HVFHV 20 %).
"""

from pathlib import Path

import duckdb
import pytest

BASE = Path(__file__).resolve().parents[1] / "data/nyc.duckdb"

ATTENDU = [  # source, année, lignes, sum(poids)
    ("HVFHV", 2024, 4_140_235, 20_701_175),
    ("HVFHV", 2025, 4_217_395, 21_086_975),
    ("Yellow", 2024, 1_839_816, 3_679_632),
    ("Yellow", 2025, 2_261_325, 4_522_650),
]


@pytest.mark.skipif(not BASE.exists(), reason="lancer dbt build d'abord")
def test_effectifs():
    with duckdb.connect(str(BASE), read_only=True) as con:
        obtenu = con.execute("""
            SELECT f.source, d.annee, count(*), sum(f.poids)::BIGINT
            FROM gold.fact_courses AS f JOIN gold.dim_date AS d USING (date_id)
            GROUP BY 1, 2 ORDER BY 1, 2""").fetchall()
    assert obtenu == ATTENDU
