
    
    



select traffic_type
from "dbt_data"."main_intermediate"."int_downloads_enriched"
where traffic_type is null


