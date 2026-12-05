/* CLOP · aviso de cookies y Google Analytics (dueña, 2026-12-05).
   Con ID vacío esta web no usa cookies, no llama a nadie y no enseña ningún aviso.
   Con un identificador de medición de Google Analytics (G-XXXXXXXXXX):
   - en la primera visita sale el aviso, y nada de Google se carga antes de que la persona acepte;
   - «Rechazar» y «Aceptar» pesan lo mismo; la elección se guarda un año en el navegador (clop-cookies);
   - el botón «Cookies» del pie vuelve a abrir el aviso para cambiar de idea.
   La página de privacidad enseña el apartado de cookies solo cuando hay identificador (clase cookies-on). */
(function(){
  "use strict";
  var ID = "";
  if (!/^G-[A-Z0-9]{6,}$/.test(ID)) return;

  var KEY = "clop-cookies", YEAR = 365 * 24 * 60 * 60 * 1000;
  var root = document.documentElement;
  var TEXT = {
    es: { title: "Cookies", body: "Con tu permiso usamos cookies de Google Analytics para contar las visitas y saber qué secciones se miran. No nos dicen quién eres.",
          more: "Más información", href: "privacidad.html#cookies", no: "Rechazar", yes: "Aceptar" },
    en: { title: "Cookies", body: "With your permission we use Google Analytics cookies to count visits and see which sections people look at. They do not tell us who you are.",
          more: "More information", href: "privacidad.html#cookies-en", no: "Reject", yes: "Accept" }
  };
  var banner, opener, lastFocus = null, tagged = false;

  function lang(){ return root.lang === "en" ? "en" : "es"; }
  function choice(){
    try {
      var c = JSON.parse(localStorage.getItem(KEY));
      if (c && (c.v === "yes" || c.v === "no") && Date.now() - c.t < YEAR) return c.v;
    } catch(e){}
    return null;
  }
  function keep(v){ try { localStorage.setItem(KEY, JSON.stringify({ v: v, t: Date.now() })); } catch(e){} }

  /* Google tag: solo después de un sí. Las señales de publicidad quedan siempre denegadas. */
  function gtag(){ window.dataLayer.push(arguments); }
  function allow(){
    window["ga-disable-" + ID] = false;
    window.dataLayer = window.dataLayer || [];
    if (tagged){ gtag("consent", "update", { analytics_storage: "granted" }); return; }
    tagged = true;
    gtag("consent", "default", { ad_storage: "denied", ad_user_data: "denied", ad_personalization: "denied", analytics_storage: "granted" });
    gtag("js", new Date());
    gtag("config", ID);
    var s = document.createElement("script");
    s.async = true;
    s.src = "https://www.googletagmanager.com/gtag/js?id=" + ID;
    document.head.appendChild(s);
  }
  function refuse(){
    window["ga-disable-" + ID] = true;
    if (tagged) gtag("consent", "update", { analytics_storage: "denied" });
    var host = location.hostname, parts = host.split(".");
    var tails = ["", "; domain=" + host, "; domain=." + host];
    if (parts.length > 2) tails.push("; domain=." + parts.slice(-2).join("."));
    document.cookie.split(";").forEach(function(c){
      var name = c.split("=")[0].replace(/^\s+/, "");
      if (name.indexOf("_ga") === 0) tails.forEach(function(t){ document.cookie = name + "=; Max-Age=0; path=/" + t; });
    });
  }

  function render(){
    var t = TEXT[lang()], p = banner.querySelector(".cookie-text"), a = document.createElement("a");
    banner.querySelector(".cookie-title").textContent = t.title;
    p.textContent = t.body + " ";
    a.href = t.href; a.textContent = t.more;
    p.appendChild(a);
    banner.querySelector("[data-cookie=no]").textContent = t.no;
    banner.querySelector("[data-cookie=yes]").textContent = t.yes;
  }
  function show(fromButton){
    render();
    banner.hidden = false;
    if (fromButton){ lastFocus = opener; banner.querySelector("[data-cookie=no]").focus(); }
  }
  function hide(){
    banner.hidden = true;
    if (lastFocus){ lastFocus.focus(); lastFocus = null; }
  }
  function build(){
    banner = document.createElement("section");
    banner.id = "cookie-banner";
    banner.className = "cookie-banner";
    banner.hidden = true;
    banner.setAttribute("role", "region");
    banner.setAttribute("aria-labelledby", "cookie-title");
    banner.innerHTML = '<p class="cookie-title" id="cookie-title"></p><p class="cookie-text"></p>' +
      '<div class="cookie-actions"><button type="button" class="cookie-btn" data-cookie="no"></button><button type="button" class="cookie-btn" data-cookie="yes"></button></div>';
    banner.addEventListener("click", function(e){
      var b = e.target.closest ? e.target.closest("[data-cookie]") : null;
      if (!b) return;
      var v = b.getAttribute("data-cookie");
      keep(v);
      if (v === "yes") allow(); else refuse();
      hide();
    });
    /* al principio de la página, para que el teclado y los lectores de pantalla lo encuentren enseguida */
    var skip = document.querySelector(".skip");
    document.body.insertBefore(banner, skip && skip.parentNode === document.body ? skip.nextSibling : document.body.firstChild);
    opener = document.querySelector(".cookie-open");
    if (opener){
      opener.hidden = false;
      opener.addEventListener("click", function(){ show(true); });
    }
    if (window.MutationObserver) new MutationObserver(function(){ if (!banner.hidden) render(); }).observe(root, { attributes: true, attributeFilter: ["lang"] });
    var c = choice();
    if (c === "yes") allow(); else if (c === null) show(false);
  }

  root.classList.add("cookies-on");
  if (document.body) build(); else document.addEventListener("DOMContentLoaded", build);
})();
