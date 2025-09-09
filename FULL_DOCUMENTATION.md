# Documentation: ITSM Coding Challenge - Complete Submission

## Objective
Process ServiceNow ticket data, transform it, and create a dashboard to surface service delivery performance metrics.

## Files included
- `airflow/dags/itsm_dag.py` - Orchestration DAG (ingest -> dbt -> validate).
- `dbt_project/` - DBT project (staging + marts).
- `superset/itsm_dashboard_placeholder.json` - Dashboard export placeholder.
- `README.md` - Quickstart and run instructions.

## DBT Models (explanation)
1. `stg_tickets` (models/staging/stg_tickets.sql)
   - Cleans raw data:
     - Removes duplicates (based on ticket_id).
     - Normalizes text fields.
     - Attempts to cast date strings to timestamps.
     - Fills `resolution_time_hours` where missing by difference between created and resolved.

2. `avg_resolution_by_category_priority` (models/marts/avg_resolution_by_category_priority.sql)
   - Calculates average resolution time grouped by category and priority and includes year/month/day partitions.

3. `closure_rate_by_group` (models/marts/closure_rate_by_group.sql)
   - Computes closure_rate = closed_tickets / total_tickets per assigned_group.

4. `monthly_ticket_summary` (models/marts/monthly_ticket_summary.sql)
   - Aggregated monthly metrics: ticket count, average resolution time, closure rate.

## Airflow DAG
- `itsm_pipeline_daily` is scheduled to run daily.
- Steps:
  1. Ingest CSV into Postgres (placeholder script).
  2. Trigger DBT (`dbt run`).
  3. Run DBT tests (`dbt test`) to validate.
- Recommendations:
  - Use Airflow connections for Postgres.
  - Use environment variables or Airflow Variables for secrets.

## Superset Dashboard
- Charts to build:
  - Ticket Volume Trends (line chart per day).
  - Avg Resolution Time by Category (bar chart).
  - Closure Rate by Assigned Group (pie chart).
  - Ticket Backlog table filtered by Priority.
- Add filters: week, Category, Priority.

## Assumptions & Notes
- `raw.tickets` table should exist in Postgres before dbt runs.
- Status values considered closed: `closed`, `resolved`, `closed - resolved`. Update as necessary.
- Date parsing uses `try_cast`; you may need to adapt to your DB engine's functions.

## Next steps (recommended improvements)
- Add dbt sources and tests (schema tests, unique, not_null).
- Add Airflow XCom checks to assert dbt run success.
- Add more Superset visualizations (heatmaps, SLA attainment).
- Add CICD: run dbt and Airflow tests in GitHub Actions.