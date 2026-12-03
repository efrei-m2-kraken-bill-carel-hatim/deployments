from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:708e851e235eb3f7a59ef434458dd76cfd15bc53'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/efrei-m2-kraken-bill-carel-hatim/kraken-bootstrap:708e851e235eb3f7a59ef434458dd76cfd15bc53@sha256:d82be711370fe65fd320f5ef41d407acd3a379e6b4c22c3e8264aa971d120f34',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
