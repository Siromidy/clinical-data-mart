with encounters as (
    select * from {{ source('main', 'raw_encounters') }}
),
diagnoses as (
    select
        encounter_id,
        icd_code,
        diagnosis_seq
    from {{ source('main', 'raw_diagnoses') }}
    where diagnosis_seq = 1
),
final as (
    select
        e.encounter_id,
        e.patient_id,
        e.provider_id,
        e.dept_id,
        d.icd_code                            as primary_icd_code,
        cast(e.admit_dt as timestamp)         as admit_dt,
        cast(e.discharge_dt as timestamp)     as discharge_dt,
        e.encounter_type,
        datediff('hour',
            cast(e.admit_dt as timestamp),
            cast(e.discharge_dt as timestamp)
        )                                     as length_of_stay_hours,
        current_timestamp                     as loaded_at
    from encounters e
    left join diagnoses d on e.encounter_id = d.encounter_id
)
select * from final
