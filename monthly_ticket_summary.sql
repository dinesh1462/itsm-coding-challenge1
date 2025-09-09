{{ config(materialized='table') }}
with t as (
    select
        date_trunc('month', created_date) as month,
        resolution_time_hours,
        case when status in ('closed','resolved','closed - resolved') then 1 else 0 end as is_closed
    from {{ ref('stg_tickets') }}
)

select
    month,
    count(*) as tickets_in_month,
    avg(resolution_time_hours) as avg_resolution_time_hours,
    (sum(is_closed)::float / nullif(count(*),0)) as closure_rate
from t
group by month
order by month