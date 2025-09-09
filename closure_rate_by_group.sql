{{ config(materialized='view') }}

with t as (
    select *,
        case when status in ('closed', 'resolved', 'closed - resolved') then 1 else 0 end as is_closed
    from {{ ref('stg_tickets') }}
)

select
    assigned_group,
    count(*) as total_tickets,
    sum(is_closed) as closed_tickets,
    (sum(is_closed)::float / nullif(count(*),0)) as closure_rate
from t
group by assigned_group
order by closure_rate desc