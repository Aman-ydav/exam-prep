# Spark Structured Streaming reading from Kafka and printing on the console.
# Start it with the Kafka connector package, for example:
#   spark-submit --packages org.apache.spark:spark-sql-kafka-0-10_2.13:<your Spark version> kafka_streaming.py
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("kafka_stream").getOrCreate()
spark.sparkContext.setLogLevel("WARN")

raw = (spark.readStream.format("kafka")
       .option("kafka.bootstrap.servers", "localhost:9092")     # where the Kafka broker is
       .option("subscribe", "students")                         # topic name
       .option("startingOffsets", "latest")
       .load())

messages = raw.selectExpr("CAST(key AS STRING) AS key", "CAST(value AS STRING) AS value", "partition", "offset")

query = (messages.writeStream.format("console").outputMode("append")
         .option("checkpointLocation", "checkpoint/students")   # remembers how far we have read
         .start())
query.awaitTermination()
