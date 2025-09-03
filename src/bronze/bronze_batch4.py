from pyspark.sql import SparkSession
from pyspark.sql import DataFrame
import dlt
from common.aws_connection import read_csv_from_s3

name_of_table = "batch4_table"
s3_path = "s3://s3-harshita-dhakad-sunware-in-test/data_batch_4/"

def create_table(spark):
    @dlt.table(name = name_of_table)
    def get_data():
       return read_csv_from_s3(spark ,s3_path)
