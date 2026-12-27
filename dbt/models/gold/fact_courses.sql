-- Table de faits. Les valeurs non fiables sont conservées, avec leur indicateur.
with c as (
    select * from {{ ref('courses') }}
)
select
    course_id,
    depart_at::date                             as date_id,
    hour(depart_at)                             as heure,
    md5(concat_ws('|', source, operateur_code)) as operateur_id,
    source,
    zone_depart_id,
    zone_arrivee_id,
    depart_at,
    arrivee_at,
    duree_s,
    distance_miles,
    tarif_base,
    montant_hors_pourboire,
    pourboire,
    peages,
    surcharge_congestion,
    frais_aeroport,
    peage_cbd,
    mode_paiement,
    nb_passagers,
    revenu_chauffeur,
    duree_fiable,
    distance_fiable,
    montant_fiable,
    confiance_depart,
    confiance_arrivee,
    poids,
    source_fichier,
    source_ligne,
    -- C5 : variables calculées (formules dans config/mapping.yml)
    case when duree_fiable then duree_s / 60.0 end                  as duree_min,
    case when duree_fiable and distance_fiable and duree_s > 0
         then distance_miles / (duree_s / 3600.0) end               as vitesse_mph,
    case
        when hour(depart_at) < 6  then 'Nuit (0-5 h)'
        when hour(depart_at) < 10 then 'Pointe du matin (6-9 h)'
        when hour(depart_at) < 16 then 'Journée (10-15 h)'
        when hour(depart_at) < 20 then 'Pointe du soir (16-19 h)'
        else 'Soirée (20-23 h)'
    end                                                             as tranche_horaire,
    zd.arrondissement                                               as arrondissement_depart,
    za.arrondissement                                               as arrondissement_arrivee
from c
left join {{ ref('dim_zone') }} as zd on c.zone_depart_id = zd.zone_id
left join {{ ref('dim_zone') }} as za on c.zone_arrivee_id = za.zone_id
