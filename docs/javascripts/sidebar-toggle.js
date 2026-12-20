// Collapsible left navigation on wide screens. The choice is remembered between pages.
document$.subscribe(function () {
  var KEY = "nav-collapsed";
  var root = document.documentElement;
  if (localStorage.getItem(KEY) === "1") root.classList.add("nav-collapsed");
  if (document.querySelector(".nav-toggle")) return;
  var title = document.querySelector(".md-header__title");
  if (!title) return;
  var btn = document.createElement("button");
  btn.type = "button";
  btn.className = "md-header__button md-icon nav-toggle";
  var sync = function () {
    var collapsed = root.classList.contains("nav-collapsed");
    btn.setAttribute("aria-label", collapsed ? "Show navigation" : "Hide navigation");
    btn.setAttribute("aria-pressed", String(collapsed));
    btn.title = btn.getAttribute("aria-label");
  };
  btn.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 4h18v2H3V4m0 7h12v2H3v-2m0 7h18v2H3v-2m15-7 3 3-3 3V11Z"/></svg>';
  btn.addEventListener("click", function () {
    var collapsed = root.classList.toggle("nav-collapsed");
    localStorage.setItem(KEY, collapsed ? "1" : "0");
    sync();
  });
  sync();
  title.parentNode.insertBefore(btn, title);
});
