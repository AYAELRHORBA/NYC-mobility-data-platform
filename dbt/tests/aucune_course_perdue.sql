-- Échoue si la table de faits ne contient pas exactement les courses des deux tables propres.
with attendu as (
    select 'Yellow' as source, count(*) as n, sum(poids) as p
    from read_parquet('{{ var("silver_dir") }}/yellow_propre.parquet')
    union all
    select 'HVFHV', count(*), sum(poids)
    from read_parquet('{{ var("silver_dir") }}/hvfhv_propre.parquet')
),
obtenu as (
    select source, count(*) as n, sum(poids) as p
    from {{ ref('fact_courses') }}
    group by source
)
select *
from attendu
full join obtenu using (source)
where attendu.n is distinct from obtenu.n
   or attendu.p is distinct from obtenu.p
