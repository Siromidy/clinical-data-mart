with source as (
    select * from {{ source('main', 'raw_departments') }}
),
transformed as (
    select
        dept_id,
        dept_name,
        dept_type,
        current_timestamp as loaded_at
    from source
)
select * from transformed
