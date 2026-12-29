// GraphX programs. Run inside spark-shell.
import org.apache.spark.graphx._

// ---- 1. Cities and distances: show only edges longer than 1000 km ----
val cities = sc.parallelize(Seq((1L, "Delhi"), (2L, "Mumbai"), (3L, "Pune")))
val roads = sc.parallelize(Seq(Edge(1L, 2L, 1400), Edge(2L, 3L, 150), Edge(3L, 1L, 1450)))
val g1 = Graph(cities, roads, "Unknown")
println("1. Long roads:"); g1.edges.filter(e => e.attr > 1000).collect().foreach(println)

// ---- 2. Alice -> Bob -> Charlie, and print the triplets ----
val people = sc.parallelize(Seq((1L, "Alice"), (2L, "Bob"), (3L, "Charlie")))
val links = sc.parallelize(Seq(Edge(1L, 2L, "knows"), Edge(2L, 3L, "likes")))
val g2 = Graph(people, links, "Unknown")
println("2. Triplets:")
g2.triplets.collect().foreach(t => println(t.srcAttr + " " + t.attr + " " + t.dstAttr))

// ---- 3. The A-B-C-D graph with degrees ----
val v = sc.parallelize(Seq((1L, "A"), (2L, "B"), (3L, "C"), (4L, "D")))
val e = sc.parallelize(Seq(Edge(1L, 2L, 100), Edge(1L, 3L, 200), Edge(2L, 3L, 300), Edge(3L, 4L, 400), Edge(4L, 1L, 500)))
val graph = Graph(v, e, "Unknown")
println("3a vertices: " + graph.vertices.collect().sortBy(_._1).mkString(", "))
println("3b edges: " + graph.edges.collect().mkString(", "))
println("3c numVertices = " + graph.numVertices + ", numEdges = " + graph.numEdges)
println("3d inDegrees: " + graph.inDegrees.collect().sortBy(_._1).mkString(", "))
println("3e outDegrees: " + graph.outDegrees.collect().sortBy(_._1).mkString(", "))
println("3f degrees: " + graph.degrees.collect().sortBy(_._1).mkString(", "))
println("3g weight > 250: " + graph.edges.filter(x => x.attr > 250).collect().mkString(", "))

// ---- 4. Most connected vertex in a small social network ----
val users = sc.parallelize(Seq((1L, "Asha"), (2L, "Bilal"), (3L, "Charu"), (4L, "Deepak"), (5L, "Esha")))
val follows = sc.parallelize(Seq(Edge(1L, 2L, "follows"), Edge(3L, 2L, "follows"), Edge(4L, 2L, "follows"), Edge(2L, 5L, "follows"), Edge(1L, 3L, "follows")))
val social = Graph(users, follows, "Unknown")
val top = social.degrees.reduce((a, b) => if (a._2 > b._2) a else b)       // (vertexId, number of connections)
val topName = social.vertices.filter(x => x._1 == top._1).first()._2
println("4. Most connected: " + topName + " with " + top._2 + " connections")
