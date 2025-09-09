{{ config(materialized='view') }}
with t as (
    select *, 
        date_part('year', created_date) as year,
        date_part('month', created_date) as month,
        date_part('day', created_date) as day
    from {{ ref('stg_tickets') }}
)

select
    category,
    priority,
    year,
    month,
    count(*) as ticket_count,
    avg(resolution_time_hours) as avg_resolution_time_hours
from t
group by category, priority, year, month
order by year, month