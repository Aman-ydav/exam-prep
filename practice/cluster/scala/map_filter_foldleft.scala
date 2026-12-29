val numbers = List(1, 2, 3, 4, 5, 6)

val squares = numbers.map(x => x * x)            // change every element
val evens   = numbers.filter(x => x % 2 == 0)    // keep some elements
val total   = numbers.foldLeft(0)((acc, x) => acc + x)   // combine into ONE value

println("Squares = " + squares)
println("Evens   = " + evens)
println("Total   = " + total)

// all three chained
println("Sum of squares of evens = " + numbers.filter(_ % 2 == 0).map(x => x * x).foldLeft(0)(_ + _))
