from pyspark.sql import SparkSession

# Spark Session initialize karo
spark = SparkSession.builder \
    .appName("ServerlessDataLakeETL") \
    .master("spark://spark-master:7077") \
    .getOrCreate()

# 1. READ: HDFS se raw data uthao
print("--- Reading raw data from HDFS ---")
df = spark.read.csv("hdfs://namenode:9000/user/data_lake/raw/sales_data.csv", header=True, inferSchema=True)
df.show()

# 2. TRANSFORM: (Optional) Aap yahan processing logic dal sakte hain
# Abhi hum direct convert kar rahe hain optimized format mein

# 3. WRITE: Parquet format mein save karo (Optimized for Data Lakes)
print("--- Saving processed data in Parquet format ---")
df.write.mode("overwrite").parquet("hdfs://namenode:9000/user/data_lake/processed/sales_parquet")

print("--- ETL JOB COMPLETED SUCCESSFULLY ---")
spark.stop()