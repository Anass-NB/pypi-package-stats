
WITH source AS (
    SELECT *
    FROM {{ source('external_source', 'raw_ingestr_pypi_downloads') }}
),

renamed AS (
    SELECT
        -- Timestamps
        CAST(timestamp AS TIMESTAMP) AS downloaded_at,

        -- File metadata
        file.filename AS file_name,
        file.project AS project_name,
        file.version AS project_version,
        file.type AS package_type,

        -- Installer
        details.installer.name AS installer_name,
        details.installer.version AS installer_version,

        -- Python environment
        details.python AS python_version,
        details.implementation.name AS python_implementation,
        details.openssl_version AS openssl_version,
        details.setuptools_version AS setuptools_version,

        -- Platform
        details.system.name AS os_name,
        details.system.release AS os_release,
        details.cpu AS cpu_arch,
        details.distro.name AS distro,

        -- CI
        details.ci AS is_ci,

        -- Geo / transport
        country_code,
        tls_protocol,
        tls_cipher

    FROM source
)

SELECT *
FROM renamed
