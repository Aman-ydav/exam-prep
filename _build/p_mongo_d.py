"""MongoDB Lesson 9: Extra exam practice questions (Schema Validation with $jsonSchema)."""
from lib import *


def m9():
    b = hero(
        "MongoDB · Lesson 9",
        "Extra exam questions: Schema validation",
        "Two complete <b>$jsonSchema</b> validator questions written in clean exam format — with full <code>mongosh</code> solutions, valid &amp; invalid test inserts, common traps, and quick paper versions.",
    )

    b += block(
        "quick-ref",
        "⚡ 10-second validator cheat sheet",
        table(
            ["Requirement in question", "Write in <code>$jsonSchema</code>"],
            [
                ["Required fields", '<code>required: ["field1", "field2"]</code>'],
                ["Allowed fixed values (dropdown)", '<code>enum: ["A+", "B+", "O+", "AB+"]</code>'],
                ["Embedded document", '<code>bsonType: "object", required: [...], properties: {...}</code>'],
                ["Exactly 10 digits (phone)", '<code>bsonType: "string", pattern: "^[0-9]{10}$"</code>'],
                ["Non-empty array of objects", '<code>bsonType: "array", minItems: 1, items: { bsonType: "object", ... }</code>'],
                ["Integer ≥ 1", '<code>bsonType: "int", minimum: 1</code>'],
                ["Number &gt; 0 (strictly greater)", '<code>bsonType: "number", minimum: 0, exclusiveMinimum: true</code>'],
            ],
        )
        + call(
            "simple",
            "How MongoDB validates",
            "<p>Pass <code>{ validator: { $jsonSchema: { ... } } }</code> inside <code>db.createCollection(\"name\", { ... })</code>. By default MongoDB uses <code>validationLevel: \"strict\"</code> and <code>validationAction: \"error\"</code>, so any bad insert or update is rejected.</p>",
        ),
    )

    b += block(
        "patients",
        "🏥 Q1. Patients collection with $jsonSchema validator",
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
<p class="mini"><i>(Note on prompt typos: <code>bloo_group</code> → <code>blood_group</code>; enum values written consistently in uppercase as shown below.)</i></p>""",
        )
        + code(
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
            "mongosh — create patients collection with validator",
        )
        + "<h3>Test it: valid vs invalid inserts</h3>"
        + tabs(
            [
                (
                    "Valid insert ✅",
                    code(
                        "js",
                        """db.patients.insertOne({
  name: "Riya Sharma",
  blood_group: "O+",
  contact: {
    city: "Jaipur",
    phone: "9876543210"
  },
  visits: [
    { doctor: "Dr. Mehta", date: "2026-12-10" },
    { doctor: "Dr. Verma" }
  ]
});
// Result: { acknowledged: true, insertedId: ObjectId(...) }""",
                    ),
                ),
                (
                    "Invalid inserts ❌",
                    code(
                        "js",
                        """// 1. Fails: phone has only 9 digits (violates pattern "^[0-9]{10}$")
db.patients.insertOne({
  name: "Amit",
  blood_group: "A+",
  contact: { city: "Delhi", phone: "987654321" }
});

// 2. Fails: blood_group is "b+" (enum is CASE-SENSITIVE!)
db.patients.insertOne({
  name: "Amit",
  blood_group: "b+",
  contact: { city: "Delhi", phone: "9876543210" }
});

// 3. Fails: visits is an empty array (violates minItems: 1)
db.patients.insertOne({
  name: "Amit",
  contact: { city: "Delhi", phone: "9876543210" },
  visits: []
});

// 4. Fails: contact is missing required field "city"
db.patients.insertOne({
  name: "Amit",
  contact: { phone: "9876543210" }
});""",
                    ),
                ),
                (
                    "PyMongo version",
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
            "3 exam traps to watch on patients",
            """<p><b>1. Phone as string, not int:</b> store <code>"9876543210"</code> as a <code>string</code> so <code>pattern: "^[0-9]{10}$"</code> works (and leading zeros aren't lost).<br>
<b>2. Case sensitivity in <code>enum</code>:</b> <code>"b+"</code> does <b>not</b> match <code>"B+"</code>. Use the exact casing asked in the paper (and mention it if the question paper has lowercase typos).<br>
<b>3. Optional vs required <code>visits</code>:</b> here <code>visits</code> is not listed in top-level <code>required</code>, so omitting it is allowed — <i>but if you include it</i>, it must have at least 1 object with a string <code>doctor</code>. If the paper says visits must always be present, add <code>"visits"</code> to top-level <code>required</code>.</p>""",
        )
        + quiz(
            'Why do we write <code>pattern: "^[0-9]{10}$"</code> with <code>^</code> and <code>$</code>?',
            [
                "To make the field required",
                "To match EXACTLY 10 digits and reject strings with extra letters or 11 digits",
                "To convert the phone number to an integer",
            ],
            1,
            "<code>^</code> anchors the start and <code>$</code> anchors the end. Without them, <code>\"abc9876543210xyz\"</code> would wrongly pass!",
        ),
    )

    b += block(
        "bookings",
        "🏨 Q2. Hotel bookings collection with $jsonSchema validator",
        call(
            "paper",
            "Question (clean exam format)",
            """<p>Given a sample hotel booking document:</p>
<pre class="code" data-lang="json">{
  "booking_id": "B201",
  "status": "Confirmed",
  "guest": {
    "name": "Neha",
    "email": "neha@gmail.com"
  },
  "rooms": [
    { "type": "Deluxe", "nights": 2, "rate": 4000 },
    { "type": "Standard", "nights": 3, "rate": 2500 }
  ]
}</pre>
<p><b>(a)</b> Create the <code>bookings</code> collection with a <code>$jsonSchema</code> validator such that:</p>
<ol>
  <li><code>booking_id</code>, <code>guest</code>, and <code>rooms</code> are <b>required</b>.</li>
  <li><code>status</code> must be one of <code>"Pending"</code>, <code>"Confirmed"</code>, or <code>"Cancelled"</code>.</li>
  <li><code>guest</code> must be an <b>embedded document</b> with required fields:
    <ul>
      <li><code>name</code> — a string</li>
      <li><code>email</code> — a string</li>
    </ul>
  </li>
  <li><code>rooms</code> must be a <b>non-empty array</b> of embedded documents, each having:
    <ul>
      <li><code>type</code> — a string</li>
      <li><code>nights</code> — an <b>integer</b> of at least <code>1</code></li>
      <li><code>rate</code> — a <b>number</b> strictly greater than <code>0</code></li>
    </ul>
  </li>
</ol>""",
        )
        + code(
            "js",
            """db.createCollection("bookings", {
  validator: {
    $jsonSchema: {
      bsonType: "object",
      title: "Booking Document Validation",
      required: ["booking_id", "guest", "rooms"],
      properties: {
        booking_id: {
          bsonType: "string",
          description: "booking_id must be a string and is required"
        },
        status: {
          enum: ["Pending", "Confirmed", "Cancelled"],
          description: "status must be Pending, Confirmed, or Cancelled"
        },
        guest: {
          bsonType: "object",
          required: ["name", "email"],
          properties: {
            name: {
              bsonType: "string",
              description: "guest name must be a string"
            },
            email: {
              bsonType: "string",
              description: "guest email must be a string"
            }
          }
        },
        rooms: {
          bsonType: "array",
          minItems: 1,
          items: {
            bsonType: "object",
            required: ["type", "nights", "rate"],
            properties: {
              type: {
                bsonType: "string",
                description: "room type must be a string"
              },
              nights: {
                bsonType: "int",
                minimum: 1,
                description: "nights must be an integer >= 1"
              },
              rate: {
                bsonType: "number",
                minimum: 0,
                exclusiveMinimum: true,
                description: "rate must be a number strictly greater than 0"
              }
            }
          },
          description: "rooms must be a non-empty array of room objects"
        }
      }
    }
  }
});""",
            "mongosh — create bookings collection with validator",
        )
        + "<h3>Test it: valid vs invalid inserts</h3>"
        + tabs(
            [
                (
                    "Valid insert (B201 Neha) ✅",
                    code(
                        "js",
                        """db.bookings.insertOne({
  booking_id: "B201",
  status: "Confirmed",
  guest: {
    name: "Neha",
    email: "neha@gmail.com"
  },
  rooms: [
    { type: "Deluxe", nights: Int32(2), rate: 4000 },
    { type: "Standard", nights: Int32(3), rate: 2500 }
  ]
});
// Tip: Int32(2) (or NumberInt(2)) ensures BSON type "int" in mongosh.""",
                    ),
                ),
                (
                    "Invalid inserts ❌",
                    code(
                        "js",
                        """// 1. Fails: nights is 0 (must be >= 1)
db.bookings.insertOne({
  booking_id: "B202",
  status: "Pending",
  guest: { name: "Raj", email: "raj@gmail.com" },
  rooms: [{ type: "Deluxe", nights: Int32(0), rate: 4000 }]
});

// 2. Fails: rate is 0 (exclusiveMinimum: true rejects 0!)
db.bookings.insertOne({
  booking_id: "B203",
  status: "Pending",
  guest: { name: "Raj", email: "raj@gmail.com" },
  rooms: [{ type: "Deluxe", nights: Int32(1), rate: 0 }]
});

// 3. Fails: rooms is empty (violates minItems: 1)
db.bookings.insertOne({
  booking_id: "B204",
  guest: { name: "Raj", email: "raj@gmail.com" },
  rooms: []
});

// 4. Fails: status not in enum
db.bookings.insertOne({
  booking_id: "B205",
  status: "Booked",
  guest: { name: "Raj", email: "raj@gmail.com" },
  rooms: [{ type: "Deluxe", nights: Int32(1), rate: 2500 }]
});""",
                    ),
                ),
                (
                    "Bonus: total bill aggregation",
                    code(
                        "js",
                        """// Common part (b) follow-up: calculate total bill per booking!
db.bookings.aggregate([
  { $unwind: "$rooms" },
  {
    $group: {
      _id: "$booking_id",
      guest: { $first: "$guest.name" },
      total_bill: {
        $sum: { $multiply: ["$rooms.nights", "$rooms.rate"] }
      }
    }
  }
]);
// B201 (Neha) -> 2*4000 + 3*2500 = 8000 + 7500 = 15500""",
                    ),
                ),
            ]
        )
        + call(
            "tip",
            "Two viva points examiners love",
            """<p><b>1. <code>minimum: 0, exclusiveMinimum: true</code>:</b> MongoDB's <code>$jsonSchema</code> uses JSON Schema Draft-04 rules, so <code>exclusiveMinimum</code> is a <b>boolean</b> paired with <code>minimum: 0</code> — this rejects <code>0</code> and negative numbers while allowing <code>0.01</code>, <code>2500</code>, etc.<br>
<b>2. <code>bsonType: "int"</code> vs <code>"number"</code>:</b> <code>"int"</code> allows only 32-bit integers (use <code>Int32(2)</code> / <code>NumberInt(2)</code> in <code>mongosh</code>); <code>"number"</code> is MongoDB's shorthand for <code>["double", "int", "long", "decimal"]</code>.</p>""",
        )
        + quiz(
            "What happens if you insert <code>rate: 0</code> when the schema has <code>minimum: 0, exclusiveMinimum: true</code>?",
            [
                "It succeeds because 0 is equal to minimum",
                "It is REJECTED because exclusiveMinimum: true means strictly greater than 0",
                "MongoDB silently changes rate to 1",
            ],
            1,
            "<code>exclusiveMinimum: true</code> turns <code>rate &gt;= 0</code> into <code>rate &gt; 0</code>, so <code>0</code> fails validation.",
        ),
    )

    b += block(
        "paper-steps",
        "📝 How to score full marks on validator questions",
        grid(
            [
                ("1️⃣", "Wrap correctly", "Always write <code>db.createCollection(\"col\", { validator: { $jsonSchema: { bsonType: \"object\", ... } } })</code>."),
                ("2️⃣", "Top-level required", "List every field that MUST exist right under the root <code>required: [...]</code>."),
                ("3️⃣", "Nested objects", "Repeat <code>bsonType: \"object\", required: [...], properties: {...}</code> inside each embedded doc."),
                ("4️⃣", "Arrays of docs", "Use <code>bsonType: \"array\", minItems: 1, items: { bsonType: \"object\", ... }</code>."),
            ]
        ),
    )
    return b
