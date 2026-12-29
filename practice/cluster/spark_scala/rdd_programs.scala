// More RDD programs from the practice questions. Run inside spark-shell.

// ---- Student marks RDD ----
val students = sc.parallelize(Seq((101, "Rahul", 85), (102, "Priya", 92), (103, "Amit", 76), (104, "Neha", 89)))
println("All records:"); students.collect().foreach(println)
println("Total students = " + students.count())
println("Marks > 80:"); students.filter(x => x._3 > 80).collect().foreach(println)
println("Highest marks = " + students.map(x => x._3).max())

// ---- Maximum and minimum of an RDD ----
val nums = sc.parallelize(Seq(12, 45, 7, 89, 23, 56))
println("max = " + nums.max() + ", min = " + nums.min())

// ---- Word count with reduceByKey() ----
val counts = sc.textFile("data/words.txt")
  .flatMap(line => line.split(" "))
  .map(word => (word, 1))
  .reduceByKey(_ + _)
println("Word count:"); counts.collect().sortBy(x => (-x._2, x._1)).foreach(println)

// ---- Convert an RDD into a DataFrame ----
import spark.implicits._
val df = students.toDF("id", "name", "marks")
df.printSchema()
df.show()
