"""Django Lesson 9: 10 curated, distinct solved problems from INT253 Q1-Q31 + 31-question map."""
from lib import *


def _er(nodes):
    """nodes = [(label, sub, cls), ...] alternating entity and rel string."""
    parts = []
    for item in nodes:
        if isinstance(item, str):
            parts.append(f'<span class="er-rel">{item}</span>')
        else:
            lbl, sub, cls = item
            parts.append(f'<div class="er-ent {cls}">{lbl}<small>{sub}</small></div>')
    return f'<div class="er-mini">{"".join(parts)}</div>'


def _solve_strip(s1, s2, s3, s4):
    return (
        '<div class="solve-strip">'
        f'<div class="solve-box"><b>1. Models</b>{s1}</div>'
        f'<div class="solve-box"><b>2. Form</b>{s2}</div>'
        f'<div class="solve-box"><b>3. Views &amp; Auth</b>{s3}</div>'
        f'<div class="solve-box"><b>4. Templates &amp; Test</b>{s4}</div>'
        '</div>'
    )


def _qcard(num, orig_q, title, filter_tags, badge_tags, summary, er_html, steps_tuple, solution_html):
    tag_pills = "".join(
        f'<span class="ps-tag {"hi" if hi else ""}">{t}</span>' for t, hi in badge_tags
    )
    return (
        f'<article class="ps-card" data-tags="{filter_tags}" id="q{num}">'
        f'<div class="ps-head"><h3><span class="ps-num">{orig_q}</span>{title}</h3></div>'
        f'<div class="ps-tags">{tag_pills}</div>'
        f'<p>{summary}</p>'
        f'{er_html}'
        f'{_solve_strip(*steps_tuple)}'
        f'{reveal(f"Press to reveal {orig_q} full solution ({title})", solution_html, f"Hide {orig_q} solution")}'
        '</article>'
    )


def d9_practice_set():
    b = hero(
        "Django · INT253 Practice Set (Lesson 9)",
        "10 distinct solved problems covering ALL 31 questions",
        "Instead of repeating the same code 31 times, we solved the <b>10 most diverse questions</b> so you master every twist in the syllabus — <b>cookies, sessions, ownership, groups/permissions, 3-model FK chains, single-model logs, signup, and ORM aggregates</b>. Filter by skill, study the visual ER diagram, then press <b>Reveal</b>!",
    )

    b += block(
        "how",
        "🧠 How every single question works (the 10-second secret)",
        """<p>Look closely at Q1–Q31: <b>all 31 questions share the exact same backbone</b> — only <b>1–2 twists</b> change per question! Need the reusable copy-paste skeleton? Jump to <a href="d10-boilerplate.html"><b>Lesson 10: Universal Boilerplate Studio →</b></a></p>"""
        + grid([
            ("a️⃣", "Part (a) is always the same", "Project/app → list view → detail view with <code>&lt;int:pk&gt;</code> &amp; <code>get_object_or_404</code> → DTL <code>extends / for / if</code>."),
            ("b️⃣", "Part (b) = Core + 1 twist", "2–3 models + migrations + Shell CRUD + <code>ModelForm</code> (POST + CSRF + redirect) + Admin + Login + <b>one twist</b> (owner / group / session / cookie)."),
            ("🧪", "Always test valid + invalid", "Valid ID vs missing ID (<code>404</code>), logged-out redirect, wrong user blocked, empty/negative form input."),
        ]),
    )

    cards = []

    # 1. Q1 - Campus Lost & Found (Cookie/Session preference)
    cards.append(_qcard(
        1, "Q1", "Campus Lost-and-Found Portal",
        "cookie,session,404",
        [("FoundItem + LostReport", True), ("Cookie / Session pref", True), ("Login protected", False), ("404 detail", False)],
        "Students browse found items, inspect details, and (when logged in) submit a lost-item report. Remembers a simple display preference (e.g. <code>show=all</code> or <code>open</code>) using a cookie/session.",
        _er([("FoundItem", "PK · item_name, location", ""), "1 ── N", ("LostReport", "FK → found_item (optional)", "fk"), "N ── 1", ("User", "reporter", "usr")]),
        ("FoundItem + LostReport (FK nullable with null=True, blank=True)", "LostReportForm excludes reporter", "@login_required on report; cookie stores filter pref", "base, list, detail, report form, login"),
        tabs([
            ("models.py & forms.py", code("python", """# lostfound/models.py
from django.conf import settings
from django.db import models

class FoundItem(models.Model):
    item_name = models.CharField(max_length=120)
    location_found = models.CharField(max_length=120)
    found_date = models.DateField()
    is_claimed = models.BooleanField(default=False)

    def __str__(self):
        return self.item_name

class LostReport(models.Model):
    found_item = models.ForeignKey(
        FoundItem, on_delete=models.SET_NULL, null=True, blank=True, related_name="reports"
    )
    reporter = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=120)
    description = models.TextField()
    contact_phone = models.CharField(max_length=15)
    reported_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.item_name} ({self.reporter})"

# lostfound/forms.py
from django import forms
from .models import LostReport

class LostReportForm(forms.ModelForm):
    class Meta:
        model = LostReport
        fields = ["found_item", "item_name", "description", "contact_phone"]

    def clean_contact_phone(self):
        phone = self.cleaned_data["contact_phone"].strip()
        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError("Enter a valid 10-digit phone number.")
        return phone""")),
            ("views.py & urls.py", code("python", """# lostfound/views.py
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import LostReportForm
from .models import FoundItem, LostReport

def item_list(request):
    pref = request.GET.get("show") or request.COOKIES.get("lf_show", "all")
    items = FoundItem.objects.filter(is_claimed=False) if pref == "open" else FoundItem.objects.all()
    resp = render(request, "lostfound/item_list.html", {"items": items, "pref": pref})
    if "show" in request.GET and pref in ("all", "open"):
        resp.set_cookie("lf_show", pref, max_age=7 * 24 * 60 * 60)
    return resp

def item_detail(request, pk):
    item = get_object_or_404(FoundItem, pk=pk)  # 404 if bad ID
    return render(request, "lostfound/item_detail.html", {"item": item})

@login_required
def submit_report(request):
    form = LostReportForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        rep = form.save(commit=False)
        rep.reporter = request.user
        rep.save()
        return redirect("item_list")
    return render(request, "lostfound/report_form.html", {"form": form})

# lostfound/urls.py
from django.urls import path
from . import views
urlpatterns = [
    path("", views.item_list, name="item_list"),
    path("item/<int:pk>/", views.item_detail, name="item_detail"),
    path("report/", views.submit_report, name="submit_report"),
]""")),
            ("Shell CRUD & Admin", code("python", """# lostfound/admin.py
from django.contrib import admin
from .models import FoundItem, LostReport
admin.site.register(FoundItem)
admin.site.register(LostReport)

# python manage.py shell
f = FoundItem.objects.create(item_name="ID Card", location_found="Library", found_date="2026-12-20")
FoundItem.objects.all()                        # Read
f.is_claimed = True; f.save()                  # Update
f.delete()                                     # Delete""")),
        ]),
    ))

    # 2. Q2 - Cafeteria Menu & Feedback (Ownership check)
    cards.append(_qcard(
        2, "Q2", "Cafeteria Menu and Feedback",
        "owner,404",
        [("MenuItem + Feedback", True), ("Ownership check", True), ("Rating 1–5 validation", False), ("User FK", False)],
        "Students browse daily cafeteria menu items and submit feedback. <b>Key twist:</b> enforce ownership so a student can edit or delete <b>only their own</b> feedback (<code>user=request.user</code>).",
        _er([("MenuItem", "PK · name, price, available", ""), "1 ── N", ("Feedback", "FK → menu_item, rating", "fk"), "N ── 1", ("User", "student owner", "usr")]),
        ("MenuItem + Feedback (rating 1–5)", "Validate rating between 1 and 5", "get_object_or_404(Feedback, pk=pk, user=request.user)", "Show Edit link only if fb.user == user"),
        tabs([
            ("models.py & forms.py", code("python", """# cafeteria/models.py
from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

class MenuItem(models.Model):
    name = models.CharField(max_length=120)
    price = models.DecimalField(max_digits=7, decimal_places=2)
    is_available = models.BooleanField(default=True)
    def __str__(self): return self.name

class Feedback(models.Model):
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, related_name="feedbacks")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

# cafeteria/forms.py
from django import forms
from .models import Feedback

class FeedbackForm(forms.ModelForm):
    class Meta:
        model = Feedback
        fields = ["menu_item", "rating", "comment"]

    def clean_rating(self):
        r = self.cleaned_data["rating"]
        if not 1 <= r <= 5:
            raise forms.ValidationError("Rating must be between 1 and 5.")
        return r""")),
            ("views.py (ownership check!)", code("python", """from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import FeedbackForm
from .models import Feedback, MenuItem

def menu_list(request):
    return render(request, "cafeteria/menu_list.html", {"items": MenuItem.objects.all()})

def menu_detail(request, pk):
    item = get_object_or_404(MenuItem, pk=pk)
    return render(request, "cafeteria/menu_detail.html", {
        "item": item, "feedbacks": item.feedbacks.select_related("user"),
    })

@login_required
def add_feedback(request):
    form = FeedbackForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        fb = form.save(commit=False)
        fb.user = request.user
        fb.save()
        return redirect("menu_detail", pk=fb.menu_item_id)
    return render(request, "cafeteria/feedback_form.html", {"form": form})

@login_required
def edit_feedback(request, pk):
    # Ownership: another user gets 404!
    fb = get_object_or_404(Feedback, pk=pk, user=request.user)
    form = FeedbackForm(request.POST or None, instance=fb)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("menu_detail", pk=fb.menu_item_id)
    return render(request, "cafeteria/feedback_form.html", {"form": form})""")),
            ("Key template check", code("django", """{% for fb in feedbacks %}
  <p><b>{{ fb.user.username }}</b> ({{ fb.rating }}/5): {{ fb.comment }}
     {% if user == fb.user %}
       <a href="{% url 'edit_feedback' fb.pk %}">Edit</a>
     {% endif %}
  </p>
{% empty %}<p>No feedback yet.</p>{% endfor %}""")),
        ]),
    ))

    # 3. Q3 - Hostel Room Request (Student/Warden group permissions)
    cards.append(_qcard(
        3, "Q3", "Hostel Room Request System",
        "group,404",
        [("RoomType + RoomRequest", True), ("Student / Warden Group", True), ("Status choices", False)],
        "Students view room types and submit accommodation requests. <b>Key twist:</b> create a <b>Wardens</b> group with permission to approve/manage requests while regular students can only submit &amp; view their own.",
        _er([("RoomType", "PK · name, capacity, fee", ""), "1 ── N", ("RoomRequest", "FK → room_type, status", "fk"), "N ── 1", ("User", "student", "usr")]),
        ("RoomType + RoomRequest (choices=Pending/Approved/Rejected)", "Exclude student & status from student form", "Group 'wardens' gets change_roomrequest perm", "Approve POST button visible only to wardens"),
        tabs([
            ("models.py & forms.py", code("python", """# hostel/models.py
from django.conf import settings
from django.db import models

class RoomType(models.Model):
    name = models.CharField(max_length=80)   # Single, Double, Triple
    capacity = models.PositiveIntegerField()
    monthly_fee = models.DecimalField(max_digits=8, decimal_places=2)
    def __str__(self): return self.name

class RoomRequest(models.Model):
    STATUS = [("Pending", "Pending"), ("Approved", "Approved"), ("Rejected", "Rejected")]
    room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE, related_name="requests")
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    preferred_block = models.CharField(max_length=30)
    status = models.CharField(max_length=12, choices=STATUS, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)

# hostel/forms.py
from django import forms
from .models import RoomRequest

class RoomRequestForm(forms.ModelForm):
    class Meta:
        model = RoomRequest
        fields = ["room_type", "preferred_block"]""")),
            ("views.py (group perm!)", code("python", """from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST
from .forms import RoomRequestForm
from .models import RoomRequest, RoomType

def room_list(request):
    return render(request, "hostel/room_list.html", {"rooms": RoomType.objects.all()})

def room_detail(request, pk):
    return render(request, "hostel/room_detail.html", {"room": get_object_or_404(RoomType, pk=pk)})

@login_required
def request_room(request):
    form = RoomRequestForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        obj = form.save(commit=False)
        obj.student = request.user
        obj.save()
        return redirect("my_requests")
    return render(request, "hostel/request_form.html", {"form": form})

@login_required
def my_requests(request):
    reqs = RoomRequest.objects.filter(student=request.user).select_related("room_type")
    return render(request, "hostel/my_requests.html", {"reqs": reqs})

@permission_required("hostel.change_roomrequest", raise_exception=True)
@require_POST
def update_status(request, pk):
    req = get_object_or_404(RoomRequest, pk=pk)
    new_status = request.POST.get("status")
    if new_status in ("Approved", "Rejected"):
        req.status = new_status
        req.save()
    return redirect("warden_panel")

@permission_required("hostel.change_roomrequest", raise_exception=True)
def warden_panel(request):
    return render(request, "hostel/warden.html", {
        "reqs": RoomRequest.objects.select_related("room_type", "student")
    })""")),
            ("Create groups in Shell", code("python", """# python manage.py shell
from django.contrib.auth.models import Group, Permission
wardens, _ = Group.objects.get_or_create(name="wardens")
perm = Permission.objects.get(codename="change_roomrequest")
wardens.permissions.add(perm)
# Assign a user in Admin or shell: warden_user.groups.add(wardens)""")),
        ]),
    ))

    # 4. Q4 - Workshop Registration (Session selected workshop & confirmation)
    cards.append(_qcard(
        4, "Q4", "Workshop Registration Portal",
        "session,404",
        [("Workshop + Registration", True), ("Session confirmation", True), ("Protected history", False)],
        "Participants view workshops and register. <b>Key twist:</b> store the <b>last selected workshop / confirmation message in <code>request.session</code></b> so the history page shows a banner right after registering.",
        _er([("Workshop", "PK · title, seats, date", ""), "1 ── N", ("Registration", "FK → workshop", "fk"), "N ── 1", ("User", "participant", "usr")]),
        ("Workshop + Registration (unique_together)", "Prevent duplicate registration in form", "Store last_workshop in request.session", "Show & pop confirmation banner on history"),
        tabs([
            ("models.py & views.py", code("python", """# workshops/models.py
from django.conf import settings
from django.db import models

class Workshop(models.Model):
    title = models.CharField(max_length=150)
    speaker = models.CharField(max_length=100)
    event_date = models.DateField()
    seats = models.PositiveIntegerField()
    def __str__(self): return self.title

class Registration(models.Model):
    workshop = models.ForeignKey(Workshop, on_delete=models.CASCADE, related_name="registrations")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    registered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("workshop", "user")  # no double registration!

# workshops/views.py
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Registration, Workshop

def workshop_detail(request, pk):
    ws = get_object_or_404(Workshop, pk=pk)
    request.session["selected_workshop"] = ws.title  # remember in session!
    return render(request, "workshops/detail.html", {"ws": ws})

@login_required
def register_workshop(request, pk):
    ws = get_object_or_404(Workshop, pk=pk)
    if request.method == "POST":
        if not Registration.objects.filter(workshop=ws, user=request.user).exists():
            Registration.objects.create(workshop=ws, user=request.user)
            request.session["confirm_msg"] = f"Confirmed seat for {ws.title}!"
        return redirect("my_registrations")
    return render(request, "workshops/confirm.html", {"ws": ws})

@login_required
def my_registrations(request):
    regs = Registration.objects.filter(user=request.user).select_related("workshop")
    msg = request.session.pop("confirm_msg", None)  # show once, then clear
    return render(request, "workshops/history.html", {"regs": regs, "msg": msg})""")),
        ]),
    ))

    # 5. Q6 - Travel Package Catalogue (Staff permission protects creation)
    cards.append(_qcard(
        6, "Q6", "Travel Package Catalogue",
        "group,404",
        [("Destination + TravelPackage", True), ("Staff-only create", True), ("Positive price check", False)],
        "Anyone can browse destinations and packages, but <b>only authenticated staff with <code>add_travelpackage</code> permission</b> can add new packages.",
        _er([("Destination", "PK · name, country", ""), "1 ── N", ("TravelPackage", "FK → destination, price, days", "fk")]),
        ("Destination + TravelPackage (DecimalField)", "clean_price() rejects <= 0", "@login_required + @permission_required", "Hide 'Add Package' link via perms tag"),
        tabs([
            ("models.py & forms.py", code("python", """# travel/models.py
from decimal import Decimal
from django.core.validators import MinValueValidator
from django.db import models

class Destination(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=80)
    def __str__(self): return f"{self.name}, {self.country}"

class TravelPackage(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE, related_name="packages")
    title = models.CharField(max_length=150)
    days = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    def __str__(self): return self.title

# travel/forms.py
from django import forms
from .models import TravelPackage

class TravelPackageForm(forms.ModelForm):
    class Meta:
        model = TravelPackage
        fields = ["destination", "title", "days", "price"]

    def clean_price(self):
        p = self.cleaned_data["price"]
        if p <= 0:
            raise forms.ValidationError("Price must be greater than 0.")
        return p""")),
            ("views.py & template perms", code("python", """from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import TravelPackageForm
from .models import TravelPackage

def package_list(request):
    return render(request, "travel/list.html", {"packages": TravelPackage.objects.select_related("destination")})

def package_detail(request, pk):
    return render(request, "travel/detail.html", {"pkg": get_object_or_404(TravelPackage, pk=pk)})

@login_required
@permission_required("travel.add_travelpackage", raise_exception=True)
def add_package(request):
    form = TravelPackageForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("package_list")
    return render(request, "travel/form.html", {"form": form})""")),
        ]),
    ))

    # 6. Q7 - Movie Review Website (Ownership + Avg rating ORM aggregate)
    cards.append(_qcard(
        7, "Q7", "Movie Review Website",
        "owner,agg,404",
        [("Film + Review", True), ("Owner-only edit", True), ("Avg() rating", True)],
        "Film society lists movies with their <b>average rating via ORM <code>Avg()</code></b>. Logged-in members post reviews and can edit <b>only their own</b> reviews.",
        _er([("Film", "PK · title, year, genre", ""), "1 ── N", ("Review", "FK → film, rating 1–10", "fk"), "N ── 1", ("User", "member", "usr")]),
        ("Film + Review (rating 1–10)", "clean_rating() checks 1..10", "aggregate(avg=Avg('rating')) + owner check", "Display avg rating + Edit link for owner"),
        tabs([
            ("models.py & views.py", code("python", """# movies/models.py
from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models

class Film(models.Model):
    title = models.CharField(max_length=150)
    release_year = models.PositiveIntegerField()
    genre = models.CharField(max_length=60)
    def __str__(self): return self.title

class Review(models.Model):
    film = models.ForeignKey(Film, on_delete=models.CASCADE, related_name="reviews")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    rating = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)])
    comment = models.TextField()

# movies/views.py
from django.contrib.auth.decorators import login_required
from django.db.models import Avg
from django.shortcuts import get_object_or_404, redirect, render
from .forms import ReviewForm
from .models import Film, Review

def film_detail(request, pk):
    film = get_object_or_404(Film, pk=pk)
    reviews = film.reviews.select_related("user")
    avg_rating = reviews.aggregate(avg=Avg("rating"))["avg"]
    return render(request, "movies/detail.html", {"film": film, "reviews": reviews, "avg_rating": avg_rating})

@login_required
def edit_review(request, pk):
    rev = get_object_or_404(Review, pk=pk, user=request.user)  # owner only!
    form = ReviewForm(request.POST or None, instance=rev)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("film_detail", pk=rev.film_id)
    return render(request, "movies/form.html", {"form": form})""")),
        ]),
    ))

    # 7. Q14 - Farm Produce Marketplace (3-model chain + session category)
    cards.append(_qcard(
        14, "Q14", "Farm Produce Marketplace",
        "3model,session,group,404",
        [("3-Model Chain", True), ("Session category filter", True), ("Perm-protected mgmt", False)],
        "Buyers browse farm produce filtered by a <b>category remembered in <code>request.session</code></b>, and submit enquiries. Notice the classic 3-model chain: Category → Produce → BuyerEnquiry.",
        _er([("ProduceCategory", "name", ""), "1 ── N", ("Produce", "FK → category, price", "fk"), "1 ── N", ("BuyerEnquiry", "FK → produce, qty", "fk")]),
        ("3 models linked in a chain", "BuyerEnquiryForm (qty > 0)", "Session stores selected_cat ID", "select_related('category') avoids extra SQL"),
        tabs([
            ("models.py & views.py", code("python", """# farm/models.py
from django.conf import settings
from django.db import models

class ProduceCategory(models.Model):
    name = models.CharField(max_length=80, unique=True)
    def __str__(self): return self.name

class Produce(models.Model):
    category = models.ForeignKey(ProduceCategory, on_delete=models.CASCADE, related_name="items")
    name = models.CharField(max_length=120)
    price_per_kg = models.DecimalField(max_digits=8, decimal_places=2)
    def __str__(self): return self.name

class BuyerEnquiry(models.Model):
    produce = models.ForeignKey(Produce, on_delete=models.CASCADE, related_name="enquiries")
    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    quantity_kg = models.PositiveIntegerField()
    message = models.TextField()

# farm/views.py
from django.shortcuts import redirect, render
from .models import Produce, ProduceCategory

def produce_list(request):
    cat_id = request.GET.get("category")
    if cat_id == "all":
        request.session.pop("selected_cat", None)
    elif cat_id and cat_id.isdigit():
        request.session["selected_cat"] = int(cat_id)
    saved = request.session.get("selected_cat")
    items = Produce.objects.select_related("category")
    if saved:
        items = items.filter(category_id=saved)
    return render(request, "farm/list.html", {
        "items": items, "categories": ProduceCategory.objects.all(), "saved": saved,
    })""")),
        ]),
    ))

    # 8. Q16 - Personal Fitness Log (Single-model strict private log)
    cards.append(_qcard(
        16, "Q16", "Personal Fitness Log",
        "single,owner,404",
        [("1 Model: WorkoutEntry", True), ("Strict owner-only", True), ("Total duration Sum()", False)],
        "Members log private workouts and review their own history. <b>Simplest exam pattern:</b> only <b>one custom model</b> linked straight to <code>User</code> — every view filters by <code>user=request.user</code>!",
        _er([("User", "built-in auth user", "usr"), "1 ── N", ("WorkoutEntry", "FK → user, activity, duration_min, date", "fk")]),
        ("Single WorkoutEntry model", "ModelForm excludes user", "ALL views filter user=request.user", "Sum('duration_min') shows total workout time"),
        tabs([
            ("models.py, forms.py & views.py", code("python", """# fitness/models.py
from django.conf import settings
from django.db import models

class WorkoutEntry(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="workouts")
    activity = models.CharField(max_length=100)
    duration_min = models.PositiveIntegerField()
    workout_date = models.DateField()
    notes = models.TextField(blank=True)

# fitness/forms.py
from django import forms
from .models import WorkoutEntry

class WorkoutForm(forms.ModelForm):
    class Meta:
        model = WorkoutEntry
        fields = ["activity", "duration_min", "workout_date", "notes"]
        widgets = {"workout_date": forms.DateInput(attrs={"type": "date"})}

# fitness/views.py
from django.contrib.auth.decorators import login_required
from django.db.models import Sum
from django.shortcuts import get_object_or_404, redirect, render
from .forms import WorkoutForm
from .models import WorkoutEntry

@login_required
def workout_list(request):
    entries = WorkoutEntry.objects.filter(user=request.user).order_by("-workout_date")
    total_mins = entries.aggregate(total=Sum("duration_min"))["total"] or 0
    return render(request, "fitness/list.html", {"entries": entries, "total_mins": total_mins})

@login_required
def workout_detail(request, pk):
    entry = get_object_or_404(WorkoutEntry, pk=pk, user=request.user)  # private!
    return render(request, "fitness/detail.html", {"entry": entry})

@login_required
def add_workout(request):
    form = WorkoutForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        w = form.save(commit=False); w.user = request.user; w.save()
        return redirect("workout_list")
    return render(request, "fitness/form.html", {"form": form})""")),
        ]),
    ))

    # 9. Q26 - Small Business Invoice Register (3-model financial FK chain)
    cards.append(_qcard(
        26, "Q26", "Small Business Invoice Register",
        "3model,group,agg,404",
        [("Customer → Invoice → Payment", True), ("DecimalField + Sum()", True), ("Finance group perm", True)],
        "Track invoices and record partial/full payments. <b>Key twist:</b> exact money math using <code>DecimalField</code> + <code>Sum('amount')</code> to compute remaining balance, plus finance-group permission for edits.",
        _er([("Customer", "name, email", ""), "1 ── N", ("Invoice", "FK → customer, total_amount", "fk"), "1 ── N", ("Payment", "FK → invoice, amount", "fk")]),
        ("3 models with DecimalField money", "Validate payment > 0 & <= balance", "aggregate(Sum('amount')) for balance due", "@permission_required('change_payment')"),
        tabs([
            ("models.py & views.py", code("python", """# billing/models.py
from decimal import Decimal
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Sum

class Customer(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    def __str__(self): return self.name

class Invoice(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name="invoices")
    invoice_no = models.CharField(max_length=30, unique=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    due_date = models.DateField()

    def balance_due(self):
        paid = self.payments.aggregate(t=Sum("amount"))["t"] or Decimal("0.00")
        return self.total_amount - paid

class Payment(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE, related_name="payments")
    amount = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    paid_date = models.DateField()

# billing/views.py
from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render
from .forms import PaymentForm
from .models import Invoice, Payment

@login_required
def invoice_detail(request, pk):
    inv = get_object_or_404(Invoice, pk=pk)
    return render(request, "billing/detail.html", {"inv": inv, "balance": inv.balance_due()})

@login_required
@permission_required("billing.change_payment", raise_exception=True)
def edit_payment(request, pk):
    pay = get_object_or_404(Payment, pk=pk)
    form = PaymentForm(request.POST or None, instance=pay)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("invoice_detail", pk=pay.invoice_id)
    return render(request, "billing/form.html", {"form": form})""")),
        ]),
    ))

    # 10. Q31 - Integrated Student Activity Portal (FULL CAPSTONE)
    cards.append(_qcard(
        31, "Q31", "Integrated Student Activity Portal (Capstone)",
        "3model,signup,group,cookie,session,404",
        [("Club → Activity → Reg", True), ("UserCreationForm signup", True), ("Coordinator group", True), ("Cookie/Session pref", True)],
        "The <b>ultimate INT253 boss question</b> — combines every single syllabus item in one portal: 3-model chain, user registration, login/logout, coordinator group permissions, and cookie/session preference.",
        _er([("Club", "name, desc", ""), "1 ── N", ("Activity", "FK → club, date, seats", "fk"), "1 ── N", ("ActivityRegistration", "FK → activity + user", "fk"), "N ── 1", ("User", "student", "usr")]),
        ("Club → Activity → ActivityRegistration", "UserCreationForm + RegistrationForm", "Login, coordinator perm, session pref", "Full CRUD + valid/invalid route tests"),
        tabs([
            ("models.py", code("python", """# portal/models.py
from django.conf import settings
from django.db import models

class Club(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    def __str__(self): return self.name

class Activity(models.Model):
    club = models.ForeignKey(Club, on_delete=models.CASCADE, related_name="activities")
    title = models.CharField(max_length=150)
    event_date = models.DateField()
    max_seats = models.PositiveIntegerField()
    def __str__(self): return f"{self.title} ({self.club})"

class ActivityRegistration(models.Model):
    activity = models.ForeignKey(Activity, on_delete=models.CASCADE, related_name="registrations")
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    remarks = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ("activity", "student")""")),
            ("views.py (signup + auth + pref)", code("python", """from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render
from .models import Activity, ActivityRegistration

def signup(request):
    form = UserCreationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("login")
    return render(request, "registration/signup.html", {"form": form})

def activity_list(request):
    view_mode = request.GET.get("view") or request.COOKIES.get("portal_view", "list")
    items = Activity.objects.select_related("club").order_by("event_date")
    resp = render(request, "portal/list.html", {"items": items, "view_mode": view_mode})
    if "view" in request.GET and view_mode in ("list", "cards"):
        resp.set_cookie("portal_view", view_mode, max_age=30 * 24 * 60 * 60)
    return resp

def activity_detail(request, pk):
    return render(request, "portal/detail.html", {"act": get_object_or_404(Activity, pk=pk)})

@login_required
def register_activity(request, pk):
    act = get_object_or_404(Activity, pk=pk)
    if request.method == "POST":
        ActivityRegistration.objects.get_or_create(activity=act, student=request.user)
        request.session["last_activity"] = act.title
        return redirect("my_activities")
    return render(request, "portal/confirm.html", {"act": act})

@login_required
def my_activities(request):
    regs = ActivityRegistration.objects.filter(student=request.user).select_related("activity__club")
    return render(request, "portal/history.html", {"regs": regs, "last": request.session.get("last_activity")})

@permission_required("portal.add_activity", raise_exception=True)
def coordinator_panel(request):
    return render(request, "portal/coordinator.html", {"items": Activity.objects.select_related("club")})""")),
        ]),
    ))

    b += block(
        "questions",
        "🎯 10 Solved Practice Questions (filter by skill)",
        """<div class="ps-wrap">
  <div class="ps-filters">
    <button type="button" class="ps-chip on" data-tag="all">All (10)</button>
    <button type="button" class="ps-chip" data-tag="cookie">🍪 Cookie</button>
    <button type="button" class="ps-chip" data-tag="session">🔐 Session</button>
    <button type="button" class="ps-chip" data-tag="owner">👤 Ownership</button>
    <button type="button" class="ps-chip" data-tag="group">🛡️ Group / Staff Perm</button>
    <button type="button" class="ps-chip" data-tag="3model">⛓️ 3-Model Chain</button>
    <button type="button" class="ps-chip" data-tag="single">1️⃣ Single Model</button>
    <button type="button" class="ps-chip" data-tag="agg">📊 ORM Aggregate</button>
    <button type="button" class="ps-chip" data-tag="signup">🆕 User Signup</button>
  </div>
  <p class="ps-count"></p>"""
        + "".join(cards)
        + "</div>",
    )

    b += block(
        "all-31-map",
        "🗺️ Quick map: ALL 31 questions → which solved blueprint matches it",
        reveal(
            "Press to reveal the Q1–Q31 cheat map (so you never get surprised)",
            table(
                ["Solved Blueprint", "Exact same pattern as these questions"],
                [
                    ["<b>Q1</b> Lost &amp; Found (2 models + Cookie/Session pref)", "Q1, Q9, Q23 (also single-model pref)"],
                    ["<b>Q2</b> Cafeteria (2 models + User ownership)", "Q2, Q10, Q22, Q29"],
                    ["<b>Q3</b> Hostel (2 models + Group/approval workflow)", "Q3, Q5, Q8, Q13, Q17, Q18, Q20, Q24, Q28"],
                    ["<b>Q4</b> Workshop (2 models + Session confirm/selected)", "Q4, Q19, Q30"],
                    ["<b>Q6</b> Travel (2 models + Staff-only add/update)", "Q6, Q11, Q15, Q21, Q25"],
                    ["<b>Q7</b> Movie Review (Ownership + <code>Avg()</code>)", "Q7, Q12, Q27"],
                    ["<b>Q14</b> Farm Marketplace (3-model + Session filter)", "Q14"],
                    ["<b>Q16</b> Fitness Log (Single private User model)", "Q16, Q23"],
                    ["<b>Q26</b> Invoice Register (3-model + Decimal + <code>Sum()</code>)", "Q26"],
                    ["<b>Q31</b> Student Activity Portal (Full Capstone)", "Q31 (combines everything!)"],
                ],
            ),
            "Hide Q1–Q31 map",
        ),
    )
    return b
