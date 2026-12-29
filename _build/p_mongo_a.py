from lib import *


def m1():
    b = hero("MongoDB · Lesson 1", "NoSQL and MongoDB - the very basics",
             "Start here if MongoDB is new. No jargon: we use a <b>restaurant</b> story the whole way, and every new word is explained the moment it appears.")

    b += block("why", "🍽️ What problem does MongoDB solve?", """
<p>Imagine two ways to keep restaurant orders:</p>
<div class="two">
<div class="callout simple"><div class="ic">📊</div><div><b class="t">Excel sheet (SQL table)</b><p>Every row must have the <b>same columns</b>. If one order needs a new detail (like "extra cheese note"), you must change the whole sheet first.</p></div></div>
<div class="callout paper"><div class="ic">📒</div><div><b class="t">Notebook (MongoDB)</b><p>Each order is a <b>separate note</b>. One note can have an extra detail, another can skip it. Nobody complains.</p></div></div>
</div>
<div class="callout simple"><div class="ic">💡</div><div><b class="t">In simple words</b><p><b>NoSQL</b> means "not only SQL" - databases that do <i>not</i> force everything into fixed tables. <b>MongoDB</b> is the most popular one. It stores <b>documents</b> (notes) that look like JSON.</p></div></div>
<h3>The same order, stored in both worlds</h3>
<div class="pairs">
<div><b>SQL: 3 tables, joined when reading</b>""" + table(["customers", "orders", "items"], [["1 | Aman", "10 | cust 1 | 2026-01-05", "10 | Veg Biryani | 2"]]) + """</div>
<div><b>MongoDB: one document, everything together</b>""" + code("json", """{
  "order_id": 10,
  "customer": "Aman",
  "order_date": "2026-01-05",
  "items": [ { "food": "Veg Biryani", "qty": 2 } ]
}""") + """</div></div>
<h3>SQL vs NoSQL (MongoDB) in one table</h3>""" + table(
        ["Question", "SQL (MySQL, Oracle...)", "NoSQL (MongoDB)"],
        [["Where is data kept?", "Tables → rows → columns", "Collections → documents → fields"],
         ["Shape of data", "Fixed (schema first)", "Flexible (each document can differ)"],
         ["Connecting data", "JOIN between tables", "Put it inside one document, or keep an id that points to another"],
         ["Growing bigger", "Usually buy a bigger machine", "Spread data over many machines (sharding)"],
         ["How you ask", "SQL words: SELECT ... WHERE", "JSON-style: find({ amount: { $gt: 300 } })"],
         ["Best when", "Strict rules, money transfers, lots of joins", "Changing data, catalogs, logs, fast apps"]]) +
        quiz("Which sentence about MongoDB is TRUE?", ["It stores data in fixed tables with the same columns", "It stores flexible JSON-like documents inside collections", "It can only store numbers"], 1, "MongoDB stores documents (JSON-like). Two documents in the same collection may have different fields.") )

    b += block("levels", "🪆 Database → Collection → Document → Field", """
<p>MongoDB is like a set of Russian dolls. Press <b>Next</b> to open one doll at a time.</p>
<div id="dolls">
<div class="lvl" data-lvl="1"><b>🗄️ Database</b> &nbsp; <code>restaurant_db</code> - the big cupboard
 <div class="lvl l2" data-lvl="2"><b>📁 Collection</b> &nbsp; <code>orders</code> - one drawer (like a table)
  <div class="lvl l3" data-lvl="3"><b>📄 Document</b> - one order (like a row)
   <div class="lvl l4" data-lvl="4">{ "_id": ObjectId("65f0..."), "customer": "Aman", <b style="background:#ffe08a">"amount": 560</b> }</div>
  </div></div></div></div>""" + stepper([
        ("🗄️", "Database", "A database is the <b>biggest container</b>. One project usually uses one database, e.g. <code>restaurant_db</code>.", "1"),
        ("📁", "Collection", "A collection is a <b>group of similar documents</b>, e.g. all orders. It is like a table - but with no fixed columns.", "2"),
        ("📄", "Document", "A document is <b>one record</b> - one order. It is written like JSON: <code>{ key: value }</code>.", "3"),
        ("🏷️", "Field", "A field is <b>one key and its value</b> inside a document, like <code>amount: 560</code>. <code>_id</code> is a special field MongoDB adds for you - it is unique, like an Aadhaar number for the document.", "4")], "#dolls") +
        table(["SQL word", "MongoDB word"], [["Database", "Database"], ["Table", "Collection"], ["Row", "Document"], ["Column", "Field"], ["Primary key", "<code>_id</code> (added automatically)"], ["JOIN", "Embedding, or <code>$lookup</code>"]]) +
        call("warn", "MongoDB creates things lazily", "<p>You do <b>not</b> need to 'create' a database or collection first. They appear the moment you insert the first document. If you only <code>use restaurant_db</code> and insert nothing, nothing is saved.</p>"))

    b += block("bson", "🔤 BSON - the data types", """
<p>A document looks like JSON, but MongoDB saves it as <b>BSON</b> ("binary JSON"). Think of BSON as JSON's <b>faster cousin</b> that also understands more types - especially dates and the special <code>_id</code>.</p>""" + table(
        ["Type", "Example", "Simple meaning"],
        [["String", '"Aman"', "Text"], ["Int32 / Int64", "560", "Whole numbers (small / big)"], ["Double", "4.5", "Numbers with a decimal point"],
         ["Decimal128", 'NumberDecimal("99.90")', "Exact decimal - good for money"], ["Boolean", "true", "Yes / no"],
         ["Date", 'new Date("2026-01-05")', "A real date and time (can be sorted and compared by date)"],
         ["ObjectId", 'ObjectId("65f0a1...")', "The auto-made unique id (24 hex letters/digits)"],
         ["Array", '["Naan", "Raita"]', "A list"], ["Object (embedded document)", '{ "city": "Delhi" }', "A document inside a document"], ["Null", "null", "'No value'"]]) +
        call("tip", "Exam tip", "<p>If asked <i>'what is the difference between JSON and BSON?'</i> say: <b>JSON is text for humans; BSON is the binary form MongoDB stores. BSON is faster to search and has extra types like Date, ObjectId and Decimal128.</b></p>") +
        quiz("What is <code>_id</code>?", ["A password", "A unique id MongoDB adds to every document", "The name of the database"], 1, "Every document gets a unique <code>_id</code> (an ObjectId by default). It is the primary key of the document."))

    b += block("kinds", "🧰 The four kinds of NoSQL database", grid([
        ("🔑", "Key-value", "Like a <b>locker</b>: the key opens the locker, the value is inside. Very fast. Example: <b>Redis</b>. Used for caches and login sessions."),
        ("📄", "Document", "Like <b>notes</b> with fields. Flexible and easy. Example: <b>MongoDB</b>. Used for apps, catalogs, orders."),
        ("🧱", "Column-oriented", "Like a sheet that is read <b>column by column</b>. Great for huge analytics data. Example: <b>Cassandra</b>."),
        ("🕸️", "Graph", "Like a <b>friendship map</b> of dots and lines. Great for 'friends of friends'. Example: <b>Neo4j</b>.")]))

    b += block("cap", "⚖️ CAP theorem - in simple words", """
<p>When data is kept on <b>several computers</b>, three good things are wanted:</p>""" + table(["Letter", "Name", "Plain meaning"], [
        ["C", "Consistency", "Everyone sees the <b>same, latest</b> data."], ["A", "Availability", "The system <b>always answers</b> (never says 'try later')."],
        ["P", "Partition tolerance", "It <b>keeps working</b> even if the network between computers breaks."]]) + """
<p><b>The rule:</b> a network break <i>will</i> happen sometimes, so P is a must. Then you can only keep <b>one</b> of C or A. Watch the bank story:</p>""" + stepper([
        ("🏦", "Two branches", "A bank has branch 1 and branch 2. Both keep your balance: ₹1000. They talk over a phone line.", None),
        ("✂️", "Line breaks", "The phone line breaks. This is the <b>partition</b>. The branches cannot talk now.", None),
        ("🟢", "Choose A", "Branch 2 still lets you withdraw (<b>Available</b>). But branch 1 does not know - balances can <b>disagree</b> (not Consistent).", None),
        ("🔵", "Choose C", "Branch 2 says 'sorry, try later' (<b>not Available</b>). Balances never disagree (<b>Consistent</b>).", None)]) +
        call("simple", "Where is MongoDB?", "<p>By default MongoDB prefers <b>C + P</b>: it would rather be correct than answer wrongly. (You can tune this.) Say: <i>'MongoDB is generally a CP system.'</i></p>"))

    b += block("arch", "🏗️ How MongoDB is built (simple picture)", stepper([
        ("💻", "Your code", "Your Python / Node.js program, the <b>mongosh</b> shell, or <b>Compass</b> (the GUI) wants some data.", None),
        ("🔌", "Driver", "A small library (<b>PyMongo</b> for Python, <b>Mongoose</b> for Node) turns your request into MongoDB's language and sends it to port <code>27017</code>.", None),
        ("🖥️", "mongod server", "<code>mongod</code> is the MongoDB program running in the background. It finds the data and replies.", None),
        ("💾", "Storage", "Data is saved on disk by the storage engine (<b>WiredTiger</b>). Indexes live here too, to find things fast.", None),
        ("👯", "Copies", "A <b>replica set</b> keeps 2-3 copies of the data on different machines for safety. <b>Sharding</b> splits a huge collection across machines for speed.", None)]) +
        call("simple", "Atlas?", "<p><b>MongoDB Atlas</b> is MongoDB <i>in the cloud</i>. A free tier exists. Instead of <code>mongodb://localhost:27017</code> you use a link like <code>mongodb+srv://user:password@cluster.mongodb.net</code>.</p>"))

    b += block("install", "🛠️ Install and the three tools", table(["Tool", "What it is", "When to use"], [
        ["<b>MongoDB Community Server</b>", "The free database program (<code>mongod</code>)", "Install once. On Windows tick <b>'Install as a Service'</b> so it starts automatically."],
        ["<b>mongosh</b>", "The command-line shell", "Type queries quickly; good for viva demo"],
        ["<b>Compass</b>", "A visual app to see databases, collections, documents", "Look at your data; build queries by clicking"],
        ["<b>Atlas</b>", "Cloud version", "When no local install is possible"]]) + """
<h3>First 6 commands (type them in mongosh)</h3>""" + code("js", """show dbs                      // list databases
use restaurant_db             // switch to (or prepare) this database
db.orders.insertOne({ customer: "Aman", amount: 560 })   // creates the collection too
show collections              // list collections in this database
db.orders.find()              // show all documents
db.dropDatabase()             // delete the current database (careful!)""") +
        call("warn", "Common problem", "<p><b>'connection refused' / ServerSelectionTimeoutError</b> = MongoDB is not running. On Windows open <i>Services</i> and start <b>MongoDB Server</b>, or run <code>net start MongoDB</code> in an admin terminal.</p>"))

    b += block("recap", "✅ Say it in the viva (30 seconds)", """<div class="callout paper"><div class="ic">📝</div><div><b class="t">Your answer</b><p>"MongoDB is a NoSQL <b>document database</b>. Data is stored as BSON documents inside collections inside databases. There is no fixed schema, so documents can differ. Every document has a unique <code>_id</code>. It is good for flexible, fast-changing data and it scales by sharding. By CAP it is usually CP."</p></div></div>""")
    return b


def m2():
    b = hero("MongoDB · Lesson 2", "CRUD - insert, find, update, delete",
             "CRUD = <b>C</b>reate, <b>R</b>ead, <b>U</b>pdate, <b>D</b>elete. These four jobs are 80% of every exam question. Practise each one in the live box below.")
    b += block("dbs", "🏠 Making and removing databases and collections", code("js", """use restaurant_db                  // choose the database
db.createCollection("orders")      // optional - insert also creates it
show collections
db.orders.drop()                   // delete ONE collection
db.dropDatabase()                  // delete the WHOLE current database""") +
        call("simple", "Remember", "<p>In Python it is the same idea: <code>db = client['restaurant_db']</code> and <code>orders = db['orders']</code>. <code>orders.drop()</code> removes the collection.</p>"))

    b += block("create", "➕ Create - insert", """<p>A document is just <code>{ key: value }</code>. If you do not give <code>_id</code>, MongoDB adds one.</p>""" + tabs([
        ("MongoDB shell", code("js", """db.orders.insertOne({ order_id: 41, customer: "Aman", amount: 560, status: "Delivered" })

db.orders.insertMany([
  { order_id: 42, customer: "Riya", amount: 240, status: "Delivered" },
  { order_id: 43, customer: "Karan", amount: 90,  status: "Cancelled" }
])""")),
        ("Python (PyMongo)", code("python", """orders.insert_one({"order_id": 41, "customer": "Aman", "amount": 560, "status": "Delivered"})

orders.insert_many([
    {"order_id": 42, "customer": "Riya", "amount": 240, "status": "Delivered"},
    {"order_id": 43, "customer": "Karan", "amount": 90, "status": "Cancelled"},
])"""))]) +
        call("warn", "Python difference", "<p>In Python, keys are in <b>quotes</b> (<code>\"amount\"</code>), and you write <b>True / False / None</b> (capital first letter), not true / false / null.</p>"))

    b += block("read", "🔎 Read - find", """<p><code>find(filter, projection)</code>: the <b>filter</b> says <i>which</i> documents; the <b>projection</b> says <i>which fields</i> to show.</p>""" + code("js", """db.orders.find()                                   // everything
db.orders.find({ status: "Cancelled" })            // equal to
db.orders.find({ amount: { $gt: 500 } })           // greater than
db.orders.find({ status: "Delivered", city: "Delhi" })   // AND (just list conditions)
db.orders.findOne({ customer: "Aman" })            // only the FIRST match
db.orders.find({}, { customer: 1, amount: 1, _id: 0 })   // projection: show only these""") + """
<h3>The operators (the "magic words" that start with $)</h3>""" + table(["Operator", "Means", "Example"], [
        ["<code>$eq</code> / plain value", "equal", "<code>{ amount: 560 }</code>"], ["<code>$ne</code>", "not equal", "<code>{ status: { $ne: \"Cancelled\" } }</code>"],
        ["<code>$gt</code> <code>$gte</code>", "greater than / or equal", "<code>{ amount: { $gte: 300 } }</code>"], ["<code>$lt</code> <code>$lte</code>", "less than / or equal", "<code>{ amount: { $lt: 100 } }</code>"],
        ["<code>$in</code> <code>$nin</code>", "is one of / not one of", "<code>{ city: { $in: [\"Delhi\", \"Mumbai\"] } }</code>"],
        ["<code>$and</code> <code>$or</code>", "both / either", "<code>{ $or: [ { amount: { $gt: 800 } }, { status: \"Cancelled\" } ] }</code>"],
        ["<code>$exists</code>", "field is present", "<code>{ coupon: { $exists: true } }</code>"], ["<code>$regex</code>", "text pattern", "<code>{ customer: { $regex: \"^A\" } }</code> (starts with A)"]]) + """
<h3>Make the answer neat: sort, limit, skip, count</h3>""" + code("js", """db.orders.find().sort({ amount: -1 })               // -1 = big to small, 1 = small to big
db.orders.find().sort({ amount: -1 }).limit(3)     // top 3 by amount
db.orders.find().skip(10).limit(5)                 // page 3 (skip 10, show 5)
db.orders.countDocuments({ status: "Cancelled" })  // how many?
db.orders.distinct("city")                         // list of different cities""") +
        call("paper", "Write on paper", "<p>For every query write <b>3 things</b>: the collection (<code>db.orders</code>), the method (<code>find</code>), the condition in <code>{ }</code>. Check that every <code>{</code> has a closing <code>}</code>.</p>"))

    b += block("update", "✏️ Update", """<p><code>updateOne(filter, change)</code>. The <b>change</b> must use an update operator - never write the new value alone, or you may erase the document.</p>""" + code("js", """db.orders.updateOne({ order_id: 7 }, { $set: { status: "Cancelled" } })     // change a field
db.orders.updateMany({ city: "Delhi" }, { $inc: { amount: 10 } })           // add 10 to many
db.orders.updateOne({ order_id: 7 }, { $unset: { coupon: "" } })            // remove a field
db.orders.updateOne({ order_id: 7 }, { $push: { tags: "spicy" } })          // add to a list
db.orders.updateOne({ order_id: 99 }, { $set: { amount: 1 } }, { upsert: true })   // update, or INSERT if not found""") + table(
        ["Operator", "Plain meaning"], [["<code>$set</code>", "put this value in the field"], ["<code>$inc</code>", "add a number (use a negative number to subtract)"], ["<code>$unset</code>", "delete the field"], ["<code>$push</code> / <code>$pull</code>", "add to / remove from a list"], ["<code>upsert: true</code>", "update if found, otherwise insert (UP-date + in-SERT)"]]) +
        call("bad", "Classic mistake", "<p><code>updateOne({order_id: 7}, {status: \"Cancelled\"})</code> is <b>wrong</b> - no <code>$set</code>. Always wrap the change in <code>$set</code> (or another operator).</p>"))

    b += block("delete", "🗑️ Delete", code("js", """db.orders.deleteOne({ order_id: 43 })            // first match only
db.orders.deleteMany({ status: "Cancelled" })     // every cancelled order
db.orders.deleteMany({})                          // ALL documents (collection stays)""") + call("warn", "Careful", "<p>An empty filter <code>{}</code> matches <b>everything</b>. Double-check before you run deleteMany.</p>"))

    b += block("play", "🎮 Practice box - real commands on 40 restaurant orders", """<p>Click a button, read the command, change it, press <b>Run</b>. Fields: <code>order_id, customer, restaurant, city, food_item, quantity, amount, status, order_date</code>.</p>""" + sandbox([
        ("All cancelled", 'db.orders.find({ status: "Cancelled" })'), ("Amount over 500, biggest first", "db.orders.find({ amount: { $gt: 500 } }).sort({ amount: -1 })"),
        ("Delhi OR Mumbai", 'db.orders.find({ city: { $in: ["Delhi", "Mumbai"] } }).limit(5)'), ("Only 3 fields", "db.orders.find({}, { customer: 1, amount: 1, _id: 0 }).limit(5)"),
        ("Count cancelled", 'db.orders.countDocuments({ status: "Cancelled" })'), ("Different cities", 'db.orders.distinct("city")'),
        ("Insert one", 'db.orders.insertOne({ order_id: 41, customer: "You", restaurant: "Dosa Corner", city: "Bengaluru", food_item: "Masala Dosa", quantity: 2, amount: 220, status: "Delivered", order_date: "2026-04-01" })'),
        ("Update one", 'db.orders.updateOne({ order_id: 1 }, { $set: { status: "Delivered" } })'), ("Delete cancelled", 'db.orders.deleteMany({ status: "Cancelled" })'),
        ("Check Aman's orders", 'db.orders.find({ customer: "Aman" }, { order_id: 1, food_item: 1, amount: 1, _id: 0 })')]) +
        quiz("Which command shows only the FIRST cancelled order?", ['db.orders.find({status:"Cancelled"})', 'db.orders.findOne({status:"Cancelled"})', 'db.orders.count({status:"Cancelled"})'], 1, "<code>findOne</code> returns just one document (the first match). <code>find</code> returns all of them."))

    b += block("sql", "🔁 SQL ⇄ MongoDB translator (for viva)", table(["SQL", "MongoDB"], [
        ["<code>SELECT * FROM orders</code>", "<code>db.orders.find()</code>"], ["<code>WHERE amount &gt; 300</code>", "<code>find({ amount: { $gt: 300 } })</code>"],
        ["<code>SELECT customer, amount</code>", "<code>find({}, { customer: 1, amount: 1 })</code>"], ["<code>ORDER BY amount DESC LIMIT 3</code>", "<code>.sort({ amount: -1 }).limit(3)</code>"],
        ["<code>COUNT(*)</code>", "<code>countDocuments({})</code>"], ["<code>UPDATE ... SET status='X' WHERE ...</code>", "<code>updateOne({...}, { $set: { status: 'X' } })</code>"],
        ["<code>DELETE FROM orders WHERE ...</code>", "<code>deleteMany({...})</code>"], ["<code>GROUP BY city</code>", "<code>aggregate([{ $group: ... }])</code> (Lesson 4)"]]))
    return b


def m3():
    b = hero("MongoDB · Lesson 3", "Schema design, validation and indexes",
             "A <b>schema</b> is just the plan: <i>what fields will my documents have?</i> MongoDB lets you change the plan easily - but a good plan still makes your code short and fast.")

    b += block("free", "🆓 'Schema-less' really means 'flexible'", """<p>MongoDB does not <i>force</i> every document to look alike. But a sensible app still keeps similar documents similar. Think of it as <b>rules you choose</b> instead of rules the database forces.</p>""" + code("js", """{ order_id: 1, customer: "Aman", amount: 560 }                  // fine
{ order_id: 2, customer: "Riya", amount: 240, coupon: "NEW10" } // also fine - extra field""") +
        call("simple", "Why it matters in the exam", "<p>Sometimes the <b>schema is given</b> (they tell you the fields). Sometimes you must <b>create it</b>. Both are easy if you follow the 5-step recipe below.</p>"))

    b += block("detective", "🕵️ If the schema is NOT given - the 5-step recipe", """
<ol>
<li><b>Read all the tasks.</b> Underline every <i>noun</i> (restaurant, city, food item...) and every <i>number</i> (amount, quantity).</li>
<li>Each underlined word becomes a <b>field</b>.</li>
<li>Decide: <b>one collection</b> or more? (Exam rule: start with ONE collection, <code>orders</code>. It answers most questions.)</li>
<li>Write <b>one sample document</b> on paper.</li>
<li>Walk through each task and check: <i>"can I answer this from my fields?"</i></li>
</ol>
<p>Try it on the real exam question. <b>Click the yellow words</b> and watch the fields appear:</p>
<div class="detective-wrap"><div class="detective">
1. Display the top 3 <span class="hl" data-f="restaurant">restaurants</span> by <span class="hl" data-f="amount, status">revenue</span>.<br>
2. Add a minimum order <span class="hl" data-f="amount">amount</span> filter.<br>
3. Display the most popular <span class="hl" data-f="food_item, quantity">food item</span>.<br>
4. Calculate the percentage of <span class="hl" data-f="status">cancelled</span> orders.<br>
5. Display the <span class="hl" data-f="city">city</span>-wise sales chart.<br>
6. Add a <span class="hl" data-f="customer">customer</span>-wise order history.<br>
7. Add a button to export filtered orders to CSV.<br>
8. Add a new order using an interactive form <span class="hl" data-f="order_id, order_date">(it needs an id and a date)</span>.
</div><div class="fields"></div><p><button class="btn small ghost reveal-all">Reveal all fields</button></p></div>""" +
        "<p>That gives exactly our schema - and one sample document:</p>" + code("js", """{
  order_id: 1,
  customer: "Aman",
  restaurant: "Spice Garden",
  city: "Delhi",
  food_item: "Butter Chicken",
  quantity: 2,
  amount: 640,
  status: "Delivered",       // or "Cancelled"
  order_date: "2026-01-05"
}""") + call("paper", "Paper habit", "<p>Write this sample document at the <b>top of your answer sheet</b>. It tells the examiner (and you) which field names you will use. Then you never spell a field two ways.</p>"))

    b += block("embed", "📦 Embedding vs Referencing", """
<p>Two ways to connect data. Use the tabs and compare:</p>""" + tabs([
        ("📦 Embedding (put inside)", """<p><b>Idea:</b> keep related data <i>inside</i> the same document.</p><div class="docbox">{ <b>order_id</b>: 1, customer: "Aman",<div class="nest">restaurant: { name: "Spice Garden", city: "Delhi" }</div><div class="nest">items: [ { food: "Naan", qty: 2 }, { food: "Paneer Tikka", qty: 1 } ]</div>}</div>
<p>✅ One read gets everything &nbsp; ✅ Fast &nbsp; ⚠️ Data can repeat &nbsp; ⚠️ Document can grow too big (limit 16 MB)</p>"""),
        ("🔗 Referencing (point to it)", """<p><b>Idea:</b> keep data in <i>separate collections</i> and store the other document's <code>_id</code>.</p>
<div class="pairs"><div class="docbox"><b>orders</b><br>{ order_id: 1, <span class="ref">restaurant_id: 7</span>, <span class="ref">customer_id: 3</span> }</div>
<div class="docbox"><b>restaurants</b><br>{ <b>_id: 7</b>, name: "Spice Garden", city: "Delhi" }<br><b>customers</b><br>{ <b>_id: 3</b>, name: "Aman" }</div></div>
<p>✅ No repeated data &nbsp; ✅ Change a name once &nbsp; ⚠️ Needs a second query or <code>$lookup</code> (like a JOIN)</p>""")]) + """
<h3>How to choose (easy rules)</h3>""" + table(["Choose EMBEDDING when...", "Choose REFERENCING when..."], [
        ["data is read <b>together</b> (order + its items)", "data is used by <b>many</b> documents (one restaurant, thousands of orders)"],
        ["the inside part is <b>small</b> and has a limit", "the list can grow <b>without limit</b> (all orders of a customer, forever)"],
        ["the inside data rarely changes alone", "the data changes on its own (restaurant changes its name)"]]) + """
<h3>The three relationship types</h3>""" + grid([
        ("1️⃣↔1️⃣", "One-to-One", "One restaurant ↔ one address. Usually <b>embed</b> the address inside the restaurant."),
        ("1️⃣↔🔢", "One-to-Many", "One restaurant ↔ many orders. <b>Reference</b> (store <code>restaurant_id</code> in each order) - or embed a few small items."),
        ("🔢↔🔢", "Many-to-Many", "Customers ↔ restaurants (a customer eats at many; a restaurant has many customers). Use <b>arrays of ids</b> or a separate 'orders' collection in the middle.")]) +
        quiz("A customer can place unlimited orders over the years. How should orders connect to the customer?", ["Embed all orders inside the customer document", "Keep orders in their own collection and store <code>customer_id</code> in each order", "Not possible in MongoDB"], 1, "The list grows without limit, so reference it. Embedding an ever-growing list can hit the 16 MB document limit."))

    b += block("lookup", "🔗 Joining referenced data with $lookup", """<p>If you referenced, <code>$lookup</code> brings the other document in - like a SQL JOIN.</p>""" + code("js", """db.orders.aggregate([
  { $lookup: {
      from: "restaurants",          // the other collection
      localField: "restaurant_id",  // field in orders
      foreignField: "_id",          // field in restaurants
      as: "restaurant"              // new field that will hold the match
  } }
])""") + call("paper", "Exam decision", "<p>If the question gives <b>one big table</b> of orders, keep <b>one collection</b> (what we do). Only split into more collections if the question says <i>'restaurants and customers are separate data'</i>.</p>"))

    b += block("valid", "🛡️ Validation rules and constraints", """<p>You can ask MongoDB to <b>refuse bad documents</b> - this is the 'schema rule' feature.</p>""" + code("js", """db.createCollection("orders", {
  validator: { $jsonSchema: {
    bsonType: "object",
    required: ["customer", "restaurant", "amount", "status"],        // these must exist
    properties: {
      amount: { bsonType: "int", minimum: 1, description: "must be a number above 0" },
      status: { enum: ["Delivered", "Cancelled"] }                   // only these two words
    }
  } }
})""") + "<p>Now <code>insertOne({customer:'A', amount: -5})</code> is <b>rejected</b>. Another constraint is a <b>unique index</b>:</p>" + code("js", 'db.orders.createIndex({ order_id: 1 }, { unique: true })   // no two orders can share an order_id') +
        quiz("What does a <b>unique index</b> do?", ["Makes queries slower on purpose", "Refuses two documents with the same value in that field", "Deletes old documents"], 1, "It is a constraint: duplicates are rejected, like a primary key."))

    b += block("index", "⚡ Indexes - the book's index", """
<p>Without an index MongoDB reads <b>every document</b> to answer your query (a <b>collection scan</b> - like reading a whole book to find one word). An <b>index</b> is like the index at the back of a book: it jumps straight to the page.</p>""" + stepper([
        ("🐢", "No index", "Query <code>{ city: 'Delhi' }</code> → MongoDB checks all 1,000,000 orders one by one (COLLSCAN).", None),
        ("📇", "Create index", "<code>db.orders.createIndex({ city: 1 })</code> builds a sorted list of cities with pointers to documents.", None),
        ("🚀", "With index", "The same query now jumps to 'Delhi' in the sorted list (IXSCAN) and reads only those orders.", None),
        ("⚖️", "The trade-off", "Indexes make <b>reads fast</b> but <b>writes a little slower</b> and use memory. Index only the fields you search often.", None)]) +
        table(["Type", "Command", "Use"], [["Single field", "<code>createIndex({ city: 1 })</code>", "searching by one field"], ["Compound", "<code>createIndex({ city: 1, amount: -1 })</code>", "filter by city, then sort by amount"],
                                          ["Text", "<code>createIndex({ food_item: \"text\" })</code>", "search words inside text"], ["Unique", "<code>createIndex({ order_id: 1 }, { unique: true })</code>", "no duplicates"]]) + """
<h3>See the proof with explain()</h3>""" + code("js", """db.orders.find({ city: "Delhi" }).explain("executionStats")
// look at:  winningPlan.stage        COLLSCAN  (slow)  or  IXSCAN (uses the index - fast)
//           totalDocsExamined         documents it had to read
//           nReturned                 documents it gave back
//           executionTimeMillis       time taken""") + call("tip", "Covered query", "<p>If the index contains <b>all fields the query needs</b> (filter + the fields you show), MongoDB answers from the index alone and never opens the documents. That is a <b>covered query</b> - the fastest kind. (Hide <code>_id</code> in the projection.)</p>") +
        call("paper", "Viva line", "<p><i>'Why index?'</i> → 'To make searching and sorting fast without scanning every document. The cost is extra space and slightly slower writes.'</p>"))

    b += block("best", "🏅 Data-modeling best practices", """<ul>
<li>Design for <b>how you read</b> the data, not for how it looks in a diagram.</li><li>Data that is <b>read together</b> should live together (embed).</li>
<li>Do not embed lists that can grow forever.</li><li>Use the <b>same field name</b> and the <b>same type</b> everywhere (<code>amount</code> always a number, never "560").</li>
<li>Put <b>dates as real Date values</b> if you will filter by date (our practice data uses text <code>"2026-01-05"</code> because it sorts correctly as text).</li>
<li>Add indexes for the fields you filter and sort on.</li></ul>""")
    return b


def m4():
    b = hero("MongoDB · Lesson 4", "The aggregation pipeline",
             "Aggregation answers questions like <i>'top 3 restaurants'</i> or <i>'sales per city'</i>. Picture a <b>factory conveyor belt</b>: documents enter, each station changes them, the finished answer comes out.")

    b += block("belt", "🏭 The conveyor-belt idea", stepper([
        ("📦", "All documents", "Every order starts on the belt.", None), ("🧹", "$match", "Station 1: <b>throw away</b> documents you do not want (like a filter).", None),
        ("🧺", "$group", "Station 2: <b>put into buckets</b> and add things up (sum, count, average).", None), ("↕️", "$sort", "Station 3: <b>arrange</b> the buckets in order.", None),
        ("✂️", "$limit", "Station 4: <b>keep only the first few</b>.", None), ("🎁", "Answer", "What comes out of the last station is your result.", None)]) + code("js", """db.orders.aggregate([
  { $match: { status: { $ne: "Cancelled" } } },                    // station 1
  { $group: { _id: "$restaurant", revenue: { $sum: "$amount" } } },// station 2
  { $sort:  { revenue: -1 } },                                     // station 3
  { $limit: 3 }                                                    // station 4
])""") + call("simple", "Notice", "<p>A pipeline is just a <b>list [ ... ] of stages</b>. Each stage is <code>{ $stageName: ... }</code>. The output of one stage becomes the input of the next. <b>Order matters.</b></p>"))

    b += block("player", "🎬 Watch it happen - pipeline player", """<p>Choose a question, then press <b>Next stage</b>. Each square is one real order (red = cancelled). See how many documents go in and come out at every station.</p>
<div class="pp"><div class="hd">🏭 Pipeline player &nbsp;<select></select> <button class="btn small ghost prev">◀ Back</button><button class="btn small next">Next stage ▶</button><button class="btn small ghost restart">Restart</button></div><div class="stages"></div><div class="body"></div></div>""")

    b += block("stages", "🧰 The stations you need", table(["Stage", "Job (plain words)", "Example"], [
        ["<code>$match</code>", "keep only documents that fit (same as find's filter)", "<code>{ $match: { city: \"Delhi\" } }</code>"],
        ["<code>$group</code>", "make buckets and calculate", "<code>{ $group: { _id: \"$city\", sales: { $sum: \"$amount\" } } }</code>"],
        ["<code>$sort</code>", "order the results (1 up, -1 down)", "<code>{ $sort: { sales: -1 } }</code>"], ["<code>$limit</code> / <code>$skip</code>", "keep first N / jump over first N", "<code>{ $limit: 3 }</code>"],
        ["<code>$project</code>", "choose or create fields to show", "<code>{ $project: { customer: 1, total: { $multiply: [\"$quantity\", 5] } } }</code>"],
        ["<code>$count</code>", "count what is left", "<code>{ $count: \"total_orders\" }</code>"], ["<code>$unwind</code>", "turn a list field into separate documents", "<code>{ $unwind: \"$items\" }</code>"],
        ["<code>$lookup</code>", "join with another collection", "see Lesson 3"], ["<code>$addFields</code>", "add a new calculated field", "<code>{ $addFields: { big: { $gt: [\"$amount\", 500] } } }</code>"]]) +
        "<h3>Inside $group: the calculators</h3>" + table(["Calculator", "Meaning", "Example"], [
            ["<code>$sum</code>", "add up", "<code>{ $sum: \"$amount\" }</code> total money; <code>{ $sum: 1 }</code> counts documents"],
            ["<code>$avg</code>", "average", "<code>{ $avg: \"$amount\" }</code>"], ["<code>$min</code> / <code>$max</code>", "smallest / biggest", "<code>{ $max: \"$amount\" }</code>"],
            ["<code>$first</code>", "first value in the bucket", "<code>{ $first: \"$customer\" }</code>"], ["<code>$push</code>", "collect values into a list", "<code>{ $push: \"$food_item\" }</code>"]]) +
        call("simple", "The two special things in $group", "<p><b>1.</b> <code>_id</code> is <i>what to group by</i> - write the field with a <code>$</code> in front: <code>\"$city\"</code>. <b>2.</b> A <code>$</code> before a field name inside quotes means 'the value of this field'. Group everything together with <code>_id: null</code>.</p>"))

    b += block("practice", "🎮 Practice box - run your own pipelines", sandbox([
        ("Top 3 restaurants", 'db.orders.aggregate([\n  { $match: { status: { $ne: "Cancelled" } } },\n  { $group: { _id: "$restaurant", revenue: { $sum: "$amount" } } },\n  { $sort: { revenue: -1 } },\n  { $limit: 3 }\n])'),
        ("City-wise sales", 'db.orders.aggregate([\n  { $match: { status: { $ne: "Cancelled" } } },\n  { $group: { _id: "$city", sales: { $sum: "$amount" } } },\n  { $sort: { sales: -1 } }\n])'),
        ("Most popular food", 'db.orders.aggregate([\n  { $group: { _id: "$food_item", total_qty: { $sum: "$quantity" } } },\n  { $sort: { total_qty: -1 } },\n  { $limit: 1 }\n])'),
        ("Orders per status", 'db.orders.aggregate([\n  { $group: { _id: "$status", orders: { $sum: 1 } } }\n])'),
        ("Average amount per customer", 'db.orders.aggregate([\n  { $group: { _id: "$customer", avg_amount: { $avg: "$amount" }, orders: { $sum: 1 } } },\n  { $sort: { avg_amount: -1 } }\n])'),
        ("Total revenue (everything)", 'db.orders.aggregate([\n  { $match: { status: "Delivered" } },\n  { $group: { _id: null, total: { $sum: "$amount" } } }\n])'),
        ("Orders per month", 'db.orders.aggregate([\n  { $group: { _id: { $substr: ["$order_date", 0, 7] }, orders: { $sum: 1 } } },\n  { $sort: { _id: 1 } }\n])')]) +
        quiz("In the Top-3 pipeline, what happens if you put <code>$limit: 3</code> BEFORE <code>$sort</code>?", ["Nothing changes", "You keep any 3 orders first and sort only those - wrong answer", "MongoDB shows an error"], 1, "$limit cuts the belt. If you cut before sorting, you sort only 3 random orders. Always <b>sort first, then limit</b>."))

    b += block("rules", "📏 Golden rules (and common mistakes)", """<ul>
<li><b>$match early</b> - fewer documents travel through the belt, so it is faster (and it can use an index).</li>
<li><b>$sort before $limit</b> to get a real 'top N'.</li>
<li>Field names inside <code>$group</code> need a <b>$ in quotes</b>: <code>"$amount"</code>, not <code>amount</code>.</li>
<li>The group key is always called <code>_id</code> in the output. Rename it afterwards (<code>$project</code> in Mongo, or <code>rename(columns=...)</code> in pandas).</li>
<li>Percentages: <code>cancelled / total * 100</code> is easiest with two <code>countDocuments</code> calls (see Lesson 6).</li></ul>""" + table(["SQL", "Aggregation"], [
        ["<code>WHERE</code>", "<code>$match</code>"], ["<code>GROUP BY</code> + <code>SUM()</code>", "<code>$group</code> + <code>$sum</code>"], ["<code>ORDER BY</code>", "<code>$sort</code>"], ["<code>LIMIT</code>", "<code>$limit</code>"], ["<code>HAVING</code>", "a <code>$match</code> placed <i>after</i> <code>$group</code>"], ["<code>JOIN</code>", "<code>$lookup</code>"]]) +
        call("paper", "Viva line", "<p><i>'What is aggregation?'</i> → 'It processes many documents through a pipeline of stages - match, group, sort - to produce calculated results like totals and averages.'</p>"))
    return b
