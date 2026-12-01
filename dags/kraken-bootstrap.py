from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:1e10603cfa7e2aebc3cc0a0b745306746d45214a'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/bill-padonou/kraken-bootstrap:1e10603cfa7e2aebc3cc0a0b745306746d45214a',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
