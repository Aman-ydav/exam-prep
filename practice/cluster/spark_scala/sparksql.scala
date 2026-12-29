// Spark SQL in Scala. Run inside spark-shell (spark, the SparkSession, is already created).
import spark.implicits._

val employees = spark.read.option("header", "true").option("inferSchema", "true").csv("data/employees.csv")
val departments = spark.read.option("header", "true").csv("data/departments.csv")
employees.createOrReplaceTempView("employees")
departments.createOrReplaceTempView("departments")

println("--- schema + data ---")
employees.printSchema()
employees.show()

println("--- department-wise average salary ---")
spark.sql("SELECT department, AVG(salary) AS avg_salary FROM employees GROUP BY department ORDER BY avg_salary DESC").show()

println("--- INNER JOIN of two DataFrames ---")
employees.join(departments, "department").select("name", "department", "location").orderBy("name").show()

println("--- groupBy / orderBy / aggregate functions (DataFrame way) ---")
import org.apache.spark.sql.functions._
employees.groupBy("department").agg(count("*").as("people"), max("salary").as("top_salary"), sum("salary").as("total")).orderBy("department").show()

println("--- SQL wildcard: names that start with A or end with a ---")
spark.sql("SELECT name FROM employees WHERE name LIKE 'A%' OR name LIKE '%a' ORDER BY name").show()

println("--- RDD -> DataFrame ---")
val rdd = sc.parallelize(Seq((1, "Asha", 60000), (2, "Bilal", 80000)))
rdd.toDF("id", "name", "salary").show()
