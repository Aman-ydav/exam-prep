# Correlation heat map: which columns move together?
import matplotlib
matplotlib.use("Agg")                       # draw to a file (remove this line in Jupyter)
import matplotlib.pyplot as plt
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("heatmap").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")
rows = [(650, 1, 27.5), (800, 2, 36.4), (950, 2, 40.1), (1100, 3, 50.8), (1250, 3, 55.2), (1400, 3, 60.1), (1700, 4, 75.3), (2000, 5, 90.6)]
df = spark.createDataFrame(rows, ["area", "bedrooms", "price"])

corr = df.toPandas().corr()                 # a small table of correlations (-1 to +1)
print(corr.round(2))
plt.imshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
plt.colorbar()
plt.xticks(range(len(corr)), corr.columns)
plt.yticks(range(len(corr)), corr.columns)
plt.title("Correlation heat map")
plt.savefig("heatmap.png")                  # in Jupyter use plt.show()
spark.stop()
