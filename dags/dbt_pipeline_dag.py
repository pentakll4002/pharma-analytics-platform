from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.operators.python import PythonOperator

default_args = {
    "owner": "pharma-analytics",
    "depends_on_past": False,
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 2,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="pharma_dbt_pipeline",
    default_args=default_args,
    description="ETL Pipeline: CSV → Snowflake → dbt → Power BI",
    schedule_interval="0 2 * * *",   # 2:00 AM UTC = 9:00 AM VN
    start_date=datetime(2024, 1, 1),
    catchup=False,
    tags=["pharma", "dbt", "snowflake"],
) as dag:

    load_data = BashOperator(
        task_id="load_csv_to_snowflake",
        bash_command="cd /dbt && python app.py",
    )

    dbt_run = BashOperator(
        task_id="dbt_run",
        bash_command="cd /dbt && dbt run --profiles-dir /dbt --log-path /tmp/dbt_logs",
    )

    dbt_test = BashOperator(
        task_id="dbt_test",
        bash_command="cd /dbt && dbt test --profiles-dir /dbt --log-path /tmp/dbt_logs",
    )

    powerbi_refresh = BashOperator(
        task_id="trigger_powerbi_refresh",
        bash_command="echo '[PLACEHOLDER] Power BI refresh sẽ được cấu hình ở Step 4'",
    )

    load_data >> dbt_run >> dbt_test >> powerbi_refresh
