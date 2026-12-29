// A LazyList computes elements only when they are needed
val numbers = LazyList.from(1)                 // 1, 2, 3, ... (never ends)
println(numbers.take(5).toList)                // only 5 are ever computed

val evens = numbers.filter(_ % 2 == 0)
println(evens.take(5).toList)

def fib(a: BigInt, b: BigInt): LazyList[BigInt] = a #:: fib(b, a + b)
println(fib(0, 1).take(10).toList)
