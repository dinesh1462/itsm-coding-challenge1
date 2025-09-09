from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator
import logging
import subprocess

default_args = {
    "owner": "data-engineer",
    "depends_on_past": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

def trigger_dbt_models(**context):
    # Example: run dbt command. Requires dbt installed and configured.
    # This function will call `dbt run --profiles-dir /path/to/profiles`
    import subprocess
    cmd = ["dbt", "run", "--project-dir", "/opt/dbt_project"]
    logging.info("Running: %s", " ".join(cmd))
    subprocess.check_call(cmd)

with DAG(
    dag_id="itsm_pipeline_daily",
    default_args=default_args,
    description="Ingest CSV -> Postgres -> dbt transformations -> validate",
    schedule_interval=timedelta(days=1),
    start_date=datetime(2025, 1, 1),
    catchup=False,
    max_active_runs=1,
) as dag:

    ingest_csv = BashOperator(
        task_id="ingest_csv_to_postgres",
        bash_command=(
            "echo 'Ingest step placeholder - replace with psql or custom script' && "
            "python /opt/airflow/scripts/ingest_csv_to_postgres.py"
        ),
    )

    run_dbt = PythonOperator(
        task_id="run_dbt_models",
        python_callable=trigger_dbt_models,
    )

    validate_dbt = BashOperator(
        task_id="validate_dbt",
        bash_command=(
            "dbt test --project-dir /opt/dbt_project || (echo 'dbt tests failed' && exit 1)"
        ),
    )

    ingest_csv >> run_dbt >> validate_dbt