from lib import *
import outputs

O = outputs.get()


def m8():
    b = hero("MongoDB · Lesson 8", "Syllabus extras - BSON practice, case studies, AI, production and recap",
             "These are the topics from your syllabus that the other lessons only touched: <b>BSON types in practice</b>, <b>case studies</b>, <b>AI with MongoDB</b> (Unit V), <b>production best practices</b>, <b>Node.js CRUD</b> and the <b>course recap</b> (Unit VI).")

    b += block("bson", "🔤 BSON data types - hands-on (practical 3)", """<p>The practical says <i>'use and explore BSON data types'</i>. Insert one document that uses many types, then look at what Python sees:</p>""" +
        code("python", src("mongo/ai_demo.py", "def bson_demo", "# ---------- predictive"), "practice/mongo/ai_demo.py") + out(O["types"]) +
        "<p>Ask MongoDB about types with the <code>$type</code> operator:</p>" + code("js", """db.orders.find({ amount: { $type: "int" } })           // amount is a whole number
db.orders.find({ order_date: { $type: "string" } })   // our practice dates are text
db.type_demo.find({ joined: { $gt: new Date("2026-01-01") } })   // real dates can be compared""") +
        call("simple", "Why it matters", "<p>A <b>Date</b> sorts and compares by time; the text <code>\"2026-01-05\"</code> only works because year-month-day happens to sort correctly as text. <b>Decimal128</b> keeps money exact (<code>0.1 + 0.2</code> is not exact in a normal double). <b>ObjectId</b> contains the time it was created.</p>"))

    b += block("cases", "📚 Case studies - design in 2 minutes", """<p>Use the same recipe every time: <b>what do I read together? what can grow without limit? what is shared?</b></p>""" + tabs([
        ("🛒 Online shop", """<p><b>Facts:</b> products have different details (a phone has RAM, a shirt has size). A product has a few reviews. Customers place orders.</p>
<div class="docbox"><b>products</b> (flexible fields - perfect for MongoDB)<br>{ name: "Phone X", price: 19999, <b>specs</b>: { ram: "8 GB", storage: "128 GB" }, tags: ["mobile"], <b>top_reviews</b>: [ { by: "Riya", stars: 5 } ] }</div>
<div class="docbox"><b>orders</b><br>{ <span class="ref">customer_id: 3</span>, items: [ { <span class="ref">product_id: 12</span>, name: "Phone X", price: 19999, qty: 1 } ], total: 19999 }</div>
<p><b>Why:</b> specs are <b>embedded</b> (read with the product, different per product). All reviews could grow forever, so keep only a few top ones inside and the rest in a <code>reviews</code> collection. In an order we <b>copy the name and price</b> of the item at purchase time, because the shop's price may change later.</p>"""),
        ("📝 Blog", """<p><b>Facts:</b> a post has an author and comments. Many people read posts; comments keep arriving.</p>
<div class="docbox"><b>posts</b><br>{ title: "Learn MongoDB", <span class="ref">author_id: 5</span>, body: "...", tags: ["db"], <b>comments</b>: [ { by: "Karan", text: "Nice!" } ] }</div>
<div class="docbox"><b>authors</b><br>{ _id: 5, name: "Aman", bio: "..." }</div>
<p><b>Why:</b> an author is shared by many posts → <b>reference</b>. Comments are read with the post and are usually few → <b>embed</b> (if one post may get thousands, move comments to their own collection).</p>"""),
        ("🍽️ Restaurant (your exam)", """<p>Your exam table already has everything about one order, so <b>one collection</b> is enough. If the question talks about restaurant <i>profiles</i> (address, phone, menu) as well, keep a separate <code>restaurants</code> collection and store <code>restaurant_id</code> in orders, then use <code>$lookup</code> when you need names (Lesson 3).</p>""")]))

    b += block("ai", "🤖 AI with MongoDB - predictive analytics (Unit V)", """<p><b>Predictive analytics</b> means using <i>past</i> data to make a sensible guess about the <i>future</i>. MongoDB's job is to <b>store and serve the data</b>; a Python library does the thinking.</p>""" + stepper([
        ("🗄️", "Collect", "MongoDB already holds the orders.", None), ("🏭", "Prepare", "An aggregation gives clean numbers, e.g. sales <b>per month</b>.", None), ("📈", "Learn", "A model (even a straight line) learns the pattern from the past.", None),
        ("🔮", "Predict", "The model guesses next month's sales or tells which order may be cancelled.", None), ("💾", "Use", "Save the prediction back into MongoDB (a <code>predictions</code> collection) so the dashboard can show it.", None)]) + "<h3>Example 1 - guess next month's sales (a straight-line trend)</h3>" +
        code("python", src("mongo/ai_demo.py", "def monthly_sales", "# ---------- a first machine-learning"), "practice/mongo/ai_demo.py") + out(O["monthly"] + f"\n\nPrediction for next month: Rs {O['predict']}") +
        call("warn", "Be honest about the guess", "<p>Three months are only three points, so the answer is a <b>rough guess</b>. Real projects use much more data. In the viva say: <i>'It is a simple trend line; more data and better models give better predictions.'</i></p>") +
        "<h3>Example 2 - a first machine-learning model (scikit-learn)</h3><p>Question: <i>'Can we guess whether an order will be cancelled, from its amount and quantity?'</i></p>" +
        code("python", src("mongo/ai_demo.py", "def cancel_model"), "needs: pip install scikit-learn") + out(O["ml"]) +
        call("simple", "What this teaches", "<p><b>X</b> = what we know, <b>y</b> = what we want to guess, <code>fit</code> = learn, <code>predict</code> = guess. The lazy guess 'nothing is ever cancelled' is already right 77.5% of the time, so the model's 80% is <b>only slightly better</b>. A model must beat the lazy guess to be useful.</p>") +
        "<h3>AI-style search: vector search (idea)</h3><p>Text or images can be turned into lists of numbers called <b>embeddings</b>. Things with similar meaning get similar numbers. MongoDB Atlas can store these in a document field and find the <b>closest</b> ones with <b>Atlas Vector Search</b> - so 'spicy rice dish' can find 'Chicken Biryani' even if the words differ.</p>")

    b += block("optimize", "🚀 AI-driven query optimization (Unit V)", """<p>You already know indexes (Lesson 3). The next question is: <b>who chooses the best way to run a query - and who notices slow ones?</b> Today that is a mix of automatic tools and smart helpers.</p>""" + stepper([
        ("📨", "Query arrives", "<code>find({ city: 'Delhi', amount: { $gt: 500 } })</code>", None), ("🧪", "Planner tries plans", "MongoDB's <b>query planner</b> tries a few candidate plans (use index A, use index B, scan everything) and picks the <b>fastest</b>. It remembers the winner (the <i>plan cache</i>).", None),
        ("🐌", "Slow queries get noticed", "The <b>profiler</b> logs queries slower than a limit. In Atlas, the <b>Performance Advisor</b> reads those logs and <b>suggests indexes</b> automatically.", None), ("🧑‍🔬", "You decide", "Check the suggestion with <code>explain()</code>, create the index, measure again. <b>Never accept a suggestion blindly.</b>", None)]) + code("js", """db.setProfilingLevel(1, { slowms: 100 })          // log queries slower than 100 ms
db.system.profile.find().sort({ ts: -1 }).limit(5) // look at the slowest recent ones
db.orders.find({ city: "Delhi" }).hint({ city: 1 })// force one index to compare plans
db.orders.find({ city: "Delhi" }).explain("executionStats")""") + table(["Helper", "What it does for you"], [
        ["Query planner", "chooses the best plan on its own, every time"], ["Profiler", "records slow queries so you can find them"], ["Atlas Performance Advisor", "suggests indexes from your real slow queries"],
        ["AI assistants", "can <i>draft</i> a query or an index idea from plain English - but you must <b>test and understand</b> it (and run <code>explain()</code>)"]]) +
        call("paper", "Viva line", "<p><i>'AI-driven query optimization means the database or its tools learn from real query patterns and suggest or choose better indexes and plans - but a human still checks them.'</i></p>"))

    b += block("future", "🔭 Future trends: AI-augmented databases and AutoML (Unit VI)", grid([
        ("🧲", "Vector search", "Search by <b>meaning</b>, not just exact words. Used for smart search, recommendations and chatbots that read your data."),
        ("💬", "Ask in plain English", "Tools turn 'show top 3 restaurants' into a MongoDB query. Handy, but always read the query before trusting it."),
        ("🔧", "Self-tuning databases", "The database watches itself and suggests indexes, sizes and settings (like Performance Advisor)."),
        ("🤖", "AutoML", "<b>Auto</b>matic <b>M</b>achine <b>L</b>earning: software tries <b>many models and settings</b> by itself and hands you the best one - so you need less expert tuning."),
        ("☁️", "Cloud and serverless", "Databases that grow and shrink by themselves (Atlas), so you do not manage servers.")]) +
        call("simple", "AutoML in one picture", "<p>Normal way: <i>you</i> pick a model and try settings by hand. AutoML: you give <b>data + the goal</b> (e.g. 'predict cancellation'); the tool tries many models, compares them, and shows the winner. Your job becomes <b>checking</b> the result.</p>"))

    b += block("prod", "🏭 Best practices for production", """<p>'Production' = the real, live system used by real people. Tick the habits you understand:</p>
<label class="check"><input type="checkbox" data-ck="prod-1"><span><b>Turn on authentication</b> - create users with only the roles they need. Never run a public database without a password.</span></label>
<label class="check"><input type="checkbox" data-ck="prod-2"><span><b>Do not put passwords in code</b> - read the connection string from an environment variable.</span></label>
<label class="check"><input type="checkbox" data-ck="prod-3"><span><b>Use a replica set</b> - copies of the data on several servers; if one fails, another takes over.</span></label>
<label class="check"><input type="checkbox" data-ck="prod-4"><span><b>Take backups</b> and test restoring them (<code>mongodump</code> / <code>mongorestore</code>, or Atlas backups).</span></label>
<label class="check"><input type="checkbox" data-ck="prod-5"><span><b>Index what you search</b>, and check with <code>explain()</code>. Remove indexes nobody uses.</span></label>
<label class="check"><input type="checkbox" data-ck="prod-6"><span><b>Validate data</b> with <code>$jsonSchema</code> and unique indexes.</span></label>
<label class="check"><input type="checkbox" data-ck="prod-7"><span><b>Never return everything</b> - use <code>limit</code> and pages; select only needed fields.</span></label>
<label class="check"><input type="checkbox" data-ck="prod-8"><span><b>Create ONE MongoClient</b> and reuse it (it manages connections for you).</span></label>
<label class="check"><input type="checkbox" data-ck="prod-9"><span><b>Monitor</b> - watch slow queries, disk space and connections (Atlas charts, profiler).</span></label>
<label class="check"><input type="checkbox" data-ck="prod-10"><span><b>Remove old data automatically</b> with a TTL index when it is no longer needed (sessions, logs).</span></label>""" + code("python", """import os
from pymongo import MongoClient

client = MongoClient(os.environ["MONGO_URI"])   # secret stays OUT of the code
orders = client["restaurant_db"]["orders"]""") + code("js", """// a user that can only read/write ONE database
use admin
db.createUser({ user: "appUser", pwd: passwordPrompt(),
                roles: [ { role: "readWrite", db: "restaurant_db" } ] })

// delete documents one hour after their createdAt time
db.sessions.createIndex({ createdAt: 1 }, { expireAfterSeconds: 3600 })""") + code("bash", """mongodump --db restaurant_db --out backup/        # save a copy
mongorestore backup/                              # bring it back""") + table(["Scaling word", "Plain meaning"], [
        ["Replica set", "copies of the same data (for safety and reading)"], ["Sharding", "splitting a huge collection across machines (for size and speed)"], ["Atlas", "MongoDB looks after servers, backups and monitoring for you"]]))

    b += block("node", "🟩 Node.js (Mongoose) - full CRUD (Unit V, practical 8)", """<p>The same four jobs, this time in JavaScript. <b>Mongoose</b> adds a <b>schema</b> (the types of your fields) on top of MongoDB.</p>""" + code("js", """const mongoose = require("mongoose");

const orderSchema = new mongoose.Schema({
  customer: { type: String, required: true },
  amount:   { type: Number, min: 1 },
  status:   { type: String, enum: ["Delivered", "Cancelled"], default: "Delivered" },
});
const Order = mongoose.model("Order", orderSchema);       // the collection will be 'orders'

async function main() {
  await mongoose.connect("mongodb://localhost:27017/restaurant_db");

  await Order.create({ customer: "Aman", amount: 560 });                          // C - create
  const big = await Order.find({ amount: { $gt: 500 } }).sort({ amount: -1 });     // R - read
  await Order.updateOne({ customer: "Aman" }, { $set: { status: "Cancelled" } });  // U - update
  await Order.deleteOne({ customer: "Aman" });                                     // D - delete

  await mongoose.disconnect();
}
main();""") + call("warn", "Honest note", "<p>The tested code on these pages is the Python version. This Node.js snippet uses standard, stable Mongoose calls; run <code>npm install mongoose</code> and try it on your laptop before the exam.</p>") +
        table(["Python (PyMongo)", "Node.js (Mongoose)"], [["<code>insert_one({...})</code>", "<code>Order.create({...})</code>"], ["<code>find({...})</code>", "<code>Order.find({...})</code>"], ["<code>update_one(f, {\"$set\": ...})</code>", "<code>Order.updateOne(f, { $set: ... })</code>"], ["<code>delete_one(f)</code>", "<code>Order.deleteOne(f)</code>"]]))

    b += block("recap", "🧾 Course recap - the whole subject on one screen", grid([
        ("🧭", "Unit I", "NoSQL vs SQL, CAP, four NoSQL types, MongoDB architecture, install, shell, Compass, Atlas."), ("✏️", "Unit II", "Database → collection → document, BSON types, CRUD, indexes."),
        ("🧩", "Unit III", "Embed vs reference, 1-1 / 1-N / N-N, validation, best practices, case studies."), ("🏭", "Unit IV", "Indexes (single, compound, text), explain(), covered queries, aggregation pipeline."),
        ("🐍", "Unit V", "PyMongo, Mongoose, CRUD from code, AI predictions, AI-driven optimization."), ("🎯", "Unit VI", "Mini project (the restaurant dashboard), production practices, viva, future trends.")]) +
        quiz("Which is the best use of an AI query suggestion?", ["Run it on production without looking", "Read it, test it with explain(), then decide", "Ignore all suggestions"], 1, "AI and advisor tools give <b>ideas</b>. You check them with <code>explain()</code> and your own understanding.") +
        quiz("What is AutoML?", ["Software that tries many models and settings and picks the best", "A faster MongoDB shell", "A type of index"], 0, "AutoML = automatic machine learning: it automates model choice and tuning."))
    return b
