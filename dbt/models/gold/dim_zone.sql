select
    LocationID::integer as zone_id,
    Borough             as arrondissement,
    Zone                as zone,
    service_zone
from read_csv('{{ var("zones_csv") }}', header = true)
