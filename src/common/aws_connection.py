from pyspark.sql import SparkSession
from pyspark.sql import DataFrame
from databricks.sdk.runtime import *

def read_csv_from_s3(spark: SparkSession , s3_path) -> DataFrame:

        # Get secrets from Databricks secret scope
        access_key = dbutils.secrets.get("aws-creds", "aws-access-key-id")
        secret_key = dbutils.secrets.get("aws-creds", "aws-secret-access-key")
        
        # spark.conf.set("fs.s3a.access.key", access_key)
        # spark.conf.set("fs.s3a.secret.key", secret_key)
        # spark.conf.set("fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
        # spark.conf.set("com.amazonaws.services.s3.enableV4", "true")

        df = (
            spark.read.format("csv")
            .option("header", "true")
            .option("inferSchema", "true")
            .option("fs.s3a.access.key", access_key)
            .option("fs.s3a.secret.key", secret_key)
            .option("fs.s3a.endpoint", "s3.amazonaws.com")
            .load(s3_path)
        )
        return df
