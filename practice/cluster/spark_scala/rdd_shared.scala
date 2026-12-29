// Shared variables, caching and lazy evaluation. Run inside spark-shell.

// ---- Broadcast variable: one read-only copy sent to every worker ----
val discounts = sc.broadcast(Map("A" -> 10, "B" -> 20))
val items = sc.parallelize(Seq("A", "B", "A", "C"))
println("discount per item = " + items.map(i => (i, discounts.value.getOrElse(i, 0))).collect().mkString(", "))

// ---- Accumulator: workers ADD to it, only the driver reads it ----
val bad = sc.longAccumulator("bad records")
sc.parallelize(Seq("10", "x", "30", "y", "50")).foreach(s => if (!s.forall(_.isDigit)) bad.add(1))
println("bad records = " + bad.value)

// ---- Lazy evaluation: nothing runs until an ACTION ----
val numbers = sc.parallelize(1 to 5)
val doubled = numbers.map(x => { x * 2 })        // transformation - nothing happens yet
println("lineage:\n" + doubled.toDebugString)
println("action sum = " + doubled.sum())          // action - NOW it runs

// ---- cache(): keep the result in memory for reuse ----
val cached = sc.parallelize(1 to 1000).map(x => x * x).cache()
println("first use  = " + cached.count())
println("second use = " + cached.sum())
println("is cached? " + cached.getStorageLevel.useMemory)
