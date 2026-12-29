# K-means clustering: group customers by yearly spend and number of visits
from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.clustering import KMeans

spark = SparkSession.builder.appName("ml_kmeans").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

rows = [(1, 5, 2), (2, 6, 3), (1, 4, 2), (20, 30, 25), (22, 28, 27), (21, 32, 24), (60, 80, 70), (62, 78, 72), (58, 82, 68)]
df = spark.createDataFrame(rows, ["spend", "visits", "items"])
data = VectorAssembler(inputCols=["spend", "visits", "items"], outputCol="features").transform(df)

model = KMeans(k=3, seed=1).fit(data)            # k = how many groups we want
print("Centres:")
for c in sorted(model.clusterCenters(), key=lambda v: v[0]):
    print([round(float(x), 1) for x in c])
model.transform(data).select("spend", "visits", "prediction").orderBy("spend").show()
spark.stop()
