/* Exam Prep - shared behaviour: reveal, TOC, code colouring, steppers, tabs, quizzes, viva filters,
   progress ticks, exam timer, and a tiny MongoDB engine (find / update / aggregate) that runs in the page. */
(function () {
  "use strict";
  const $ = (s, r) => (r || document).querySelector(s);
  const $$ = (s, r) => Array.from((r || document).querySelectorAll(s));
  const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  const store = { get: (k) => { try { return localStorage.getItem(k); } catch (e) { return null; } }, set: (k, v) => { try { localStorage.setItem(k, v); } catch (e) {} } };

  /* ---------- light / dark theme toggle ---------- */
  const prefersDark = () => window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
  const getTheme = () => {
    const saved = store.get("ep:theme");
    return saved === "dark" || saved === "light" ? saved : (prefersDark() ? "dark" : "light");
  };
  let themeBtn = $(".theme-toggle");
  if (!themeBtn) {
    const bar = $(".top .in");
    if (bar) {
      themeBtn = document.createElement("button");
      themeBtn.type = "button";
      themeBtn.className = "theme-toggle";
      bar.appendChild(themeBtn);
    }
  }
  function applyTheme(theme) {
    document.documentElement.dataset.theme = theme;
    if (!themeBtn) return;
    const isDark = theme === "dark";
    themeBtn.textContent = isDark ? "☀️ Light" : "🌙 Dark";
    themeBtn.setAttribute("aria-pressed", String(isDark));
    themeBtn.setAttribute("aria-label", isDark ? "Switch to light mode" : "Switch to dark mode");
    themeBtn.title = isDark ? "Switch to light mode" : "Switch to dark mode";
  }
  applyTheme(getTheme());
  if (themeBtn) {
    themeBtn.addEventListener("click", () => {
      const next = document.documentElement.dataset.theme === "dark" ? "light" : "dark";
      store.set("ep:theme", next);
      applyTheme(next);
    });
  }
  if (window.matchMedia) {
    const mq = window.matchMedia("(prefers-color-scheme: dark)");
    const onSystem = (e) => {
      const saved = store.get("ep:theme");
      if (saved !== "dark" && saved !== "light") applyTheme(e.matches ? "dark" : "light");
    };
    if (mq.addEventListener) mq.addEventListener("change", onSystem);
    else if (mq.addListener) mq.addListener(onSystem);
  }
  window.addEventListener("storage", (e) => {
    if (e.key === "ep:theme" && (e.newValue === "dark" || e.newValue === "light")) applyTheme(e.newValue);
  });

  /* ---------- reveal on scroll ---------- */
  const io = "IntersectionObserver" in window ? new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }), { threshold: 0.08 }) : null;
  $$(".reveal").forEach((el) => (io ? io.observe(el) : el.classList.add("in")));

  /* ---------- table of contents + scroll spy + top progress ---------- */
  const toc = $(".toc");
  if (toc) {
    const hs = $$("main h2[id]");
    toc.innerHTML = hs.map((h) => `<a href="#${h.id}">${esc(h.textContent.replace(/^\s*[\p{Extended_Pictographic}\s]+/u, ""))}</a>`).join("");
    const links = $$("a", toc);
    window.addEventListener("scroll", () => {
      let cur = 0; hs.forEach((h, i) => { if (h.getBoundingClientRect().top < 140) cur = i; });
      links.forEach((a, i) => a.classList.toggle("on", i === cur));
    }, { passive: true });
  }
  const pb = $(".progress-top");
  if (pb) window.addEventListener("scroll", () => { const d = document.documentElement; pb.style.width = (d.scrollTop / Math.max(1, d.scrollHeight - d.clientHeight)) * 100 + "%"; }, { passive: true });

  /* ---------- code colouring + copy ---------- */
  const KW = {
    python: "def return if elif else for while in import from as class try except finally with lambda not and or is None True False pass break continue global raise yield print",
    js: "const let var function return if else for while new true false null await async this in of typeof",
    bash: "",
    scala: "val var def if else for while match case class object extends import new return true false yield with trait lazy null do try catch finally implicit override private sealed type",
  };
  function colour(code, lang) {
    const kws = new Set(((KW[lang] || "") + "").split(" "));
    let re;
    if (lang === "html" || lang === "django") re = /(<!--[\s\S]*?-->)|(\{#[\s\S]*?#\})|(\{%[\s\S]*?%\})|(\{\{[\s\S]*?\}\})|(<\/?[A-Za-z][\w-]*)|("(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*')/g;
    else if (lang === "json") re = /("(?:\\.|[^"\\])*")(\s*:)?|(\b-?\d+(?:\.\d+)?\b)|(\btrue\b|\bfalse\b|\bnull\b)/g;
    else re = /(#[^\n]*|\/\/[^\n]*)|("""[\s\S]*?"""|'''[\s\S]*?'''|"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*')|(\$[A-Za-z_][\w]*)|(\b\d+(?:\.\d+)?\b)|(\b[A-Za-z_]\w*\b)/g;
    return code.replace(re, (m, a, b, c, d, e, f) => {
      if (lang === "html" || lang === "django") {
        if (a || b) return `<span class="c">${esc(m)}</span>`;
        if (c) return `<span class="t">${esc(m)}</span>`;
        if (d) return `<span class="n">${esc(m)}</span>`;
        if (e) return `<span class="f">${esc(m)}</span>`;
        if (f) return `<span class="s">${esc(m)}</span>`;
        return esc(m);
      }
      if (lang === "json") {
        if (a) return `<span class="${b ? "f" : "s"}">${esc(a)}</span>${esc(b || "")}`;
        if (c) return `<span class="n">${esc(m)}</span>`;
        if (d) return `<span class="k">${esc(m)}</span>`;
        return esc(m);
      }
      if (a) return `<span class="c">${esc(m)}</span>`;
      if (b) return `<span class="s">${esc(m)}</span>`;
      if (c) return `<span class="t">${esc(m)}</span>`;
      if (d) return `<span class="n">${esc(m)}</span>`;
      if (e && kws.has(m)) return `<span class="k">${esc(m)}</span>`;
      return esc(m);
    });
  }
  $$("pre.code").forEach((pre) => {
    const src = pre.textContent.replace(/^\n/, "").replace(/\s+$/, "");
    const lang = pre.dataset.lang || "text";
    pre.innerHTML = `<code>${["text", "output"].includes(lang) ? esc(src) : colour(src, lang)}</code>`;
    const b = document.createElement("button"); b.className = "copy"; b.textContent = "Copy";
    b.onclick = () => { (navigator.clipboard ? navigator.clipboard.writeText(src) : Promise.reject()).then(() => { b.textContent = "Copied ✓"; setTimeout(() => (b.textContent = "Copy"), 1400); }, () => { const t = document.createElement("textarea"); t.value = src; document.body.appendChild(t); t.select(); document.execCommand("copy"); t.remove(); b.textContent = "Copied ✓"; setTimeout(() => (b.textContent = "Copy"), 1400); }); };
    pre.appendChild(b);
  });

  /* ---------- stepper (the animated "story" boxes) ---------- */
  $$(".stepper").forEach((st) => {
    const nodes = $$(".st-node", st), track = $(".st-track", st);
    const cap = document.createElement("div"); cap.className = "st-cap"; st.appendChild(cap);
    const ctl = document.createElement("div"); ctl.className = "st-ctl";
    ctl.innerHTML = '<button class="btn small ghost" data-a="prev">◀ Back</button><button class="btn small" data-a="play">▶ Play</button><button class="btn small ghost" data-a="next">Next ▶</button>';
    st.appendChild(ctl);
    const packet = document.createElement("div"); packet.className = "packet"; track.appendChild(packet);
    const target = st.dataset.target ? $(st.dataset.target) : null;
    let i = 0, timer = null;
    function show(n) {
      i = (n + nodes.length) % nodes.length;
      nodes.forEach((nd, k) => { nd.classList.toggle("on", k === i); nd.classList.toggle("done", k < i); });
      const nd = nodes[i];
      cap.innerHTML = `<b>${i + 1}. ${nd.querySelector("b").innerHTML}</b> &nbsp;${nd.querySelector(".hid").innerHTML}`;
      packet.style.left = nd.offsetLeft + nd.offsetWidth / 2 - 8 + "px"; packet.style.top = nd.offsetTop - 8 + "px";
      if (target) $$("[data-lvl]", target).forEach((el) => el.classList.toggle("focus", el.dataset.lvl === nd.dataset.hl));
    }
    function stop() { clearInterval(timer); timer = null; $("[data-a=play]", ctl).textContent = "▶ Play"; }
    function play(loop) { stop(); $("[data-a=play]", ctl).textContent = "⏸ Pause"; timer = setInterval(() => { if (!loop && i === nodes.length - 1) { stop(); return; } show(i + 1); }, 2800); }
    nodes.forEach((nd, k) => nd.addEventListener("click", () => { stop(); show(k); }));
    ctl.addEventListener("click", (e) => { const a = e.target.dataset.a; if (!a) return; if (a === "prev") { stop(); show(i - 1); } if (a === "next") { stop(); show(i + 1); } if (a === "play") timer ? stop() : play(true); });
    show(0);
    window.addEventListener("resize", () => show(i));
    if (io) { const o = new IntersectionObserver((es) => { if (es[0].isIntersecting) { o.disconnect(); setTimeout(() => play(false), 500); } }, { threshold: 0.5 }); o.observe(st); }
  });

  /* ---------- tabs ---------- */
  $$(".tabs").forEach((t) => {
    const panes = $$(":scope > .tab-pane", t), bar = document.createElement("div"); bar.className = "tabs-bar";
    panes.forEach((p, k) => { const b = document.createElement("button"); b.textContent = p.dataset.title; b.onclick = () => sel(k); bar.appendChild(b); });
    t.insertBefore(bar, t.firstChild);
    function sel(k) { $$("button", bar).forEach((b, j) => b.classList.toggle("on", j === k)); panes.forEach((p, j) => p.classList.toggle("on", j === k)); }
    sel(0);
  });

  /* ---------- quiz ---------- */
  $$(".quiz").forEach((q) => {
    $$("input", q).forEach((inp) => inp.addEventListener("change", () => {
      if (q.classList.contains("done")) return;
      q.classList.add("done");
      $$("label", q).forEach((l) => { const v = $("input", l).value; if (v === q.dataset.answer) l.classList.add("right"); else if ($("input", l).checked) l.classList.add("wrong"); });
    }));
  });

  /* ---------- viva filters ---------- */
  $$(".filters").forEach((f) => {
    const items = $$(".qa");
    f.addEventListener("click", (e) => {
      const b = e.target.closest("button"); if (!b) return;
      $$("button", f).forEach((x) => x.classList.toggle("on", x === b));
      items.forEach((d) => { d.style.display = b.dataset.f === "all" || d.dataset.cat === b.dataset.f ? "" : "none"; });
    });
    const all = $("button[data-f=all]", f); if (all) all.classList.add("on");
  });

  /* ---------- clickable file tree ---------- */
  $$(".tree").forEach((tr) => {
    const info = tr.nextElementSibling;
    $$("div[data-info]", tr).forEach((d) => d.addEventListener("click", () => { $$("div", tr).forEach((x) => x.classList.remove("on")); d.classList.add("on"); info.innerHTML = d.dataset.info; }));
    const first = $("div[data-info]", tr); if (first) first.click();
  });

  /* ---------- schema detective ---------- */
  $$(".detective-wrap").forEach((w) => {
    const fields = $(".fields", w);
    function add(sp) { if (sp.classList.contains("on")) return; sp.classList.add("on"); sp.dataset.f.split(",").forEach((f) => { const s = document.createElement("span"); s.textContent = f.trim(); fields.appendChild(s); }); }
    $$(".hl", w).forEach((sp) => sp.addEventListener("click", () => add(sp)));
    const all = $(".reveal-all", w); if (all) all.onclick = () => $$(".hl", w).forEach(add);
  });

  /* ---------- "I finished this lesson" ticks + progress bars ---------- */
  $$("input[data-ck]").forEach((c) => { const k = "ep:" + c.dataset.ck; c.checked = store.get(k) === "1"; c.addEventListener("change", () => store.set(k, c.checked ? "1" : "0")); });
  $$("[data-lessons]").forEach((box) => {
    const ids = box.dataset.lessons.split(",");
    const done = ids.filter((id) => store.get("ep:done:" + id) === "1").length;
    const bar = $(".bar i", box); if (bar) setTimeout(() => (bar.style.width = (done / ids.length) * 100 + "%"), 300);
    const t = $(".count", box); if (t) t.textContent = `${done} of ${ids.length} lessons done`;
  });

  /* ---------- exam timer ---------- */
  $$(".exam-timer").forEach((box) => {
    const plan = JSON.parse(box.dataset.plan), total = plan.reduce((a, p) => a + p.m, 0);
    const tl = $(".timeline", box), clock = $(".clock", box), now = $(".now", box);
    tl.innerHTML = plan.map((p) => `<div style="flex:${p.m};background:${p.c}">${p.m} min<small>${p.t}</small></div>`).join("");
    const segs = $$("div", tl);
    let left = total * 60, timer = null;
    const fmt = (s) => String(Math.floor(s / 3600)).padStart(1, "0") + ":" + String(Math.floor((s % 3600) / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
    function paint() {
      clock.textContent = fmt(left);
      const used = (total * 60 - left) / 60; let acc = 0, idx = plan.length - 1;
      for (let k = 0; k < plan.length; k++) { acc += plan[k].m; if (used < acc) { idx = k; break; } }
      segs.forEach((s, k) => s.classList.toggle("cur", timer !== null && k === idx));
      now.innerHTML = timer !== null || left < total * 60 ? `<b>Now:</b> ${plan[idx].t} - ${plan[idx].d}` : "Press Start to practise with a real countdown.";
    }
    $(".start", box).onclick = (e) => { if (timer) { clearInterval(timer); timer = null; e.target.textContent = "▶ Resume"; paint(); return; } e.target.textContent = "⏸ Pause"; timer = setInterval(() => { left--; if (left <= 0) { clearInterval(timer); timer = null; left = 0; } paint(); }, 1000); paint(); };
    $(".reset", box).onclick = () => { clearInterval(timer); timer = null; left = total * 60; $(".start", box).textContent = "▶ Start"; paint(); };
    paint();
  });

  /* =====================================================================
     A tiny MongoDB engine, so you can practise queries right in the page
     ===================================================================== */
  const getPath = (d, p) => String(p).split(".").reduce((o, k) => (o == null ? undefined : o[k]), d);
  const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  function testOp(v, op, a) {
    switch (op) {
      case "$eq": return v === a; case "$ne": return v !== a;
      case "$gt": return v != null && v > a; case "$gte": return v != null && v >= a;
      case "$lt": return v != null && v < a; case "$lte": return v != null && v <= a;
      case "$in": return a.some((x) => x === v); case "$nin": return !a.some((x) => x === v);
      case "$exists": return (v !== undefined) === !!a;
      case "$regex": return typeof v === "string" && new RegExp(a instanceof RegExp ? a.source : a, a instanceof RegExp ? a.flags : "").test(v);
      case "$not": return !matchOps(v, a);
      default: throw new Error("Operator not supported in this practice box: " + op);
    }
  }
  function matchOps(v, o) { if (o instanceof RegExp) return typeof v === "string" && o.test(v); return Object.entries(o).every(([op, a]) => testOp(v, op, a)); }
  function matches(doc, f) {
    return Object.entries(f || {}).every(([k, c]) => {
      if (k === "$and") return c.every((x) => matches(doc, x));
      if (k === "$or") return c.some((x) => matches(doc, x));
      if (k === "$nor") return !c.some((x) => matches(doc, x));
      const v = getPath(doc, k);
      if (c instanceof RegExp) return typeof v === "string" && c.test(v);
      if (c && typeof c === "object" && !Array.isArray(c) && Object.keys(c).some((x) => x.startsWith("$"))) return matchOps(v, c);
      if (Array.isArray(v) && !Array.isArray(c)) return v.some((x) => x === c);
      return same(v, c);
    });
  }
  const cmp = (a, b) => (a === b ? 0 : a == null ? -1 : b == null ? 1 : a < b ? -1 : 1);
  const sortDocs = (docs, spec) => docs.slice().sort((x, y) => { for (const [k, d] of Object.entries(spec)) { const c = cmp(getPath(x, k), getPath(y, k)); if (c) return c * (d < 0 ? -1 : 1); } return 0; });
  function project(d, spec) {
    const keys = Object.keys(spec), inc = keys.filter((k) => spec[k] && k !== "_id");
    const out = {};
    if (inc.length) { if (spec._id !== 0 && "_id" in d) out._id = d._id; keys.forEach((k) => { if (k === "_id") return; const s = spec[k]; if (s === 1 || s === true) out[k] = getPath(d, k); else if (s) out[k] = evalExpr(s, d); }); }
    else { Object.assign(out, d); keys.forEach((k) => delete out[k]); }
    return out;
  }
  function evalExpr(e, d) {
    if (typeof e === "string" && e[0] === "$") return getPath(d, e.slice(1));
    if (Array.isArray(e)) return e.map((x) => evalExpr(x, d));
    if (e && typeof e === "object" && !(e instanceof Date)) {
      const ks = Object.keys(e);
      if (ks.length === 1 && ks[0][0] === "$") {
        const op = ks[0], raw = e[op], a = Array.isArray(raw) ? raw.map((x) => evalExpr(x, d)) : [evalExpr(raw, d)];
        switch (op) {
          case "$multiply": return a.reduce((p, c) => p * c, 1); case "$add": return a.reduce((p, c) => p + c, 0);
          case "$subtract": return a[0] - a[1]; case "$divide": return a[0] / a[1];
          case "$substr": case "$substrBytes": return String(a[0]).substr(a[1], a[2]); case "$concat": return a.join("");
          case "$toUpper": return String(a[0]).toUpperCase(); case "$toLower": return String(a[0]).toLowerCase();
          case "$round": return Number(a[0].toFixed(a[1] || 0));
          case "$cond": { const c = Array.isArray(raw) ? raw : [raw.if, raw.then, raw.else]; return evalExpr(c[0], d) ? evalExpr(c[1], d) : evalExpr(c[2], d); }
          case "$eq": return a[0] === a[1]; case "$gt": return a[0] > a[1]; case "$gte": return a[0] >= a[1]; case "$lt": return a[0] < a[1];
          default: throw new Error("Expression not supported in this practice box: " + op);
        }
      }
      return Object.fromEntries(Object.entries(e).map(([k, v]) => [k, evalExpr(v, d)]));
    }
    return e;
  }
  function accumulate(op, vals) {
    const nums = vals.filter((v) => typeof v === "number");
    switch (op) {
      case "$sum": return nums.reduce((a, b) => a + b, 0);
      case "$avg": return nums.length ? nums.reduce((a, b) => a + b, 0) / nums.length : null;
      case "$min": return vals.reduce((a, b) => (a == null || b < a ? b : a), null);
      case "$max": return vals.reduce((a, b) => (a == null || b > a ? b : a), null);
      case "$first": return vals[0]; case "$last": return vals[vals.length - 1]; case "$push": return vals;
      default: throw new Error("Accumulator not supported in this practice box: " + op);
    }
  }
  function runStage(docs, st) {
    const [op, arg] = Object.entries(st).filter(([k]) => k[0] === "$")[0];
    switch (op) {
      case "$match": return docs.filter((d) => matches(d, arg));
      case "$sort": return sortDocs(docs, arg);
      case "$limit": return docs.slice(0, arg);
      case "$skip": return docs.slice(arg);
      case "$project": return docs.map((d) => project(d, arg));
      case "$addFields": return docs.map((d) => Object.assign({}, d, Object.fromEntries(Object.entries(arg).map(([k, v]) => [k, evalExpr(v, d)]))));
      case "$count": return [{ [arg]: docs.length }];
      case "$unwind": { const p = (typeof arg === "string" ? arg : arg.path).slice(1); return docs.flatMap((d) => (Array.isArray(getPath(d, p)) ? getPath(d, p).map((x) => Object.assign({}, d, { [p]: x })) : [])); }
      case "$group": {
        const groups = new Map();
        docs.forEach((d) => { const id = evalExpr(arg._id, d), key = JSON.stringify(id); if (!groups.has(key)) groups.set(key, { id, docs: [] }); groups.get(key).docs.push(d); });
        return [...groups.values()].map((g) => { const out = { _id: g.id }; Object.entries(arg).forEach(([n, acc]) => { if (n === "_id") return; const [aop, aarg] = Object.entries(acc)[0]; out[n] = accumulate(aop, g.docs.map((d) => evalExpr(aarg, d))); }); return out; });
      }
      default: throw new Error("Stage not supported in this practice box: " + op);
    }
  }
  const runPipeline = (docs, stages) => stages.reduce((cur, st) => runStage(cur, st), docs);
  const fresh = () => (window.ORDERS || []).map((o, i) => Object.assign({ _id: ("65f0a1b2c3d4e5f6a7b8" + (1000 + i).toString(16).padStart(4, "0")).slice(0, 24) }, o));
  const hex = () => Array.from({ length: 24 }, () => "0123456789abcdef"[Math.floor(Math.random() * 16)]).join("");

  function makeDb(state) {
    class Cursor { constructor(d) { this.d = d; } sort(s) { this.d = sortDocs(this.d, s); return this; } limit(n) { this.d = this.d.slice(0, n); return this; } skip(n) { this.d = this.d.slice(n); return this; } toArray() { return this.d; } count() { return this.d.length; } }
    const col = {
      find: (f, p) => { let r = state.docs.filter((d) => matches(d, f)); if (p) r = r.map((d) => project(d, p)); return new Cursor(r); },
      findOne: (f, p) => { const r = state.docs.find((d) => matches(d, f)); return r ? (p ? project(r, p) : r) : null; },
      countDocuments: (f) => state.docs.filter((d) => matches(d, f)).length,
      distinct: (field, f) => [...new Set(state.docs.filter((d) => matches(d, f)).map((d) => getPath(d, field)))],
      aggregate: (p) => new Cursor(runPipeline(state.docs, p)),
      insertOne: (doc) => { const d = Object.assign({ _id: hex() }, doc); state.docs.push(d); return { acknowledged: true, insertedId: d._id }; },
      insertMany: (arr) => { arr.forEach((doc) => state.docs.push(Object.assign({ _id: hex() }, doc))); return { acknowledged: true, insertedCount: arr.length }; },
      updateOne: (f, u) => upd(f, u, false), updateMany: (f, u) => upd(f, u, true),
      deleteOne: (f) => { const i = state.docs.findIndex((d) => matches(d, f)); if (i >= 0) state.docs.splice(i, 1); return { acknowledged: true, deletedCount: i >= 0 ? 1 : 0 }; },
      deleteMany: (f) => { const n = state.docs.length; state.docs = state.docs.filter((d) => !matches(d, f)); return { acknowledged: true, deletedCount: n - state.docs.length }; },
    };
    function upd(f, u, many) {
      let n = 0;
      for (const d of state.docs) {
        if (!matches(d, f)) continue; n++;
        Object.entries(u).forEach(([op, spec]) => Object.entries(spec).forEach(([k, v]) => {
          if (op === "$set") d[k] = v; else if (op === "$unset") delete d[k]; else if (op === "$inc") d[k] = (d[k] || 0) + v;
          else if (op === "$mul") d[k] = (d[k] || 0) * v; else if (op === "$push") (d[k] = d[k] || []).push(v);
          else if (op === "$pull") d[k] = (d[k] || []).filter((x) => x !== v); else throw new Error("Update operator not supported: " + op + " (use $set, $inc, $unset, $push, $pull, $mul)");
        }));
        if (!many) break;
      }
      return { acknowledged: true, matchedCount: n, modifiedCount: n };
    }
    return { orders: col };
  }
  function table(docs, withId) {
    const cols = []; docs.forEach((d) => Object.keys(d).forEach((k) => { if (!cols.includes(k)) cols.push(k); }));
    const cell = (v, k) => (k === "_id" && /^[0-9a-f]{24}$/.test(v) ? `<span style="color:#8a94a6">…${v.slice(-6)}</span>` : v && typeof v === "object" ? esc(JSON.stringify(v)) : esc(v === undefined ? "" : v));
    return `<table><tr>${cols.map((c) => `<th>${esc(c)}</th>`).join("")}</tr>${docs.slice(0, 60).map((d, i) => `<tr style="animation-delay:${Math.min(i, 20) * 25}ms">${cols.map((c) => `<td>${cell(d[c], c)}</td>`).join("")}</tr>`).join("")}</table>`;
  }
  function show(result) {
    if (result && typeof result.toArray === "function") result = result.toArray();
    if (Array.isArray(result)) return result.length ? `<p class="meta">${result.length} document${result.length === 1 ? "" : "s"}</p>${table(result)}` : '<p class="meta">0 documents found. (Nothing matched - check your spelling and the field names.)</p>';
    if (result === null) return '<p class="meta">null (nothing found)</p>';
    if (result && typeof result === "object" && !Array.isArray(result)) return `<p class="meta">1 document</p>${table([result])}`;
    return `<p class="meta">Result</p><div style="font:700 1.4rem Consolas">${esc(JSON.stringify(result))}</div>`;
  }
  $$(".sandbox").forEach((sb) => {
    const state = { docs: fresh() };
    const ta = $("textarea", sb), res = $(".res", sb);
    function run() {
      let code = ta.value.trim().replace(/;\s*$/, "");
      try { const out = new Function("db", "return (" + code + ")")(makeDb(state)); res.innerHTML = show(out); }
      catch (e) { res.innerHTML = `<div class="err">⚠ ${esc(e.message)}\nTip: write it like db.orders.find({...}) and check your { } and quotes.</div>`; }
    }
    $(".run", sb).onclick = run;
    ta.addEventListener("keydown", (e) => { if ((e.ctrlKey || e.metaKey) && e.key === "Enter") run(); });
    $$(".chips button", sb).forEach((b) => (b.onclick = () => { ta.value = b.dataset.q; run(); }));
    const rs = $(".reset", sb); if (rs) rs.onclick = () => { state.docs = fresh(); res.innerHTML = '<p class="meta">Data reset to the original 40 orders.</p>'; };
    const first = $(".chips button", sb); if (first && !ta.value) { ta.value = first.dataset.q; }
    run();
  });

  /* ---------- pipeline player ---------- */
  const PRESETS = {
    top3: { title: "Top 3 restaurants by revenue", stages: [
      { s: { $match: { status: { $ne: "Cancelled" } } }, why: "Cancelled orders earned no money, so we throw them away first. Less data = faster work." },
      { s: { $group: { _id: "$restaurant", revenue: { $sum: "$amount" } } }, why: "Put all orders of the same restaurant in one bucket and add up their amounts." },
      { s: { $sort: { revenue: -1 } }, why: "Arrange the buckets - biggest revenue first (-1 means high to low)." },
      { s: { $limit: 3 }, why: "Keep only the first 3 buckets. That is our answer!" } ] },
    city: { title: "City-wise sales", stages: [
      { s: { $match: { status: { $ne: "Cancelled" } } }, why: "Only delivered orders count as sales." },
      { s: { $group: { _id: "$city", sales: { $sum: "$amount" } } }, why: "One bucket per city, adding the amounts." },
      { s: { $sort: { sales: -1 } }, why: "Show the best city first." } ] },
    popular: { title: "Most popular food item", stages: [
      { s: { $group: { _id: "$food_item", total_qty: { $sum: "$quantity" } } }, why: "One bucket per food item, adding how many plates were ordered." },
      { s: { $sort: { total_qty: -1 } }, why: "Most plates first." },
      { s: { $limit: 1 }, why: "Only the winner." } ] },
    cancel: { title: "How many orders per status?", stages: [
      { s: { $group: { _id: "$status", orders: { $sum: 1 } } }, why: "$sum: 1 means 'add 1 for every order' - that is how you COUNT in a group." },
      { s: { $sort: { orders: -1 } }, why: "Biggest group first." } ] },
  };
  $$(".pp").forEach((pp) => {
    const sel = $("select", pp), stagesBox = $(".stages", pp), body = $(".body", pp);
    sel.innerHTML = Object.entries(PRESETS).map(([k, p]) => `<option value="${k}">${p.title}</option>`).join("");
    let preset, results, idx = 0;
    const base = fresh();
    function load() {
      preset = PRESETS[sel.value]; results = [base]; preset.stages.forEach((st) => results.push(runStage(results[results.length - 1], st.s))); idx = 0; draw();
    }
    function tiles(docs, original) {
      if (original) { const ids = new Set(docs.map((d) => d.order_id)); return base.map((d, i) => `<div class="tile ${d.status === "Cancelled" ? "bad" : ""} ${ids.has(d.order_id) ? "" : "gone"}" style="animation-delay:${i * 12}ms" title="${esc(JSON.stringify(d))}">${d.order_id}</div>`).join(""); }
      return docs.map((d, i) => `<div class="tile big" style="animation-delay:${i * 60}ms">${esc(Object.entries(d).map(([k, v]) => (k === "_id" ? v : k + ": " + v)).join("  |  "))}</div>`).join("");
    }
    function draw() {
      stagesBox.innerHTML = '<div class="stg ' + (idx === 0 ? "on" : "done") + '" data-i="0">All 40 orders</div>' + preset.stages.map((st, k) => `<div class="stg ${idx === k + 1 ? "on" : idx > k + 1 ? "done" : ""}" data-i="${k + 1}">${Object.keys(st.s)[0]}</div>`).join("");
      const cur = results[idx], prev = results[Math.max(0, idx - 1)];
      const orig = idx === 0 || cur.length === 0 || cur[0].order_id !== undefined && cur.every((d) => d.order_id !== undefined);
      let html = "";
      if (idx === 0) html += `<div class="why">We start with <b>all ${cur.length} orders</b>. Each square is one order (red = cancelled). Press <b>Next stage</b> to push them through the belt.</div>`;
      else html += `<div class="why"><b>Stage ${idx}: <code>${esc(JSON.stringify(preset.stages[idx - 1].s))}</code></b><br>${preset.stages[idx - 1].why}<br><small>${prev.length} document${prev.length === 1 ? "" : "s"} in &rarr; <b>${cur.length} out</b></small></div>`;
      html += `<div class="strip">${tiles(cur, orig)}</div>`;
      if (cur.length && !(orig && idx === 0)) html += table(cur.slice(0, 8)) + (cur.length > 8 ? `<p class="meta">…and ${cur.length - 8} more rows</p>` : "");
      body.innerHTML = html;
    }
    sel.onchange = load;
    $(".next", pp).onclick = () => { if (idx < preset.stages.length) { idx++; draw(); } };
    $(".prev", pp).onclick = () => { if (idx > 0) { idx--; draw(); } };
    $(".restart", pp).onclick = () => { idx = 0; draw(); };
    stagesBox.addEventListener("click", (e) => { const s = e.target.closest(".stg"); if (s) { idx = +s.dataset.i; draw(); } });
    load();
  });

  /* ---------- reveal-on-press solution boxes ---------- */
  $$(".reveal-box").forEach((box) => {
    const btn = $(".reveal-btn", box);
    if (!btn) return;
    const label = btn.dataset.label || "Show solution";
    btn.addEventListener("click", () => {
      const open = box.classList.toggle("open");
      const ic = $(".rv-ic", btn);
      if (ic) ic.textContent = open ? "Hide ▲" : "Reveal ▼";
      btn.setAttribute("aria-expanded", String(open));
      if (!btn.dataset.keepText) {
        const t = $(".rv-t", btn);
        if (t) t.textContent = open ? (btn.dataset.openLabel || label) : label;
      }
    });
  });

  /* ---------- enhanced viva toolbar: mastery, reveal all, hide all, random ---------- */
  $$(".viva-toolbar").forEach((bar) => {
    const scope = bar.closest("section") || document;
    const cards = () => $$("details.qa", scope);
    const stat = $(".vstat", bar);
    function updateStat() {
      const all = cards();
      const got = all.filter((d) => { const c = $("input[data-viva]", d); return c && c.checked; }).length;
      if (stat) stat.textContent = `${got} / ${all.length} mastered`;
    }
    cards().forEach((d) => {
      const cb = $("input[data-viva]", d);
      if (!cb) return;
      const key = "ep:viva:" + cb.dataset.viva;
      cb.checked = store.get(key) === "1";
      d.classList.toggle("mastered", cb.checked);
      cb.addEventListener("change", () => {
        store.set(key, cb.checked ? "1" : "0");
        d.classList.toggle("mastered", cb.checked);
        updateStat();
      });
    });
    const showAll = $(".v-show-all", bar);
    if (showAll) showAll.onclick = () => cards().forEach((d) => { if (d.style.display !== "none") d.open = true; });
    const hideAll = $(".v-hide-all", bar);
    if (hideAll) hideAll.onclick = () => cards().forEach((d) => { d.open = false; });
    const rand = $(".v-rand", bar);
    if (rand) rand.onclick = () => {
      const vis = cards().filter((d) => d.style.display !== "none");
      if (!vis.length) return;
      const pick = vis[Math.floor(Math.random() * vis.length)];
      cards().forEach((d) => { d.open = false; d.classList.remove("pulse-q"); });
      pick.scrollIntoView({ behavior: "smooth", block: "center" });
      pick.classList.add("pulse-q");
    };
    updateStat();
  });

  /* ---------- MongoDB $jsonSchema Validator Lab ---------- */
  const VALIDATORS = {
    patients: {
      cases: [
        { label: "Valid (Riya, O+)", bad: false, doc: { name: "Riya Sharma", blood_group: "O+", contact: { city: "Jaipur", phone: "9876543210" }, visits: [{ doctor: "Dr. Mehta" }] } },
        { label: "9-digit phone", bad: true, doc: { name: "Amit", blood_group: "A+", contact: { city: "Delhi", phone: "987654321" } } },
        { label: 'Lowercase "b+"', bad: true, doc: { name: "Amit", blood_group: "b+", contact: { city: "Delhi", phone: "9876543210" } } },
        { label: "Empty visits []", bad: true, doc: { name: "Amit", blood_group: "AB+", contact: { city: "Pune", phone: "9876543210" }, visits: [] } },
        { label: "Missing city", bad: true, doc: { name: "Amit", blood_group: "A+", contact: { phone: "9876543210" } } },
        { label: "Missing doctor in visit", bad: true, doc: { name: "Amit", blood_group: "O+", contact: { city: "Kota", phone: "9876543210" }, visits: [{ date: "2026-12-10" }] } },
      ],
      check(d) {
        const hasName = typeof d.name === "string" && d.name.length > 0;
        const hasContactObj = d.contact && typeof d.contact === "object" && !Array.isArray(d.contact);
        const bgOk = d.blood_group === undefined ? null : ["A+", "B+", "O+", "AB+"].includes(d.blood_group);
        const cityOk = hasContactObj && typeof d.contact.city === "string";
        const phoneOk = hasContactObj && typeof d.contact.phone === "string" && /^[0-9]{10}$/.test(d.contact.phone);
        let visitsOk = null, visitsMsg = "Optional (not in top-level required), skipped.";
        if (d.visits !== undefined) {
          if (!Array.isArray(d.visits) || d.visits.length < 1) { visitsOk = false; visitsMsg = "Must be a non-empty array (minItems: 1)."; }
          else if (!d.visits.every((v) => v && typeof v === "object" && typeof v.doctor === "string")) { visitsOk = false; visitsMsg = "Every visit object must contain a string 'doctor'."; }
          else { visitsOk = true; visitsMsg = `${d.visits.length} visit(s) with string doctor.`; }
        }
        return [
          { ok: hasName, label: 'required: "name" (string)', msg: hasName ? `"${d.name}"` : "Missing or not a string." },
          { ok: bgOk, label: 'blood_group enum ["A+","B+","O+","AB+"]', msg: bgOk === null ? "Omitted (optional)." : bgOk ? `"${d.blood_group}" matches exact case.` : `"${d.blood_group}" rejected (case-sensitive!).` },
          { ok: cityOk, label: "contact.city (required string)", msg: cityOk ? `"${d.contact.city}"` : "contact.city is missing or not a string." },
          { ok: phoneOk, label: 'contact.phone pattern "^[0-9]{10}$"', msg: phoneOk ? `"${d.contact.phone}" = exactly 10 digits.` : `"${hasContactObj ? d.contact.phone : ""}" fails 10-digit regex.` },
          { ok: visitsOk, label: "visits (minItems: 1, item.doctor string)", msg: visitsMsg },
        ];
      },
    },
    bookings: {
      cases: [
        { label: "Valid (B201 Neha)", bad: false, doc: { booking_id: "B201", status: "Confirmed", guest: { name: "Neha", email: "neha@gmail.com" }, rooms: [{ type: "Deluxe", nights: 2, rate: 4000 }, { type: "Standard", nights: 3, rate: 2500 }] } },
        { label: "nights: 0", bad: true, doc: { booking_id: "B202", status: "Pending", guest: { name: "Raj", email: "raj@gmail.com" }, rooms: [{ type: "Deluxe", nights: 0, rate: 4000 }] } },
        { label: "rate: 0", bad: true, doc: { booking_id: "B203", status: "Pending", guest: { name: "Raj", email: "raj@gmail.com" }, rooms: [{ type: "Deluxe", nights: 1, rate: 0 }] } },
        { label: "Empty rooms []", bad: true, doc: { booking_id: "B204", status: "Confirmed", guest: { name: "Raj", email: "raj@gmail.com" }, rooms: [] } },
        { label: 'status: "Booked"', bad: true, doc: { booking_id: "B205", status: "Booked", guest: { name: "Raj", email: "raj@gmail.com" }, rooms: [{ type: "Deluxe", nights: 1, rate: 2500 }] } },
        { label: "Missing guest.email", bad: true, doc: { booking_id: "B206", status: "Cancelled", guest: { name: "Raj" }, rooms: [{ type: "Standard", nights: 2, rate: 1800 }] } },
      ],
      check(d) {
        const idOk = typeof d.booking_id === "string";
        const stOk = d.status === undefined ? null : ["Pending", "Confirmed", "Cancelled"].includes(d.status);
        const gObj = d.guest && typeof d.guest === "object";
        const gOk = !!(gObj && typeof d.guest.name === "string" && typeof d.guest.email === "string");
        let rOk = false, rMsg = "Must be a non-empty array.";
        if (Array.isArray(d.rooms) && d.rooms.length >= 1) {
          const badRoom = d.rooms.find((r) => !(r && typeof r.type === "string" && Number.isInteger(r.nights) && r.nights >= 1 && typeof r.rate === "number" && r.rate > 0));
          if (!badRoom) {
            const bill = d.rooms.reduce((s, r) => s + r.nights * r.rate, 0);
            rOk = true; rMsg = `${d.rooms.length} valid room(s). Total bill = Rs ${bill.toLocaleString("en-IN")}.`;
          } else {
            if (!Number.isInteger(badRoom.nights) || badRoom.nights < 1) rMsg = `nights (${badRoom.nights}) must be integer >= 1.`;
            else if (typeof badRoom.rate !== "number" || badRoom.rate <= 0) rMsg = `rate (${badRoom.rate}) fails exclusiveMinimum (> 0).`;
            else rMsg = "Room missing string type.";
          }
        }
        return [
          { ok: idOk, label: 'required: "booking_id" (string)', msg: idOk ? `"${d.booking_id}"` : "Missing booking_id." },
          { ok: stOk, label: 'status enum ["Pending","Confirmed","Cancelled"]', msg: stOk === null ? "Optional." : stOk ? `"${d.status}" allowed.` : `"${d.status}" not in enum.` },
          { ok: gOk, label: "guest { name, email } (both required strings)", msg: gOk ? `${d.guest.name} <${d.guest.email}>` : "Missing guest name or email." },
          { ok: rOk, label: "rooms (minItems: 1, type str, nights int≥1, rate>0)", msg: rMsg },
        ];
      },
    },
  };
  $$(".val-lab").forEach((lab) => {
    const spec = VALIDATORS[lab.dataset.schema];
    if (!spec) return;
    const btns = $(".preset-row", lab), docEl = $(".val-doc", lab), rulesEl = $(".val-rules", lab), verdict = $(".val-verdict", lab);
    btns.innerHTML = spec.cases.map((c, i) => `<button type="button" class="${c.bad ? "bad-btn" : ""}" data-i="${i}">${esc(c.label)}</button>`).join("");
    function run(i) {
      $$("button", btns).forEach((b, k) => b.classList.toggle("on", k === i));
      const c = spec.cases[i];
      docEl.textContent = JSON.stringify(c.doc, null, 2);
      const res = spec.check(c.doc);
      rulesEl.innerHTML = "";
      let failed = false;
      res.forEach((r, idx) => {
        if (r.ok === false) failed = true;
        const div = document.createElement("div");
        div.className = "val-rule " + (r.ok === true ? "pass" : r.ok === false ? "fail" : "skip");
        div.style.animationDelay = idx * 65 + "ms";
        div.innerHTML = `<span class="st">${r.ok === true ? "✓" : r.ok === false ? "✗" : "—"}</span><div><b>${r.label}</b><br><span class="mini">${esc(r.msg)}</span></div>`;
        rulesEl.appendChild(div);
      });
      verdict.className = "val-verdict " + (failed ? "bad" : "ok");
      verdict.textContent = failed ? "✗ MongoError: Document failed validation (insert rejected)" : "✓ acknowledged: true — Document passes all $jsonSchema rules!";
    }
    btns.addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) run(+b.dataset.i); });
    run(0);
  });

  /* ---------- Embed vs Reference Interactive Toggle ---------- */
  const ER_DATA = {
    embed: {
      html: `<div class="er-box"><b>orders (1 collection, 1 read!)</b><br>{ order_id: 101,<br>&nbsp;&nbsp;customer: "Riya",<br>&nbsp;&nbsp;items: [<br>&nbsp;&nbsp;&nbsp;&nbsp;{ name: "Dosa", price: 120, qty: 2 },<br>&nbsp;&nbsp;&nbsp;&nbsp;{ name: "Lassi", price: 60, qty: 1 }<br>&nbsp;&nbsp;]<br>}</div><div class="er-box" style="display:flex;align-items:center;justify-content:center;text-align:center"><div><b>Best when:</b><br>Items are small, bounded,<br>and always read WITH the order.<br><span class="mv-pill ok" style="margin-top:8px">No $lookup needed</span></div></div>`,
      read: 95, dup: 65, growth: 35,
      note: "Fast single-document reads! Keep embedded arrays bounded (never store millions of logs/comments inside one doc — max doc size is 16 MB).",
    },
    ref: {
      html: `<div class="er-box ref"><b>orders</b><br>{ order_id: 101,<br>&nbsp;&nbsp;<span class="ref">customer_id: 7</span>,<br>&nbsp;&nbsp;amount: 300<br>}</div><div class="er-box ref"><b>customers</b><br>{ _id: <span class="ref">7</span>, name: "Riya",<br>&nbsp;&nbsp;city: "Jaipur",<br>&nbsp;&nbsp;phone: "9876543210"<br>}</div>`,
      read: 62, dup: 10, growth: 95,
      note: "Zero duplicate profile data — updating Riya's city in ONE place updates it everywhere. Use <code>$lookup</code> when you need both together.",
    },
  };
  $$(".er-toggle").forEach((box) => {
    const view = $(".er-view", box), note = $(".er-note", box);
    const bars = { read: $(".m-read i", box), dup: $(".m-dup i", box), growth: $(".m-growth i", box) };
    const vals = { read: $(".v-read", box), dup: $(".v-dup", box), growth: $(".v-growth", box) };
    function set(mode) {
      $$(".preset-row button", box).forEach((b) => b.classList.toggle("on", b.dataset.mode === mode));
      const d = ER_DATA[mode];
      view.innerHTML = d.html;
      note.innerHTML = d.note;
      bars.read.style.width = d.read + "%"; vals.read.textContent = d.read + "%";
      bars.dup.style.width = d.dup + "%"; vals.dup.textContent = d.dup + "%";
      bars.growth.style.width = d.growth + "%"; vals.growth.textContent = d.growth + "%";
    }
    box.addEventListener("click", (e) => { const b = e.target.closest("button[data-mode]"); if (b) set(b.dataset.mode); });
    set("embed");
  });

  /* ---------- COLLSCAN vs IXSCAN Animated Race ---------- */
  $$(".idx-race").forEach((race) => {
    const collEl = $(".lane-coll", race), ixEl = $(".lane-ix", race), info = $(".race-info", race);
    const N = 40, target = 27;
    function renderEmpty() {
      collEl.innerHTML = Array.from({ length: N }, (_, i) => `<span title="doc ${i + 1}"></span>`).join("");
      ixEl.innerHTML = ["A-F", "G-L", "M-R", "S-Z"].map((r) => `<span class="ix" style="width:auto;padding:0 7px;font:700 10px/14px Consolas">${r}</span>`).join("") + `<span class="ix" style="width:auto;padding:0 7px;font:700 10px/14px Consolas">doc #28</span>`;
    }
    let tm = null;
    $(".run-race", race).onclick = () => {
      clearInterval(tm);
      renderEmpty();
      const cDots = $$("span", collEl), iDots = $$("span", ixEl);
      let step = 0;
      const ixSteps = [2, 4];
      tm = setInterval(() => {
        if (step < N) {
          cDots[step].classList.add(step === target ? "hit" : "scan");
        }
        if (step < ixSteps.length) iDots[ixSteps[step]].classList.add("hit");
        info.innerHTML = `<b>COLLSCAN:</b> checked ${Math.min(step + 1, N)}/40 docs &nbsp;|&nbsp; <b>IXSCAN:</b> ${step >= 2 ? "Found in <b>2 hops</b>! (keysExamined: 1, docsExamined: 1)" : `step ${step + 1}...`}`;
        step++;
        if (step >= N) clearInterval(tm);
      }, 55);
    };
    renderEmpty();
  });

  /* ---------- BSON Type Inspector ---------- */
  $$(".bson-lab").forEach((lab) => {
    const out = $(".bson-out", lab);
    $$(".bson-chip", lab).forEach((ch) => {
      ch.onclick = () => {
        $$(".bson-chip", lab).forEach((x) => x.classList.remove("on"));
        ch.classList.add("on");
        out.innerHTML = `<b>${esc(ch.dataset.field)}</b> &rarr; BSON type: <span class="mv-pill ac">${esc(ch.dataset.type)}</span><br>${ch.dataset.why}`;
      };
    });
    const first = $(".bson-chip", lab); if (first) first.click();
  });

  /* ---------- Django Cookie Theme Switcher Simulator ---------- */
  $$(".cookie-sim").forEach((sim) => {
    const mb = $(".mini-browser", sim), label = $(".mb-theme", sim), jar = $(".cookie-jar", sim), log = $(".http-log", sim);
    let theme = "light";
    function paint() {
      mb.classList.remove("m-light", "m-dark");
      mb.classList.add("m-" + theme);
      if (label) label.textContent = theme;
      jar.innerHTML = `🍪 Browser Cookie Jar: <b>theme=${theme}</b>; Max-Age=2592000 (30 days); Path=/`;
    }
    function addLog(txt) {
      const d = document.createElement("div"); d.className = "hl-line"; d.innerHTML = txt;
      log.appendChild(d); log.scrollTop = log.scrollHeight;
    }
    sim.addEventListener("click", (e) => {
      const b = e.target.closest("button[data-theme-pick]");
      if (b) {
        const next = b.dataset.themePick;
        addLog(`<span style="color:#fbbf24">→ POST /set-theme/</span> theme=${next} + csrfmiddlewaretoken`);
        setTimeout(() => {
          addLog(`<span style="color:#60a5fa">← 302 Redirect /</span> Set-Cookie: theme=${next}; Max-Age=2592000`);
          setTimeout(() => {
            theme = next; paint();
            addLog(`<span style="color:#4ade80">→ GET /</span> Cookie: theme=${theme} &rarr; <b>200 OK</b> (body.${theme})`);
          }, 260);
        }, 220);
      }
      if (e.target.closest(".sim-refresh")) {
        addLog(`<span style="color:#4ade80">↻ GET / (Refresh)</span> Browser sends Cookie: theme=${theme} — <b>no form resubmission!</b>`);
      }
      if (e.target.closest(".sim-clear")) {
        theme = "light"; paint();
        jar.innerHTML = `🍪 Browser Cookie Jar: <i>(empty)</i> → defaults to <b>light</b>`;
        addLog(`<span style="color:#f87171">✕ Cookies cleared</span> → request.COOKIES.get("theme", "light") returns "light"`);
      }
    });
    paint();
  });

  /* ---------- Django Session Timed Exam Simulator ---------- */
  $$(".session-sim").forEach((sim) => {
    let started = false, elapsed = 0;
    const DURATION = 240;
    const serverV = $(".v-server", sim), browserV = $(".v-browser", sim), slider = $(".sim-time", sim), tLbl = $(".sim-time-lbl", sim), resp = $(".sim-resp", sim);
    function paint() {
      const rem = DURATION - elapsed;
      tLbl.textContent = `${elapsed} min elapsed (${Math.max(0, rem)} min left)`;
      serverV.classList.toggle("locked", started);
      serverV.innerHTML = started
        ? `<b>Server DB (django_session)</b><br>session_key: "a7f3k9..."<br>exam_started_at: t=0<br>expiry: 14400 s (4 hrs)`
        : `<b>Server DB (django_session)</b><br><i>No exam started yet.</i>`;
      browserV.innerHTML = started
        ? `<b>Browser Cookie</b><br>sessionid=a7f3k9...<br><span class="mini">(student CANNOT edit timestamp!)</span>`
        : `<b>Browser Cookie</b><br><i>Empty</i>`;
    }
    function setResp(code, cls, msg) {
      resp.innerHTML = `<span class="status-badge ${cls}">${code}</span> &nbsp;${msg}`;
    }
    $(".ss-start", sim).onclick = () => {
      if (!started) { started = true; elapsed = 0; slider.value = 0; setResp("302 → /exam/", "s302", "Saved <code>exam_started_at</code> in server session, set expiry to 240 min."); }
      else setResp("302 → /exam/", "s302", "Already started! Timer NOT reset (<code>if key not in session</code>).");
      paint();
    };
    $(".ss-open", sim).onclick = () => {
      if (!started) return setResp("302 → /start/", "s302", "<code>remaining_seconds is None</code> → redirected to start page.");
      if (DURATION - elapsed <= 0) return setResp("403 Forbidden", "s403", "Exam time has expired.");
      setResp("200 OK", "s200", `Rendering <code>student/exam.html</code> (${DURATION - elapsed} min remaining).`);
    };
    $(".ss-post", sim).onclick = () => {
      if (!started) return setResp("302 → /start/", "s302", "Cannot submit before starting.");
      if (DURATION - elapsed <= 0) return setResp("403 Forbidden", "s403", "Exam time has expired. Submission was rejected.");
      setResp("200 OK", "s200", "Exam submitted successfully!");
    };
    $(".ss-get", sim).onclick = () => setResp("405 Method Not Allowed", "s405", "<code>if request.method != \"POST\":</code> blocked GET submit!");
    $(".ss-reset", sim).onclick = () => { started = false; elapsed = 0; slider.value = 0; resp.innerHTML = "Click <b>Start Exam</b> to begin."; paint(); };
    slider.oninput = () => { elapsed = +slider.value; paint(); };
    paint();
  });

  /* ---------- Django Medical Store Inventory Simulator ---------- */
  $$(".med-sim").forEach((sim) => {
    const items = [
      { id: 1, name: "Paracetamol 500mg", cat: "Fever", price: 25, qty: 42, exp: "2027-08-15", expired: false, sale: true },
      { id: 2, name: "Amoxicillin 250mg", cat: "Antibiotic", price: 95, qty: 6, exp: "2027-03-01", expired: false, sale: true },
      { id: 3, name: "Cough Syrup X", cat: "Cold", price: 110, qty: 18, exp: "2026-10-10", expired: true, sale: false },
      { id: 4, name: "Vitamin C Tabs", cat: "Supplement", price: 60, qty: 3, exp: "2027-11-20", expired: false, sale: true },
    ];
    let filter = "all", flashId = null;
    const tb = $("tbody", sim), toast = $(".med-toast", sim);
    function draw() {
      tb.innerHTML = items.map((m) => {
        const isLow = m.qty <= 10;
        const cls = [
          flashId === m.id ? "flash-ok" : "",
          filter === "low" ? (isLow ? "hl-low" : "dim") : "",
          filter === "exp" ? (m.expired ? "hl-exp" : "dim") : "",
        ].filter(Boolean).join(" ");
        return `<tr class="${cls}"><td><b>${esc(m.name)}</b></td><td>${m.cat}</td><td>₹${m.price}</td><td><b>${m.qty}</b>${isLow ? " ⚠️" : ""}</td><td>${m.exp}${m.expired ? ' <span class="mv-pill bad">Expired</span>' : ""}</td><td>${m.sale ? "Yes" : "No"}</td><td><button type="button" class="btn small ms-buy" data-id="${m.id}">+10 Purchase</button> <button type="button" class="btn small ghost ms-toggle" data-id="${m.id}">${m.sale ? "Unlist" : "Mark Sale"}</button></td></tr>`;
      }).join("");
      flashId = null;
    }
    sim.addEventListener("click", (e) => {
      const f = e.target.closest("button[data-mf]");
      if (f) {
        filter = f.dataset.mf;
        $$("button[data-mf]", sim).forEach((x) => x.classList.toggle("on", x === f));
        toast.className = "med-toast";
        toast.innerHTML = filter === "low" ? "ORM: <code>Medicine.objects.filter(available_quantity__lte=10)</code>" : filter === "exp" ? "ORM: <code>Medicine.objects.filter(expiry_date__lt=timezone.localdate())</code>" : "Showing all medicines.";
        draw(); return;
      }
      const buy = e.target.closest(".ms-buy");
      if (buy) {
        const m = items.find((x) => x.id === +buy.dataset.id);
        m.qty += 10; flashId = m.id;
        toast.className = "med-toast ok";
        toast.innerHTML = `✓ transaction.atomic(): Purchase saved &rarr; <code>F('available_quantity') + 10</code> updated <b>${esc(m.name)}</b> to <b>${m.qty}</b>.`;
        draw(); return;
      }
      const tg = e.target.closest(".ms-toggle");
      if (tg) {
        const m = items.find((x) => x.id === +tg.dataset.id);
        if (!m.sale && m.expired) {
          toast.className = "med-toast bad";
          toast.innerHTML = `✗ ValidationError: <b>${esc(m.name)}</b> is expired (${m.exp}) — cannot be marked available for sale!`;
          return;
        }
        m.sale = !m.sale;
        toast.className = "med-toast ok";
        toast.innerHTML = `Updated <b>${esc(m.name)}</b> availability to <b>${m.sale ? "Yes" : "No"}</b>.`;
        draw();
      }
    });
    draw();
  });

  /* ---------- Django Library Book Validator + ImageOps.fit Simulator ---------- */
  $$(".lib-sim").forEach((sim) => {
    const out = $(".lib-out", sim), srcBox = $(".crop-src", sim), win = $(".crop-window", sim), dstLbl = $(".dst-lbl", sim);
    const existing = new Set(["9780132350884"]);
    function checkIsbn(raw) {
      const clean = raw.replace(/-/g, "").trim();
      if (!/^\d+$/.test(clean) || (clean.length !== 10 && clean.length !== 13))
        return out.innerHTML = `<span class="mv-pill bad">✗ ValidationError</span> Enter a valid 10-digit or 13-digit ISBN. (got "${esc(raw)}")`;
      if (existing.has(clean))
        return out.innerHTML = `<span class="mv-pill bad">✗ ValidationError</span> A book with this ISBN already exists (<code>${clean}</code>).`;
      out.innerHTML = `<span class="mv-pill ok">✓ ISBN valid</span> Cleaned value saved: <code>${clean}</code>`;
    }
    function checkFile(name, mb, w, h) {
      const ext = name.slice(name.lastIndexOf(".")).toLowerCase();
      if (![".jpg", ".jpeg", ".png"].includes(ext))
        return out.innerHTML = `<span class="mv-pill bad">✗ ValidationError</span> Only JPG, JPEG and PNG images are allowed (got <code>${esc(ext)}</code>).`;
      if (mb > 2)
        return out.innerHTML = `<span class="mv-pill bad">✗ ValidationError</span> Image size must be under 2 MB (got <b>${mb} MB</b>).`;
      // visual ImageOps.fit(300, 400) proportional crop preview
      const scale = 120 / Math.max(w, h);
      const sw = Math.round(w * scale), sh = Math.round(h * scale);
      srcBox.style.width = sw + "px"; srcBox.style.height = sh + "px";
      const targetRatio = 300 / 400;
      let cw = sw, ch = sh;
      if (sw / sh > targetRatio) { cw = Math.round(sh * targetRatio); ch = sh; }
      else { ch = Math.round(sw / targetRatio); cw = sw; }
      win.style.width = cw + "px"; win.style.height = ch + "px";
      dstLbl.innerHTML = `300×400 px<br>(no stretch!)`;
      out.innerHTML = `<span class="mv-pill ok">✓ Cover accepted</span> <code>${esc(name)}</code> (${mb} MB, ${w}×${h}) &rarr; cropped proportionally to <b>300×400 px</b>!`;
    }
    sim.addEventListener("click", (e) => {
      const ib = e.target.closest("button[data-isbn]");
      if (ib) { checkIsbn(ib.dataset.isbn); return; }
      const fb = e.target.closest("button[data-file]");
      if (fb) { const [n, mb, w, h] = fb.dataset.file.split("|"); checkFile(n, +mb, +w, +h); }
    });
    checkFile("cover.jpg", 1.2, 1200, 800);
  });

  /* ---------- Django on_delete Mini Animation ---------- */
  $$(".od-lab").forEach((lab) => {
    const orders = $$(".od-child", lab), parent = $(".od-parent", lab), msg = $(".od-msg", lab);
    lab.addEventListener("click", (e) => {
      const b = e.target.closest("button[data-od]");
      if (!b) return;
      const mode = b.dataset.od;
      parent.className = "od-node od-parent";
      orders.forEach((o) => { o.className = "od-node od-child"; o.textContent = o.dataset.orig; });
      if (mode === "reset") { msg.textContent = "Click a delete rule to see what happens to the child Orders."; return; }
      if (mode === "CASCADE") {
        parent.classList.add("gone"); orders.forEach((o) => o.classList.add("gone"));
        msg.innerHTML = "<b>CASCADE:</b> deleting Customer also <b>deletes all their Orders</b>.";
      } else if (mode === "PROTECT") {
        parent.classList.add("blocked");
        msg.innerHTML = "<b>PROTECT:</b> Django raises <code>ProtectedError</code> — cannot delete while Orders exist!";
      } else if (mode === "SET_NULL") {
        parent.classList.add("gone"); orders.forEach((o) => { o.classList.add("nulled"); o.textContent = o.dataset.orig.replace("cust=1", "cust=NULL"); });
        msg.innerHTML = "<b>SET_NULL:</b> Customer deleted, Orders stay with <code>customer = NULL</code> (needs <code>null=True</code>).";
      }
    });
  });

  /* ---------- Universal Django Blueprint (swap topic, same skeleton!) ---------- */
  const BP_TOPICS = {
    med: {
      label: "💊 Medical Store",
      parent: "Category", parent_f: "name",
      child: "Medicine", child_fk: "category", child_f1: "name", child_f2: "price", child_f2t: "DecimalField(max_digits=8, decimal_places=2)",
      child_num: "qty", child_date: "expiry_date",
      child_l: "medicine", children: "medicines",
      filter_cond: "qty__lte=10", filter_label: "Low stock (qty ≤ 10)",
    },
    rest: {
      label: "🍽️ Restaurant",
      parent: "Restaurant", parent_f: "name",
      child: "Order", child_fk: "restaurant", child_f1: "food_item", child_f2: "amount", child_f2t: "PositiveIntegerField()",
      child_num: "quantity", child_date: "order_date",
      child_l: "order", children: "orders",
      filter_cond: "amount__gte=500", filter_label: "Big orders (amount ≥ 500)",
    },
    lib: {
      label: "📚 Library",
      parent: "Author", parent_f: "name",
      child: "Book", child_fk: "author", child_f1: "title", child_f2: "isbn", child_f2t: "CharField(max_length=13, unique=True)",
      child_num: "copies", child_date: "pub_date",
      child_l: "book", children: "books",
      filter_cond: "copies__lte=2", filter_label: "Few copies (copies ≤ 2)",
    },
    clinic: {
      label: "🏥 Clinic",
      parent: "Doctor", parent_f: "name",
      child: "Appointment", child_fk: "doctor", child_f1: "patient_name", child_f2: "fee", child_f2t: "PositiveIntegerField()",
      child_num: "duration", child_date: "visit_date",
      child_l: "appointment", children: "appointments",
      filter_cond: "fee__gte=500", filter_label: "High fee (fee ≥ 500)",
    },
  };
  const sw = (t) => `<span class="sw">${esc(t)}</span>`;
  $$(".bp-lab").forEach((lab) => {
    const btns = $(".preset-row", lab), grid = $(".bp-code-grid", lab);
    function render(key) {
      const x = BP_TOPICS[key];
      $$("button", btns).forEach((b) => b.classList.toggle("on", b.dataset.bp === key));
      grid.innerHTML = `
        <div class="bp-card"><div class="bp-hd">1. models.py <span>Tables + ForeignKey</span></div><pre>from django.db import models

class ${sw(x.parent)}(models.Model):
    ${sw(x.parent_f)} = models.CharField(max_length=100)
    def __str__(self): return self.${sw(x.parent_f)}

class ${sw(x.child)}(models.Model):
    ${sw(x.child_fk)} = models.ForeignKey(
        ${sw(x.parent)}, on_delete=models.CASCADE,
        related_name="${sw(x.children)}"
    )
    ${sw(x.child_f1)} = models.CharField(max_length=150)
    ${sw(x.child_f2)} = models.${sw(x.child_f2t)}
    ${sw(x.child_num)} = models.PositiveIntegerField()
    ${sw(x.child_date)} = models.DateField()
    def __str__(self): return self.${sw(x.child_f1)}</pre></div>

        <div class="bp-card"><div class="bp-hd">2. forms.py <span>Auto-build input form</span></div><pre>from django import forms
from .models import ${sw(x.child)}

class ${sw(x.child)}Form(forms.ModelForm):
    class Meta:
        model = ${sw(x.child)}
        fields = "__all__"   # or list exact fields

    # Add ONE rule if asked (clean_&lt;field&gt;):
    # def clean_${sw(x.child_num)}(self):
    #     v = self.cleaned_data["${sw(x.child_num)}"]
    #     if v &lt; 0:
    #         raise forms.ValidationError("No negatives!")
    #     return v</pre></div>

        <div class="bp-card full"><div class="bp-hd">3. views.py <span>Save input (POST) + Show &amp; filter data (GET)</span></div><pre>from django.shortcuts import render, redirect
from .models import ${sw(x.child)}
from .forms import ${sw(x.child)}Form

# A) Take data input using Form (SAME EVERY EXAM!)
def add_${sw(x.child_l)}(request):
    if request.method == "POST":
        form = ${sw(x.child)}Form(request.POST)  # + request.FILES for image
        if form.is_valid():
            form.save()
            return redirect("${sw(x.child_l)}_list")
    else:
        form = ${sw(x.child)}Form()
    return render(request, "app/add.html", {"form": form})

# B) Display ALL data + filtered report (ORM)
def ${sw(x.child_l)}_list(request):
    items = ${sw(x.child)}.objects.select_related("${sw(x.child_fk)}").all()
    special = items.filter(${sw(x.filter_cond)})   # ${sw(x.filter_label)}
    return render(request, "app/list.html", {"items": items, "special": special})</pre></div>

        <div class="bp-card"><div class="bp-hd">4. urls.py <span>Connect addresses</span></div><pre>from django.urls import path
from . import views

urlpatterns = [
    path("", views.${sw(x.child_l)}_list, name="${sw(x.child_l)}_list"),
    path("add/", views.add_${sw(x.child_l)}, name="add_${sw(x.child_l)}"),
]</pre></div>

        <div class="bp-card"><div class="bp-hd">5. add.html &amp; list.html <span>Exact HTML to write</span></div><pre>&lt;!-- add.html --&gt;
&lt;form method="post"&gt;
  {% csrf_token %}
  {{ form.as_p }}
  &lt;button type="submit"&gt;Save&lt;/button&gt;
&lt;/form&gt;

&lt;!-- list.html --&gt;
&lt;a href="{% url 'add_${sw(x.child_l)}' %}"&gt;+ Add New&lt;/a&gt;
{% for x in items %}
  &lt;p&gt;{{ x.${sw(x.child_f1)} }} | {{ x.${sw(x.child_fk)}.${sw(x.parent_f)} }} | {{ x.${sw(x.child_num)} }}&lt;/p&gt;
{% empty %}
  &lt;p&gt;No data yet.&lt;/p&gt;
{% endfor %}</pre></div>`;
    }
    btns.addEventListener("click", (e) => { const b = e.target.closest("button[data-bp]"); if (b) render(b.dataset.bp); });
    render("med");
  });

  /* ---------- Interactive Linear Regression Lab (Apartment Area -> Rent) ---------- */
  $$(".lr-lab").forEach((lab) => {
    const pts = [
      { x: 400, y: 12 }, { x: 550, y: 16 }, { x: 650, y: 18 }, { x: 800, y: 23 },
      { x: 950, y: 26 }, { x: 1100, y: 31 }, { x: 1250, y: 34 }, { x: 1400, y: 40 },
    ];
    // Exact OLS best fit:
    const mx = pts.reduce((a, p) => a + p.x, 0) / pts.length;
    const my = pts.reduce((a, p) => a + p.y, 0) / pts.length;
    const bestM = pts.reduce((a, p) => a + (p.x - mx) * (p.y - my), 0) / pts.reduce((a, p) => a + (p.x - mx) ** 2, 0);
    const bestB = my - bestM * mx;

    const svg = $(".lr-svg", lab);
    const sM = $(".lr-m", lab), sB = $(".lr-b", lab), sX = $(".lr-x", lab);
    const lM = $(".lr-m-v", lab), lB = $(".lr-b-v", lab), lX = $(".lr-x-v", lab);
    const mseEl = $(".lr-mse", lab), predEl = $(".lr-pred", lab), autoBtn = $(".lr-auto", lab);

    const W = 420, H = 250, pad = 38;
    const px = (x) => pad + ((x - 300) / 1300) * (W - pad - 18);
    const py = (y) => H - pad - ((y - 0) / 50) * (H - pad - 18);

    function draw() {
      const m = +sM.value / 1000; // slope in Rs k per sqft
      const b = +sB.value;
      const nx = +sX.value;
      const ny = m * nx + b;
      lM.textContent = (m * 100).toFixed(2);
      lB.textContent = b.toFixed(1);
      lX.textContent = nx;

      const mse = pts.reduce((acc, p) => acc + (p.y - (m * p.x + b)) ** 2, 0) / pts.length;
      mseEl.textContent = mse.toFixed(2);
      predEl.textContent = `₹${Math.max(0, ny).toFixed(1)}k`;

      let g = `<line x1="${pad}" y1="${H - pad}" x2="${W - 14}" y2="${H - pad}" stroke="var(--muted)" stroke-width="1.5"/>`;
      g += `<line x1="${pad}" y1="${H - pad}" x2="${pad}" y2="14" stroke="var(--muted)" stroke-width="1.5"/>`;
      g += `<text x="${W / 2}" y="${H - 8}" text-anchor="middle" fill="var(--muted)" font-size="11">Area (sq ft)</text>`;
      g += `<text x="12" y="${H / 2}" text-anchor="middle" fill="var(--muted)" font-size="11" transform="rotate(-90 12 ${H / 2})">Rent (₹k)</text>`;

      // Residual error lines
      pts.forEach((p) => {
        const yHat = m * p.x + b;
        g += `<line x1="${px(p.x)}" y1="${py(p.y)}" x2="${px(p.x)}" y2="${py(yHat)}" stroke="#ef4444" stroke-dasharray="3,3" stroke-width="1.6" opacity=".8"/>`;
      });
      // Regression line
      g += `<line x1="${px(320)}" y1="${py(m * 320 + b)}" x2="${px(1580)}" y2="${py(m * 1580 + b)}" stroke="var(--accent)" stroke-width="3"/>`;
      // Actual data dots
      pts.forEach((p) => {
        g += `<circle cx="${px(p.x)}" cy="${py(p.y)}" r="5" fill="#3b82f6" stroke="#fff" stroke-width="1.5"><title>${p.x} sqft → ₹${p.y}k</title></circle>`;
      });
      // New prediction dot
      g += `<circle cx="${px(nx)}" cy="${py(Math.max(0, Math.min(48, ny)))}" r="7" fill="#f59e0b" stroke="#fff" stroke-width="2"/>`;
      g += `<text x="${Math.min(W - 88, Math.max(pad + 6, px(nx) + 10))}" y="${Math.max(24, py(Math.max(0, Math.min(48, ny))) - 8)}" fill="var(--ink)" font-size="11" font-weight="700">Pred: ₹${Math.max(0, ny).toFixed(1)}k</text>`;
      svg.innerHTML = g;
    }
    [sM, sB, sX].forEach((el) => el.addEventListener("input", draw));
    autoBtn.onclick = () => {
      sM.value = Math.round(bestM * 1000);
      sB.value = bestB.toFixed(1);
      draw();
    };
    draw();
  });

  /* ---------- Interactive Decision Tree Lab (Study Hours + Attendance -> Pass/Fail) ---------- */
  $$(".dt-lab").forEach((lab) => {
    const sH = $(".dt-h", lab), sA = $(".dt-a", lab), lH = $(".dt-h-v", lab), lA = $(".dt-a-v", lab), res = $(".dt-res", lab);
    function update() {
      const h = +sH.value, a = +sA.value;
      lH.textContent = h; lA.textContent = a;
      $$(".dt-node, .dt-edge, .dt-elbl", lab).forEach((el) => el.classList.remove("on"));
      const on = (id) => { const el = $(`[data-dt="${id}"]`, lab); if (el) el.classList.add("on"); };
      on("root");
      let passed = false, path = "";
      if (a >= 75) {
        on("e-a-yes"); on("n-att-yes");
        if (h >= 3) { on("e-h1-yes"); on("l-yes1"); passed = true; path = "Attendance ≥ 75% → Study ≥ 3 hrs → Pass (1)"; }
        else { on("e-h1-no"); on("l-no1"); passed = false; path = "Attendance ≥ 75% → Study < 3 hrs → Fail (0)"; }
      } else {
        on("e-a-no"); on("n-att-no");
        if (h >= 6) { on("e-h2-yes"); on("l-yes2"); passed = true; path = "Attendance < 75% → Study ≥ 6 hrs → Pass (1)"; }
        else { on("e-h2-no"); on("l-no2"); passed = false; path = "Attendance < 75% → Study < 6 hrs → Fail (0)"; }
      }
      res.className = "med-toast " + (passed ? "ok" : "bad");
      res.innerHTML = `${passed ? "✓ Prediction: <b>1 (Pass)</b>" : "✗ Prediction: <b>0 (Fail)</b>"} &nbsp;|&nbsp; <span class="mini">${path}</span>`;
    }
    [sH, sA].forEach((el) => el.addEventListener("input", update));
    update();
  });

  /* ---------- Interactive Multi-Collection $lookup Visualizer (Cafes + Orders) ---------- */
  const LK_STEPS = [
    {
      label: "1. Start: orders",
      stage: "orders (has cafe_id, NOT cafe name yet)",
      body: `[\n  { "_id": 1, "cafe_id": 10, "item": "Latte",     "amount": 250 },\n  { "_id": 2, "cafe_id": 10, "item": "Cold Brew", "amount": 300 },\n  { "_id": 3, "cafe_id": 20, "item": "Espresso",  "amount": 180 },\n  { "_id": 4, "cafe_id": 20, "item": "Mocha",     "amount": 260 }\n]`,
      why: "Problem: <code>orders</code> only stores <code>cafe_id</code>. The cafe's <b>name</b> and <b>city</b> live inside the separate <code>cafes</code> collection!",
    },
    {
      label: "2. $lookup cafes",
      stage: '{ $lookup: { from: "cafes", localField: "cafe_id", foreignField: "cafe_id", as: "cafe" } }',
      body: `[\n  { "_id": 1, "cafe_id": 10, "item": "Latte", "amount": 250,\n    "cafe": [ { "cafe_id": 10, "name": "Brew Barn", "city": "Delhi" } ] },  // ← ARRAY!\n  { "_id": 3, "cafe_id": 20, "item": "Espresso", "amount": 180,\n    "cafe": [ { "cafe_id": 20, "name": "Roast Lab", "city": "Pune" } ] }\n]`,
      why: "<code>$lookup</code> always attaches matching docs inside an <b>array</b> (here <code>cafe: [...]</code>), even when only 1 cafe matches!",
    },
    {
      label: "3. $unwind \"$cafe\"",
      stage: '{ $unwind: "$cafe" }',
      body: `[\n  { "_id": 1, "cafe_id": 10, "item": "Latte", "amount": 250,\n    "cafe": { "cafe_id": 10, "name": "Brew Barn", "city": "Delhi" } },   // ← OBJECT!\n  { "_id": 3, "cafe_id": 20, "item": "Espresso", "amount": 180,\n    "cafe": { "cafe_id": 20, "name": "Roast Lab", "city": "Pune" } }\n]`,
      why: "<code>$unwind</code> removes the <code>[ ]</code> wrapper so you can cleanly read <code>\"$cafe.name\"</code> and <code>\"$cafe.city\"</code>!",
    },
    {
      label: "4. $group + $addToSet",
      stage: '{ $group: { _id: "$cafe.name", total: { $sum: "$amount" }, items: { $addToSet: "$item" } } }',
      body: `[\n  { "_id": "Brew Barn", "total": 550, "items": ["Latte", "Cold Brew"] },\n  { "_id": "Roast Lab", "total": 440, "items": ["Espresso", "Mocha"] }\n]`,
      why: "<code>$sum</code> totals revenue per cafe. <code>$addToSet</code> collects <b>unique</b> values (great for 'visited more than 1 distinct X' questions!).",
    },
    {
      label: "5. $match (HAVING) / $size",
      stage: '{ $match: { total: { $gt: 500 } } }   // or { $project: { unique_count: { $size: "$items" } } }',
      body: `[\n  { "_id": "Brew Barn", "total": 550, "unique_items": 2 }\n]`,
      why: "Putting <code>$match</code> <b>after</b> <code>$group</code> acts like SQL <b>HAVING</b> — filtering groups by their calculated total or <code>$size</code>!",
    },
  ];
  $$(".lookup-lab").forEach((lab) => {
    const btns = $(".preset-row", lab), view = $(".lk-view", lab), why = $(".lk-why", lab), stg = $(".lk-stage", lab);
    btns.innerHTML = LK_STEPS.map((s, i) => `<button type="button" data-i="${i}">${esc(s.label)}</button>`).join("");
    function show(i) {
      $$("button", btns).forEach((b, k) => b.classList.toggle("on", k === i));
      const s = LK_STEPS[i];
      stg.innerHTML = `<code>${esc(s.stage)}</code>`;
      view.textContent = s.body;
      why.innerHTML = s.why;
    }
    btns.addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) show(+b.dataset.i); });
    show(0);
  });

  /* ---------- INT253 Practice Set Filter (d9-practice-set.html) ---------- */
  $$(".ps-wrap").forEach((wrap) => {
    const cards = $$(".ps-card", wrap);
    const chips = $$(".ps-chip", wrap);
    const count = $(".ps-count", wrap);
    function apply(tag) {
      chips.forEach((c) => c.classList.toggle("on", c.dataset.tag === tag));
      let shown = 0;
      cards.forEach((card) => {
        const tags = (card.dataset.tags || "").split(",").map((s) => s.trim());
        const ok = tag === "all" || tags.includes(tag);
        card.classList.toggle("is-hidden", !ok);
        if (ok) { shown++; card.style.animation = "none"; void card.offsetWidth; card.style.animation = "fadeup .3s ease"; }
      });
      if (count) count.textContent = `Showing ${shown} of ${cards.length} solved questions`;
    }
    chips.forEach((c) => c.addEventListener("click", () => apply(c.dataset.tag)));
    apply("all");
  });

  /* ---------- Interactive Anatomy Cards (d10-boilerplate.html) ---------- */
  $$(".anat-wrap").forEach((wrap) => {
    const cards = $$(".anat-card", wrap);
    const detail = $(".anat-detail", wrap);
    function pick(c) {
      cards.forEach((x) => x.classList.toggle("on", x === c));
      if (detail) {
        detail.innerHTML = c.dataset.detail;
        detail.style.animation = "none"; void detail.offsetWidth; detail.style.animation = "fadeup .25s ease";
      }
    }
    cards.forEach((c) => {
      c.addEventListener("click", () => pick(c));
      c.addEventListener("mouseenter", () => pick(c));
    });
    if (cards[0]) pick(cards[0]);
  });

  /* ---------- Checklist Readiness Meter (d10-boilerplate.html) ---------- */
  $$(".chk-wrap").forEach((wrap) => {
    const boxes = $$("input[type=checkbox]", wrap);
    const bar = $(".chk-meter .bar i", wrap);
    const lbl = $(".chk-meter .chk-txt", wrap);
    function paint() {
      const done = boxes.filter((b) => b.checked).length;
      const pct = boxes.length ? Math.round((done / boxes.length) * 100) : 0;
      if (bar) bar.style.width = pct + "%";
      if (lbl) lbl.textContent = `${done} / ${boxes.length} ready (${pct}%)`;
    }
    boxes.forEach((b) => b.addEventListener("change", paint));
    paint();
  });

  /* ---------- Live Universal Boilerplate Studio (d10-boilerplate.html) ---------- */
  const BP2_PRESETS = {
    lost: { label: "Lost & Found (Q1)", proj: "campus_site", app: "lostfound", parent: "FoundItem", child: "LostReport", fk: "found_item", title: "item_name", extra: "location", group: "staff" },
    cafe: { label: "Cafeteria (Q2)", proj: "cafe_site", app: "menu", parent: "MenuItem", child: "Feedback", fk: "menu_item", title: "item_name", extra: "rating", group: "canteen_staff" },
    hostel: { label: "Hostel (Q3)", proj: "hostel_site", app: "rooms", parent: "RoomType", child: "RoomRequest", fk: "room_type", title: "room_title", extra: "preferred_block", group: "wardens" },
    travel: { label: "Travel (Q6)", proj: "travel_site", app: "packages", parent: "Destination", child: "TravelPackage", fk: "destination", title: "package_name", extra: "price", group: "travel_staff" },
    invoice: { label: "Invoice (Q26)", proj: "billing_site", app: "invoices", parent: "Invoice", child: "Payment", fk: "invoice", title: "reference_no", extra: "amount", group: "finance" },
    activity: { label: "Activity Portal (Q31)", proj: "portal_site", app: "activities", parent: "Activity", child: "ActivityRegistration", fk: "activity", title: "title", extra: "remarks", group: "coordinators" },
  };
  const snake = (s) => String(s || "").replace(/([a-z0-9])([A-Z])/g, "$1_$2").replace(/[\s-]+/g, "_").toLowerCase() || "item";

  $$(".bp2-studio").forEach((st) => {
    const inp = {
      proj: $("[data-k='proj']", st), app: $("[data-k='app']", st),
      parent: $("[data-k='parent']", st), child: $("[data-k='child']", st),
      fk: $("[data-k='fk']", st), title: $("[data-k='title']", st),
      extra: $("[data-k='extra']", st), group: $("[data-k='group']", st),
    };
    const presetsEl = $(".bp2-presets", st);
    const tabsEl = $(".bp2-tabs", st);
    const panelEl = $(".bp2-panel", st);
    let curTab = "commands";

    function v() {
      const parent = (inp.parent.value || "Parent").trim();
      const child = (inp.child.value || "Child").trim();
      return {
        proj: (inp.proj.value || "mysite").trim(),
        app: (inp.app.value || "core").trim(),
        parent, child,
        parent_l: snake(parent),
        child_l: snake(child),
        fk: snake(inp.fk.value || parent),
        title: snake(inp.title.value || "title"),
        extra: snake(inp.extra.value || "notes"),
        group: snake(inp.group.value || "staff"),
      };
    }

    const H = (s) => `<span class="sw">${esc(s)}</span>`;
    const CM = (s) => `<span class="cm">${esc(s)}</span>`;

    function files(x) {
      return [
        {
          id: "commands", tab: "1. Commands", file: "terminal (setup -> run)",
          why: "<b>Memorize this exact command order.</b> First make project, then app, then migrate every time models change. <code>createsuperuser</code> lets you log into <code>/admin/</code>.",
          plain: `django-admin startproject ${x.proj}\ncd ${x.proj}\npython manage.py startapp ${x.app}\n\n# After editing settings.py & models.py:\npython manage.py makemigrations\npython manage.py migrate\npython manage.py createsuperuser\npython manage.py runserver\n\n# Optional checks:\npython manage.py check\npython manage.py shell\npython manage.py test`,
          html: `${CM("# 1) Create project & app")}\ndjango-admin startproject ${H(x.proj)}\ncd ${H(x.proj)}\npython manage.py startapp ${H(x.app)}\n\n${CM("# 2) Build DB tables (after INSTALLED_APPS + models.py)")}\npython manage.py makemigrations\npython manage.py migrate\n\n${CM("# 3) Admin login & dev server")}\npython manage.py createsuperuser\npython manage.py runserver\n\n${CM("# 4) Debug, ORM Shell & Tests")}\npython manage.py check\npython manage.py shell\npython manage.py test`,
        },
        {
          id: "settings", tab: "2. settings.py", file: `${x.proj}/settings.py`,
          why: "<b>3 must-have edits in settings.py:</b> register your app in <code>INSTALLED_APPS</code>, keep/configure <code>DATABASES</code>, and tell Django where login/logout should redirect.",
          plain: `INSTALLED_APPS = [\n    'django.contrib.admin',\n    'django.contrib.auth',\n    'django.contrib.contenttypes',\n    'django.contrib.sessions',\n    'django.contrib.messages',\n    'django.contrib.staticfiles',\n    '${x.app}',\n]\n\n# Default database (SQLite - zero setup for exams)\nDATABASES = {\n    'default': {\n        'ENGINE': 'django.db.backends.sqlite3',\n        'NAME': BASE_DIR / 'db.sqlite3',\n    }\n}\n\n# Auth redirects\nLOGIN_URL = 'login'\nLOGIN_REDIRECT_URL = '${x.parent_l}_list'\nLOGOUT_REDIRECT_URL = '${x.parent_l}_list'`,
          html: `INSTALLED_APPS = [\n    'django.contrib.admin',\n    'django.contrib.auth',\n    'django.contrib.contenttypes',\n    'django.contrib.sessions',\n    'django.contrib.messages',\n    'django.contrib.staticfiles',\n    '${H(x.app)}',  ${CM("# <-- NEVER forget this!")}\n]\n\n${CM("# Database (SQLite default; change ENGINE for MySQL/Postgres)")}\nDATABASES = {\n    'default': {\n        'ENGINE': 'django.db.backends.sqlite3',\n        'NAME': BASE_DIR / 'db.sqlite3',\n    }\n}\n\n${CM("# Where @login_required & login/logout send users")}\nLOGIN_URL = 'login'\nLOGIN_REDIRECT_URL = '${H(x.parent_l)}_list'\nLOGOUT_REDIRECT_URL = '${H(x.parent_l)}_list'`,
        },
        {
          id: "proj_urls", tab: "3. proj/urls.py", file: `${x.proj}/urls.py`,
          why: "<b>Master switchboard:</b> connects <code>/admin/</code>, Django's built-in <code>login/logout</code> URLs (under <code>/accounts/</code>), and every route from your app.",
          plain: `from django.contrib import admin\nfrom django.urls import path, include\n\nurlpatterns = [\n    path('admin/', admin.site.urls),\n    path('accounts/', include('django.contrib.auth.urls')),\n    path('', include('${x.app}.urls')),\n]`,
          html: `from django.contrib import admin\nfrom django.urls import path, include\n\nurlpatterns = [\n    path('admin/', admin.site.urls),\n    path('accounts/', include('django.contrib.auth.urls')),  ${CM("# free login/logout!")}\n    path('', include('${H(x.app)}.urls')),\n]`,
        },
        {
          id: "models", tab: "4. models.py", file: `${x.app}/models.py`,
          why: "<b>Rule:</b> put <code>ForeignKey</code> inside the <b>MANY</b> model (<code>" + esc(x.child) + "</code>). Linking <code>user = ForeignKey(User, ...)</code> powers login history &amp; ownership checks!",
          plain: `from django.conf import settings\nfrom django.db import models\n\nclass ${x.parent}(models.Model):\n    ${x.title} = models.CharField(max_length=150)\n    description = models.TextField(blank=True)\n    is_available = models.BooleanField(default=True)\n    created_at = models.DateTimeField(auto_now_add=True)\n\n    def __str__(self):\n        return self.${x.title}\n\nclass ${x.child}(models.Model):\n    ${x.fk} = models.ForeignKey(\n        ${x.parent}, on_delete=models.CASCADE, related_name='${x.child_l}s'\n    )\n    user = models.ForeignKey(\n        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='${x.child_l}s'\n    )\n    ${x.extra} = models.CharField(max_length=200)\n    created_at = models.DateTimeField(auto_now_add=True)\n\n    def __str__(self):\n        return f"{self.${x.fk}} - {self.user}"`,
          html: `from django.conf import settings\nfrom django.db import models\n\nclass ${H(x.parent)}(models.Model):\n    ${H(x.title)} = models.CharField(max_length=150)\n    description = models.TextField(blank=True)\n    is_available = models.BooleanField(default=True)\n    created_at = models.DateTimeField(auto_now_add=True)\n\n    def __str__(self):\n        return self.${H(x.title)}\n\nclass ${H(x.child)}(models.Model):\n    ${H(x.fk)} = models.ForeignKey(\n        ${H(x.parent)}, on_delete=models.CASCADE, related_name='${H(x.child_l)}s'\n    )\n    user = models.ForeignKey(  ${CM("# enables ownership checks!")}\n        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='${H(x.child_l)}s'\n    )\n    ${H(x.extra)} = models.CharField(max_length=200)\n    created_at = models.DateTimeField(auto_now_add=True)\n\n    def __str__(self):\n        return f"{self.${H(x.fk)}} - {self.user}"`,
        },
        {
          id: "forms", tab: "5. forms.py", file: `${x.app}/forms.py`,
          why: "<b>ModelForm builds inputs for you.</b> Leave <code>user</code> out of <code>fields</code> and set <code>obj.user = request.user</code> in the view so users can't spoof someone else!",
          plain: `from django import forms\nfrom .models import ${x.child}\n\nclass ${x.child}Form(forms.ModelForm):\n    class Meta:\n        model = ${x.child}\n        fields = ['${x.fk}', '${x.extra}']\n\n    def clean_${x.extra}(self):\n        val = self.cleaned_data['${x.extra}']\n        if not str(val).strip():\n            raise forms.ValidationError("This field cannot be empty.")\n        return val`,
          html: `from django import forms\nfrom .models import ${H(x.child)}\n\nclass ${H(x.child)}Form(forms.ModelForm):\n    class Meta:\n        model = ${H(x.child)}\n        fields = ['${H(x.fk)}', '${H(x.extra)}']  ${CM("# exclude 'user'!")}\n\n    def clean_${H(x.extra)}(self):\n        val = self.cleaned_data['${H(x.extra)}']\n        if not str(val).strip():\n            raise forms.ValidationError("This field cannot be empty.")\n        return val`,
        },
        {
          id: "views", tab: "6. views.py", file: `${x.app}/views.py`,
          why: "<b>The entire exam in 1 file:</b> List, Detail (<code>get_object_or_404</code>), Protected Create (POST+CSRF+PRG + <code>commit=False</code>), Owner-only History &amp; Edit, Session/Cookie preference, and Staff-only Guard!",
          plain: `from django.contrib.auth.decorators import login_required, permission_required\nfrom django.shortcuts import get_object_or_404, redirect, render\nfrom .forms import ${x.child}Form\nfrom .models import ${x.parent}, ${x.child}\n\ndef ${x.parent_l}_list(request):\n    items = ${x.parent}.objects.all()\n    pref = request.session.get('pref') or request.COOKIES.get('pref', 'all')\n    return render(request, '${x.app}/${x.parent_l}_list.html', {'items': items, 'pref': pref})\n\ndef ${x.parent_l}_detail(request, pk):\n    item = get_object_or_404(${x.parent}, pk=pk)  # handles invalid ID -> 404!\n    records = item.${x.child_l}s.select_related('user').all()\n    return render(request, '${x.app}/${x.parent_l}_detail.html', {'item': item, 'records': records})\n\n@login_required\ndef add_${x.child_l}(request):\n    if request.method == 'POST':\n        form = ${x.child}Form(request.POST)\n        if form.is_valid():\n            obj = form.save(commit=False)\n            obj.user = request.user  # attach logged-in owner!\n            obj.save()\n            request.session['last_${x.child_l}'] = obj.pk\n            return redirect('my_${x.child_l}s')  # PRG: avoid duplicate POST\n    else:\n        form = ${x.child}Form()\n    return render(request, '${x.app}/form.html', {'form': form})\n\n@login_required\ndef my_${x.child_l}s(request):\n    records = ${x.child}.objects.filter(user=request.user).select_related('${x.fk}')\n    return render(request, '${x.app}/history.html', {'records': records})\n\n@login_required\ndef edit_${x.child_l}(request, pk):\n    obj = get_object_or_404(${x.child}, pk=pk, user=request.user)  # owner only!\n    form = ${x.child}Form(request.POST or None, instance=obj)\n    if request.method == 'POST' and form.is_valid():\n        form.save()\n        return redirect('my_${x.child_l}s')\n    return render(request, '${x.app}/form.html', {'form': form})\n\n@permission_required('${x.app}.add_${x.parent.toLowerCase()}', raise_exception=True)\ndef manage_${x.parent_l}(request):\n    return render(request, '${x.app}/staff.html')`,
          html: `from django.contrib.auth.decorators import login_required, permission_required\nfrom django.shortcuts import get_object_or_404, redirect, render\nfrom .forms import ${H(x.child)}Form\nfrom .models import ${H(x.parent)}, ${H(x.child)}\n\n${CM("# 1) LIST + read simple session/cookie preference")}\ndef ${H(x.parent_l)}_list(request):\n    items = ${H(x.parent)}.objects.all()\n    pref = request.session.get('pref') or request.COOKIES.get('pref', 'all')\n    return render(request, '${H(x.app)}/${H(x.parent_l)}_list.html', {'items': items, 'pref': pref})\n\n${CM("# 2) DETAIL with URL parameter + safe 404 for bad ID")}\ndef ${H(x.parent_l)}_detail(request, pk):\n    item = get_object_or_404(${H(x.parent)}, pk=pk)\n    records = item.${H(x.child_l)}s.select_related('user').all()\n    return render(request, '${H(x.app)}/${H(x.parent_l)}_detail.html', {'item': item, 'records': records})\n\n${CM("# 3) PROTECTED CREATE (POST + CSRF + PRG + attach owner)")}\n@login_required\ndef add_${H(x.child_l)}(request):\n    if request.method == 'POST':\n        form = ${H(x.child)}Form(request.POST)\n        if form.is_valid():\n            obj = form.save(commit=False)\n            obj.user = request.user\n            obj.save()\n            request.session['last_${H(x.child_l)}'] = obj.pk\n            return redirect('my_${H(x.child_l)}s')\n    else:\n        form = ${H(x.child)}Form()\n    return render(request, '${H(x.app)}/form.html', {'form': form})\n\n${CM("# 4) OWNERSHIP: user sees/edits ONLY their own rows")}\n@login_required\ndef my_${H(x.child_l)}s(request):\n    records = ${H(x.child)}.objects.filter(user=request.user).select_related('${H(x.fk)}')\n    return render(request, '${H(x.app)}/history.html', {'records': records})\n\n@login_required\ndef edit_${H(x.child_l)}(request, pk):\n    obj = get_object_or_404(${H(x.child)}, pk=pk, user=request.user)\n    form = ${H(x.child)}Form(request.POST or None, instance=obj)\n    if request.method == 'POST' and form.is_valid():\n        form.save()\n        return redirect('my_${H(x.child_l)}s')\n    return render(request, '${H(x.app)}/form.html', {'form': form})\n\n${CM("# 5) STAFF / GROUP PERMISSION GUARD")}\n@permission_required('${H(x.app)}.add_${H(x.parent.toLowerCase())}', raise_exception=True)\ndef manage_${H(x.parent_l)}(request):\n    return render(request, '${H(x.app)}/staff.html')`,
        },
        {
          id: "app_urls", tab: "7. app/urls.py", file: `${x.app}/urls.py`,
          why: "<b>Always give every <code>path()</code> a <code>name=</code></b> so you can use <code>{% url '...' %}</code> in HTML and <code>redirect('...')</code> in views.",
          plain: `from django.urls import path\nfrom . import views\n\nurlpatterns = [\n    path('', views.${x.parent_l}_list, name='${x.parent_l}_list'),\n    path('${x.parent_l}/<int:pk>/', views.${x.parent_l}_detail, name='${x.parent_l}_detail'),\n    path('add/', views.add_${x.child_l}, name='add_${x.child_l}'),\n    path('my/', views.my_${x.child_l}s, name='my_${x.child_l}s'),\n    path('edit/<int:pk>/', views.edit_${x.child_l}, name='edit_${x.child_l}'),\n    path('manage/', views.manage_${x.parent_l}, name='manage_${x.parent_l}'),\n]`,
          html: `from django.urls import path\nfrom . import views\n\nurlpatterns = [\n    path('', views.${H(x.parent_l)}_list, name='${H(x.parent_l)}_list'),\n    path('${H(x.parent_l)}/&lt;int:pk&gt;/', views.${H(x.parent_l)}_detail, name='${H(x.parent_l)}_detail'),\n    path('add/', views.add_${H(x.child_l)}, name='add_${H(x.child_l)}'),\n    path('my/', views.my_${H(x.child_l)}s, name='my_${H(x.child_l)}s'),\n    path('edit/&lt;int:pk&gt;/', views.edit_${H(x.child_l)}, name='edit_${H(x.child_l)}'),\n    path('manage/', views.manage_${H(x.parent_l)}, name='manage_${H(x.parent_l)}'),\n]`,
        },
        {
          id: "admin", tab: "8. admin.py", file: `${x.app}/admin.py`,
          why: "<b>Easy marks!</b> Register both models with <code>list_display</code>, <code>list_filter</code>, and <code>search_fields</code> to customize the Admin UI.",
          plain: `from django.contrib import admin\nfrom .models import ${x.parent}, ${x.child}\n\n@admin.register(${x.parent})\nclass ${x.parent}Admin(admin.ModelAdmin):\n    list_display = ('${x.title}', 'is_available', 'created_at')\n    list_filter = ('is_available',)\n    search_fields = ('${x.title}',)\n\n@admin.register(${x.child})\nclass ${x.child}Admin(admin.ModelAdmin):\n    list_display = ('${x.fk}', 'user', '${x.extra}', 'created_at')\n    list_filter = ('${x.fk}',)\n    search_fields = ('user__username', '${x.extra}')`,
          html: `from django.contrib import admin\nfrom .models import ${H(x.parent)}, ${H(x.child)}\n\n@admin.register(${H(x.parent)})\nclass ${H(x.parent)}Admin(admin.ModelAdmin):\n    list_display = ('${H(x.title)}', 'is_available', 'created_at')\n    list_filter = ('is_available',)\n    search_fields = ('${H(x.title)}',)\n\n@admin.register(${H(x.child)})\nclass ${H(x.child)}Admin(admin.ModelAdmin):\n    list_display = ('${H(x.fk)}', 'user', '${H(x.extra)}', 'created_at')\n    list_filter = ('${H(x.fk)}',)\n    search_fields = ('user__username', '${H(x.extra)}')`,
        },
        {
          id: "templates", tab: "9. Templates", file: `${x.app}/templates/...`,
          why: "<b>5 tiny templates cover every DTL rule:</b> inheritance (<code>base.html</code>), loop + empty + if (<code>list.html</code>), detail (<code>detail.html</code>), POST+CSRF (<code>form.html</code>), and <code>registration/login.html</code>.",
          plain: `<!-- base.html -->\n<!DOCTYPE html><html><body>\n  <nav>\n    <a href="{% url '${x.parent_l}_list' %}">Home</a>\n    {% if user.is_authenticated %}\n      <a href="{% url 'add_${x.child_l}' %}">Add</a>\n      <a href="{% url 'my_${x.child_l}s' %}">My History</a>\n      <form method="post" action="{% url 'logout' %}" style="display:inline">\n        {% csrf_token %}<button>Logout ({{ user.username }})</button>\n      </form>\n    {% else %}\n      <a href="{% url 'login' %}">Login</a>\n    {% endif %}\n  </nav>\n  {% block content %}{% endblock %}\n</body></html>\n\n<!-- ${x.parent_l}_list.html -->\n{% extends '${x.app}/base.html' %}\n{% block content %}\n  {% for item in items %}\n    <p><a href="{% url '${x.parent_l}_detail' item.pk %}">{{ item.${x.title} }}</a>\n       {% if not item.is_available %}(Unavailable){% endif %}</p>\n  {% empty %}\n    <p>No records yet.</p>\n  {% endfor %}\n{% endblock %}\n\n<!-- form.html (and registration/login.html uses the exact same form!) -->\n{% extends '${x.app}/base.html' %}\n{% block content %}\n  <form method="post">\n    {% csrf_token %}\n    {{ form.as_p }}\n    <button type="submit">Submit</button>\n  </form>\n{% endblock %}`,
          html: `${CM("<!-- base.html (shared navbar + block slot) -->")}\n&lt;!DOCTYPE html&gt;&lt;html&gt;&lt;body&gt;\n  &lt;nav&gt;\n    &lt;a href="{% url '${H(x.parent_l)}_list' %}"&gt;Home&lt;/a&gt;\n    {% if user.is_authenticated %}\n      &lt;a href="{% url 'add_${H(x.child_l)}' %}"&gt;Add&lt;/a&gt;\n      &lt;a href="{% url 'my_${H(x.child_l)}s' %}"&gt;My History&lt;/a&gt;\n      &lt;form method="post" action="{% url 'logout' %}" style="display:inline"&gt;\n        {% csrf_token %}&lt;button&gt;Logout ({{ user.username }})&lt;/button&gt;\n      &lt;/form&gt;\n    {% else %}\n      &lt;a href="{% url 'login' %}"&gt;Login&lt;/a&gt;\n    {% endif %}\n  &lt;/nav&gt;\n  {% block content %}{% endblock %}\n&lt;/body&gt;&lt;/html&gt;\n\n${CM(`<!-- ${x.parent_l}_list.html (extends + for + if + empty) -->`)}\n{% extends '${H(x.app)}/base.html' %}\n{% block content %}\n  {% for item in items %}\n    &lt;p&gt;&lt;a href="{% url '${H(x.parent_l)}_detail' item.pk %}"&gt;{{ item.${H(x.title)} }}&lt;/a&gt;\n       {% if not item.is_available %}(Unavailable){% endif %}&lt;/p&gt;\n  {% empty %}\n    &lt;p&gt;No records yet.&lt;/p&gt;\n  {% endfor %}\n{% endblock %}\n\n${CM("<!-- form.html (and registration/login.html uses the same form!) -->")}\n{% extends '${H(x.app)}/base.html' %}\n{% block content %}\n  &lt;form method="post"&gt;\n    {% csrf_token %}\n    {{ form.as_p }}\n    &lt;button type="submit"&gt;Submit&lt;/button&gt;\n  &lt;/form&gt;\n{% endblock %}`,
        },
        {
          id: "shell_auth", tab: "10. Shell/Group/Cookie", file: "manage.py shell snippets",
          why: "<b>Memorize these 4 mini-recipes:</b> ORM CRUD (part b), Group + Permission assignment, Cookie vs Session preference, and User Sign-Up.",
          plain: `# --- 1) ORM CRUD (python manage.py shell) ---\nfrom ${x.app}.models import ${x.parent}, ${x.child}\np = ${x.parent}.objects.create(${x.title}="Sample")      # Create\n${x.parent}.objects.all()                               # Read all\np = ${x.parent}.objects.get(pk=1)                      # Read one\np.${x.title} = "Updated"; p.save()                     # Update\np.delete()                                             # Delete\n\n# --- 2) Group & Permission (shell or admin) ---\nfrom django.contrib.auth.models import Group, Permission\ng, _ = Group.objects.get_or_create(name='${x.group}')\nperm = Permission.objects.get(codename='add_${x.parent.toLowerCase()}')\ng.permissions.add(perm)\n# user.groups.add(g)\n\n# --- 3) Cookie vs Session preference ---\n# Cookie (browser):  response.set_cookie('pref', 'compact', max_age=30*24*60*60)\n# Read cookie:       pref = request.COOKIES.get('pref', 'all')\n# Session (server):  request.session['pref'] = 'compact'\n# Read session:      pref = request.session.get('pref', 'all')\n\n# --- 4) Quick Signup View ---\nfrom django.contrib.auth.forms import UserCreationForm\ndef signup(request):\n    form = UserCreationForm(request.POST or None)\n    if request.method == 'POST' and form.is_valid():\n        form.save()\n        return redirect('login')\n    return render(request, 'registration/signup.html', {'form': form})`,
          html: `${CM("# 1) ORM CRUD (python manage.py shell)")}\nfrom ${H(x.app)}.models import ${H(x.parent)}, ${H(x.child)}\np = ${H(x.parent)}.objects.create(${H(x.title)}="Sample")   ${CM("# C")}\n${H(x.parent)}.objects.all()                            ${CM("# R")}\np = ${H(x.parent)}.objects.get(pk=1)                    ${CM("# R one")}\np.${H(x.title)} = "Updated"; p.save()                  ${CM("# U")}\np.delete()                                              ${CM("# D")}\n\n${CM("# 2) Group & Permission")}\nfrom django.contrib.auth.models import Group, Permission\ng, _ = Group.objects.get_or_create(name='${H(x.group)}')\nperm = Permission.objects.get(codename='add_${H(x.parent.toLowerCase())}')\ng.permissions.add(perm)\n\n${CM("# 3) Cookie (browser) vs Session (server)")}\nresponse.set_cookie('pref', 'compact', max_age=30*24*60*60)\nrequest.COOKIES.get('pref', 'all')\nrequest.session['pref'] = 'compact'\nrequest.session.get('pref', 'all')\n\n${CM("# 4) Quick Signup View (UserCreationForm)")}\nfrom django.contrib.auth.forms import UserCreationForm\ndef signup(request):\n    form = UserCreationForm(request.POST or None)\n    if request.method == 'POST' and form.is_valid():\n        form.save()\n        return redirect('login')\n    return render(request, 'registration/signup.html', {'form': form})`,
        },
      ];
    }

    presetsEl.innerHTML = Object.entries(BP2_PRESETS).map(([k, p]) => `<button type="button" class="bp2-preset" data-p="${k}">${esc(p.label)}</button>`).join("");

    function render() {
      const x = v();
      const list = files(x);
      tabsEl.innerHTML = list.map((f) => `<button type="button" class="bp2-tab ${f.id === curTab ? "on" : ""}" data-t="${f.id}">${esc(f.tab)}</button>`).join("");
      const active = list.find((f) => f.id === curTab) || list[0];
      panelEl.innerHTML = `
        <div class="bp2-explain"><div>${active.why}</div></div>
        <div class="bp2-codewrap">
          <div class="bp2-codebar"><span>📄 ${esc(active.file)}</span><button type="button" class="bp2-copy">Copy file</button></div>
          <pre class="bp2-code">${active.html}</pre>
        </div>`;
      const cp = $(".bp2-copy", panelEl);
      cp.onclick = () => {
        (navigator.clipboard ? navigator.clipboard.writeText(active.plain) : Promise.reject())
          .then(() => { cp.textContent = "Copied ✓"; setTimeout(() => (cp.textContent = "Copy file"), 1400); },
            () => { const t = document.createElement("textarea"); t.value = active.plain; document.body.appendChild(t); t.select(); document.execCommand("copy"); t.remove(); cp.textContent = "Copied ✓"; setTimeout(() => (cp.textContent = "Copy file"), 1400); });
      };
    }

    function loadPreset(key) {
      const p = BP2_PRESETS[key];
      if (!p) return;
      Object.keys(inp).forEach((k) => { inp[k].value = p[k]; });
      $$("button", presetsEl).forEach((b) => b.classList.toggle("on", b.dataset.p === key));
      render();
    }

    presetsEl.addEventListener("click", (e) => { const b = e.target.closest("button[data-p]"); if (b) loadPreset(b.dataset.p); });
    tabsEl.addEventListener("click", (e) => { const b = e.target.closest("button[data-t]"); if (b) { curTab = b.dataset.t; render(); } });
    Object.values(inp).forEach((el) => el.addEventListener("input", () => {
      $$("button", presetsEl).forEach((b) => b.classList.remove("on"));
      render();
    }));
    loadPreset("lost");
  });
})();
