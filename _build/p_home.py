from lib import *


def home():
    mongo_ids = ",".join(s for s, _, _ in MONGO)
    django_ids = ",".join(s for s, _, _ in DJANGO)
    cluster_ids = ",".join(s for s, _, _ in CLUSTER)
    b = hero("Practical exam + viva", "MongoDB and Django - from zero to paper-ready",
             "You have <b>about 90 minutes to write a program on paper</b>, then a <b>viva</b>. These pages teach everything from the very start, in plain words, with animations, live practice boxes and <b>tested</b> code.")

    b += block("picture", "🎯 Your exam in one picture", stepper([
        ("📖", "Read", "Read all tasks calmly. Underline nouns and numbers. (5-10 min)", None), ("🧩", "Plan", "Write the schema (MongoDB fields or Django models) at the top of the page. (5 min)", None),
        ("✍️", "Write", "Write the code task by task, easiest and most valuable first. (50 min)", None), ("🔍", "Dry run", "Test your code on 3 sample rows by hand. Fix brackets and names. (10 min)", None),
        ("🗣️", "Viva", "Explain every step in simple words. You learn exactly that here. (viva)", None)]))

    b += block("tracks", "📚 Choose a track", """<div class="grid">
<a class="big-card" href="mongodb/m1-basics.html" data-lessons=\"""" + mongo_ids + """\"><div class="em" style="font-size:2.4rem">🍃</div><h3>MongoDB track</h3><p>7 lessons: basics → CRUD → schema → aggregation → Python/Jupyter → <b>all practicals solved (interactive!)</b> → <b>viva deck</b>.</p><div class="bar"><i></i></div><p class="mini count"></p></a>
<a class="big-card" href="django/d1-setup.html" data-lessons=\"""" + django_ids + """\"><div class="em" style="font-size:2.4rem">🎸</div><h3>Django track</h3><p>10 lessons: setup → views/URLs → templates → forms → models/ORM → login → <b>practicals</b> → <b>viva</b> → <b>10 INT253 problems</b> → <b>boilerplate studio</b>.</p><div class="bar"><i></i></div><p class="mini count"></p></a>
<a class="big-card" href="cluster/c1-spark-basics.html" data-lessons=\"""" + cluster_ids + """\"><div class="em" style="font-size:2.4rem">⚡</div><h3>Cluster Computing track</h3><p>9 lessons: Spark → Scala → RDDs → GraphX → Spark SQL → Kafka/Streaming → PySpark ML → <b>your practice questions solved</b> → viva.</p><div class="bar"><i></i></div><p class="mini count"></p></a>
<a class="big-card" href="plan.html"><div class="em" style="font-size:2.4rem">⏱️</div><h3>Exam game plan</h3><p>The 90-minute timer, how to write on paper, what to do when stuck, and printable cheat sheets.</p></a></div>""" +
        call("simple", "Your progress is saved", "<p>At the bottom of every lesson there is an <b>'I finished this lesson'</b> tick. The bars above fill as you tick. (Saved in this browser only.)</p>"))

    b += block("path", "🗓️ A study path that works", table(["Session", "Do this", "Time"], [
        ["1", "MongoDB lessons 1-2. Use the practice box until CRUD feels easy.", "~2 h"], ["2", "MongoDB lessons 3-4. Play with the pipeline player. Redo the 4 pipelines <b>without looking</b>.", "~2 h"],
        ["3", "MongoDB lessons 5-6. Run <code>practice/mongo</code> on your laptop. Then rewrite the <b>short version on paper</b>.", "~3 h"], ["4", "Django lessons 1-3. Make the hello page and a template yourself.", "~2 h"],
        ["5", "Django lessons 4-6. Build the add-order form and login.", "~3 h"], ["6", "Django lesson 7. Rewrite models + views on paper with the timer on.", "~2 h"], ["7", "Both viva pages out loud + one <b>full timed mock</b> of each subject.", "~3 h"]]) +
        call("paper", "The rule that wins exams", "<p><b>Understand → type it → write it on paper without looking → explain it aloud.</b> If you can do the last two, the exam is easy.</p>"))

    b += block("files", "🗃️ Practice files you can run", table(["File", "What it is"], [
        ["<code>practice/mongo/seed_data.py</code>", "puts 40 practice orders into MongoDB (<code>python seed_data.py</code>)"], ["<code>practice/mongo/restaurant_dashboard.ipynb</code>", "the full 8-task Jupyter notebook (open with <code>jupyter notebook</code>)"],
        ["<code>practice/mongo/paper_version.py</code>", "the SHORT version you can write by hand"], ["<code>practice/mongo/variations.py</code>", "answers to likely follow-up questions"], ["<code>practice/mongo/ai_demo.py</code>", "BSON types, a prediction from MongoDB data, a first machine-learning model"], ["<code>practice/mongo/test_dashboard.py</code>", "self-check that proves the notebook code is correct (optional)"],
        ["<code>practice/django_restaurant/</code>", "the complete Django website with 8 automatic tests (<code>python manage.py test</code>)"],
        ["<code>practice/cluster/</code>", "Scala, RDD, GraphX, Spark SQL, PySpark ML, streaming and Kafka programs - all run for real except the Kafka ones"],
        ["<a href='assets/docs/INT253_Django_Syllabus.pdf'><code>assets/docs/INT253_Django_Syllabus.pdf</code></a>", "Official Django syllabus PDF (saved for reference)"],
        ["<a href='assets/docs/CSE494_MongoDB_Syllabus.pdf'><code>assets/docs/CSE494_MongoDB_Syllabus.pdf</code></a>", "Official MongoDB syllabus PDF (saved for reference)"],
        ["<a href='assets/docs/CSE494-B_Sample_Paper_Practice_Questions.docx'><code>assets/docs/CSE494-B_Sample_Paper_Practice_Questions.docx</code></a>", "MongoDB sample paper DOCX (reference only — our pages teach the concepts with fresh original examples)"]]) +
        call("tip", "Everything was tested", "<p>The MongoDB code was run against a MongoDB-compatible test server and compared with independent calculations. The Django project passes its 8 tests. The answers on these pages are the <b>real</b> outputs, not typed by hand.</p>"))

    b += block("syllabus", "✅ Syllabus map", """<h3>MongoDB - CSE494 Intelligent NoSQL Databases</h3>""" + table(["Unit", "Topic", "Lesson"], [
        ["I", "NoSQL, SQL vs NoSQL, CAP, data models, architecture, install, shell, Compass, Atlas", "<a href='mongodb/m1-basics.html'>Lesson 1</a>"], ["II", "Databases, collections, documents, BSON, CRUD, indexes", "<a href='mongodb/m2-crud.html'>2</a>, <a href='mongodb/m3-schema.html'>3</a>, <a href='mongodb/m6-practical.html#bson'>6 (BSON lab)</a>"],
        ["III", "Schema design, embedding vs referencing, relationships, validation, case studies", "<a href='mongodb/m3-schema.html'>3</a>, <a href='mongodb/m6-practical.html#patients'>6 (validators &amp; case studies)</a>"], ["IV", "Indexing, explain(), aggregation", "<a href='mongodb/m3-schema.html'>3</a>, <a href='mongodb/m4-aggregation.html'>4</a>, <a href='mongodb/m6-practical.html#index-ai'>6</a>"],
        ["V", "Python (PyMongo), Node.js (Mongoose), CRUD from code, AI predictive analytics, AI-driven query optimization", "<a href='mongodb/m5-python-jupyter.html'>5</a>, <a href='mongodb/m6-practical.html#index-ai'>6</a>"], ["VI", "Mini project, best practices for production, viva, recap, future trends (AI-augmented databases, AutoML)", "<a href='mongodb/m6-practical.html'>6 (Practical pack)</a>, <a href='mongodb/m7-viva.html'>7 (Viva deck)</a>"]]) +
        """<h3>Django - INT253 Web Development in Python using Django</h3>""" + table(["Unit", "Topic", "Lesson"], [
        ["I", "Install, project/app, structure, manage.py", "<a href='django/d1-setup.html'>Lesson 1</a>"], ["II", "Views, URLs, parameters, regex, HTTP, errors", "<a href='django/d2-views-urls.html'>Lesson 2</a>"],
        ["III", "Templates, DTL, inheritance, debugging, testing", "<a href='django/d3-templates.html'>Lesson 3</a>"], ["IV", "Forms, GET/POST, CSRF, validation, POST redirect", "<a href='django/d4-forms.html'>Lesson 4</a>"],
        ["V", "Models, migrations, shell, ORM, foreign keys, admin, database config", "<a href='django/d5-models.html'>Lesson 5</a>"], ["VI", "Cookies, sessions, users, login/logout", "<a href='django/d6-auth.html'>Lesson 6</a>"],
        ["Practicals", "Medical Store inventory, cookie theme switcher, timed session exam, Library Book Management (A2), Restaurant dashboard", "<a href='django/d7-practical.html'>7 (Practical pack)</a>, <a href='django/d8-viva.html'>8 (Viva)</a>, <a href='django/d9-practice-set.html'>9 (10 problems)</a>, <a href='django/d10-boilerplate.html'>10 (Boilerplate)</a>"]]) +
        """<h3>Cluster Computing - INT315</h3>""" + table(["Unit", "Topic", "Lesson"], [
        ["I", "Limitations of MapReduce, batch vs real-time, in-memory, Spark features, install, Spark vs Hadoop", "<a href='cluster/c1-spark-basics.html'>Lesson 1</a>"], ["II", "Scala: features, data types, operators, type inference, mutable vs immutable, functions, lists, maps, streams", "<a href='cluster/c2-scala.html'>Lesson 2</a>"],
        ["III", "RDDs (create, functions, operations, shell, shared variables), GraphX, feature extraction", "<a href='cluster/c3-rdd.html'>3</a>, <a href='cluster/c4-graphx.html'>4</a>, <a href='cluster/c7-spark-ml.html#features'>7 (features)</a>"],
        ["IV", "Spark SQL: RDD to DataFrame, joins, groupBy, orderBy, aggregates, wildcards", "<a href='cluster/c5-spark-sql.html'>Lesson 5</a>"], ["V", "Kafka fundamentals, cluster architecture, install, Spark integration, producer/consumer, pipeline, ingestion", "<a href='cluster/c6-kafka-streaming.html'>Lesson 6</a>"],
        ["VI", "ML and PySpark, MLlib, Linear/Logistic Regression, Decision Tree, K-means, SVM, Naive Bayes, confusion matrix, R², RMSE, MAE, heat map", "<a href='cluster/c7-spark-ml.html'>Lesson 7</a>"],
        ["Practicals", "mllib, spark sql, graphx, spark streaming, kafka producer/consumer", "<a href='cluster/c8-exam-solutions.html'>Lesson 8</a>"]]))
    return b


def plan():
    b = hero("Exam day", "The 90-minute game plan",
             "Marks come from <b>correct logic, neat structure and clear explanation</b> - not from typing speed. This page is your calm routine for the exam hall.")

    b += block("timer", "⏱️ Practise with a real countdown", """<div class="exam-timer" data-plan='[{"m":8,"t":"Read","d":"read every task, underline nouns and numbers","c":"#6366f1"},{"m":7,"t":"Plan","d":"write the schema / models and one sample row","c":"#0a8f4e"},{"m":50,"t":"Write","d":"easiest and most valuable tasks first","c":"#0ea5e9"},{"m":10,"t":"Dry run","d":"trace 3 rows; check brackets, commas, names","c":"#ef4444"},{"m":15,"t":"Viva notes","d":"one reason for every step","c":"#8b5cf6"}]'>
<div class="clock">1:30:00</div><div class="timeline"></div><p class="now mini"></p><p><button class="btn start">▶ Start</button> <button class="btn ghost reset">Reset</button></p></div>""" +
        call("simple", "Do one full mock for each subject", "<p>Set a timer, close these pages, and write the solution on paper. Then compare. One honest mock teaches more than three more readings.</p>"))

    b += block("first5", "🧭 The first 5 minutes - same every time", """<label class="check"><input type="checkbox" data-ck="plan-1"><span>Read <b>all</b> tasks once without writing.</span></label>
<label class="check"><input type="checkbox" data-ck="plan-2"><span>Underline every <b>noun</b> and <b>number</b> → these are your fields.</span></label>
<label class="check"><input type="checkbox" data-ck="plan-3"><span>Write the <b>schema</b> (MongoDB sample document / Django models) at the top.</span></label>
<label class="check"><input type="checkbox" data-ck="plan-4"><span>Mark the tasks: ⭐ easy, ⭐⭐ medium. Do ⭐ first.</span></label>
<label class="check"><input type="checkbox" data-ck="plan-5"><span>Write the imports / setup lines and leave space for each task.</span></label>
<p>Try the underline trick on the real question - click the yellow words:</p>
<div class="detective-wrap"><div class="detective">
1. Display the top 3 <span class="hl" data-f="restaurant">restaurants</span> by <span class="hl" data-f="amount, status">revenue</span>.<br>
2. Add a minimum order <span class="hl" data-f="amount">amount</span> filter.<br>
3. Display the most popular <span class="hl" data-f="food_item, quantity">food item</span>.<br>
4. Calculate the percentage of <span class="hl" data-f="status">cancelled</span> orders.<br>
5. Display the <span class="hl" data-f="city">city</span>-wise sales chart.<br>
6. Add a <span class="hl" data-f="customer">customer</span>-wise order history.<br>
7. Add a button to export filtered orders to CSV.<br>
8. Add a new order using an interactive form <span class="hl" data-f="order_id, order_date">(needs an id and a date)</span>.
</div><div class="fields"></div><p><button class="btn small ghost reveal-all">Reveal all fields</button></p></div>""")

    b += block("paper", "✍️ How to write code on paper", grid([
        ("📐", "Leave space", "Start each task on a new part of the page with its number. Leave 2 blank lines - you will want to add things."), ("🔤", "Write less code", "Use small functions. Reuse: the filter used for Task 2 is reused for Task 7."),
        ("💬", "Comment the WHY", "One short comment per block, e.g. <code># remove cancelled orders first</code>. It helps the viva and shows understanding."), ("🏷️", "Same names everywhere", "Pick field names once (top of page) and never change them."),
        ("↔️", "Indent with care", "Python needs indentation. Use 4 spaces or one clear tab; draw a faint line if it helps."), ("🧮", "Match every bracket", "After writing a pipeline, touch each <code>{</code> and tick its <code>}</code> with your pen.")]) +
        "<h3>Syntax traps (check these in your dry run)</h3>" + table(["Where", "Trap", "Correct"], [
            ["MongoDB / Python", "forgetting the comma between stages or fields", "<code>{...}, {...}</code>"], ["Python dict", "unquoted keys", "<code>{\"status\": \"Cancelled\"}</code>"], ["Python", "<code>true</code> / <code>null</code>", "<code>True</code> / <code>None</code>"],
            ["PyMongo", "using <code>find()</code> result like a list", "<code>list(orders.find(...))</code>"], ["PyMongo", "<code>amount</code> instead of <code>\"$amount\"</code> inside $group", "field value needs <code>$</code> in quotes"],
            ["Django", "<code>{{ }}</code> vs <code>{% %}</code> mixed up", "variables <code>{{ }}</code>, logic <code>{% %}</code>"], ["Django", "POST form without <code>{% csrf_token %}</code>", "add it inside the form"],
            ["Django", "forgot <code>migrate</code> or the app in <code>INSTALLED_APPS</code>", "do both after creating models"], ["Django", "view without <code>return</code>", "return render / redirect"]]))

    b += block("stuck", "🪜 If you are stuck", stepper([
        ("1️⃣", "Say it in words", "Write the task as 3 plain sentences: 'filter these, group by this, sort that'.", None), ("2️⃣", "Draw a tiny example", "Three rows on paper. What should the answer be?", None),
        ("3️⃣", "Write the easy part", "Even just the imports and connect line earn marks.", None), ("4️⃣", "Write the logic as comments", "<code># 1. remove cancelled  # 2. group by restaurant  # 3. sort  # 4. top 3</code>", None),
        ("5️⃣", "Move on", "Do not lose 20 minutes on one task. Come back at the end.", None)]))

    b += block("viva", "🗣️ During the viva", """<ul><li><b>Explain your code top to bottom</b> in your own simple words - what each block does and <i>why</i>.</li><li>Use the real-life comparison you learned (table = Excel sheet, view = chef...).</li>
<li>If asked something you do not know: say what you <b>do</b> know, then 'I am not fully sure about the rest'. Do not invent.</li><li>Ask for a pen: <b>draw</b> the pipeline or the request journey. Pictures show understanding.</li></ul>
<div class="grid"><a class="big-card" href="mongodb/m7-viva.html"><b>🍃 MongoDB viva Q&amp;A</b><p>40 questions with simple answers</p></a><a class="big-card" href="django/d8-viva.html"><b>🎸 Django viva Q&amp;A</b><p>40 questions with simple answers</p></a><a class="big-card" href="cluster/c9-viva.html"><b>⚡ Cluster Computing viva Q&amp;A</b><p>Your 20 questions + 20 more</p></a></div>""")

    b += block("sheets", "🖨️ One-page cheat sheets (press Print)", """<p><button class="btn" onclick="window.print()">🖨️ Print this page / save as PDF</button> &nbsp; <span class="mini">The menus, animations and buttons disappear in print - only the sheets stay.</span></p>
<div class="two"><div><h3>🍃 MongoDB skeleton</h3>""" + code("python", """from pymongo import MongoClient
import pandas as pd
orders = MongoClient()["restaurant_db"]["orders"]

# top N
list(orders.aggregate([
 {"$match": {"status": {"$ne": "Cancelled"}}},
 {"$group": {"_id": "$restaurant",
             "total": {"$sum": "$amount"}}},
 {"$sort": {"total": -1}}, {"$limit": 3}]))

# filter / count / one / update / delete
orders.find({"amount": {"$gte": 500}}, {"_id": 0})
orders.count_documents({"status": "Cancelled"})
orders.insert_one({...})
orders.update_one({"order_id": 1}, {"$set": {...}})
orders.delete_one({"order_id": 1})
pd.DataFrame(rows).to_csv("x.csv", index=False)""") + """</div><div><h3>🎸 Django skeleton</h3>""" + code("python", """# models.py
class Order(models.Model):
    customer = models.ForeignKey(Customer,
        on_delete=models.CASCADE, related_name="orders")
    amount = models.PositiveIntegerField()

# urls.py
path("customer/<int:customer_id>/", views.history, name="history")

# views.py
def history(request, customer_id):
    c = get_object_or_404(Customer, id=customer_id)
    return render(request, "orders/h.html",
                  {"orders": c.orders.all()})

# ORM group-by
Order.objects.values("restaurant__name") \\
  .annotate(rev=Sum("amount")).order_by("-rev")[:3]

# commands: makemigrations, migrate, runserver, test""") + "</div></div>")
    return b
