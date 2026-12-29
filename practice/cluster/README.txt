CLUSTER COMPUTING practice programs  (INT315: Spark, Scala, RDD, GraphX, Spark SQL, Kafka, PySpark ML)
=====================================================================================================
Run everything from THIS folder (practice/cluster), so "data/..." paths work.
You need Java 17 or 21.  Easiest way to get Spark:   pip install pyspark
(that gives you pyspark and the Scala shell "spark-shell" inside the pyspark package folder)

data/           small sample files used by the programs
scala/          plain Scala programs (no Spark): student result, billing, array analysis, lists/sets/maps, factorial, LazyList ...
                run:  scala scala/factorial.scala          (or paste the code into spark-shell)
spark_scala/    Spark programs in Scala: RDD operations, shared variables, GraphX, Spark SQL
                run:  spark-shell -i spark_scala/rdd_basics.scala        (type :quit to leave)
pyspark/        Spark SQL, machine learning (regression, classification, K-means, features, heat map), streaming
                run:  python pyspark/ml_regression.py
kafka/          Kafka producer and consumer (needs a running Kafka broker, and:  pip install kafka-python)

Good to know
------------
* All programs except the Kafka ones and the streaming ones were run for real (Spark 4.3, Scala 2.13) and give the outputs shown on the lesson pages.
* Kafka needs a Kafka server; Spark Streaming on Windows needs Hadoop's winutils.exe (HADOOP_HOME). Those were not run on the test computer.
* On Spark 4.x, sc.parallelize(Array(("A", 80), ("B", 75))) fails to compile in spark-shell. Use Seq(...) or List(...) for lists of pairs.
