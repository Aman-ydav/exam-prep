"""Django Lesson 10: Interactive Universal Boilerplate Studio + UI Anatomy + 11-item Checklist."""
from lib import *


def d10_boilerplate():
    b = hero(
        "Django · Universal Boilerplate Studio (Lesson 10)",
        "One boilerplate to memorize — swap the names &amp; build ANY question",
        "Type the <b>exact names from your exam question</b> below (or click a preset) and watch <b>every single Django file update live</b> with <mark style='background:rgba(255,204,77,.35);color:inherit;padding:0 5px;border-radius:4px'>gold highlights</mark>. Each file explains <i>why</i> it exists and has a one-click <b>Copy</b> button.",
    )

    b += block(
        "studio",
        "⚡ Live Boilerplate Generator Studio",
        """<div class="bp2-studio">
  <div class="bp2-top">
    <h3>1. Pick a preset or type your exam question's names:</h3>
    <div class="bp2-presets"></div>
    <div class="bp2-inputs">
      <div class="bp2-field"><label>Project name</label><input data-k="proj" value="campus_site"></div>
      <div class="bp2-field"><label>App name</label><input data-k="app" value="lostfound"></div>
      <div class="bp2-field"><label>Parent model (1-side)</label><input data-k="parent" value="FoundItem"></div>
      <div class="bp2-field"><label>Child model (MANY-side)</label><input data-k="child" value="LostReport"></div>
      <div class="bp2-field"><label>ForeignKey field name</label><input data-k="fk" value="found_item"></div>
      <div class="bp2-field"><label>Parent title field</label><input data-k="title" value="item_name"></div>
      <div class="bp2-field"><label>Child extra field</label><input data-k="extra" value="location"></div>
      <div class="bp2-field"><label>Staff / Group name</label><input data-k="group" value="staff"></div>
    </div>
  </div>
  <div class="bp2-tabs"></div>
  <div class="bp2-panel"></div>
</div>
<div class="callout simple"><div class="ic">💡</div><div><b class="t">How to memorize this in 10 minutes</b><p>Notice only the <mark style="background:rgba(255,204,77,.35);color:inherit;padding:0 4px;border-radius:3px">gold highlighted words</mark> change across all 31 INT253 practice questions! Everything else — imports, <code>on_delete</code>, <code>ModelForm</code>, <code>get_object_or_404</code>, <code>POST + CSRF + redirect</code>, <code>@login_required</code>, <code>{% extends %}</code> — is <b>100% identical every single time</b>.</p></div></div>""",
    )

    b += block(
        "anatomy",
        "🔍 UI explains itself — hover or click any line to see what it does",
        """<div class="anat-wrap">
  <div class="anat-grid">
    <div class="anat-card" data-detail="<b>Model ForeignKey (on the MANY side):</b> Connects many child rows to one parent row. <code>on_delete=CASCADE</code> deletes children when parent is deleted. <code>related_name</code> lets you read backwards: <code>parent.children.all()</code>.">
      <code>ForeignKey(Parent, on_delete=...)</code><br><span class="mini">Links 2 models</span>
    </div>
    <div class="anat-card" data-detail="<b>Safe URL parameter lookup:</b> If someone opens <code>/item/999/</code> (an ID that doesn't exist), Django cleanly returns a <b>404 Not Found</b> instead of crashing with a 500 error.">
      <code>get_object_or_404(Model, pk=pk)</code><br><span class="mini">Handles missing IDs</span>
    </div>
    <div class="anat-card" data-detail="<b>Attach logged-in owner safely:</b> <code>save(commit=False)</code> creates the Python object without writing to the DB yet, so you can set <code>obj.user = request.user</code> before calling <code>obj.save()</code>.">
      <code>obj = form.save(commit=False)</code><br><span class="mini">Prevents spoofing user</span>
    </div>
    <div class="anat-card" data-detail="<b>Ownership protection:</b> Passing <code>user=request.user</code> right inside <code>get_object_or_404()</code> guarantees User A gets a 404 if they try to edit User B's record by guessing the URL ID!">
      <code>get_object_or_404(M, pk=pk, user=request.user)</code><br><span class="mini">Strict owner-only</span>
    </div>
    <div class="anat-card" data-detail="<b>Post-Redirect-Get (PRG):</b> After a valid POST saves to the database, redirecting stops browser refresh (F5) from resubmitting the form and creating duplicate rows.">
      <code>return redirect('list_name')</code><br><span class="mini">No duplicate submits</span>
    </div>
    <div class="anat-card" data-detail="<b>CSRF Shield:</b> Required inside every POST <code>&lt;form&gt;</code>. Without it, Django rejects the form with <b>403 Forbidden</b> to block Cross-Site Request Forgery attacks.">
      <code>{% csrf_token %}</code><br><span class="mini">Form security token</span>
    </div>
    <div class="anat-card" data-detail="<b>Protect views by login or role:</b> <code>@login_required</code> redirects guests to <code>LOGIN_URL</code>. <code>@permission_required('app.add_model', raise_exception=True)</code> returns 403 for non-staff users.">
      <code>@login_required / @permission_required</code><br><span class="mini">Access control</span>
    </div>
    <div class="anat-card" data-detail="<b>Cookie vs Session:</b> <code>response.set_cookie()</code> saves small non-secret preferences in the browser. <code>request.session[...]</code> saves sensitive state (selected item, confirmation message, exam timer) on the server.">
      <code>COOKIES vs request.session</code><br><span class="mini">Remember user state</span>
    </div>
  </div>
  <div class="anat-detail"></div>
</div>""",
    )

    b += block(
        "swap-guide",
        "🧭 Fast Exam Recipe — 4 steps to never freeze on paper",
        table(
            ["Step", "Look in the question for…", "Put it into…"],
            [
                ["<b>1</b>", "The two (or three) nouns — e.g. <i>RoomType</i> &amp; <i>RoomRequest</i>", "<code>models.py</code> — put <code>ForeignKey</code> inside the MANY model + add <code>user</code> if login/ownership is asked"],
                ["<b>2</b>", "<i>'submit / report / book / request'</i> + validation rules", "<code>forms.py</code> — <code>ModelForm</code> excluding <code>user</code> + one <code>clean_&lt;field&gt;()</code> check"],
                ["<b>3</b>", "<i>'list, detail, missing ID, login, owner, group, session/cookie'</i>", "<code>views.py</code> + <code>urls.py</code> — copy the exact 5 views from the Studio above"],
                ["<b>4</b>", "<i>'DTL variables, loops, conditions, inheritance'</i>", "<code>base.html</code> + <code>list.html</code> + <code>detail.html</code> + <code>form.html</code> + <code>registration/login.html</code>"],
            ],
        ),
    )

    items = [
        ("chk-1", "Create a Django project and app; understand <code>django-admin</code> and <code>manage.py</code> commands."),
        ("chk-2", "Configure the database and use migrations correctly (<code>makemigrations</code> + <code>migrate</code>)."),
        ("chk-3", "Write views and URL patterns, including URL parameters (<code>&lt;int:pk&gt;</code>) and missing-record handling (<code>get_object_or_404</code>)."),
        ("chk-4", "Use DTL variables (<code>{{ }}</code>), loops (<code>{% for %}</code>), conditions (<code>{% if %}</code>), and template inheritance (<code>{% extends %}</code>)."),
        ("chk-5", "Handle GET and POST requests; include <code>{% csrf_token %}</code>, validation, and POST-redirect (PRG) handling."),
        ("chk-6", "Define models and relationships; demonstrate Create, Read, Update, and Delete with the ORM/Shell."),
        ("chk-7", "Register and customise models in Django Admin (<code>list_display</code>, <code>list_filter</code>, <code>search_fields</code>)."),
        ("chk-8", "Implement user creation (<code>UserCreationForm</code>), login/logout, protected views, and ownership checks."),
        ("chk-9", "Understand basic groups and permissions (<code>@permission_required</code>, <code>Group.objects.get_or_create</code>)."),
        ("chk-10", "Demonstrate a simple cookie (<code>set_cookie</code> / <code>COOKIES.get</code>) and session (<code>request.session</code>) use case."),
        ("chk-11", "Run the development server, read errors, debug issues, and test valid and invalid inputs."),
    ]
    b += block(
        "checklist",
        "✅ Practical Exam Preparation Checklist (saved in browser)",
        '<div class="chk-wrap">'
        '<div class="chk-meter"><div class="bar"><i></i></div><b class="chk-txt">0 / 11 ready (0%)</b></div>'
        + "".join(
            f'<label class="check"><input type="checkbox" data-ck="{k}"><span>{txt}</span></label>'
            for k, txt in items
        )
        + "</div>",
    )
    return b
