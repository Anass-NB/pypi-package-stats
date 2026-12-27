
    
    

select
    version_key as unique_field,
    count(*) as n_records

from "dbt_data"."main_marts"."dim_project_version"
where version_key is not null
group by version_key
having count(*) > 1


