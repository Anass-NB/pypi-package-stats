
    
    

with all_values as (

    select
        package_type as value_field,
        count(*) as n_records

    from "dbt_data"."main_intermediate"."int_file_parsed"
    group by package_type

)

select *
from all_values
where value_field not in (
    'bdist_wheel','sdist'
)


