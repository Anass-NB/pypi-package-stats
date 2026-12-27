
    
    

with all_values as (

    select
        traffic_type as value_field,
        count(*) as n_records

    from "dbt_data"."main_intermediate"."int_installer_classified"
    group by traffic_type

)

select *
from all_values
where value_field not in (
    'interactive','ci','mirror','build_system','automated','scripted','other','unknown'
)


