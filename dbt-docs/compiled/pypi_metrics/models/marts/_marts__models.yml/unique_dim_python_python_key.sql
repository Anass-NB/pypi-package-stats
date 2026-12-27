
    
    

select
    python_key as unique_field,
    count(*) as n_records

from "dbt_data"."main_marts"."dim_python"
where python_key is not null
group by python_key
having count(*) > 1


