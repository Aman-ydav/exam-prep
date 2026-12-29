# Logistic Regression, Decision Tree, Naive Bayes and SVM: predict student PASS (1) / FAIL (0)
from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.classification import LogisticRegression, DecisionTreeClassifier, NaiveBayes, LinearSVC
from pyspark.ml.evaluation import MulticlassClassificationEvaluator

spark = SparkSession.builder.appName("ml_classification").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

rows = [(1.0, 40, 0), (2.0, 50, 0), (2.5, 55, 0), (3.0, 60, 0), (3.5, 62, 0), (4.0, 70, 1), (4.5, 72, 1), (5.0, 80, 1),
        (5.5, 78, 1), (6.0, 85, 1), (6.5, 90, 1), (7.0, 92, 1), (1.5, 45, 0), (5.2, 88, 1)]
df = spark.createDataFrame(rows, ["hours", "attendance", "label"])
data = VectorAssembler(inputCols=["hours", "attendance"], outputCol="features").transform(df).select("features", "label")
train, test = data.randomSplit([0.7, 0.3], seed=7)

models = {
    "Logistic Regression": LogisticRegression(maxIter=50),
    "Decision Tree": DecisionTreeClassifier(maxDepth=3),
    "Naive Bayes": NaiveBayes(),
    "SVM (LinearSVC)": LinearSVC(maxIter=50),
}
accuracy = MulticlassClassificationEvaluator(labelCol="label", predictionCol="prediction", metricName="accuracy")
for name, algo in models.items():
    pred = algo.fit(train).transform(test)
    print(f"{name:20} accuracy = {accuracy.evaluate(pred):.2f}")

# Confusion matrix for logistic regression: rows = real label, columns = what the model said
pred = LogisticRegression(maxIter=50).fit(train).transform(test)
pred.groupBy("label").pivot("prediction", [0.0, 1.0]).count().na.fill(0).orderBy("label").show()
spark.stop()
