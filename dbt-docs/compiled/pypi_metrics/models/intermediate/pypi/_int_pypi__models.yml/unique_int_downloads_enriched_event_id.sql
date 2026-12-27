
    
    

select
    event_id as unique_field,
    count(*) as n_records

from "dbt_data"."main_intermediate"."int_downloads_enriched"
where event_id is not null
group by event_id
having count(*) > 1


