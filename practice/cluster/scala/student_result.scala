// Student Result System (reads from the keyboard)
import scala.io.StdIn.readLine

val name  = readLine("Enter name: ")
val mark1 = readLine("Enter marks 1: ").toDouble
val mark2 = readLine("Enter marks 2: ").toDouble
val mark3 = readLine("Enter marks 3: ").toDouble

val total = mark1 + mark2 + mark3
val percentage = total / 3

val grade =
  if (percentage >= 90) "A+"
  else if (percentage >= 80) "A"
  else if (percentage >= 70) "B"
  else if (percentage >= 60) "C"
  else "Fail"

println("Name: " + name)
println("Total: " + total)
println("Percentage: " + percentage)
println("Grade: " + grade)
