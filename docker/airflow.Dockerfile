FROM apache/airflow:2.9.3-python3.11

USER root
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    && rm -rf /var/lib/apt/lists/*

USER airflow

COPY docker/airflow-requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt

COPY dbt_project.yml /dbt/dbt_project.yml
COPY profiles.yml /dbt/profiles.yml
COPY models/ /dbt/models/
COPY app.py /dbt/app.py

ENV DBT_PROFILES_DIR=/dbt
