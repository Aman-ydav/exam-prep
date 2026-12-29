from lib import *
import django_outputs

D = django_outputs.get()


def d5():
    b = hero("Django · Lesson 5", "Models, migrations, ORM and admin",
             "A <b>model</b> describes your data. Django turns it into a database table and lets you read and change rows using plain Python - no SQL needed. That Python-to-database translator is called the <b>ORM</b>.")

    b += block("model", "🥫 A model = a table", """<p>One Python <b>class</b> = one table. One <b>attribute</b> = one column. One <b>object</b> = one row.</p>""" + code("python", src("django_restaurant/orders/models.py"), "orders/models.py") + table(
        ["Field", "Stores", "Needs"], [["<code>CharField</code>", "short text", "<code>max_length</code>"], ["<code>TextField</code>", "long text", ""], ["<code>IntegerField</code> / <code>PositiveIntegerField</code>", "whole numbers (positive only)", ""],
                                      ["<code>FloatField</code> / <code>DecimalField</code>", "decimals (Decimal = exact, for money)", "Decimal: <code>max_digits</code>, <code>decimal_places</code>"], ["<code>BooleanField</code>", "True / False", ""], ["<code>DateField</code> / <code>DateTimeField</code>", "date / date and time", "<code>auto_now_add=True</code> fills it when created"],
                                      ["<code>EmailField</code>", "email (checked)", ""], ["<code>ForeignKey</code>", "link to another model's row", "<code>on_delete</code>"]]) + "<h3>Useful field options</h3>" + table(["Option", "Meaning"], [
        ["<code>default=...</code>", "value if none given"], ["<code>null=True</code>", "the database may store 'nothing'"], ["<code>blank=True</code>", "the form may leave it empty"], ["<code>unique=True</code>", "no duplicates"], ["<code>choices=[(...)]</code>", "only these values (drop-down)"]]) +
        call("simple", "Every model gets an id", "<p>Django adds <code>id</code> (the primary key, 1, 2, 3 …) automatically. <code>__str__</code> decides how an object is <b>printed</b> (in admin and the shell).</p>"))

    b += block("migrations", "🚚 Migrations - how the table gets built", """<p>Changing <code>models.py</code> does <b>not</b> change the database. Two commands do:</p>""" + stepper([
        ("✍️", "Edit models.py", "You add a model or a field.", None), ("📋", "makemigrations", "Django <b>writes a plan</b> - a small Python file in <code>migrations/</code> (e.g. <code>0001_initial.py</code>).", None),
        ("🏗️", "migrate", "Django <b>runs the plan</b> on the database: creates or alters the tables.", None), ("✅", "Table exists", "Now you can save and read data.", None)]) + code("bash", """python manage.py makemigrations          # write the plan
python manage.py migrate                 # build it
python manage.py showmigrations          # see which plans are applied
python manage.py sqlmigrate orders 0001  # peek at the SQL Django will run""") +
        call("bad", "The 2 classic mistakes", "<p><b>1.</b> Changing a model and forgetting <code>makemigrations</code> + <code>migrate</code> → error <i>no such table / no such column</i>. <b>2.</b> The app is missing from <code>INSTALLED_APPS</code> → <i>'No changes detected'</i>.</p>"))

    b += block("shell", "🐚 The Django shell - insert, update, delete", """<p><code>python manage.py shell</code> opens a Python prompt where you can use your models. Real results from our practice data are shown.</p>""" + code("python", """from orders.models import Customer, Order, Restaurant

# CREATE
r = Restaurant.objects.create(name="Test Cafe", city="Pune")     # makes + saves one row
# (or)  r = Restaurant(name="Test Cafe", city="Pune");  r.save()

# READ
Order.objects.count()                                  # how many rows
Restaurant.objects.get(pk=1)                           # exactly one (error if none or many)
Order.objects.filter(status="Cancelled")               # many (a QuerySet)

# UPDATE
r.name = "Test Cafe 2"
r.save()                                               # save the change
Order.objects.filter(pk=1).update(status="Delivered")  # change without loading

# DELETE
r.delete()""") + f"""<div class="out">{D["N"]}   ← created (id and printed name)
{D["O"]}   ← after update
{D["L"]}   ← rows changed by update()
{D["P"]}   ← rows deleted</div>""")

    b += block("orm", "🔍 The ORM - asking questions", table(["Question", "ORM (Python)", "Real result"], [
        ["How many orders?", "<code>Order.objects.count()</code>", D["A"]], ["How many cancelled?", "<code>Order.objects.filter(status=\"Cancelled\").count()</code>", D["B"]],
        ["Amount at least 900", "<code>Order.objects.filter(amount__gte=900)</code>", D["C"]], ["Food contains 'biryani'", "<code>filter(food_item__icontains=\"biryani\").count()</code>", D["D"]],
        ["Cancelled <b>or</b> amount ≥ 900", "<code>filter(Q(status=\"Cancelled\") | Q(amount__gte=900)).count()</code>", D["J"]], ["Delhi and amount ≥ 500 (ids)", "<code>filter(restaurant__city=\"Delhi\", amount__gte=500)</code>", D["I"]],
        ["Orders in January", "<code>filter(order_date__range=[\"2026-01-01\", \"2026-01-31\"]).count()</code>", D["M"]]]) + """<h3>Filters (the double underscore)</h3>""" + table(["Write", "Means"], [
        ["<code>amount__gt=500</code> / <code>__gte</code> / <code>__lt</code> / <code>__lte</code>", "greater / greater-or-equal / less / less-or-equal"], ["<code>food_item__icontains=\"bir\"</code>", "contains the text (ignore capital letters)"], ["<code>city__in=[\"Delhi\",\"Mumbai\"]</code>", "is one of"],
        ["<code>order_date__year=2026</code>", "date part"], ["<code>restaurant__city=\"Delhi\"</code>", "<b>follow a link</b>: the order's restaurant's city"]]) + "<h3>Sort, slice, pick fields</h3>" + code("python", """Order.objects.order_by("-amount")[:3]          # top 3 by amount ("-" = high to low)
Order.objects.exclude(status="Cancelled")      # everything except
Order.objects.values("food_item", "amount")    # only these columns (dictionaries)
Order.objects.first()                          # first row (or None)""") + "<h3>Totals and groups</h3>" + code("python", """from django.db.models import Sum, Avg, Count

Order.objects.aggregate(total=Sum("amount"), average=Avg("amount"))     # one answer for ALL rows
(Order.objects.exclude(status="Cancelled")
      .values("restaurant__name")                  # 'group by restaurant'
      .annotate(revenue=Sum("amount"))             # add a calculated column to each group
      .order_by("-revenue")[:3])                   # top 3""") + out(D["F"] + "\n" + D["E"]) +
        call("simple", "aggregate vs annotate", "<p><b>aggregate</b> = one number for the whole table. <b>annotate</b> = one number <b>per group/row</b>. The pair <code>.values(...).annotate(...)</code> is Django's <code>GROUP BY</code> - the same job as MongoDB's <code>$group</code>.</p>") +
        quiz("Which gives the SUM per restaurant?", ["Order.objects.aggregate(Sum('amount'))", "Order.objects.values('restaurant__name').annotate(Sum('amount'))", "Order.objects.count()"], 1, "<code>values()</code> chooses the group, <code>annotate()</code> calculates for each group."))

    b += block("fk", "🔗 Relationships - Foreign keys", """<p>A <b>ForeignKey</b> says 'this order belongs to one customer'. Many orders → one customer (<b>one-to-many</b>).</p>
<div class="pairs"><div class="docbox"><b>Customer</b><br>id 1 · Aman<br>id 2 · Riya</div><div class="docbox"><b>Order</b><br>1 · <span class="ref">customer → 1</span><br>2 · <span class="ref">customer → 1</span><br>3 · <span class="ref">customer → 2</span></div></div>""" + code("python", """customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="orders")""") + table(["Part", "Meaning"], [
        ["<code>Customer</code>", "the model it points to"], ["<code>on_delete=CASCADE</code>", "if the customer is deleted, <b>delete their orders too</b>"], ["<code>related_name=\"orders\"</code>", "the name for going <b>backwards</b>: <code>customer.orders.all()</code>"]]) + "<h3>Going forward and backward</h3>" +
        code("python", """order = Order.objects.get(pk=1)
order.restaurant.name              # FORWARD: from the order to its restaurant
order.restaurant.city
aman = Customer.objects.get(name="Aman")
aman.orders.count()                # BACKWARD: all orders of Aman (uses related_name)
aman.orders.all()""") + out(f"{D['H']}   ← restaurant name | city of order 1\n{D['G']}   ← Aman's order count | two of them") + "<h3>on_delete choices</h3>" + table(["Value", "When the parent is deleted..."], [
            ["<code>CASCADE</code>", "children are deleted too"], ["<code>PROTECT</code>", "deleting is <b>refused</b> while children exist"], ["<code>SET_NULL</code>", "the link becomes empty (needs <code>null=True</code>)"], ["<code>SET_DEFAULT</code>", "the link becomes the default value"], ["<code>DO_NOTHING</code>", "nothing (can break the database)"]]) +
        call("tip", "Other relations", "<p><code>OneToOneField</code> = exactly one ↔ one (user ↔ profile). <code>ManyToManyField</code> = many ↔ many (students ↔ courses); Django makes the middle table for you.</p>"))

    b += block("admin", "🧑‍💼 Django Admin - a free control panel", """<p>Admin is a ready-made website where you can add, edit and delete your data. You get it for almost nothing:</p>""" + code("bash", """python manage.py createsuperuser        # asks for username, email, password
python manage.py runserver              # then open http://127.0.0.1:8000/admin/""") + code("python", src("django_restaurant/orders/admin.py"), "orders/admin.py") + table(["ModelAdmin option", "Does"], [["<code>list_display</code>", "columns shown in the list"], ["<code>list_filter</code>", "filter box on the right"], ["<code>search_fields</code>", "search box (use <code>customer__name</code> to search through a link)"]]) +
        "<h3>Users, groups and permissions</h3>" + stepper([("👤", "Users", "In admin → <b>Users</b> → Add. Tick <b>Staff status</b> to allow admin login.", None), ("👥", "Groups", "A group is a <b>bundle of permissions</b> (e.g. 'Cashiers'). Add users to the group.", None),
        ("🔑", "Permissions", "Each model gets 4: <b>add, change, delete, view</b>. Give a group only what it needs.", None), ("👑", "Superuser", "Has <b>every</b> permission automatically.", None)]) +
        call("warn", "Admin shows nothing?", "<p>You must <b>register</b> the model in <code>admin.py</code> (<code>admin.site.register(Order)</code>) and have run <code>migrate</code>.</p>"))

    b += block("db", "🗄️ Database configuration", """<p>Django uses <b>SQLite</b> (a single file) by default - perfect for exams. To use another database change <code>DATABASES</code> in <code>settings.py</code>:</p>""" + tabs([
        ("SQLite (default)", code("python", """DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}""")), ("MySQL", code("python", """# pip install mysqlclient      and create the database restaurant_db in MySQL first
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.mysql",
        "NAME": "restaurant_db",
        "USER": "root",
        "PASSWORD": "your_password",
        "HOST": "127.0.0.1",
        "PORT": "3306",
    }
}""")), ("PostgreSQL", code("python", """# pip install psycopg2-binary
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "restaurant_db",
        "USER": "postgres",
        "PASSWORD": "your_password",
        "HOST": "127.0.0.1",
        "PORT": "5432",
    }
}"""))]) + "<p>After changing it, run <code>python manage.py migrate</code> to build the tables in the new database. <code>python manage.py dbshell</code> opens that database's own prompt.</p>")
    return b


def d6():
    b = hero("Django · Lesson 6", "Cookies, sessions, users and login",
             "The web has a bad memory: every request starts fresh. <b>Cookies</b> and <b>sessions</b> give a website a memory, and <b>login</b> builds on top of them.")

    b += block("memory", "🧠 Cookies vs sessions", stepper([
        ("🧑", "First visit", "You open the site. The server knows nothing about you.", None), ("🎟️", "Server issues a ticket", "Django makes a <b>session</b> (a private notebook page for you, stored on the server) and sends back a small <b>cookie</b> holding only the ticket number (<code>sessionid</code>).", None),
        ("🍪", "Browser keeps the cookie", "Your browser sends that cookie with <b>every</b> later request.", None), ("📒", "Server finds your page", "Django reads the ticket number, opens <b>your</b> notebook page and knows who you are and what you did.", None)]) + table(["", "Cookie", "Session"], [
        ["Stored where?", "in the <b>browser</b>", "on the <b>server</b> (Django: database table <code>django_session</code>)"], ["Safe for secrets?", "No - the user can see/change it", "Yes - the browser only has an id"], ["Size", "small (about 4 KB)", "as big as needed"], ["Use for", "theme, language, small hints", "login, shopping cart, visit counter"]]))

    b += block("code", "🍪 Using them in code", code("python", """# ----- SESSIONS -----
def dashboard(request):
    request.session["visits"] = request.session.get("visits", 0) + 1   # like a dictionary
    ...
request.session.set_expiry(300)       # forget after 300 seconds
request.session.flush()               # delete everything (used on logout)

# ----- COOKIES -----
def set_theme(request):
    response = HttpResponse("Theme saved")
    response.set_cookie("theme", "dark", max_age=3600)   # send a cookie for 1 hour
    return response

def read_theme(request):
    theme = request.COOKIES.get("theme", "light")        # read the cookie (default 'light')
    return HttpResponse(f"Your theme is {theme}")""") + call("simple", "Already working in our project", "<p>The practice dashboard counts visits with <code>request.session['visits']</code>. Open the page twice - the number goes up. Close the browser or clear cookies, and it restarts. That is a session!</p>") +
        quiz("Where does Django store session DATA (by default)?", ["Inside the browser cookie", "In the database on the server", "In the URL"], 1, "Only the <b>session id</b> is in the cookie. The data stays on the server (table <code>django_session</code>)."))

    b += block("users", "👤 Users", """<p>Django already has a <b>User</b> model (username, password, email, ...). Passwords are stored <b>scrambled</b> (hashed) - never as plain text.</p>""" + code("python", """from django.contrib.auth.models import User

User.objects.create_user("riya", password="pass12345")       # password is hashed automatically
u = User.objects.get(username="riya")
u.check_password("pass12345")        # True
u.set_password("newpass456"); u.save()
# an admin user:   python manage.py createsuperuser""") + call("warn", "Do not do this", "<p><code>User(username='a', password='123').save()</code> stores the password as <b>plain text</b> - login will fail. Always use <code>create_user</code> or <code>set_password</code>.</p>"))

    b += block("login", "🔐 Login and logout", """<p>Easiest way: use Django's ready-made views. <b>Three small steps:</b></p>""" + stepper([
        ("1️⃣", "Add the built-in URLs", "In project <code>urls.py</code>: <code>path('accounts/', include('django.contrib.auth.urls'))</code>. You now have <code>/accounts/login/</code> and <code>/accounts/logout/</code>.", None),
        ("2️⃣", "Write the login template", "Create <code>templates/registration/login.html</code> with a POST form and <code>{% csrf_token %}</code>.", None), ("3️⃣", "Say where to go next", "In <code>settings.py</code>: <code>LOGIN_REDIRECT_URL</code> and <code>LOGOUT_REDIRECT_URL</code>.", None)]) +
        code("django", """{# orders/templates/registration/login.html #}
{% extends "orders/base.html" %}
{% block content %}
<h2>Login</h2>
<form method="post">
  {% csrf_token %}
  {{ form.as_p }}
  <button type="submit">Login</button>
</form>
{% endblock %}""") + code("python", """# settings.py
LOGIN_URL = "login"                 # where @login_required sends strangers
LOGIN_REDIRECT_URL = "dashboard"    # after a successful login
LOGOUT_REDIRECT_URL = "dashboard"   # after logout""") + "<p>Logout must be a <b>POST</b> (a small form with a button) in modern Django:</p>" + code("django", """{% if user.is_authenticated %}
  <form method="post" action="{% url 'logout' %}">
    {% csrf_token %}<button>Logout ({{ user.username }})</button>
  </form>
{% else %}
  <a href="{% url 'login' %}">Login</a>
{% endif %}""") + "<h3>Or write the login view yourself</h3>" + code("python", """from django.contrib.auth import authenticate, login, logout

def my_login(request):
    error = None
    if request.method == "POST":
        user = authenticate(request, username=request.POST["username"], password=request.POST["password"])
        if user is not None:          # None = wrong username or password
            login(request, user)      # remember this user in the session
            return redirect("dashboard")
        error = "Wrong username or password"
    return render(request, "registration/login.html", {"error": error})

def my_logout(request):
    logout(request)                   # forget the user
    return redirect("login")"""))

    b += block("protect", "🚧 Protecting views", code("python", """from django.contrib.auth.decorators import login_required, permission_required

@login_required                          # strangers are sent to LOGIN_URL?next=/add/
def add_order(request): ...

@permission_required("orders.add_order", raise_exception=True)   # needs the 'add order' permission
def add_order_staff(request): ..."""
                                                  ) + code("django", """{% if perms.orders.add_order %}<a href="{% url 'add_order' %}">Add order</a>{% endif %}""") + table(["Tool", "Use"], [
        ["<code>@login_required</code>", "view only for logged-in users"], ["<code>request.user.is_authenticated</code>", "check in Python"], ["<code>user.is_authenticated</code> (template)", "show/hide parts of a page"], ["<code>@permission_required</code>", "view only for users with a permission"]]) +
        call("tip", "Sign up page (bonus)", "<p><code>UserCreationForm</code> gives you a ready register form: <code>form = UserCreationForm(request.POST or None); if form.is_valid(): form.save(); return redirect('login')</code>.</p>") +
        quiz("What does <code>@login_required</code> do for a visitor who is NOT logged in?", ["Shows the page anyway", "Redirects to the login page", "Deletes the session"], 1, "They are redirected to <code>LOGIN_URL</code> with <code>?next=</code> so they come back after logging in."))
    return b


def d7():
    b = hero("Django · Lesson 7", "The exam question - solved the Django way",
             "The same restaurant dashboard, built as a real Django website. Every line here comes from a project that was <b>run and tested</b> (8 automatic tests pass). First the plan, then the code, then the paper strategy.")

    b += block("map", "🗺️ Step 1 - What is the question asking?", """<p>Each task becomes a <b>view</b> (or part of one) and some <b>template</b> lines. You already solved these with MongoDB; here is the translation:</p>""" + table(
        ["#", "Task", "In Django you write...", "Where"], [
            ["1", "Top 3 restaurants by revenue", "<code>.exclude(...).values(...).annotate(Sum).order_by(\"-revenue\")[:3]</code>", "view <code>dashboard</code>"], ["2", "Minimum amount filter", "<code>request.GET.get(\"min\")</code> + <code>filter(amount__gte=min)</code> + a small GET form", "view + template"],
            ["3", "Most popular food item", "<code>values(\"food_item\").annotate(Sum(\"quantity\")).first()</code>", "view <code>dashboard</code>"], ["4", "% cancelled", "two <code>count()</code>s and a division", "view <code>dashboard</code>"],
            ["5", "City-wise sales chart", "group by <code>restaurant__city</code>; draw bars with HTML <code>&lt;div&gt;</code> widths", "view + template"], ["6", "Customer-wise history", "URL <code>customer/&lt;int:id&gt;/</code> + <code>customer.orders.all()</code>", "own view + template"],
            ["7", "Export filtered orders to CSV", "<code>HttpResponse(content_type=\"text/csv\")</code> + <code>csv.writer</code>", "own view"], ["8", "Add new order (form)", "<code>ModelForm</code> + POST → <code>save()</code> → redirect", "own view + template"]]) +
        call("paper", "Schema given vs not given", "<p>If the models are <b>given</b>, copy them exactly. If not, use the same <b>underline-the-nouns</b> trick (Lesson 3 of MongoDB): <code>Restaurant(name, city)</code>, <code>Customer(name)</code>, <code>Order(customer, restaurant, food_item, quantity, amount, status, order_date)</code>. A table of orders → <b>three models</b> joined by foreign keys.</p>"))

    b += block("order", "✍️ Step 2 - The order to write on paper", stepper([
        ("1️⃣", "models.py", "The schema. Get this right and the rest is easy. (5-8 min)", None), ("2️⃣", "migrate + admin", "<code>makemigrations</code>, <code>migrate</code>, register models in <code>admin.py</code>, add 3-4 rows by hand. (5 min)", None),
        ("3️⃣", "urls.py", "List the 4 addresses. (3 min)", None), ("4️⃣", "views.py", "dashboard (tasks 1-5), customer_history, export_csv, add_order. (25 min)", None),
        ("5️⃣", "templates", "base.html + dashboard.html + two small pages. Keep HTML plain. (15 min)", None), ("6️⃣", "forms.py + run", "ModelForm with one validation. Run and check. (10 min)", None)]) +
        call("simple", "Skip to save time", "<p>CSS styling, login (unless asked), and fancy admin options. They are <b>bonus</b>. Logic and structure give the marks.</p>"))

    b += block("code", "💻 Step 3 - The code", tabs([
        ("models.py", code("python", src("django_restaurant/orders/models.py"))), ("admin.py", code("python", src("django_restaurant/orders/admin.py"))), ("forms.py", code("python", src("django_restaurant/orders/forms.py"))),
        ("urls.py", code("python", "# orders/urls.py\n" + src("django_restaurant/orders/urls.py")) + code("python", "# restaurant_site/urls.py\n" + src("django_restaurant/restaurant_site/urls.py"))),
        ("views.py", code("python", src("django_restaurant/orders/views.py"))), ("dashboard.html", code("django", src("django_restaurant/orders/templates/orders/dashboard.html"))),
        ("other templates", code("django", "{# customer_history.html #}\n" + src("django_restaurant/orders/templates/orders/customer_history.html")) + code("django", "{# add_order.html #}\n" + src("django_restaurant/orders/templates/orders/add_order.html")))]) +
        call("tip", "Read views.py like a story", "<p><code>dashboard</code> collects five answers (top 3, popular, cancelled %, city sales, filtered list) and hands them to the template in <b>one dictionary</b> called <code>context</code>. The template only <i>shows</i>; the view <i>thinks</i>.</p>"))

    b += block("run", "🏃 Step 4 - Run it yourself", """<p>The finished project is in <code>practice/django_restaurant/</code>. Open a terminal there:</p>""" + code("bash", """pip install django
python manage.py migrate                 # build the tables
python manage.py seed_orders             # 40 practice orders (same data as the MongoDB practice)
python manage.py createsuperuser         # only needed for /admin/ and the Add-order page
python manage.py runserver               # open http://127.0.0.1:8000/
python manage.py test                    # runs the 8 automatic tests""") + """<h3>What you should see</h3>""" + table(["Task", "Real answer on the practice data"], [["1. Top 3", "Spice Garden ₹3920 · Biryani House ₹3900 · Tandoori Nights ₹2850"], ["3. Popular food", "Veg Biryani (17 plates)"], ["4. Cancelled", "22.5%"],
                                                                                                                                        ["5. City sales", "Delhi 5660 · Hyderabad 3900 · Mumbai 3620 · Bengaluru 540"], ["2. Filter ≥ 300", "26 orders (and the CSV link exports the same 26)"]]) +
        call("simple", "Same answers as MongoDB", "<p>Both practices use the <b>same 40 orders</b>, so the answers match. If your Django and MongoDB answers differ, a query has a mistake - a great self-check!</p>"))

    b += block("follow", "🎲 Step 5 - Follow-up questions", tabs([
        ("Orders of a city", code("python", 'Order.objects.filter(restaurant__city="Delhi")') + out(f"Delhi orders with amount ≥ 500 → ids {D['I']}")),
        ("Search food", code("python", 'Order.objects.filter(food_item__icontains="biryani")') + out(f"matches: {D['D']}")),
        ("Average order", code("python", 'from django.db.models import Avg, Sum\nOrder.objects.aggregate(total=Sum("amount"), average=Avg("amount"))') + out(D["F"])),
        ("Cancel an order", code("python", 'Order.objects.filter(pk=1).update(status="Cancelled")')),
        ("Delete an order", code("python", 'Order.objects.get(pk=2).delete()')),
        ("Orders in a month", code("python", 'Order.objects.filter(order_date__range=["2026-01-01", "2026-01-31"])') + out(f"January orders: {D['M']}")),
        ("A detail page", code("python", "# urls.py\npath('order/<int:pk>/', views.order_detail, name='order_detail'),\n\n# views.py\ndef order_detail(request, pk):\n    order = get_object_or_404(Order, pk=pk)\n    return render(request, 'orders/order_detail.html', {'order': order})"))]))

    b += block("plan", "⏱️ Step 6 - Your 90 minutes", """<div class="exam-timer" data-plan='[{"m":10,"t":"Read + models","d":"underline nouns, write the 3 models","c":"#1b6fa8"},{"m":10,"t":"Migrate + admin","d":"makemigrations, migrate, register, a few rows","c":"#0a8f4e"},{"m":10,"t":"URLs","d":"4 addresses + include","c":"#6366f1"},{"m":25,"t":"Views","d":"dashboard tasks 1-5, history, export, add","c":"#0ea5e9"},{"m":15,"t":"Templates","d":"base, dashboard, forms with csrf_token","c":"#f59e0b"},{"m":10,"t":"Dry run","d":"trace one request; check names and commas","c":"#ef4444"},{"m":10,"t":"Viva notes","d":"one reason per file","c":"#8b5cf6"}]'>
<div class="clock">1:30:00</div><div class="timeline"></div><p class="now mini"></p><p><button class="btn start">▶ Start</button> <button class="btn ghost reset">Reset</button></p></div>""" +
        call("paper", "Viva story (say this)", "<p>'The <b>model</b> defines the tables. The <b>URL</b> sends the address to a <b>view</b>. The view uses the <b>ORM</b> to ask the database, puts the answers in a dictionary and calls <b>render</b>. The <b>template</b> shows them. For the form I used a <b>ModelForm</b> with <code>csrf_token</code>, validated it, saved, and redirected.'</p>"))
    return b


def d8():
    b = hero("Django · Lesson 8", "Viva questions - with simple answers",
             "Click a question to reveal the answer. Use the filters to study one unit at a time. Say answers in <b>your own words</b>.")
    qs = [
        ("basics", "What is Django?", "A free Python framework for building websites quickly. It comes with many things ready: database tools, admin, forms, security."),
        ("basics", "What is MVT?", "Model (data), View (logic), Template (HTML pages). Django's version of MVC."),
        ("basics", "Project vs app?", "A project is the whole website with its settings. An app is one feature inside it. A project can have many apps."),
        ("basics", "What does manage.py do?", "It is a command-line helper for the project: runserver, migrate, makemigrations, shell, test, createsuperuser."),
        ("basics", "What is settings.py?", "The configuration file: installed apps, database, templates, DEBUG, static files, security keys."),
        ("basics", "What is a virtual environment? Why use it?", "A private folder of Python packages for one project, so different projects do not clash."),
        ("basics", "What is the default database?", "SQLite - a single file, db.sqlite3. No setup needed."),
        ("urls", "What is a view?", "A Python function (or class) that receives a request and returns a response."),
        ("urls", "What does urls.py do?", "It maps addresses to views using <code>path()</code>. <code>include()</code> lets an app have its own urls.py."),
        ("urls", "Why give URLs a name?", "So you can use <code>{% url 'name' %}</code> and <code>redirect('name')</code> and never hard-code addresses."),
        ("urls", "path() vs re_path()?", "<code>path</code> is simple (<code>&lt;int:id&gt;</code>). <code>re_path</code> uses regular expressions for custom patterns."),
        ("urls", "GET vs POST?", "GET reads data and shows values in the address. POST sends data in the body to save or change something."),
        ("urls", "How do you handle a missing page?", "<code>get_object_or_404()</code> or <code>raise Http404</code>; and a custom <code>404.html</code> when DEBUG is False."),
        ("urls", "render vs redirect vs HttpResponse?", "<code>HttpResponse</code> sends raw text. <code>render</code> fills a template and sends HTML. <code>redirect</code> sends the browser to another URL."),
        ("templates", "What is the Django Template Language?", "Mini-language inside HTML: <code>{{ variable }}</code>, <code>{% tags %}</code>, filters like <code>|upper</code>, comments <code>{# #}</code>."),
        ("templates", "What is template inheritance?", "A base template holds the common frame with <code>{% block %}</code>s. Child templates use <code>{% extends %}</code> and fill the blocks."),
        ("templates", "How do you pass data to a template?", "Put it in a dictionary (context) as the third argument of <code>render</code>."),
        ("templates", "What are some template tags?", "<code>for</code>, <code>if</code>, <code>url</code>, <code>include</code>, <code>extends</code>, <code>block</code>, <code>load</code>, <code>static</code>, <code>csrf_token</code>."),
        ("templates", "How do you debug a Django app?", "Read the debug error page (DEBUG=True), use print() or breakpoint(), run <code>manage.py check</code>, use logging."),
        ("templates", "How do you test in Django?", "Write TestCase classes in tests.py using the test client, then run <code>python manage.py test</code>. It uses a temporary database."),
        ("forms", "What is CSRF? How does Django protect you?", "A bad site tricks your logged-in browser into sending a request. Django puts a secret token in each POST form (<code>{% csrf_token %}</code>) and rejects POSTs without it."),
        ("forms", "Form vs ModelForm?", "<code>Form</code>: you define the fields. <code>ModelForm</code>: fields are built from a model and <code>save()</code> stores it."),
        ("forms", "How do you validate form data?", "Field rules (max_length...), <code>clean_&lt;field&gt;()</code> for one field, <code>clean()</code> for several. <code>is_valid()</code> runs them."),
        ("forms", "Why redirect after a POST?", "So that pressing Refresh does not send the form again and create a duplicate. (Post/Redirect/Get.)"),
        ("models", "What is a model?", "A Python class that describes a database table. Each attribute is a column."),
        ("models", "What are migrations?", "Files that record changes to models. <code>makemigrations</code> creates them; <code>migrate</code> applies them to the database."),
        ("models", "What is the ORM?", "Object-Relational Mapper: you use Python objects and methods; Django writes the SQL."),
        ("models", "filter() vs get() vs exclude()?", "<code>filter</code>: all matches (QuerySet). <code>get</code>: exactly one (error if 0 or many). <code>exclude</code>: everything except matches."),
        ("models", "aggregate vs annotate?", "<code>aggregate</code> = one result for the whole table. <code>annotate</code> = a calculated value for each group/row."),
        ("models", "What is a ForeignKey? What is on_delete?", "A link from many rows to one row of another model. <code>on_delete</code> says what happens to the many-side when the one-side is deleted (CASCADE, PROTECT, SET_NULL...)."),
        ("models", "What is related_name?", "The name used to go backwards from the one-side to the many-side, e.g. <code>customer.orders.all()</code>."),
        ("models", "What is Django admin?", "An automatic control panel to manage data. You register models in admin.py and log in with a superuser."),
        ("models", "How do groups and permissions work?", "Each model has add/change/delete/view permissions. A group bundles permissions; users in the group get them. Superusers have all."),
        ("models", "How do you connect another database (MySQL)?", "Install its driver (mysqlclient), change <code>DATABASES</code> (ENGINE, NAME, USER, PASSWORD, HOST, PORT) and run <code>migrate</code>."),
        ("auth", "Cookie vs session?", "Cookie: small data stored in the browser. Session: data stored on the server; the browser keeps only a session-id cookie."),
        ("auth", "How do you log a user in?", "<code>authenticate()</code> checks the username and password; <code>login(request, user)</code> remembers the user in the session."),
        ("auth", "How do you protect a view?", "<code>@login_required</code> (or <code>LoginRequiredMixin</code>); for permissions <code>@permission_required</code>."),
        ("auth", "How are passwords stored?", "As a hash (scrambled one-way), never plain text. Use <code>create_user</code> / <code>set_password</code>."),
        ("code", "Explain your dashboard view.", "'It gets the data with ORM queries - top 3 with values+annotate+Sum, popular food, cancelled %, city sales - puts them in a dictionary and renders the template.'"),
        ("code", "How does your CSV export work?", "'I return an <code>HttpResponse</code> with content type text/csv and write rows with <code>csv.writer</code>. The same filter function is reused.'"),
        ("code", "How does the min-amount filter work?", "'A GET form sends <code>?min=300</code>. The view reads <code>request.GET</code> and filters with <code>amount__gte</code>.'"),
    ]
    cats = [("all", "All"), ("basics", "Unit 1 · Basics"), ("urls", "Unit 2 · Views/URLs"), ("templates", "Unit 3 · Templates"), ("forms", "Unit 4 · Forms"), ("models", "Unit 5 · Models/Admin"), ("auth", "Unit 6 · Auth"), ("code", "My code")]
    b += block("qs", "🗣️ Practise out loud", '<div class="filters">' + "".join(f'<button data-f="{k}">{t}</button>' for k, t in cats) + "</div>" + "".join(qa(c, q, a) for c, q, a in qs) +
               call("paper", "Viva tip", "<p>Draw the request journey: <b>Browser → urls.py → view → model/database → template → browser</b>. If you can draw and explain it, you can answer almost anything.</p>"))
    return b
