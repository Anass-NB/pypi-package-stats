FROM astrocrpublic.azurecr.io/runtime:3.4-2
ENV PYTHONPATH="/usr/local/airflow"

USER root
COPY --chown=astro:astro ingestion/ /usr/local/airflow/ingestion/
COPY --chown=astro:astro transform/ /usr/local/airflow/transform/
USER astro