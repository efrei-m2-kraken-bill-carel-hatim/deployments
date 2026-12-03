from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='45 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:bec785a54b93befa9fc41852ccce7b8dc551cfcc'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/efrei-m2-kraken-bill-carel-hatim/kraken-bootstrap:bec785a54b93befa9fc41852ccce7b8dc551cfcc@sha256:acb89b50b3c187dc2b9acc109b2d690ebde1eecdfb26d7ff85ced663ea52c23d',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
