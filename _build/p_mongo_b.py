import re

from lib import *
import outputs

O = outputs.get()


def cells():
    text = src("mongo/restaurant_dashboard.py")
    parts = re.split(r"^# %%(.*)$", text, flags=re.M)
    return [body.strip("\n") for tag, body in zip(parts[1::2], parts[2::2]) if "[markdown]" not in tag]


CELLS = cells()   # 0 connect, 1..8 = tasks 1..8


def m5():
    b = hero("MongoDB · Lesson 5", "Python, PyMongo and Jupyter widgets",
             "The exam program is a <b>Jupyter notebook</b>. This lesson gives you every tool it uses, one small piece at a time: Jupyter, PyMongo, pandas, a chart, and buttons/forms.")

    b += block("jupyter", "📓 Jupyter notebook in 2 minutes", """
<p>A notebook is a page made of <b>cells</b>. You write a little code in a cell, press <b>Shift + Enter</b>, and the result appears right under it. Variables stay alive between cells - so a later cell can use something made earlier.</p>""" + grid([
        ("🟦", "Code cell", "Python code. Press <kbd>Shift</kbd>+<kbd>Enter</kbd> to run."), ("📝", "Markdown cell", "Plain text for headings and notes. Use it for the task titles."),
        ("🔁", "Kernel", "The Python 'engine' behind the notebook. If things act weird: <b>Kernel → Restart &amp; Run All</b>."), ("📦", "Variables stay", "If cell 5 uses <code>orders</code>, cell 2 must have been run first.")]) + code("bash", """pip install pymongo pandas matplotlib ipywidgets notebook
jupyter notebook          # opens the notebook in your browser""") +
        call("warn", "Run order matters", "<p>If you get <code>NameError: name 'orders' is not defined</code>, you skipped the connect cell. Run cells from the <b>top</b>.</p>"))

    b += block("pymongo", "🐍 PyMongo - talk to MongoDB from Python", """<p>PyMongo is a Python library. Three lines connect you; after that the methods have the <b>same names</b> as in the shell (just with <code>snake_case</code> and quotes around keys).</p>""" + code("python", CELLS[0], "Step 0 - connect") + out(O["peek"]) + table(
        ["Shell", "PyMongo (Python)"], [["<code>insertOne({...})</code>", "<code>insert_one({...})</code>"], ["<code>find({...})</code>", "<code>find({...})</code> (returns a cursor - wrap with <code>list(...)</code>)"],
                                        ["<code>findOne({...})</code>", "<code>find_one({...})</code>"], ["<code>updateOne(f, {$set: ...})</code>", "<code>update_one(f, {\"$set\": ...})</code>"],
                                        ["<code>deleteMany({...})</code>", "<code>delete_many({...})</code>"], ["<code>countDocuments({...})</code>", "<code>count_documents({...})</code>"],
                                        ["<code>aggregate([...])</code>", "<code>aggregate([...])</code> (wrap with <code>list(...)</code>)"], ["<code>sort({amount: -1})</code>", "<code>.sort(\"amount\", -1)</code> or <code>.sort([(\"amount\", -1)])</code>"]]) +
        call("warn", "Three Python-only traps", "<p><b>1.</b> <code>find()</code> returns a cursor, not a list → use <code>list(orders.find(...))</code>. <b>2.</b> Write <code>True/False/None</code> with capital letters. <b>3.</b> Each result has an <code>_id</code> of type ObjectId - hide it with <code>{\"_id\": 0}</code> as the second argument of <code>find</code>.</p>"))

    b += block("data", "📥 Getting data into MongoDB", """<p>The exam may give a <b>CSV file</b> or ready data. To load a CSV into a collection:</p>""" + code("python", """import pandas as pd
df = pd.read_csv("orders_sample.csv")            # read the file into a table (DataFrame)
orders.delete_many({})                            # optional: empty the collection first
orders.insert_many(df.to_dict("records"))        # list of dictionaries -> many documents
print(orders.count_documents({}))""") + call("simple", "Practice files", "<p>In <code>practice/mongo/</code> you have <b>seed_data.py</b> (run <code>python seed_data.py</code> once to fill MongoDB with 40 orders) and <b>orders_sample.csv</b> (the same data as a file).</p>"))

    b += block("pandas", "🐼 pandas - the neat table", """<p>pandas turns a list of documents into a table that prints nicely and can be saved as CSV. You only need <b>five</b> things:</p>""" + code("python", """import pandas as pd
rows = list(orders.find({"amount": {"$gte": 500}}, {"_id": 0}))   # list of dicts
df = pd.DataFrame(rows)                    # 1. make the table
display(df)                                # 2. show it nicely in Jupyter (or just write df on the last line)
df.sort_values("amount", ascending=False)  # 3. sort
df.groupby("city")["amount"].sum()         # 4. group and add (an alternative to $group)
df.to_csv("filtered_orders.csv", index=False)   # 5. save to a CSV file""") +
        call("tip", "Empty result", "<p>If <code>rows</code> is empty, the DataFrame has no columns and <code>df[\"city\"]</code> crashes. Check <code>if df.empty:</code> first.</p>"))

    b += block("chart", "📊 A chart in 4 lines", code("python", """import matplotlib.pyplot as plt
plt.bar(df["city"], df["sales"])      # x values, bar heights
plt.title("City-wise sales"); plt.xlabel("City"); plt.ylabel("Sales (Rs)")
plt.show()""") + "<p>Other charts: <code>plt.pie(df['sales'], labels=df['city'])</code> for a pie, <code>plt.plot(x, y)</code> for a line.</p>" +
        call("paper", "Paper tip", "<p>Draw a tiny sketch of the chart on paper with labelled axes. Examiners love seeing that you know what the chart shows.</p>"))

    b += block("widgets", "🎛️ ipywidgets - buttons, menus and forms", """<p>Widgets are ready-made controls. The pattern is always the same - <b>make a control → write what happens → connect them</b>:</p>""" + stepper([
        ("🧱", "Make a widget", "<code>btn = widgets.Button(description=\"Export\")</code>", None), ("🛠️", "Write a function", "<code>def export_csv(button): ...</code> - what should happen when it is pressed", None),
        ("🔗", "Connect", "<code>btn.on_click(export_csv)</code>", None), ("🖥️", "Show it", "<code>display(btn)</code> puts it on the page. Press it, and your function runs.", None)]) + tabs([
        ("Button", code("python", """import ipywidgets as widgets
from IPython.display import display, clear_output

btn = widgets.Button(description="Say hi", button_style="success")
msg = widgets.Output()               # a box where we print results

def on_press(button):
    with msg:                        # print INTO the box
        clear_output()               # wipe the old message first
        print("Hello from the button!")

btn.on_click(on_press)
display(btn, msg)""")),
        ("Menu & slider", code("python", """city_menu = widgets.Dropdown(options=["Delhi", "Mumbai"], description="City")
amount = widgets.IntSlider(value=0, min=0, max=1500, step=50, description="Min amount")
name_box = widgets.Text(description="Name")
qty_box = widgets.IntText(value=1, description="Quantity")

city_menu.value      # read what the user chose
amount.value         # read the slider number""")),
        ("interact (the shortcut)", code("python", """def show(min_amount):
    print("You chose", min_amount)

widgets.interact(show, min_amount=widgets.IntSlider(min=0, max=1500, step=50))
# interact builds the control for you AND calls show() every time the slider moves""")),
        ("Whole form", code("python", CELLS[8].split("def add_order")[0], "form fields"))]) +
        call("simple", "Why Output + clear_output?", "<p>Without <code>Output</code>, text printed by a button may appear in the wrong place. <code>clear_output()</code> removes the old message so the screen does not fill up.</p>") +
        call("bad", "If widgets show as plain text", "<p>Run <code>pip install ipywidgets</code> in the same environment as the notebook, restart the kernel, and refresh the page.</p>"))

    b += block("node", "🟩 Bonus: the same thing in Node.js (Mongoose)", """<p>Your syllabus also mentions Node.js. You only need the idea:</p>""" + code("js", """const mongoose = require("mongoose");
await mongoose.connect("mongodb://localhost:27017/restaurant_db");

const Order = mongoose.model("Order", new mongoose.Schema({
  customer: String, amount: Number, status: String
}));

await Order.create({ customer: "Aman", amount: 560, status: "Delivered" });   // insert
const big = await Order.find({ amount: { $gt: 500 } });                        // find""") + call("simple", "Mongoose in one line", "<p>Mongoose lets you <b>describe a schema in code</b> (types of each field) on top of MongoDB. PyMongo has no built-in schema - you just send dictionaries.</p>"))

    b += block("errors", "🚑 Errors you will meet (and the fix)", table(["Error", "What it means", "Fix"], [
        ["<code>ServerSelectionTimeoutError</code>", "MongoDB is not running", "Start the MongoDB service; check the port 27017"], ["<code>NameError: name 'orders' is not defined</code>", "You skipped the connect cell", "Run the cells from the top"],
        ["<code>KeyError: 'city'</code>", "That column does not exist (maybe empty result)", "Print <code>df.columns</code>; check spelling; check <code>df.empty</code>"], ["<code>ObjectId is not JSON serializable</code>", "<code>_id</code> cannot be turned into JSON/CSV", "Hide it: <code>find({...}, {\"_id\": 0})</code>"],
        ["<code>TypeError: 'Cursor' object is not subscriptable</code>", "You used <code>[ ]</code> on a cursor", "<code>list(orders.find(...))</code> first"], ["Button does nothing", "Function not connected", "Did you call <code>btn.on_click(function)</code> (without brackets) and <code>display(btn)</code>?"]]))
    return b


def m6():
    q = '<img class="qimg" src="../assets/exam_question.png" alt="The practical question: 8 tasks for the customer restaurant orders dashboard">'
    b = hero("MongoDB · Lesson 6", "The exam question - solved, step by step",
             "This is the real kind of question you showed me. We solve all 8 tasks, then you learn the <b>short version for paper</b>, the <b>follow-up questions</b> the examiner may ask, and a <b>90-minute plan</b>.")

    b += block("read", "👀 Step 1 - Understand the question", """<div class="two"><div>""" + q + """</div><div>
<p>It is a Jupyter notebook called <b>'customer Restaurant orders data'</b>. A dashboard already exists ('Dashboard is ready!'). You must <b>add 8 features</b> to it. In plain words:</p>
<ol><li>Show the best 3 restaurants by money earned.</li><li>Let the user type a minimum amount and show only bigger orders.</li><li>Show which food was ordered the most.</li><li>What percent of orders were cancelled?</li><li>A bar chart: sales of each city.</li><li>Pick a customer and see all their orders.</li><li>A button that saves the filtered orders as a CSV file.</li><li>A form to add a new order.</li></ol></div></div>""" +
        call("paper", "Do this first (5 minutes)", "<p>Underline the nouns → they are your fields (see Lesson 3, 'Schema detective'). Write the sample document on paper. If the schema is <b>given</b>, copy its field names exactly.</p>") +
        call("simple", "Which fields do the tasks need?", "<p><code>restaurant, amount, status, food_item, quantity, city, customer</code> + <code>order_id, order_date</code> for the new-order form. Our practice data has exactly these.</p>"))

    b += block("setup", "🔌 Step 2 - Connect and load", """<p>Run <code>python seed_data.py</code> once (or load the CSV - Lesson 5). Then the first cell:</p>""" + code("python", CELLS[0]) + out(O["peek"]) +
        call("simple", "Say in viva", "<p>'<code>MongoClient</code> connects to the MongoDB server on port 27017. <code>db</code> is the database, <code>orders</code> is the collection - like a table.'</p>"))

    def task(n, title, idea, cell, output, viva, extra=""):
        return f"""<h3 id="t{n}" style="scroll-margin-top:90px">Task {n} - {title}</h3><div class="callout simple"><div class="ic">💡</div><div><b class="t">Idea in plain words</b><p>{idea}</p></div></div>{extra}{code("python", cell)}{out(output)}<div class="callout paper"><div class="ic">🗣️</div><div><b class="t">Viva line</b><p>{viva}</p></div></div>"""

    b += block("tasks", "🧩 Step 3 - The 8 tasks", "".join([
        task(1, "Top 3 restaurants by revenue", "Throw away cancelled orders, <b>group</b> by restaurant adding the amounts, <b>sort</b> big to small, keep <b>3</b>. (Pipeline from Lesson 4.)", CELLS[1], O["t1"], "'<code>$group</code> makes one bucket per restaurant; <code>$sum</code> adds the amounts; <code>$sort</code> -1 means descending; <code>$limit</code> keeps the top 3. I removed cancelled orders first because they earned no money.'"),
        task(2, "Minimum order amount filter", "<code>find({'amount': {'$gte': n}})</code> keeps orders of at least <i>n</i> rupees. A <b>slider</b> gives <i>n</i>; <code>widgets.interact</code> re-runs the function whenever the slider moves. We save the result in <code>filtered_df</code> so Task 7 can export it.", CELLS[2], O["t2"] + "\n...", "'<code>$gte</code> means greater than or equal. The result is stored in a global DataFrame so the export button can reuse it.'"),
        task(3, "Most popular food item", "'Popular' = ordered the most, so add up the <b>quantity</b> for each food, sort, keep the first one.", CELLS[3], O["t3"], "'I grouped by <code>food_item</code>, summed <code>quantity</code>, sorted descending and limited to 1.' (If the examiner says popular = most <i>orders</i>, use <code>{\"$sum\": 1}</code> instead.)"),
        task(4, "Percentage of cancelled orders", "Two counts and one division: <code>cancelled ÷ total × 100</code>.", CELLS[4], O["t4"], "'<code>count_documents</code> counts documents that match. Percentage = cancelled divided by total times 100.'"),
        task(5, "City-wise sales chart", "Group by city (cancelled removed), then draw a bar chart with matplotlib.", CELLS[5], O["t5"] + "\n(plus a bar chart: Delhi is the tallest bar)", "'I used an aggregation to get one total per city and <code>plt.bar</code> to draw it.'"),
        task(6, "Customer-wise order history", "Fill a <b>dropdown</b> with the different customers (<code>distinct</code>), and when one is picked show that customer's orders, newest first.", CELLS[6], O["t6"] + "\n...", "'<code>distinct</code> gives the unique customer names. <code>find</code> with the customer's name, sorted by date descending.'"),
        task(7, "Button: export filtered orders to CSV", "A <b>Button</b> whose function saves <code>filtered_df</code> with <code>to_csv</code>. Move the slider in Task 2 first.", CELLS[7], O["t7"], "'<code>on_click</code> connects the button to my function. <code>to_csv</code> writes the table to a file; <code>index=False</code> leaves out the row numbers.'"),
        task(8, "Add a new order with a form", "Text boxes + a dropdown + a button. On click: make the next <code>order_id</code> (biggest + 1), build a dictionary, <code>insert_one</code> it, print a message.", CELLS[8], O["t8"], "'The form fields are widgets. The button handler reads their <code>.value</code>, makes a document and calls <code>insert_one</code>. The new order_id is the largest existing id plus one.'")]))

    b += block("paper", "✍️ Step 4 - The SHORT version for paper", """<p>If you must <b>write by hand</b>, you cannot copy 100 lines. This version (about 45 lines) does <b>all 8 tasks</b> and was tested. Copy the shape, not every word.</p>""" + code("python", src("mongo/paper_version.py"), "short version") +
        call("paper", "What to write first (priority order)", "<p>① imports + connect (3 lines) → ② Task 1 (pipeline) → ③ Tasks 3, 4 → ④ Task 2 + 7 together (filter and export share <code>df</code>) → ⑤ Task 5 chart → ⑥ Task 6 → ⑦ Task 8. If time runs out, write the <b>logic</b> in plain words for the missing tasks - partial marks!</p>") +
        call("simple", "Can't remember a widget?", "<p>You may replace a widget with a plain function and say: 'in the notebook I would connect this to a button/dropdown with <code>ipywidgets</code>'. Logic first, decoration second.</p>"))

    b += block("followups", "🎲 Step 5 - Follow-up questions the examiner may ask", """<p>Each is <b>the same idea with a small change</b>. All were tested on our data.</p>""" + tabs([
        ("City revenue", code("python", src("mongo/variations.py", "def revenue_in_city", "def average_order_value"))),
        ("Average per customer", code("python", src("mongo/variations.py", "def average_order_value", "def orders_per_month"))),
        ("Orders per month", code("python", src("mongo/variations.py", "def orders_per_month", "def cancel_rate_per_restaurant"))),
        ("Cancel % per restaurant", code("python", src("mongo/variations.py", "def cancel_rate_per_restaurant", "def search_food"))),
        ("Search food by name", code("python", src("mongo/variations.py", "def search_food", "def top_customers"))),
        ("Top customers", code("python", src("mongo/variations.py", "def top_customers", "def cancel_order"))),
        ("Cancel / delete", code("python", src("mongo/variations.py", "def cancel_order")))]) +
        call("tip", "The pattern for ALL of them", "<p><b>$match</b> (which documents?) → <b>$group</b> (bucket by what? add what?) → <b>$sort</b> → <b>$limit</b>. Ask yourself those four questions and you can build any of these.</p>"))

    b += block("plan", "⏱️ Step 6 - Your 90 minutes", """<div class="exam-timer" data-plan='[{"m":10,"t":"Read + plan","d":"underline nouns, write the sample document","c":"#6366f1"},{"m":10,"t":"Connect + Task 1","d":"imports, connect, top-3 pipeline","c":"#0a8f4e"},{"m":30,"t":"Tasks 2 to 6","d":"filter, popular food, cancelled %, chart, history","c":"#0ea5e9"},{"m":15,"t":"Tasks 7 and 8","d":"export button, new-order form","c":"#f59e0b"},{"m":10,"t":"Dry run","d":"trace 3 rows by hand; check brackets and field names","c":"#ef4444"},{"m":15,"t":"Viva notes","d":"one-line reason for every step","c":"#8b5cf6"}]'>
<div class="clock">1:30:00</div><div class="timeline"></div><p class="now mini"></p><p><button class="btn start">▶ Start</button> <button class="btn ghost reset">Reset</button></p></div>""" +
        call("paper", "Dry run = free marks", "<p>Take <b>3 sample rows</b>, write them on paper, and trace Task 1 by hand: which rows survive <code>$match</code>? what does each group add up to? This proves you understand - and catches mistakes.</p>"))
    return b


def m7():
    b = hero("MongoDB · Lesson 7", "Viva questions - with simple answers",
             "Click a question to reveal the answer. Say each answer in your own words, in <b>2-3 short sentences</b>. Use the filter buttons to focus on one topic.")
    qs = [
        ("basics", "What is NoSQL?", "Databases that do not use fixed tables. They store data in flexible ways - documents, key-value pairs, columns or graphs."),
        ("basics", "What is MongoDB?", "A free, popular NoSQL <b>document database</b>. It stores data as JSON-like (BSON) documents inside collections."),
        ("basics", "SQL vs NoSQL - the main difference?", "SQL: fixed schema, tables, joins. NoSQL (MongoDB): flexible schema, documents, usually no joins, easier to spread over many machines."),
        ("basics", "What is a document? A collection?", "A <b>document</b> is one record (key-value pairs, like a row). A <b>collection</b> is a group of documents (like a table)."),
        ("basics", "What is BSON? How is it different from JSON?", "Binary JSON. MongoDB stores BSON because it is faster to search and supports more types (Date, ObjectId, Decimal128). JSON is plain text."),
        ("basics", "What is _id?", "A unique field every document has - the primary key. MongoDB makes an <b>ObjectId</b> if you do not give one."),
        ("basics", "Name the four NoSQL types with an example each.", "Key-value (Redis), document (MongoDB), column-oriented (Cassandra), graph (Neo4j)."),
        ("basics", "Explain the CAP theorem.", "In a distributed system with a network break you can have only two of: <b>C</b>onsistency (same data everywhere), <b>A</b>vailability (always answers), <b>P</b>artition tolerance (works despite network failure). MongoDB generally chooses C and P."),
        ("basics", "What are replication and sharding?", "<b>Replication</b> = keeping copies of data on several servers for safety. <b>Sharding</b> = splitting big data across servers for speed and size."),
        ("basics", "What are Compass, mongosh and Atlas?", "Compass = visual tool. mongosh = command-line shell. Atlas = MongoDB in the cloud."),
        ("crud", "What does CRUD mean? Give the MongoDB methods.", "Create (<code>insertOne/insertMany</code>), Read (<code>find/findOne</code>), Update (<code>updateOne/updateMany</code>), Delete (<code>deleteOne/deleteMany</code>)."),
        ("crud", "find vs findOne?", "<code>find</code> returns all matching documents (a cursor). <code>findOne</code> returns only the first match."),
        ("crud", "What is a projection?", "The second argument of find. It chooses which fields to show, e.g. <code>{customer: 1, _id: 0}</code>."),
        ("crud", "Why must updates use $set?", "<code>$set</code> changes only that field. Without an operator you may replace the whole document."),
        ("crud", "What is upsert?", "Update if the document exists, otherwise insert it (<code>{upsert: true}</code>)."),
        ("crud", "$gt, $gte, $in, $or - what do they do?", "Greater than, greater or equal, is one of a list, and either of several conditions."),
        ("crud", "How do you sort, limit and skip?", "<code>.sort({amount: -1})</code> (-1 = descending), <code>.limit(3)</code>, <code>.skip(10)</code>."),
        ("schema", "What does 'schema-less' mean?", "MongoDB does not force all documents to have the same fields. It is flexible - but you can still add rules (validation)."),
        ("schema", "Embedding vs referencing?", "Embedding = put related data inside one document (fast reads). Referencing = store the other document's id (no repeated data, needs <code>$lookup</code>)."),
        ("schema", "When do you embed and when do you reference?", "Embed small data that is read together. Reference data that is shared by many documents or can grow without limit."),
        ("schema", "One-to-one, one-to-many, many-to-many examples?", "Restaurant-address, restaurant-orders, customers-restaurants."),
        ("schema", "How can MongoDB validate data?", "With a <code>$jsonSchema</code> validator when creating the collection, and with unique indexes."),
        ("index", "What is an index and why use it?", "A sorted lookup structure, like a book's index. It makes find and sort fast by avoiding a full collection scan. Cost: extra space and slightly slower writes."),
        ("index", "What does explain() show?", "How MongoDB ran the query: COLLSCAN (scanned everything) or IXSCAN (used an index), documents examined and time taken."),
        ("index", "What is a compound index? A covered query?", "A compound index covers several fields. A covered query is answered from the index alone, without reading documents."),
        ("agg", "What is the aggregation pipeline?", "A list of stages (<code>$match, $group, $sort...</code>). Documents pass through each stage and the result is a calculated answer."),
        ("agg", "What does $group do?", "Puts documents into buckets by a key (<code>_id</code>) and calculates things like <code>$sum</code>, <code>$avg</code>, <code>$max</code> for each bucket."),
        ("agg", "Why put $match first?", "It removes unwanted documents early, so later stages work on less data - faster, and it can use an index."),
        ("agg", "What is $lookup?", "It joins another collection into the pipeline - MongoDB's version of a SQL JOIN."),
        ("agg", "SQL GROUP BY in MongoDB?", "<code>$group</code>. WHERE = <code>$match</code>, ORDER BY = <code>$sort</code>, LIMIT = <code>$limit</code>."),
        ("python", "What is PyMongo?", "The official Python library to connect to and use MongoDB."),
        ("python", "How do you connect from Python?", "<code>MongoClient(\"mongodb://localhost:27017/\")</code>, then <code>db = client[\"name\"]</code> and <code>col = db[\"collection\"]</code>."),
        ("python", "Why <code>list(orders.find(...))</code>?", "<code>find</code> returns a cursor (a lazy stream). <code>list()</code> pulls all documents out so pandas can use them."),
        ("python", "What is Jupyter Notebook?", "A browser app where you write and run code in cells and see results immediately - good for data work."),
        ("python", "What are ipywidgets?", "Ready-made interactive controls (button, dropdown, slider, text box) for notebooks."),
        ("python", "Why pandas?", "To hold the data as a neat table (DataFrame), print it, sort it, and save it to CSV."),
        ("extras", "How can MongoDB be used for predictive analytics?", "MongoDB stores the data; an aggregation prepares it (e.g. sales per month); a Python model (a trend line or scikit-learn) learns from it and predicts; the prediction can be saved back into MongoDB."),
        ("extras", "What is AI-driven query optimization?", "The database and its tools learn from real queries: the planner picks the best plan, the profiler finds slow queries and tools like Atlas Performance Advisor suggest indexes. A human should still verify with <code>explain()</code>."),
        ("extras", "What is vector search?", "Text or images are turned into numbers (embeddings); the database finds the items whose numbers are closest, i.e. closest in meaning. Atlas offers Vector Search."),
        ("extras", "What is AutoML?", "Automatic machine learning: software tries many models and settings and picks the best, so less manual tuning is needed."),
        ("extras", "Name three best practices for MongoDB in production.", "Turn on authentication and keep secrets out of code, use a replica set and take backups, index the fields you search and validate data."),
        ("extras", "What is a TTL index?", "An index that deletes documents automatically after a set time (<code>expireAfterSeconds</code>) - useful for sessions and logs."),
        ("extras", "Replica set vs sharding?", "Replica set = copies of the same data for safety. Sharding = splitting a huge collection over machines for size and speed."),
        ("extras", "What is Mongoose?", "A Node.js library that adds schemas (field types and rules) on top of MongoDB."),
        ("extras", "What does the $type operator do?", "It matches documents whose field has a given BSON type, e.g. <code>{ amount: { $type: \"int\" } }</code>."),
        ("code", "Explain your Task 1 code.", "'I filter out cancelled orders, group by restaurant and add the amounts, sort descending and keep the top 3.'"),
        ("code", "How did you calculate the cancelled percentage?", "'Count of cancelled orders divided by count of all orders, times 100.'"),
        ("code", "How does your export button work?", "'It is connected with <code>on_click</code>. When pressed it saves the filtered DataFrame using <code>to_csv</code>.'"),
        ("code", "How did you get the next order_id?", "'I found the order with the biggest order_id and added 1.' (Mention: in real apps let MongoDB's <code>_id</code> or a counter do this.)"),
    ]
    cats = [("all", "All"), ("basics", "Basics"), ("crud", "CRUD"), ("schema", "Schema"), ("index", "Indexes"), ("agg", "Aggregation"), ("python", "Python / Jupyter"), ("extras", "AI / production"), ("code", "My code")]
    b += block("qs", "🗣️ Practise out loud", '<div class="filters">' + "".join(f'<button data-f="{k}">{t}</button>' for k, t in cats) + "</div>" + "".join(qa(c, q, a) for c, q, a in qs) +
               call("paper", "Viva behaviour", "<p>If you do not know: say what you <b>do</b> know, then 'I am not fully sure about the rest.' Never invent. Draw a quick picture - collection with two documents - if you get stuck.</p>"))
    return b
