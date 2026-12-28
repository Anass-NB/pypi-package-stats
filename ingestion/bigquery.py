import os
from google.cloud import bigquery
from loguru import logger
import pandas as pd
from dotenv import load_dotenv
from ingestion.models import PypiJobParameters
import tempfile 
PYPI_PUBLIC_TABLE = "bigquery-public-data.pypi.file_downloads"


load_dotenv()

def get_bq_client():
    """BigQuery client from GOOGLE_APPLICATION_CREDENTIALS_JSON (Astro) or GOOGLE_APPLICATION_CREDENTIALS (local)."""
    creds_json = os.getenv("GOOGLE_APPLICATION_CREDENTIALS_JSON")
    if creds_json:
        key_path = os.path.join(tempfile.gettempdir(), "gcp-credentials.json")
        with open(key_path, "w", encoding="utf-8") as f:
            f.write(creds_json)
        os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = key_path
    return bigquery.Client()



def get_bq_result(params: PypiJobParameters) -> pd.DataFrame:
    """Runs the query and returns results as a DataFrame."""
    client = get_bq_client()
    query = build_pypi_query(params)

    logger.info(f"Executing query for project {params.pypi_project}...")

    # Using the BigQuery Storage API for better performance
    df = client.query(query).to_dataframe()

    logger.info(f"Retrieved {len(df)} rows.")
    return df



def build_pypi_query(
    params: PypiJobParameters, pypi_public_dataset: str = PYPI_PUBLIC_TABLE
) -> str:
    # Query the public PyPI dataset from BigQuery
    # /!\ This is a large dataset, filter accordingly /!\
    return f"""
    SELECT *
    FROM
        {pypi_public_dataset}
    WHERE
        project = '{params.pypi_project}'
        AND {params.timestamp_column} >= TIMESTAMP('{params.start_date}')
        AND {params.timestamp_column} < TIMESTAMP('{params.end_date}')
    """
