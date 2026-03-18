from __future__ import annotations

from datetime import datetime

from airflow import DAG
from airflow.operators.python import PythonOperator

from etl.pipeline import run_pipeline


with DAG(
    dag_id="tech_trends_etl",
    start_date=datetime(2025, 1, 1),
    schedule="0 9 * * *",
    catchup=False,
    default_args={"owner": "airflow"},
    tags=["etl", "tech-trends"],
) as dag:
    run = PythonOperator(
        task_id="run_pipeline",
        python_callable=run_pipeline,
    )

