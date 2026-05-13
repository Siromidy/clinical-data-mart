with source as (
    select * from {{ source('main', 'raw_patients') }}
),

transformed as (
    select
        patient_id,
        first_name,
        last_name,
        first_name || ' ' || last_name as full_name,
        cast(dob as date)              as date_of_birth,
        case
            when gender = 'M' then 'Male'
            when gender = 'F' then 'Female'
            else 'Unknown'
        end                            as gender,
        state,
        current_timestamp              as loaded_at
    from source
)

select * from transformed
