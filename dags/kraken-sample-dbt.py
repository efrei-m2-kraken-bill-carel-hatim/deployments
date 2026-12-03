from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-dbt',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:7e9419e2e92c4d2390d04adeb8350180cbcd459d'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/efrei-m2-kraken-bill-carel-hatim/kraken-sample-dbt:7e9419e2e92c4d2390d04adeb8350180cbcd459d@sha256:b671033605fdbae1016447d8cbe54ef761c14b4603e89d7f5dc5f9b98bb9d877',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
