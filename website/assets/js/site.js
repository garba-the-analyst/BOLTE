// BOLTE site: mobile menu, footer year, scroll reveal, reduced-motion handling for animated graphics. No network calls.
(function () {
  "use strict";

  var toggle = document.querySelector(".nav-toggle");
  var links = document.getElementById("nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      toggle.setAttribute("aria-expanded", String(open));
      toggle.textContent = open ? "Close" : "Menu";
    });
    links.addEventListener("click", function (e) {
      if (e.target.tagName === "A") {
        links.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.textContent = "Menu";
      }
    });
  }


  var wh = document.querySelector(".words");
  if (wh) {
    var parts = wh.textContent.trim().split(/\s+/);
    wh.setAttribute("aria-label", wh.textContent.trim());
    wh.innerHTML = parts.map(function (w, i) { return '<span class="w" aria-hidden="true" style="--i:' + i + '">' + w + "</span>"; }).join(" ");
    requestAnimationFrame(function () { requestAnimationFrame(function () { wh.classList.add("go"); }); });
  }

  var gf = document.querySelector(".gf");
  if (gf) {
    var secs = gf.querySelectorAll("[data-for]");
    var apply = function () {
      var t = gf.querySelector('input[name="track"]:checked');
      secs.forEach(function (sec) {
        var on = !t ? false : sec.getAttribute("data-for").split(" ").indexOf(t.value) > -1;
        sec.hidden = !on;
        sec.disabled = !on;
      });
    };
    gf.querySelectorAll('input[name="track"]').forEach(function (r) { r.addEventListener("change", apply); });
    apply();
  }

  document.querySelectorAll("[data-year]").forEach(function (el) {
    el.textContent = new Date().getFullYear();
  });

  var items = document.querySelectorAll(".rv, .model");
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); }
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -6% 0px" });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add("in"); });
  }

  if (window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches) {
    document.querySelectorAll("svg").forEach(function (svg) {
      if (svg.pauseAnimations) svg.pauseAnimations();
    });
  }
})();
