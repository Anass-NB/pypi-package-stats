import os
from loguru import logger





def create_table_from_dataframe(duckdb_con, table_name: str, df):
   
    
    duckdb_con.sql(
        f"""
        CREATE TABLE {table_name} AS 
            SELECT *
            FROM df
        """
    )

def connect_to_md(duckdb_con,database_name: str):
    motherduck_token = os.getenv('MOTHERDUCK_TOKEN')
    if not motherduck_token:
        raise ValueError("MOTHERDUCK_TOKEN is not set")
    duckdb_con.sql(f"INSTALL md;")
    duckdb_con.sql(f"LOAD md;")
    duckdb_con.sql(f"SET motherduck_token='{motherduck_token}';")
    duckdb_con.sql(f"ATTACH 'md:{database_name}'")
    
def write_to_md_from_duckdb(
    duckdb_con,
    table: str,
    local_database: str,
    remote_database: str,
    timestamp_column: str,
    start_date: str,
    end_date: str,
):
    logger.info(f"Writing data to motherduck {remote_database}.main.{table}")
    # Create the raw table once; never replace it, it must accumulate history.
    duckdb_con.sql(
        f"CREATE  TABLE IF NOT EXISTS  {remote_database}.main.{table} AS SELECT * FROM {local_database}.{table} limit 0"
    )
     # Delete only this run's window: half-open [start_date, end_date), same as BigQuery.
    duckdb_con.sql(
        f"""
        DELETE FROM {remote_database}.main.{table}
        WHERE {timestamp_column} >= '{start_date}' AND {timestamp_column} < '{end_date}'
        """)
    # Insert new data
    duckdb_con.sql(
        f"""
        INSERT INTO {remote_database}.main.{table}
        SELECT *
        FROM {local_database}.{table}"""
    )
    logger.success(f"Data saved to motherduck {remote_database}.main.{table}")





def write_to_duckdb_dbt_source(duckdb_con,table : str,dbt_duckdb_path : str, database : str, schema : str):
    """
    Copy an in-memory table into dbt's local DuckDB file so dbt build --target dev
    can read it as <database>.<schema>.<table>.
    """
    logger.info(f"Writing {table} to local dbt DuckDB: {dbt_duckdb_path}")

    try:
        duckdb_con.sql(
            f"ATTACH '{dbt_duckdb_path}' AS {database} (TYPE DUCKDB)"
        )
    except Exception:
        # Already attached from a previous run in the same process
        pass

    # Create the schema if it isn't the default 'main'
    if schema != "main":
        duckdb_con.sql(f"CREATE SCHEMA IF NOT EXISTS {database}.{schema}")

    # Copy the in-memory table into dbt's DuckDB file
    duckdb_con.sql(
        f"""
        CREATE OR REPLACE TABLE {database}.{schema}.{table}
        AS SELECT * FROM {table}
        """
    )

    logger.success(f"Data written to {database}.{schema}.{table}")


def load_csv_to_duckdb_memory(
    duckdb_con,
    csv_path: str,
    table_name: str,
):
    """
    Load an existing CSV into an in-memory DuckDB table so the rest of the
    pipeline can treat it exactly like a BigQuery result.
    """
    logger.info(f"Loading CSV {csv_path} into in-memory table {table_name}")
    duckdb_con.sql(
        f"""
        CREATE OR REPLACE TABLE {table_name} AS
        SELECT * FROM read_csv_auto('{csv_path}')
        """
    )
    logger.success(f"Loaded {table_name} from {csv_path}")
    
    
    
    
    
def load_aws_credentials(duckdb_con, profile_name: str):
    """
    Load AWS credentials from the specified profile in ~/.aws/credentials
    and set them as environment variables.
    """
    duckdb_con.sql(f"CALL load_aws_credentials('{profile_name}');")
    
    
    
def write_to_s3_from_duckdb(
    duckdb_con,
    table: str,
    local_database: str,
    s3_path: str,
):
    logger.info(f"Writing data to S3 bucket :  {s3_path}/{table}")
    s3_file = s3_path.rstrip("/") + f"/{table}"


    duckdb_con.sql(
        f"""
        COPY( 
            SELECT * , YEAR(timestamp) as year, MONTH(timestamp) as month,
            FROM {table})
            TO '{s3_file}'
            (FORMAT PARQUET, PARTITION_BY (year, month), OVERWRITE_OR_IGNORE 1, COMPRESSION 'ZSTD', ROW_GROUP_SIZE 1000000);
        """
    )
    logger.info(f"Data saved to S3 location :  {s3_file}")