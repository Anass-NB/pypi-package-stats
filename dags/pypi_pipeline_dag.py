import os
import subprocess
from datetime import datetime, timedelta, timezone

from airflow import DAG
from airflow.providers.standard.operators.python import PythonOperator

DBT_DIR = "/usr/local/airflow/transform/pypi_metrics"


def resolve_window(context):
    """Manual runs can pass {"start_date": "YYYY-MM-DD", "end_date": "YYYY-MM-DD"} in Trigger JSON."""
    dag_run = context.get("dag_run")
    conf = (dag_run.conf or {}) if dag_run else {}
    if conf.get("start_date") and conf.get("end_date"):
        return conf["start_date"], conf["end_date"]
    return (
        context["data_interval_start"].strftime("%Y-%m-%d"),
        context["data_interval_end"].strftime("%Y-%m-%d"),
    )


def run_ingest(**context):
    from ingestion.models import PypiJobParameters
    from ingestion.pipeline import main as run_pipeline

    start, end = resolve_window(context)
    context["ti"].xcom_push(key="start_date", value=start)
    context["ti"].xcom_push(key="end_date", value=end)

    params = PypiJobParameters(
        start_date=start,
        end_date=end,
        pypi_project=os.environ["PYPI_PROJECT"],
        database_name=os.environ["DATABASE_NAME"],
        table_name=os.environ["TABLE_NAME"],
        gcp_project=os.environ["GCP_PROJECT"],
        timestamp_column=os.environ.get("TIMESTAMP_COLUMN", "timestamp"),
        destination=os.environ.get("DESTINATION", "md"),
        skip_bigquery=False,
        s3_path=None,
        aws_profile=None,
        dbt_duckdb_path=None,
        dbt_database=None,
        dbt_schema=None,
        local_csv_path=None,
    )
    run_pipeline(params)


def run_dbt(**context):
    ti = context["ti"]
    start = ti.xcom_pull(task_ids="ingest_pypi_downloads", key="start_date")
    end = ti.xcom_pull(task_ids="ingest_pypi_downloads", key="end_date")

    subprocess.run(
        ["dbt", "deps", "--project-dir", DBT_DIR, "--profiles-dir", DBT_DIR],
        check=True,
    )

    vars_json = '{"START_DATE": "%s", "END_DATE": "%s"}' % (start, end)
    subprocess.run(
        [
            "dbt", "build",
            "--project-dir", DBT_DIR,
            "--profiles-dir", DBT_DIR,
            "--target", "prod",
            "--vars", vars_json,
        ],
        check=True,
    )


with DAG(
    dag_id="pypi_downloads_daily",
    description="Ingest PyPI downloads from BigQuery into MotherDuck, then run dbt build",
    schedule="0 6 * * *",
    start_date=datetime(2026, 12, 1, tzinfo=timezone.utc),
    catchup=False,
    max_active_runs=1,
    default_args={
        "owner": "anass",
        "retries": 2,
        "retry_delay": timedelta(minutes=5),
    },
    tags=["pypi", "motherduck", "dbt"],
) as dag:
    ingest = PythonOperator(
        task_id="ingest_pypi_downloads",
        python_callable=run_ingest,
    )

    dbt_build = PythonOperator(
        task_id="dbt_build",
        python_callable=run_dbt,
    )

    ingest >> dbt_build