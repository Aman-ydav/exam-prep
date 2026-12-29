def factorial(n: Int): BigInt =
  if (n <= 1) 1 else n * factorial(n - 1)

println("5! = " + factorial(5))
println("10! = " + factorial(10))

// the same with a loop and a fold
println("6! = " + (1 to 6).foldLeft(BigInt(1))((acc, x) => acc * x))
