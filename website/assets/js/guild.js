// BOLTE Guild application: role-adaptive stepped form. No network call except the form submit to our own origin.
(function () {
  var form = document.querySelector(".gf2");
  if (!form) return;
  var noMotion = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  form.noValidate = true;
  var steps = [].slice.call(form.querySelectorAll(".gs"));
  var railEl = document.getElementById("gc-steps"), asEl = document.getElementById("gc-as");
  var kick = document.getElementById("gc-kicker"), bar = document.getElementById("gc-bar"), mbar = document.getElementById("gc-mbar");
  var back = document.getElementById("gc-back"), next = document.getElementById("gc-next"), send = document.getElementById("gc-send");
  var timeEl = document.getElementById("gc-time");
  var NAMES = { contributor: "Joining a project", volunteer: "Joining the community", partner: "Partnering with BOLTE" };
  var TIMES = { contributor: "About 6 minutes", volunteer: "About 4 minutes", partner: "About 3 minutes" };
  var role = "", active = [], idx = 0;

  function ctl(root) { return [].slice.call(root.querySelectorAll("input,select,textarea")); }
  function fits(el) { var r = el.getAttribute("data-roles"); return !r || r === "*" || r.split(" ").indexOf(role) > -1; }

  function applyRole() {
    active = role ? steps.filter(fits) : [steps[0]];
    steps.forEach(function (s) { var on = fits(s); ctl(s).forEach(function (c) { c.disabled = !on; }); });
    [].slice.call(form.querySelectorAll(".ck[data-roles]")).forEach(function (l) {
      var on = fits(l); l.hidden = !on; ctl(l).forEach(function (c) { c.disabled = !on; });
    });
    var rs = steps[0]; ctl(rs).forEach(function (c) { c.disabled = false; });
    asEl.classList.add("swap");
    setTimeout(function () { asEl.textContent = role ? NAMES[role] : "Choose how you want to take part."; asEl.classList.remove("swap"); }, noMotion ? 0 : 160);
    timeEl.textContent = role ? TIMES[role] : "About 5 minutes";
    buildRail();
  }

  function buildRail() {
    railEl.innerHTML = "";
    active.forEach(function (s, i) {
      var li = document.createElement("li"); li.style.setProperty("--k", i);
      li.innerHTML = '<span class="nd"></span><span>' + s.getAttribute("data-title") + "</span>";
      li.addEventListener("click", function () { if (i < idx) go(i, -1); });
      railEl.appendChild(li);
    });
    paint();
  }

  function paint() {
    var lis = railEl.children, n = active.length;
    for (var i = 0; i < lis.length; i++) lis[i].className = i < idx ? "done" : i === idx ? "cur" : "";
    var p = n > 1 ? idx / (n - 1) : 0;
    bar.parentNode.style.setProperty("--p", p); bar.style.setProperty("--p", p); mbar.style.setProperty("--p", p);
    kick.textContent = role ? "Step " + (idx + 1) + " of " + n + "  ·  " + active[idx].getAttribute("data-title") : "Start here";
    var last = idx === n - 1;
    back.hidden = idx === 0;
    next.hidden = last || !role;
    send.hidden = !last;
  }

  function show(i, dir) {
    steps.forEach(function (s) { s.classList.remove("on", "fwd", "bck"); });
    var s = active[i]; idx = i;
    [].slice.call(s.querySelectorAll(".gs-b>*")).forEach(function (c, k) { c.style.setProperty("--k", k); });
    s.classList.add("on"); if (!noMotion) s.classList.add(dir < 0 ? "bck" : "fwd");
    if (s.getAttribute("data-step") === "review") buildReview();
    paint();
    var h = s.querySelector("h2"); if (h) h.focus({ preventScroll: true });
    var top = form.getBoundingClientRect().top;
    if (top < 0 || top > 120) window.scrollTo({ top: window.scrollY + top - 90, behavior: noMotion ? "auto" : "smooth" });
  }
  function go(i, dir) { show(i, dir); }

  function fail(s, msg) {
    var e = s.querySelector(".gs-err"); e.textContent = msg; e.classList.add("show");
  }
  function validate(s) {
    var err = s.querySelector(".gs-err"); err.classList.remove("show");
    [].slice.call(s.querySelectorAll(".bad")).forEach(function (b) { b.classList.remove("bad"); });
    var bad = [], need = false;
    ctl(s).forEach(function (c) {
      if (c.disabled || !c.required) return;
      var ok = c.type === "checkbox" ? c.checked : (c.value.trim() !== "" && c.checkValidity());
      if (!ok) { bad.push(c.closest(".fl,.ck") || c); if (c.type === "email" && c.value) need = "email"; }
    });
    [].slice.call(s.querySelectorAll(".chips[data-min]")).forEach(function (g) {
      var n = g.querySelectorAll("input:checked").length;
      if (n < +g.getAttribute("data-min")) { bad.push(g); need = need || "pick"; }
    });
    if (s.getAttribute("data-step") === "role" && !role) { bad.push(s.querySelector(".rcs")); need = "role"; }
    if (!bad.length) return true;
    bad.forEach(function (b) { b.classList.remove("bad"); void b.offsetWidth; b.classList.add("bad"); });
    var f = bad[0].querySelector("input,select,textarea") || bad[0]; if (f.focus) f.focus({ preventScroll: false });
    fail(s, need === "email" ? "Please enter a valid email address." : need === "pick" ? "Choose at least one option." : need === "role" ? "Choose how you would like to take part." : "Please complete the highlighted fields.");
    return false;
  }

  function buildReview() {
    var out = document.getElementById("review"); out.innerHTML = "";
    active.forEach(function (s, si) {
      var id = s.getAttribute("data-step"); if (id === "role" || id === "review") return;
      var rows = [], seen = {};
      ctl(s).forEach(function (c) {
        var lab = c.getAttribute("data-label"); if (!lab || c.disabled) return;
        var v = c.type === "checkbox" ? (c.checked ? (c.value === "yes" ? "Yes" : c.value) : "") : c.value.trim();
        if (!v) return;
        if (seen[lab] !== undefined) rows[seen[lab]][1] += ", " + v; else { seen[lab] = rows.length; rows.push([lab, v]); }
      });
      if (!rows.length) return;
      var g = document.createElement("div"); g.className = "rv-g";
      var dl = rows.map(function (r) { return "<dt></dt><dd></dd>"; }).join("");
      g.innerHTML = '<h3><span></span><button type="button">Edit</button></h3><dl>' + dl + "</dl>";
      g.querySelector("h3 span").textContent = s.getAttribute("data-title");
      g.querySelector("button").addEventListener("click", function () { go(si, -1); });
      var dts = g.querySelectorAll("dt"), dds = g.querySelectorAll("dd");
      rows.forEach(function (r, i) { dts[i].textContent = r[0]; dds[i].textContent = r[1]; });
      out.appendChild(g);
    });
  }

  // role choice
  [].slice.call(form.querySelectorAll('input[name="track"]')).forEach(function (r) {
    r.addEventListener("change", function () {
      role = r.value; applyRole();
      setTimeout(function () { if (active[idx] && active[idx].getAttribute("data-step") === "role") go(1, 1); }, noMotion ? 0 : 520);
    });
  });
  // pointer spotlight
  function spot(e) { var r = this.getBoundingClientRect(); this.style.setProperty("--mx", (e.clientX - r.left) + "px"); this.style.setProperty("--my", (e.clientY - r.top) + "px"); }
  [].slice.call(form.querySelectorAll(".rc-box,.gb-main")).forEach(function (el) { el.addEventListener("pointermove", spot); });
  // clear errors as people fix them
  form.addEventListener("input", function (e) { var b = e.target.closest && e.target.closest(".bad"); if (b) { b.classList.remove("bad"); } var s = e.target.closest(".gs"); if (s) s.querySelector(".gs-err").classList.remove("show"); });
  form.addEventListener("change", function (e) { var b = e.target.closest && e.target.closest(".chips.bad"); if (b) b.classList.remove("bad"); });

  next.addEventListener("click", function () { if (validate(active[idx])) go(idx + 1, 1); });
  back.addEventListener("click", function () { if (idx > 0) go(idx - 1, -1); });
  form.addEventListener("keydown", function (e) {
    if (e.key === "Enter" && e.target.tagName !== "TEXTAREA" && e.target.type !== "checkbox" && e.target.type !== "radio" && e.target.tagName !== "BUTTON") {
      e.preventDefault(); if (!next.hidden) next.click();
    }
  });

  form.addEventListener("submit", function (e) {
    if (!window.fetch) return;
    e.preventDefault();
    if (!validate(active[idx])) return;
    for (var i = 0; i < active.length - 1; i++) { if (!validate(active[i])) { go(i, -1); return; } }
    send.classList.add("busy");
    var body = new URLSearchParams(new FormData(form)).toString();
    fetch("/", { method: "POST", headers: { "Content-Type": "application/x-www-form-urlencoded" }, body: body })
      .then(function (r) { if (!r.ok) throw new Error("status " + r.status); finish(); })
      .catch(function () {
        send.classList.remove("busy");
        fail(active[idx], "We could not send your application. Check your connection and try again, or email us.");
      });
  });
  function finish() {
    var wa = document.getElementById("guild").getAttribute("data-wa"), t = document.getElementById("done-wa");
    if (wa) t.innerHTML = '<a class="btn btn-primary" rel="noopener" target="_blank" href="' + wa + '">Join the Guild community on WhatsApp</a>';
    form.classList.add("is-done"); document.getElementById("gc-done").hidden = false;
    window.scrollTo({ top: window.scrollY + form.getBoundingClientRect().top - 90, behavior: noMotion ? "auto" : "smooth" });
  }

  applyRole(); show(0, 1);
})();
