from pyspark.sql import SparkSession
from pyspark.sql import DataFrame
import dlt
from common.data_transformation import transform_data

silver_table_name = "silver_batch1_table"
bronze_table_name = "batch1_table"
database_name = "hbe_project_dev"

def create_table(spark):
    @dlt.table(name = silver_table_name)
    def get_data():
       df = dlt.read(f"{database_name}.{bronze_table_name}")
       return transform_data(df)




