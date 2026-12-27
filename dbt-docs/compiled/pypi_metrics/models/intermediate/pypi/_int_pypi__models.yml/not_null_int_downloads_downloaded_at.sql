
    
    



select downloaded_at
from "dbt_data"."main_intermediate"."int_downloads"
where downloaded_at is null


