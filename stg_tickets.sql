{{ config(materialized='table') }}
with raw as (
    select
        ticket_id,
        category,
        sub_category,
        priority,
        created_date,
        resolved_date,
        status,
        assigned_group,
        technician,
        resolution_time_hours,
        customer_impact
    from {{ source('raw', 'tickets') }}
),

dedup as (
    select distinct on (ticket_id) *
    from raw
    order by ticket_id, created_date desc
),

clean as (
    select
        ticket_id,
        lower(nullif(category, '')) as category,
        lower(nullif(sub_category, '')) as sub_category,
        upper(nullif(priority, '')) as priority,
        try_cast(created_date as timestamp) as created_date,
        try_cast(resolved_date as timestamp) as resolved_date,
        lower(status) as status,
        assigned_group,
        technician,
        coalesce(resolution_time_hours, datediff('hour', created_date, resolved_date)) as resolution_time_hours,
        customer_impact
    from dedup
)

select * from clean