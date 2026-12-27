
    
    



select downloaded_at
from "dbt_data"."main_staging"."stg_pypi__downloads"
where downloaded_at is null


