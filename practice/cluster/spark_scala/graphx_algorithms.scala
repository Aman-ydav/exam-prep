// Built-in GraphX algorithms. Run inside spark-shell.
import org.apache.spark.graphx._

val users = sc.parallelize(Seq((1L, "Asha"), (2L, "Bilal"), (3L, "Charu"), (4L, "Deepak"), (5L, "Esha"), (6L, "Farhan")))
val follows = sc.parallelize(Seq(Edge(1L, 2L, 1), Edge(3L, 2L, 1), Edge(4L, 2L, 1), Edge(2L, 5L, 1), Edge(1L, 3L, 1)))   // Farhan (6) follows nobody
val graph = Graph(users, follows, "Unknown")

// PageRank: who is the most important? (people followed by many get a high score)
val ranks = graph.pageRank(0.0001).vertices.join(users).map { case (id, (rank, name)) => (name, rank) }
println("PageRank (highest first):")
ranks.collect().sortBy(-_._2).foreach { case (name, rank) => println(f"$name%-8s $rank%.3f") }

// Connected components: which people are joined together?
val comps = graph.connectedComponents().vertices.join(users).map { case (id, (comp, name)) => (comp, name) }
println("Connected components: " + comps.groupByKey().mapValues(_.toList.sorted).collect().sortBy(_._1).mkString(" | "))

// mapVertices / subgraph
val upper = graph.mapVertices((id, name) => name.toUpperCase)
println("Upper-case names: " + upper.vertices.collect().sortBy(_._1).map(_._2).mkString(", "))
val small = graph.subgraph(vpred = (id, name) => name != "Farhan")
println("Without Farhan -> vertices = " + small.numVertices + ", edges = " + small.numEdges)
