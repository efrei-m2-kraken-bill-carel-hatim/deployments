from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:4b9d83157c8357d457775cea3a72f8dcc3e0b80a'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/bill-padonou/kraken-bootstrap:4b9d83157c8357d457775cea3a72f8dcc3e0b80a',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
