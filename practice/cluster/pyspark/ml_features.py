# Feature extraction and transformation: turn raw columns into numbers a model can use
from pyspark.sql import SparkSession
from pyspark.ml.feature import StringIndexer, VectorAssembler, MinMaxScaler, Tokenizer, HashingTF, IDF

spark = SparkSession.builder.appName("features").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

# 1. StringIndexer: words -> numbers
df = spark.createDataFrame([("Delhi", 30), ("Mumbai", 45), ("Delhi", 25), ("Pune", 50)], ["city", "age"])
indexed = StringIndexer(inputCol="city", outputCol="city_index").fit(df).transform(df)
indexed.show()

# 2. VectorAssembler + MinMaxScaler: put numbers on the same 0-1 scale
vec = VectorAssembler(inputCols=["city_index", "age"], outputCol="features").transform(indexed)
scaled = MinMaxScaler(inputCol="features", outputCol="scaled").fit(vec).transform(vec)
scaled.select("city", "age", "scaled").show(truncate=False)

# 3. Text -> numbers (TF-IDF): which words matter in each sentence?
docs = spark.createDataFrame([(0, "spark is fast"), (1, "spark runs on a cluster"), (2, "hadoop is old")], ["id", "text"])
words = Tokenizer(inputCol="text", outputCol="words").transform(docs)
tf = HashingTF(inputCol="words", outputCol="tf", numFeatures=16).transform(words)
tfidf = IDF(inputCol="tf", outputCol="tfidf").fit(tf).transform(tf)
tfidf.select("text", "words").show(truncate=False)
print("TF-IDF vectors made:", tfidf.count(), "rows with", len(tfidf.first()["tfidf"]), "numbers each")
spark.stop()
