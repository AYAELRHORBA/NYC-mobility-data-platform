-- Q5. Distance, durée et vitesse diffèrent-elles entre les services et les années ?
-- Médianes sur les seules valeurs fiables. Le poids est constant dans un service : inutile ici.
select
    f.source,
    d.annee,
    round(median(f.distance_miles) filter (where f.distance_fiable), 2) as distance_mediane_miles,
    round(median(f.duree_min), 2)                                       as duree_mediane_min,
    round(median(f.vitesse_mph), 2)                                     as vitesse_mediane_mph
from gold.fact_courses as f
join gold.dim_date as d using (date_id)
group by 1, 2
order by 1, 2
