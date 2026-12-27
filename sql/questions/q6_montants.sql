-- Q6. Comment le montant payé (hors pourboire) évolue-t-il, et quelle part des courses paie le péage CBD ?
select
    f.source,
    d.annee,
    round(median(f.montant_hors_pourboire) filter (where f.montant_fiable), 2) as montant_median_usd,
    round(median(f.montant_hors_pourboire / f.distance_miles)
          filter (where f.montant_fiable and f.distance_fiable and f.distance_miles > 0), 2) as usd_par_mile_median,
    case when d.annee >= 2025 then
        round(100.0 * sum(f.poids) filter (where f.peage_cbd > 0) / sum(f.poids), 2)
    end as courses_avec_peage_cbd_pct
from gold.fact_courses as f
join gold.dim_date as d using (date_id)
group by 1, 2
order by 1, 2
