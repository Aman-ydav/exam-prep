// Billing System: discount if bill > 2000, then 5% GST
import scala.io.StdIn.readLine

val price    = readLine("Enter food price: ").toDouble
val quantity = readLine("Enter quantity: ").toInt

val total = price * quantity
val discount = if (total > 2000) total * 0.10 else 0
val amountAfterDiscount = total - discount
val gst = amountAfterDiscount * 0.05
val finalBill = amountAfterDiscount + gst

println("Food Bill: " + total)
println("Discount: " + discount)
println("GST: " + gst)
println("Final Bill: " + finalBill)
