from pyspark.sql import SparkSession

spark = (
    SparkSession.builder
    .appName("paysim-hdfs-smoke-test")
    .getOrCreate()
)

source_path = "hdfs://namenode:9000/data/bronze/paysim/paysim_sample.csv"
target_path = "hdfs://namenode:9000/data/silver/paysim/pyspark_smoke_test.parquet"

df = (
    spark.read
    .option("header", True)
    .option("inferSchema", True)
    .csv(source_path)
)

print(f"Nombre de lignes lues depuis HDFS: {df.count()}")

(
    df.write
    .mode("overwrite")
    .parquet(target_path)
)

spark.stop()
