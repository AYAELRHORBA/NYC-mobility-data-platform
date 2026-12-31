import duckdb

con = duckdb.connect("data/nyc.duckdb", read_only=True)
con.sql("""
    WITH t AS (
        SELECT source, year(depart_at) AS annee, duree_fiable, distance_fiable,
               distance_miles AS mi, date_diff('second', depart_at, arrivee_at) AS s
        FROM gold.fact_courses
    )
    SELECT source, annee,
           round(median(s) / 60, 2) AS duree_toutes,
           round(median(s) FILTER (WHERE duree_fiable) / 60, 2) AS duree_fiables,
           round(median(mi / (s / 3600.0)) FILTER (WHERE s > 0), 2) AS vitesse_toutes,
           round(median(mi / (s / 3600.0))
                 FILTER (WHERE duree_fiable AND distance_fiable AND s > 0), 2) AS vitesse_fiables
    FROM t
    GROUP BY source, annee
    ORDER BY source, annee
""").show()