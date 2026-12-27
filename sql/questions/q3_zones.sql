-- Q3. Quelles sont les 10 principales zones de départ de chaque service ?
-- Les zones 264 (inconnue) et 265 (hors New York) sont exclues du classement.
with v as (
    select f.source, d.annee, f.zone_depart_id, sum(f.poids) as courses
    from gold.fact_courses as f
    join gold.dim_date as d using (date_id)
    group by 1, 2, 3
),
classement as (
    select
        *,
        100.0 * courses / sum(courses) over (partition by source, annee) as part_pct,
        row_number() over (
            partition by source, annee
            order by (zone_depart_id in (264, 265)), courses desc, zone_depart_id
        ) as rang
    from v
)
select c.source, c.annee, c.rang, z.arrondissement, z.zone,
       c.courses::bigint as courses_estimees, round(c.part_pct, 2) as part_pct
from classement as c
join gold.dim_zone as z on z.zone_id = c.zone_depart_id
where c.rang <= 10 and c.zone_depart_id not in (264, 265)
order by c.source, c.annee, c.rang
