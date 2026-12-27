

/*
Grain: one row per download event (no dedupe — legitimate duplicates are kept).
Adds a stable event_id: hash of the staging business columns plus a
row_number suffix so truly identical rows stay distinct.
Structural simplification: base for all narrow intermediate models.
*/

with source as (
    select * from "dbt_data"."main_staging"."stg_pypi__downloads"
),

hashed as (
    select
        source.*,
        md5(cast(coalesce(cast(downloaded_at as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(file_name as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(project_name as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(project_version as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(package_type as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(installer_name as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(installer_version as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(python_version as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(python_implementation as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(os_name as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(os_release as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(cpu_arch as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(country_code as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(tls_protocol as TEXT), '_dbt_utils_surrogate_key_null_') || '-' || coalesce(cast(tls_cipher as TEXT), '_dbt_utils_surrogate_key_null_') as TEXT)) as event_hash
    from source
),

numbered as (
    select
        hashed.*,
        row_number() over (
            partition by event_hash
            order by downloaded_at, file_name
        ) as event_dup_rank
    from hashed
)

select
    event_hash || '-' || cast(event_dup_rank as varchar) as event_id,
    event_hash,
    cast(downloaded_at as timestamp) as downloaded_at,
    cast(downloaded_at as date) as downloaded_date,
    file_name,
    project_name,
    project_version,
    package_type,
    installer_name,
    installer_version,
    python_version,
    python_implementation,
    openssl_version,
    setuptools_version,
    os_name,
    os_release,
    cpu_arch,
    distro,
    is_ci,
    country_code,
    tls_protocol,
    tls_cipher
from numbered