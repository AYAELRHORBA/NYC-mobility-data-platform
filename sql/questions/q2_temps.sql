-- Q2. Quand la demande est-elle la plus forte, en semaine et le week-end ?
-- Moyenne de courses par heure et par jour, pour comparer 5 jours ouvrés et 2 jours de week-end.
with jours as (
    select annee, week_end, count(*) as nb_jours
    from gold.dim_date
    group by 1, 2
)
select
    f.source,
    d.annee,
    case when d.week_end then 'Week-end' else 'Semaine' end as type_jour,
    f.heure,
    round(sum(f.poids) / any_value(j.nb_jours))::bigint     as courses_par_jour
from gold.fact_courses as f
join gold.dim_date as d using (date_id)
join jours as j on j.annee = d.annee and j.week_end = d.week_end
group by f.source, d.annee, d.week_end, f.heure
order by f.source, d.annee, type_jour, f.heure
