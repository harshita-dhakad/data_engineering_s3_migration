from pyspark.sql import SparkSession
from pyspark.sql import functions as F

access_key = dbutils.secrets.get("aws-creds", "aws-access-key-id")
secret_key = dbutils.secrets.get("aws-creds", "aws-secret-access-key")
s3_path   = dbutils.secrets.get("aws-creds", "s3-bucket-path")


# spark.conf.set("fs.s3a.access.key", access_key)
# spark.conf.set("fs.s3a.secret.key", secret_key)
# spark.conf.set("fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
# spark.conf.set("com.amazonaws.services.s3.enableV4", "true")

# # Load all CSV files recursively from bucket
# bronze_df = (spark.read
#     .option("header", "true") 
#     .option("inferSchema", "true")
#     .csv(s3_path)   # secret-provided bucket path
# )

# display(bronze_df)

df = (spark.read.format("csv")
      .option("header", "true")
      .option("inferSchema", "true")
      .option("fs.s3a.access.key", access_key)
      .option("fs.s3a.secret.key", secret_key)
      .option("fs.s3a.endpoint", "s3.amazonaws.com")
      .load(s3_path))

df.show(5)
