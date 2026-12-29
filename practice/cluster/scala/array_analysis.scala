val numbers = Array(10, 25, 30, 45, 50)

var sum = 0
var largest = numbers(0)
var evenCount = 0
var oddCount = 0

for (num <- numbers) {
  sum = sum + num
  if (num > largest) largest = num
  if (num % 2 == 0) evenCount += 1 else oddCount += 1
}

println("Array: " + numbers.mkString(", "))
println("Sum: " + sum)
println("Largest: " + largest)
println("Even Count: " + evenCount)
println("Odd Count: " + oddCount)
