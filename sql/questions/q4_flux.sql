-- Q4. Quels flux entre arrondissements dominent ?
-- "Unknown" et "N/A" (hors New York) restent visibles : les parts portent sur toutes les courses.
with v as (
    select f.source, d.annee,
           coalesce(f.arrondissement_depart, 'Inconnu')  as depart,
           coalesce(f.arrondissement_arrivee, 'Inconnu') as arrivee,
           sum(f.poids) as courses
    from gold.fact_courses as f
    join gold.dim_date as d using (date_id)
    group by all
),
p as (
    select *, 100.0 * courses / sum(courses) over (partition by source, annee) as part_pct
    from v
)
select source, annee, depart, arrivee, courses::bigint as courses_estimees, round(part_pct, 2) as part_pct
from p
qualify row_number() over (partition by source, annee order by courses desc, depart, arrivee) <= 8
order by source, annee, courses_estimees desc, depart, arrivee
