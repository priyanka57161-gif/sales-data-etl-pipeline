
from pyspark.sql import SparkSession
from pyspark.sql.functions import col

def process_sales_data():

    spark = SparkSession.builder \
        .appName("SalesDataProcessing") \
        .master("local[*]") \
        .getOrCreate()

    print("Starting PySpark processing...")

    df = spark.read.csv(
        "data/sales.csv",
        header=True,
        inferSchema=True
    )

    # Remove duplicate records
    df = df.dropDuplicates()

    # Remove records with missing values
    df = df.dropna()

    # Calculate total sales
    df = df.withColumn(
        "total_sales",
        col("quantity") * col("unit_price")
    )

    print("Processed Sales Data:")
    df.show()

    # Product-wise sales summary
    df.groupBy("product") \
        .sum("total_sales") \
        .show()

    df.write.mode("overwrite").option(
        "header", True
    ).csv("output/pyspark_sales")

    print("PySpark processing completed!")

    spark.stop()


if __name__ == "__main__":
    process_sales_data()
  
