from lib import *
import django_outputs

D = django_outputs.get()


def d1():
    b = hero("Django · Lesson 1", "Setup and project structure",
             "Django is a Python toolkit that builds websites. Think of it as a <b>ready-made restaurant kitchen</b>: you bring the recipes (your code), Django gives the stoves, fridges and waiters.")

    b += block("what", "🍽️ What is Django? (the restaurant story)", """
<p>Every time someone opens a page, Django does the same journey. Press <b>Play</b> and follow one request:</p>""" + stepper([
        ("🧑", "Customer (browser)", "Someone types <code>/customer/3/</code>. The browser sends a <b>request</b>.", None),
        ("🛎️", "Waiter (urls.py)", "<code>urls.py</code> reads the address and decides <b>which chef</b> should cook this.", None),
        ("👨‍🍳", "Chef (view)", "A <b>view</b> is a Python function that does the work: reads the request, gets data, decides the answer.", None),
        ("🥫", "Pantry (model)", "If data is needed, the view asks the <b>model</b>, which talks to the database.", None),
        ("🍽️", "Plate (template)", "The <b>template</b> is the HTML page with holes. The view fills the holes with data.", None),
        ("📨", "Response", "The finished HTML goes back to the browser. The customer sees the page.", None)]) + """
<div class="callout simple"><div class="ic">💡</div><div><b class="t">MVT in one line</b><p>Django uses <b>M</b>odel - <b>V</b>iew - <b>T</b>emplate. Model = data, View = logic, Template = looks. (Other frameworks call it MVC.)</p></div></div>""")

    b += block("install", "🛠️ Install Python and Django", """<p>Do this once. A <b>virtual environment</b> (venv) is a private box for this project's packages, so projects never mix.</p>""" + code("bash", """python --version                 # need Python 3.10 or newer
python -m venv venv              # make the private box (named venv)
venv\\Scripts\\activate           # Windows   (Mac/Linux:  source venv/bin/activate)
pip install django               # install Django inside the box
django-admin --version           # prints the version -> success""") + call("simple", "Editor setup", "<p>Use <b>VS Code</b>: install the <i>Python</i> extension, press <kbd>Ctrl+Shift+P</kbd> → <i>Python: Select Interpreter</i> → choose the one inside <code>venv</code>. The prompt shows <code>(venv)</code> when the box is active.</p>"))

    b += block("create", "🏗️ Create a project and an app", code("bash", """django-admin startproject restaurant_site     # makes the project folder
cd restaurant_site
python manage.py startapp orders              # makes one app inside it
python manage.py runserver                    # start the test server
# open http://127.0.0.1:8000/  -> the Django rocket page""") + """
<div class="pairs"><div class="callout simple"><div class="ic">🏢</div><div><b class="t">Project</b><p>The <b>whole website</b>: settings, main URLs. You make <b>one</b>.</p></div></div>
<div class="callout simple"><div class="ic">🧱</div><div><b class="t">App</b><p>One <b>feature</b> of the website (orders, accounts, blog). One project can have <b>many</b> apps.</p></div></div></div>""" +
        call("warn", "Never forget", "<p>After <code>startapp</code>, <b>add the app's name to <code>INSTALLED_APPS</code></b> in <code>settings.py</code> (<code>'orders',</code>). Otherwise Django ignores its models and templates.</p>"))

    b += block("tree", "🗂️ Project structure - click any file", """<p>Click a file to see its job:</p>
<div class="tree">
<div data-info="<b>restaurant_site/</b> (outer folder) - just a container. Inside it you run all commands."> 📁 restaurant_site/</div>
<div class="ind1" data-info="<b>manage.py</b> - your remote control. You type <code>python manage.py &lt;command&gt;</code> to run the server, migrate, test, etc."> 🛠️ manage.py</div>
<div class="ind1" data-info="<b>restaurant_site/ (inner)</b> - the project's settings package."> 📁 restaurant_site/</div>
<div class="ind2" data-info="<b>settings.py</b> - the control panel: installed apps, database, templates, DEBUG, static files, time zone."> ⚙️ settings.py</div>
<div class="ind2" data-info="<b>urls.py</b> (project) - the main address book. It points addresses to apps using <code>include()</code>."> 🛎️ urls.py</div>
<div class="ind2" data-info="<b>wsgi.py / asgi.py</b> - connectors used when the site is deployed on a real web server. You rarely touch them."> 🔌 wsgi.py, asgi.py</div>
<div class="ind2" data-info="<b>__init__.py</b> - an empty file that tells Python 'this folder is a package'."> 📄 __init__.py</div>
<div class="ind1" data-info="<b>orders/</b> - one app. Everything about orders lives here."> 📁 orders/</div>
<div class="ind2" data-info="<b>models.py</b> - describes your data (one class = one database table)."> 🥫 models.py</div>
<div class="ind2" data-info="<b>views.py</b> - the chefs: Python functions that answer requests."> 👨‍🍳 views.py</div>
<div class="ind2" data-info="<b>urls.py</b> - NOT created automatically. You add it to list this app's addresses."> 🛎️ urls.py <i>(you create it)</i></div>
<div class="ind2" data-info="<b>admin.py</b> - tells Django admin which models to show."> 🧑‍💼 admin.py</div>
<div class="ind2" data-info="<b>apps.py</b> - the app's own settings (its name)."> 🔧 apps.py</div>
<div class="ind2" data-info="<b>tests.py</b> - automatic tests for this app."> ✅ tests.py</div>
<div class="ind2" data-info="<b>migrations/</b> - Django writes here the step-by-step history of your database changes."> 📜 migrations/</div>
<div class="ind2" data-info="<b>templates/orders/</b> - HTML pages. You create this folder yourself (inside the app, with the app's name again)."> 🖼️ templates/orders/ <i>(you create it)</i></div>
</div><div class="tree-info"></div>""")

    b += block("commands", "⌨️ manage.py commands you must know", table(["Command", "What it does"], [
        ["<code>python manage.py runserver</code>", "start the test website at 127.0.0.1:8000 (<kbd>Ctrl+C</kbd> stops it)"], ["<code>python manage.py startapp name</code>", "create a new app"],
        ["<code>python manage.py makemigrations</code>", "write down the model changes as a migration file"], ["<code>python manage.py migrate</code>", "apply the migrations - create/change the database tables"],
        ["<code>python manage.py createsuperuser</code>", "make an admin login"], ["<code>python manage.py shell</code>", "open a Python prompt with Django loaded (try queries)"],
        ["<code>python manage.py test</code>", "run all tests"], ["<code>python manage.py check</code>", "look for problems in the project"]]) +
        call("simple", "django-admin vs manage.py", "<p><code>django-admin</code> works anywhere (use it to <b>start</b> a project). <code>manage.py</code> sits inside the project and already knows its settings (use it for <b>everything after</b>).</p>"))

    b += block("settings", "⚙️ settings.py - the parts that matter", table(["Setting", "Meaning in plain words"], [
        ["<code>INSTALLED_APPS</code>", "the list of apps Django should use. <b>Add your app here.</b>"], ["<code>DATABASES</code>", "which database to use. Default: a file <code>db.sqlite3</code> (no setup needed)."],
        ["<code>DEBUG = True</code>", "development mode: shows detailed error pages. Must be <b>False</b> on a real website."], ["<code>ALLOWED_HOSTS</code>", "website addresses allowed to open the site (needed when DEBUG is False)."],
        ["<code>TEMPLATES</code>", "where to look for HTML files. <code>APP_DIRS: True</code> = look in each app's <code>templates</code> folder."], ["<code>STATIC_URL</code>", "web path for CSS/JS/images."],
        ["<code>SECRET_KEY</code>", "a private random string used for security. Never share it."], ["<code>TIME_ZONE</code>", "e.g. <code>'Asia/Kolkata'</code>."]]))

    b += block("hello", "👋 Your first page in 4 steps", """<p>Tick each step as you do it on your computer:</p>
<label class="check"><input type="checkbox" data-ck="d1-s1"><span>Add <code>'orders'</code> to <code>INSTALLED_APPS</code></span></label>
<label class="check"><input type="checkbox" data-ck="d1-s2"><span>Write a view in <code>orders/views.py</code></span></label>
<label class="check"><input type="checkbox" data-ck="d1-s3"><span>Create <code>orders/urls.py</code> and list the address</span></label>
<label class="check"><input type="checkbox" data-ck="d1-s4"><span>Include it in the project <code>urls.py</code>, run the server, open the page</span></label>""" +
        code("python", """# orders/views.py
from django.http import HttpResponse

def hello(request):
    return HttpResponse("Hello from Django!")""") + code("python", """# orders/urls.py   (new file)
from django.urls import path
from . import views

urlpatterns = [
    path("hello/", views.hello, name="hello"),
]""") + code("python", """# restaurant_site/urls.py
from django.urls import include, path

urlpatterns = [
    path("", include("orders.urls")),       # send every address to the orders app first
]""") + "<p>Open <code>http://127.0.0.1:8000/hello/</code> → you see <b>Hello from Django!</b></p>" +
        quiz("Where do you write the function that decides what a page shows?", ["models.py", "views.py", "settings.py"], 1, "Views are the 'chefs' - Python functions in <code>views.py</code>.") +
        quiz("What is the difference between a project and an app?", ["They are the same thing", "A project is the whole website; an app is one feature inside it", "An app contains many projects"], 1, "One project, many apps."))
    return b


def d2():
    b = hero("Django · Lesson 2", "Views and URLs",
             "A <b>URL</b> is the address someone types. A <b>view</b> is the Python function that answers it. This lesson connects the two.")

    b += block("flow", "🔄 Request in, response out", stepper([
        ("🌐", "Request", "The browser sends a <b>request</b> object: the address, the method (GET/POST), any data.", None),
        ("🗺️", "URL match", "Django goes down your <code>urlpatterns</code> list and picks the <b>first</b> pattern that fits.", None),
        ("⚙️", "View runs", "Django calls that view function and passes it <code>request</code> (and any values from the address).", None),
        ("📦", "Response", "The view <b>must return</b> a response - HTML, a redirect, JSON, an error page.", None)]))

    b += block("views", "⚙️ Writing views", code("python", """from django.http import HttpResponse, JsonResponse
from django.shortcuts import render, redirect

def plain(request):                      # 1. raw text / HTML
    return HttpResponse("<h1>Hello</h1>")

def page(request):                       # 2. the normal way: fill a template
    return render(request, "orders/dashboard.html", {"name": "Aman"})

def data(request):                       # 3. send JSON (for apps / JavaScript)
    return JsonResponse({"orders": 40})

def go_home(request):                    # 4. send the user somewhere else
    return redirect("dashboard")         # uses the URL's name""") + """<h3>What is inside <code>request</code>?</h3>""" + table(["Part", "Meaning", "Example"], [
        ["<code>request.method</code>", "'GET' or 'POST'", "<code>if request.method == \"POST\":</code>"], ["<code>request.GET</code>", "values after <code>?</code> in the address", "<code>request.GET.get(\"min\")</code>"],
        ["<code>request.POST</code>", "values sent by a form", "<code>request.POST[\"name\"]</code>"], ["<code>request.path</code>", "the address", "'/customer/3/'"], ["<code>request.user</code>", "the logged-in user", "<code>request.user.is_authenticated</code>"],
        ["<code>request.session</code>", "this visitor's saved notes", "<code>request.session[\"visits\"]</code>"]]) +
        call("warn", "A view MUST return a response", "<p>If your function forgets <code>return</code>, Django shows <i>'The view didn't return an HttpResponse object'</i>.</p>"))

    b += block("reqres", "📨 Creating requests and responses - the details", """<p>Everything on the web is a <b>request</b> and a <b>response</b>. Both are just text with three parts:</p>""" + table(["", "Request (browser → server)", "Response (server → browser)"], [
        ["1. First line", "<code>GET /hello/?name=Aman</code> (method + address)", "<code>200 OK</code> (a <b>status code</b>)"], ["2. Headers", "extra facts: browser name, cookies, language", "extra facts: content type, cookies to save"], ["3. Body", "form data (for POST)", "the page, JSON or file"]]) +
        "<h3>Django gives you the request as an object</h3>" + table(["You write", "You get"], [["<code>request.method</code>", "GET or POST"], ["<code>request.path</code>", "/hello/"], ["<code>request.GET[\"name\"]</code>", "values after the ?"], ["<code>request.POST</code>", "form values"], ["<code>request.FILES</code>", "uploaded files"],
                                                                                                                         ["<code>request.headers[\"User-Agent\"]</code>", "which browser"], ["<code>request.META[\"REMOTE_ADDR\"]</code>", "visitor's IP address"], ["<code>request.COOKIES</code>", "cookies sent by the browser"]]) + code("python", """from django.test import RequestFactory
req = RequestFactory().get("/hello/?name=Aman", HTTP_USER_AGENT="TestBrowser")
print(req.method, "|", req.path, "|", req.GET["name"], "|", req.headers["User-Agent"], "|", req.META["REMOTE_ADDR"])""") + out(D["Q"]) +
        "<h3>And you build the response</h3>" + code("python", """from django.http import HttpResponse, JsonResponse

res = HttpResponse("Created!", status=201, content_type="text/plain")   # body, status code, type
res["X-Note"] = "hi"                                                    # add a header
print(res.status_code, "|", res["Content-Type"], "|", res["X-Note"])

print(JsonResponse({"orders": 40}).content.decode())                    # JSON in one line""") + out(D["R"] + "\n" + D["S"]) + table(["Status code", "Meaning", "Django"], [
        ["200", "OK", "default for HttpResponse"], ["201", "Created", "<code>HttpResponse(..., status=201)</code>"], ["301 / 302", "Moved / redirect", "<code>redirect(...)</code>"], ["400", "Bad request", "<code>HttpResponseBadRequest</code>"],
        ["403", "Forbidden", "<code>PermissionDenied</code>"], ["404", "Not found", "<code>Http404</code>"], ["405", "Method not allowed", "<code>@require_http_methods</code>"], ["500", "Server error", "a bug in your code"]]))

    b += block("urls", "🛣️ Mapping URLs", code("python", """# restaurant_site/urls.py   (the main address book)
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("orders.urls")),          # hand the rest to the app
]

# orders/urls.py   (the app's address book)
from django.urls import path
from . import views

urlpatterns = [
    path("", views.dashboard, name="dashboard"),                          # /
    path("customer/<int:customer_id>/", views.customer_history,           # /customer/3/
         name="customer_history"),
    path("export/", views.export_csv, name="export_csv"),                 # /export/
]""") + """<h3>Parameters in the address (path converters)</h3>""" + table(["Write", "Matches", "Example → view gets"], [
        ["<code>&lt;int:id&gt;</code>", "whole numbers", "/customer/3/ → <code>id=3</code> (a number)"], ["<code>&lt;str:name&gt;</code>", "any text without /", "/city/Delhi/ → <code>name='Delhi'</code>"],
        ["<code>&lt;slug:s&gt;</code>", "letters, numbers, - and _", "/blog/my-first-post/"], ["<code>&lt;uuid:u&gt;</code>", "a UUID", ""], ["<code>&lt;path:p&gt;</code>", "text including /", "/files/a/b/c.txt"]]) + code("python", """def customer_history(request, customer_id):        # the name in <...> becomes an argument
    customer = get_object_or_404(Customer, id=customer_id)
    ...""") + """<h3>Two ways to send a value</h3>""" + table(["", "In the path", "In the query string"], [
        ["Address", "<code>/customer/3/</code>", "<code>/?min=300</code>"], ["urls.py", "<code>path('customer/&lt;int:id&gt;/', ...)</code>", "nothing needed"], ["In the view", "an argument: <code>def view(request, id)</code>", "<code>request.GET.get('min')</code>"], ["Use for", "<b>which thing</b> (identity)", "<b>options</b> (filter, sort, search)"]]) +
        call("simple", "Named URLs - always add name=", "<p><code>name=\"dashboard\"</code> lets you write <code>redirect('dashboard')</code> in Python and <code>{% url 'dashboard' %}</code> in templates. If you change the address later, nothing else breaks.</p>"))

    b += block("regex", "🔤 Regular expressions in URLs", """<p>Old style but in your syllabus: <code>re_path</code> matches the address with a <b>pattern</b>.</p>""" + code("python", """from django.urls import re_path

urlpatterns = [
    re_path(r"^year/(?P<year>[0-9]{4})/$", views.year_archive),   # /year/2026/
]""") + table(["Piece", "Means"], [["<code>^</code> / <code>$</code>", "start / end of the address"], ["<code>[0-9]</code> or <code>\\d</code>", "one digit"], ["<code>{4}</code>", "exactly 4 times"], ["<code>+</code>", "one or more"],
                                    ["<code>(?P&lt;year&gt;...)</code>", "capture this part and call it <b>year</b> (it becomes the view's argument)"]]) +
        call("tip", "Exam tip", "<p>Say: <i>'path() is simpler; re_path() is used when I need a pattern like exactly 4 digits.'</i> Note: regex values arrive as <b>text</b>, so convert with <code>int(year)</code>.</p>"))

    b += block("http", "📮 HTTP methods", table(["Method", "Use", "Django check"], [["GET", "ask for a page / read data. Values show in the address.", "<code>request.method == 'GET'</code>"], ["POST", "send data to save or change (forms). Values are hidden in the body.", "<code>request.method == 'POST'</code>"],
        ["PUT / PATCH", "update existing data (APIs)", ""], ["DELETE", "remove data (APIs)", ""]]) + code("python", """from django.views.decorators.http import require_http_methods

@require_http_methods(["GET", "POST"])        # anything else -> error 405 (method not allowed)
def add_order(request):
    if request.method == "POST":
        ...                                    # save the form
    return render(request, "orders/add_order.html")"""))

    b += block("errors", "🚨 Error handling", table(["Code", "Name", "Typical reason", "In Django"], [
        ["404", "Not found", "no such page / no such record", "<code>raise Http404</code> or <code>get_object_or_404()</code>"], ["400", "Bad request", "wrong data sent", "<code>HttpResponseBadRequest</code>"],
        ["403", "Forbidden", "not allowed (e.g. missing CSRF token)", "<code>PermissionDenied</code>"], ["500", "Server error", "bug in your code", "fix the code; read the traceback"]]) + code("python", """from django.http import Http404
from django.shortcuts import get_object_or_404

def customer_history(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)   # no customer 999 -> 404 page
    ...

def search(request):
    text = request.GET.get("min", "0")
    try:
        minimum = int(text)             # "abc" would crash...
    except ValueError:
        minimum = 0                     # ...so we catch it and use a safe default""") + "<h3>Your own 404 page</h3>" + code("django", """{# orders/templates/404.html  - used when DEBUG = False #}
<h1>Oops - page not found</h1>
<a href="/">Go to the dashboard</a>""") + call("warn", "Why can't I see my 404 page?", "<p>With <code>DEBUG = True</code> Django shows its own detailed error page. Your <code>404.html</code> appears only when <b>DEBUG = False</b> (and <code>ALLOWED_HOSTS = ['*']</code> or your host).</p>") +
        quiz("A visitor opens <code>/customer/999/</code> but no such customer exists. What should the view do?", ["Crash with a 500 error", "Return a 404 using <code>get_object_or_404</code>", "Show a blank page"], 1, "Use <code>get_object_or_404</code> - it returns the safe, correct 'not found' answer."))
    return b


def d3():
    b = hero("Django · Lesson 3", "Templates, debugging and testing",
             "A <b>template</b> is an HTML page with <b>holes</b>. Django fills the holes with your data. Then we learn to find bugs and to prove the code works with tests.")

    b += block("dtl", "🖼️ Django Template Language (DTL)", """<p>Only <b>three</b> kinds of marks:</p>""" + table(["Mark", "Name", "Does"], [["<code>{{ name }}</code>", "variable", "prints a value"], ["<code>{% for ... %}</code>", "tag", "logic: loops, if, include"], ["<code>{# note #}</code>", "comment", "ignored"]]) + tabs([
        ("Template (HTML)", code("django", """<h2>Hello {{ customer.name }}!</h2>
<p>You placed {{ orders|length }} order{{ orders|length|pluralize }}.</p>
<p>Joined on {{ customer.joined|date:"d M Y" }}</p>""")),
        ("The view sends data", code("python", """def customer_history(request, customer_id):
    customer = get_object_or_404(Customer, id=customer_id)
    orders = customer.orders.all()
    return render(request, "orders/customer_history.html",
                  {"customer": customer, "orders": orders})     # the dictionary = the data""")),
        ("Filters", table(["Filter", "Example", "Result"], [["<code>upper</code>", "<code>{{ \"aman\"|upper }}</code>", "AMAN"], ["<code>length</code>", "<code>{{ orders|length }}</code>", "number of items"], ["<code>default</code>", "<code>{{ note|default:\"-\" }}</code>", "- if empty"],
                                                          ["<code>date</code>", "<code>{{ d|date:\"d M Y\" }}</code>", "05 Jan 2026"], ["<code>pluralize</code>", "<code>order{{ n|pluralize }}</code>", "adds s if n ≠ 1"], ["<code>floatformat</code>", "<code>{{ x|floatformat:1 }}</code>", "one decimal"]]))]))

    b += block("tags", "🔁 Loops and conditions", code("django", """<table>
  {% for o in orders %}
    <tr class="{% if o.status == 'Cancelled' %}red{% else %}green{% endif %}">
      <td>{{ forloop.counter }}</td>          {# 1, 2, 3 ... #}
      <td>{{ o.food_item }}</td>
      <td>{{ o.amount }}</td>
    </tr>
  {% empty %}
    <tr><td colspan="3">No orders yet.</td></tr>     {# shown when the list is empty #}
  {% endfor %}
</table>

{% if user.is_authenticated %} Welcome back! {% elif guest %} Hi guest {% else %} Please log in {% endif %}""") + table(["Tag", "Use"], [["<code>{% for %}...{% empty %}...{% endfor %}</code>", "repeat; <code>empty</code> = nothing to show"], ["<code>{% if %}...{% elif %}...{% else %}...{% endif %}</code>", "choose"],
                                                                                         ["<code>forloop.counter</code> / <code>forloop.first</code> / <code>forloop.last</code>", "position inside a loop"], ["<code>{% url 'name' arg %}</code>", "address of a named URL"],
                                                                                         ["<code>{% include 'x.html' %}</code>", "paste another small template"], ["<code>{% load static %}</code> + <code>{% static 'a.css' %}</code>", "link to CSS/JS/image files"]]) +
        call("warn", "Dynamic templates - the rule", "<p>A template can only show what the view <b>puts in the dictionary</b>. If <code>{{ x }}</code> prints nothing, check that the view sent <code>x</code> (and spelled it the same).</p>"))

    b += block("inherit", "🧬 Template inheritance (write the page frame once)", """<p>Every page has the same menu and footer. Instead of copying them, write them <b>once</b> in a <i>base</i> template with empty <b>blocks</b>; each page fills only its block.</p>
<div class="pairs"><div class="docbox"><b>base.html</b><br>&lt;nav&gt;Menu…&lt;/nav&gt;<div class="nest">{% block content %} <i>(empty)</i> {% endblock %}</div>&lt;footer&gt;…&lt;/footer&gt;</div>
<div class="docbox"><b>dashboard.html</b><br>{% extends "orders/base.html" %}<div class="nest">{% block content %}<br>&lt;h2&gt;Dashboard&lt;/h2&gt;<br>{% endblock %}</div></div></div>""" + code("django", """{# base.html #}
<title>{% block title %}Restaurant{% endblock %}</title>
<body>
  <nav><a href="{% url 'dashboard' %}">Dashboard</a></nav>
  {% block content %}{% endblock %}
</body>

{# dashboard.html #}
{% extends "orders/base.html" %}      {# must be the FIRST line #}
{% block content %}
  <h2>Dashboard</h2>
{% endblock %}""") + call("tip", "Where do templates live?", "<p><code>orders/templates/orders/dashboard.html</code> - the folder name <code>orders</code> appears <b>twice</b> on purpose (so two apps can both have an <code>index.html</code>). Render with <code>render(request, \"orders/dashboard.html\", ...)</code>.</p>") +
        quiz("Which line must come first in a child template?", ["{% block content %}", "{% extends \"base.html\" %}", "{% load static %}"], 1, "<code>{% extends %}</code> must be the very first tag."))

    b += block("debug", "🐞 Debugging Django applications", """<p>Do these in order when something breaks:</p>""" + stepper([
        ("👀", "Read the yellow page", "With <code>DEBUG=True</code> Django shows the error, the file and the <b>exact line</b>. Read the <b>last line of the message</b> first.", None),
        ("🖨️", "print()", "Put <code>print(variable)</code> in the view. The text appears in the <b>terminal</b> where runserver is running.", None),
        ("⏸️", "breakpoint()", "Write <code>breakpoint()</code> in the view; the terminal pauses. Type <code>n</code> (next line), <code>p variable</code> (print), <code>c</code> (continue).", None),
        ("✅", "manage.py check", "Finds setup problems (missing app, wrong setting) before you run.", None),
        ("📋", "Logging", "<code>import logging; logging.getLogger(__name__).info('...')</code> for messages that stay.", None)]) + table(["Error message", "Usual reason", "Fix"], [
        ["<code>TemplateDoesNotExist</code>", "wrong template path or app not in INSTALLED_APPS", "check <code>orders/templates/orders/x.html</code> and the name in <code>render</code>"], ["<code>NoReverseMatch</code>", "<code>{% url 'name' %}</code> has a name that does not exist", "check <code>name=</code> in urls.py"],
        ["<code>no such table: orders_order</code>", "migrations not applied", "<code>makemigrations</code> then <code>migrate</code>"], ["<code>CSRF verification failed</code>", "POST form without token", "add <code>{% csrf_token %}</code>"],
        ["<code>The view didn't return an HttpResponse</code>", "missing <code>return</code>", "return render/HttpResponse"], ["<code>DisallowedHost</code>", "address not in ALLOWED_HOSTS", "add it or use localhost while DEBUG=True"]]))

    b += block("test", "✅ Testing in Django", """<p>A <b>test</b> is a small program that checks your program. You write it once; it checks everything every time in seconds.</p>""" + code("python", src("django_restaurant/orders/tests.py", "class DashboardTests", "    def test_cancelled_percentage"), "orders/tests.py (shortened)") + code("bash", "python manage.py test") + out(__import__("django_outputs").get()["test"]) + table(["Helper", "Checks"], [
        ["<code>self.client.get(url)</code>", "pretend to be a browser opening the page"], ["<code>self.assertEqual(a, b)</code>", "a equals b"], ["<code>self.assertContains(response, 'text')</code>", "page shows this text"],
        ["<code>self.assertRedirects(response, url)</code>", "the view redirected to url"], ["<code>self.client.login(...)</code>", "log a test user in"]]) +
        call("simple", "Why tests are safe", "<p>Django makes a <b>temporary empty database</b> for tests and deletes it afterwards. Your real data is never touched.</p>"))
    return b


def d4():
    b = hero("Django · Lesson 4", "Forms - GET, POST and CSRF",
             "A <b>form</b> lets a visitor send data to your site. Django helps you show the form, check the data, and keep the site safe.")

    b += block("getpost", "📮 GET vs POST", """<div class="two"><div class="callout simple"><div class="ic">📬</div><div><b class="t">GET = a postcard</b><p>Everyone can read it. The data goes in the <b>address</b>: <code>/?min=300</code>. Use it to <b>look up / filter</b>. Can be bookmarked.</p></div></div>
<div class="callout paper"><div class="ic">✉️</div><div><b class="t">POST = a sealed envelope</b><p>The data travels <b>hidden</b>. Use it to <b>save or change</b> something (add an order, log in). Not bookmarkable.</p></div></div></div>""" + code("django", """<!-- GET form: filter -->
<form method="get">
  Minimum amount: <input type="number" name="min">
  <button>Filter</button>
</form>

<!-- POST form: add -->
<form method="post">
  {% csrf_token %}
  <input name="food_item"> <button>Save</button>
</form>""") + code("python", """minimum = request.GET.get("min", "0")      # from the address
food = request.POST["food_item"]            # from the hidden body""") + table(["", "GET", "POST"], [["Data visible in address?", "Yes", "No"], ["Changes data on the server?", "Should not", "Yes"], ["Needs CSRF token?", "No", "<b>Yes</b>"], ["Typical use", "search, filter, open page", "sign up, add order, login"]]))

    b += block("csrf", "🛡️ CSRF - in simple words", """<p><b>CSRF</b> = Cross-Site Request Forgery. A bad website tricks <i>your own browser</i> into sending a request to a site where you are logged in. Watch:</p>""" + stepper([
        ("🏦", "You are logged in", "You log in to <b>mybank.com</b>. Your browser keeps a login cookie.", None), ("😈", "Evil page", "You open <b>evil.com</b>. It has a hidden form that sends 'transfer ₹5000' to mybank.com.", None),
        ("🍪", "Browser helps the thief", "Browsers send cookies <b>automatically</b>, so mybank.com thinks the request came from you. 😱", None), ("🎟️", "The secret ticket", "A <b>CSRF token</b> is a secret random value placed inside <b>your own pages' forms</b>. The server only accepts POSTs that carry it.", None),
        ("🚫", "Thief blocked", "evil.com cannot read the token (it is on a different site), so its request is <b>rejected with 403</b>.", None)]) + code("django", """<form method="post">
  {% csrf_token %}        <!-- Django prints a hidden secret field here -->
  ...
</form>""") + call("simple", "How Django does it", "<p><code>CsrfViewMiddleware</code> (already in your settings) checks every POST. No token → <b>403 'CSRF verification failed'</b>. The fix is always the same: add <code>{% csrf_token %}</code> inside the form.</p>") +
        quiz("Your POST form gives '403 CSRF verification failed'. What is the likely fix?", ["Switch the form to GET", "Add {% csrf_token %} inside the form", "Delete the database"], 1, "Every POST form needs <code>{% csrf_token %}</code>. (Switching to GET would be unsafe for saving data.)"))

    b += block("forms", "🧱 Django forms", """<p>You could write HTML inputs by hand. A Django <b>Form class</b> does three jobs for you: <b>draws</b> the form, <b>checks</b> the data, <b>cleans</b> it.</p>
<h3>The easy way - ModelForm (builds the form from your model)</h3>""" + code("python", src("django_restaurant/orders/forms.py"), "orders/forms.py") + "<h3>The view pattern (memorise this shape!)</h3>" + code("python", src("django_restaurant/orders/views.py", "@login_required", None).split("\n", 1)[1], "the add_order view") + stepper([
        ("1️⃣", "First visit = GET", "<code>form = OrderForm()</code> - an <b>empty</b> form is shown.", None), ("2️⃣", "User fills and submits = POST", "<code>OrderForm(request.POST)</code> - a form <b>filled with their data</b>.", None),
        ("3️⃣", "is_valid()", "Django checks every rule. <b>Valid</b> → continue. <b>Invalid</b> → the form is shown again with red error messages.", None), ("4️⃣", "form.save()", "A ModelForm saves a new <code>Order</code> row.", None),
        ("5️⃣", "redirect(...)", "Send the browser to another page. <b>Why?</b> If the user presses Refresh, the browser would POST again and save a <b>duplicate</b>. Redirecting makes the next request a harmless GET.", None)]) +
        code("django", """<form method="post">
  {% csrf_token %}
  {{ form.as_p }}              {# draws every field with labels and error messages #}
  <button type="submit">Save order</button>
</form>""") + call("paper", "POST → redirect → GET", "<p>This is called the <b>Post/Redirect/Get</b> pattern. In the viva say: <i>'After a successful POST I redirect so that refreshing the page does not submit the form again.'</i></p>"))

    b += block("valid", "✔️ Data validation", """<p>Validation = 'is this data acceptable?'. Three levels:</p>""" + table(["Level", "How", "Example"], [
        ["Built-in field rules", "automatic from the model/field", "<code>max_length=100</code>, required fields, <code>EmailField</code>, <code>min_value=1</code>"], ["One field", "method <code>clean_&lt;fieldname&gt;</code>", "amount must be above 0"], ["Several fields together", "method <code>clean()</code>", "end date after start date"]]) + code("python", """def clean_amount(self):                       # runs for the field called "amount"
    amount = self.cleaned_data["amount"]       # cleaned_data = checked values
    if amount <= 0:
        raise forms.ValidationError("Amount must be more than 0.")
    return amount""") + "<p>When invalid, <code>{{ form.as_p }}</code> shows the error text automatically. To show errors yourself: <code>{{ form.amount.errors }}</code> or <code>{{ form.errors }}</code>.</p>" +
        call("tip", "Plain (non-model) form", "<p>Not saving to a table? Use <code>forms.Form</code> with fields: <code>class SearchForm(forms.Form): min_amount = forms.IntegerField(min_value=0)</code>.</p>") +
        quiz("What does <code>form.is_valid()</code> return when the amount is 0 (and we wrote <code>clean_amount</code> as above)?", ["True", "False, and the error appears on the form", "It deletes the form"], 1, "The <code>ValidationError</code> makes it <code>False</code> and Django attaches the message to the field."))
    return b
