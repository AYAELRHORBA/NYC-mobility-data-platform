-- Q1. Comment le nombre de courses évolue-t-il entre mai 2024 et mai 2025, par service ?
with v as (
    select d.annee, f.source, sum(f.poids) as courses
    from gold.fact_courses as f
    join gold.dim_date as d using (date_id)
    group by 1, 2
)
select
    source,
    annee,
    courses::bigint                                                             as courses_estimees,
    round(100.0 * courses / sum(courses) over (partition by annee), 2)          as part_du_marche_pct,
    round(100.0 * (courses / lag(courses) over (partition by source order by annee) - 1), 2) as evolution_pct
from v
order by source, annee
