
    
    



select country_code
from "dbt_data"."main_intermediate"."int_downloads_enriched"
where country_code is null


