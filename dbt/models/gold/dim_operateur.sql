select distinct
    md5(concat_ws('|', source, operateur_code)) as operateur_id,
    source,
    operateur_code,
    operateur
from {{ ref('courses') }}
