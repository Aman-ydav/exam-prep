# Spark SQL in PySpark: department-wise average salary, join, groupBy, orderBy, wildcard
from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = SparkSession.builder.appName("sql_demo").master("local[*]").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")

employees = spark.read.csv("data/employees.csv", header=True, inferSchema=True)
departments = spark.read.csv("data/departments.csv", header=True)
employees.createOrReplaceTempView("employees")

spark.sql("SELECT department, AVG(salary) AS avg_salary FROM employees GROUP BY department ORDER BY avg_salary DESC").show()
employees.join(departments, "department").select("name", "department", "location").orderBy("name").show()
employees.groupBy("department").agg(F.count("*").alias("people"), F.max("salary").alias("top_salary")).orderBy("department").show()
spark.sql("SELECT name FROM employees WHERE name LIKE 'A%' OR name LIKE '%a' ORDER BY name").show()

rdd = spark.sparkContext.parallelize([(1, "Asha", 60000), (2, "Bilal", 80000)])
rdd.toDF(["id", "name", "salary"]).show()               # RDD -> DataFrame
spark.stop()
