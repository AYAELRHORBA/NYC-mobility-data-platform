-- Table commune : une ligne = une course, Yellow et HVFHV.
select * from {{ ref('stg_yellow') }}
union all by name
select * from {{ ref('stg_hvfhv') }}
