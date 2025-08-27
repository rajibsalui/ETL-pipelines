from pyspark.sql import SparkSession
from pyspark.sql.functions import col, sum as spark_sum
import config

# Create a Spark session with PostgreSQL support
spark = SparkSession.builder \
    .appName("TopProducts") \
    .config("spark.jars", config.POSTGRES_JAR_PATH) \
    .getOrCreate()


# read the csv file
orders = (
    spark.read
    .option("header", "true")  # Read the header
    .option("inferSchema", "true")  # Infer the schema
    .csv("orders.csv")  # Load the CSV file
)

# Transform the data
result_df = (
    orders
    .filter(col("Region") == "North America")  # Filter for North America
    .groupBy("Product_Name")
    .agg(spark_sum("Sales").alias("Total_Sales"))
    .orderBy(col("Total_Sales").desc())
    .limit(5)  # Get top 5 products
)

# Show the results
result_df.show()

# Write the results to PostgreSQL
print("Writing data to PostgreSQL...")
try:
    result_df.write \
        .format("jdbc") \
        .option("url", config.POSTGRES_CONFIG["url"]) \
        .option("dbtable", config.TABLE_NAME) \
        .option("user", config.POSTGRES_CONFIG["user"]) \
        .option("password", config.POSTGRES_CONFIG["password"]) \
        .option("driver", config.POSTGRES_CONFIG["driver"]) \
        .mode("overwrite") \
        .save()
    
    print(f"Data successfully written to PostgreSQL table: {config.TABLE_NAME}")
    
    # Verify the data was written by reading it back
    print("\nVerifying data in PostgreSQL:")
    postgres_df = spark.read \
        .format("jdbc") \
        .option("url", config.POSTGRES_CONFIG["url"]) \
        .option("dbtable", config.TABLE_NAME) \
        .option("user", config.POSTGRES_CONFIG["user"]) \
        .option("password", config.POSTGRES_CONFIG["password"]) \
        .option("driver", config.POSTGRES_CONFIG["driver"]) \
        .load()
    
    postgres_df.show()
    
except Exception as e:
    print(f"Error writing to PostgreSQL: {str(e)}")
    print("Please ensure:")
    print("1. PostgreSQL is running")
    print("2. Database and user credentials are correct in config.py")
    print("3. PostgreSQL JDBC driver is downloaded and path is correct")

# Stop the Spark session
spark.stop()
