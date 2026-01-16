from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.python import PythonOperator


from extract.extract_csv import extract_csv
from extract.extract_web import extract_web
from extract.extract_sql import extract_sql
from transform.transform_spark import transform_data
from load.load_minio import load_to_minio

default_args = {
    "owner": "airflow",
    "retries": 2,
    "retry_delay": timedelta(minutes=2)
}

with DAG(
    dag_id="etl_pipeline_africa_techup",
    default_args=default_args,
    description="Pipeline ETL complet avec extraction, transformation et chargement",
    start_date=datetime(2025, 1, 1),
    schedule_interval="@daily",
    catchup=False
):

    extract_csv_task = PythonOperator(
        task_id="extract_csv",
        python_callable=extract_csv
    )

    extract_web_task = PythonOperator(
        task_id="extract_web",
        python_callable=extract_web
    )

    extract_sql_task = PythonOperator(
        task_id="extract_sql",
        python_callable=extract_sql
    )

    transform_task = PythonOperator(
        task_id="transform_spark",
        python_callable=transform_data
    )

    load_task = PythonOperator(
        task_id="load_minio",
        python_callable=load_to_minio
    )

    # Ordre d’exécution
    [extract_csv_task, extract_web_task, extract_sql_task] >> transform_task >> load_task
