from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-sample-dbt',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:37d137aa5fc716bf993e1922fd1ac73d5c6ac0dd'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/efrei-m2-kraken-bill-carel-hatim/kraken-sample-dbt:37d137aa5fc716bf993e1922fd1ac73d5c6ac0dd@sha256:dbf6256028c5336773bda3ebaed504af9610a2b82ede9bdf81d3638e2b74dd08',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
