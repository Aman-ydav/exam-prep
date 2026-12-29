"""Combined Django Practical (old d7 + d9) and Viva (old d8 + new Qs)."""
from lib import *

# Real tested outputs from practice/django_restaurant (exact strings from django_outputs.py run)
D_OUT = {
    "D": "12",
    "F": "{'total': 17440, 'average': 436.0}",
    "I": "[16, 20, 21, 29, 38]",
    "M": "12",
}


def d7_practical():
    b = hero(
        "Django · Practical Pack (Lessons 7 & 9 combined)",
        "All Django practical questions — interactive &amp; reveal-on-press",
        "All 5 exam practicals in one place: <b>Medical Store Inventory</b>, <b>Cookie Theme Switcher</b>, <b>Timed Session Exam</b>, <b>Library Book Management (A2)</b>, and the <b>8-task Restaurant Dashboard</b>. Play with each live simulator first, then press <b>Reveal solution</b>.",
    )

    b += block(
        "blueprint",
        "🧠 Start Here: The Universal 5-File Blueprint (Models → Form → Display)",
        """<p><b>Almost every Django practical exam asks the exact same 3 things:</b> create <b>multiple models</b> (linked with <code>ForeignKey</code>), take <b>input using a Form</b>, and <b>display / filter the saved data</b>. Memorize <b>one</b> skeleton and swap only the <mark style="background:rgba(255,204,77,.35);color:inherit;padding:0 5px;border-radius:4px">highlighted words</mark>!</p>
<div class="bp-flow">
  <div class="bp-step"><b>1. models.py</b><small>Tables + ForeignKey</small></div><span class="bp-ar">➜</span>
  <div class="bp-step"><b>2. forms.py</b><small>ModelForm</small></div><span class="bp-ar">➜</span>
  <div class="bp-step"><b>3. views.py</b><small>Save + ORM query</small></div><span class="bp-ar">➜</span>
  <div class="bp-step"><b>4. urls.py</b><small>path() + name=</small></div><span class="bp-ar">➜</span>
  <div class="bp-step"><b>5. templates</b><small>csrf + for loop</small></div>
</div>
<div class="callout simple"><div class="ic">💡</div><div><b class="t">The #1 trick for multiple models (never mess up ForeignKey!)</b><p>Ask: <b>"One ___ has many ___."</b> Put the <code>ForeignKey</code> inside the <b>MANY</b> model.<br>
• One <b>Category</b> has many <b>Medicines</b> → put <code>category = ForeignKey(Category)</code> in <code>Medicine</code>.<br>
• One <b>Medicine</b> has many <b>Purchases</b> → put <code>medicine = ForeignKey(Medicine)</code> in <code>Purchase</code>.<br>
• One <b>Restaurant</b> has many <b>Orders</b> → put <code>restaurant = ForeignKey(Restaurant)</code> in <code>Order</code>.</p></div></div>
<div class="lab bp-lab">
  <div class="lh"><span>🔄 Click a topic — watch the EXACT SAME skeleton adapt!</span><small>Gold = ONLY words that change</small></div>
  <div class="lb">
    <div class="preset-row">
      <button type="button" data-bp="med">💊 Medical Store</button>
      <button type="button" data-bp="rest">🍽️ Restaurant</button>
      <button type="button" data-bp="lib">📚 Library</button>
      <button type="button" data-bp="clinic">🏥 Clinic</button>
    </div>
    <div class="bp-legend"><mark>Highlighted text</mark> = swap these words for your exam question. Everything else stays <b>100% identical</b>!</div>
    <div class="bp-code-grid"></div>
  </div>
</div>"""
        + reveal(
            "📋 Memorize this cheat sheet: 6 patterns + 6 mark-losers to pass",
            table(
                ["What the exam asks", "The 1–3 lines you write"],
                [
                    ["Link Model B to Model A", "<code>a = models.ForeignKey(A, on_delete=models.CASCADE, related_name='bs')</code>"],
                    ["Read parent field from child", "<code>item.category.name</code> (in HTML) · <code>filter(category__name='Fever')</code> (in Python)"],
                    ["Add a form for a model", "<code>class XForm(forms.ModelForm): class Meta: model = X; fields = '__all__'</code>"],
                    ["Reject bad input (negative / dup)", "<code>def clean_price(self):</code> → check → <code>raise forms.ValidationError('...')</code> → <code>return v</code>"],
                    ["Save &amp; show list (PRG)", "<code>if form.is_valid(): form.save(); return redirect('list_name')</code>"],
                    ["Display filtered report", "<code>X.objects.filter(qty__lte=10)</code> or <code>filter(expiry_date__lt=timezone.localdate())</code>"],
                    ["Auto-update stock on purchase", "<code>X.objects.filter(pk=p.item_id).update(qty=F('qty') + p.qty_purchased)</code>"],
                    ["Upload an image", "HTML: <code>enctype='multipart/form-data'</code> · View: <code>XForm(request.POST, request.FILES)</code>"],
                ],
            )
            + "<h3>✅ Before finishing on paper, check these 6 mark-losers</h3>"
            + """<label class="check"><input type="checkbox" data-ck="bp-1"><span>App added to <code>INSTALLED_APPS</code> in <code>settings.py</code>?</span></label>
<label class="check"><input type="checkbox" data-ck="bp-2"><span>Wrote <code>python manage.py makemigrations</code> &amp; <code>python manage.py migrate</code>?</span></label>
<label class="check"><input type="checkbox" data-ck="bp-3"><span>Every POST <code>&lt;form&gt;</code> has <code>{% csrf_token %}</code> inside it?</span></label>
<label class="check"><input type="checkbox" data-ck="bp-4"><span>Every view ends with <code>return render(...)</code> or <code>return redirect(...)</code>?</span></label>
<label class="check"><input type="checkbox" data-ck="bp-5"><span>Exact same field names in <code>models.py</code>, <code>views.py</code>, and HTML <code>{{ x.field }}</code>?</span></label>
<label class="check"><input type="checkbox" data-ck="bp-6"><span><code>{{ variable }}</code> to print, <code>{% tag %}</code> for <code>for / if / url / csrf_token</code>?</span></label>""",
            "Hide pass cheat sheet",
        ),
    )

    b += block(
        "map",
        "🗺️ What is inside this page",
        grid(
            [
                ("💊", "Q1: Medical Store", "Live stock simulator (<code>F()</code> + <code>atomic</code> + expiry block + ORM reports)."),
                ("🌗", "Q2: Cookie Theme", "Live mini browser + animated <code>POST → 302 Set-Cookie → GET</code> HTTP log."),
                ("⏱️", "Q3: Session Exam", "Live server session vault vs cookie + time scrubber (<code>200/302/403/405</code>)."),
                ("📚", "Q4: Library Books (A2)", "Live ISBN + file checker + animated <code>ImageOps.fit(300, 400)</code> cropper."),
                ("🍽️", "Q5: Restaurant (8 tasks)", "Full tested Django app, task→ORM mapper, follow-ups &amp; 90-min timer."),
            ]
        ),
    )

    # =========================================================================
    # Q1: MEDICAL STORE INVENTORY
    # =========================================================================
    b += block(
        "medical-store",
        "💊 Q1. Medical Store Inventory Application",
        call(
            "paper",
            "Question (clean exam format)",
            """<p>Models: <b>MedicineCategory</b> (<code>category_name</code>) · <b>Medicine</b> (<code>medicine_name, medicine_code, category FK, price, available_quantity, expiry_date, is_available_for_sale</code>) · <b>Purchase</b> (<code>medicine FK, quantity_purchased, purchased_date, supplier_name</code>).</p>
<p><b>A)</b> Forms &amp; views to add medicines, record purchases, and display medicines with category, price, quantity, and expiry date.<br>
<b>B)</b> Auto-update stock on purchase, build <b>ORM reports</b> for low-stock and expired medicines, prevent negative prices/quantities, and block expired medicines from being marked available for sale.</p>""",
        )
        + """<div class="lab med-sim">
<div class="lh"><span>🧪 Live Medical Store Simulator</span><small>Try +10 Purchase, Mark Sale on Expired, and ORM Report filters</small></div>
<div class="lb">
  <div class="preset-row">
    <button type="button" class="on" data-mf="all">All medicines</button>
    <button type="button" data-mf="low">Low-Stock Report (qty ≤ 10)</button>
    <button type="button" data-mf="exp">Expired Report (&lt; today)</button>
  </div>
  <table class="med-table"><thead><tr><th>Medicine</th><th>Category</th><th>Price</th><th>Qty</th><th>Expiry</th><th>For Sale</th><th>Actions</th></tr></thead><tbody></tbody></table>
  <div class="med-toast">Click <b>+10 Purchase</b> or a report button to see the Django ORM logic run!</div>
</div></div>"""
        + reveal(
            "Press to reveal full Medical Store solution (models, forms, views, URLs, templates)",
            tabs(
                [
                    (
                        "inventory/models.py",
                        code(
                            "python",
                            """from decimal import Decimal
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


class MedicineCategory(models.Model):
    category_name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.category_name


class Medicine(models.Model):
    medicine_name = models.CharField(max_length=150)
    medicine_code = models.CharField(max_length=30, unique=True)
    category = models.ForeignKey(
        MedicineCategory, on_delete=models.CASCADE, related_name="medicines"
    )
    price = models.DecimalField(
        max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0.00"))]
    )
    available_quantity = models.PositiveIntegerField(
        default=0, validators=[MinValueValidator(0)]
    )
    expiry_date = models.DateField()
    is_available_for_sale = models.BooleanField(default=True)

    def clean(self):
        super().clean()
        if self.price is not None and self.price < 0:
            raise ValidationError({"price": "Price cannot be negative."})
        if self.available_quantity is not None and self.available_quantity < 0:
            raise ValidationError({"available_quantity": "Quantity cannot be negative."})
        if self.expiry_date and self.expiry_date < timezone.localdate() and self.is_available_for_sale:
            raise ValidationError(
                {"is_available_for_sale": "Expired medicines cannot be marked available for sale."}
            )

    def __str__(self):
        return f"{self.medicine_name} ({self.medicine_code})"


class Purchase(models.Model):
    medicine = models.ForeignKey(
        Medicine, on_delete=models.CASCADE, related_name="purchases"
    )
    quantity_purchased = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    purchased_date = models.DateField(default=timezone.localdate)
    supplier_name = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.medicine.medicine_code} +{self.quantity_purchased}" """,
                        ),
                    ),
                    (
                        "inventory/forms.py",
                        code(
                            "python",
                            """from django import forms
from django.utils import timezone
from .models import Medicine, Purchase


class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = [
            "medicine_name", "medicine_code", "category", "price",
            "available_quantity", "expiry_date", "is_available_for_sale",
        ]
        widgets = {"expiry_date": forms.DateInput(attrs={"type": "date"})}

    def clean_price(self):
        price = self.cleaned_data["price"]
        if price < 0:
            raise forms.ValidationError("Price cannot be negative.")
        return price

    def clean_available_quantity(self):
        qty = self.cleaned_data["available_quantity"]
        if qty < 0:
            raise forms.ValidationError("Available quantity cannot be negative.")
        return qty

    def clean(self):
        cleaned = super().clean()
        expiry = cleaned.get("expiry_date")
        for_sale = cleaned.get("is_available_for_sale")
        if expiry and expiry < timezone.localdate() and for_sale:
            self.add_error(
                "is_available_for_sale",
                "Expired medicines cannot be marked as available for sale.",
            )
        return cleaned


class PurchaseForm(forms.ModelForm):
    class Meta:
        model = Purchase
        fields = ["medicine", "quantity_purchased", "purchased_date", "supplier_name"]
        widgets = {"purchased_date": forms.DateInput(attrs={"type": "date"})}

    def clean_quantity_purchased(self):
        qty = self.cleaned_data["quantity_purchased"]
        if qty <= 0:
            raise forms.ValidationError("Purchased quantity must be at least 1.")
        return qty""",
                        ),
                    ),
                    (
                        "inventory/views.py",
                        code(
                            "python",
                            """from django.db import transaction
from django.db.models import F
from django.shortcuts import redirect, render
from django.utils import timezone
from .forms import MedicineForm, PurchaseForm
from .models import Medicine

LOW_STOCK_THRESHOLD = 10


def medicine_list(request):
    medicines = Medicine.objects.select_related("category").order_by("medicine_name")
    return render(request, "inventory/medicine_list.html", {
        "medicines": medicines, "today": timezone.localdate(),
    })


def add_medicine(request):
    form = MedicineForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("medicine_list")
    return render(request, "inventory/add_medicine.html", {"form": form})


def record_purchase(request):
    form = PurchaseForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        with transaction.atomic():
            purchase = form.save()
            Medicine.objects.filter(pk=purchase.medicine_id).update(
                available_quantity=F("available_quantity") + purchase.quantity_purchased
            )
        return redirect("medicine_list")
    return render(request, "inventory/record_purchase.html", {"form": form})


def reports(request):
    today = timezone.localdate()
    low_stock = (
        Medicine.objects.select_related("category")
        .filter(available_quantity__lte=LOW_STOCK_THRESHOLD)
        .order_by("available_quantity")
    )
    expired = (
        Medicine.objects.select_related("category")
        .filter(expiry_date__lt=today)
        .order_by("expiry_date")
    )
    return render(request, "inventory/reports.html", {
        "low_stock": low_stock, "expired": expired,
        "threshold": LOW_STOCK_THRESHOLD, "today": today,
    })""",
                        ),
                    ),
                    (
                        "urls.py & templates",
                        code(
                            "python",
                            """# inventory/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.medicine_list, name="medicine_list"),
    path("medicines/add/", views.add_medicine, name="add_medicine"),
    path("purchases/add/", views.record_purchase, name="record_purchase"),
    path("reports/", views.reports, name="reports"),
]""",
                        )
                        + code(
                            "django",
                            """<!-- medicine_list.html -->
<a href="{% url 'add_medicine' %}">Add Medicine</a> |
<a href="{% url 'record_purchase' %}">Record Purchase</a> |
<a href="{% url 'reports' %}">Reports</a>
<table>
  {% for m in medicines %}
  <tr>
    <td>{{ m.medicine_name }}</td><td>{{ m.category.category_name }}</td>
    <td>{{ m.price }}</td><td>{{ m.available_quantity }}</td><td>{{ m.expiry_date }}</td>
    <td>{% if m.expiry_date < today %}Expired{% elif m.is_available_for_sale %}Yes{% else %}No{% endif %}</td>
  </tr>
  {% endfor %}
</table>

<!-- add_medicine.html / record_purchase.html -->
<form method="post">{% csrf_token %}{{ form.as_p }}<button>Save</button></form>""",
                        ),
                    ),
                ]
            )
            + call(
                "tip",
                "Viva highlight: atomic stock update",
                "<p><code>with transaction.atomic():</code> ensures purchase save + stock update either both succeed or both roll back. <code>F('available_quantity') + qty</code> updates safely inside SQL without race conditions.</p>",
            ),
            "Hide Medical Store solution",
        ),
    )

    # =========================================================================
    # Q2: COOKIE THEME SWITCHER
    # =========================================================================
    b += block(
        "cookie-theme",
        "🌗 Q2. Theme Switcher Using Cookies (30 days)",
        call(
            "paper",
            "Likely exam question",
            "<p>Build a Django page (app: <code>news</code>) that lets a user switch between <b>Light</b> and <b>Dark</b> mode via a CSRF-protected POST form, stores the choice in a <code>theme</code> cookie for <b>30 days</b>, validates only <code>light</code>/<code>dark</code>, and defaults to <code>light</code> when missing or invalid.</p>",
        )
        + """<div class="lab cookie-sim">
<div class="lh"><span>🌐 Live Cookie + HTTP PRG Simulator</span><small>Watch the real POST → 302 Set-Cookie → GET cycle</small></div>
<div class="lb">
  <div class="cookie-grid">
    <div>
      <div class="mini-browser m-light">
        <div class="mb-bar"><span>http://127.0.0.1:8000/</span><span>GET 200</span></div>
        <div class="mb-page">
          <h3 style="margin:0 0 6px">News</h3>
          <p style="margin:0 0 12px">Current theme: <b class="mb-theme">light</b></p>
          <button type="button" class="btn small ghost" data-theme-pick="light">☀️ Light mode</button>
          <button type="button" class="btn small" data-theme-pick="dark">🌙 Dark mode</button>
        </div>
      </div>
      <div class="cookie-jar"></div>
      <p style="margin:8px 0 0;display:flex;gap:8px;flex-wrap:wrap">
        <button type="button" class="btn small ghost sim-refresh">↻ Refresh page</button>
        <button type="button" class="btn small ghost sim-clear">✕ Clear cookies</button>
      </p>
    </div>
    <div><div class="mini" style="margin-bottom:4px"><b>Network trace</b></div><div class="http-log"><div class="hl-line" style="color:#93c5fd">Click Light mode or Dark mode to watch the HTTP cycle…</div></div></div>
  </div>
</div></div>"""
        + reveal(
            "Press to reveal both solutions (Option A screenshots + Option B change_theme)",
            tabs(
                [
                    (
                        "Option A: Two-view PRG (screenshots)",
                        code(
                            "python",
                            """# news/views.py
from django.http import HttpResponseBadRequest
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

themes = {"dark", "light"}
theme_cookie_age = 30 * 24 * 60 * 60  # 30 days = 2,592,000 s


def home(request):
    theme = request.COOKIES.get("theme", "light")
    if theme not in themes:
        theme = "light"
    return render(request, "news/home.html", {"theme": theme})


@require_POST
def set_theme(request):
    theme = request.POST.get("theme")
    if theme not in themes:
        return HttpResponseBadRequest("Theme must be 'dark' or 'light'.")

    response = redirect("news:home")
    response.set_cookie("theme", theme, max_age=theme_cookie_age)
    return response""",
                        )
                        + code(
                            "django",
                            """<!-- news/templates/news/home.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>News</title>
  <style>
    body.light { background: white; color: black; }
    body.dark { background: #222; color: white; }
  </style>
</head>
<body class="{{ theme }}">
  <h1>News</h1>
  <p>Current theme: {{ theme }}</p>
  <form method="POST" action="{% url 'news:set_theme' %}">
    {% csrf_token %}
    <button type="submit" name="theme" value="light">Light mode</button>
    <button type="submit" name="theme" value="dark">Dark mode</button>
  </form>
</body>
</html>""",
                        )
                        + code(
                            "python",
                            """# news/urls.py
from django.urls import path
from . import views

app_name = "news"
urlpatterns = [
    path("", views.home, name="home"),
    path("set-theme/", views.set_theme, name="set_theme"),
]""",
                        ),
                    ),
                    (
                        "Option B: Single-view change_theme",
                        code(
                            "python",
                            """from django.shortcuts import render


def change_theme(request):
    if request.method == "POST":
        theme = request.POST.get("theme")
        if theme in ["light", "dark"]:
            response = render(request, "theme.html", {"theme": theme})
            response.set_cookie("theme", theme, max_age=30 * 24 * 60 * 60)
            return response

    theme = request.COOKIES.get("theme", "light")
    if theme not in ["light", "dark"]:
        theme = "light"
    return render(request, "theme.html", {"theme": theme})""",
                        )
                        + call(
                            "warn",
                            "Paper typo fixed",
                            "<p>Your pasted snippet was missing the final closing <code>)</code> on <code>render(request, 'theme.html', {'theme': theme})</code> — fixed above!</p>",
                        ),
                    ),
                ]
            ),
            "Hide Cookie Theme solution",
        ),
    )

    # =========================================================================
    # Q3: TIMED ONLINE EXAM USING SESSIONS
    # =========================================================================
    b += block(
        "session-exam",
        "⏱️ Q3. Timed Online Exam Using Sessions",
        call(
            "paper",
            "Likely exam question",
            "<p>Build an online exam module (app: <code>student</code>) storing <code>exam_started_at</code> in <b>Django sessions</b> with a <b>4-hour (240 min)</b> expiry. Redirect unstarted users to start; return <b>403 Forbidden</b> once expired on both exam view and submit view; return <b>405 Method Not Allowed</b> if submit is called with GET.</p>",
        )
        + """<div class="lab session-sim">
<div class="lh"><span>🔐 Live Session Vault &amp; Timer Simulator</span><small>Why students can't cheat the clock</small></div>
<div class="lb">
  <div class="vault-grid">
    <div class="vault v-server"></div>
    <div class="vault v-browser"></div>
  </div>
  <label style="display:flex;align-items:center;gap:12px;flex-wrap:wrap;margin:10px 0">
    <b>Simulate clock:</b>
    <input type="range" class="sim-time" min="0" max="260" value="0" style="flex:1;min-width:160px;accent-color:var(--accent)">
    <span class="sim-time-lbl mini">0 min elapsed (240 min left)</span>
  </label>
  <div class="preset-row">
    <button type="button" class="ss-start">1. GET /start/</button>
    <button type="button" class="ss-open">2. GET /exam/</button>
    <button type="button" class="ss-post">3. POST /submit/</button>
    <button type="button" class="bad-btn ss-get">4. GET /submit/ (wrong method)</button>
    <button type="button" class="ss-reset">Reset</button>
  </div>
  <div class="med-toast sim-resp">Click <b>1. GET /start/</b> (or try clicking 2 / 3 / 4 before starting!)</div>
</div></div>"""
        + reveal(
            "Press to reveal full Session Exam solution (views.py + exam.html + urls.py)",
            tabs(
                [
                    (
                        "student/views.py",
                        code(
                            "python",
                            """from django.http import HttpResponse, HttpResponseForbidden
from django.shortcuts import redirect, render
from django.utils import timezone

EXAM_DURATION_SECONDS = 240 * 60  # 4 hours = 14,400 seconds


def _remaining_exam_seconds(request):
    started_at = request.session.get("exam_started_at")
    if started_at is None:
        return None
    return started_at + EXAM_DURATION_SECONDS - timezone.now().timestamp()


def start_exam(request):
    if "exam_started_at" not in request.session:
        request.session["exam_started_at"] = timezone.now().timestamp()
        request.session.set_expiry(EXAM_DURATION_SECONDS)
    return redirect("exam")


def exam(request):
    remaining_seconds = _remaining_exam_seconds(request)
    if remaining_seconds is None:
        return redirect("exam_start")
    if remaining_seconds <= 0:
        return HttpResponseForbidden("Exam time has expired.")
    return render(request, "student/exam.html")


def submit_exam(request):
    if request.method != "POST":
        return HttpResponse("Method not allowed.", status=405)

    remaining_seconds = _remaining_exam_seconds(request)
    if remaining_seconds is None:
        return redirect("exam_start")
    if remaining_seconds <= 0:
        return HttpResponseForbidden("Exam time has expired. Submission was rejected.")

    return HttpResponse("Exam submitted successfully.")""",
                        ),
                    ),
                    (
                        "exam.html & urls.py",
                        code(
                            "django",
                            """<!-- student/templates/student/exam.html -->
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Online Exam</title>
</head>
<body>
  <h1>Online Exam</h1>
  <form method="POST" action="{% url 'exam_submit' %}">
    {% csrf_token %}
    <label for="answer">Answer</label>
    <textarea id="answer" name="answer" required></textarea>
    <button type="submit">Submit Exam</button>
  </form>
</body>
</html>""",
                        )
                        + code(
                            "python",
                            """# student/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("start/", views.start_exam, name="exam_start"),
    path("exam/", views.exam, name="exam"),
    path("submit/", views.submit_exam, name="exam_submit"),
]""",
                        ),
                    ),
                ]
            )
            + call(
                "tip",
                "Paper & viva notes",
                "<p>Skipped unused imports (<code>Http404</code>, <code>HttpRequest</code>, <code>escape</code>, <code>StudentForm</code>). Check <code>if \"exam_started_at\" not in request.session:</code> stops timer resets. Remember <code>migrate</code> creates <code>django_session</code>.</p>",
            ),
            "Hide Session Exam solution",
        ),
    )

    # =========================================================================
    # Q4: LIBRARY BOOK MANAGEMENT (ASSIGNMENT 2)
    # =========================================================================
    b += block(
        "library-books",
        "📚 Q4. Library Book Management System (Assignment 2)",
        call(
            "paper",
            "Questions (a) &amp; (b)",
            "<p><b>(a)</b> Add books with <code>title</code>, <code>author</code>, <code>isbn</code> (<b>unique</b> with clear validation error), and <code>publication_year</code>.<br><b>(b)</b> Upload a cover image accepting only <b>JPG, JPEG, PNG</b>, max <b>2 MB</b>, auto-resized to <b>300 × 400 px</b> keeping proportions (<code>ImageOps.fit</code>).</p>",
        )
        + """<div class="lab lib-sim">
<div class="lh"><span>🖼️ Live ISBN + Upload + ImageOps.fit(300, 400) Simulator</span><small>Watch proportional cropping — NO stretching!</small></div>
<div class="lb">
  <p class="mini" style="margin:0 0 6px"><b>Test ISBN</b> (existing DB ISBN: <code>9780132350884</code>)</p>
  <div class="preset-row">
    <button type="button" data-isbn="978-0-596-52068-7">Valid 13-digit (hyphens)</button>
    <button type="button" data-isbn="0132350882">Valid 10-digit</button>
    <button type="button" class="bad-btn" data-isbn="9780132350884">Duplicate ISBN</button>
    <button type="button" class="bad-btn" data-isbn="12345">Invalid (5 digits)</button>
  </div>
  <p class="mini" style="margin:8px 0 6px"><b>Test Cover Image Upload</b></p>
  <div class="preset-row">
    <button type="button" data-file="cover.jpg|1.2|1200|800">Wide JPG (1200×800, 1.2 MB)</button>
    <button type="button" data-file="tall.png|0.9|600|1400">Tall PNG (600×1400, 0.9 MB)</button>
    <button type="button" class="bad-btn" data-file="notes.pdf|0.4|800|800">PDF (0.4 MB)</button>
    <button type="button" class="bad-btn" data-file="huge.png|3.4|1200|1200">Oversized PNG (3.4 MB)</button>
  </div>
  <div class="med-toast lib-out"></div>
  <div class="crop-stage">
    <div><div class="mini" style="text-align:center;margin-bottom:4px">Original (gold box = crop area)</div><div class="crop-src" style="width:120px;height:80px"><div class="crop-window" style="width:60px;height:80px"></div></div></div>
    <div class="crop-arrow">➜</div>
    <div><div class="mini" style="text-align:center;margin-bottom:4px">Saved output</div><div class="crop-dst"><span class="dst-lbl">300×400 px<br>(no stretch!)</span></div></div>
  </div>
</div></div>"""
        + reveal(
            "Press to reveal complete Assignment 2 solution (setup, code, tests & summary)",
            code(
                "bash",
                """pip install django pillow
django-admin startproject librarysite
cd librarysite
python manage.py startapp books""",
            )
            + tabs(
                [
                    (
                        "settings.py & structure",
                        code(
                            "text",
                            """librarysite/
├── manage.py
├── librarysite/ (settings.py, urls.py)
└── books/
    ├── models.py, forms.py, views.py, urls.py
    └── templates/books/ (add_book.html, book_list.html)""",
                        )
                        + code(
                            "python",
                            """INSTALLED_APPS = [
    'django.contrib.admin', 'django.contrib.auth',
    'django.contrib.contenttypes', 'django.contrib.sessions',
    'django.contrib.messages', 'django.contrib.staticfiles',
    'books',
]

import os
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')""",
                        ),
                    ),
                    (
                        "books/models.py",
                        code(
                            "python",
                            """from django.db import models
from PIL import Image, ImageOps


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    isbn = models.CharField(max_length=13, unique=True)
    publication_year = models.PositiveIntegerField()
    cover_image = models.ImageField(upload_to='book_covers/', blank=True, null=True)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        if self.cover_image:
            image_path = self.cover_image.path
            with Image.open(image_path) as img:
                image_format = img.format
                img = ImageOps.fit(img, (300, 400), method=Image.Resampling.LANCZOS)
                if image_format == 'JPEG':
                    img = img.convert('RGB')
                img.save(image_path, format=image_format)""",
                        ),
                    ),
                    (
                        "books/forms.py",
                        code(
                            "python",
                            """import os
from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'isbn', 'publication_year', 'cover_image']

    def clean_isbn(self):
        isbn = self.cleaned_data['isbn'].replace('-', '').strip()
        if not isbn.isdigit() or len(isbn) not in (10, 13):
            raise forms.ValidationError("Enter a valid 10-digit or 13-digit ISBN.")
        existing = Book.objects.filter(isbn=isbn)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise forms.ValidationError("A book with this ISBN already exists.")
        return isbn

    def clean_cover_image(self):
        image = self.cleaned_data.get('cover_image')
        if image:
            extension = os.path.splitext(image.name)[1].lower()
            if extension not in ['.jpg', '.jpeg', '.png']:
                raise forms.ValidationError("Only JPG, JPEG and PNG images are allowed.")
            if not image.content_type.startswith('image/'):
                raise forms.ValidationError("The uploaded file is not an image.")
            if image.size > 2 * 1024 * 1024:
                raise forms.ValidationError("Image size must be under 2 MB.")
        return image""",
                        ),
                    ),
                    (
                        "views, templates & URLs",
                        code(
                            "python",
                            """# books/views.py
from django.shortcuts import render, redirect
from .forms import BookForm
from .models import Book

def add_book(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'books/add_book.html', {'form': form})

def book_list(request):
    return render(request, 'books/book_list.html', {'books': Book.objects.all().order_by('title')})

# books/urls.py
from django.urls import path
from . import views
urlpatterns = [path('', views.book_list, name='book_list'), path('add/', views.add_book, name='add_book')]

# librarysite/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
urlpatterns = [path('admin/', admin.site.urls), path('', include('books.urls'))]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)""",
                        )
                        + code(
                            "django",
                            """<!-- add_book.html -->
<h2>Add a New Book</h2>
<form method="post" enctype="multipart/form-data">
  {% csrf_token %}{{ form.as_p }}<button type="submit">Save Book</button>
</form>
<p><a href="{% url 'book_list' %}">View all books</a></p>

<!-- book_list.html -->
<h2>Library Book List</h2>
<p><a href="{% url 'add_book' %}">Add another book</a></p>
{% for book in books %}
  <div>
    <h3>{{ book.title }}</h3>
    <p>{{ book.author }} | ISBN: {{ book.isbn }} | {{ book.publication_year }}</p>
    {% if book.cover_image %}
      <img src="{{ book.cover_image.url }}" width="150" height="200" alt="Cover of {{ book.title }}">
    {% endif %}
  </div><hr>
{% empty %}<p>No books have been added yet.</p>{% endfor %}""",
                        ),
                    ),
                ]
            )
            + code("bash", "python manage.py makemigrations\npython manage.py migrate\npython manage.py runserver")
            + table(
                ["Test", "Expected Result"],
                [
                    ["Valid ISBN on <code>/add/</code>", "Saved &amp; redirected to book list."],
                    ["Duplicate ISBN", "Error: A book with this ISBN already exists."],
                    ["Invalid ISBN", "Error asking for a 10-digit or 13-digit ISBN."],
                    ["JPG/PNG under 2 MB", "Saved in <code>media/book_covers/</code> &amp; resized to 300×400 px."],
                    ["PDF/TXT upload", "Error: only JPG, JPEG and PNG images are allowed."],
                    ["Image &gt; 2 MB", "Error: image size must be under 2 MB."],
                ],
            ),
            "Hide Library Book Management solution",
        ),
    )

    # =========================================================================
    # Q5: RESTAURANT ORDERS DASHBOARD (OLD d7)
    # =========================================================================
    b += block(
        "restaurant",
        "🍽️ Q5. Restaurant Orders Dashboard (8 tasks — tested project)",
        table(
            ["#", "Task", "Django ORM / View pattern"],
            [
                ["1", "Top 3 restaurants", "<code>.exclude(status='Cancelled').values('restaurant__name').annotate(revenue=Sum('amount')).order_by('-revenue')[:3]</code>"],
                ["2", "Min amount filter", "<code>request.GET.get('min')</code> + <code>filter(amount__gte=min)</code>"],
                ["3", "Most popular food", "<code>values('food_item').annotate(total_qty=Sum('quantity')).order_by('-total_qty').first()</code>"],
                ["4", "% cancelled", "two <code>count()</code> calls + division"],
                ["5", "City-wise sales", "group by <code>restaurant__city</code>; bar width via HTML div"],
                ["6", "Customer history", "<code>customer/&lt;int:id&gt;/</code> + <code>customer.orders.all()</code>"],
                ["7", "Export CSV", "<code>HttpResponse(content_type='text/csv')</code> + <code>csv.writer</code>"],
                ["8", "Add new order", "<code>ModelForm</code> + POST → <code>save()</code> → redirect"],
            ],
        )
        + reveal(
            "Press to reveal full tested Restaurant project code + follow-ups",
            tabs(
                [
                    ("models.py", code("python", src("django_restaurant/orders/models.py"))),
                    ("admin.py", code("python", src("django_restaurant/orders/admin.py"))),
                    ("forms.py", code("python", src("django_restaurant/orders/forms.py"))),
                    ("urls.py", code("python", "# orders/urls.py\n" + src("django_restaurant/orders/urls.py")) + code("python", "# restaurant_site/urls.py\n" + src("django_restaurant/restaurant_site/urls.py"))),
                    ("views.py", code("python", src("django_restaurant/orders/views.py"))),
                    ("templates", code("django", src("django_restaurant/orders/templates/orders/dashboard.html")) + code("django", "{# add_order.html #}\n" + src("django_restaurant/orders/templates/orders/add_order.html"))),
                    ("Follow-ups", code("python", f"""# Delhi orders with amount >= 500 -> {D_OUT['I']}
Order.objects.filter(restaurant__city="Delhi", amount__gte=500)
# Search biryani -> {D_OUT['D']} matches
Order.objects.filter(food_item__icontains="biryani")
# Aggregate -> {D_OUT['F']}
Order.objects.aggregate(total=Sum("amount"), average=Avg("amount"))
# January orders -> {D_OUT['M']}
Order.objects.filter(order_date__range=["2026-01-01", "2026-01-31"])""")),
                ]
            )
            + code("bash", "python manage.py migrate\npython manage.py seed_orders\npython manage.py runserver\npython manage.py test   # 8 tests pass"),
            "Hide Restaurant project code",
        )
        + '<div class="exam-timer" data-plan=\'[{"m":10,"t":"Read + models","d":"underline nouns, write the 3 models","c":"#1b6fa8"},{"m":10,"t":"Migrate + admin","d":"makemigrations, migrate, register","c":"#0a8f4e"},{"m":10,"t":"URLs","d":"routes + include","c":"#6366f1"},{"m":25,"t":"Views","d":"dashboard, forms, reports","c":"#0ea5e9"},{"m":15,"t":"Templates","d":"forms with csrf_token","c":"#f59e0b"},{"m":10,"t":"Dry run","d":"check names, brackets, imports","c":"#ef4444"},{"m":10,"t":"Viva notes","d":"one reason per file","c":"#8b5cf6"}]\'>'
        + '<h3>⏱️ 90-minute exam mock timer</h3><div class="clock">1:30:00</div><div class="timeline"></div><p class="now mini"></p><p><button class="btn start">▶ Start</button> <button class="btn ghost reset">Reset</button></p></div>',
    )
    return b


def d8_viva():
    b = hero(
        "Django · Viva Deck (Lesson 8)",
        "Viva questions — press to reveal &amp; master",
        "Every Django viva question in one deck — including <b>Cookies &amp; PRG</b>, <b>Sessions &amp; HTTP 403/405</b>, <b>ORM &amp; atomic updates</b>, <b>File uploads &amp; Pillow</b>, and <b>your practical code</b>. Say the answer aloud before pressing reveal!",
    )

    mv_mvt = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill">Browser</span> ➜ <span class="mv-pill ac">urls.py</span> ➜ <span class="mv-pill ac">View</span> ➜ <span class="mv-pill">Model/DB</span> ➜ <span class="mv-pill ok">Template</span></div></div>'
    mv_getpost = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill">GET</span> reads · data in URL <code>?min=300</code> &nbsp;|&nbsp; <span class="mv-pill ac">POST</span> writes · data in body + CSRF</div></div>'
    mv_cs = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill">Cookie</span> stored in <b>browser</b> (4 KB, theme) &nbsp;|&nbsp; <span class="mv-pill ok">Session</span> stored on <b>server</b> (login, exam timer)</div></div>'
    mv_agg = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill">aggregate()</span> 40 rows ➜ <b>1 dict</b> &nbsp;|&nbsp; <span class="mv-pill ac">annotate()</span> 40 rows ➜ <b>1 value per group</b></div></div>'
    mv_http = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill ok">200 OK</span> <span class="mv-pill ac">302 Redirect</span> <span class="mv-pill bad">403 Forbidden (expired)</span> <span class="mv-pill bad">405 Wrong method</span></div></div>'
    mv_up = '<div class="mini-vis"><div class="mv-row"><span class="mv-pill ac">enctype="multipart/form-data"</span> + <span class="mv-pill ac">request.FILES</span> + <span class="mv-pill ok">MEDIA_ROOT</span></div></div>'
    mv_od = (
        '<div class="mini-vis od-lab">'
        '<div class="od-row"><span class="od-node od-parent">Customer id=1</span> ➜ <span class="od-node od-child" data-orig="Order #1 (cust=1)">Order #1 (cust=1)</span> <span class="od-node od-child" data-orig="Order #2 (cust=1)">Order #2 (cust=1)</span></div>'
        '<div class="preset-row" style="margin:6px 0">'
        '<button type="button" data-od="CASCADE">Delete: CASCADE</button>'
        '<button type="button" data-od="PROTECT">Delete: PROTECT</button>'
        '<button type="button" data-od="SET_NULL">Delete: SET_NULL</button>'
        '<button type="button" data-od="reset">Reset</button></div>'
        '<div class="mini od-msg">Click a delete rule to watch what happens to the child Orders!</div></div>'
    )

    qs = [
        ("d-what", "basics", "What is Django?", "A free Python web framework that comes 'batteries-included': ORM, admin panel, forms, authentication, and security.", ""),
        ("d-mvt", "basics", "What is MVT?", "Model (database tables), View (logic), Template (HTML output) — Django's version of MVC.", mv_mvt),
        ("d-projapp", "basics", "Project vs app?", "A project is the whole website + settings. An app is one focused module inside it (e.g. <code>books</code>, <code>inventory</code>).", ""),
        ("d-manage", "basics", "What does manage.py do?", "Command-line helper for <code>runserver</code>, <code>makemigrations</code>, <code>migrate</code>, <code>shell</code>, <code>test</code>, and <code>createsuperuser</code>.", ""),
        ("d-set", "basics", "What is settings.py?", "Central config: <code>INSTALLED_APPS</code>, <code>DATABASES</code>, templates, <code>DEBUG</code>, static/media paths, and secret key.", ""),
        ("d-venv", "basics", "What is a virtual environment?", "An isolated folder of Python packages for one project so versions don't conflict across projects.", ""),
        ("d-db", "basics", "What is Django's default database?", "SQLite — a single local file <code>db.sqlite3</code> requiring zero setup.", ""),
        ("d-view", "urls", "What is a view?", "A Python function or class that takes an <code>HttpRequest</code> and returns an <code>HttpResponse</code>.", ""),
        ("d-urls", "urls", "What does urls.py do?", "Maps URL patterns to views using <code>path()</code>. <code>include()</code> lets each app organize its own routes.", ""),
        ("d-name", "urls", "Why give URLs a name?", "So templates use <code>{% url 'name' %}</code> and views use <code>redirect('name')</code> instead of hardcoding paths.", ""),
        ("d-re", "urls", "path() vs re_path()?", "<code>path()</code> uses clean converters (<code>&lt;int:id&gt;</code>). <code>re_path()</code> supports full regular expressions.", ""),
        ("d-gp", "urls", "GET vs POST?", "GET reads data and puts params in the URL. POST sends data in the request body to create/update data (protected by CSRF).", mv_getpost),
        ("d-404", "urls", "How do you handle a missing object/page?", "<code>get_object_or_404(Model, pk=id)</code> or raise <code>Http404</code>; custom <code>404.html</code> renders when <code>DEBUG=False</code>.", ""),
        ("d-rrr", "urls", "HttpResponse vs render vs redirect?", "<code>HttpResponse</code> sends raw text; <code>render</code> fills an HTML template; <code>redirect</code> sends a 302 to another URL.", ""),
        ("d-403", "urls", "HTTP 403 vs 405?", "<b>403 Forbidden:</b> valid request method, but access denied (e.g. exam expired). <b>405 Method Not Allowed:</b> wrong HTTP verb (e.g. GET sent to a POST-only URL).", mv_http),
        ("d-dtl", "templates", "What is the Django Template Language?", "Mini syntax inside HTML: <code>{{ var }}</code> to print, <code>{% tag %}</code> for logic, <code>|filter</code> to transform, <code>{# #}</code> for comments.", ""),
        ("d-inh", "templates", "What is template inheritance?", "A base HTML defines shared layout + <code>{% block %}</code> slots; child templates use <code>{% extends %}</code> to fill them.", ""),
        ("d-ctx", "templates", "How do you pass data to a template?", "Via a context dictionary passed as the 3rd argument to <code>render(request, tpl, context)</code>.", ""),
        ("d-tags", "templates", "Name common template tags.", "<code>for</code>, <code>if</code>, <code>url</code>, <code>include</code>, <code>extends</code>, <code>block</code>, <code>static</code>, <code>csrf_token</code>.", ""),
        ("d-dbg", "templates", "How do you debug & test in Django?", "Read the debug traceback (<code>DEBUG=True</code>), run <code>manage.py check</code>, write <code>TestCase</code> tests in <code>tests.py</code> and run <code>manage.py test</code>.", ""),
        ("d-csrf", "forms", "What is CSRF and how does Django block it?", "Cross-Site Request Forgery tricks your browser into submitting unintended actions. Django injects a secret token via <code>{% csrf_token %}</code> and rejects POSTs without it.", ""),
        ("d-fmf", "forms", "Form vs ModelForm?", "<code>Form</code> defines fields manually. <code>ModelForm</code> generates fields from a model and provides <code>form.save()</code>.", ""),
        ("d-val", "forms", "clean_<field>() vs clean()?", "<code>clean_isbn()</code> validates a single field. <code>clean()</code> validates across multiple fields together (like <code>expiry_date</code> + <code>is_available_for_sale</code>).", ""),
        ("d-prg", "forms", "Why redirect after POST (PRG pattern)?", "Post-Redirect-Get stops refreshing the browser from resubmitting the POST form and creating duplicate records.", ""),
        ("d-reqp", "forms", "What does @require_POST do?", "A decorator that automatically rejects non-POST requests (like GET) with HTTP 405 Method Not Allowed.", ""),
        ("d-files", "forms", "What 3 things are needed for file/image uploads?", "<code>enctype=\"multipart/form-data\"</code> on the HTML form, <code>request.FILES</code> in the view, and <code>MEDIA_URL</code>/<code>MEDIA_ROOT</code> in <code>settings.py</code>.", mv_up),
        ("d-fit", "forms", "Why ImageOps.fit() instead of resize()?", "<code>resize()</code> stretches images if aspect ratios differ. <code>ImageOps.fit((300, 400))</code> center-crops and scales proportionally without distortion.", ""),
        ("d-model", "models", "What is a model?", "A Python class inheriting from <code>models.Model</code> that maps to a database table (attributes = columns).", ""),
        ("d-mig", "models", "makemigrations vs migrate?", "<code>makemigrations</code> creates migration plan files in <code>migrations/</code>. <code>migrate</code> executes those plans to update database tables.", ""),
        ("d-orm", "models", "What is the ORM?", "Object-Relational Mapper: lets you write Python queries (<code>.filter()</code>) instead of raw SQL.", ""),
        ("d-fge", "models", "filter() vs get() vs exclude()?", "<code>filter</code> returns a QuerySet of matches. <code>get</code> returns exactly 1 (raises if 0 or &gt;1). <code>exclude</code> returns everything except matches.", ""),
        ("d-agg", "models", "aggregate() vs annotate()?", "<code>aggregate()</code> computes one summary for the entire table. <code>annotate()</code> attaches a calculated field to each row/group.", mv_agg),
        ("d-fk", "models", "What is ForeignKey & on_delete?", "A many-to-one link to another model. <code>on_delete</code> defines what happens to child rows when the parent is deleted — test it below!", mv_od),
        ("d-rel", "models", "What is related_name?", "The reverse accessor name from the parent back to children, e.g. <code>customer.orders.all()</code>.", ""),
        ("d-atom", "models", "Why use transaction.atomic() and F() when updating stock?", "<code>atomic()</code> rolls back both writes if one fails. <code>F('available_quantity') + qty</code> increments safely inside SQL without race conditions.", ""),
        ("d-uniq", "models", "Why keep unique=True on Book.isbn if clean_isbn() already checks it?", "<code>clean_isbn()</code> gives a friendly form error; <code>unique=True</code> enforces uniqueness at the database level even against simultaneous inserts or shell scripts.", ""),
        ("d-adm", "models", "What is Django admin, groups & permissions?", "Built-in CRUD dashboard registered in <code>admin.py</code>. Each model gets add/change/delete/view permissions; groups bundle permissions for users.", ""),
        ("d-mydb", "models", "How do you switch from SQLite to MySQL?", "Install <code>mysqlclient</code>, update <code>DATABASES</code> in <code>settings.py</code> (ENGINE, NAME, USER, PASSWORD, HOST, PORT), then run <code>migrate</code>.", ""),
        ("d-cs", "auth", "Cookie vs session?", "Cookies store small data in the browser (editable by user). Sessions store data on the server; the browser holds only a <code>sessionid</code> cookie.", mv_cs),
        ("d-ck", "auth", "How do you set and read a cookie in Django?", "Write with <code>response.set_cookie('theme', 'dark', max_age=30*24*60*60)</code>; read with <code>request.COOKIES.get('theme', 'light')</code>.", ""),
        ("d-sexp", "auth", "Why use sessions instead of cookies for the exam timer?", "A student could edit a cookie timestamp in DevTools to extend their exam. Keeping <code>exam_started_at</code> in the server session prevents tampering.", ""),
        ("d-login", "auth", "How do you log a user in?", "<code>authenticate()</code> verifies credentials; <code>login(request, user)</code> persists the user ID in the session.", ""),
        ("d-prot", "auth", "How do you protect a view?", "<code>@login_required</code> redirects guests to <code>LOGIN_URL</code>; <code>@permission_required</code> checks specific permissions.", ""),
        ("d-pwd", "auth", "How are passwords stored?", "As one-way cryptographic hashes — never plain text. Always use <code>create_user()</code> or <code>set_password()</code>.", ""),
        ("d-c1", "code", "How do your Medical Store ORM reports work?", "Low stock uses <code>filter(available_quantity__lte=threshold)</code>; expired uses <code>filter(expiry_date__lt=timezone.localdate())</code>, both with <code>select_related('category')</code>.", ""),
        ("d-c2", "code", "How do you block expired medicines from sale?", "Both <code>Medicine.clean()</code> and <code>MedicineForm.clean()</code> check <code>expiry_date &lt; today and is_available_for_sale</code> and raise a <code>ValidationError</code>.", ""),
        ("d-c3", "code", "Explain your restaurant dashboard view.", "It computes top-3 revenue (values+annotate+Sum), popular food, cancelled %, city sales, and filtered rows, then passes them in one context dict to <code>render()</code>.", ""),
        ("d-c4", "code", "How does CSV export work in Django?", "Returns <code>HttpResponse(content_type='text/csv')</code> with <code>Content-Disposition: attachment</code> and writes rows using Python's <code>csv.writer</code>.", ""),
    ]
    cats = [
        ("all", "All"),
        ("basics", "Basics"),
        ("urls", "Views/URLs/HTTP"),
        ("templates", "Templates"),
        ("forms", "Forms/Files"),
        ("models", "Models/ORM/Atomic"),
        ("auth", "Cookies/Sessions/Auth"),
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
            "Viva tip",
            "<p>Draw <b>Browser → urls.py → View → Model/DB → Template → Browser</b>. If you can trace a request and explain why each layer exists, you can answer almost any follow-up.</p>",
        ),
    )
    return b
