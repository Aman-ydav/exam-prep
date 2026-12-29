// RDD basics. Run inside spark-shell (sc, the SparkContext, is already created for you).
def show[T](title: String, a: Array[T]): Unit = println(title + " -> " + a.mkString(", "))

// 1. parallelize: make an RDD from a local collection
val rdd1 = sc.parallelize(Array(10, 20, 30, 40, 50))
show("1 parallelize", rdd1.collect())

// 2. textFile: read a file into an RDD (one element per line)
val students = sc.textFile("data/students.txt")
show("2 textFile", students.collect())

// 3. map: square every number
show("3 map", sc.parallelize(1 to 10).map(x => x * x).collect())

// 4. filter: keep the even numbers
show("4 filter", sc.parallelize(1 to 20).filter(x => x % 2 == 0).collect())

// 5. flatMap: split lines into words
val lines = sc.parallelize(List("Hello World", "Spark Scala"))
show("5 flatMap", lines.flatMap(x => x.split(" ")).collect())

// 6. union
val a = sc.parallelize(Array(1, 2, 3, 4))
val b = sc.parallelize(Array(4, 5, 6, 7))
show("6 union", a.union(b).collect())

// 7. intersection (common elements)
show("7 intersection", a.intersection(b).collect())

// 8. distinct
show("8 distinct", sc.parallelize(Array(1, 2, 2, 3, 3, 3, 4, 5, 5)).distinct().collect().sorted)

// 9. reduceByKey: count how often each product was bought
val products = sc.parallelize(Seq("A", "B", "A", "C", "A", "D", "B", "A", "C"))
show("9 reduceByKey", products.map(x => (x, 1)).reduceByKey(_ + _).collect().sorted)

// 10. groupByKey: group students by department
val dept = sc.parallelize(Seq(("CSE", "Rahul"), ("ECE", "Priya"), ("CSE", "Amit"), ("ME", "Rohit"), ("ECE", "Neha")))
show("10 groupByKey", dept.groupByKey().mapValues(_.toList.sorted).collect().sortBy(_._1))

// 11. sortByKey
show("11 sortByKey", sc.parallelize(Seq(("A", 2), ("C", 4), ("B", 7), ("G", 6))).sortByKey().collect())

// 12. join two key-value RDDs
val t1 = sc.parallelize(Seq(("A", 80), ("B", 75), ("C", 90)))
val t2 = sc.parallelize(Seq(("A", 85), ("B", 80), ("C", 95)))
show("12 join", t1.join(t2).collect().sortBy(_._1))

// 13. count
println("13 count -> " + sc.parallelize(1 to 20).count())

// 14. take
show("14 take", sc.parallelize(1 to 20).take(5))

// 15. countByValue
println("15 countByValue -> " + products.countByValue().toSeq.sortBy(_._1).mkString(", "))

// 16. reduce: sum
println("16 reduce -> " + sc.parallelize(Array(10, 20, 30, 40, 50)).reduce(_ + _))
