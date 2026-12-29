# Structured Streaming shape: read a stream -> process -> write to the console.
# The 'rate' source makes test data by itself, so it needs no Kafka. (The Kafka version is in kafka_streaming.py.)
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("stream_demo").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

stream = spark.readStream.format("rate").option("rowsPerSecond", 5).load()     # columns: timestamp, value
query = (stream.writeStream.format("console").outputMode("append").start())
query.awaitTermination(6)        # let it run for 6 seconds, then stop (a real job runs forever)
query.stop()
spark.stop()
