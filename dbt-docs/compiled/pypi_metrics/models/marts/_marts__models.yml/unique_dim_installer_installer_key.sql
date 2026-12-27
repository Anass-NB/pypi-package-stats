
    
    

select
    installer_key as unique_field,
    count(*) as n_records

from "dbt_data"."main_marts"."dim_installer"
where installer_key is not null
group by installer_key
having count(*) > 1


