# Linear Regression: predict house prices, then judge the model with RMSE, MAE and R2
from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression
from pyspark.ml.evaluation import RegressionEvaluator

spark = SparkSession.builder.appName("ml_regression").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

rows = [(650, 1, 27.5), (800, 2, 36.4), (950, 2, 40.1), (1100, 3, 50.8), (1250, 3, 55.2), (1400, 3, 60.1),
        (1550, 4, 70.9), (1700, 4, 75.3), (1850, 4, 79.8), (2000, 5, 90.6), (2150, 5, 95.2), (2300, 5, 99.7)]
df = spark.createDataFrame(rows, ["area", "bedrooms", "price"])          # price in lakhs

assembler = VectorAssembler(inputCols=["area", "bedrooms"], outputCol="features")   # many columns -> ONE 'features' column
data = assembler.transform(df).select("features", "price")
train, test = data.randomSplit([0.75, 0.25], seed=42)

model = LinearRegression(featuresCol="features", labelCol="price").fit(train)       # learn
pred = model.transform(test)                                                        # guess on unseen rows
pred.show()

for metric in ["rmse", "mae", "r2"]:
    value = RegressionEvaluator(labelCol="price", predictionCol="prediction", metricName=metric).evaluate(pred)
    print(metric.upper(), "=", round(value, 3))

new_house = spark.createDataFrame([(1200, 3)], ["area", "bedrooms"])
print("Predicted price for 1200 sq ft, 3 bedrooms:", round(model.transform(assembler.transform(new_house)).first()["prediction"], 2), "lakhs")
spark.stop()
