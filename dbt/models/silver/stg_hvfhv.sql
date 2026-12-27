-- HVFHV propre, renommé vers les colonnes communes (voir config/mapping.yml).
select
    md5(concat_ws('|', source_fichier, source_ligne))       as course_id,
    'HVFHV'                                                 as source,
    hvfhs_license_num                                       as operateur_code,
    case hvfhs_license_num
        when 'HV0002' then 'Juno'
        when 'HV0003' then 'Uber'
        when 'HV0004' then 'Via'
        when 'HV0005' then 'Lyft'
        else 'Inconnu'
    end                                                     as operateur,
    annee,
    pickup_datetime                                         as depart_at,
    dropoff_datetime                                        as arrivee_at,
    date_diff('second', pickup_datetime, dropoff_datetime)  as duree_s,
    PULocationID                                            as zone_depart_id,
    DOLocationID                                            as zone_arrivee_id,
    trip_miles                                              as distance_miles,
    base_passenger_fare                                     as tarif_base,
    base_passenger_fare + tolls + bcf + sales_tax + congestion_surcharge
        + airport_fee + coalesce(cbd_congestion_fee, 0)     as montant_hors_pourboire,
    tips                                                    as pourboire,
    tolls                                                   as peages,
    congestion_surcharge                                    as surcharge_congestion,
    airport_fee                                             as frais_aeroport,
    cbd_congestion_fee                                      as peage_cbd,
    null::varchar                                           as mode_paiement,
    null::bigint                                            as nb_passagers,
    driver_pay                                              as revenu_chauffeur,
    duree_fiable,
    distance_fiable,
    montant_fiable,
    confiance_depart,
    confiance_arrivee,
    poids,
    source_fichier,
    source_ligne
from read_parquet('{{ var("silver_dir") }}/hvfhv_propre.parquet')
