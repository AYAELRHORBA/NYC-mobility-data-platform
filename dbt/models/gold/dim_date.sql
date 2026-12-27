select
    jour                        as date_id,
    year(jour)                  as annee,
    month(jour)                 as mois,
    day(jour)                   as jour_du_mois,
    isodow(jour)                as jour_semaine,   -- 1 = lundi, 7 = dimanche
    isodow(jour) >= 6           as week_end
from (select distinct depart_at::date as jour from {{ ref('courses') }})
