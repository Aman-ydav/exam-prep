import scala.collection.mutable.ListBuffer

val fixed = List(1, 2, 3)          // immutable
val longer = fixed :+ 4            // makes a NEW list
println("fixed  = " + fixed)
println("longer = " + longer)

val open = ListBuffer(1, 2, 3)     // mutable
open += 4                          // changes the SAME object
open(0) = 99
println("open   = " + open)

// fixed(0) = 99   // does not compile: a List cannot be changed
