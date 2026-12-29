import json
import re

from lib import *

_OUT_FILE = ROOT / "_build" / "cluster_outputs.json"
_OUT = json.loads(_OUT_FILE.read_text(encoding="utf-8")) if _OUT_FILE.exists() else {}


def CO(key):
    """Real output captured by run_cluster_tests.py"""
    return _OUT.get(key, "(run _build/run_cluster_tests.py to capture the real output)")


def scala_prog(title, idea, rel, key, note=""):
    return (f"<h3>{title}</h3><div class='callout simple'><div class='ic'>💡</div><div><b class='t'>Idea</b><p>{idea}</p></div></div>"
            + code("scala", src(rel), rel.split("/")[-1]) + out(CO(key)) + note)


def c1():
    b = hero("Cluster Computing · Lesson 1", "Introduction to Spark",
             "Big data is too big for one computer, so many computers work together as a <b>cluster</b>. <b>Apache Spark</b> is the tool that makes that team work fast and simply. This lesson explains <i>why</i> Spark exists before any code.")

    b += block("cluster", "🍳 What is a cluster? (kitchen story)", """
<p>One cook can make 10 meals an hour. A wedding needs 10,000. You hire <b>many cooks</b> and one <b>head chef</b> who splits the work. That is a <b>cluster</b>: many computers (<b>nodes</b>) that behave like one big computer.</p>""" + stepper([
        ("👨‍🍳", "Head chef = Driver", "Your program runs here. It <b>plans</b> the work and gives out jobs.", None), ("🗂️", "Manager = Cluster manager", "Decides <b>which machines</b> are free and hands them out (Standalone, YARN, Kubernetes).", None),
        ("🧑‍🍳", "Cooks = Executors", "Programs on the worker machines. Each does its small piece and keeps results in <b>memory</b>.", None), ("🍱", "Pieces = Tasks", "The big job is cut into small <b>tasks</b> that run in parallel.", None),
        ("📦", "Result", "Executors send the small answers back; the driver joins them into the final answer.", None)]) +
        call("simple", "Big data in one line", "<p>When data is so large that one computer is too slow or too small, we <b>spread it over many computers</b> and process the pieces at the same time. Spark is the engine for that.</p>"))

    b += block("mr", "🐌 Why not just Hadoop MapReduce? (its limits)", """<p>Hadoop MapReduce was the first big answer. It works, but it has problems:</p>""" + stepper([
        ("📖", "Read from disk", "MapReduce reads data from the <b>disk</b>.", None), ("✍️", "Write to disk again", "After <b>every step</b> it writes the result back to disk. Disks are slow!", None),
        ("🔁", "Repeat work is painful", "Machine learning repeats the same data many times. Each repeat = disk read + write again.", None), ("🕰️", "Only batch", "It is built for big jobs that run and finish. Not for instant answers.", None),
        ("📝", "Lots of code", "Even a small job needs a lot of Java code. SQL, streaming and ML need <b>other</b> separate tools.", None)]) + """
<div class="callout paper"><div class="ic">📝</div><div><b class="t">Say it in the viva</b><p><i>'MapReduce writes intermediate results to disk after every step, so it is slow for iterative and interactive work, supports only batch processing and needs a lot of code. Spark keeps data in memory.'</i></p></div></div>""")

    b += block("batch", "🚰 Batch vs real-time analytics", table(["", "Batch", "Real-time (streaming)"], [
        ["Picture", "🧺 a washing machine: collect clothes, wash all together", "🚰 a tap: water flows and you use it as it comes"], ["Data", "stored first, processed later (a day's sales)", "processed the moment it arrives (each click, each swipe)"],
        ["Answer comes", "after minutes or hours", "within seconds or less"], ["Example", "monthly salary report", "bank fraud alert, live cricket score"], ["Tool", "Hadoop MapReduce, Spark batch", "Spark Streaming, Kafka"]]) +
        grid([("🔄", "Stream processing", "Working on data <b>while it is flowing</b> in - small pieces at a time."), ("🧠", "In-memory processing", "Keeping data in <b>RAM</b> instead of the disk, so the next step reads it instantly.")]) +
        call("simple", "Where is stream processing used?", "<p>Fraud detection, live traffic maps, sensor alerts, 'who is watching now' counters, recommendations while you shop.</p>"))

    b += block("spark", "⚡ What is Spark? Features and benefits", """<p><b>Apache Spark</b> is a fast, general engine for processing big data on a cluster.</p>""" + grid([
        ("🚀", "Fast", "Keeps data in <b>memory</b> between steps. For repeated work it can be many times faster than MapReduce."), ("🧩", "One tool for everything", "Batch, SQL, streaming, machine learning and graphs - all in one system."),
        ("🧑‍💻", "Easy", "Short code in Scala, Python, Java, R or SQL. Interactive shell for trying things."), ("🛡️", "Fault tolerant", "If a machine dies, Spark rebuilds the lost piece from its recipe (<b>lineage</b>)."),
        ("🔌", "Runs anywhere", "Your laptop, a standalone cluster, Hadoop YARN, Kubernetes, the cloud."), ("😴", "Lazy", "It plans first and works only when you ask for the answer - which lets it optimise.")]) + "<h3>The Spark family</h3>" + stepper([
        ("⚙️", "Spark Core", "The engine. Contains <b>RDDs</b>, scheduling and memory handling. Everything sits on top of it.", None), ("🗃️", "Spark SQL", "Tables (<b>DataFrames</b>) and SQL queries on big data.", None),
        ("🌊", "Spark Streaming", "Process live data (with Kafka etc.).", None), ("🤖", "MLlib", "Machine-learning algorithms.", None), ("🕸️", "GraphX", "Graph processing: friends, roads, links.", None)]))

    b += block("vs", "⚔️ Spark vs Hadoop", table(["", "Hadoop (MapReduce)", "Spark"], [
        ["Where it works", "reads/writes the <b>disk</b> between steps", "keeps data in <b>memory</b> between steps"], ["Speed", "slower, especially for repeated work", "much faster for repeated and interactive work"], ["Kind of work", "batch only", "batch + streaming + SQL + ML + graph"],
        ["Code", "long Java programs", "short code (Scala / Python / SQL)"], ["Storage", "has its own: <b>HDFS</b>", "<b>none of its own</b> - reads HDFS, S3, local files, databases"], ["Cost", "needs less RAM", "needs more RAM"]]) +
        call("warn", "Important: they are not enemies", "<p><b>Hadoop = HDFS (storage) + YARN (manager) + MapReduce (processing).</b> Spark replaces <b>only MapReduce</b>. Many companies use Spark <i>on top of</i> HDFS and YARN. That answers the viva question <i>'If Spark is faster, why do we still use Hadoop?'</i> - for its <b>storage (HDFS)</b>, its cluster manager (YARN) and because it needs less memory for very large cheap batch jobs.</p>") +
        quiz("Spark is faster mainly because it...", ["has a bigger disk", "keeps intermediate data in memory instead of writing it to disk", "uses fewer computers"], 1, "In-memory processing: the next step reads from RAM instead of the disk."))

    b += block("arch", "🏗️ How a Spark job runs", stepper([
        ("📝", "You write code", "In Scala or Python, in the shell or a program.", None), ("🧠", "Driver plans", "Spark builds a plan (a <b>DAG</b> - a map of steps) but <b>waits</b> until you ask for a result (an <i>action</i>).", None),
        ("✂️", "Stages and tasks", "The plan is cut into <b>stages</b>, and each stage into small <b>tasks</b> - one per piece (partition) of data.", None), ("🏃", "Executors run tasks", "Tasks run in parallel on the executors of the cluster.", None),
        ("🏁", "Result returns", "The small results go back to the driver and become your answer.", None)]) + table(["Word", "Meaning"], [
        ["Driver", "the program that controls everything (your <code>main</code> / shell)"], ["Executor", "a worker process that runs tasks and stores cached data"], ["Cluster manager", "gives machines to Spark: <b>Standalone</b> (Spark's own), YARN, Kubernetes"],
        ["Partition", "one piece of the data"], ["Task / Stage / Job", "task = work on one partition; stage = group of tasks; job = everything triggered by one action"], ["SparkContext / SparkSession", "the door into Spark. <code>sc</code> and <code>spark</code> are ready-made in the shell"]]))

    b += block("install", "🛠️ Installing Spark as a standalone user", """<p>'Standalone user' = Spark alone on your computer, no Hadoop needed. Two easy ways:</p>""" + tabs([
        ("Easiest: pip", code("bash", """# 1. Java 17 or 21 must be installed:   java -version
# 2. Install PySpark (it also contains Spark and the Scala shell)
pip install pyspark
pyspark                     # Python shell
# the Scala shell program is inside the pyspark package folder:  spark-shell""")),
        ("Download Spark", code("bash", """# 1. Install Java 17 or 21, set JAVA_HOME
# 2. Download Spark from spark.apache.org, unzip it, set SPARK_HOME to that folder
# 3. Add  %SPARK_HOME%\\bin  to PATH (Windows)   or   $SPARK_HOME/bin  (Linux/Mac)
spark-shell                 # Scala shell
pyspark                     # Python shell
spark-submit app.py         # run a finished program""")),
        ("A tiny standalone cluster", code("bash", """# Spark's own cluster manager (Linux/Mac)
$SPARK_HOME/sbin/start-master.sh                       # starts the master; open http://localhost:8080
$SPARK_HOME/sbin/start-worker.sh spark://localhost:7077  # adds one worker
spark-shell --master spark://localhost:7077
# local mode (no cluster at all):   spark-shell --master "local[*]"   (use all CPU cores)"""))]) + table(["Tool", "What it is"], [
        ["<code>spark-shell</code>", "Scala shell. <code>sc</code> and <code>spark</code> are ready"], ["<code>pyspark</code>", "Python shell. <code>sc</code> and <code>spark</code> are ready"], ["<code>spark-submit</code>", "runs a finished program on a cluster"],
        ["Web UI <code>http://localhost:4040</code>", "shows running jobs, stages and tasks (while a shell is open)"]]) +
        call("warn", "Windows note", "<p>On Windows, normal Spark (RDDs, SQL, ML, GraphX; reading and printing) works. But <b>writing files and Spark Streaming</b> need Hadoop's <code>winutils.exe</code> and the <code>HADOOP_HOME</code> setting; without them you see <i>HADOOP_HOME and hadoop.home.dir are unset</i>. If your lab uses Linux or a notebook service, you will not meet this.</p>"))
    return b


def c2():
    b = hero("Cluster Computing · Lesson 2", "Introduction to Scala programming",
             "Scala is the language Spark itself is written in. It is short and clear once you know a few ideas. Every program below was <b>run for real</b> and the output is shown.")

    b += block("why", "🌟 Why Scala? Its features", grid([
        ("🧬", "Object-oriented + functional", "Classes and objects like Java, and functions as values like Python."), ("✂️", "Concise", "Much less code than Java for the same job."), ("🔍", "Type inference", "Scala works out the type for you: <code>val x = 5</code> is an Int."),
        ("☕", "Runs on the JVM", "Compiles to Java byte-code and can use any Java library."), ("🧊", "Immutable by default", "Prefers things that do not change - safer for parallel work."), ("🚀", "Spark's own language", "New Spark features appear in Scala first.")]) +
        call("simple", "How to run Scala code", "<p>Easiest in the exam: open <code>spark-shell</code> and type or paste code. Or save a file <code>hello.scala</code> and run it with the Scala tool. In a shell, each line gives instant feedback.</p>"))

    b += block("basics", "🧱 val, var, types and literals", code("scala", """val name = "Aman"        // val = CANNOT be changed later (like a constant)
var marks = 80           // var = CAN be changed later
marks = 90               // fine
// name = "Riya"         // error: reassignment to val

val age: Int = 20        // you may write the type...
val city = "Delhi"       // ...or let Scala infer it (String)""") + table(["Type", "Literal (how you write it)", "Notes"], [
        ["Int", "<code>42</code>", "whole number"], ["Long", "<code>42L</code>", "bigger whole number (note the L)"], ["Double", "<code>3.14</code>", "decimal number (default)"], ["Float", "<code>3.14f</code>", "smaller decimal (note the f)"],
        ["Boolean", "<code>true</code>, <code>false</code>", ""], ["Char", "<code>'A'</code>", "one letter in SINGLE quotes"], ["String", "<code>\"Hello\"</code>", "text in DOUBLE quotes"], ["Unit", "<code>()</code>", "'nothing useful' (like void)"]]) + code("scala", """val s = "Scala"
println(s"Hello $s, 2 + 3 = ${2 + 3}")   // s"..." puts values inside text
println(s.length + " " + s.toUpperCase)   // methods on a String""") +
        call("warn", "val vs var", "<p><b>val</b> = the name always points to the same value (preferred). <b>var</b> = the name can point to something else later. Use <code>var</code> only for values that really change (counters, running totals).</p>") +
        quiz("Which line gives an ERROR?", ["var a = 5; a = 6", "val b = 5; b = 6", "val c: Int = 5"], 1, "A <code>val</code> cannot be reassigned."))

    b += block("ops", "➕ Operators, if and loops", """<p>In Scala operators are just <b>methods</b>: <code>5 + 3</code> is really <code>5.+(3)</code>.</p>""" + table(["Kind", "Operators"], [["Arithmetic", "<code>+ - * / %</code>"], ["Comparison", "<code>== != &lt; &gt; &lt;= &gt;=</code>"], ["Logical", "<code>&amp;&amp; || !</code>"], ["Assignment", "<code>= += -= *=</code>"]]) + code("scala", """// if/else RETURNS a value
val grade = if (80 >= 60) "Pass" else "Fail"

for (i <- 1 to 3) println(i)          // 1 2 3        (to includes the last)
for (i <- 1 until 3) println(i)       // 1 2          (until stops before)
var n = 3
while (n > 0) { println(n); n -= 1 }  // 3 2 1""") + call("simple", "if is an expression", "<p>In Scala, <code>if/else</code> gives back a value, so you can write <code>val grade = if (...) \"A\" else \"B\"</code> directly. That is why the exam solutions look short.</p>"))

    b += block("funcs", "🔧 Functions", code("scala", """def add(a: Int, b: Int): Int = a + b       // the LAST line is the result (no return needed)
def greet(name: String = "friend") = "Hi " + name   // default value

val square = (x: Int) => x * x             // an anonymous function (a value)
println(add(2, 3))          // 5
println(greet())            // Hi friend
println(square(6))          // 36

List(1, 2, 3).map(x => x * 2)   // pass a function to another function
List(1, 2, 3).map(_ * 2)        // _ is a shortcut for the argument""") + call("simple", "Higher-order function", "<p>A function that <b>takes a function</b> as input (like <code>map</code>) or returns one. This idea is the heart of Spark programs.</p>"))

    b += block("coll", "🧺 Collections - lists, sets, maps and streams", table(["Collection", "Picture", "Example"], [
        ["Array", "fixed-size row, items can be changed", "<code>Array(10, 25, 30)</code>  →  <code>a(0)</code>"], ["List", "chain of items, cannot be changed", "<code>List(1, 2, 3)</code>"], ["Vector", "like a List but fast to read by position", "<code>Vector(1, 2, 3)</code>"],
        ["Set", "no duplicates", "<code>Set(1, 2, 2, 3)</code> → <code>Set(1, 2, 3)</code>"], ["Map", "key → value pairs", "<code>Map(\"Rahul\" -> 85)</code>"], ["Tuple", "a small fixed bundle of different types", "<code>(101, \"Rahul\", 85)</code> → <code>t._3</code>"],
        ["LazyList (Stream)", "a list that computes items only when asked", "<code>LazyList.from(1)</code>"]]) + "<h3>Mutable vs immutable</h3>" + table(["", "Immutable (default)", "Mutable"], [
        ["Meaning", "cannot be changed after creation", "can be changed in place"], ["Add an item", "makes a <b>new</b> collection, original stays", "changes the <b>same</b> object"], ["Examples", "<code>List</code>, <code>Set</code>, <code>Map</code>, <code>Vector</code>", "<code>ListBuffer</code>, <code>mutable.Map</code>, <code>Array</code>"],
        ["Import needed?", "no", "yes: <code>import scala.collection.mutable...</code>"]]) +
        call("simple", "Stream or LazyList?", "<p>Your syllabus says <b>streams</b>. In older Scala that was <code>Stream</code>; in Scala 2.13+ it is called <code>LazyList</code>. Same idea: elements are computed <b>only when needed</b>, so it can even be infinite.</p>") +
        code("scala", """val l = List(1, 2, 3)
l :+ 4            // List(1, 2, 3, 4)   add at end   (new list)
0 +: l            // List(0, 1, 2, 3)   add at start (new list)
l ++ List(9)      // join two lists
l.head  l.tail    // 1   and   List(2, 3)
val t = (101, "Rahul", 85); t._2   // "Rahul" """))

    progs = [
        ("1. Student Result System", "Read three marks, find total, percentage and grade with <code>if / else if</code>. (Input given here: Aman, 80, 90, 85)", "cluster/scala/student_result.scala", "student_result"),
        ("2. Billing System", "Total = price × quantity. Over ₹2000 → 10% discount. Then 5% GST on the discounted amount. (Input: price 500, quantity 5)", "cluster/scala/billing.scala", "billing"),
        ("3. Array analysis", "Loop through the array with a <code>for</code>; <code>var</code> counters change inside the loop.", "cluster/scala/array_analysis.scala", "array_analysis"),
        ("4. Product IDs - remove duplicates", "A <code>Set</code> keeps only different values, so <code>toSet</code> removes duplicates.", "cluster/scala/product_ids.scala", "product_ids"),
        ("5. Marks analysis - List → Set → Vector", "Chain the conversions, then <code>max</code>, <code>min</code>, <code>filter</code>.", "cluster/scala/marks_analysis.scala", "marks_analysis"),
        ("6. Factorial", "n! = n × (n−1)! - a function that calls itself (recursion), plus a one-line <code>foldLeft</code> version.", "cluster/scala/factorial.scala", "factorial"),
        ("7. A Map of student names and marks", "Create, read, add (new map!) and loop over a Map.", "cluster/scala/map_students.scala", "map_students"),
        ("8. map(), filter() and foldLeft()", "<b>map</b> changes every item, <b>filter</b> keeps some, <b>foldLeft</b> combines all into one value.", "cluster/scala/map_filter_foldleft.scala", "map_filter_foldleft"),
        ("9. Mutable vs immutable List", "The immutable <code>List</code> gives a new list; a <code>ListBuffer</code> changes in place.", "cluster/scala/mutable_vs_immutable.scala", "mutable_vs_immutable"),
        ("10. LazyList (streams)", "Compute only what you ask for - even from an endless list.", "cluster/scala/lazylist.scala", "lazylist"),
    ]
    b += block("programs", "💻 The programs (all run for real)", "".join(scala_prog(*p) for p in progs) +
               call("paper", "Paper tips for Scala", "<p>Write <code>val</code> for everything that does not change. Put the grade/discount logic in an <code>if / else if / else</code> that returns a value. Say the formula in a comment (<code>// total = price * qty</code>) - it helps your viva.</p>"))
    return b


def c3():
    from_basics = {}
    for line in CO("rdd_basics").splitlines():
        m = re.match(r"^(\d+) (\w+) -> (.*)$", line)
        if m:
            from_basics[int(m.group(1))] = m.group(3)

    def r(n):
        return from_basics.get(n, "")

    b = hero("Cluster Computing · Lesson 3", "RDDs - Spark's basic building block",
             "An <b>RDD</b> is a big collection of data that is <b>split into pieces</b> spread over many computers. You work on it with a few easy verbs: <i>map, filter, reduce...</i>. All programs here were run in a real Spark shell.")

    b += block("what", "📚 What is an RDD?", """<p><b>Picture:</b> 1000 exam papers to check. You cut the pile into 4 small piles and give one to each of 4 teachers. Each teacher checks their pile <b>at the same time</b>. The pile of papers = the RDD; each small pile = a <b>partition</b>.</p>""" + table(["Letter", "Word", "Plain meaning"], [
        ["R", "<b>Resilient</b>", "survives failures - if a machine dies, Spark <b>rebuilds</b> the lost piece from its recipe (lineage)"], ["D", "<b>Distributed</b>", "split into partitions across many machines"], ["D", "<b>Dataset</b>", "a collection of items (numbers, lines, tuples...)"]]) + grid([
        ("🧊", "Immutable", "You <b>cannot change</b> an RDD. Every operation makes a <b>new</b> RDD."), ("😴", "Lazy", "Operations are only <b>planned</b> until you ask for an answer."), ("🧾", "Lineage", "Spark remembers the chain of steps that made each RDD - that is how it recovers."),
        ("🧮", "In-memory", "Can be kept in RAM with <code>cache()</code> for fast re-use."), ("🔗", "Typed", "Each element has a type: <code>RDD[Int]</code>, <code>RDD[String]</code>, <code>RDD[(String, Int)]</code>.")]) +
        quiz("Which of these is a characteristic of an RDD?", ["Distributed", "Immutable", "Fault tolerant", "All of the above"], 3, "RDDs are distributed, immutable and fault tolerant (resilient).") +
        quiz("Why is an RDD called 'Resilient'?", ["It is stored permanently", "It is fault tolerant - lost pieces can be rebuilt", "It is always sorted"], 1, "Resilient = recovers from failure using its lineage."))

    b += block("lazy", "😴 Transformations vs actions (the most important idea)", """<p>Two kinds of operations. Watch how Spark waits:</p>""" + stepper([
        ("📝", "Transformation", "<code>map, filter, flatMap...</code> <b>describe</b> a change. They return a <b>new RDD</b> but do <b>not run</b> anything yet.", None), ("🗺️", "Plan grows", "Spark just writes the steps in a plan (the lineage / DAG): <i>parallelize → map → filter</i>.", None),
        ("🎬", "Action", "<code>collect, count, take, reduce, foreach...</code> ask for a <b>real answer</b>. <b>Now</b> Spark runs the plan.", None), ("🏁", "Result", "The answer comes back to you (the driver).", None)]) + table(["Transformations (lazy)", "Actions (run now)"], [
        ["<code>map</code>, <code>filter</code>, <code>flatMap</code>", "<code>collect()</code>, <code>take(n)</code>, <code>first()</code>"], ["<code>union</code>, <code>intersection</code>, <code>distinct</code>", "<code>count()</code>, <code>reduce(f)</code>, <code>sum()</code>"], ["<code>reduceByKey</code>, <code>groupByKey</code>, <code>sortByKey</code>, <code>join</code>", "<code>countByValue()</code>, <code>foreach(f)</code>, <code>saveAsTextFile</code>"]]) +
        call("simple", "Why lazy?", "<p>Because Spark can look at the <b>whole plan</b> first and choose the cheapest way - for example, doing the filter before the heavy work. Viva: <i>'Transformations are lazy: they build a plan; an action triggers execution.'</i></p>"))

    b += block("create", "🧱 Creating RDDs", code("scala", """val a = sc.parallelize(Array(10, 20, 30, 40, 50))     // 1. from a local collection
val b = sc.textFile("data/students.txt")               // 2. from a file (one item per line)
val c = a.map(x => x * 2)                              // 3. from another RDD (a transformation)""") +
        call("simple", "Invoking the Spark shell", "<p>Run <code>spark-shell</code>. You will see <code>scala&gt;</code>. <code>sc</code> (SparkContext) and <code>spark</code> (SparkSession) already exist - just type code.</p>"))

    ops = [
        (1, "parallelize", "Make an RDD from numbers", "sc.parallelize(Array(10, 20, 30, 40, 50))"), (2, "textFile", "Read a file into an RDD", 'sc.textFile("data/students.txt")'),
        (3, "map", "Square every number 1 to 10", "sc.parallelize(1 to 10).map(x => x * x)"), (4, "filter", "Keep even numbers of 1 to 20", "sc.parallelize(1 to 20).filter(x => x % 2 == 0)"),
        (5, "flatMap", "Split lines into words", 'lines.flatMap(x => x.split(" "))'), (6, "union", "Join two RDDs (keeps duplicates)", "a.union(b)"),
        (7, "intersection", "Common elements", "a.intersection(b)"), (8, "distinct", "Remove duplicates", "rdd.distinct()"),
        (9, "reduceByKey", "Count each product", "products.map(x => (x, 1)).reduceByKey(_ + _)"), (10, "groupByKey", "Group students by department", "dept.groupByKey()"),
        (11, "sortByKey", "Sort pairs by key", "rdd.sortByKey()"), (12, "join", "Join two (key, value) RDDs by key", "t1.join(t2)"),
        (13, "count", "How many elements?", "rdd.count()"), (14, "take", "First 5 elements", "rdd.take(5)"),
        (15, "countByValue", "Count each distinct value", "products.countByValue()"), (16, "reduce", "Sum all numbers", "rdd.reduce(_ + _)")]
    rows = [[str(n), f"<code>{name}</code>", what, f"<code>{c}</code>", f"<code>{r(n)}</code>"] for n, name, what, c in ops]
    b += block("ops", "🛠️ The 16 RDD operations (your practice questions)", "<p>Each row is one practice question. Results below were printed by a real Spark shell.</p>" + table(["#", "Operation", "Task", "Code", "Result"], rows) +
               code("scala", src("cluster/spark_scala/rdd_basics.scala"), "rdd_basics.scala - the full program") + call("paper", "Reading a result", "<p>Pairs like <code>(A,4)</code> are <b>tuples</b>: <code>(key, value)</code>. <code>reduceByKey</code> and <code>groupByKey</code> work only on RDDs of pairs.</p>"))

    b += block("kv", "⚖️ reduceByKey vs groupByKey", stepper([
        ("📦", "Data on 2 machines", "Machine 1 has <code>(A,1) (A,1) (B,1)</code>. Machine 2 has <code>(A,1) (B,1) (B,1)</code>.", None), ("🧮", "reduceByKey: add locally first", "Each machine first adds its own: <code>(A,2) (B,1)</code> and <code>(A,1) (B,2)</code>. Only <b>3-4 small numbers</b> travel.", None),
        ("📡", "groupByKey: send everything", "Every single <code>(A,1)</code> is sent over the network and added later. <b>Much more traffic.</b>", None), ("🏆", "Winner", "<b>reduceByKey</b> for totals and counts. Use groupByKey only when you really need all the values.", None)]) +
        call("paper", "Viva line", "<p><i>'reduceByKey combines values on each partition before the shuffle, so less data moves across the network; groupByKey moves every value.'</i></p>"))

    b += block("progs", "💻 More RDD programs", code("scala", src("cluster/spark_scala/rdd_programs.scala"), "rdd_programs.scala") + out(CO("rdd_programs")) +
               call("simple", "RDD or DataFrame?", "<p>Use an <b>RDD</b> for unstructured data or when you need full control. Use a <b>DataFrame</b> for table-like data: it has column names and Spark can optimise it better (next lessons).</p>"))

    b += block("shared", "🔁 Caching, shared variables and failures", code("scala", src("cluster/spark_scala/rdd_shared.scala"), "rdd_shared.scala") + out(CO("rdd_shared")) + table(["Idea", "What it is", "Use"], [
        ["<code>cache()</code> / <code>persist()</code>", "keep the RDD in memory (or disk) after first use", "an RDD used again and again (machine learning loops)"], ["<code>checkpoint()</code>", "save the RDD to <b>reliable storage</b> and <b>cut its lineage</b>", "very long chains, or streaming that must recover"],
        ["Broadcast variable", "one <b>read-only</b> copy sent to each machine", "a lookup table used by every task"], ["Accumulator", "a counter workers can <b>only add to</b>; only the driver reads it", "counting bad records"]]) +
        call("paper", "Caching vs checkpointing (viva favourite)", "<p><b>Caching</b> keeps data for speed but <i>keeps the lineage</i> (if lost, it is recomputed). <b>Checkpointing</b> writes data to safe storage and <i>forgets the lineage</i> - used for recovery.</p>") +
        call("paper", "What if an executor fails?", "<p>Spark notices, starts the lost <b>tasks again on another executor</b> and rebuilds the missing partitions from the lineage. The job continues. (Data on the dead executor's cache is recomputed.)</p>") +
        call("warn", "Why avoid collect() on big data?", "<p><code>collect()</code> brings <b>every element to the driver's memory</b>. For a huge RDD the driver runs out of memory. Use <code>take(n)</code>, <code>count()</code>, or save to a file instead.</p>"))
    return b


def c4():
    b = hero("Cluster Computing · Lesson 4", "GraphX - graphs on Spark",
             "A <b>graph</b> is dots joined by lines: people and friendships, cities and roads, web pages and links. GraphX lets Spark work on graphs that are too big for one computer.")

    b += block("what", "🕸️ Graph words", stepper([
        ("⚫", "Vertex", "A dot - a person, a city, a page. Every vertex has a <b>number id</b> (a <code>Long</code>, e.g. <code>1L</code>) and a <b>property</b> (e.g. the name).", None),
        ("➖", "Edge", "A line from one vertex to another, with a property such as 'follows' or '1400 km'. <code>Edge(1L, 2L, 1400)</code> = from vertex 1 to vertex 2.", None),
        ("🏷️", "Property graph", "A graph where vertices and edges <b>carry data</b>. This is what GraphX uses. Edges have a <b>direction</b> (source → destination).", None),
        ("🔺", "Triplet", "One edge together with <b>both its end vertices</b>: <i>Alice —knows→ Bob</i>. Great for printing relationships.", None),
        ("🧮", "Degree", "How many edges touch a vertex. <b>In-degree</b> = arrows coming in, <b>out-degree</b> = arrows going out, <b>degree</b> = both.", None)]) + code("scala", """import org.apache.spark.graphx._

val vertices = sc.parallelize(Seq((1L, "Delhi"), (2L, "Mumbai"), (3L, "Pune")))    // (id, property)
val edges    = sc.parallelize(Seq(Edge(1L, 2L, 1400), Edge(2L, 3L, 150)))          // Edge(from, to, property)
val graph    = Graph(vertices, edges, "Unknown")      // "Unknown" = default property for a missing vertex""") +
        call("simple", "Remember the three ingredients", "<p><b>vertices RDD</b> + <b>edges RDD</b> + <b>a default value</b> → <code>Graph(...)</code>. Always <code>import org.apache.spark.graphx._</code> first.</p>"))

    b += block("ops", "🧰 GraphX features and operations", table(["You write", "You get"], [
        ["<code>graph.vertices</code> / <code>graph.edges</code>", "the vertices / edges as RDDs"], ["<code>graph.numVertices</code> / <code>graph.numEdges</code>", "counts"], ["<code>graph.triplets</code>", "edge + both end vertices"],
        ["<code>graph.inDegrees</code> / <code>outDegrees</code> / <code>degrees</code>", "(vertexId, count) pairs"], ["<code>graph.edges.filter(e => e.attr > 1000)</code>", "only the edges whose property fits"], ["<code>graph.mapVertices</code> / <code>mapEdges</code>", "change the properties"],
        ["<code>graph.subgraph(vpred = ...)</code>", "keep only some vertices/edges"], ["<code>graph.pageRank(0.0001)</code>", "importance score of every vertex"], ["<code>graph.connectedComponents()</code>", "which vertices are joined together"]]) +
        call("simple", "Why graphs on Spark?", "<p>Social networks, road maps and recommendation systems have <b>billions</b> of links. GraphX spreads the vertices and edges over the cluster and ships ready-made algorithms like PageRank.</p>"))

    b += block("programs", "💻 Programs (run for real in spark-shell)", code("scala", src("cluster/spark_scala/graphx.scala"), "graphx.scala") + out(CO("graphx")) + call("paper", "Most connected vertex - how it works", "<p><code>degrees</code> gives <code>(id, connections)</code> for each vertex. <code>reduce((a, b) => if (a._2 > b._2) a else b)</code> keeps the pair with the <b>bigger count</b>. Then look up the name by id.</p>") +
        "<h3>Built-in algorithms</h3>" + code("scala", src("cluster/spark_scala/graphx_algorithms.scala"), "graphx_algorithms.scala") + out(CO("graphx_algorithms")) +
        call("simple", "Reading PageRank", "<p>Bilal is followed by three people, so he gets the <b>highest rank</b>. Farhan follows nobody and nobody follows him, so he has the lowest. PageRank = 'important people are those followed by many'.</p>") +
        quiz("In <code>Edge(1L, 2L, \"knows\")</code> what is <code>\"knows\"</code>?", ["the source vertex id", "the edge property (its data)", "the default vertex"], 1, "<code>Edge(source, destination, property)</code>."))
    return b
