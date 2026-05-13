with source as (
    select * from {{ source('main', 'raw_providers') }}
),
transformed as (
    select
        provider_id,
        provider_name,
        credential,
        dept_id,
        current_timestamp as loaded_at
    from source
)
select * from transformed
