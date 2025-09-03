from pyspark.sql import SparkSession
from pyspark.sql import DataFrame
from pyspark.sql.functions import col, trim, lower, initcap, when, regexp_replace, to_date, date_format

def transform_data(df):

    # Data cleaning
    df = df.withColumn("full_name", initcap(trim(col("name"))))   # Proper case + trim
    df = df.withColumn("email", lower(trim(col("email"))))        # Lowercase + trim
    df = df.withColumn("country", initcap(trim(col("country"))))  # Proper case + trim

    # Drop old 'name' column
    df = df.drop("name")

    # Remove rows with null or empty critical fields
    df = df.filter(
        (col("id").isNotNull()) &
        (trim(col("full_name")) != "") &
        (trim(col("email")) != "")
    )

    # Add age_group column
    df = df.withColumn(
        "age_group",
        when(col("age") < 30, "young")
        .when((col("age") >= 30) & (col("age") < 50), "middle-aged")
        .otherwise("old")
    )

    # Update email domain from "example" → "gmail"
    df = df.withColumn(
        "email",
        regexp_replace(col("email"), "example", "gmail")
    )

    # Reformat signup_date (yyyy-MM-dd → dd-MM-yyyy)
    df = df.withColumn(
        "signup_date",
        date_format(to_date(col("signup_date"), "yyyy-MM-dd"), "dd-MM-yyyy")
    )

    # Drop duplicates based on id + email
    df = df.dropDuplicates(["id", "email"])

    # Reorder columns: full_name right after id
    desired_order = ["id", "full_name"] + [c for c in df.columns if c not in ("id", "full_name")]
    df = df.select(desired_order)

    return df


