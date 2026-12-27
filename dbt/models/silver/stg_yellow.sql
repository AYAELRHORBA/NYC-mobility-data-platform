-- Yellow propre, renommé vers les colonnes communes (voir config/mapping.yml).
select
    md5(concat_ws('|', source_fichier, source_ligne))       as course_id,
    'Yellow'                                                as source,
    VendorID::varchar                                       as operateur_code,
    case VendorID
        when 1 then 'Creative Mobile Technologies'
        when 2 then 'Curb Mobility'
        when 6 then 'Myle'
        when 7 then 'Helix'
        else 'Inconnu'
    end                                                     as operateur,
    annee,
    tpep_pickup_datetime                                    as depart_at,
    tpep_dropoff_datetime                                   as arrivee_at,
    date_diff('second', tpep_pickup_datetime, tpep_dropoff_datetime) as duree_s,
    PULocationID                                            as zone_depart_id,
    DOLocationID                                            as zone_arrivee_id,
    trip_distance                                           as distance_miles,
    fare_amount                                             as tarif_base,
    total_amount - tip_amount                               as montant_hors_pourboire,
    tip_amount                                              as pourboire,
    tolls_amount                                            as peages,
    congestion_surcharge                                    as surcharge_congestion,
    Airport_fee                                             as frais_aeroport,
    cbd_congestion_fee                                      as peage_cbd,
    case payment_type
        when 0 then 'Flex Fare'
        when 1 then 'Carte bancaire'
        when 2 then 'Espèces'
        when 3 then 'Sans frais'
        when 4 then 'Litige'
        when 5 then 'Inconnu'
        when 6 then 'Course annulée'
    end                                                     as mode_paiement,
    passenger_count                                         as nb_passagers,
    null::double                                            as revenu_chauffeur,
    duree_fiable,
    distance_fiable,
    montant_fiable,
    confiance_depart,
    confiance_arrivee,
    poids,
    source_fichier,
    source_ligne
from read_parquet('{{ var("silver_dir") }}/yellow_propre.parquet')
