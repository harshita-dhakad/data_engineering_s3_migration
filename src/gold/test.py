from pyspark.sql import SparkSession
from pyspark.sql import DataFrame
import dlt

silver_table_name = "silver_batch1_table"
gold_table_name = "gold_table_batch1"
database_name = "hbe_project_dev"

def create_table(spark):
    @dlt.table(name = gold_table_name)
    def get_data():
       df = dlt.read(f"{database_name}.{silver_table_name}")
       return df
