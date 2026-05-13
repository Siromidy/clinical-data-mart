with source as (
    select distinct
        icd_code,
        diagnosis_desc
    from {{ source('main', 'raw_diagnoses') }}
),
transformed as (
    select
        icd_code,
        diagnosis_desc,
        current_timestamp as loaded_at
    from source
)
select * from transformed
