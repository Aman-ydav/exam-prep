val marks = List(45, 67, 89, 45, 76, 89, 90, 32)

val uniqueMarks = marks.toSet                 // remove duplicates
val marksVector = uniqueMarks.toVector        // convert to a Vector
val highest = marksVector.max
val lowest = marksVector.min
val above60 = marksVector.filter(m => m > 60) // keep marks greater than 60

println("Original Marks = " + marks)
println("Unique Marks = " + uniqueMarks)
println("Vector = " + marksVector)
println("Highest = " + highest)
println("Lowest = " + lowest)
println("Above 60 = " + above60)
