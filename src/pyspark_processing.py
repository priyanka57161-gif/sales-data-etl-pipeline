
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum

spark = SparkSession.builder \
    .appName("RetailDataProcessing") \
    .getOrCreate()

df = spark.read.csv(
    "data/raw_sales.csv",
    header=True,
    inferSchema=True
)

cleaned_df = df.dropDuplicates().dropna()

cleaned_df = cleaned_df.withColumn(
    "quantity", col("quantity").cast("double")
).withColumn(
    "unit_price", col("unit_price").cast("double")
)

cleaned_df = cleaned_df.filter(
    (col("quantity") > 0) &
    (col("unit_price") > 0)
)

cleaned_df = cleaned_df.withColumn(
    "total_sales",
    col("quantity") * col("unit_price")
)

cleaned_df.groupBy("product").agg(
    sum("total_sales").alias("total_revenue")
).show()

cleaned_df.write.mode("overwrite").csv(
    "output/pyspark_sales",
    header=True
)

spark.stop()
