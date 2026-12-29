"""Django Lesson 9: Extra exam practice questions & complete worked solutions."""
from lib import *


def d9():
    b = hero(
        "Django · Lesson 9",
        "Extra exam questions (solved)",
        "Four high-probability practical exam problems — <b>Medical Store Inventory</b>, <b>Cookie Theme Switcher</b>, <b>Timed Session Exam</b>, and <b>Library Book Management (Assignment 2)</b> — ready to study and write on paper.",
    )

    b += block(
        "jump",
        "🧭 Jump to a question",
        grid(
            [
                ("💊", "1. Medical Store", "ForeignKey models, atomic stock update, ORM low-stock &amp; expired reports, negative/expiry rules."),
                ("🌗", "2. Cookie Theme", "Save light/dark theme for 30 days using <code>set_cookie</code> &amp; <code>COOKIES</code> (two-view + single-view)."),
                ("⏱️", "3. Session Exam Timer", "4-hour timed online exam using <code>request.session</code>, <code>set_expiry</code>, 403 &amp; 405 checks."),
                ("📚", "4. Library Books (A2)", "Unique ISBN validation + JPG/PNG 2 MB upload auto-resized to 300×400 px with Pillow."),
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
            """<p>Create a <b>Medical Store Inventory</b> Django application with the following models:</p>
<ul>
  <li><b>MedicineCategory</b>: <code>category_name</code></li>
  <li><b>Medicine</b>: <code>medicine_name</code>, <code>medicine_code</code>, <code>category</code> (ForeignKey), <code>price</code>, <code>available_quantity</code>, <code>expiry_date</code>, <code>is_available_for_sale</code></li>
  <li><b>Purchase</b>: <code>medicine</code> (ForeignKey), <code>quantity_purchased</code>, <code>purchased_date</code>, <code>supplier_name</code></li>
</ul>
<p><b>A)</b> Create forms and views to <b>add medicines</b> and <b>record purchases</b>. Display medicines with their category, price, quantity, and expiry date.<br>
<b>B)</b> Implement <b>automatic stock updates</b> after recording purchases. Create <b>ORM reports</b> for <b>low-stock</b> medicines and <b>expired</b> medicines. Prevent <b>negative prices and quantities</b>, and do <b>not</b> allow expired medicines to be marked as available for sale.</p>""",
        )
        + "<h3>Step 0: Setup &amp; structure</h3>"
        + code(
            "bash",
            """django-admin startproject medstore
cd medstore
python manage.py startapp inventory
# Add 'inventory' to INSTALLED_APPS in medstore/settings.py""",
            "Project setup",
        )
        + "<h3>Step 1: Models with validators &amp; expiry rule</h3>"
        + code(
            "python",
            """# inventory/models.py
from decimal import Decimal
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
        MedicineCategory,
        on_delete=models.CASCADE,
        related_name="medicines",
    )
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    available_quantity = models.PositiveIntegerField(
        default=0,
        validators=[MinValueValidator(0)],
    )
    expiry_date = models.DateField()
    is_available_for_sale = models.BooleanField(default=True)

    def clean(self):
        super().clean()
        if self.price is not None and self.price < 0:
            raise ValidationError({"price": "Price cannot be negative."})
        if self.available_quantity is not None and self.available_quantity < 0:
            raise ValidationError({"available_quantity": "Quantity cannot be negative."})
        if (
            self.expiry_date
            and self.expiry_date < timezone.localdate()
            and self.is_available_for_sale
        ):
            raise ValidationError(
                {"is_available_for_sale": "Expired medicines cannot be marked available for sale."}
            )

    def __str__(self):
        return f"{self.medicine_name} ({self.medicine_code})"


class Purchase(models.Model):
    medicine = models.ForeignKey(
        Medicine,
        on_delete=models.CASCADE,
        related_name="purchases",
    )
    quantity_purchased = models.PositiveIntegerField(
        validators=[MinValueValidator(1)],
    )
    purchased_date = models.DateField(default=timezone.localdate)
    supplier_name = models.CharField(max_length=150)

    def __str__(self):
        return f"{self.medicine.medicine_code} +{self.quantity_purchased} ({self.supplier_name})"
""",
            "inventory/models.py",
        )
        + "<h3>Step 2: Forms with validation</h3>"
        + code(
            "python",
            """# inventory/forms.py
from django import forms
from django.utils import timezone
from .models import Medicine, Purchase


class MedicineForm(forms.ModelForm):
    class Meta:
        model = Medicine
        fields = [
            "medicine_name",
            "medicine_code",
            "category",
            "price",
            "available_quantity",
            "expiry_date",
            "is_available_for_sale",
        ]
        widgets = {
            "expiry_date": forms.DateInput(attrs={"type": "date"}),
        }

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
        widgets = {
            "purchased_date": forms.DateInput(attrs={"type": "date"}),
        }

    def clean_quantity_purchased(self):
        qty = self.cleaned_data["quantity_purchased"]
        if qty <= 0:
            raise forms.ValidationError("Purchased quantity must be at least 1.")
        return qty
""",
            "inventory/forms.py",
        )
        + "<h3>Step 3: Views (stock update + ORM reports)</h3>"
        + code(
            "python",
            """# inventory/views.py
from django.db import transaction
from django.db.models import F
from django.shortcuts import redirect, render
from django.utils import timezone
from .forms import MedicineForm, PurchaseForm
from .models import Medicine

LOW_STOCK_THRESHOLD = 10


def medicine_list(request):
    medicines = Medicine.objects.select_related("category").order_by("medicine_name")
    today = timezone.localdate()
    return render(
        request,
        "inventory/medicine_list.html",
        {"medicines": medicines, "today": today, "threshold": LOW_STOCK_THRESHOLD},
    )


def add_medicine(request):
    if request.method == "POST":
        form = MedicineForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("medicine_list")
    else:
        form = MedicineForm()
    return render(request, "inventory/add_medicine.html", {"form": form})


def record_purchase(request):
    if request.method == "POST":
        form = PurchaseForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                purchase = form.save()
                # Atomic database-side increment prevents lost updates
                Medicine.objects.filter(pk=purchase.medicine_id).update(
                    available_quantity=F("available_quantity") + purchase.quantity_purchased
                )
            return redirect("medicine_list")
    else:
        form = PurchaseForm()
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
    return render(
        request,
        "inventory/reports.html",
        {
            "low_stock": low_stock,
            "expired": expired,
            "threshold": LOW_STOCK_THRESHOLD,
            "today": today,
        },
    )
""",
            "inventory/views.py",
        )
        + "<h3>Step 4: URLs &amp; minimal templates</h3>"
        + tabs(
            [
                (
                    "inventory/urls.py",
                    code(
                        "python",
                        """from django.urls import path
from . import views

urlpatterns = [
    path("", views.medicine_list, name="medicine_list"),
    path("medicines/add/", views.add_medicine, name="add_medicine"),
    path("purchases/add/", views.record_purchase, name="record_purchase"),
    path("reports/", views.reports, name="reports"),
]
# In medstore/urls.py:  path("", include("inventory.urls"))""",
                    ),
                ),
                (
                    "medicine_list.html",
                    code(
                        "django",
                        """<h2>Medical Store Inventory</h2>
<p>
  <a href="{% url 'add_medicine' %}">Add Medicine</a> |
  <a href="{% url 'record_purchase' %}">Record Purchase</a> |
  <a href="{% url 'reports' %}">Reports</a>
</p>
<table border="1" cellpadding="6">
  <tr>
    <th>Name</th><th>Code</th><th>Category</th>
    <th>Price</th><th>Qty</th><th>Expiry</th><th>For Sale?</th>
  </tr>
  {% for m in medicines %}
  <tr>
    <td>{{ m.medicine_name }}</td>
    <td>{{ m.medicine_code }}</td>
    <td>{{ m.category.category_name }}</td>
    <td>{{ m.price }}</td>
    <td>{{ m.available_quantity }}</td>
    <td>{{ m.expiry_date }}</td>
    <td>
      {% if m.expiry_date < today %}Expired
      {% elif m.is_available_for_sale %}Yes
      {% else %}No{% endif %}
    </td>
  </tr>
  {% empty %}
  <tr><td colspan="7">No medicines added yet.</td></tr>
  {% endfor %}
</table>""",
                    ),
                ),
                (
                    "add_medicine / record_purchase",
                    code(
                        "django",
                        """<!-- inventory/templates/inventory/add_medicine.html -->
<h2>Add Medicine</h2>
<form method="post">
  {% csrf_token %}
  {{ form.as_p }}
  <button type="submit">Save Medicine</button>
</form>

<!-- inventory/templates/inventory/record_purchase.html -->
<h2>Record Purchase</h2>
<form method="post">
  {% csrf_token %}
  {{ form.as_p }}
  <button type="submit">Record &amp; Update Stock</button>
</form>""",
                    ),
                ),
                (
                    "reports.html",
                    code(
                        "django",
                        """<h2>Inventory Reports ({{ today }})</h2>

<h3>Low Stock Medicines (Qty &lt;= {{ threshold }})</h3>
<ul>
  {% for m in low_stock %}
    <li>{{ m.medicine_name }} ({{ m.category.category_name }}) — Qty: {{ m.available_quantity }}</li>
  {% empty %}
    <li>No low-stock medicines.</li>
  {% endfor %}
</ul>

<h3>Expired Medicines</h3>
<ul>
  {% for m in expired %}
    <li>{{ m.medicine_name }} ({{ m.category.category_name }}) — Expired: {{ m.expiry_date }}</li>
  {% empty %}
    <li>No expired medicines.</li>
  {% endfor %}
</ul>""",
                    ),
                ),
            ]
        )
        + call(
            "tip",
            "Why <code>transaction.atomic()</code> + <code>F()</code>?",
            "<p><code>with transaction.atomic():</code> ensures saving the purchase and updating stock either <b>both succeed</b> or <b>both roll back</b>. <code>F(\"available_quantity\") + qty</code> tells SQL to add directly in the database so two purchases at the same time never overwrite each other.</p>",
        )
        + call(
            "warn",
            "Also register categories in admin.py",
            "<p>Remember to run <code>makemigrations</code> + <code>migrate</code> and register <code>MedicineCategory</code>, <code>Medicine</code>, and <code>Purchase</code> in <code>inventory/admin.py</code> so you can add categories before adding medicines.</p>",
        )
        + quiz(
            "Which ORM query finds all medicines that have already expired?",
            [
                "Medicine.objects.filter(expiry_date__gt=timezone.localdate())",
                "Medicine.objects.filter(expiry_date__lt=timezone.localdate())",
                "Medicine.objects.exclude(is_available_for_sale=True)",
            ],
            1,
            "<code>__lt</code> means strictly less than today's date, which matches every medicine whose expiry date has already passed.",
        ),
    )

    # =========================================================================
    # Q2: COOKIE THEME SWITCHER (USER SNIPPET + SCREENSHOTS 1 & 2)
    # =========================================================================
    b += block(
        "cookie-theme",
        "🌗 Q2. Theme Switcher Using Cookies (30 days)",
        call(
            "paper",
            "Likely exam question for this solution",
            """<p>Create a Django app (e.g., <code>news</code>) that lets a user switch between <b>Light</b> and <b>Dark</b> mode using a POST form with CSRF protection.</p>
<ul>
  <li>Save the selected theme in a <b>browser cookie</b> named <code>theme</code> that expires after <b>30 days</b>.</li>
  <li>Only allow valid values (<code>"light"</code> or <code>"dark"</code>); default to <code>"light"</code> when the cookie is missing or invalid.</li>
  <li>Apply the saved theme automatically whenever the user revisits the page.</li>
</ul>""",
        )
        + tabs(
            [
                (
                    "Option A: Two-view PRG (from screenshots)",
                    code(
                        "python",
                        """# news/views.py
from django.http import HttpResponseBadRequest
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

themes = {"dark", "light"}
theme_cookie_age = 30 * 24 * 60 * 60  # 30 days in seconds (2,592,000)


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
    response.set_cookie(
        "theme",
        theme,
        max_age=theme_cookie_age,
    )
    return response""",
                        "news/views.py (recommended — Post/Redirect/Get)",
                    )
                    + code(
                        "django",
                        """<!DOCTYPE html>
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
                        "news/templates/news/home.html",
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
                        "news/urls.py",
                    ),
                ),
                (
                    "Option B: Single-view change_theme",
                    code(
                        "python",
                        """# views.py (shorter single-view version)
from django.shortcuts import render


def change_theme(request):
    if request.method == "POST":
        theme = request.POST.get("theme")
        if theme in ["light", "dark"]:
            response = render(request, "theme.html", {"theme": theme})

            # Cookie expires after 30 days
            response.set_cookie(
                "theme",
                theme,
                max_age=30 * 24 * 60 * 60,
            )
            return response

    # Read saved theme
    theme = request.COOKIES.get("theme", "light")
    if theme not in ["light", "dark"]:
        theme = "light"
    return render(request, "theme.html", {"theme": theme})""",
                        "Single-view version (closing ')' fixed!)",
                    )
                    + call(
                        "warn",
                        "Paper typo check",
                        "<p>In the pasted snippet, the final line was missing a closing <code>)</code> at the end of <code>render(request, 'theme.html', {'theme': theme})</code>. Always match brackets in your dry run!</p>",
                    ),
                ),
            ]
        )
        + call(
            "simple",
            "Why Option A (two views + redirect) is better in viva",
            "<p><b>1.</b> <code>@require_POST</code> blocks accidental GET requests to <code>/set-theme/</code> (returns HTTP 405).<br><b>2.</b> <code>redirect(\"news:home\")</code> uses the <b>PRG (Post-Redirect-Get)</b> pattern so refreshing the page does not resubmit the form.<br><b>3.</b> <code>response.set_cookie(...)</code> must be attached to the <b>response object</b> returned to the browser, while reading uses <code>request.COOKIES.get(...)</code>.</p>",
        ),
    )

    # =========================================================================
    # Q3: TIMED ONLINE EXAM USING SESSIONS (SCREENSHOTS 3 & 4)
    # =========================================================================
    b += block(
        "session-exam",
        "⏱️ Q3. Timed Online Exam Using Sessions",
        call(
            "paper",
            "Likely exam question for this solution",
            """<p>Create an online exam module (app: <code>student</code>) in Django using <b>sessions</b>:</p>
<ul>
  <li>When a student opens the start URL, store the current timestamp in <code>request.session["exam_started_at"]</code> and set the session expiry to <b>4 hours (240 minutes)</b>.</li>
  <li>Allow access to the exam page only if the exam has started and time has not expired; otherwise redirect to start or return <b>403 Forbidden</b>.</li>
  <li>Accept exam submission only via <b>POST</b> (return <b>405 Method Not Allowed</b> otherwise), and reject late submissions after time expires with <b>403 Forbidden</b>.</li>
</ul>""",
        )
        + code(
            "python",
            """# student/views.py
from django.http import HttpResponse, HttpResponseForbidden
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
            "student/views.py",
        )
        + tabs(
            [
                (
                    "student/templates/student/exam.html",
                    code(
                        "django",
                        """<!DOCTYPE html>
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
                    ),
                ),
                (
                    "student/urls.py",
                    code(
                        "python",
                        """from django.urls import path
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
            "simple",
            "Why sessions instead of cookies for an exam timer?",
            "<p>Cookies live in the student's browser, so a student could edit <code>exam_started_at</code> in DevTools to get extra time. <b>Sessions store data on the server</b> (the browser only holds an opaque <code>sessionid</code>), so the timestamp cannot be tampered with.</p>",
        )
        + call(
            "tip",
            "Clean notes for exam paper &amp; viva",
            """<p><b>1.</b> Notice how the screenshot had extra unused imports (<code>Http404</code>, <code>HttpRequest</code>, <code>escape</code>, <code>StudentForm</code>) — you only need the 4 imports above on paper.<br>
<b>2.</b> <code>if "exam_started_at" not in request.session:</code> prevents a student from resetting the timer by revisiting <code>/start/</code>.<br>
<b>3.</b> Remember <code>python manage.py migrate</code> is required so Django's <code>django_session</code> table exists.<br>
<b>4.</b> If a follow-up asks to stop resubmitting after submission, clear the key with <code>request.session.pop("exam_started_at", None)</code> after saving the answer.</p>""",
        )
        + quiz(
            "Which HTTP status code does <code>submit_exam</code> return if someone sends a GET request to <code>/submit/</code>?",
            ["403 Forbidden", "404 Not Found", "405 Method Not Allowed"],
            2,
            "<code>submit_exam</code> checks <code>if request.method != \"POST\": return HttpResponse(\"Method not allowed.\", status=405)</code>.",
        ),
    )

    # =========================================================================
    # Q4: DJANGO ASSIGNMENT 2 — LIBRARY BOOK MANAGEMENT SYSTEM
    # =========================================================================
    b += block(
        "library-books",
        "📚 Q4. Library Book Management System (Assignment 2)",
        call(
            "paper",
            "Questions (a) &amp; (b)",
            """<p><b>(a)</b> You are developing an online library management system. A librarian should be able to add a new book by entering its <b>title</b>, <b>author</b>, <b>ISBN</b>, and <b>publication year</b>. Create a Django form and view to add books. Ensure that every book has a <b>unique ISBN</b>, and display a useful validation error if the ISBN is already present.</p>
<p><b>(b)</b> The librarian should also be able to upload a <b>cover image</b> for each book. Create a form that accepts only <b>JPG, JPEG or PNG</b> images, limits the image size to <b>2 MB</b>, and automatically resizes the uploaded cover to <b>300 × 400 pixels</b> while maintaining the image proportions.</p>""",
        )
        + "<h3>Step 0: Project setup &amp; structure</h3>"
        + "<p>Pillow is used to open and resize uploaded cover images.</p>"
        + code(
            "bash",
            """pip install django pillow
django-admin startproject librarysite
cd librarysite
python manage.py startapp books""",
        )
        + code(
            "text",
            """librarysite/
├── manage.py
├── librarysite/
│   ├── settings.py
│   └── urls.py
└── books/
    ├── migrations/
    ├── models.py
    ├── forms.py
    ├── views.py
    ├── urls.py
    └── templates/
        └── books/
            ├── add_book.html
            └── book_list.html""",
            "Final project structure",
        )
        + "<h3>Step 1: Configure settings.py</h3>"
        + code(
            "python",
            """# librarysite/settings.py
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'books',
]

# At the bottom of settings.py, configure media files:
import os

MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')""",
            "librarysite/settings.py",
        )
        + "<h3>Step 2: Book model (unique ISBN + 300×400 resize)</h3>"
        + code(
            "python",
            """# books/models.py
from django.db import models
from PIL import Image, ImageOps


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    isbn = models.CharField(max_length=13, unique=True)
    publication_year = models.PositiveIntegerField()
    cover_image = models.ImageField(
        upload_to='book_covers/',
        blank=True,
        null=True,
    )

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if self.cover_image:
            image_path = self.cover_image.path
            with Image.open(image_path) as img:
                image_format = img.format
                img = ImageOps.fit(
                    img,
                    (300, 400),
                    method=Image.Resampling.LANCZOS,
                )
                if image_format == 'JPEG':
                    img = img.convert('RGB')
                img.save(image_path, format=image_format)""",
            "books/models.py",
        )
        + call(
            "simple",
            "Why <code>ImageOps.fit()</code>?",
            "<p><code>unique=True</code> adds a database-level uniqueness constraint for ISBN. <code>ImageOps.fit()</code> crops and resizes the image to exactly <b>300 × 400 pixels</b> without stretching it.</p>",
        )
        + "<h3>Step 3: BookForm (ISBN + image validation)</h3>"
        + code(
            "python",
            """# books/forms.py
import os
from django import forms
from .models import Book


class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = [
            'title',
            'author',
            'isbn',
            'publication_year',
            'cover_image',
        ]

    def clean_isbn(self):
        isbn = self.cleaned_data['isbn'].replace('-', '').strip()

        if not isbn.isdigit() or len(isbn) not in (10, 13):
            raise forms.ValidationError(
                "Enter a valid 10-digit or 13-digit ISBN."
            )

        existing = Book.objects.filter(isbn=isbn)
        if self.instance.pk:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise forms.ValidationError(
                "A book with this ISBN already exists."
            )

        return isbn

    def clean_cover_image(self):
        image = self.cleaned_data.get('cover_image')

        if image:
            extension = os.path.splitext(image.name)[1].lower()
            if extension not in ['.jpg', '.jpeg', '.png']:
                raise forms.ValidationError(
                    "Only JPG, JPEG and PNG images are allowed."
                )

            if not image.content_type.startswith('image/'):
                raise forms.ValidationError(
                    "The uploaded file is not an image."
                )

            if image.size > 2 * 1024 * 1024:
                raise forms.ValidationError(
                    "Image size must be under 2 MB."
                )

        return image""",
            "books/forms.py",
        )
        + "<p class='mini'>The form checks file extension, MIME content type, and file size. The model's <code>unique=True</code> adds a database-level safeguard for ISBN.</p>"
        + "<h3>Step 4–8: Views, templates &amp; URLs</h3>"
        + tabs(
            [
                (
                    "books/views.py",
                    code(
                        "python",
                        """from django.shortcuts import render, redirect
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
    books = Book.objects.all().order_by('title')
    return render(request, 'books/book_list.html', {'books': books})""",
                    )
                    + call("warn", "Don't forget <code>request.FILES</code>", "<p>Without <code>request.FILES</code> in the view (and <code>enctype=\"multipart/form-data\"</code> in the form), uploaded cover images are silently ignored.</p>"),
                ),
                (
                    "add_book.html",
                    code(
                        "django",
                        """<!DOCTYPE html>
<html>
<head>
    <title>Add Book</title>
</head>
<body>
    <h2>Add a New Book</h2>

    <form method="post" enctype="multipart/form-data">
        {% csrf_token %}
        {{ form.as_p }}
        <button type="submit">Save Book</button>
    </form>

    <p><a href="{% url 'book_list' %}">View all books</a></p>
</body>
</html>""",
                    ),
                ),
                (
                    "book_list.html",
                    code(
                        "django",
                        """<!DOCTYPE html>
<html>
<head>
    <title>Library Books</title>
</head>
<body>
    <h2>Library Book List</h2>

    <p><a href="{% url 'add_book' %}">Add another book</a></p>

    {% for book in books %}
        <div>
            <h3>{{ book.title }}</h3>
            <p>Author: {{ book.author }}</p>
            <p>ISBN: {{ book.isbn }}</p>
            <p>Publication Year: {{ book.publication_year }}</p>

            {% if book.cover_image %}
                <img src="{{ book.cover_image.url }}"
                     width="150" height="200"
                     alt="Cover of {{ book.title }}">
            {% endif %}
        </div>
        <hr>
    {% empty %}
        <p>No books have been added yet.</p>
    {% endfor %}
</body>
</html>""",
                    ),
                ),
                (
                    "books/urls.py & librarysite/urls.py",
                    code(
                        "python",
                        """# books/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.book_list, name='book_list'),
    path('add/', views.add_book, name='add_book'),
]

# librarysite/urls.py
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('books.urls')),
]

if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )""",
                    ),
                ),
            ]
        )
        + "<h3>Step 9: Run migrations &amp; start server</h3>"
        + code(
            "bash",
            """python manage.py makemigrations
python manage.py migrate
python manage.py runserver""",
        )
        + "<h3>Step 10: Testing checklist</h3>"
        + table(
            ["Test", "URL", "Expected Result"],
            [
                ["Add a book with a valid ISBN", "<code>http://127.0.0.1:8000/add/</code>", "Book is saved and the browser redirects to the book list."],
                ["Add another book with the same ISBN", "<code>http://127.0.0.1:8000/add/</code>", "Validation error: A book with this ISBN already exists."],
                ["Enter an invalid ISBN", "<code>http://127.0.0.1:8000/add/</code>", "Validation error asking for a 10-digit or 13-digit ISBN."],
                ["Upload a JPG or PNG cover under 2 MB", "<code>http://127.0.0.1:8000/add/</code>", "Image is saved in <code>media/book_covers/</code> and resized to 300 × 400 pixels."],
                ["Upload a PDF or TXT file", "<code>http://127.0.0.1:8000/add/</code>", "Validation error: only JPG, JPEG and PNG images are allowed."],
                ["Upload an image larger than 2 MB", "<code>http://127.0.0.1:8000/add/</code>", "Validation error: image size must be under 2 MB."],
                ["Open the home page", "<code>http://127.0.0.1:8000/</code>", "Saved books are displayed with their details and cover images."],
            ],
        )
        + "<h3>Summary of files created or changed</h3>"
        + table(
            ["File", "Purpose"],
            [
                ["<code>librarysite/settings.py</code>", "Registers the <code>books</code> app and configures media settings."],
                ["<code>librarysite/urls.py</code>", "Includes app URLs and serves media files during development."],
                ["<code>books/models.py</code>", "Defines the <code>Book</code> model and image resizing logic."],
                ["<code>books/forms.py</code>", "Validates ISBN uniqueness/format and cover image type/size."],
                ["<code>books/views.py</code>", "Contains <code>add_book</code> and <code>book_list</code> views."],
                ["<code>books/urls.py</code>", "Maps URLs to the book views."],
                ["<code>books/templates/books/add_book.html</code>", "Displays the book entry form."],
                ["<code>books/templates/books/book_list.html</code>", "Displays all saved books."],
            ],
        )
        + "<h3>Important concepts used</h3>"
        + """<ul>
  <li><b>Model:</b> defines the structure of the <code>Book</code> database table.</li>
  <li><b>ModelForm:</b> creates an HTML form directly from model fields.</li>
  <li><b><code>clean_isbn()</code> and <code>clean_cover_image()</code>:</b> perform custom field validation.</li>
  <li><b><code>request.FILES</code> &amp; <code>enctype="multipart/form-data"</code>:</b> required to upload files through a form.</li>
  <li><b><code>ImageField</code>:</b> stores the uploaded image path under <code>MEDIA_ROOT</code>.</li>
  <li><b><code>ImageOps.fit()</code>:</b> crops and resizes the cover image to 300 × 400 px without distortion.</li>
  <li><b><code>makemigrations</code> and <code>migrate</code>:</b> create and apply database schema changes.</li>
</ul>""",
    )
    return b
