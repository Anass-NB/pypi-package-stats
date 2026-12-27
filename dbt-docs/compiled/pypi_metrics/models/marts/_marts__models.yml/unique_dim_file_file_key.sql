
    
    

select
    file_key as unique_field,
    count(*) as n_records

from "dbt_data"."main_marts"."dim_file"
where file_key is not null
group by file_key
having count(*) > 1


