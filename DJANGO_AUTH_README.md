# Django Authentication Guide — `restaurant_site` (`accounts` app)

This README explains everything added to `restaurant_site` for basic Django user registration, login, authentication, protected profile page, and logout — including **every command**, **every `request` concept**, **every Django function/decorator**, and **common exam mistakes**.

---

## 1. What Was Added (Folder Structure)

```text
restaurant_site/
├── manage.py
├── db.sqlite3
├── restaurant_site/
│   ├── settings.py          <-- Added 'accounts' to INSTALLED_APPS + LOGIN_URL
│   └── urls.py              <-- Included accounts.urls under /accounts/
├── orders/                  (existing app)
└── accounts/                <-- NEW app created with startapp
    ├── urls.py              <-- URLs: register, login, profile, logout
    ├── views.py             <-- Views: create_user_view, login_view, profile_view, logout_view
    ├── tests.py             <-- 6 automated tests verifying the full auth flow
    └── templates/
        └── accounts/
            ├── create_user.html
            ├── login.html
            └── profile.html
```

---

## 2. All Terminal Commands Explained

Run these from inside `C:\dev\CRM\restaurant_site`:

| Command | What it does |
| --- | --- |
| `python manage.py startapp accounts` | Creates the new `accounts/` folder with boilerplate files (`views.py`, `models.py`, `admin.py`, `tests.py`, `apps.py`, `migrations/`). |
| `python manage.py check` | Checks project configuration (`settings.py`, `urls.py`, apps) for errors without running the server. |
| `python manage.py migrate` | Creates/updates database tables in `db.sqlite3`, including `auth_user` (for `User`) and `django_session` (for login sessions). |
| `python manage.py runserver` | Starts the local development server at `http://127.0.0.1:8000/`. |
| `python manage.py test accounts` | Runs all unit tests in `accounts/tests.py` using a temporary test database. |
| `python manage.py createsuperuser` | *(Optional)* Creates an admin user so you can log in at `/admin/` and inspect created users. |

---

## 3. URLs Available When Server Runs

Because `restaurant_site/urls.py` has `path("accounts/", include("accounts.urls"))`:

| Full URL | URL `name` | View Function | Purpose |
| --- | --- | --- | --- |
| `/accounts/register/` | `register` | `create_user_view` | Show signup form (`GET`) and create user (`POST`). Redirects to `login` on success. |
| `/accounts/login/` | `login` | `login_view` | Show login form (`GET`) and authenticate user (`POST`). Redirects to `profile` on success. |
| `/accounts/profile/` | `profile` | `profile_view` | Protected page (`@login_required`). If not logged in, redirects to `/accounts/login/?next=/accounts/profile/`. |
| `/accounts/logout/` | `logout` | `logout_view` | Logs out the user on `POST` and redirects to `login`. |

---

## 4. Complete Request Flow (Big Picture)

```mermaid
flowchart TD
    A["Visitor opens /accounts/profile/"] --> B{"Logged in?"}
    B -- No --> C["@login_required redirects to /accounts/login/?next=/accounts/profile/"]
    B -- Yes --> D["Render accounts/profile.html with user info"]
    E["Visitor opens /accounts/register/ (GET)"] --> F["Fill form & submit (POST)"]
    F --> G["User.objects.create_user(...) hashes password & saves"]
    G --> H["redirect('login')"]
    C --> I["Submit username & password (POST)"]
    I --> J["authenticate(request, username, password)"]
    J -- "User object" --> K["login(request, user) creates session + cookie"]
    K --> L["redirect('profile')"]
    J -- None --> M["Re-render login.html with error message"]
    D --> N["Click Logout button (POST /accounts/logout/)"]
    N --> O["logout(request) clears session"]
    O --> H
```

---

## 5. Every `request` Concept Explained

When a browser opens a URL, Django passes an `HttpRequest` object named `request` into your view function.

| Expression | Meaning |
| --- | --- |
| `request.method` | HTTP method used by the browser: `"GET"` when opening a page, `"POST"` when submitting a form. |
| `request.POST` | Dictionary-like object containing form fields submitted via `method="post"`. |
| `request.POST.get("username", "")` | Safely gets the value of `<input name="username">`, returning `""` if missing (avoids `KeyError`). |
| `request.GET` | Query parameters from the URL, e.g. `?next=/accounts/profile/`. |
| `request.user` | The currently logged-in `User` object, or `AnonymousUser` if not logged in. |
| `request.user.is_authenticated` | `True` if the user is logged in, `False` otherwise. |
| `request.session` | Server-side dictionary tied to the visitor's `sessionid` cookie (stored in table `django_session`). |

### Why `GET` vs `POST` matters
- **`GET`**: Used to **display** a page or form (`register.html`, `login.html`, `profile.html`). Data appears in the URL.
- **`POST`**: Used to **change data / perform actions** (creating a user, logging in, logging out). Data is sent in the request body and requires `{% csrf_token %}`.

### What is `{% csrf_token %}`?
- CSRF = **Cross-Site Request Forgery**.
- Every `<form method="post">` in Django must include `{% csrf_token %}`.
- Django puts a secret hidden token in the form and checks it on submit. Without it, Django rejects the POST with `403 Forbidden`.

---

## 6. Every Settings Entry Explained (`restaurant_site/settings.py`)

```python
INSTALLED_APPS = [
    ...
    'orders',
    'accounts',   # Registers the new app so Django finds its templates & tests
]

LOGIN_URL = 'login'              # Where @login_required sends logged-out visitors
LOGIN_REDIRECT_URL = 'profile'   # Default page after login (used by built-in LoginView)
LOGOUT_REDIRECT_URL = 'login'    # Default page after logout (used by built-in LogoutView)
```

> **Important:** `TEMPLATES` already has `'APP_DIRS': True`, which tells Django to look inside `<app>/templates/`. That is why putting templates inside `accounts/templates/accounts/` works automatically.

Why the extra `accounts/` folder inside `templates/`?
To avoid name clashes if another app also has a `login.html` or `profile.html`. We then reference it as `"accounts/login.html"`.

---

## 7. Every View, Function, and Decorator Explained (`accounts/views.py`)

### Imports
```python
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
```

| Import | What it does |
| --- | --- |
| `User` | Django's built-in database model for accounts (`username`, `email`, `password`, etc.). |
| `authenticate()` | Checks `username` and plain `password` against the hashed password in the database. Returns the `User` object if valid, or `None` if invalid. |
| `login()` | Saves the user's ID into the server session (`django_session`) and sends a `sessionid` cookie to the browser so future requests remember who is logged in. |
| `logout()` | Flushes/deletes the user's session data from the server, logging them out. |
| `@login_required` | Decorator placed above a view. If `request.user.is_authenticated` is `False`, it redirects to `LOGIN_URL?next=<requested_url>` instead of running the view. |
| `render()` | Combines an HTML template + context dictionary and returns an `HttpResponse`. |
| `redirect()` | Returns an HTTP redirect (302) to a URL name (like `"login"` or `"profile"`) or path. |

---

### View 1: `create_user_view(request)` — Register a new user
```python
def create_user_view(request):
    error = None

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")

        if not username or not password:
            error = "Username and password are required."
        elif User.objects.filter(username=username).exists():
            error = "That username is already taken."
        else:
            User.objects.create_user(
                username=username,
                email=email,
                password=password,
            )
            return redirect("login")

    return render(request, "accounts/create_user.html", {"error": error})
```
- **Why `.strip()`?** Removes accidental leading/trailing spaces around username/email.
- **Why `.exists()`?** Checks if someone already registered that username so Django doesn't crash with an `IntegrityError`.
- **Why `create_user()` instead of `User(...).save()`?** `create_user()` **hashes** the password automatically. Plain-text passwords break `authenticate()`.
- **After creating the user:** `redirect("login")` sends the user to the login page.

---

### View 2: `login_view(request)` — Authenticate & log in
```python
def login_view(request):
    error = None

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect("profile")

        error = "Invalid username or password."

    return render(request, "accounts/login.html", {"error": error})
```
- `authenticate()` **only verifies** credentials — it does **not** log the user in!
- You **must** also call `login(request, user)` so Django stores the user in the session.
- Always check `if user is not None:` before calling `login(request, user)`.
- On success: `redirect("profile")` sends them to `/accounts/profile/`.
- On failure: re-renders `login.html` with `{"error": "Invalid username or password."}`.

---

### View 3: `profile_view(request)` — Protected profile page
```python
@login_required
def profile_view(request):
    return render(request, "accounts/profile.html")
```
- Protected by `@login_required`.
- If you are **not** logged in and visit `/accounts/profile/`, Django redirects you to:
  `/accounts/login/?next=/accounts/profile/`
- Inside `profile.html`, `{{ user.username }}`, `{{ user.email }}`, and `{{ user.is_authenticated }}` work automatically because `django.contrib.auth.context_processors.auth` is enabled in `settings.py`.

---

### View 4: `logout_view(request)` — Log out
```python
def logout_view(request):
    if request.method == "POST":
        logout(request)
    return redirect("login")
```
- Only logs out on `POST` (modern Django best practice so a random link or image tag can't force a user to log out).
- After logout, redirects back to `"login"`.

---

## 8. URLs Explained (`accounts/urls.py` & `restaurant_site/urls.py`)

In `restaurant_site/urls.py`:
```python
urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include("orders.urls")),
    path("accounts/", include("accounts.urls")),
]
```
- `include("accounts.urls")` connects all routes inside `accounts/urls.py` under the prefix `accounts/`.

In `accounts/urls.py`:
```python
from django.urls import path
from . import views

urlpatterns = [
    path("register/", views.create_user_view, name="register"),
    path("login/", views.login_view, name="login"),
    path("profile/", views.profile_view, name="profile"),
    path("logout/", views.logout_view, name="logout"),
]
```
- `name="login"` lets you write:
  - Python: `redirect("login")` and `LOGIN_URL = "login"`
  - HTML template: `{% url 'login' %}`
- If you ever change `"login/"` to `"signin/"`, every `redirect("login")` and `{% url 'login' %}` keeps working automatically!

---

## 9. Templates Explained (`accounts/templates/accounts/`)

- **`create_user.html`**: POST form with `username`, `email`, `password`, `{% csrf_token %}`, error display, and link to `{% url 'login' %}`.
- **`login.html`**: POST form with `username`, `password`, `{% csrf_token %}`, error display, and link to `{% url 'register' %}`.
- **`profile.html`**: Displays `{{ user.username }}`, `{{ user.email|default:"Not provided" }}`, `{{ user.is_authenticated }}`, and a POST form button with `action="{% url 'logout' %}"` and `{% csrf_token %}`.

---

## 10. Common Mistakes (Exam Traps!)

1. **Using `User(username="a", password="123").save()`**
   - Wrong! Saves password in plain text so `authenticate()` always returns `None`.
   - Fix: Always use `User.objects.create_user(...)` or `user.set_password(...)`.
2. **Forgetting `login(request, user)` after `authenticate()`**
   - `authenticate()` only checks credentials; without `login()`, the next request thinks you are logged out.
3. **Forgetting `{% csrf_token %}` in POST forms**
   - Causes `403 Forbidden (CSRF verification failed)`.
4. **Forgetting `'accounts'` in `INSTALLED_APPS`**
   - Causes `TemplateDoesNotExist` or app tests not being discovered.
5. **Forgetting `LOGIN_URL = 'login'`**
   - Without it, `@login_required` redirects to `/accounts/login/` by default (happens to match here, but setting `LOGIN_URL = 'login'` explicitly is required if your login URL changes).
6. **Using `request.POST["username"]` instead of `request.POST.get("username", "")`**
   - Square brackets raise a `MultiValueDictKeyError` if a field is missing; `.get()` is safer.
7. **Forgetting to run `python manage.py migrate`**
   - Causes `OperationalError: no such table: auth_user` or `no such table: django_session`.
8. **Using `<a href="{% url 'logout' %}">` instead of a POST form**
   - Best practice (and required by Django's built-in `LogoutView` in modern Django) is to log out via a `POST` form with `{% csrf_token %}`.

---

## 11. Quick Viva Questions & Answers

1. **What is the difference between `authenticate()` and `login()`?**
   - `authenticate()` checks username + password against the database and returns a `User` or `None`.
   - `login()` starts a session for that user and sets the `sessionid` cookie so Django remembers them across requests.
2. **Why do we use `create_user()` instead of `create()` or `.save()`?**
   - Because `create_user()` hashes the password securely instead of storing plain text.
3. **What does `@login_required` do?**
   - It blocks unauthenticated users from viewing a page and redirects them to `LOGIN_URL` with `?next=<original_url>`.
4. **Where does Django store session data vs cookies?**
   - Session data is stored on the server (database table `django_session` by default). The browser cookie only stores the `sessionid` ticket number.
5. **Why is `{% csrf_token %}` needed in POST forms?**
   - To protect against Cross-Site Request Forgery attacks where another website tries to submit a fake request on the user's behalf.
6. **How do you read a submitted form field in a Django view?**
   - Check `if request.method == "POST":`, then read `request.POST.get("field_name", "")`.
7. **How does `redirect("profile")` know the URL?**
   - It looks up the URL pattern with `name="profile"` in `urls.py` (reverse URL resolution).
