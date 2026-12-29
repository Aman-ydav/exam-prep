"""Combined MongoDB Practical (old m6 + m8 + m9) and Viva (old m7 + new Qs)."""
import re

from lib import *


def _cells():
    text = src("mongo/restaurant_dashboard.py")
    parts = re.split(r"^# %%(.*)$", text, flags=re.M)
    return [body.strip("\n") for tag, body in zip(parts[1::2], parts[2::2]) if "[markdown]" not in tag]


CELLS = _cells()

OUT_PEEK = """Total orders: 40
{'order_id': 1, 'customer': 'Aman', 'restaurant': 'Pizza Palace', 'city': 'Mumbai', 'food_item': 'Margherita Pizza', 'quantity': 4, 'amount': 1400, 'status': 'Cancelled', 'order_date': '2026-03-04'}"""
OUT_T1 = """        restaurant  revenue
0     Spice Garden     3920
1    Biryani House     3900
2  Tandoori Nights     2850"""
OUT_T2 = """13 orders with amount >= 600
   order_id customer     restaurant       city         food_item  quantity  amount     status  order_date
0         1     Aman   Pizza Palace     Mumbai  Margherita Pizza         4    1400  Cancelled  2026-03-04
1         5    Vikas  Biryani House  Hyderabad   Chicken Biryani         3     840  Cancelled  2026-01-19
2         8    Pooja  Biryani House  Hyderabad       Veg Biryani         3     660  Delivered  2026-02-12
3         9     Neha   Pizza Palace     Mumbai  Margherita Pizza         2     700  Cancelled  2026-02-17
..."""
OUT_T3 = "Most popular: Veg Biryani - 17 plates"
OUT_T4 = "Cancelled orders: 22.5%"
OUT_T5 = """        city  sales
0      Delhi   5660
1  Hyderabad   3900
2     Mumbai   3620
3  Bengaluru    540
(plus a bar chart: Delhi is the tallest bar)"""
OUT_T6 = """   order_id    restaurant         food_item  amount     status  order_date
0         1  Pizza Palace  Margherita Pizza    1400  Cancelled  2026-03-04
1         7  Pizza Palace  Margherita Pizza     350  Delivered  2026-02-22
2        14   Dosa Corner     Filter Coffee      50  Delivered  2026-02-21
..."""
OUT_T7 = "Saved 13 orders to filtered_orders.csv"
OUT_T8 = "Added order 41 - total orders now: 41"
OUT_TYPES = """name     -> str
visits   -> int
rating   -> float
price    -> Decimal128
vip      -> bool
joined   -> datetime
tags     -> list
address  -> dict
note     -> NoneType"""
OUT_MONTHLY = """2026-01  sales = 3350
2026-02  sales = 6450
2026-03  sales = 3920

Prediction for next month: Rs 5143"""
OUT_ML = """model accuracy      : 0.8
always-guess-Delivered: 0.775
chance a Rs 1400, 4-plate order is cancelled: 0.514"""


def _val_lab(schema_key, title, subtitle):
    return (
        f'<div class="lab val-lab" data-schema="{schema_key}">'
        f'<div class="lh"><span>🧪 {title}</span><small>{subtitle}</small></div>'
        f'<div class="lb"><div class="preset-row"></div>'
        f'<div class="val-grid"><pre class="val-doc"></pre><div class="val-rules"></div></div>'
        f'<div class="val-verdict"></div></div></div>'
    )


def m6_practical():
    q_img = '<img class="qimg" src="../assets/exam_question.png" alt="The practical question: 8 tasks for the customer restaurant orders dashboard">'
    b = hero(
        "MongoDB · Practical Pack (Lessons 6, 8 & 9 combined)",
        "All MongoDB practical questions — interactive &amp; reveal-on-press",
        "Everything practical in one place: <b>$jsonSchema validators</b> (<code>patients</code> &amp; <code>bookings</code>), the <b>8-task restaurant dashboard</b>, <b>BSON types</b>, <b>Embed vs Reference case studies</b>, <b>AI &amp; query optimization</b>, <b>production habits</b>, and <b>Node.js CRUD</b>. Try each interactive lab first, then press <b>Reveal solution</b>.",
    )

    b += block(
        "nav-map",
        "🗺️ What is inside this page",
        grid(
            [
                ("🏥", "Q1: patients validator", "Live rule checker + <code>enum</code>, 10-digit regex, embedded doc, non-empty array."),
                ("🏨", "Q2: bookings validator", "Live rule checker for Neha B201 + <code>int ≥ 1</code>, <code>rate &gt; 0</code>, bill aggregation."),
                ("🍽️", "Q3: 8-task Dashboard", "Live pipeline player + revealable solutions, short paper version &amp; follow-ups."),
                ("🤖", "ML: Linear Reg & Tree", "Beginner-friendly <code>pandas</code> + <code>LinearRegression</code> &amp; <code>DecisionTreeClassifier</code> labs!"),
                ("🔗", "Joins: $lookup + $unwind", "2- &amp; 3-collection joins, <code>$addToSet</code>/<code>$size</code>, post-<code>$group</code> <code>$match</code>, compound index."),
                ("🔤", "Extras: BSON, Design, AI", "BSON type inspector, Embed↔Reference toggle, COLLSCAN vs IXSCAN race, Mongoose CRUD."),
            ]
        ),
    )

    # =========================================================================
    # Q1: PATIENTS VALIDATOR
    # =========================================================================
    b += block(
        "patients",
        "🏥 Q1. Patients collection — $jsonSchema validator",
        call(
            "paper",
            "Question (clean exam format)",
            """<p>Create a MongoDB collection named <code>patients</code> with a <code>$jsonSchema</code> validator such that:</p>
<ol>
  <li><code>name</code> and <code>contact</code> are <b>required</b>.</li>
  <li><code>blood_group</code> must be one of <code>"A+"</code>, <code>"B+"</code>, <code>"O+"</code>, or <code>"AB+"</code>.</li>
  <li><code>contact</code> must be an <b>embedded document</b> containing required fields:
    <ul>
      <li><code>city</code> — a string</li>
      <li><code>phone</code> — a string made of <b>exactly 10 digits</b></li>
    </ul>
  </li>
  <li><code>visits</code> must be a <b>non-empty array</b> of embedded documents, each having a string <code>doctor</code> field.</li>
</ol>
<p class="mini"><i>(Prompt typo note: <code>bloo_group</code> → <code>blood_group</code>; enum values kept uppercase.)</i></p>""",
        )
        + _val_lab(
            "patients",
            "Interactive Validator Lab — patients",
            "Click a document to watch each rule check live ✓ / ✗",
        )
        + reveal(
            "Press to reveal full solution (mongosh + PyMongo + tests)",
            tabs(
                [
                    (
                        "mongosh",
                        code(
                            "js",
                            """db.createCollection("patients", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      title: "Patient Document Validation",
      required: ["name", "contact"],
      properties: {
        name: {
          bsonType: "string",
          description: "name must be a string and is required"
        },
        blood_group: {
          enum: ["A+", "B+", "O+", "AB+"],
          description: "blood_group must be one of A+, B+, O+, AB+"
        },
        contact: {
          bsonType: "object",
          required: ["city", "phone"],
          properties: {
            city: {
              bsonType: "string",
              description: "city must be a string and is required"
            },
            phone: {
              bsonType: "string",
              pattern: "^[0-9]{10}$",
              description: "phone must be exactly 10 digits"
            }
          }
        },
        visits: {
          bsonType: "array",
          minItems: 1,
          items: {
            bsonType: "object",
            required: ["doctor"],
            properties: {
              doctor: {
                bsonType: "string",
                description: "doctor must be a string"
              }
            }
          },
          description: "visits must be a non-empty array of visit objects"
        }
      }
    }
  }
});""",
                        ),
                    ),
                    (
                        "Valid & invalid inserts",
                        code(
                            "js",
                            """// ✅ VALID
db.patients.insertOne({
  name: "Riya Sharma",
  blood_group: "O+",
  contact: { city: "Jaipur", phone: "9876543210" },
  visits: [{ doctor: "Dr. Mehta", date: "2026-12-10" }]
});

// ❌ FAILS: 9-digit phone
db.patients.insertOne({ name: "Amit", blood_group: "A+", contact: { city: "Delhi", phone: "987654321" } });

// ❌ FAILS: lowercase "b+" (enum is case-sensitive!)
db.patients.insertOne({ name: "Amit", blood_group: "b+", contact: { city: "Delhi", phone: "9876543210" } });

// ❌ FAILS: empty visits array (minItems: 1)
db.patients.insertOne({ name: "Amit", contact: { city: "Delhi", phone: "9876543210" }, visits: [] });""",
                        ),
                    ),
                    (
                        "PyMongo",
                        code(
                            "python",
                            """db.create_collection("patients", validator={
    "$jsonSchema": {
        "bsonType": "object",
        "required": ["name", "contact"],
        "properties": {
            "name": {"bsonType": "string"},
            "blood_group": {"enum": ["A+", "B+", "O+", "AB+"]},
            "contact": {
                "bsonType": "object",
                "required": ["city", "phone"],
                "properties": {
                    "city": {"bsonType": "string"},
                    "phone": {"bsonType": "string", "pattern": r"^[0-9]{10}$"},
                },
            },
            "visits": {
                "bsonType": "array",
                "minItems": 1,
                "items": {
                    "bsonType": "object",
                    "required": ["doctor"],
                    "properties": {"doctor": {"bsonType": "string"}},
                },
            },
        },
    }
})""",
                        ),
                    ),
                ]
            )
            + call(
                "warn",
                "3 exam traps",
                "<p><b>1. Phone is a string</b> so regex <code>^[0-9]{10}$</code> works (and leading zeros aren't lost).<br><b>2. <code>enum</code> is case-sensitive:</b> <code>\"b+\"</code> ≠ <code>\"B+\"</code>.<br><b>3. Optional vs required <code>visits</code>:</b> omitting <code>visits</code> passes unless you add <code>\"visits\"</code> to top-level <code>required</code>.</p>",
            ),
            "Hide patients solution",
        ),
    )

    # =========================================================================
    # Q2: BOOKINGS VALIDATOR
    # =========================================================================
    b += block(
        "bookings",
        "🏨 Q2. Hotel bookings collection — $jsonSchema validator",
        call(
            "paper",
            "Question (clean exam format)",
            """<p>Sample document:</p>
<pre class="code" data-lang="json">{
  "booking_id": "B201",
  "status": "Confirmed",
  "guest": { "name": "Neha", "email": "neha@gmail.com" },
  "rooms": [
    { "type": "Deluxe", "nights": 2, "rate": 4000 },
    { "type": "Standard", "nights": 3, "rate": 2500 }
  ]
}</pre>
<p><b>(a)</b> Create the <code>bookings</code> collection with a <code>$jsonSchema</code> validator such that: <code>booking_id</code>, <code>guest</code>, and <code>rooms</code> are <b>required</b>; <code>status</code> is one of <code>"Pending"</code>, <code>"Confirmed"</code>, <code>"Cancelled"</code>; <code>guest</code> is an embedded doc with required string <code>name</code> &amp; <code>email</code>; <code>rooms</code> is a non-empty array of embedded docs each having string <code>type</code>, integer <code>nights ≥ 1</code>, and number <code>rate &gt; 0</code>.</p>""",
        )
        + _val_lab(
            "bookings",
            "Interactive Validator Lab — bookings",
            "Test B201 Neha vs bad nights, rate=0, empty rooms, bad status",
        )
        + reveal(
            "Press to reveal full solution (mongosh + bill aggregation + viva notes)",
            tabs(
                [
                    (
                        "mongosh",
                        code(
                            "js",
                            """db.createCollection("bookings", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      title: "Booking Document Validation",
      required: ["booking_id", "guest", "rooms"],
      properties: {
        booking_id: { bsonType: "string" },
        status: { enum: ["Pending", "Confirmed", "Cancelled"] },
        guest: {
          bsonType: "object",
          required: ["name", "email"],
          properties: {
            name: { bsonType: "string" },
            email: { bsonType: "string" }
          }
        },
        rooms: {
          bsonType: "array",
          minItems: 1,
          items: {
            bsonType: "object",
            required: ["type", "nights", "rate"],
            properties: {
              type: { bsonType: "string" },
              nights: { bsonType: "int", minimum: 1 },
              rate: {
                bsonType: "number",
                minimum: 0,
                exclusiveMinimum: true
              }
            }
          }
        }
      }
    }
  }
});""",
                        ),
                    ),
                    (
                        "Valid & invalid inserts",
                        code(
                            "js",
                            """// ✅ VALID (B201 Neha) — Int32() guarantees BSON int in mongosh
db.bookings.insertOne({
  booking_id: "B201",
  status: "Confirmed",
  guest: { name: "Neha", email: "neha@gmail.com" },
  rooms: [
    { type: "Deluxe", nights: Int32(2), rate: 4000 },
    { type: "Standard", nights: Int32(3), rate: 2500 }
  ]
});

// ❌ FAILS: nights is 0 (minimum: 1)
db.bookings.insertOne({ booking_id: "B202", guest: { name: "Raj", email: "raj@gmail.com" }, rooms: [{ type: "Deluxe", nights: Int32(0), rate: 4000 }] });

// ❌ FAILS: rate is 0 (exclusiveMinimum: true means strictly > 0)
db.bookings.insertOne({ booking_id: "B203", guest: { name: "Raj", email: "raj@gmail.com" }, rooms: [{ type: "Deluxe", nights: Int32(1), rate: 0 }] });

// ❌ FAILS: rooms is empty (minItems: 1)
db.bookings.insertOne({ booking_id: "B204", guest: { name: "Raj", email: "raj@gmail.com" }, rooms: [] });""",
                        ),
                    ),
                    (
                        "Bonus: total bill aggregation",
                        code(
                            "js",
                            """db.bookings.aggregate([
  { $unwind: "$rooms" },
  {
    $group: {
      _id: "$booking_id",
      guest: { $first: "$guest.name" },
      total_bill: { $sum: { $multiply: ["$rooms.nights", "$rooms.rate"] } }
    }
  }
]);
// B201 (Neha): 2*4000 + 3*2500 = 8000 + 7500 = 15500""",
                        ),
                    ),
                ]
            )
            + call(
                "tip",
                "Viva gold",
                "<p><b>1. <code>exclusiveMinimum: true</code>:</b> MongoDB uses JSON Schema Draft-04, so it pairs a boolean with <code>minimum: 0</code> to reject <code>0</code>.<br><b>2. <code>\"int\"</code> vs <code>\"number\"</code>:</b> <code>\"int\"</code> = 32-bit integer only (use <code>Int32(2)</code> in <code>mongosh</code>); <code>\"number\"</code> allows int, double, long, and decimal.</p>",
            ),
            "Hide bookings solution",
        ),
    )

    # =========================================================================
    # Q3: RESTAURANT DASHBOARD (8 TASKS — OLD m6)
    # =========================================================================
    def task_block(n, title, idea, cell, output, viva):
        return reveal(
            f"Task {n} — {title}  (click to reveal answer)",
            f'<div class="callout simple"><div class="ic">💡</div><div><b class="t">Idea in plain words</b><p>{idea}</p></div></div>'
            + code("python", cell)
            + out(output)
            + f'<div class="callout paper"><div class="ic">🗣️</div><div><b class="t">Viva line</b><p>{viva}</p></div></div>',
            f"Task {n} — {title}",
        )

    b += block(
        "dashboard",
        "🍽️ Q3. The 8-task Restaurant Dashboard (Jupyter + PyMongo)",
        f"""<div class="two"><div>{q_img}</div><div>
<p>Build a Jupyter dashboard over 40 restaurant orders. Fields: <code>order_id, customer, restaurant, city, food_item, quantity, amount, status, order_date</code>.</p>
<ol><li>Top 3 restaurants by revenue</li><li>Minimum order amount filter (slider)</li><li>Most popular food item</li><li>Percentage of cancelled orders</li><li>City-wise sales bar chart</li><li>Customer-wise order history (dropdown)</li><li>Button to export filtered orders to CSV</li><li>Form to add a new order</li></ol></div></div>"""
        + '<div class="pp"><div class="hd">🏭 Watch the data move — live Pipeline Player <select></select></div>'
        + '<div class="stages"></div><div class="body"></div>'
        + '<div class="hd" style="background:var(--sb-ctl-bg);color:var(--ink)"><button class="btn small ghost prev">◀ Prev</button><button class="btn small next">Next stage ▶</button><button class="btn small ghost restart">Restart</button><span class="mini">Runs on the real 40 orders inside this page!</span></div></div>'
        + reveal(
            "Step 0 — Connect & load data (click to reveal)",
            code("python", CELLS[0]) + out(OUT_PEEK),
            "Step 0 — Connect & load data",
        )
        + "".join(
            [
                task_block(1, "Top 3 restaurants by revenue", "Remove cancelled orders first, group by restaurant summing <code>amount</code>, sort descending, limit 3.", CELLS[1], OUT_T1, "'$match removes cancelled orders so later stages do less work; $group sums revenue; $sort -1 sorts high→low; $limit keeps top 3.'"),
                task_block(2, "Minimum order amount filter", "<code>find({'amount': {'$gte': n}})</code> controlled by a slider; save in <code>filtered_df</code> so Task 7 reuses it.", CELLS[2], OUT_T2, "'$gte means greater than or equal. Storing filtered_df globally lets the export button reuse it.'"),
                task_block(3, "Most popular food item", "Sum <code>quantity</code> per food item, sort descending, take top 1.", CELLS[3], OUT_T3, "'I grouped by food_item and summed quantity. If popular meant most orders, I would use $sum: 1.'"),
                task_block(4, "Percentage of cancelled orders", "<code>cancelled / total * 100</code> using two <code>count_documents</code> calls.", CELLS[4], OUT_T4, "'Two count_documents calls: cancelled count divided by total count times 100.'"),
                task_block(5, "City-wise sales chart", "Group delivered orders by city, plot with <code>plt.bar</code>.", CELLS[5], OUT_T5, "'Aggregation returns one total per city; matplotlib draws the bar chart.'"),
                task_block(6, "Customer-wise order history", "Dropdown filled by <code>distinct('customer')</code>; query matching orders newest first.", CELLS[6], OUT_T6, "'distinct() populates unique names; find() sorted by order_date descending displays history.'"),
                task_block(7, "Export filtered orders to CSV", "Button calls <code>filtered_df.to_csv(..., index=False)</code>.", CELLS[7], OUT_T7, "'on_click triggers the handler; index=False omits pandas row numbers.'"),
                task_block(8, "Add a new order with a form", "Widgets read <code>.value</code>, compute next <code>order_id</code>, and call <code>insert_one</code>.", CELLS[8], OUT_T8, "'Reads widget values into a dict, assigns max(order_id)+1, and inserts with insert_one().'"),
            ]
        )
        + reveal(
            "✍️ Short version for paper (~45 lines) + Follow-up variations",
            code("python", src("mongo/paper_version.py"), "short paper version")
            + "<h3>Follow-up variations</h3>"
            + tabs(
                [
                    ("City revenue", code("python", src("mongo/variations.py", "def revenue_in_city", "def average_order_value"))),
                    ("Average per customer", code("python", src("mongo/variations.py", "def average_order_value", "def orders_per_month"))),
                    ("Orders per month", code("python", src("mongo/variations.py", "def orders_per_month", "def cancel_rate_per_restaurant"))),
                    ("Cancel % per restaurant", code("python", src("mongo/variations.py", "def cancel_rate_per_restaurant", "def search_food"))),
                    ("Search food", code("python", src("mongo/variations.py", "def search_food", "def top_customers"))),
                    ("Top customers", code("python", src("mongo/variations.py", "def top_customers", "def cancel_order"))),
                    ("Cancel / delete", code("python", src("mongo/variations.py", "def cancel_order"))),
                ]
            ),
            "Hide short paper version & follow-ups",
        )
        + '<div class="exam-timer" data-plan=\'[{"m":10,"t":"Read + plan","d":"underline nouns, write sample doc","c":"#6366f1"},{"m":10,"t":"Connect + Task 1","d":"imports, connect, top-3 pipeline","c":"#0a8f4e"},{"m":30,"t":"Tasks 2–6","d":"filter, popular, cancelled %, chart, history","c":"#0ea5e9"},{"m":15,"t":"Tasks 7–8","d":"export button, new-order form","c":"#f59e0b"},{"m":10,"t":"Dry run","d":"trace 3 rows; check brackets & names","c":"#ef4444"},{"m":15,"t":"Viva notes","d":"one-line reason per step","c":"#8b5cf6"}]\'>'
        + '<h3>⏱️ 90-minute exam mock timer</h3><div class="clock">1:30:00</div><div class="timeline"></div><p class="now mini"></p><p><button class="btn start">▶ Start</button> <button class="btn ghost reset">Reset</button></p></div>',
    )

    # =========================================================================
    # NEW: ML & PANDAS FROM ZERO (LINEAR REGRESSION + DECISION TREE)
    # =========================================================================
    b += block(
        "ml-pandas",
        "🤖 PyMongo + pandas + Machine Learning (from zero, beginner-friendly)",
        """<p><b>New to ML? Relax — every exam ML question follows the exact same 5-line flow:</b> fetch MongoDB data into a <code>pandas</code> DataFrame → pick input columns <b>X</b> and answer column <b>y</b> → split train/test → call <code>.fit()</code> → call <code>.predict()</code> &amp; score it!</p>"""
        + table(
            ["Type", "Predicts", "Model", "How you score it", "Original example below"],
            [
                ["<b>Regression</b>", "A <b>number</b> (rent, price, marks)", "<code>LinearRegression()</code>", "<b>MSE</b> (<code>mean_squared_error</code> — lower is better)", "Apartment area &amp; floor → Monthly rent (₹k)"],
                ["<b>Classification</b>", "A <b>label / 0 or 1</b> (Pass/Fail, Yes/No)", "<code>DecisionTreeClassifier(max_depth=3)</code>", "<b>Accuracy</b> (<code>accuracy_score</code> — higher is better)", "Study hours &amp; attendance % → Pass (1) / Fail (0)"],
            ],
        )
        + """<h3>1. Linear Regression — interactive line-fitting playground</h3>
<p>Think of Linear Regression as drawing the <b>best straight line</b> through past dots so you can guess a new dot's value. The red dashed lines are <b>errors</b>. <b>MSE</b> is the average of those errors squared — smaller MSE = better line!</p>
<div class="lab lr-lab">
  <div class="lh"><span>📈 Fit the line: Apartment Area → Monthly Rent (₹k)</span><button type="button" class="btn small lr-auto">⚡ Auto-Fit Best Line</button></div>
  <div class="lb">
    <div class="ml-grid">
      <svg class="lr-svg" viewBox="0 0 420 250" aria-label="Interactive linear regression scatter plot"></svg>
      <div class="lr-ctrl">
        <label>Slope (₹k per 100 sq ft): <b class="lr-m-v"></b><input type="range" class="lr-m" min="5" max="45" value="18"></label>
        <label>Intercept (base rent ₹k): <b class="lr-b-v"></b><input type="range" class="lr-b" min="-5" max="20" step="0.5" value="8"></label>
        <label>Predict new apartment (sq ft): <b class="lr-x-v"></b><input type="range" class="lr-x" min="400" max="1500" step="50" value="1000"></label>
        <div class="ml-stats">
          <div class="ml-stat"><small>Mean Squared Error (lower = better)</small><b class="lr-mse">0.00</b></div>
          <div class="ml-stat"><small>Predicted Rent</small><b class="lr-pred">₹0k</b></div>
        </div>
        <p class="mini" style="margin-top:8px">Drag sliders to try reducing the red error lines — then click <b>Auto-Fit Best Line</b> to see what <code>model.fit()</code> computes automatically!</p>
      </div>
    </div>
  </div>
</div>"""
        + reveal(
            "Press to reveal Universal 5-Step Linear Regression code (PyMongo + pandas + sklearn)",
            code(
                "python",
                """# pip install pymongo pandas scikit-learn
from pymongo import MongoClient
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

# 1. Connect to MongoDB & load into pandas DataFrame (EXCLUDE _id!)
client = MongoClient("mongodb://localhost:27017/")
col = client["housing_db"]["apartments"]
docs = list(col.find({}, {"_id": 0}))
df = pd.DataFrame(docs)

# 2. Pick features X (DOUBLE brackets = 2D table) & target y (SINGLE bracket = 1D)
X = df[["area_sqft", "floor"]]
y = df["rent_k"]

# 3. Split into training set (learn) & test set (exam check)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42
)

# 4. Create & train the model
model = LinearRegression()
model.fit(X_train, y_train)

# 5. Predict a new apartment + evaluate with MSE
new_flat = pd.DataFrame([{"area_sqft": 1000, "floor": 3}])
pred_rent = model.predict(new_flat)[0]
print(f"Predicted rent: Rs {pred_rent:.2f}k")

y_pred = model.predict(X_test)
mse = mean_squared_error(y_test, y_pred)
print(f"Mean Squared Error (MSE): {mse:.2f}")""",
                "Original practice example: Apartments (area_sqft, floor → rent_k)",
            )
            + call(
                "warn",
                "4 classic ML + pandas exam traps",
                "<p><b>1. Always exclude <code>_id</code>:</b> <code>col.find({}, {\"_id\": 0})</code> so ObjectId doesn't confuse pandas/sklearn.<br><b>2. Double brackets for <code>X</code>:</b> <code>df[[\"col1\", \"col2\"]]</code> (2D table); single bracket for <code>y</code>: <code>df[\"target\"]</code> (1D column).<br><b>3. Pass a DataFrame to <code>predict()</code></b> with the exact same column names used in <code>X</code> (avoids sklearn warnings!).<br><b>4. <code>test_size=0.3</code></b> means 70% train / 30% test; <code>test_size=0.25</code> means 75% train / 25% test.</p>",
            ),
            "Hide Linear Regression code",
        )
        + """<h3>2. Decision Tree Classifier — interactive yes/no flowchart</h3>
<p>A Decision Tree is literally a <b>flowchart of yes/no questions</b>. <code>max_depth=3</code> limits how many levels deep the tree can ask questions (prevents memorizing noise / overfitting).</p>
<div class="lab dt-lab">
  <div class="lh"><span>🌳 Test the tree: Study Hours + Attendance % → Pass (1) / Fail (0)</span><small>Watch the path highlight live!</small></div>
  <div class="lb">
    <div class="ml-grid">
      <svg class="dt-svg" viewBox="0 0 430 225" aria-label="Interactive decision tree flowchart">
        <path class="dt-edge" data-dt="e-a-yes" d="M215,46 L110,96"/>
        <path class="dt-edge" data-dt="e-a-no" d="M215,46 L320,96"/>
        <path class="dt-edge" data-dt="e-h1-yes" d="M110,132 L58,176"/>
        <path class="dt-edge" data-dt="e-h1-no" d="M110,132 L162,176"/>
        <path class="dt-edge" data-dt="e-h2-yes" d="M320,132 L268,176"/>
        <path class="dt-edge" data-dt="e-h2-no" d="M320,132 L372,176"/>

        <text class="dt-elbl" data-dt="e-a-yes" x="142" y="68">YES</text>
        <text class="dt-elbl" data-dt="e-a-no" x="268" y="68">NO</text>
        <text class="dt-elbl" data-dt="e-h1-yes" x="62" y="156">YES</text>
        <text class="dt-elbl" data-dt="e-h1-no" x="140" y="156">NO</text>
        <text class="dt-elbl" data-dt="e-h2-yes" x="272" y="156">YES</text>
        <text class="dt-elbl" data-dt="e-h2-no" x="352" y="156">NO</text>

        <g class="dt-node" data-dt="root"><rect x="140" y="12" width="150" height="34" rx="8"/><text x="215" y="34" text-anchor="middle">Attendance ≥ 75%?</text></g>
        <g class="dt-node" data-dt="n-att-yes"><rect x="45" y="96" width="130" height="36" rx="8"/><text x="110" y="119" text-anchor="middle">Study ≥ 3 hrs?</text></g>
        <g class="dt-node" data-dt="n-att-no"><rect x="255" y="96" width="130" height="36" rx="8"/><text x="320" y="119" text-anchor="middle">Study ≥ 6 hrs?</text></g>
        <g class="dt-node leaf-yes" data-dt="l-yes1"><rect x="18" y="176" width="80" height="32" rx="16"/><text x="58" y="196" text-anchor="middle">1 · Pass</text></g>
        <g class="dt-node leaf-no" data-dt="l-no1"><rect x="122" y="176" width="80" height="32" rx="16"/><text x="162" y="196" text-anchor="middle">0 · Fail</text></g>
        <g class="dt-node leaf-yes" data-dt="l-yes2"><rect x="228" y="176" width="80" height="32" rx="16"/><text x="268" y="196" text-anchor="middle">1 · Pass</text></g>
        <g class="dt-node leaf-no" data-dt="l-no2"><rect x="332" y="176" width="80" height="32" rx="16"/><text x="372" y="196" text-anchor="middle">0 · Fail</text></g>
      </svg>
      <div class="lr-ctrl">
        <label>Attendance (%): <b class="dt-a-v"></b>%<input type="range" class="dt-a" min="40" max="100" value="80"></label>
        <label>Study hours / day: <b class="dt-h-v"></b> hrs<input type="range" class="dt-h" min="1" max="10" value="4"></label>
        <div class="med-toast dt-res"></div>
        <p class="mini" style="margin-top:8px">Just like a human asking simple yes/no rules — no complicated math required to understand it!</p>
      </div>
    </div>
  </div>
</div>"""
        + reveal(
            "Press to reveal Universal 5-Step Decision Tree Classifier code",
            code(
                "python",
                """from pymongo import MongoClient
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# 1. Fetch MongoDB docs into pandas (no _id)
col = MongoClient("mongodb://localhost:27017/")["college_db"]["students"]
df = pd.DataFrame(list(col.find({}, {"_id": 0})))

# 2. Features X (2D) and binary target y (0 or 1)
X = df[["study_hours", "attendance"]]
y = df["passed"]

# 3. Train/test split (e.g., 75% train, 25% test)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

# 4. Create & train Decision Tree with max_depth=3
clf = DecisionTreeClassifier(max_depth=3, random_state=42)
clf.fit(X_train, y_train)

# 5. Predict one new student + compute accuracy
new_student = pd.DataFrame([{"study_hours": 5, "attendance": 78}])
pred = clf.predict(new_student)[0]
print("Pass (1)" if pred == 1 else "Fail (0)")

acc = accuracy_score(y_test, clf.predict(X_test))
print(f"Accuracy: {acc:.2f} ({acc * 100:.1f}%)")""",
                "Original practice example: Students (study_hours, attendance → passed 0/1)",
            )
            + call(
                "simple",
                "Notice how 90% of the code is IDENTICAL!",
                "<p>Only <b>3 words change</b> between Linear Regression and Decision Tree: swap <code>LinearRegression()</code> → <code>DecisionTreeClassifier(max_depth=3)</code>, and swap <code>mean_squared_error</code> → <code>accuracy_score</code>!</p>",
            ),
            "Hide Decision Tree code",
        ),
    )

    # =========================================================================
    # NEW: MULTI-COLLECTION $LOOKUP + $UNWIND + HAVING + $ADDTOSSET/$SIZE
    # =========================================================================
    b += block(
        "joins-lookup",
        "🔗 Multi-collection joins ($lookup + $unwind), HAVING &amp; $addToSet",
        """<p>When data is split across <b>2 or 3 collections</b> (e.g. <code>cafes</code> + <code>riders</code> + <code>orders</code>), use <code>$lookup</code> (MongoDB's JOIN) followed by <code>$unwind</code>.</p>
<div class="lab lookup-lab">
  <div class="lh"><span>🧩 Interactive 5-Step $lookup Pipeline Visualizer</span><small>Original example: cafes + orders</small></div>
  <div class="lb">
    <div class="preset-row"></div>
    <div class="lk-stage mini"></div>
    <pre class="lk-view"></pre>
    <p class="mini lk-why" style="margin-top:8px"></p>
  </div>
</div>"""
        + reveal(
            "Press to reveal 2-collection, 3-collection, HAVING, $size & compound index patterns",
            tabs(
                [
                    (
                        "2-collection $lookup",
                        code(
                            "js",
                            """// Join orders -> cafes, then find average order amount per cafe name
db.orders.aggregate([
  {
    $lookup: {
      from: "cafes",            // target collection name
      localField: "cafe_id",    // key in orders
      foreignField: "cafe_id",  // matching key in cafes
      as: "cafe"                // output array field name
    }
  },
  { $unwind: "$cafe" },         // [ { ... } ] -> { ... }
  {
    $group: {
      _id: "$cafe.name",
      avg_bill: { $avg: "$amount" },
      total_orders: { $sum: 1 }
    }
  },
  { $sort: { total_orders: -1 } }
]);""",
                        ),
                    ),
                    (
                        "3-collection $lookup + $addToSet",
                        code(
                            "js",
                            """// Chain TWO $lookup + $unwind pairs (orders -> cafes -> riders)
// Find customers who ordered from MORE THAN 1 distinct cafe
db.orders.aggregate([
  { $lookup: { from: "cafes",  localField: "cafe_id",  foreignField: "cafe_id",  as: "cafe" } },
  { $unwind: "$cafe" },
  { $lookup: { from: "riders", localField: "rider_id", foreignField: "rider_id", as: "rider" } },
  { $unwind: "$rider" },
  {
    $group: {
      _id: "$customer_name",
      unique_cafes: { $addToSet: "$cafe.name" },   // deduplicates!
      total_spent: { $sum: "$amount" }
    }
  },
  { $project: { cafe_count: { $size: "$unique_cafes" }, total_spent: 1 } },
  { $match: { cafe_count: { $gt: 1 } } }           // SQL HAVING!
]);""",
                        ),
                    ),
                    (
                        "Compound index + explain()",
                        code(
                            "js",
                            """// 1. Check plan BEFORE index -> look for COLLSCAN
db.orders.find({ city: "Delhi", amount: { $gt: 500 } }).explain("executionStats");

// 2. Create compound index (equality field first, range field second!)
db.orders.createIndex({ city: 1, amount: 1 });

// 3. Check plan AFTER index -> look for IXSCAN + lower totalDocsExamined
db.orders.find({ city: "Delhi", amount: { $gt: 500 } }).explain("executionStats");""",
                        ),
                    ),
                ]
            ),
            "Hide $lookup & compound index patterns",
        ),
    )

    # =========================================================================
    # EXTRAS: BSON, EMBED vs REF, INDEX RACE, AI, PRODUCTION, MONGOOSE (OLD m8)
    # =========================================================================
    b += block(
        "bson",
        "🔤 BSON data types — interactive inspector",
        """<div class="lab bson-lab"><div class="lh"><span>🔍 Click any field to inspect its real BSON type</span><small>Why BSON beats plain JSON</small></div><div class="lb">
<div class="bson-chips">
  <button type="button" class="bson-chip" data-field='_id: ObjectId("65f0...")' data-type="ObjectId" data-why="Unique 12-byte ID created automatically. Even embeds the <b>creation timestamp</b> inside the first 4 bytes!">_id</button>
  <button type="button" class="bson-chip" data-field='name: "Riya"' data-type="String (UTF-8)" data-why="Text value. Case-sensitive in exact matches and <code>enum</code> rules.">name</button>
  <button type="button" class="bson-chip" data-field="visits: Int32(5)" data-type="int (32-bit)" data-why="Whole number. Use <code>Int32()</code> / <code>NumberInt()</code> in <code>mongosh</code> when a schema demands <code>bsonType: &quot;int&quot;</code>.">visits</button>
  <button type="button" class="bson-chip" data-field='price: Decimal128("199.90")' data-type="Decimal128" data-why="<b>Exact</b> decimal math for money — unlike floating-point double where <code>0.1 + 0.2 = 0.30000000000000004</code>.">price</button>
  <button type="button" class="bson-chip" data-field='joined: ISODate("2026-01-10")' data-type="Date" data-why="Real timestamp — supports date math, range queries (<code>$gt</code>), and TTL auto-expiry indexes!">joined</button>
  <button type="button" class="bson-chip" data-field='tags: ["vip", "web"]' data-type="Array" data-why="Ordered list. Can be validated with <code>minItems</code> and <code>items</code> in <code>$jsonSchema</code>.">tags</button>
  <button type="button" class="bson-chip" data-field='address: { city: "Jaipur" }' data-type="Embedded Object" data-why="Nested document inside a parent document — fetched in a single read with zero joins.">address</button>
</div>
<div class="bson-out"></div></div></div>"""
        + reveal(
            "Reveal BSON Python demo code + $type queries",
            code("python", src("mongo/ai_demo.py", "def bson_demo", "# ---------- predictive"), "practice/mongo/ai_demo.py")
            + out(OUT_TYPES)
            + code(
                "js",
                """db.orders.find({ amount: { $type: "int" } })
db.orders.find({ order_date: { $type: "string" } })
db.type_demo.find({ joined: { $gt: new Date("2026-01-01") } })""",
            ),
            "Hide BSON code",
        ),
    )

    b += block(
        "cases",
        "🧩 Case studies: Embed vs Reference (animated switch)",
        """<div class="lab er-toggle"><div class="lh"><span>⇄ Switch layout to compare trade-offs</span><small>One rule: read together → embed; shared / unbounded → reference</small></div><div class="lb">
<div class="preset-row">
  <button type="button" data-mode="embed">📦 Embed inside 1 doc</button>
  <button type="button" data-mode="ref">🔗 Reference across 2 collections</button>
</div>
<div class="er-cards er-view"></div>
<div class="er-meter"><span>Read speed</span><div class="track"><i class="m-read"></i></div><b class="v-read"></b></div>
<div class="er-meter"><span>Data duplication</span><div class="track"><i class="m-dup" style="background:#f59e0b"></i></div><b class="v-dup"></b></div>
<div class="er-meter"><span>Safe for huge growth</span><div class="track"><i class="m-growth" style="background:#3b82f6"></i></div><b class="v-growth"></b></div>
<p class="mini er-note"></p></div></div>"""
        + tabs(
            [
                ("🛒 Online shop", "<p><b>Embed</b> product <code>specs</code> &amp; a few <code>top_reviews</code>. <b>Reference</b> <code>customer_id</code> &amp; <code>product_id</code> in orders, and copy price at purchase time so future price changes never rewrite old bills.</p>"),
                ("📝 Blog", "<p><b>Reference</b> <code>author_id</code> (shared by many posts). <b>Embed</b> a small list of comments — move comments to their own collection if a post can get thousands.</p>"),
                ("🍽️ Restaurant", "<p>Flat exam order table → 1 collection is enough. If restaurants also have profiles/menus, split into <code>restaurants</code> + <code>orders</code> and join with <code>$lookup</code>.</p>"),
            ]
        ),
    )

    b += block(
        "index-ai",
        "🚀 Query speed race (COLLSCAN vs IXSCAN), AI &amp; Mongoose",
        """<div class="lab idx-race"><div class="lh"><span>🏁 Animate finding doc #28</span><button type="button" class="btn small run-race">▶ Run Race</button></div><div class="lb">
<div class="race-lane"><div class="race-label"><span>🐢 COLLSCAN (no index — checks every doc)</span></div><div class="race-dots lane-coll"></div></div>
<div class="race-lane"><div class="race-label"><span>⚡ IXSCAN (sorted index — jumps straight to it)</span></div><div class="race-dots lane-ix"></div></div>
<p class="mini race-info" style="margin-top:10px">Click <b>Run Race</b> to compare <code>COLLSCAN</code> vs <code>IXSCAN</code>.</p></div></div>"""
        + reveal(
            "Reveal AI Analytics, Query Optimization, Production & Mongoose CRUD",
            "<h3>AI Predictive Analytics &amp; Trend Prediction</h3>"
            + code("python", src("mongo/ai_demo.py", "def monthly_sales", "# ---------- a first machine-learning"), "practice/mongo/ai_demo.py")
            + out(OUT_MONTHLY)
            + code("python", src("mongo/ai_demo.py", "def cancel_model"), "scikit-learn example")
            + out(OUT_ML)
            + "<h3>Profiler &amp; explain()</h3>"
            + code(
                "js",
                """db.setProfilingLevel(1, { slowms: 100 })
db.system.profile.find().sort({ ts: -1 }).limit(5)
db.orders.find({ city: "Delhi" }).explain("executionStats")""",
            )
            + "<h3>Production best practices</h3>"
            + """<label class="check"><input type="checkbox" data-ck="prod-1"><span>Turn on authentication &amp; keep <code>MONGO_URI</code> in env vars (never in code).</span></label>
<label class="check"><input type="checkbox" data-ck="prod-2"><span>Use a <b>replica set</b> for failover + take tested backups (<code>mongodump</code> / <code>mongorestore</code>).</span></label>
<label class="check"><input type="checkbox" data-ck="prod-3"><span>Index searched fields, validate with <code>$jsonSchema</code>, add TTL index for logs/sessions, reuse one <code>MongoClient</code>.</span></label>"""
            + "<h3>Node.js (Mongoose) CRUD</h3>"
            + code(
                "js",
                """const mongoose = require("mongoose");
const Order = mongoose.model("Order", new mongoose.Schema({
  customer: { type: String, required: true },
  amount: { type: Number, min: 1 },
  status: { type: String, enum: ["Delivered", "Cancelled"], default: "Delivered" }
}));
await Order.create({ customer: "Aman", amount: 560 });                          // C
await Order.find({ amount: { $gt: 500 } }).sort({ amount: -1 });               // R
await Order.updateOne({ customer: "Aman" }, { $set: { status: "Cancelled" } });// U
await Order.deleteOne({ customer: "Aman" });                                   // D""",
            )
            + call(
                "simple",
                "Vector search &amp; AutoML in 1 line each",
                "<p><b>Vector search:</b> turns text/images into number lists (embeddings) so MongoDB Atlas searches by <i>meaning</i>. <b>AutoML:</b> software tries many models/settings automatically and picks the best.</p>",
            ),
            "Hide AI, optimization, production & Mongoose",
        ),
    )
    return b


def m7_viva():
    b = hero(
        "MongoDB · Viva Deck (Lesson 7)",
        "Viva questions — press to reveal &amp; master",
        "Every MongoDB viva question (including <b>$jsonSchema validators</b>, <b>aggregation</b>, <b>indexes</b>, <b>AI</b>, and <b>your practical code</b>). Answers stay hidden until you press — say it aloud first, then check!",
    )

    mv_agg = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill">40 docs</span> ➜ <span class="mv-pill ac">$match</span> <span class="mini">(31)</span> ➜ <span class="mv-pill ac">$group</span> <span class="mini">(6)</span> ➜ <span class="mv-pill ac">$sort</span> ➜ <span class="mv-pill ok">$limit 3</span></div></div>'
    mv_phone = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill ok">✓ "9876543210"</span> <span class="mv-pill bad">✗ "987654321" (9)</span> <span class="mv-pill bad">✗ "abc9876543210" (^/$ blocks)</span></div></div>'
    mv_excl = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill bad">✗ -5</span> <span class="mv-pill bad">✗ 0 (blocked!)</span> <span class="mv-pill ok">✓ 0.01</span> <span class="mv-pill ok">✓ 4000</span></div></div>'
    mv_cap = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill ok">C · Consistency</span> + <span class="mv-pill ok">P · Partition Tolerance</span> <span class="mini">(MongoDB default when network splits)</span></div></div>'
    mv_idx = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill bad">COLLSCAN = read every page</span> &nbsp;vs&nbsp; <span class="mv-pill ok">IXSCAN = jump via book index</span></div></div>'
    mv_er = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill ac">Embed</span> small &amp; read together &nbsp;|&nbsp; <span class="mv-pill">Reference</span> shared / grows forever</div></div>'
    mv_bson = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill">JSON = text only</span> ➜ <span class="mv-pill ok">BSON = binary + ObjectId, Date, Int32, Decimal128</span></div></div>'

    qs = [
        ("m-nosql", "basics", "What is NoSQL?", "Databases that do not use fixed SQL tables. They store data flexibly as documents, key-value pairs, columns, or graphs.", ""),
        ("m-what", "basics", "What is MongoDB?", "A free, popular NoSQL <b>document database</b> storing JSON-like binary documents (BSON) inside collections.", ""),
        ("m-sql", "basics", "SQL vs NoSQL — the main difference?", "SQL uses fixed schemas, tables, and joins. MongoDB uses flexible schemas, documents, usually embeds instead of joining, and scales horizontally easily.", ""),
        ("m-doc", "basics", "What is a document? What is a collection?", "A <b>document</b> is one record (key-value pairs, like a row). A <b>collection</b> is a group of documents (like a table).", ""),
        ("m-bson", "basics", "What is BSON? How is it different from JSON?", "Binary JSON. Faster to traverse and supports richer data types like <code>ObjectId</code>, <code>Date</code>, <code>Int32</code>, and <code>Decimal128</code>.", mv_bson),
        ("m-id", "basics", "What is _id?", "A mandatory unique primary key on every document. MongoDB generates a 12-byte <code>ObjectId</code> automatically if omitted.", ""),
        ("m-4types", "basics", "Name the four NoSQL types with an example each.", "Key-value (Redis), document (MongoDB), column-oriented (Cassandra), graph (Neo4j).", ""),
        ("m-cap", "basics", "Explain the CAP theorem.", "During a network partition (P), you can keep only one of Consistency (C) or Availability (A). MongoDB generally chooses C + P.", mv_cap),
        ("m-rep", "basics", "Replica set vs sharding?", "<b>Replica set</b> = copies of the same data on multiple servers (safety/failover). <b>Sharding</b> = splitting huge data across machines (size &amp; speed).", ""),
        ("m-tools", "basics", "What are Compass, mongosh, and Atlas?", "Compass = visual GUI, mongosh = command-line shell, Atlas = managed cloud MongoDB.", ""),
        ("m-crud", "crud", "What does CRUD mean? Give the MongoDB methods.", "Create (<code>insertOne/Many</code>), Read (<code>find/findOne</code>), Update (<code>updateOne/Many</code>), Delete (<code>deleteOne/Many</code>).", ""),
        ("m-find1", "crud", "find() vs findOne()?", "<code>find()</code> returns a cursor of all matching docs. <code>findOne()</code> returns only the first matching document (or <code>null</code>).", ""),
        ("m-proj", "crud", "What is a projection?", "The second argument of <code>find()</code> that picks which fields to return, e.g. <code>{customer: 1, _id: 0}</code>.", ""),
        ("m-set", "crud", "Why must updates use $set?", "<code>$set</code> changes only that field. Without an update operator, you risk replacing the entire document.", ""),
        ("m-upsert", "crud", "What is upsert?", "Update if a matching document exists, otherwise insert a new one (<code>{upsert: true}</code>).", ""),
        ("m-ops", "crud", "$gt, $gte, $in, $or — what do they do?", "Greater than, greater-or-equal, matches any value in a list, and logical OR across conditions.", ""),
        ("m-sort", "crud", "How do you sort, limit, and skip?", "<code>.sort({amount: -1}).skip(10).limit(3)</code> (<code>-1</code> = descending, <code>1</code> = ascending).", ""),
        ("m-sless", "schema", "What does 'schema-less' mean?", "Documents in a collection don't need identical fields — flexible by default, though you can enforce rules with <code>$jsonSchema</code>.", ""),
        ("m-er", "schema", "Embedding vs referencing?", "Embedding nests related data inside one document (fast reads). Referencing stores another doc's <code>_id</code> (no duplication, uses <code>$lookup</code>).", mv_er),
        ("m-when", "schema", "When do you embed vs reference?", "Embed small data always read together. Reference shared data or arrays that can grow without limit (16 MB doc cap).", ""),
        ("m-rel", "schema", "1-1, 1-N, N-N examples?", "Restaurant–address (1-1), restaurant–orders (1-N), customers–restaurants (N-N).", ""),
        ("m-val", "schema", "How do you enforce validation in MongoDB?", "Pass <code>validator: { $jsonSchema: { ... } }</code> to <code>db.createCollection()</code>, plus unique indexes for uniqueness.", ""),
        ("m-regex", "schema", "Why use ^[0-9]{10}$ instead of [0-9]{10} for phone?", "<code>^</code> anchors start and <code>$</code> anchors end so extra digits or letters like <code>\"abc9876543210\"</code> are rejected.", mv_phone),
        ("m-excl", "schema", "How do you force rate > 0 (not >= 0) in $jsonSchema?", "Write <code>minimum: 0, exclusiveMinimum: true</code> (Draft-04 boolean style), which rejects <code>0</code> and negatives.", mv_excl),
        ("m-minitems", "schema", "How do you enforce a non-empty array of objects?", "Set <code>bsonType: \"array\", minItems: 1, items: { bsonType: \"object\", required: [...], properties: {...} }</code>.", ""),
        ("m-intnum", "schema", "bsonType 'int' vs 'number' in validators?", "<code>\"int\"</code> accepts only 32-bit integers (use <code>Int32(2)</code> in <code>mongosh</code>); <code>\"number\"</code> accepts int, double, long, and decimal.", ""),
        ("m-enum", "schema", "Is enum validation case-sensitive?", "Yes! <code>\"b+\"</code> will fail against <code>enum: [\"A+\", \"B+\", \"O+\", \"AB+\"]</code>.", ""),
        ("m-idx", "index", "What is an index and what is its trade-off?", "A sorted lookup structure like a book's index — makes reads/sorts much faster, at the cost of extra disk space and slightly slower writes.", mv_idx),
        ("m-exp", "index", "What does explain() show?", "Execution plan: <code>COLLSCAN</code> (full scan) vs <code>IXSCAN</code> (index scan), keys/docs examined, and execution time.", ""),
        ("m-comp", "index", "Compound index vs covered query?", "Compound index indexes multiple fields together. A covered query is answered completely from the index without touching the documents.", ""),
        ("m-ttl", "index", "What is a TTL index?", "An index with <code>expireAfterSeconds</code> that auto-deletes expired documents (great for sessions, OTPs, and logs).", ""),
        ("m-agg", "agg", "What is the aggregation pipeline?", "A sequence of stages (<code>$match, $group, $sort, $limit</code>) where each stage transforms documents passed from the previous stage.", mv_agg),
        ("m-grp", "agg", "What does $group do?", "Buckets documents by <code>_id</code> and computes summaries like <code>$sum</code>, <code>$avg</code>, <code>$min</code>, <code>$max</code>.", ""),
        ("m-mfirst", "agg", "Why put $match first in a pipeline?", "It filters out unwanted docs early so later stages work on fewer documents — faster and able to use indexes.", ""),
        ("m-unwind", "agg", "Why do we use $unwind (like in bookings bill)?", "It flattens an array so each element becomes its own document, letting <code>$group</code> sum <code>nights * rate</code> per room.", ""),
        ("m-lookup", "agg", "What is $lookup (and why $unwind right after it)?", "<code>$lookup</code> joins another collection (MongoDB's left outer join) and puts matches inside an <b>array</b>. <code>$unwind</code> removes the array wrapper so you can read <code>$cafe.name</code> cleanly.", ""),
        ("m-having", "agg", "How do you do SQL HAVING (filter grouped totals) in MongoDB?", "Place a <code>$match</code> stage <b>after</b> <code>$group</code>, e.g. <code>{ $match: { total: { $gt: 500 } } }</code>.", ""),
        ("m-addtoset", "agg", "How do you count DISTINCT items per group?", "Collect unique values with <code>$addToSet</code> inside <code>$group</code>, then count them with <code>$size</code> inside <code>$project</code>.", ""),
        ("m-sqla", "agg", "SQL equivalents of aggregation stages?", "<code>WHERE = $match</code>, <code>GROUP BY = $group</code>, <code>HAVING = $match after $group</code>, <code>ORDER BY = $sort</code>, <code>LIMIT = $limit</code>.", ""),
        ("m-pym", "python", "What is PyMongo?", "The official Python driver to connect to and run commands against MongoDB.", ""),
        ("m-conn", "python", "How do you connect from Python?", "<code>client = MongoClient(\"mongodb://localhost:27017/\")</code>, then <code>db = client[\"name\"]</code>, <code>col = db[\"col\"]</code>.", ""),
        ("m-cur", "python", "Why wrap find() in list()?", "<code>find()</code> returns a lazy cursor. <code>list()</code> loads all docs so pandas or loops can reuse them.", ""),
        ("m-jup", "python", "What are Jupyter Notebook & ipywidgets?", "Jupyter runs interactive code/markdown cells in the browser. <code>ipywidgets</code> adds buttons, sliders, dropdowns, and forms.", ""),
        ("m-pd", "python", "Why use pandas?", "To display query results as neat DataFrames, sort/filter cleanly, pass <code>X</code>/<code>y</code> to ML models, and export with <code>to_csv(..., index=False)</code>.", ""),
        ("m-xy", "python", "In scikit-learn, what are X, y, and why double brackets df[['a','b']]?", "<code>X</code> = input features (must be a 2D table, hence double brackets). <code>y</code> = target answer column (1D Series, single bracket).", ""),
        ("m-lr", "extras", "What is Linear Regression and what is MSE?", "Fits the best straight line to predict a continuous number (like rent). <b>MSE (Mean Squared Error)</b> averages squared prediction errors — lower is better.", ""),
        ("m-dt", "extras", "What is a Decision Tree Classifier and max_depth=3?", "A flowchart of yes/no splits predicting a class (0 or 1). <code>max_depth=3</code> limits tree depth so it stays simple and avoids overfitting.", ""),
        ("m-regclf", "extras", "Regression vs Classification — quick difference?", "Regression predicts a <b>number</b> (scored by MSE). Classification predicts a <b>category/0-1</b> (scored by Accuracy).", ""),
        ("m-pred", "extras", "How is MongoDB used for predictive analytics?", "MongoDB stores raw data and aggregates features (e.g. monthly sales); Python/scikit-learn trains a model and writes predictions back.", ""),
        ("m-aiq", "extras", "What is AI-driven query optimization?", "Tools learn from real query logs to recommend indexes and choose faster plans (e.g., Atlas Performance Advisor), verified with <code>explain()</code>.", ""),
        ("m-vec", "extras", "What is vector search?", "Storing numeric embeddings of text/images and finding nearest matches by <i>meaning</i> instead of exact keyword.", ""),
        ("m-automl", "extras", "What is AutoML?", "Automated machine learning that tests multiple models and settings to pick the strongest one with less manual tuning.", ""),
        ("m-prod", "extras", "Name 3 production best practices.", "Enable authentication + env vars for secrets, run a replica set with backups, and index/validate queried data.", ""),
        ("m-mg", "extras", "What is Mongoose?", "A Node.js ODM library that adds structured schemas and validation on top of MongoDB.", ""),
        ("m-type", "extras", "What does the $type operator do?", "Filters docs by the field's BSON type, e.g. <code>{ amount: { $type: \"int\" } }</code>.", ""),
        ("m-c1", "code", "Explain your Task 1 code.", "'I filter out cancelled orders with $match, group by restaurant summing amount, sort descending, and limit to 3.'", ""),
        ("m-c2", "code", "How did you calculate cancelled %?", "'Count of cancelled orders divided by total count, multiplied by 100.'", ""),
        ("m-c3", "code", "How does your export button work?", "'Button.on_click calls a handler that saves the global filtered_df using to_csv(index=False).'", ""),
        ("m-c4", "code", "How did you compute the next order_id?", "'Found the largest existing order_id and added 1 (in production, use _id or an atomic counter).'", ""),
    ]
    cats = [
        ("all", "All"),
        ("basics", "Basics"),
        ("crud", "CRUD"),
        ("schema", "Schema & Validators"),
        ("index", "Indexes"),
        ("agg", "Aggregation"),
        ("python", "Python / Jupyter"),
        ("extras", "AI / Production"),
        ("code", "My Code"),
    ]
    b += block(
        "qs",
        "🗣️ Reveal &amp; practise out loud",
        '<div class="filters">'
        + "".join(f'<button data-f="{k}">{t}</button>' for k, t in cats)
        + "</div>"
        + viva_toolbar()
        + "".join(vqa(k, c, q, a, ex) for k, c, q, a, ex in qs)
        + call(
            "paper",
            "Viva golden rule",
            "<p>Pause 2 seconds → answer in <b>2–3 plain sentences</b> → draw a tiny 2-doc example if stuck. Never invent what you don't know.</p>",
        ),
    )
    return b
