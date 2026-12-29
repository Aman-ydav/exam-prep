val marks = Map("Rahul" -> 85, "Priya" -> 92, "Amit" -> 76)

println("All: " + marks)
println("Priya got " + marks("Priya"))
println("Neha (missing) -> " + marks.getOrElse("Neha", "not found"))

val withNeha = marks + ("Neha" -> 89)          // an immutable Map gives a NEW map
println("After adding Neha: " + withNeha)
println("Original is unchanged: " + marks)

for ((name, m) <- withNeha) println(name + " -> " + m)

// two keys with the same value is fine; the same KEY twice keeps only the last value
println(Map("a" -> 1, "a" -> 2))
