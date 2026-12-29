from lib import *
from p_cluster_a import CO


def c5():
    b = hero("Cluster Computing · Lesson 5", "Spark SQL - tables and queries on big data",
             "Spark SQL lets you use <b>SQL</b> (the language of tables) on data spread over a whole cluster. A <b>DataFrame</b> is a big table with named columns. The programs here ran in a real Spark.")

    b += block("why", "🗃️ Why Spark SQL? Features", grid([
        ("🗣️", "Use SQL or code", "Write <code>SELECT ...</code> or call methods like <code>.groupBy()</code> - both do the same thing."), ("📋", "Named columns", "A DataFrame knows its <b>schema</b> (column names and types), so mistakes are caught early."),
        ("🚀", "Faster than RDDs", "Because it knows the structure, Spark's <b>optimizer (Catalyst)</b> can plan the cheapest way to run the query."), ("📂", "Many formats", "CSV, JSON, Parquet, databases (JDBC), Hive tables."),
        ("🔗", "Joins everywhere", "Join big tables across the cluster in one line.")]) + table(["", "RDD", "DataFrame"], [
        ["Looks like", "a collection of objects", "a <b>table</b> with columns"], ["Schema (column names)", "no", "<b>yes</b>"], ["Optimised by Spark?", "no - runs exactly what you wrote", "<b>yes</b> - Catalyst optimizer"], ["Best for", "unstructured data, full control", "structured / table data"]]) +
        call("paper", "Viva line", "<p><i>'A DataFrame is a distributed table with a schema. Spark SQL can optimise it, so it is generally preferred over RDDs for structured data.'</i></p>"))

    b += block("convert", "🔄 Making DataFrames (and converting an RDD)", code("scala", """import spark.implicits._                          // needed for toDF (already done in spark-shell)

// 1. read a file
val employees = spark.read.option("header", "true").option("inferSchema", "true").csv("data/employees.csv")

// 2. RDD -> DataFrame   (the exam question!)
val rdd = sc.parallelize(Seq((1, "Asha", 60000), (2, "Bilal", 80000)))
val df = rdd.toDF("id", "name", "salary")          // give the column names

// 3. from a case class (the names come from the class)
case class Emp(id: Int, name: String, salary: Int)
val df2 = rdd.map(t => Emp(t._1, t._2, t._3)).toDF()

// 4. with an explicit schema
// spark.createDataFrame(rowRDD, schema)""") + table(["Method", "Use when"], [["<code>toDF(\"a\",\"b\")</code>", "you have an RDD of tuples (quickest)"], ["case class + <code>toDF()</code>", "you want the column names and types from a class"], ["<code>createDataFrame(rdd, schema)</code>", "you want full control of the schema"], ["<code>spark.read.csv/json/parquet</code>", "the data is in a file"]]))

    b += block("concepts", "🧠 Concepts: session, view, query", stepper([
        ("🚪", "SparkSession", "<code>spark</code> - your door to Spark SQL (ready in the shell).", None), ("📋", "DataFrame", "A table of data. <code>df.show()</code> prints it, <code>df.printSchema()</code> shows column types.", None),
        ("🏷️", "Temp view", "<code>df.createOrReplaceTempView(\"employees\")</code> gives the DataFrame a <b>table name</b> so SQL can use it. It is just a name - <b>no data is copied</b> - and it lives only until the session ends.", None),
        ("❓", "spark.sql(...)", "Run SQL text on the view. The answer is <b>another DataFrame</b>.", None), ("📺", ".show()", "An action: the query really runs now and prints the rows.", None)]) +
        call("simple", "What happens when we run SQL on a temporary view?", "<p>Spark <b>parses</b> the SQL, replaces the view name with the DataFrame's plan, <b>optimises</b> it and runs it on the cluster. The view itself stores nothing and disappears when the session ends.</p>"))

    b += block("sql", "📝 SQL pieces: joins, groupBy, orderBy, aggregates, wildcards", table(["Idea", "SQL", "DataFrame way"], [
        ["Pick columns", "<code>SELECT name, salary</code>", "<code>df.select(\"name\", \"salary\")</code>"], ["Filter rows", "<code>WHERE salary &gt; 60000</code>", "<code>df.filter($\"salary\" &gt; 60000)</code>"],
        ["Group + average", "<code>GROUP BY department</code> + <code>AVG(salary)</code>", "<code>df.groupBy(\"department\").avg(\"salary\")</code>"], ["Sort", "<code>ORDER BY avg_salary DESC</code>", "<code>.orderBy(desc(\"avg_salary\"))</code>"],
        ["Join (inner)", "<code>FROM a JOIN b ON a.department = b.department</code>", "<code>a.join(b, \"department\")</code>"], ["Wildcard text match", "<code>WHERE name LIKE 'A%'</code>", "<code>df.filter($\"name\".like(\"A%\"))</code>"]]) + table(["Aggregate", "Meaning"], [
        ["<code>COUNT(*)</code>", "how many rows"], ["<code>SUM(col)</code>", "total"], ["<code>AVG(col)</code>", "average"], ["<code>MIN(col)</code> / <code>MAX(col)</code>", "smallest / biggest"]]) + table(["Wildcard", "Matches"], [
        ["<code>%</code>", "any number of characters (including none): <code>'A%'</code> = starts with A, <code>'%a'</code> = ends with a"], ["<code>_</code>", "exactly one character: <code>'_ob'</code> = Rob, Bob"]]) +
        call("simple", "Join types", "<p><b>INNER</b> = only rows that match in both tables. <b>LEFT</b> = all rows of the left table, with blanks where no match. <b>RIGHT</b> / <b>FULL</b> work the same idea.</p>"))

    b += block("data", "📊 The data we use", table(["id", "name", "department", "salary"], [["1", "Asha", "IT", "60000"], ["2", "Bilal", "IT", "80000"], ["3", "Charu", "HR", "45000"], ["4", "Deepak", "HR", "55000"], ["5", "Esha", "Sales", "50000"], ["6", "Farhan", "Sales", "70000"], ["7", "Geeta", "IT", "70000"]]) +
        "<p>and a second table <code>departments(department, location)</code>: IT→Bengaluru, HR→Delhi, Sales→Mumbai.</p>")

    b += block("scala", "💻 Spark SQL in Scala (run in spark-shell)", code("scala", src("cluster/spark_scala/sparksql.scala"), "sparksql.scala") + out(CO("sparksql")) +
               call("paper", "The two exam favourites", "<p><b>Department-wise average salary:</b> <code>SELECT department, AVG(salary) FROM employees GROUP BY department</code>. <b>INNER JOIN:</b> <code>employees.join(departments, \"department\")</code>. Learn these two by heart.</p>"))

    b += block("py", "🐍 The same in PySpark", code("python", src("cluster/pyspark/sql_demo.py"), "sql_demo.py") + out(CO("sql_demo")) +
               quiz("Which line turns an RDD of tuples into a DataFrame with column names?", ["rdd.collect()", "rdd.toDF(\"id\", \"name\", \"salary\")", "rdd.cache()"], 1, "<code>toDF</code> with the column names (after <code>import spark.implicits._</code> in Scala)."))
    return b


def c6():
    b = hero("Cluster Computing · Lesson 6", "Apache Kafka and Spark Streaming",
             "Kafka is a <b>message highway</b> for live data. Spark Streaming reads those messages and processes them as they arrive. We build up from the post-office picture to the code.")

    b += block("what", "📮 What is Kafka?", """<p><b>Picture:</b> a big <b>notice board</b> in a college, with different boards (<b>topics</b>) for Sports, Exams, Placements. Anyone can pin a notice (<b>producer</b>). Anyone interested reads the board (<b>consumer</b>). Notices stay pinned for a while, so a late reader can still read them.</p>""" + table(["Word", "Plain meaning"], [
        ["<b>Message / event</b>", "one piece of data - a student record, a click, a sensor reading"], ["<b>Topic</b>", "a named stream of messages, e.g. <code>students</code>"], ["<b>Producer</b>", "a program that <b>sends</b> messages to a topic"], ["<b>Consumer</b>", "a program that <b>reads</b> messages from a topic"],
        ["<b>Broker</b>", "one Kafka server that stores messages"], ["<b>Partition</b>", "a topic is cut into partitions - separate ordered lanes"], ["<b>Offset</b>", "the position number of a message inside a partition (0, 1, 2 ...) - like a page number"], ["<b>Consumer group</b>", "consumers that <b>share</b> the work of one topic"],
        ["<b>Replication</b>", "copies of each partition on other brokers for safety"]]))

    b += block("arch", "🏗️ Kafka cluster architecture", stepper([
        ("📤", "Producers", "Apps send messages. A <b>key</b> (e.g. student id) decides which partition a message goes to.", None), ("🏢", "Brokers = the cluster", "Several Kafka servers share the work. A topic's partitions are <b>spread over the brokers</b>.", None),
        ("🛣️", "Partitions", "Topic <code>students</code> has partitions 0, 1, 2. Each is an <b>ordered log</b>: new messages are added at the end with the next offset.", None), ("👯", "Replicas", "Each partition has copies on other brokers. If one broker dies, a copy takes over.", None),
        ("🧭", "Controller", "One broker (the controller) keeps track of who is the leader of each partition. Newer Kafka does this itself (<b>KRaft</b>); older Kafka used <b>ZooKeeper</b>.", None), ("📥", "Consumers", "Read from partitions and remember their offset, so they can continue where they stopped.", None)]) +
        call("simple", "Why does Kafka use partitions?", "<p>For <b>speed and size</b>: partitions let many brokers store data and many consumers read <b>in parallel</b>. Order is guaranteed <b>inside one partition</b>, not across the whole topic.</p>") +
        call("simple", "Can multiple consumers read the same topic?", "<p><b>Yes.</b> Consumers in <i>different groups</i> each get <b>all</b> the messages. Consumers in the <i>same group</i> <b>split</b> the partitions between them (each partition is read by only one consumer of the group).</p>") +
        call("simple", "What if a consumer fails?", "<p>Kafka notices, <b>rebalances</b> the group: the dead consumer's partitions are given to the others. The new reader continues from the <b>last saved offset</b>, so no message is lost.</p>"))

    b += block("flow", "📬 The producer / consumer messaging model", stepper([
        ("✍️", "1. Producer sends", "<code>producer.send('students', {id:101, name:'Rahul'})</code> - the message is appended to a partition of the topic.", None), ("💾", "2. Kafka stores", "The broker writes it to disk (and copies it). It stays for the retention time - <b>even after it is read</b>.", None),
        ("📥", "3. Consumer reads", "The consumer asks for new messages from its offset onwards.", None), ("✅", "4. Offset saved", "The consumer's progress (offset) is saved, so a restart continues from the right place.", None)]) +
        call("simple", "Kafka is not a queue that deletes", "<p>Reading does <b>not</b> remove a message. Different consumers can read the same data, and one consumer can re-read old data by going back to an earlier offset.</p>"))

    b += block("install", "🛠️ Installing Kafka and the first commands", """<p>Kafka needs <b>Java</b>. Download Kafka from kafka.apache.org, unzip it, and follow the <b>quickstart for your version</b> (newer versions use KRaft; older ones start ZooKeeper first). The shape is always:</p>""" + code("bash", """# 1. start the broker (follow the quickstart for your version)
bin/kafka-server-start.sh config/server.properties        # Windows: bin\\windows\\kafka-server-start.bat ...

# 2. create a topic with 3 partitions
bin/kafka-topics.sh --create --topic students --partitions 3 --bootstrap-server localhost:9092

# 3. console producer: type a line + Enter = one message
bin/kafka-console-producer.sh --topic students --bootstrap-server localhost:9092

# 4. console consumer in another window: read everything from the start
bin/kafka-console-consumer.sh --topic students --from-beginning --bootstrap-server localhost:9092

bin/kafka-topics.sh --list --bootstrap-server localhost:9092""") +
        call("warn", "Honest note", "<p>There was no Kafka server on my test computer, and Spark streaming cannot start on Windows without <code>winutils</code>. So the Kafka commands, the producer/consumer code and the streaming code on this page are standard examples that I <b>did not run</b> (I only checked that the Python is valid and the library loads). Run them once on your lab machine before the exam.</p>"))

    b += block("code", "💻 Producer and consumer programs (practical 5)", """<p>Using the Python library <code>kafka-python</code> (<code>pip install kafka-python</code>). Task: <i>exchange student records</i>.</p>""" + tabs([
        ("Producer", code("python", src("cluster/kafka/producer.py"), "producer.py")), ("Consumer", code("python", src("cluster/kafka/consumer.py"), "consumer.py"))]) +
        "<p>Expected on screen (messages travel from one window to the other):</p>" + out("""producer window:
sent {'id': 101, 'name': 'Rahul', 'marks': 85}
sent {'id': 102, 'name': 'Priya', 'marks': 92}
sent {'id': 103, 'name': 'Amit', 'marks': 76}

consumer window:
partition 1 offset 0 -> {'id': 101, 'name': 'Rahul', 'marks': 85}
partition 0 offset 0 -> {'id': 102, 'name': 'Priya', 'marks': 92}
partition 2 offset 0 -> {'id': 103, 'name': 'Amit', 'marks': 76}   (partition numbers can differ)""") +
        call("paper", "Explain in the viva", "<p><b>Serializer</b> turns the dictionary into bytes (Kafka only moves bytes); <b>deserializer</b> turns the bytes back. <code>group_id</code> puts consumers in a group. <code>flush()</code> waits until all messages are really sent.</p>"))

    b += block("spark", "🌊 Spark Streaming with Kafka", """<p>Spark's streaming works in <b>tiny batches</b> ('micro-batches'): every moment it picks up the new messages, processes them like a normal DataFrame, and waits for the next ones.</p>""" + stepper([
        ("📡", "readStream", "<code>spark.readStream.format('kafka')</code> subscribes to a topic. Messages arrive as an <b>endless table</b>.", None), ("🔡", "Convert", "Kafka gives <b>bytes</b>. <code>CAST(value AS STRING)</code> turns them into text.", None),
        ("🧮", "Process", "Use normal DataFrame / SQL operations: filter, group, count.", None), ("📺", "writeStream", "Send each batch to a <b>sink</b>: <code>console</code> (screen), files, or another Kafka topic.", None), ("📌", "Checkpoint", "Spark saves its position (offsets) in the <b>checkpoint folder</b>, so after a crash it continues without losing or repeating data.", None)]) +
        code("python", src("cluster/pyspark/kafka_streaming.py"), "kafka_streaming.py (read from Kafka, print on the console)") +
        "<h3>The streaming flow without Kafka</h3><p>This version needs no Kafka: Spark's <code>rate</code> source invents a row every moment. Everything else (readStream → writeStream to the console) is identical to the Kafka version.</p>" +
        code("python", src("cluster/pyspark/streaming_demo.py"), "streaming_demo.py") + out("""-------------------------------------------
Batch: 0
-------------------------------------------
+---------+-----+
|timestamp|value|
+---------+-----+
+---------+-----+

-------------------------------------------
Batch: 1
-------------------------------------------
+-----------------------+-----+
|timestamp              |value|
+-----------------------+-----+
|2026-12-18 23:10:01.000|0    |
|2026-12-18 23:10:01.200|1    |
|2026-12-18 23:10:01.400|2    |
+-----------------------+-----+
(typical output - the timestamps are your own; it keeps printing a new batch every moment)""") + call("warn", "Streaming on Windows", "<p>On Windows, Spark streaming needs Hadoop's <code>winutils.exe</code> (set <code>HADOOP_HOME</code>), otherwise <code>start()</code> fails with <i>HADOOP_HOME and hadoop.home.dir are unset</i>. I hit exactly this on my Windows test computer, so I could not run the streaming programs here. On a Linux lab machine, WSL or a notebook service (Colab, Databricks) it works without that step.</p>") + table(["Output mode", "Prints"], [["<code>append</code>", "only the <b>new rows</b> since the last batch"], ["<code>update</code>", "only the rows that <b>changed</b>"], ["<code>complete</code>", "the <b>whole</b> result table every time (for aggregations)"]]) +
        call("simple", "How does Spark process Kafka messages?", "<p>In each micro-batch it reads the <b>new offsets</b> of every partition, builds a DataFrame from them, runs your processing, writes the output and records the offsets in the checkpoint.</p>") +
        call("simple", "Why is checkpointing important in streaming?", "<p>A streaming job runs for days. If it crashes, the checkpoint tells Spark <b>exactly where it stopped</b> (offsets and state), so it restarts without losing or double-counting data.</p>"))

    b += block("pipeline", "🚰 Kafka pipelines and ingestion patterns", stepper([
        ("🏭", "Sources", "Web apps, phones, sensors, databases, log files.", None), ("📮", "Kafka (the buffer)", "Collects everything in topics. Sources and processors do not need to know each other.", None), ("⚡", "Spark (the processor)", "Cleans, joins, counts, scores the data (streaming or batch).", None),
        ("🗄️", "Storage", "HDFS, S3, a database or a data warehouse for later analysis.", None), ("📈", "Dashboards / alerts", "People and systems see results within seconds.", None)]) + table(["Ingestion pattern", "Meaning", "Example"], [
        ["Batch ingestion", "load data in big chunks at fixed times", "copy yesterday's sales file every night"], ["Streaming ingestion", "load each event as it happens", "every website click into Kafka"], ["Micro-batch", "tiny batches every second or so", "Spark Structured Streaming"],
        ["Change data capture (CDC)", "send every change made in a database as an event", "a new order row → a Kafka message"], ["Log aggregation", "collect logs from many servers into one place", "app logs → Kafka → search tool"]]))
    return b


def c7():
    b = hero("Cluster Computing · Lesson 7", "Machine learning with Spark MLlib and PySpark",
             "Machine learning = teaching a computer to <b>learn a pattern from examples</b> so it can guess new cases. Spark MLlib does this on big data. All programs below ran for real and the results are printed.")

    b += block("ml", "🤖 What is machine learning? Techniques", stepper([
        ("📚", "Examples", "Past data: hours studied + attendance → did the student pass?", None), ("🧠", "Learn", "The computer finds a pattern (a <b>model</b>).", None), ("🔮", "Predict", "Give it a new student; it guesses pass or fail.", None), ("📏", "Evaluate", "Check the guesses against the truth on data it <b>has not seen</b>.", None)]) + table(["Technique", "Idea", "Examples in your syllabus"], [
        ["<b>Supervised - regression</b>", "predict a <b>number</b> (labelled examples)", "Linear Regression (house price)"], ["<b>Supervised - classification</b>", "predict a <b>category</b> (labelled examples)", "Logistic Regression, Decision Tree, SVM, Naive Bayes (pass/fail)"],
        ["<b>Unsupervised - clustering</b>", "find <b>groups</b> with no labels", "K-means"]]) + call("simple", "PySpark in one line", "<p><b>PySpark</b> = using Spark from <b>Python</b>. Spark MLlib is Spark's machine-learning library; its modern API is <code>pyspark.ml</code> and works on DataFrames.</p>"))

    b += block("concepts", "🔑 Key concepts of Spark ML", table(["Word", "Plain meaning", "Example"], [
        ["<b>DataFrame</b>", "the data table", "columns: area, bedrooms, price"], ["<b>Features</b>", "the inputs the model looks at", "area, bedrooms"], ["<b>Label</b>", "the answer we want to predict", "price (or pass/fail)"],
        ["<b>Transformer</b>", "changes a DataFrame into another (has <code>.transform()</code>)", "<code>VectorAssembler</code>, a trained model"], ["<b>Estimator</b>", "learns from data (has <code>.fit()</code>) and gives a model", "<code>LinearRegression()</code>"],
        ["<b>Pipeline</b>", "a chain of steps run in order", "assembler → scaler → model"], ["<b>Evaluator</b>", "scores predictions", "<code>RegressionEvaluator</code>"]]) + "<h3>The recipe you repeat for every algorithm</h3>" + stepper([
        ("1️⃣", "Make a DataFrame", "<code>spark.createDataFrame(rows, [...])</code> or read a CSV.", None), ("2️⃣", "Assemble features", "<code>VectorAssembler</code> packs all input columns into ONE column called <code>features</code>.", None),
        ("3️⃣", "Split", "<code>randomSplit([0.7, 0.3])</code> into training and testing parts.", None), ("4️⃣", "Fit", "<code>model = Algorithm().fit(train)</code> - learning happens here.", None), ("5️⃣", "Predict", "<code>model.transform(test)</code> adds a <code>prediction</code> column.", None), ("6️⃣", "Evaluate", "an Evaluator gives accuracy, RMSE, R² ...", None)]) +
        call("paper", "Why split into train and test?", "<p>Like a student who sees the <b>exam paper</b> in advance: if you test on the data the model learned from, the score looks great but means nothing. Test on <b>unseen</b> data.</p>"))

    b += block("features", "🔧 Feature extraction and transformation (Unit III)", """<p>Models need <b>numbers</b>. These tools turn raw columns into good numbers:</p>""" + table(["Tool", "Job"], [
        ["<code>StringIndexer</code>", "text categories → numbers (Delhi→0, Mumbai→1)"], ["<code>VectorAssembler</code>", "many columns → one <code>features</code> vector"], ["<code>MinMaxScaler</code> / <code>StandardScaler</code>", "put numbers on the same scale (0-1) so big numbers do not dominate"],
        ["<code>Tokenizer</code>", "sentence → list of words"], ["<code>HashingTF</code> + <code>IDF</code>", "words → numbers showing how important each word is (TF-IDF)"]]) + code("python", src("cluster/pyspark/ml_features.py"), "ml_features.py") + out(CO("ml_features")))

    b += block("linear", "📈 Linear Regression - predict house prices", """<p>Finds the <b>best straight line</b> (or plane) through the data, e.g. <i>price = 0.04 × area + 3 × bedrooms + ...</i>. Used to predict a <b>number</b>.</p>""" + code("python", src("cluster/pyspark/ml_regression.py"), "ml_regression.py") + out(CO("ml_regression")) +
        call("simple", "Reading the result", "<p>The <b>RMSE/MAE</b> are small compared with the prices (tens of lakhs) and <b>R² is close to 1</b>, so the straight line fits well. Your own numbers may differ slightly because the random split differs; the seed makes it repeat here.</p>"))

    b += block("classify", "✅ Classification - Logistic Regression, Decision Tree, Naive Bayes, SVM", """<p>Predict a <b>category</b>: here <b>pass (1) or fail (0)</b> from hours studied and attendance.</p>""" + table(["Algorithm", "Plain idea"], [
        ["<b>Logistic Regression</b>", "draws a boundary and gives a <b>probability</b> of pass (despite the name, it classifies)"], ["<b>Decision Tree</b>", "asks a chain of yes/no questions: <i>hours &gt; 4?</i> then <i>attendance &gt; 70?</i>"], ["<b>Naive Bayes</b>", "uses probabilities: how common is each feature among passers vs failers?"],
        ["<b>SVM</b> (support vector machine)", "finds the <b>widest gap</b> line that separates the two classes"]]) + code("python", src("cluster/pyspark/ml_classification.py"), "ml_classification.py") + out(CO("ml_classification")) +
        call("warn", "A tiny dataset gives a lumpy score", "<p>With only a handful of test rows, accuracy jumps in big steps (like 1.00 or 0.75). Real projects use much more data. In the viva say: <i>'The data is small, so the accuracy is only a demonstration.'</i></p>"))

    b += block("kmeans", "🎯 K-means clustering", """<p>No labels here. We ask: <i>'split these customers into <b>k</b> groups of similar customers'</i>. Watch the idea:</p>""" + stepper([
        ("📍", "Pick k centres", "Choose k = 3. Put 3 starting 'centres' on the map.", None), ("🧲", "Assign", "Every point joins the <b>nearest centre</b>.", None), ("↔️", "Move", "Each centre moves to the <b>average</b> of its points.", None), ("🔁", "Repeat", "Assign and move again until nothing changes. You now have 3 groups.", None)]) +
        code("python", src("cluster/pyspark/ml_kmeans.py"), "ml_kmeans.py") + out(CO("ml_kmeans")) + call("simple", "Choosing k", "<p>You choose <b>k</b> yourself (try 2, 3, 4 and compare). K-means is <b>unsupervised</b> because no answers were given.</p>"))

    b += block("eval", "📏 Evaluation: confusion matrix, R², RMSE, MAE, heat map", """<h3>Regression: how far off are the guesses?</h3><p>Tiny example. Real prices 10, 20, 30. Model said 12, 18, 33. Errors = 2, −2, 3.</p>""" + table(["Measure", "Idea", "Our example"], [
        ["<b>MAE</b> (mean absolute error)", "average size of the errors (ignore + / −)", "(2 + 2 + 3) / 3 = <b>2.33</b>"], ["<b>RMSE</b> (root mean squared error)", "like MAE but <b>big errors count extra</b>", "√((4 + 4 + 9) / 3) = <b>2.38</b>"],
        ["<b>R²</b>", "how much of the ups-and-downs the model explains. 1 = perfect, 0 = no better than guessing the average", "1 − 17 / 200 = <b>0.915</b>"]]) + "<h3>Classification: the confusion matrix</h3>" + table(["", "Model said PASS", "Model said FAIL"], [
        ["<b>Really PASS</b>", "✅ <b>TP</b> true positive", "❌ <b>FN</b> false negative (missed)"], ["<b>Really FAIL</b>", "❌ <b>FP</b> false positive (false alarm)", "✅ <b>TN</b> true negative"]]) + table(["Measure", "Formula", "Plain meaning"], [
        ["Accuracy", "(TP + TN) / all", "how often the model is right"], ["Precision", "TP / (TP + FP)", "when it says PASS, how often is it right?"], ["Recall", "TP / (TP + FN)", "of the real passers, how many did it find?"]]) +
        "<h3>Correlation heat map</h3><p>A <b>correlation</b> between two columns is a number from <b>−1 to +1</b>: +1 = they rise together, −1 = one rises while the other falls, 0 = unrelated. A <b>heat map</b> paints that table with colours so patterns jump out.</p>" +
        code("python", src("cluster/pyspark/ml_heatmap.py"), "ml_heatmap.py") + out(CO("ml_heatmap")) +
        call("paper", "Reading it", "<p>Area and price have correlation close to <b>+1</b>: bigger houses cost more. Red/warm squares = strong positive; blue = negative.</p>") +
        quiz("A model has R² = 0.95. What does that mean?", ["It is 95% accurate on every row", "It explains about 95% of the variation in the target - a good fit", "It made 95 mistakes"], 1, "R² is the share of the target's variation the model explains."))
    return b


def c8():
    b = hero("Cluster Computing · Lesson 8", "Your practice questions - solved and mapped",
             "Every question from your <b>Practice questions</b> files (the Word list and both PowerPoints) is here with the <b>lesson that teaches it</b> and the key idea. All programs were run.")

    qs = [
        ("1", "Scala: factorial of a number", "c2-scala.html#programs", "recursion: <code>n * factorial(n-1)</code>, or <code>foldLeft</code>"),
        ("2", "PySpark: Linear Regression (house prices)", "c7-spark-ml.html#linear", "assemble features → fit → predict → RMSE/MAE/R²"),
        ("3", "RDD of 1 to 20, filter even numbers", "c3-rdd.html#ops", "<code>sc.parallelize(1 to 20).filter(x => x % 2 == 0)</code>"),
        ("4", "Kafka producer and consumer (student records)", "c6-kafka-streaming.html#code", "producer sends JSON; consumer reads with a group id"),
        ("5", "Spark SQL: department-wise average salary", "c5-spark-sql.html#scala", "<code>GROUP BY department</code> + <code>AVG(salary)</code>"),
        ("6", "Scala: Map of student names and marks", "c2-scala.html#programs", "<code>Map(\"Rahul\" -&gt; 85, ...)</code>"),
        ("7", "PySpark: K-means clustering", "c7-spark-ml.html#kmeans", "<code>KMeans(k=3).fit(data)</code>, then <code>clusterCenters()</code>"),
        ("8", "RDD: word frequency with reduceByKey()", "c3-rdd.html#progs", "<code>flatMap(split)</code> → <code>map((w,1))</code> → <code>reduceByKey(_+_)</code>"),
        ("9", "PySpark: Logistic Regression (pass/fail)", "c7-spark-ml.html#classify", "label 0/1, features = hours + attendance"),
        ("10", "GraphX: most connected vertex", "c4-graphx.html#programs", "<code>degrees</code> + <code>reduce</code> to keep the biggest count"),
        ("11", "Scala: map(), filter(), foldLeft()", "c2-scala.html#programs", "change all / keep some / combine into one"),
        ("12", "PySpark: read streaming data from Kafka, show on console", "c6-kafka-streaming.html#spark", "<code>readStream.format('kafka')</code> → <code>writeStream.format('console')</code>"),
        ("13", "Spark: convert an RDD into a DataFrame", "c5-spark-sql.html#convert", "<code>rdd.toDF(\"id\", \"name\", \"salary\")</code>"),
        ("14", "PySpark: Decision Tree classification", "c7-spark-ml.html#classify", "<code>DecisionTreeClassifier(maxDepth=3)</code>"),
        ("15", "Scala: mutable vs immutable List", "c2-scala.html#programs", "<code>List</code> gives a new list; <code>ListBuffer</code> changes in place"),
        ("16", "Spark: maximum and minimum of an RDD", "c3-rdd.html#progs", "<code>rdd.max()</code>, <code>rdd.min()</code>"),
        ("17", "PySpark: Naive Bayes classification", "c7-spark-ml.html#classify", "<code>NaiveBayes()</code> (features must not be negative)"),
        ("18", "Scala: sequence with LazyList", "c2-scala.html#programs", "<code>LazyList.from(1).take(5)</code>"),
        ("19", "Spark SQL: INNER JOIN of two DataFrames", "c5-spark-sql.html#scala", "<code>a.join(b, \"department\")</code>"),
        ("20", "PySpark: RMSE, MAE and R² of a regression model", "c7-spark-ml.html#eval", "<code>RegressionEvaluator(metricName=...)</code>"),
    ]
    b += block("docx", "📄 The 20 programs from your Word file", table(["#", "Question", "Learn / run it", "Key idea"], [[n, q, f"<a href='{link}'>open</a>", idea] for n, q, link, idea in qs]))

    ppt = [
        ("PPT 1 · Q1", "Student Result System (name, 3 marks → total, %, grade)", "c2-scala.html#programs"), ("PPT 1 · Q2", "Billing System (10% discount over ₹2000, 5% GST)", "c2-scala.html#programs"),
        ("PPT 1 · Q3", "Analyse an array: sum, largest, even/odd count", "c2-scala.html#programs"), ("PPT 1 · Q4", "Product IDs: List → Set → unique count", "c2-scala.html#programs"), ("PPT 1 · Q5", "Marks: List → Set → Vector, highest, lowest, above 60", "c2-scala.html#programs"),
        ("PPT 2 · 1-16", "parallelize, textFile, map, filter, flatMap, union, intersection, distinct, reduceByKey, groupByKey, sortByKey, join, count, take, countByValue, reduce", "c3-rdd.html#ops"),
        ("PPT 2 · 17", "Student marks RDD: all records, count, marks > 80, highest", "c3-rdd.html#progs"), ("PPT 2 · GraphX", "cities (edges > 1000 km), vertex/edge counts, Alice→Bob→Charlie triplets, the A-B-C-D graph with degrees", "c4-graphx.html#programs"),
        ("PPT 2 · MCQs", "'Which is a characteristic of RDD?' → all of the above. 'Why Resilient?' → fault tolerant.", "c3-rdd.html#what")]
    b += block("ppts", "🎞️ From your two PowerPoints", table(["Where", "Question", "Lesson"], [[a, q, f"<a href='{l}'>open</a>"] for a, q, l in ppt]) +
              call("warn", "A trap I found by testing", "<p>The PowerPoint writes pairs like <code>sc.parallelize(Array((\"A\", 80), (\"B\", 75)))</code>. On the <b>new Spark 4 shell</b> this gives <i>'overloaded method apply with alternatives ... cannot be applied'</i>. It works on older Spark 3 labs. Safe fix: use <code>Seq(...)</code> or <code>List(...)</code> instead of <code>Array(...)</code> for lists of pairs. All programs here use <code>Seq</code>.</p>"))

    b += block("which", "🧭 Which tool for which question?", table(["Words in the question", "Use", "Lesson"], [
        ["'Scala program', val, var, Map, List, factorial", "plain Scala", "<a href='c2-scala.html'>2</a>"], ["'RDD', parallelize, textFile, reduceByKey, word count", "RDD (<code>sc</code>)", "<a href='c3-rdd.html'>3</a>"], ["'GraphX', vertex, edge, degree, social network", "GraphX", "<a href='c4-graphx.html'>4</a>"],
        ["'Spark SQL', DataFrame, join, average salary", "<code>spark.sql</code> / DataFrame", "<a href='c5-spark-sql.html'>5</a>"], ["'Kafka', producer, consumer, streaming", "Kafka + Structured Streaming", "<a href='c6-kafka-streaming.html'>6</a>"], ["'PySpark', regression, classification, K-means, RMSE", "<code>pyspark.ml</code>", "<a href='c7-spark-ml.html'>7</a>"]]))

    b += block("skeleton", "✍️ Paper skeletons - the shape of each answer", tabs([
        ("RDD", code("scala", """val rdd = sc.parallelize(Seq(...))          // or sc.textFile("file.txt")
val result = rdd.map(...)                   // or filter / flatMap / reduceByKey
result.collect().foreach(println)           // an ACTION - makes it run""")),
        ("GraphX", code("scala", """import org.apache.spark.graphx._
val vertices = sc.parallelize(Seq((1L, "A"), (2L, "B")))
val edges = sc.parallelize(Seq(Edge(1L, 2L, "knows")))
val graph = Graph(vertices, edges, "Unknown")
graph.degrees.collect()       // or numVertices, triplets, edges.filter(...)""")),
        ("Spark SQL", code("scala", """val df = rdd.toDF("a", "b")             // or spark.read.option("header","true").csv("f.csv")
df.createOrReplaceTempView("t")
spark.sql("SELECT a, AVG(b) FROM t GROUP BY a").show()""")),
        ("ML (PySpark)", code("python", """from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression      # or LogisticRegression / DecisionTreeClassifier / KMeans ...
spark = SparkSession.builder.getOrCreate()
df = spark.createDataFrame(rows, ["x1", "x2", "label"])
data = VectorAssembler(inputCols=["x1", "x2"], outputCol="features").transform(df)
train, test = data.randomSplit([0.7, 0.3], seed=1)
model = LinearRegression(featuresCol="features", labelCol="label").fit(train)
model.transform(test).show()""")),
        ("Kafka", code("python", """producer = KafkaProducer(bootstrap_servers="localhost:9092", value_serializer=lambda v: json.dumps(v).encode())
producer.send("topic", {"id": 1}); producer.flush()
consumer = KafkaConsumer("topic", bootstrap_servers="localhost:9092", auto_offset_reset="earliest",
                         value_deserializer=lambda v: json.loads(v.decode()))
for m in consumer: print(m.value)"""))]))

    b += block("plan", "⏱️ A 90-minute plan", """<div class="exam-timer" data-plan='[{"m":10,"t":"Read + choose","d":"decide the tool for each question","c":"#6366f1"},{"m":30,"t":"Scala / RDD","d":"easiest, most marks - do these first","c":"#d9480f"},{"m":20,"t":"SQL / GraphX","d":"short programs","c":"#0ea5e9"},{"m":15,"t":"ML or Kafka","d":"use the skeleton, change names","c":"#f59e0b"},{"m":15,"t":"Dry run + viva notes","d":"one reason per step","c":"#8b5cf6"}]'>
<div class="clock">1:30:00</div><div class="timeline"></div><p class="now mini"></p><p><button class="btn start">▶ Start</button> <button class="btn ghost reset">Reset</button></p></div>""" +
        call("paper", "Marks tip", "<p>Even if you cannot finish, write the <b>skeleton</b> and one comment per step (<code># 1. read the data  # 2. group  # 3. show</code>). Logic earns marks.</p>"))
    return b


def c9():
    b = hero("Cluster Computing · Lesson 9", "Viva questions - with simple answers",
             "Your 20 viva practice questions are first, then more by topic. Click a question to reveal the answer. Say answers in <b>your own words</b>.")
    qs = [
        ("yours", "Why is Spark called an in-memory computing framework?", "Because it keeps intermediate data in the <b>memory (RAM)</b> of the executors instead of writing it to disk after each step. Reading memory is far faster than reading disk, especially for repeated work."),
        ("yours", "If Spark is faster than MapReduce, why do we still use Hadoop?", "Spark replaces only <b>MapReduce</b>, not Hadoop itself. We still use Hadoop's <b>HDFS</b> for cheap, reliable storage and <b>YARN</b> to manage the cluster. Spark usually runs on top of them. Hadoop MapReduce also needs less memory for huge cheap batch jobs."),
        ("yours", "Can an RDD be modified after creation? Why?", "<b>No - RDDs are immutable.</b> Each transformation creates a <b>new</b> RDD. This makes recovery easy (rebuild from lineage) and safe for parallel work."),
        ("yours", "What happens if an Executor fails during Spark execution?", "The driver notices, <b>re-runs the lost tasks on another executor</b> and rebuilds missing partitions from the <b>lineage</b>. The job continues without the user doing anything."),
        ("yours", "Why are transformations called lazy operations?", "They only <b>record</b> what to do (the lineage / DAG) and do not run until an <b>action</b> is called. This lets Spark optimise the whole plan and avoid unnecessary work."),
        ("yours", "What is the difference between collect() and take()?", "<code>collect()</code> brings <b>all</b> elements to the driver. <code>take(n)</code> brings only the <b>first n</b>."),
        ("yours", "Why should we avoid using collect() on very large datasets?", "All the data would be sent to the driver's memory, which can run out of memory and crash. Use <code>take</code>, <code>count</code>, or save the result to a file."),
        ("yours", "Can a Scala val contain a mutable collection?", "<b>Yes.</b> <code>val</code> means the <i>reference</i> cannot point to a different object, but the object itself can still change if it is mutable: <code>val buf = ListBuffer(1,2); buf += 3</code> works."),
        ("yours", "Why is Scala preferred for functional programming?", "Functions are <b>values</b> (can be passed around), collections have <b>map / filter / fold</b>, data is <b>immutable by default</b>, and the code is short. It also mixes object-oriented style."),
        ("yours", "What happens when two keys have the same value in a Map?", "Nothing special - <b>values can repeat</b>. Only <b>keys must be unique</b>. If the same <b>key</b> is added twice, the last value replaces the earlier one (<code>Map(\"a\"-&gt;1, \"a\"-&gt;2)</code> gives <code>Map(a -&gt; 2)</code>)."),
        ("yours", "Why is reduceByKey() generally preferred over groupByKey() for aggregation?", "<code>reduceByKey</code> <b>combines values on each partition first</b>, so much less data is shuffled across the network. <code>groupByKey</code> sends every value."),
        ("yours", "What is the difference between caching and checkpointing?", "<b>Cache</b>: keep data in memory for speed; the lineage is <b>kept</b>. <b>Checkpoint</b>: save data to reliable storage and <b>cut the lineage</b>; used for recovery and very long chains."),
        ("yours", "How does GraphX represent relationships between users?", "As a <b>property graph</b>: users are <b>vertices</b> (id + properties) and each relationship (follows, friend) is a directed <b>edge</b> (source id, destination id, property), stored as two RDDs."),
        ("yours", "Why is DataFrame generally preferred over RDD for structured data processing?", "It has a <b>schema</b> (named columns) and Spark's <b>Catalyst optimizer</b> plans the query, so it is usually faster and shorter. It also supports SQL."),
        ("yours", "What happens when we execute a SQL query on a temporary view?", "Spark parses the SQL, maps the view name to the DataFrame's plan, optimises it and runs it. The view stores no data and exists only for the session."),
        ("yours", "Why does Kafka use partitions?", "To <b>scale</b>: partitions spread the data over brokers and let many consumers read in <b>parallel</b>. Order is kept inside a partition."),
        ("yours", "Can multiple consumers read from the same Kafka topic?", "Yes. Different consumer groups each receive <b>all</b> messages; consumers inside one group <b>share</b> the partitions."),
        ("yours", "What happens if a Kafka consumer fails?", "The group <b>rebalances</b>: its partitions go to other consumers, which continue from the last <b>committed offset</b>."),
        ("yours", "How does Spark process messages received from Kafka?", "In <b>micro-batches</b>: each batch reads the new offsets from the partitions into a DataFrame, applies the processing, writes to the sink and stores the offsets in the checkpoint."),
        ("yours", "Why is checkpointing important in streaming applications?", "A stream runs continuously. The checkpoint stores progress (offsets) and state so after a failure or restart Spark continues exactly where it stopped, with no loss or duplicates."),
        ("spark", "What is Apache Spark?", "A fast, general engine for big-data processing on a cluster, with in-memory computing and libraries for SQL, streaming, machine learning and graphs."),
        ("spark", "What are the limitations of MapReduce?", "Disk read/write after every step, slow for iterative and interactive work, batch only, lots of code, separate tools for other tasks."),
        ("spark", "Batch vs real-time analytics?", "Batch processes stored data later in big chunks; real-time processes each event as it arrives."),
        ("spark", "Name the Spark components.", "Spark Core (RDD), Spark SQL, Spark Streaming, MLlib and GraphX."),
        ("spark", "What are Driver, Executor and Cluster Manager?", "Driver = controls the job; Executors = workers that run tasks and hold cached data; Cluster manager = allocates machines (Standalone, YARN, Kubernetes)."),
        ("spark", "What is lineage / DAG?", "The recorded chain of transformations that built an RDD. Used for planning and for recomputing lost partitions."),
        ("scala", "val vs var?", "<code>val</code> cannot be reassigned; <code>var</code> can."),
        ("scala", "What is type inference?", "The compiler works out the type from the value: <code>val x = 5</code> is an Int."),
        ("scala", "Mutable vs immutable collections?", "Immutable ones never change (operations return new collections); mutable ones change in place."),
        ("scala", "What is a LazyList / Stream?", "A list whose elements are computed only when needed; it can be infinite."),
        ("scala", "What does foldLeft do?", "Starts with an initial value and combines it with each element from the left into one result."),
        ("rdd", "Name some transformations and actions.", "Transformations: map, filter, flatMap, union, distinct, reduceByKey, join. Actions: collect, count, take, reduce, foreach."),
        ("rdd", "What are broadcast variables and accumulators?", "Broadcast = a read-only value sent once to every executor. Accumulator = a counter that tasks can only add to; only the driver reads it."),
        ("sql", "How can an RDD be converted to a DataFrame?", "<code>toDF(names)</code> after <code>import spark.implicits._</code>, <code>createDataFrame(rdd, schema)</code>, or via a case class."),
        ("sql", "Name join types in Spark SQL.", "Inner, left outer, right outer, full outer (plus cross and semi/anti joins)."),
        ("sql", "What do % and _ mean in LIKE?", "<code>%</code> = any number of characters; <code>_</code> = exactly one character."),
        ("ml", "Supervised vs unsupervised learning?", "Supervised uses labelled examples (regression, classification). Unsupervised has no labels and finds structure (clustering)."),
        ("ml", "Transformer vs Estimator?", "Estimator learns with <code>fit()</code> and returns a model; Transformer changes a DataFrame with <code>transform()</code>."),
        ("ml", "What do RMSE, MAE and R² measure?", "MAE = average absolute error; RMSE = root of average squared error (big errors weigh more); R² = share of variation explained (1 is perfect)."),
        ("ml", "What is a confusion matrix?", "A table of actual vs predicted classes: true/false positives and negatives. Accuracy, precision and recall come from it."),
        ("ml", "How does K-means work?", "Pick k centres, assign each point to the nearest centre, move centres to the average of their points, repeat until stable."),
        ("kafka", "What is a Kafka topic, broker and offset?", "Topic = named stream; broker = Kafka server; offset = a message's position number inside a partition."),
    ]
    cats = [("all", "All"), ("yours", "Your 20"), ("spark", "Spark basics"), ("scala", "Scala"), ("rdd", "RDD"), ("sql", "Spark SQL"), ("kafka", "Kafka"), ("ml", "Spark ML")]
    b += block("qs", "🗣️ Practise out loud", '<div class="filters">' + "".join(f'<button data-f="{k}">{t}</button>' for k, t in cats) + "</div>" + "".join(qa(c, q, a) for c, q, a in qs) +
               call("paper", "Viva tip", "<p>Draw the picture: <b>driver → executors → tasks → memory</b>, or <b>producer → topic (partitions) → consumer group</b>. A quick sketch makes any answer clearer.</p>"))
    return b
