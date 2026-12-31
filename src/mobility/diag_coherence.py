import duckdb

F = "read_parquet('data/silver/yellow_propre.parquet')"
somme = " + ".join(f"coalesce({c}, 0)" for c in [
    "fare_amount", "extra", "mta_tax", "tip_amount", "tolls_amount", "improvement_surcharge",
    "congestion_surcharge", "Airport_fee", "cbd_congestion_fee"])

duckdb.sql(f"""
    WITH t AS (SELECT annee, VendorID, payment_type = 0 AS flex,
                      round(total_amount - ({somme}), 2) AS ecart FROM {F}),
    g AS (SELECT annee, VendorID, flex, ecart, count(*) AS n FROM t GROUP BY ALL)
    SELECT annee, VendorID, flex, ecart, n,
           round(100.0 * n / sum(n) OVER (PARTITION BY annee, VendorID, flex), 1) AS pct
    FROM g
    QUALIFY row_number() OVER (PARTITION BY annee, VendorID, flex ORDER BY n DESC) <= 3
    ORDER BY annee, VendorID, flex, n DESC
""").show(max_rows=100)